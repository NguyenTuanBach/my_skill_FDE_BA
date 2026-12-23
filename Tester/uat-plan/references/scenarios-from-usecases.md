# UAT scenarios from the requirement documents in use here

UAT asks "can the business work with this?", not "does every branch work?". The tester has already checked the branches with functional test cases (`test-case-writer`). So a UAT scenario follows one person through one piece of real work, often across several use cases.

## 1. Where scenarios come from

| Source | FPT template | Company 13-field template | User story |
|---|---|---|---|
| Main path | Normal Flow | Normal Course of Events | First acceptance criterion |
| Other path that still succeeds | Alternative Flow block that continues to the goal | Alternative Courses `UC-x.AC.n` | Criterion for a variant |
| Failure | Alternative Flow block that ends without the goal | Exceptions `UC-x.EX.n` | Criterion for an error |
| What must be true at the end | Postconditions | Postconditions | Then / And |
| Rules the business owns | `BR-xx` (register, section 5.1) | Special Requirements, Assumptions | Text of the criterion |
| Order of the work | Main workflow tables (section 1) | Business process in the BRD | Epic |

The FPT template has no separate failure field: decide success or failure from how the block ends, not from its title.

`python ../test-case-writer/scripts/testcases.py items <requirement.md>` (the skill installed next to this one) lists these sources with ids (`UC-01.NF`, `UC-01.AF3a`, `UC-LEARN-01.EX.1`). Use the ids in the `Source` column, so a scenario can be traced and checked.

## 2. Choosing what business users run

Include:
- the main path of every use case in scope, joined into end-to-end scenarios by business process (one use case's postcondition is the next one's precondition);
- variants the business uses often or that handle money, deadlines, approvals or legal duties;
- failures where a **person must decide or act** (rejection, insufficient balance, missing document).

Leave to functional testing, and say so in the scope section:
- format and length checks, technical failures (service unavailable, timeout), simultaneous changes, access by typing an address.

Exception: a technical failure with a manual procedure in the business ("if the gateway is down, take cash and enter it later"). That procedure needs a scenario.

## 3. Writing a scenario

- Title: person + goal + circumstance ("The librarian lends a book to a member who owes a fine"), not a use case id.
- Steps in words of the business. No codes: replace `BR-02` and `MSG05` with the rule and the text the user sees, and keep the ids in `Source` only.
- Expected result: something the business user can judge from their own work ("the member's card shows 3 books and the right due dates").
- Data: realistic cases prepared in advance, never real customers' personal data.

## 4. Priority

Company use cases have a Priority field: High becomes Must, Medium becomes Should, Low becomes Could. FPT use cases have none: propose a priority from the business impact and ask the user to confirm it. Do not present it as something the document says.

## 5. Coverage check before delivery

- Every use case in scope has its main path in at least one scenario; list those that do not, with the reason.
- Every `BR-xx` about money, deadlines, approval or eligibility appears in one scenario.
- Items marked `MSG??`, `BR-??` or TBD that decide an expected result go to an open question list. UAT cannot be signed off on an undecided rule.
