---
name: ba-gate
description: Entry gate for every BA, FDE and tester request - run it FIRST, before any other BA skill (uc-fpt, uc-company, srs-writer, srs-*, user-story-ac-writer, test-case-writer, uat-plan, diagrams), to decide which project template applies and which skill does the work. Finds the template from keywords in the request ("dự án của FPT", "đồ án", "dự án công ty", a client's name) or by comparing a file the user sends with every known template; when nothing fits, it learns the new template and keeps it for later projects. Use for "viết use case / SRS / test case / UAT / user story cho dự án X", "dùng template này", "đây là mẫu mới", "mẫu của khách hàng", "phân loại yêu cầu này", "nên dùng skill nào", or whenever a .docx/.xlsx/.md template or sample document arrives with a BA task. Skip it only when the gate has already chosen the template for the same project in this conversation.
---

# BA gate

Decides two things before any writing starts: **which template** the project uses, and **which skill** does each task. The method (one primary actor, traceability, measurable NFR...) is the same for all projects and lives in the other skills; only the layout changes with the template. Using the wrong template means rewriting the whole deliverable, so settle it first.

## 1. Run the gate

Pass the user's own words; add `--file` when they sent a template or a sample document.

```
python scripts/gate.py route "<the user's request>" [--file <path>]
```

It prints `PROFILE` (the template), `SKILLS` (one line per task found, with its install state) and `ASK` lines.

The script matches words, not meaning. If its result contradicts what the user clearly means (they mention FPT only as a competitor, say), follow the meaning and say so.

## 2. Act on the result

| Output | Do |
|---|---|
| Profile and skill `[ready]` | Tell the user in one line which template and skill you chose and why, then load that skill and do the task |
| `ASK` | Ask that one question, then run `route` again with the answer. Do not guess a template |
| `VERDICT: MATCH` | The file is a known template: use that profile |
| `VERDICT: NEW` | First decide what the file is. A **format to follow** (template, form, sample deliverable): learn it (section 3), then continue. **Input content** (BRD, meeting notes, research, a client brief): do not learn it; use it as a source and take the template from the request. Unclear: ask |
| `VERDICT: PARTIAL` | Tables are known, chapters are not: learn it with the suggested `--base`, so the known skill supplies the method |
| `VERDICT: LIKELY` | Show the user what matches and ask: same template, or a new one? |
| `VERDICT: EMPTY` | No structure was found (scan, plain text): ask for the original file or a list of its headings and tables |
| `NOT INSTALLED` / `NO SKILL` | Say so plainly; offer to do the task without a dedicated skill or to install/build one |
| `only the user can start it` | Ask the user to type that command |

A request with no template named and no file needs no question when its tasks do not depend on a template (user story, NFR, diagram, test case, UAT): just start.

`INPUT` names a document the request mentions as a source ("test case từ use case"). It is not a task: ask for the file if it was not sent. If the user does want both written, do both.

## 3. Learn a new template

The user wants unknown templates kept, so once it is clear the file is a format to follow, do this without asking again. Ask only for a name if neither the request nor the file gives one.

```
python scripts/gate.py learn <file> --id <slug> --name "<Client or template name>" --keywords "<words the user will say later>" [--base fpt|company]
```

- **Keywords** decide whether the template is found next time: use the client, product and template names, 1-4 of them. Avoid general words ("SRS", "dự án", "template").
- **--base**: give it when the use case layout is close to a known profile; it selects the skill that supplies the method.
- Then **open `profiles/<id>/template.md` and `profile.json` and clean them**. A filled-in sample contains headings of that one project (feature, screen or product names) and cells that are values, not labels. Remove those from both files, in every folder the script printed; keep what any project using the template would have.
- Only the structure is stored. Do not copy body text, names or figures from a client's document into the profile.
- Finish with one line to the user: template name, what was learned, and the words that will bring it back.

The script refuses a file that already matches a profile, a keyword owned by another profile, and overwriting without `--force`; read the message rather than forcing it.

## 4. Work with a learned template

1. Load the skill the gate names. It supplies the **method** (how to derive each field); ignore its layout.
2. Take the **layout** from `profiles/<id>/template.md`: same chapters, same labels, same order.
3. A label with no equivalent in the method skill: work out what it asks for from its name and context, and ask the user if it stays unclear.
4. Check the finished file: `python scripts/gate.py check <id> <file>`. It compares structure only. Validators of the FPT skills (`validate-uc-fpt.py`, `audit_srs.py`) assume the FPT layout, so their layout errors do not apply here.

## Maintain

- `python scripts/gate.py list`: known templates and keywords. `add-keywords <id> "a,b"`: when the user calls a template by a new name.
- New skill installed, or a task the gate missed: edit `routes.json` (`tasks`: keywords -> skill per profile; `*` = any profile).
- `routes.json` `copies` lists the folders where this skill is installed; learned templates are written to all of them.
