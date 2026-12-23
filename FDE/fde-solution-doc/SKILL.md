---
name: fde-solution-doc
description: Write the short software documents an FDE needs around a solution - current versus new flow, solution description (architecture, data flow, key decisions, what happens when it fails), integration spec for connecting to a customer's system or API with data mapping, install and operations runbook, handover sheet, and a one-page user guide. Use for "mô tả giải pháp", "thiết kế giải pháp", "tài liệu kiến trúc", "luồng hiện tại và luồng mới", "đặc tả tích hợp", "tích hợp API với hệ thống khách", "data mapping", "ánh xạ dữ liệu", "runbook", "tài liệu cài đặt và vận hành", "bàn giao cho khách", "hướng dẫn sử dụng một trang", "solution design", "integration spec", "handover". Not for a full SRS (srs-writer), drawing the diagrams themselves (diagramming, flowchart-bpmn), or the project brief (fde-engagement).
---

# FDE solution documents

Each document has one reader with one question. Pick the reader first; that decides what to leave out.

| Document | Reader and their question | Template | Target length |
|---|---|---|---|
| Solution | Customer lead and IT: "nó chạy thế nào, dữ liệu của tôi đi đâu, hỏng thì sao?" | [solution.md](templates/solution.md) | 2 pages |
| Integration spec | The engineers on both sides: "gọi gì, trường nào, lỗi thì làm gì?" | [integration.md](templates/integration.md) | 1-2 pages per connection |
| Operations runbook | Whoever is on duty after we leave: "cài sao, kiểm tra sao, hỏng thì làm gì?" | [runbook.md](templates/runbook.md) | 2 pages |
| Handover sheet | The person accepting ownership: "tôi nhận những gì, còn nợ gì?" | [handover.md](templates/handover.md) | 1 page |
| User guide | A daily user: "tôi bấm gì, khi nào không nên tin nó?" | [user-guide.md](templates/user-guide.md) | 1 page |

[references/writing-guide.md](references/writing-guide.md): how to fill the hard parts (failure behaviour, writes to customer systems, data mapping, AI components) with examples.

## Workflow

1. **Collect the facts**: brief, minutes, and the real thing (code, config, API docs, a sample response). When code exists, read it: the document must describe what runs, not what was planned. State any difference you find.
2. **Choose the document** from the reader. Asked for "tài liệu" with no reader named: infer it from the project phase (table in the `fde-engagement` skill, `references/phases.md`) and say so, or ask who will read it.
3. **Fill the template.** Delete sections that do not apply instead of writing "N/A". Unknown facts: `[cần xác nhận]` plus an open question. Never invent an endpoint, a field, a limit or a command.
4. **Diagram**: one per solution document, showing where the customer's data goes and where the system boundary is. Use `flowchart-bpmn` for the flows and `diagramming` for the architecture.
5. **Test the document**, because an untested one is a guess:
   - Solution: every SC in the brief is served by some part; a part that serves no SC is questioned.
   - Integration: one real request and response for each operation, or marked not yet tried.
   - Runbook: run each command, or mark it `chưa chạy thử`. Best check: someone else follows it without asking.
   - User guide: give it to one user and watch.
6. **Report** what is unverified and what the customer must answer.

## What must never be missing

- **Failure behaviour**: for each external dependency, what the user sees when it is down, slow or wrong.
- **Writes to customer systems**: what stops the same action happening twice, who approves, how to undo.
- **Data**: where it is stored, who can see it, whether it leaves the customer's environment, when it is deleted.
- **Decisions**: the 2-4 that were hard, the option rejected and why, so nobody reopens them blindly later.
- **Owner**: a named person for every running part. A part without an owner is not handed over.
- **Secrets**: say where they are kept, never the value.

## Prototype versus production

State which one the document describes. A prototype that customers start relying on is production without a runbook; list its shortcuts (fixed values, no permission check, no retry) under "Còn nợ", with who will pay each and when.

Templates are in Vietnamese; write in the reader's language. A long formal specification required by contract: use `srs-writer` or the customer's template through `ba-gate`, and let these pages be its summary.
