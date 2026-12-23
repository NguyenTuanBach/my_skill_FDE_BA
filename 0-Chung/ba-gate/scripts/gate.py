#!/usr/bin/env python3
"""BA/FDE gate: choose the template profile and the skill for a request; learn templates it has not seen.

  python gate.py route "<request text>" [--file template.docx]   which profile + which skills
  python gate.py match <file>                                    compare a file with every known template
  python gate.py learn <file> --id <slug> --name "<name>" --keywords "a,b" [--base fpt|company] [--force]
  python gate.py check <profile-id> <file>                       does a finished document follow that template?
  python gate.py add-keywords <profile-id> "a,b"
  python gate.py list

Files: .docx .md .txt .xlsx (convert .pdf/.doc first). Standard library only; input files are only read.
A learned profile stores the structure (headings, table labels), never the body text of the document.
"""
import json
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
X = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
MATCH, LIKELY = 0.75, 0.5
HEADER_WORDS = {"description", "mo ta", "content", "noi dung", "value", "gia tri", "definition", "rule definition", "note", "ghi chu", "test level"}
ID_CELL = re.compile(r"^(?:[A-Za-z]{1,6}[-_ ]?)?[\d?.]+$")


# ---------- text ----------
def plain(t):
    """Lower case without Vietnamese marks, so 'Nghiệm thu' and 'nghiem thu' are the same keyword."""
    t = unicodedata.normalize("NFD", t.lower().replace("đ", "d"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", t).strip()


def label(t):
    t = re.sub(r"[*_`\\]", "", t)
    t = re.sub(r"\((?:optional|if any)\)", "", t, flags=re.I)
    t = re.sub(r"^\s*(?:[IVX]+\.|\d+(?:\.\d+)*\.?)\s+", "", t)
    return plain(t).strip(" :.-")


def short(t):
    return 0 < len(t) <= 45 and re.search(r"[^\W\d_]", t) and not ID_CELL.match(t) and not re.match(r"^[<\[].*[>\]]$", t)


# ---------- reading: -> {"outline": [(level, text)], "tables": [rows of cell text]} ----------
def read_docx(path):
    z = zipfile.ZipFile(path)
    levels = {}
    if "word/styles.xml" in z.namelist():
        for st in ET.fromstring(z.read("word/styles.xml")).iter(W + "style"):
            name = st.find(W + "name")
            lvl = st.find(W + "pPr/" + W + "outlineLvl")
            m = re.match(r"heading (\d)$", (name.get(W + "val") if name is not None else "").lower())
            if m:
                levels[st.get(W + "styleId")] = int(m.group(1))
            elif lvl is not None and int(lvl.get(W + "val")) < 9:
                levels[st.get(W + "styleId")] = int(lvl.get(W + "val")) + 1

    def text(p):
        return re.sub(r"\s+", " ", "".join((t.text or "") if t.tag == W + "t" else " " for t in p.iter() if t.tag in (W + "t", W + "tab", W + "br"))).strip()

    def walk(parent):
        for el in parent:
            if el.tag == W + "sdt":
                c = el.find(W + "sdtContent")
                if c is not None:
                    yield from walk(c)
            else:
                yield el

    outline, guessed, tables = [], [], []
    for el in walk(ET.fromstring(z.read("word/document.xml")).find(W + "body")):
        if el.tag == W + "p":
            t = text(el)
            if not t:
                continue
            st = el.find(W + "pPr/" + W + "pStyle")
            sid = st.get(W + "val", "") if st is not None else ""
            if sid in levels:
                outline.append((levels[sid], t))
            elif re.match(r"^(?:[IVX]+\.|\d+(?:\.\d+)*\.?)\s+\S", t) and len(t) < 80 and el.find(".//" + W + "b") is not None:
                guessed.append((len(re.findall(r"\d+", t.split()[0])) or 1, t))      # numbered bold line, no heading style
        elif el.tag == W + "tbl":
            tables.append([[" ".join(text(p) for p in tc.findall(W + "p")).strip() for tc in tr.findall(W + "tc")] for tr in el.findall(W + "tr")])
    return outline or guessed, tables


def read_md(path):
    outline, tables, cur, fence = [], [], [], False
    for line in open(path, encoding="utf-8-sig").read().split("\n") + [""]:
        s = line.strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if s.startswith("|"):
            if not re.match(r"^\|[\s:|-]+\|?$", s):
                cur.append([c.strip() for c in re.split(r"(?<!\\)\|", s.strip("|"))])
            continue
        if cur:
            tables.append(cur)
            cur = []
        m = re.match(r"^(#{1,6})\s+(.+)", s)
        if m and not fence:
            outline.append((len(m.group(1)), m.group(2)))
    return outline, tables


def read_xlsx(path):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    shared = []
    if "xl/sharedStrings.xml" in names:
        shared = ["".join(t.text or "" for t in si.iter(X + "t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(X + "si")]
    outline = [(1, s.get("name")) for s in ET.fromstring(z.read("xl/workbook.xml")).iter(X + "sheet")]
    tables = []
    for n in sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml$", n)):
        rows = []
        for r in ET.fromstring(z.read(n)).iter(X + "row"):
            cells = []
            for c in r.findall(X + "c"):
                v = c.find(X + "v")
                t = "".join(x.text or "" for x in c.iter(X + "t")) if v is None else v.text or ""
                cells.append(re.sub(r"\s+", " ", shared[int(t)] if c.get("t") == "s" and t else t).strip())
            if any(cells):
                rows.append([c for c in cells if c])
            if len(rows) >= 40:
                break
        head = next((i for i, r in enumerate(rows) if len(r) >= 3 and all(short(c) for c in r)), None)
        tables.append(rows[head:] if head is not None else rows)
    return outline, tables


def read(path):
    ext = os.path.splitext(path)[1].lower()
    fn = {".docx": read_docx, ".md": read_md, ".txt": read_md, ".xlsx": read_xlsx}.get(ext)
    if not os.path.exists(path):
        raise SystemExit("file not found: %s" % path)
    if fn is None:
        raise SystemExit("cannot read %s: convert it to .docx or .md first (supported: .docx .md .txt .xlsx)" % (ext or "this file"))
    try:
        return fn(path)
    except (zipfile.BadZipFile, KeyError, ET.ParseError) as e:
        raise SystemExit("%s is damaged or not a real %s file: %s" % (path, ext, e))


# ---------- structure ----------
def header_sig(rows):
    r = rows[0] if rows else []
    return [label(c) for c in r if short(c)] if r and sum(bool(short(c)) for c in r) >= max(2, 0.7 * len(r)) else []


def form_sig(rows):
    """Labels of a form: first column, plus the third cell of 4-cell rows (Primary Actors | x | Secondary Actors | y)."""
    out = []
    for r in rows:
        for i in ((0, 2) if len(r) == 4 else (0,)):
            c = r[i] if i < len(r) else ""
            if short(re.sub(r"[*:]", "", c)) and label(c) not in out:
                out.append(label(c))
    return out


def is_form(rows):
    """A form has a label in (almost) every first cell and few columns; a register has ids or data there."""
    first = [re.sub(r"[*]", "", r[0]) for r in rows if r and r[0]]
    if len(first) < 3 or max(len(r) for r in rows) > 4 or len(set(first)) < len(first):
        return False
    if sum(c.strip().endswith(":") for c in first) >= 0.6 * len(first):
        return True
    if len(rows[0]) == 2 and label(rows[0][1]) in HEADER_WORDS:
        return False                     # "Field name | Description" is a register, not a form
    if len(rows) > 25 or sum(bool(short(c)) for c in first) < 0.8 * len(first):
        return False
    return len(rows[0]) == 2 or len({len(r) for r in rows}) > 1      # merged cells: rows of different width


def dice(a, b):
    a, b = set(a), set(b)
    return 2 * len(a & b) / (len(a) + len(b)) if a and b else 0.0


def cover(sig, have):
    return len(set(sig) & set(have)) / len(set(sig)) if sig else 0.0


def structure(path):
    outline, tables = read(path)
    # Consecutive label blocks (company UC: one id block + one body block) are also offered joined
    forms = [form_sig(t) for t in tables]
    joined = [list(dict.fromkeys(a + b)) for a, b in zip(forms, forms[1:])]
    return {"outline": [(l, label(t)) for l, t in outline if label(t)], "raw_outline": outline,
            "sigs": [s for s in [header_sig(t) for t in tables] + forms + joined if len(s) >= 2], "raw_tables": tables}


# ---------- profiles ----------
def load_json(p):
    return json.load(open(p, encoding="utf-8"))


def profiles():
    base = os.path.join(ROOT, "profiles")
    return [load_json(os.path.join(base, d, "profile.json")) for d in sorted(os.listdir(base)) if os.path.exists(os.path.join(base, d, "profile.json"))]


def copies():
    """Every installed copy of this skill, so a template learned in one place is known in the others."""
    out = [ROOT]
    for c in load_json(os.path.join(ROOT, "routes.json")).get("copies", []):
        c = os.path.abspath(os.path.expanduser(c))
        if os.path.isdir(c) and not any(os.path.samefile(c, o) for o in out):
            out.append(c)
    return out


def score(p, s):
    have = [t for _, t in s["outline"]]
    parts = {}
    if p.get("outline"):
        parts["outline"] = cover([label(x) for x in p["outline"]], have)
    for name, sig in p.get("tables", {}).items():
        sig = [label(x) for x in sig]
        parts[name] = max([dice(sig, d) for d in s["sigs"]] or [0.0])
    # small generic tables ("# | Name | Description") prove nothing on their own
    strong = [v for k, v in parts.items() if len(p["outline"] if k == "outline" else p["tables"][k]) >= (4 if k == "outline" else 5)]
    if not strong:
        strong = [sum(parts.values()) / len(parts)] if parts else [0.0]
    return max(strong), parts


def match(path):
    s = structure(path)
    ranked = sorted(((score(p, s), p) for p in profiles()), key=lambda x: -x[0][0])
    (best, parts), p = ranked[0]
    # a file that is just a list of use cases has one heading per UC: those are not chapters
    chapters = len({t for l, t in s["outline"] if l <= 2 and not re.match(r"(uc|use case|example)\b", t)})
    verdict = "MATCH" if best >= MATCH else "LIKELY" if best >= LIKELY else "NEW"
    if verdict == "MATCH" and chapters >= 4 and parts.get("outline", 0) < LIKELY:
        verdict = "PARTIAL"              # its tables are known, its chapter structure is not
    return verdict, p, best, parts, ranked, s


def show_match(path):
    verdict, p, best, parts, ranked, s = match(path)
    print("file: %s | headings %d | tables %d" % (os.path.basename(path), len(s["outline"]), len(s["raw_tables"])))
    for (sc, prt), q in ranked:
        print("  %-14s %3d%%  %s" % (q["id"], round(sc * 100), ", ".join("%s %d%%" % (k, round(v * 100)) for k, v in prt.items() if v >= 0.3)))
    if not s["outline"] and not s["sigs"]:
        print("VERDICT: EMPTY - no headings or tables found; not a template this gate can recognise or learn")
        return "EMPTY", p
    print("VERDICT: %s%s" % (verdict, {
        "MATCH": " - use profile '%s'" % p["id"],
        "PARTIAL": " - tables follow '%s' but the chapter structure is new: learn it with --base %s" % (p["id"], p["id"]),
        "LIKELY": " - close to '%s', not certain: ask the user, then use it or learn a new profile" % p["id"],
        "NEW": " - no known template fits; learn it if it is a template or sample format",
    }[verdict]))
    return verdict, p


# ---------- routing ----------
def hits(text, keywords):
    """Longest keyword first; matched text is consumed so 'tieu chi nghiem thu' is not also 'nghiem thu'."""
    found = []
    for kw, owner in sorted(((plain(k), o) for o, ks in keywords.items() for k in ks), key=lambda x: -len(x[0])):
        m = re.search(r"(?<!\w)%s(?!\w)" % re.escape(kw), text)
        if m:
            found.append((m.start(), owner, kw))
            text = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(kw), lambda k: "\0" * len(k.group(0)), text)
    return sorted(found)


def drop_sources(text, found, cfg):
    """'test case from use case UC-01': the use case is the input, not a second deliverable. -> (kept, source owners)"""
    words = "|".join(re.escape(plain(w)) for w in cfg.get("source_words", []))
    source, end = [], None
    for start, owner, kw in found:
        if owner in cfg.get("source_tasks", []) and words and (
                re.search(r"(?<!\w)(?:%s)\s+(?:(?:cac|nhung|bo|file|tai lieu|danh sach|the|this|these|my)\s+)*$" % words, text[:start])
                or (end is not None and re.fullmatch(r"[^\w]*(?:(?:va|and)\s+)?", text[end:start]))):
            source.append((start, owner, kw))
            end = start + len(kw)
        else:
            end = None
    kept = [f for f in found if f not in source]
    return (kept, list(dict.fromkeys(o for _, o, _ in source))) if kept else (found, [])


def skill_state(name):
    for base in (os.path.dirname(ROOT), os.path.expanduser("~/.claude/skills")):
        f = os.path.join(base, name, "SKILL.md")
        if os.path.exists(f):
            head = open(f, encoding="utf-8").read().split("\n---", 1)[0]
            if re.search(r"^disable-model-invocation:\s*true", head, re.M):
                return "only the user can start it: ask them to type /%s" % name
            return "ready"
    return "NOT INSTALLED"


def route(text, path=None):
    cfg, profs = load_json(os.path.join(ROOT, "routes.json")), profiles()
    t = plain(text)
    unclear = [k for k in cfg["ambiguous"] if re.search(r"(?<!\w)%s(?!\w)" % re.escape(plain(k)), t)]
    by_word = [] if unclear else list(dict.fromkeys(o for _, o, _ in hits(t, {p["id"]: p["keywords"] for p in profs})))
    parents = {p.get("base") for p in profs if p["id"] in by_word}
    by_word = [b for b in by_word if b not in parents]          # 'fpt' + a template built on fpt: the specific one wins
    ask, chosen, why = [], None, ""
    if unclear:
        ask.append(cfg["ambiguous"][unclear[0]])
    if len(by_word) > 1:
        ask.append("The request names several templates (%s): which one?" % ", ".join(by_word))
    elif by_word:
        chosen, why = by_word[0], "keyword in the request"
    if path:
        verdict, p = show_match(path)
        if verdict == "MATCH" and chosen and chosen != p["id"]:
            ask.append("The request says '%s' but the file follows '%s': which one should be used?" % (chosen, p["id"]))
            chosen = None
        elif verdict == "MATCH":
            chosen, why = p["id"], "structure of the file"
        elif verdict in ("NEW", "PARTIAL"):
            base = p["id"] if verdict == "PARTIAL" else chosen
            print("NEXT: if this file is the FORMAT to follow, learn it (gate.py learn%s) and use the new profile; "
                  "if it is only input content (BRD, notes, research), do not learn it" % (" --base " + base if base else ""))
            print("      The template below is the one named in the request." if chosen else "")
        elif verdict == "LIKELY":
            ask.append("The file looks like '%s' (not certain): is it that template or a new one?" % p["id"])
            chosen = None
        print()
    prof = next((p for p in profs if p["id"] == chosen), None)
    found, sources = drop_sources(t, hits(t, {k: v["keywords"] for k, v in cfg["tasks"].items()}), cfg)
    tasks = list(dict.fromkeys(o for _, o, _ in found))
    sources = [s for s in sources if s not in tasks]
    lines, needs = [], False
    for k in tasks:
        task = cfg["tasks"][k]
        pid = prof["id"] if prof else None
        base = prof.get("base") if prof else None
        if task.get("by_template") and not prof:
            needs = True
            lines.append("  %-16s waits for the template (%s)" % (k, " / ".join("%s: %s" % (a if a != "*" else "other", b) for a, b in task["skills"].items() if a != "*" or b not in [v for q, v in task["skills"].items() if q != "*"])))
            continue
        skill = task["skills"].get(pid) or task["skills"].get(base) or task["skills"].get("*")
        note = ""
        if not skill:
            lines.append("  %-16s NO SKILL%s" % (k, ": " + task["gap"] if task.get("gap") else ""))
            continue
        if prof and prof.get("learned") and task.get("by_template"):
            note = " | method only; layout from profiles/%s/template.md" % pid
        lines.append("  %-16s %s [%s]%s" % (k, skill, skill_state(skill), note))
    if needs and not ask and not path:
        ask.append("Which template does this project use? Known: %s; or send the template file." % ", ".join(p["id"] for p in profs))
    print("PROFILE: %s" % ("%s - %s (%s)" % (prof["id"], prof["name"], why) if prof else "not decided"))
    print("SKILLS:\n%s" % ("\n".join(lines) or "  no known task in the request: ask what the deliverable is"))
    if sources:
        print("INPUT: %s (named as source material, not as something to write)" % ", ".join(sources))
    for a in ask:
        print("ASK: " + a)
    return 0


# ---------- learning ----------
def learn(path, pid, name, keywords, base, force):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", pid or ""):
        raise SystemExit("--id must be a lowercase slug such as 'bank-abc'")
    known = {p["id"]: p for p in profiles()}
    if base and base not in known:
        raise SystemExit("--base must be a known profile: %s" % ", ".join(known))
    if pid in known and not known[pid].get("learned"):
        raise SystemExit("'%s' is a built-in profile; choose another id" % pid)
    if pid in known and not force:
        raise SystemExit("profile '%s' exists; use another id, or --force to replace it" % pid)
    taken = {plain(k): p["id"] for p in known.values() if p["id"] != pid for k in p["keywords"]}
    clash = ["%s (%s)" % (k, taken[plain(k)]) for k in keywords if plain(k) in taken]
    if clash:
        raise SystemExit("keywords already used by another profile: %s" % ", ".join(clash))
    if not keywords:
        raise SystemExit("--keywords is needed: without one, a later request cannot find this template")
    verdict, p, best, _, _, s = match(path)
    if verdict == "MATCH" and p["id"] != pid and not force:
        raise SystemExit("this file already matches '%s' (%d%%); use it, or --force to store a separate profile" % (p["id"], best * 100))
    outline = list(dict.fromkeys(re.sub(r"^\s*(?:[IVX]+\.|\d+(?:\.\d+)*\.?)\s+", "", t).strip() for l, t in s["raw_outline"] if l <= 2))
    tables, seen = {}, []
    for rows in s["raw_tables"]:
        form = is_form(rows)
        sig = form_sig(rows) if form else header_sig(rows)
        if len(sig) < (3 if form else 2) or any(dice(sig, o) >= 0.8 for o in seen):
            continue
        seen.append(sig)
        names = {label(c): re.sub(r"[*:]", "", c).strip() for r in rows for c in r if short(re.sub(r"[*:]", "", c))}
        tables["%s-%d" % ("form" if form else "table", len(tables) + 1)] = [names.get(x, x) for x in sig]
    if not tables and len(outline) < 3:
        raise SystemExit("too little structure to learn (needs 3 headings, or a table with 3 labels)")
    prof = {"id": pid, "name": name or pid, "learned": True, "keywords": keywords, "outline": outline, "tables": tables}
    if base:
        prof["base"] = base
    md = ["# Template: %s" % prof["name"], "", "Structure learned from `%s`. Placeholders `<...>` are to be filled by analysis." % os.path.basename(path), ""]
    md += ["## Chapters", ""] + ["%s- %s" % ("  " * (l - 1), t) for l, t in s["raw_outline"] if l <= 3][:120] + [""] if outline else []
    for k, sig in tables.items():
        md += ["## %s" % k, ""]
        md += ["| Field | Content |", "|---|---|"] + ["| **%s** | <...> |" % x for x in sig] if k.startswith("form") else \
              ["| %s |" % " | ".join(sig), "|%s" % ("---|" * len(sig)), "| %s |" % " | ".join("<...>" for _ in sig)]
        md.append("")
    for root in copies():
        d = os.path.join(root, "profiles", pid)
        os.makedirs(d, exist_ok=True)
        json.dump(prof, open(os.path.join(d, "profile.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        open(os.path.join(d, "template.md"), "w", encoding="utf-8").write("\n".join(md))
        print("saved:", d)
    print("learned '%s': %d chapters, %d table layouts | keywords: %s" % (pid, len(outline), len(tables), ", ".join(keywords)))
    print("REVIEW template.md and profile.json: remove headings that belong to one project (product or feature names).")
    return 0


def check(pid, path):
    p = next((p for p in profiles() if p["id"] == pid), None)
    if not p:
        raise SystemExit("unknown profile: %s" % pid)
    s = structure(path)
    have, bad = {t for _, t in s["outline"]}, 0
    for h in p.get("outline", []):
        if label(h) not in have:
            bad += 1
            print("MISSING chapter: %s" % h)
    for name, sig in p.get("tables", {}).items():
        best = max(s["sigs"], key=lambda d: dice([label(x) for x in sig], d), default=[])
        miss = [x for x in sig if label(x) not in best]
        if dice([label(x) for x in sig], best) < LIKELY:
            bad += 1
            print("MISSING table %s: %s" % (name, " | ".join(sig)))
        elif miss:
            bad += 1
            print("INCOMPLETE table %s: no %s" % (name, ", ".join(miss)))
    print("%s - %d difference(s) from template '%s' (structure only, not content)" % ("FAIL" if bad else "PASS", bad, pid))
    return 1 if bad else 0


def add_keywords(pid, words):
    profs = {p["id"]: p for p in profiles()}
    if pid not in profs:
        raise SystemExit("unknown profile: %s" % pid)
    taken = {plain(k): p["id"] for p in profs.values() if p["id"] != pid for k in p["keywords"]}
    clash = [w for w in words if plain(w) in taken]
    if clash:
        raise SystemExit("already used by another profile: %s" % ", ".join(clash))
    p = profs[pid]
    p["keywords"] = list(dict.fromkeys(p["keywords"] + words))
    for root in copies():
        f = os.path.join(root, "profiles", pid, "profile.json")
        if os.path.exists(f):
            json.dump(p, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("%s keywords: %s" % (pid, ", ".join(p["keywords"])))
    return 0


def main(argv):
    for st in (sys.stdout, sys.stderr):
        st.reconfigure(encoding="utf-8")
    args, opts, i = [], {}, 1
    while i < len(argv):
        if argv[i] == "--force":
            opts["force"] = True
        elif argv[i].startswith("--"):
            if i + 1 >= len(argv):
                raise SystemExit("%s needs a value" % argv[i])
            opts[argv[i][2:]] = argv[i + 1]
            i += 1
        else:
            args.append(argv[i])
        i += 1
    split = lambda v: [k.strip() for k in v.split(",") if k.strip()]
    cmd, rest = (args[0] if args else ""), args[1:]
    if cmd == "route" and rest:
        return route(" ".join(rest), opts.get("file"))
    if cmd == "match" and rest:
        show_match(rest[0])
        return 0
    if cmd == "learn" and rest:
        return learn(rest[0], opts.get("id"), opts.get("name"), split(opts.get("keywords", "")), opts.get("base"), "force" in opts)
    if cmd == "check" and len(rest) == 2:
        return check(*rest)
    if cmd == "add-keywords" and len(rest) == 2:
        return add_keywords(rest[0], split(rest[1]))
    if cmd == "list":
        for p in profiles():
            print("%-14s %s%s | keywords: %s" % (p["id"], p["name"], " (learned)" if p.get("learned") else "", ", ".join(p["keywords"])))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
