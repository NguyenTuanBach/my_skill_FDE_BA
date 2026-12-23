# Deriving test cases

Contents: 1 From each requirement item · 2 Choosing data · 3 Expected results · 4 When the requirement is silent · 5 Priority · 6 How many cases · 7 Common mistakes

## 1. From each requirement item

| Item | Cases to derive |
|---|---|
| **NF** normal flow | One end-to-end Positive case with typical data. Its expected result states the outcome on screen **and** the postconditions |
| **AF / AC / EX** variant or failure | At least one case per block. Follow the normal flow up to step N, create the condition, then check three things: what the user sees, what happened to the data, where the flow goes next |
| **POST** postcondition | Usually checked inside the NF case. It needs a way to look at the result (another screen, a list, an email, a log): add that step. "The success message appeared" does not prove that the record exists |
| **BR** business rule | One case that respects it and one that breaks it. A rule with a limit: Boundary cases. A rule with several conditions: section 2, decision table |
| **MSG** message | The case that triggers it, with the id in Expected result, plus the exact text when the register gives it |
| **PRE** precondition | Optional. Put it in the Preconditions column. When it is an access condition (signed in, role, owner), add a Negative case for someone who lacks it, if the requirement says what they see |
| **Acceptance criterion** | Given = preconditions and data, When = steps, Then = expected result. One criterion often needs several cases, because it gives one example of a rule |

Also walk through these; the item list does not contain them:

- **Fields** (screen specification): each mandatory field empty, each format rule, each length limit. Group the valid ones in one case; test invalid values one at a time, otherwise one error hides another.
- **Status**: an action allowed only in some statuses. One case for an allowed status, one for each forbidden status that behaves differently.
- **Roles** (authorization matrix): one case for a role without access, including opening the address directly.
- **Repetition and concurrency**: submitting twice, or a record changed by somebody else in between, when the flow writes data.

## 2. Choosing data

- **Equivalence classes**: values the system treats alike need one test. A PDF, a JPG and a PNG are three classes only if the rule handles them separately.
- **Boundaries**: for "at most 5", test 5 (accepted) and 6 (rejected). For a range, both ends: just inside and just outside. State the unit and precision (10 MB: 10,485,760 bytes or 10,000,000? If the rule does not say, it is an open question).
- **Decision table**: when a result depends on two or more conditions, write the combinations in a table, merge those with the same result, and make one case per remaining row.
- **Concrete values**: "member M-1042 with 4 books on loan", not "a valid member". Two testers must use the same input. Use invented people and accounts, never real personal data; name passwords by account and do not write them down.
- State the starting data in Preconditions, so the case does not depend on another case having run. When a chain is unavoidable, name the case it follows.

## 3. Expected results

Write what a tester can observe, item by item:

- **Weak**: "The system works correctly." / "Đặt lịch thành công."
- **Good**: "1. The system displays MSG01 'Loan created. Due date: 15/03/2027'.<br>2. The Loans screen of M-1042 lists 5 books, including B-207.<br>3. B-207 has status On loan."

For a failure case, always add what did **not** change ("No loan is created; B-207 stays Available"). Most serious defects are found there: the message is right, but the data was saved anyway.

## 4. When the requirement is silent

Signs: `MSG??`, a TBD, a failure with no stated result, a rule without a limit value, two rules that disagree. Do not choose an answer. Add a row to Open questions with the item, the question and the affected cases. If the rest of the case is still useful, write it with `[pending Q1]` at the unknown point; if not, leave the item uncovered. `check` accepts an uncovered item only when Open questions names it.

A likely answer can be offered in the question ("Is 5 the limit including the new book?"), never written in the case as if it were decided.

## 5. Priority

- **High**: the main flow, loss or corruption of data, money, access rights, rules required by law or policy.
- **Medium**: other failures and variants that users will meet.
- **Low**: rare variants, cosmetic behaviour.

If everything is High, the column cannot help when time runs out.

## 6. How many cases

Enough that every item is covered and every case can fail for its own reason. Two cases that would always pass or fail together are one case. A use case with 10 steps and 6 alternative blocks usually needs 10 to 18. Far more suggests repeated data variations (put them in one case as a data list); fewer than the number of blocks means some are missing.

## 7. Common mistakes

1. One case checks five things: when it fails, nobody knows which. Split by reason to fail.
2. Steps describe internals ("the API returns 200"). Functional cases follow the user; put an API check in a separate set.
3. Only the unhappy message is tested, not the state of the data after it.
4. Expected result copied from how the current build behaves. It must come from the requirement, otherwise the test approves the defect.
5. A case for something nobody asked for. If it matters, it is a question to the BA first.
