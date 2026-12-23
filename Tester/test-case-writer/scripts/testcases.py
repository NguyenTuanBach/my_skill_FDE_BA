#!/usr/bin/env python3
"""Test cases from requirements: list what must be tested, check the coverage, export to Excel.

  python testcases.py items <req.md|dir> [...] [--uc UC-01,UC-02] [--registry br.md msg.md]
        coverage items found in use cases (FPT table, company 13-field table) and user stories (AC1, AC2 ...)
  python testcases.py check <testcases.md> [--req <req.md|dir> ...] [--uc ...] [--registry ...]
        quality of the cases + every item covered; with --req also: did the requirement change since?
  python testcases.py xlsx <testcases.md> -o <out.xlsx> [--results <old.xlsx>] [--force]
        workbook for execution; --results carries over the results of cases that did not change

items and check use the standard library; xlsx needs openpyxl. Input files are only read. Exit 0 = pass, 1 = errors.
"""
import hashlib
import os
import re
import sys

UC_ID = r"UC-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*"
RULE_ID = r"\b(?:BR-\d+|MSG\d+)\b"
OPTIONAL = {"PRE"}
COLUMNS = {"id": ("tc id", "test case id", "id", "mã tc", "mã test case"), "title": ("title", "test case", "tiêu đề", "tên test case"),
           "type": ("type", "loại"), "priority": ("priority", "mức ưu tiên", "ưu tiên"), "source": ("source", "nguồn"),
           "pre": ("preconditions", "precondition", "tiền điều kiện"), "data": ("test data", "dữ liệu test", "dữ liệu kiểm thử"),
           "steps": ("steps", "test steps", "các bước", "bước thực hiện"),
           "expected": ("expected result", "expected results", "kết quả mong đợi")}
TYPES = {"positive": "Positive", "negative": "Negative", "boundary": "Boundary", "tích cực": "Positive", "tiêu cực": "Negative", "biên": "Boundary"}
PRIORITIES = {"high", "medium", "low", "cao", "trung bình", "thấp"}
VAGUE_RESULT = re.compile(r"(?i)\b(works? (correctly|properly|fine|well)|as expected|as designed|correct(ly)? (result|displayed)|no (errors?|problems?)( occurs?)?|successfully)\b|như mong đợi|hoạt động (đúng|bình thường|tốt)|thành công|không (có )?lỗi")
VAGUE_DATA = re.compile(r"(?i)\b((in)?valid|correct|wrong|some|any|appropriate) (data|values?|inputs?|information|file|account|credentials)\b|dữ liệu (không )?hợp lệ|dữ liệu (đúng|sai)|thông tin (không )?hợp lệ")
LIMIT = re.compile(r"(?i)\b(at (least|most)|no more than|no less than|up to|maximum|minimum|max|min|between|exceeds?|fewer than|more than|less than|within|limit(ed)?|older than|tối đa|tối thiểu|ít nhất|không quá|từ \d+ đến)\b|[<>≤≥]")


# ---------- reading ----------
def text_of(path):
    return open(path, encoding="utf-8-sig").read()


def expand(paths):
    out = []
    for p in paths:
        if os.path.isdir(p):
            out += sorted(os.path.join(r, f) for r, _, fs in os.walk(p) for f in fs if f.lower().endswith(".md"))
        elif os.path.exists(p):
            if not p.lower().endswith((".md", ".txt")):
                raise SystemExit("%s: convert it to Markdown first (srs-writer imports a Word SRS)" % p)
            out.append(p)
        else:
            raise SystemExit("file not found: %s" % p)
    return out


def cells(line):
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") and not s.endswith("\\|") else s
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s)]


def tables(text):
    """[(nearest heading, [rows])]; separator rows are dropped."""
    out, head, cur = [], "", []
    for line in text.split("\n") + [""]:
        s = line.strip()
        if s.startswith("|"):
            if not re.match(r"^\|[\s:|-]+$", s):
                cur.append(cells(s))
            continue
        if cur:
            out.append((head, cur))
            cur = []
        if s.startswith("#"):
            head = s.lstrip("# ").strip()
    return out


def clean(t):
    return re.sub(r"\s+", " ", re.sub(r"<br\s*/?>", " ", t).replace("**", "")).strip()


def lines_of(cell):
    return [x.strip() for x in re.split(r"<br\s*/?>", cell) if x.strip()]


def rev(t):
    return hashlib.sha1(clean(t).lower().encode("utf-8")).hexdigest()[:6]


# ---------- requirements -> items ----------
def uc_blocks(text):
    """Each use case as (heading, {label: cell}, kind). A block starts at 'Primary Actors' (FPT) or 'Use Case ID' (company)."""
    out, head = [], ""
    for line in text.split("\n"):
        s = line.strip()
        if s.startswith("#"):
            head = s.lstrip("# ").strip()
        elif s.startswith("|"):
            c = cells(s)
            m = re.match(r"\*\*(.+?)\*\*$", c[0])
            lab = m.group(1).strip(" :").lower() if m else ""
            lab = re.sub(r"\s*\((optional)\)", "", lab)
            if lab == "primary actors":
                out.append((head, {}, "fpt"))
            elif lab == "use case id":
                out.append((head, {}, "company"))
            if out and lab and len(c) > 1 and lab not in out[-1][1]:
                out[-1][1][lab] = c[1]
    return out


def split_titled(cell, pattern):
    """A cell with bold titles -> [(match, body)], plus the text that sits before the first title."""
    blocks, before = [], []
    for ln in lines_of(cell):
        m = re.match(pattern, ln)
        if m:
            blocks.append((m, []))
        elif blocks:
            blocks[-1][1].append(ln)
        else:
            before.append(ln)
    return blocks, " ".join(before)


def read_requirements(paths, registry, only=None):
    """-> (items, notes). An item is a dict: id, kind, uc, content, rev."""
    files, items, notes = expand(paths), [], []
    texts = [text_of(f) for f in files]
    catalog, rules = {}, {}
    for t in texts:
        for _, rows in tables(t):
            for r in rows:
                if len(r) >= 2 and re.fullmatch(UC_ID, r[0].strip("* ")):
                    catalog.setdefault(clean(r[1]).lower(), r[0].strip("* "))
    for f in expand(registry):
        for _, rows in tables(text_of(f)):
            for r in rows:
                i = next((k for k, c in enumerate(r[:3]) if re.fullmatch(RULE_ID, c.strip("* "))), None)
                if i is not None and len(r) > i + 1:
                    rules[r[i].strip("* ")] = " | ".join(r[i + 1:])

    def add(iid, kind, uc, content, full=None):
        items.append({"id": iid, "kind": kind, "uc": uc, "content": clean(content), "rev": rev(full or content)})

    seen, cited = set(), {}
    for t in texts:
        for head, b, kind in uc_blocks(t):
            name = clean(b.get("use case name", "")) or re.sub(r"^(?:%s|\d+(?:\.\d+)*)\s*[:.-]?\s*" % UC_ID, "", head).strip(" :-—")
            m = re.search(UC_ID, clean(b.get("use case id", "")) if kind == "company" else head)
            uc = m.group(0) if m else catalog.get(name.lower())
            if not uc:
                num = re.match(r"\d+(?:\.\d+)*", head)
                uc = "UC-" + (num.group(0).replace(".", "-") if num else re.sub(r"\W+", "-", name.lower()).strip("-")[:30])
                if not only:
                    notes.append("'%s' has no UC id in its heading or in a catalog given to this command: using %s" % (name, uc))
            if only and uc not in only:
                continue
            if uc in seen:
                notes.append("%s appears twice: only the first one is used" % uc)
                continue
            seen.add(uc)
            for k, x in enumerate(lines_of(b.get("preconditions", "")), 1):
                if clean(x).lower().strip(". ") not in ("none", "n/a", "-"):
                    add("%s.PRE%d" % (uc, k), "PRE", uc, re.sub(r"^\d+\.\s*", "", x))
            flow = b.get("normal flow") or b.get("normal course of events") or ""
            n = len([x for x in lines_of(flow) if re.match(r"\d+\.\s", x)])
            if n:
                add("%s.NF" % uc, "NF", uc, "%s: normal flow, %d steps" % (name, n), flow)
            else:
                notes.append("%s: no numbered normal flow found" % uc)
            if kind == "fpt":
                alt = b.get("alternative flow", "")
                blocks, before = split_titled(alt, r"^\**\s*Step\s*(\d+)\s*[_\u2013\u2014:-]\s*(.*?)\**\s*$")
                used = {}
                for m, body in blocks:
                    k = used[m.group(1)] = used.get(m.group(1), 0) + 1
                    letter = chr(96 + k) if k <= 26 else "z%d" % k
                    add("%s.AF%s%s" % (uc, m.group(1), letter), "AF", uc, "Step %s: %s" % (m.group(1), m.group(2)), m.group(0) + " " + " ".join(body))
                if before and clean(before).lower().strip(". ") not in ("none", "n/a", "-"):
                    notes.append("%s: text in Alternative Flow without a 'Step N_<condition>' title is not counted: '%s...'" % (uc, clean(before)[:60]))
            else:
                for lab, code in (("alternative courses", "AC"), ("exceptions", "EX")):
                    blocks, before = split_titled(b.get(lab, ""), r"^\**\s*(?:%s)\.%s\.?(\d+)\s*[:.-]?\s*(.*?)\**\s*$" % (UC_ID, code))
                    for m, body in blocks:
                        add("%s.%s.%s" % (uc, code, m.group(1)), code, uc, m.group(2), m.group(0) + " " + " ".join(body))
                    if before and clean(before).lower().strip(". ") not in ("none", "n/a", "-"):
                        notes.append("%s: text in %s without a '%s.%s.n' title is not counted: '%s...'" % (uc, lab, uc, code, clean(before)[:60]))
                if clean(b.get("special requirements", "")):
                    notes.append("%s has Special Requirements (non-functional): they need performance/security tests, not these cases" % uc)
            for k, x in enumerate(lines_of(b.get("postconditions", "")), 1):
                add("%s.POST%d" % (uc, k), "POST", uc, re.sub(r"^\d+\.\s*", "", x))
            whole = " ".join(b.values())
            for c in re.findall(RULE_ID, whole):
                cited.setdefault(c, uc)
            q = sorted(set(re.findall(r"MSG\?+|BR-\?+|\bTBD-\d+", whole)))
            if q:
                notes.append("%s still has %s: where it decides an expected result, put it in Open questions" % (uc, ", ".join(q)))
        # user stories
        us = ""
        story = {}
        for ln in t.split("\n"):
            s = ln.strip().strip("#").strip()
            m = re.match(r"\**\s*(US-[\w-]*\w)\**\s*[:.\-–]", s)
            if m and not ln.strip().startswith("|"):
                us = m.group(1)
            m = re.match(r"[-*\s]*\**\s*AC\s*[-.]?\s*(\d+)\s*[:.\-–]\s*(.*?)\**\s*$", s)
            if m and not ln.strip().startswith("|"):
                key = "%s.AC%s" % (us or "US", m.group(1))
                story[key] = {"uc": us or "US", "title": m.group(2), "body": [m.group(2)]}
                last = key
            elif story and s and re.match(r"[-*\s]*\**(Given|When|Then|And|But)\b", s, re.I):
                story[last]["body"].append(s)
        for key, v in story.items():
            if (not only or v["uc"] in only) and not any(i["id"] == key for i in items):
                add(key, "AC", v["uc"], v["title"], " ".join(v["body"]))
    for c in sorted(cited, key=lambda x: (x[:2], int(re.search(r"\d+", x).group(0)))):
        if registry and c not in rules:
            notes.append("%s is cited but not in the registry" % c)
        items.append({"id": c, "kind": c[:2] if c.startswith("BR") else "MSG", "uc": "Rules and messages",
                      "content": clean(rules[c]) if c in rules else "(text not given: pass --registry)", "rev": rev(rules[c]) if c in rules else "-"})
    if only and set(only) - {i["uc"] for i in items}:
        notes.append("not found: %s" % ", ".join(sorted(set(only) - {i["uc"] for i in items})))
    return items, notes


def show_items(paths, registry, only):
    items, notes = read_requirements(paths, registry, only)
    if not items:
        for n in notes:
            print("NOTE " + n)
        print("no use case or acceptance criterion recognised: write the coverage items table by hand (Item | Content | Rev, with Rev '-')")
        return 1
    print("| Item | Content | Rev |\n|---|---|---|")
    for i in items:
        print("| %s | %s | %s |" % (i["id"], i["content"].replace("|", "\\|"), i["rev"]))
    kinds = {}
    for i in items:
        kinds[i["kind"]] = kinds.get(i["kind"], 0) + 1
    print("\n%d items: %s" % (len(items), ", ".join("%s %d" % k for k in kinds.items())))
    for n in notes:
        print("NOTE " + n)
    return 0


# ---------- test case file ----------
def read_cases(path):
    """-> (cases, ledger {item: {content, rev}}, open questions rows)"""
    cases, ledger, questions = [], {}, []
    for head, rows in tables(text_of(path)):
        labels = [re.sub(r"[*:]", "", c).strip().lower() for c in rows[0]]
        if labels[:1] == ["item"] and "content" in labels:
            for r in rows[1:]:
                ledger[r[0].strip("* `")] = {"content": r[1] if len(r) > 1 else "", "rev": r[2].strip() if len(r) > 2 else "-"}
            continue
        idx = {k: next((i for i, l in enumerate(labels) if l in names), None) for k, names in COLUMNS.items()}
        if idx["steps"] is not None and idx["expected"] is not None:
            miss = [k for k, v in idx.items() if v is None]
            for r in rows[1:]:
                c = {k: (r[i].strip() if i is not None and i < len(r) else "") for k, i in idx.items()}
                c.update(group=head, missing=miss, width=(len(r), len(labels)), sources=[x.strip("` ") for x in re.split(r"[,;]|<br\s*/?>", c["source"]) if x.strip()])
                cases.append(c)
        elif "question" in " ".join(labels) or "câu hỏi" in " ".join(labels):
            questions.append(rows)
    return cases, ledger, questions


def coverage(cases, ledger):
    cov = {i: [] for i in ledger}
    for c in cases:
        for s in c["sources"]:
            if s in cov:
                cov[s].append(c)
        for m in set(re.findall(r"\bMSG\d+\b", c["expected"])):
            if m in cov and c not in cov[m]:
                cov[m].append(c)
    return cov


def kind_of(item):
    m = re.match(r"(BR|MSG)", item) or re.search(r"\.(NF|AF|AC|EX|POST|PRE)", item)
    return m.group(1) if m else "OTHER"


def check(path, req, registry, only):
    cases, ledger, questions = read_cases(path)
    errs, warns = [], []
    if not cases:
        print("ERROR no test case table found (it needs the columns Steps and Expected result)")
        return 1
    if req:
        if not only and ledger:                     # compare the use cases this file is about, name the others
            mine = {k.split(".")[0] for k in ledger if kind_of(k) not in ("BR", "MSG")}
            rest = sorted({i["uc"] for i in read_requirements(req, registry)[0] if i["kind"] not in ("BR", "MSG")} - mine)
            if rest:
                print("NOTE not part of this file: %s" % ", ".join(rest))
            only = sorted(mine)
        now, notes = read_requirements(req, registry, only)
        for n in notes:
            print("NOTE " + n)
        now = {i["id"]: i for i in now}
        cov = coverage(cases, ledger)
        for k, i in now.items():
            if k not in ledger:
                errs.append("%s is in the requirement but not in Coverage items: %s" % (k, i["content"][:80]))
            elif ledger[k]["rev"] != "-" and i["rev"] != "-" and i["rev"] != ledger[k]["rev"]:
                errs.append("%s changed since the cases were written (%s): review %s, then update its row" % (k, i["content"][:60], ", ".join(c["id"] for c in cov[k]) or "its cases"))
        for k in ledger:
            if k not in now:
                errs.append("%s is no longer in the requirement: remove it and review its cases" % k)
    if not ledger:
        errs.append("no Coverage items table: paste the output of 'items', so coverage can be proved")
    miss = cases[0]["missing"]
    if miss:
        errs.append("test case table has no column for: %s" % ", ".join(COLUMNS[k][0] for k in miss))
    ids, same = {}, {}
    for c in cases:
        tc = c["id"] or "(no id)"
        if c["width"][0] != c["width"][1]:
            errs.append("%s has %d cells, the header has %d: a '|' inside a cell must be written \\|" % (tc, *c["width"]))
            continue
        if tc in ids:
            errs.append("%s is used twice" % tc)
        ids[tc] = c
        for k in COLUMNS:
            if not c[k] and k not in miss:
                errs.append("%s: %s is empty%s" % (tc, COLUMNS[k][0], " (write None if nothing is needed)" if k in ("pre", "data") else ""))
        if c["type"] and c["type"].lower() not in TYPES:
            errs.append("%s: type '%s' is not Positive, Negative or Boundary" % (tc, c["type"]))
        if c["priority"] and c["priority"].lower() not in PRIORITIES:
            errs.append("%s: priority '%s' is not High, Medium or Low" % (tc, c["priority"]))
        for s in c["sources"]:
            if ledger and s not in ledger:
                errs.append("%s: source %s is not in Coverage items" % (tc, s))
        if c["steps"] and not all(re.match(r"\d+\.\s", x) for x in lines_of(c["steps"])[:1]):
            warns.append("%s: number the steps (1. ... <br>2. ...)" % tc)
        if VAGUE_RESULT.search(c["expected"]) and len(clean(c["expected"]).split()) < 14:
            warns.append("%s: expected result cannot be judged pass or fail ('%s'): say what is displayed and what is stored" % (tc, clean(c["expected"])[:60]))
        if VAGUE_DATA.search(c["data"]) and not re.search(r"\d|\"|'|=|\.\w{2,4}\b", c["data"]):
            warns.append("%s: test data is not concrete ('%s'): give the actual value" % (tc, clean(c["data"])[:50]))
        key = tuple(clean(c[k]).lower() for k in ("pre", "data", "steps"))
        if key in same:
            warns.append("%s repeats %s (same preconditions, data and steps): merge them" % (tc, same[key]))
        same.setdefault(key, tc)
    cov = coverage(cases, ledger)
    required = [k for k in ledger if kind_of(k) not in OPTIONAL]
    asked = " ".join(" ".join(r) for q in questions for r in q)
    for k in required:
        if not cov[k]:
            hint = "no expected result shows it" if kind_of(k) == "MSG" else "no case has it as Source"
            if re.search(r"(?<![\w.])%s(?!\w)" % re.escape(k), asked):
                warns.append("%s is not covered, listed in Open questions: %s" % (k, clean(ledger[k]["content"])[:70]))
            else:
                errs.append("%s is not covered, %s: %s" % (k, hint, clean(ledger[k]["content"])[:70]))
    for k in required:
        if kind_of(k) == "BR" and cov[k]:
            kinds = {TYPES.get(c["type"].lower()) for c in cov[k]}
            if LIMIT.search(ledger[k]["content"]) and "Boundary" not in kinds:
                warns.append("%s has a limit but no Boundary case: test the value at the limit and the one just past it" % k)
            elif len(kinds) == 1 and "Boundary" not in kinds:
                warns.append("%s is tested only by %s cases: add the other side, or note why it does not exist" % (k, kinds.pop()))
    for m in errs:
        print("ERROR " + m)
    for m in warns:
        print("WARN  " + m)
    done = sum(bool(cov[k]) for k in required)
    count = {}
    for c in cases:
        t = TYPES.get(c["type"].lower(), "?")
        count[t] = count.get(t, 0) + 1
    print("%s - %d case(s) (%s) | items covered %d/%d | %d error(s), %d warning(s)" % (
        "FAIL" if errs else "PASS", len(cases), ", ".join("%s %d" % x for x in count.items()), done, len(required), len(errs), len(warns)))
    return 1 if errs else 0


# ---------- Excel ----------
RESULT_COLS = ["Actual result", "Status", "Tester", "Date", "Defect ID"]
STATUSES = ["Not run", "Pass", "Fail", "Blocked"]


def old_results(path):
    import openpyxl
    ws = openpyxl.load_workbook(path)["Test cases"]
    head = {c.value: i for i, c in enumerate(ws[1])}
    out = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[head["TC ID"]]:
            out[r[head["TC ID"]]] = (tuple(str(r[head[k]] or "") for k in ("Preconditions", "Test data", "Steps", "Expected result")), [r[head[k]] for k in RESULT_COLS])
    return out


def xlsx(path, out, results, force):
    try:
        import openpyxl
        from openpyxl.formatting.rule import CellIsRule
        from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
        from openpyxl.worksheet.datavalidation import DataValidation
    except ImportError:
        raise SystemExit("xlsx needs openpyxl: python -m pip install openpyxl")
    if os.path.exists(out) and not force:
        raise SystemExit("%s exists and may hold test results: write to a new name (with --results %s to carry them over), or --force" % (out, out))
    cases, ledger, questions = read_cases(path)
    if not cases:
        raise SystemExit("no test case table found in %s" % path)
    old = old_results(results) if results else {}
    wb = openpyxl.Workbook()
    summary, ws, tr = wb.active, wb.create_sheet("Test cases"), wb.create_sheet("Traceability")
    summary.title = "Summary"
    line = Side(style="thin", color="BFBFBF")
    border = Border(left=line, right=line, top=line, bottom=line)

    def fill(sheet, rows, widths, first=1):
        for i, r in enumerate(rows, first):
            for j, v in enumerate(r, 1):
                c = sheet.cell(i, j)
                c.value = v
                if isinstance(v, str) and v.startswith("=") and not v.startswith("=\u200b"):
                    c.data_type = "s"            # test data such as '=1+1' is text, not a formula
                c.border, c.alignment = border, Alignment(wrap_text=True, vertical="top")
                if i == first:
                    c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F4E78")
        for j, w in enumerate(widths, 1):
            sheet.column_dimensions[openpyxl.utils.get_column_letter(j)].width = w

    cell = lambda t: "\n".join(x.replace("**", "").replace("`", "") for x in lines_of(t))
    rows, kept, reset = [["Group", "TC ID", "Title", "Type", "Priority", "Source", "Preconditions", "Test data", "Steps", "Expected result"] + RESULT_COLS], 0, []
    for c in cases:
        body = [cell(c[k]) for k in ("pre", "data", "steps", "expected")]
        res = ["", "Not run", "", "", ""]
        if c["id"] in old:
            if old[c["id"]][0] == tuple(body):
                res, kept = old[c["id"]][1], kept + 1
            elif old[c["id"]][1][1] not in (None, "", "Not run"):
                reset.append(c["id"])
        rows.append([c["group"], c["id"], cell(c["title"]), c["type"], c["priority"], cell(c["source"].replace(",", "<br>"))] + body + res)
    fill(ws, rows, [22, 13, 32, 10, 10, 17, 32, 32, 46, 46, 30, 10, 14, 12, 12])
    ws.freeze_panes = "D2"
    ws.auto_filter.ref = ws.dimensions
    last = len(rows)
    dv = DataValidation(type="list", formula1='"%s"' % ",".join(STATUSES), allow_blank=False)
    ws.add_data_validation(dv)
    dv.add("L2:L%d" % last)
    for s, color in (("Pass", "C6EFCE"), ("Fail", "FFC7CE"), ("Blocked", "FFEB9C")):
        ws.conditional_formatting.add("L2:L%d" % last, CellIsRule(operator="equal", formula=['"%s"' % s], fill=PatternFill("solid", bgColor=color)))
    for r in range(2, last + 1):
        ws.cell(r, 14).number_format = "yyyy-mm-dd"

    title = next((l.lstrip("# ").strip() for l in text_of(path).split("\n") if l.startswith("# ")), "Test cases")
    summary["A1"] = title
    summary["A1"].font = Font(bold=True, size=14)
    groups = list(dict.fromkeys(c["group"] for c in cases))
    fill(summary, [["Group", "Total"] + STATUSES + ["Pass rate"]] + [[g] + [None] * 6 for g in groups] + [["Total"] + [None] * 6], [44, 9, 9, 9, 9, 9, 11], first=3)
    end = 3 + len(groups)
    for r in range(4, end + 2):
        total = r == end + 1
        summary.cell(r, 2).value = "=SUM(B4:B%d)" % end if total else "=COUNTIF('Test cases'!$A$2:$A$%d,A%d)" % (last, r)
        for j in range(3, 7):
            col = "CDEF"[j - 3]
            summary.cell(r, j).value = "=SUM(%s4:%s%d)" % (col, col, end) if total else "=COUNTIFS('Test cases'!$A$2:$A$%d,$A%d,'Test cases'!$L$2:$L$%d,%s$3)" % (last, r, last, col)
        summary.cell(r, 7).value = "=IF(B%d=0,0,D%d/B%d)" % (r, r, r)
        summary.cell(r, 7).number_format = "0%"
        if total:
            for j in range(1, 8):
                summary.cell(r, j).font = Font(bold=True)

    cov = coverage(cases, ledger)
    fill(tr, [["Item", "Content", "Test cases"]] + [[k, cell(v["content"]), ", ".join(c["id"] for c in cov[k]) or ("optional" if kind_of(k) in OPTIONAL else "NOT COVERED")] for k, v in ledger.items()], [18, 80, 40])
    tr.freeze_panes = "A2"
    if questions:
        q = wb.create_sheet("Open questions")
        fill(q, [[cell(c) for c in r] for r in questions[0]] + [[cell(c) for c in r] for t in questions[1:] for r in t[1:]], [8, 22, 60, 40, 20])
        q.freeze_panes = "A2"
    for sheet in wb:
        sheet.page_setup.orientation, sheet.page_setup.fitToWidth, sheet.page_setup.fitToHeight = "landscape", 1, 0
        sheet.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    wb.save(out)
    print("saved %s: %d cases, %d items" % (out, len(cases), len(ledger)))
    if results:
        gone = [k for k in old if k not in {c["id"] for c in cases}]
        print("results kept: %d%s%s" % (kept, " | changed, run again: " + ", ".join(reset) if reset else "", " | no longer in the file: " + ", ".join(gone) if gone else ""))
    return 0


def main(argv):
    for st in (sys.stdout, sys.stderr):
        st.reconfigure(encoding="utf-8")
    args, opts, cur = [], {}, None
    for a in argv[1:]:
        if a == "--force":
            opts["force"], cur = True, None
        elif a.startswith("--") or a == "-o":
            cur = a.lstrip("-")
            if cur not in ("req", "registry", "uc", "results", "o"):
                raise SystemExit("unknown option %s" % a)
            opts.setdefault(cur, [])
        elif cur in ("req", "registry") or (cur and not opts[cur]):
            opts[cur].append(a)
        else:
            args.append(a)
    only = [x.strip() for x in opts.get("uc", [""])[0].split(",") if x.strip()] if opts.get("uc") else None
    cmd, rest = (args[0] if args else ""), args[1:]
    if cmd == "items" and rest:
        return show_items(rest, opts.get("registry", []), only)
    if cmd in ("check", "xlsx") and rest and not os.path.exists(rest[0]):
        raise SystemExit("file not found: %s" % rest[0])
    if cmd == "check" and rest:
        return check(rest[0], opts.get("req", []), opts.get("registry", []), only)
    if cmd == "xlsx" and rest and opts.get("o"):
        return xlsx(rest[0], opts["o"][0], (opts.get("results") or [None])[0], opts.get("force"))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
