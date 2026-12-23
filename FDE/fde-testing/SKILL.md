---
name: fde-testing
description: Plan and run the testing of a customer solution with known-answer cases, including solutions that use AI/LLMs - one-page test plan, case set with the correct answer agreed by the customer, error classification, pass rate per success criterion with a go/no-go verdict (script), and detailed defect reports. Use for "kế hoạch kiểm thử", "test plan", "đánh giá chất lượng AI", "đánh giá LLM", "eval", "golden set", "bộ ca có đáp án", "phân loại lỗi", "tỷ lệ đạt", "chatbot trả lời đúng bao nhiêu", "đủ tốt để go-live chưa", "báo cáo lỗi", "bug report", "log bug". Not for detailed functional test cases derived from use cases (test-case-writer) or acceptance testing run by business users (uat-plan).
---

# FDE testing

The question is always "đủ tốt để dùng thật chưa?", and it can only be answered when the bar and the correct answers were agreed **before** the results were seen.

| File | Use |
|---|---|
| [references/case-guide.md](references/case-guide.md) | How to choose cases, write answers, classify errors, read the numbers. **Read it before writing cases** |
| [references/example-cases.md](references/example-cases.md) | Complete case file with results (invented customer) |
| [templates/test-plan.md](templates/test-plan.md) | One-page plan |
| [templates/cases.md](templates/cases.md) | Case file, readable by the script |
| [templates/defect-report.md](templates/defect-report.md) | One defect |
| `scripts/fde_check.py` | `score <cases.md>`: gaps, pass rates, verdict. `trace <brief.md> <cases.md>`: every SC has cases |

## Which skill does which test

| Need | Skill |
|---|---|
| Same input always gives the same output; must cover every flow, rule and message | `test-case-writer` |
| Output varies or is judged (AI answers, extraction, classification, matching), or one overall plan | this skill |
| The customer's own people accept the system | `uat-plan` |

A project often needs all three; the test plan says which part goes where.

## Workflow

1. **Get the bar** from the brief: each SC that testing can measure, with its threshold. No brief: ask what result would make the customer stop using it. SCs measured in use (time saved, adoption) go into the plan as measurements, not as cases.
2. **Write the plan** (one page).
3. **Build the cases**: start with real examples in the meeting minutes, then add the groups in the guide. Each needs an input, the correct answer, and who confirmed it. An answer you wrote yourself is `chờ duyệt` until the customer confirms.
4. **Fix the thresholds** in the case file before the first run. Changing one later needs a reason and an approver in the notes.
5. **Check, then run**:
   `python scripts/fde_check.py trace <brief.md> <cases.md>`
   Run each case on the real build and paste the real output. Never fill "Kết quả thực tế" from what the system should do, and never mark a case you did not run.
6. **Score**: `python scripts/fde_check.py score <cases.md>`. Exit code 0 = GO, 1 = NO-GO or incomplete, 2 = unreadable file.
7. **Classify every failure**, fix the largest group first, then rerun **all** cases: a fix for one often breaks another.
8. **Report** in this order: verdict, failures by type with one real example, what is still untested.

The script only counts. It cannot tell whether a case is worth having or a "Có" was deserved: reread the failures and a sample of the passes. It also does not see defect reports, so add open Critical and High defects to the decision yourself.

## Defects

One defect, one report, written so that a developer can reproduce it without asking. For AI errors, attach the input, the full output, the version of the model and prompt, and how many of 5 reruns fail: "đôi khi sai" is not reproducible. Every real defect becomes a new case, so it cannot return unnoticed.

## Rules

- Test data: mask personal data. Do not send customer data to an outside AI service without their permission.
- When an AI grades answers, compare its verdicts with a person's on 20 cases first, and say in the report who graded.
- A passing case set is evidence about those cases, not a guarantee. State the number of cases beside every percentage.
