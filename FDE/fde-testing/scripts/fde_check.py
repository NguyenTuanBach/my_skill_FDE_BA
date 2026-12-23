#!/usr/bin/env python3
"""Check and score a known-answer case file (see templates/cases.md). Standard library only; files are only read.

  python fde_check.py score <cases.md>              gaps, pass rate per criterion and group, errors, GO / NO-GO
  python fde_check.py trace <brief.md> <cases.md>   every success criterion of the brief has cases, and back

Exit code: 0 = GO / nothing missing, 1 = NO-GO, incomplete or something missing, 2 = file cannot be read.
"""
import re
import sys
import unicodedata

COLS = {"id": ("ma", "id"), "group": ("nhom", "group"), "sc": ("tieu chi", "criterion", "sc"),
        "must": ("bat buoc", "must pass", "must"), "input": ("dau vao", "input"),
        "expected": ("dap an dung", "expected"), "approver": ("nguoi duyet dap an", "approved by"),
        "actual": ("ket qua thuc te", "actual"), "ok": ("dat", "pass"), "error": ("loai loi", "error type")}
YES = {"co", "yes", "y", "dat", "pass"}
NO = {"khong", "no", "n", "truot", "fail"}
NOT_RUN = {"", "chua chay", "not run", "-"}
SC = re.compile(r"\bSC-\d+\b")


def plain(t):
    t = unicodedata.normalize("NFD", t.lower().replace("đ", "d"))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[*_`]", "", t)).strip()


def blank(t):
    """Empty, a template placeholder, or explicitly pending."""
    return not t.strip() or bool(re.fullmatch(r"<[^>]*>", t.strip())) or "can xac nhan" in plain(t)


def read(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        print("ERROR: cannot read %s: %s" % (path, e))
        raise SystemExit(2)


def tables(text):
    """Every Markdown table as (header cells, rows)."""
    out, block = [], []
    for line in text.splitlines() + [""]:
        s = line.strip()
        if s.startswith("|"):
            s = s[1:-1] if s.endswith("|") and not s.endswith("\\|") else s[1:]
            block.append([c.replace("\\|", "|").strip() for c in re.split(r"(?<!\\)\|", s)])
        elif block:
            if len(block) > 1 and all(re.fullmatch(r":?-+:?", c) for c in block[1]):
                out.append((block[0], block[2:]))
            block = []
    return out


def load_cases(path):
    limits, cases, problems = {}, [], []
    for head, rows in tables(read(path)):
        names = [plain(h) for h in head]
        if len(names) > 1 and names[0] in COLS["sc"] and names[1].startswith(("nguong", "threshold")):
            for r in rows:
                m, n = SC.search(r[0]), re.search(r"\d+(?:[.,]\d+)?", r[1] if len(r) > 1 else "")
                value = float(n.group(0).replace(",", ".")) if n else 0
                if m and 0 < value <= 100:
                    limits[m.group(0)] = value
                else:
                    problems.append("threshold row not understood: %s" % " | ".join(r))
            continue
        idx = {k: next((names.index(a) for a in al if a in names), None) for k, al in COLS.items()}
        if None in (idx["id"], idx["expected"], idx["ok"]):
            continue
        for r in rows:
            if len(r) != len(head):
                problems.append("%s: %d cells instead of %d, row ignored (write a literal | as \\|)" % (r[0] or "?", len(r), len(head)))
            else:
                cases.append({k: (r[i] if i is not None else "") for k, i in idx.items()})
    if not cases:
        for p in problems:
            print("  - " + p)
        print("ERROR: no case found in %s (need a table with the columns Mã, Đáp án đúng, Đạt)" % path)
        raise SystemExit(2)
    return limits, cases, problems


def state(case):
    v = plain(case["ok"])
    return "pass" if v in YES else "fail" if v in NO else "not run" if v in NOT_RUN else "?"


def find_problems(cases, limits):
    out, seen = [], set()
    for c in cases:
        cid, st = c["id"] or "?", state(c)
        if cid in seen:
            out.append("%s: duplicate id" % cid)
        seen.add(cid)
        if blank(c["input"]):
            out.append("%s: no input" % cid)
        if blank(c["expected"]):
            out.append("%s: no expected answer" % cid)
        if blank(c["approver"]) or "cho duyet" in plain(c["approver"]):
            out.append("%s: expected answer not approved yet" % cid)
        if not SC.search(c["sc"]):
            out.append("%s: no success criterion (SC-xx)" % cid)
        if plain(c["must"]) not in YES | NO:
            out.append("%s: 'Bắt buộc' must be Có or Không" % cid)
        if st == "?":
            out.append("%s: 'Đạt' must be Có, Không or Chưa chạy, not '%s'" % (cid, c["ok"]))
        if st in ("pass", "fail") and blank(c["actual"]):
            out.append("%s: marked %s without an actual result" % (cid, st))
        if st == "fail" and not re.fullmatch(r"E[1-7]", c["error"].strip()):
            out.append("%s: failed but has no error type E1-E7" % cid)
        if st == "pass" and c["error"].strip() not in ("", "-"):
            out.append("%s: passed but has error type %s" % (cid, c["error"].strip()))
    used = sorted({s for c in cases for s in SC.findall(c["sc"])})
    out += ["%s: cases but no threshold" % s for s in used if s not in limits]
    out += ["%s: threshold but no case" % s for s in limits if s not in used]
    return out


def score(path):
    limits, cases, problems = load_cases(path)
    problems += find_problems(cases, limits)
    run = [c for c in cases if state(c) in ("pass", "fail")]
    pending = len(cases) - len(run)
    passed = lambda some: sum(state(c) == "pass" for c in some)
    print("CASES: %d, run %d, passed %d, not run %d" % (len(cases), len(run), passed(run), pending))

    below = []
    print("BY CRITERION (cases run):")
    for s in sorted({s for c in cases for s in SC.findall(c["sc"])}):
        mine = [c for c in run if s in SC.findall(c["sc"])]
        if not mine:
            print("  %s  not run" % s)
            continue
        rate, limit = 100.0 * passed(mine) / len(mine), limits.get(s)
        verdict = "no threshold" if limit is None else "threshold %g%%  %s" % (limit, "BELOW" if rate < limit else "ok")
        if limit is not None and rate < limit:
            below.append(s)
        few = "  (few cases: one case = %.0f points)" % (100.0 / len(mine)) if len(mine) < 20 else ""
        print("  %s  %d/%d = %.1f%%  %s%s" % (s, passed(mine), len(mine), rate, verdict, few))

    print("BY GROUP (passed/run):")
    for g in dict.fromkeys(c["group"] or "?" for c in cases):
        mine = [c for c in run if (c["group"] or "?") == g]
        print("  %s: %d/%d" % (g, passed(mine), len(mine)))

    fails = [c for c in run if state(c) == "fail"]
    kinds = {}
    for c in fails:
        kinds.setdefault(c["error"].strip() or "unclassified", []).append(c["id"])
    if kinds:
        print("FAILURES BY TYPE:")
        for k, ids in sorted(kinds.items(), key=lambda x: (-len(x[1]), x[0])):
            print("  %s: %d (%s)" % (k, len(ids), ", ".join(ids)))
    if problems:
        print("TO FIX:")
        for p in problems:
            print("  - " + p)

    must = [c["id"] for c in fails if plain(c["must"]) in YES]
    why = (["must-pass case failed: " + ", ".join(must)] if must else []) + (["below threshold: " + ", ".join(below)] if below else [])
    if why:
        print("VERDICT: NO-GO (%s)" % "; ".join(why))
        return 1
    if pending or problems:
        print("VERDICT: INCOMPLETE (%d not run, %d to fix)" % (pending, len(problems)))
        return 1
    print("VERDICT: GO on these %d cases" % len(cases))
    return 0


def trace(brief, path):
    want, holes = {}, []
    for head, rows in tables(read(brief)):
        if len(head) < 2 or plain(head[0]) not in COLS["id"]:
            continue
        for r in rows:
            m = SC.fullmatch(r[0].strip("*` "))
            if m:
                want[m.group(0)] = r[1] if len(r) > 1 else ""
                holes += ["%s: '%s' is not filled in" % (m.group(0), h) for h, v in zip(head, r) if blank(v)]
    if not want:
        print("ERROR: no SC-xx table found in %s" % brief)
        return 2
    count = {}
    for c in load_cases(path)[1]:
        for s in set(SC.findall(c["sc"])):
            count[s] = count.get(s, 0) + 1
    for s, name in want.items():
        print("  %s  %3d cases  %s" % (s, count.get(s, 0), name))
    missing = [s for s in want if s not in count]
    unknown = sorted(s for s in count if s not in want)
    if missing:
        print("NO CASES: %s. Fine only if the test plan measures it another way (in use, UAT)" % ", ".join(missing))
    if unknown:
        print("NOT IN THE BRIEF: %s" % ", ".join(unknown))
    for h in holes:
        print("BRIEF: " + h)
    return 1 if missing or unknown or holes else 0


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    if len(argv) == 2 and argv[0] == "score":
        return score(argv[1])
    if len(argv) == 3 and argv[0] == "trace":
        return trace(argv[1], argv[2])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
