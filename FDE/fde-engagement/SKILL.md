---
name: fde-engagement
description: Run a customer project the forward deployed engineer (FDE) way - decide whether to take it, write the one-page project brief with measurable success criteria and an explicit out-of-scope list, know which phase the project is in and the smallest document that phase needs, write the weekly customer report, and close with a results readout and a list of what to reuse. Use for "brief dự án", "tóm tắt dự án một trang", "FDE", "dự án khách hàng bắt đầu từ đâu", "đang ở giai đoạn nào", "cần viết tài liệu gì", "tiêu chí thành công", "chốt phạm vi", "khách xin thêm việc", "báo cáo tuần cho khách", "báo cáo kết quả dự án", "project brief", "weekly status", "scope this engagement". Not for a full SRS (srs-writer), meeting notes (fde-customer-meeting), design or handover documents (fde-solution-doc), or tests (fde-testing).
---

# FDE engagement

An FDE is judged by whether the customer's work actually got better in production, not by the documents produced. So every document here has one job: let the customer and the team make the next decision. If it is heavier than the thing it describes, cut it.

| File | Use |
|---|---|
| [references/phases.md](references/phases.md) | The five phases: question to answer, document, gate, and warning signs. **Read it first** when the user asks where they are or what to write |
| [templates/brief.md](templates/brief.md) | One-page brief: the contract everybody works from |
| [templates/weekly-report.md](templates/weekly-report.md) | Weekly report to the customer |
| [templates/results-readout.md](templates/results-readout.md) | End-of-project result and reuse list |
| [references/example-brief.md](references/example-brief.md) | A complete brief (invented customer) |

These templates are a synthesis of public FDE material, not an industry standard. If the customer or employer has its own form, use theirs (`ba-gate` learns it) and keep only the method.

## Pick the job

| Situation | Do |
|---|---|
| New project or an idea from the customer | Qualify (below), then the brief |
| "Đang ở đâu / viết gì tiếp" | Find the phase in `phases.md` from what already exists, name the one missing thing that blocks the gate |
| Customer asks for more | Scope change (below) |
| End of the week | Weekly report |
| Project closing | Results readout |

## Qualify before the brief

Four questions. A "no" is not a reason to refuse; it is the first thing to fix, and it goes into the brief as a risk.

1. Is there a named person on the customer side who will be hurt if this fails?
2. Can we get real data and system access, and by when?
3. Is there a number today that should change?
4. Will someone at the customer run it after we leave?

## Write the brief

1. Gather what exists: minutes, emails, a BRD. From a long SRS, take only what decides scope and acceptance; link to the rest.
2. Separate **what they asked for** from **the problem behind it**. Write both. The second must rest on something observed or quoted, with its source; otherwise mark it as our assumption.
3. Success criteria `SC-01`, `SC-02`...: 3 to 5, each with today's number, the target, how it is measured and who confirms. "Nhanh hơn" or "chính xác hơn" is not a criterion until it has a number. No baseline yet: write `[cần xác nhận]` and make measuring it the first task, because without it no improvement can be proved later.
4. At least one criterion must be about **use** (people work with it), not only about the software being correct.
5. Out of scope: name the things the customer is likely to assume are included.
6. First slice: the smallest thing that real users can try on real data, ideally within two weeks.

One page. If it does not fit, the scope is too large, not the page too small.

## Scope change

Never answer yes or no on the spot. Reply with: which SC it serves, what it costs in days, what moves out or later in exchange, and who decides. Serves no SC: park it in "Để sau" of the brief. Accepted: update the brief, with the date and the approver.

## Weekly report

Lead with the status of each SC, then what is blocked and what we need from the customer (name, date). Status colour describes **evidence of value**, not effort: green = numbers are moving to target; yellow = no evidence yet, or a blocker with a plan; red = a target is at risk and a decision is needed. Bad news goes in the first line.

## Results readout

Baseline, target, actual for each SC, measured the way the brief said. Report a missed target as missed. Then list what could be reused for the next customer (connector, template, test set, lesson): a project that leaves nothing reusable was consulting.

## Rules

- Never invent names, numbers, dates or commitments. Unknown = `[cần xác nhận]`, repeated in the open questions.
- Templates are in Vietnamese; write in the language the customer works in.
- SC ids stay stable for the whole project: `fde-testing` checks that every SC has tests.
- Suggested project folder: `brief.md`, `hop/`, `giai-phap.md`, `van-hanh.md`, `ca-kiem-thu.md`, `bao-cao/`.
