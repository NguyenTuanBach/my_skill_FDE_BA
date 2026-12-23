---
name: test-case-writer
description: Write functional test cases for a tester/QA from requirements - use cases (FPT table or company 13-field table), user stories with acceptance criteria, business rules, system messages, screen field tables - with test data, steps, expected results and traceability, check that every flow, rule and message is covered, and export an Excel workbook ready for execution (status, tester, defect id, summary). Use for "viết test case", "tạo test case từ use case", "viết TC cho UC-01", "bộ test case", "ca kiểm thử", "test case Excel", "test coverage", "review test case", "test case còn thiếu gì", "UC đổi rồi, sửa test case", "write test cases from this SRS". Not for acceptance testing by business users (uat-plan), acceptance criteria (user-story-ac-writer), a test plan, or automated test code.
---

# Test case writer

A test case has value only when a tester who has never read the requirement can run it and say Pass or Fail without asking. So every case needs concrete data and an observable result, and every case comes from something the requirement says: if the requirement does not say what should happen, that is a question for the BA, not something to make up.

| File | Use |
|---|---|
| [references/derivation-guide.md](references/derivation-guide.md) | **How to derive cases** from each kind of requirement; techniques; how to write data and expected results |
| [references/example-requirement.md](references/example-requirement.md), [example-registry.md](references/example-registry.md), [example-testcases.md](references/example-testcases.md) | A small use case, its rules and messages, and the complete test case file |
| `scripts/testcases.py` | `items` (what must be tested), `check` (coverage and quality), `xlsx` (workbook) |

## Workflow

1. **Collect the requirement**: the use cases or stories, plus the texts of the rules and messages they cite. A Word SRS: import it with `srs-writer` first, which gives the use cases and the registers as Markdown. If only a one-line feature exists, there is nothing to derive from yet: say so and offer to write the use case or acceptance criteria first.
2. **List what must be tested**:
   `python scripts/testcases.py items <requirement.md|dir> [--uc UC-01,UC-02] [--registry <br.md> <msg.md>]`
   Pass the catalog file too when headings carry no UC id. Read the `NOTE` lines: they name text the script could not count, and gaps. For a layout it does not recognise, write the same table by hand, one row per behaviour the document states.
3. **Derive the cases** with the derivation guide: one use case or story at a time. Read the whole requirement, not only the item list; the list is the minimum.
4. **Write the file** in the format below, then check it:
   `python scripts/testcases.py check <testcases.md> --req <requirement> [--registry ...]`
   Fix every ERROR. A WARN is a judgement: fix it, or leave it and tell the user why. The script proves that each item is cited, not that the case tests it well: reread each case against its source.
5. **Export**: `python scripts/testcases.py xlsx <testcases.md> -o <name>.xlsx`
6. **Report**: number of cases, items covered, and the open questions the BA must answer. Those questions are often the most useful result.

For a large SRS, do one feature group per file and confirm the first group with the user before continuing, because style corrections are cheap then.

## File format

Name: `TC_<feature>.md`. Language: that of the requirement, unless the user asks otherwise; Vietnamese column names also work.

````markdown
# Test cases: <feature>

## Coverage items
| Item | Content | Rev |            <- output of `items`, pasted unchanged

## Test cases
### UC-01 Borrow Book                 <- one heading per use case or story = one group in Excel
| TC ID | Title | Type | Priority | Source | Preconditions | Test data | Steps | Expected result |

## Open questions
| # | Item | Question | Cases affected | Owner |
````

- **TC ID**: `TC-<UC or story number>-<nn>`, for example `TC-01-03`. Never reuse an id: results and defects point to it.
- **Type**: `Positive`, `Negative` or `Boundary`. **Priority**: `High`, `Medium` or `Low` (guide section 5).
- **Source**: ids from Coverage items, separated by commas (`UC-01.AF3a, BR-02`). A message counts as covered when its id appears in **Expected result**, which is where the tester sees it.
- `Rev` is a fingerprint of the requirement text; `check --req` uses it to find cases that are out of date.
- Line breaks in a cell: `<br>`; a literal `|`: `\|`.

## Reviewing or updating

- **Review existing cases** (Excel or Word): convert them to this format in a new file, add the Coverage items, run `check`, then review by hand. Report missing coverage first, wording last. Do not change the user's file.
- **The requirement changed**: run `check --req` against the new version. It lists changed, new and removed items with the cases to review. Update those cases and the rows of Coverage items, then export with `--results <old.xlsx>`: results are kept for unchanged cases, and changed ones go back to `Not run`.
- `xlsx` refuses to overwrite a workbook because it may hold test results. Use a new name; use `--force` only when the user says the old file can go.

## Other templates

If the project has its own test case template, `ba-gate` identifies or learns it. Keep this Markdown as the source (coverage can be checked), then fill a copy of the user's template instead of using `xlsx`, with their columns in their order.
