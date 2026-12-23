# Test cases: Borrow Book

## Coverage items

| Item | Content | Rev |
|---|---|---|
| UC-01.PRE1 | The librarian is signed in. | 50a6f9 |
| UC-01.NF | Borrow Book: normal flow, 7 steps | 350f91 |
| UC-01.AF1a | Step 1: Member code does not exist | 9cb983 |
| UC-01.AF3a | Step 3: Book is already on loan | 1103c1 |
| UC-01.AF4a | Step 4: Member has reached the loan limit | 9ce51f |
| UC-01.AF4b | Step 4: Member owes too much | 26863b |
| UC-01.AF7a | Step 7: Email Service is unavailable | d71d89 |
| UC-01.POST1 | A loan exists for the member and the book, due 14 days after today (BR-03). | 144e08 |
| UC-01.POST2 | The book has status On loan. | ee350e |
| UC-01.POST3 | The member receives an email with the due date. | 998658 |
| BR-01 | A member may hold at most 5 books at the same time. | d5afbd |
| BR-02 | A member whose unpaid fines exceed 50,000 VND may not borrow. | 6f4ccb |
| BR-03 | A loan is due 14 days after the day it is created. | 110cb7 |
| MSG01 | Toast \| The loan is created \| Loan created. Due date: [due date] | 6459e8 |
| MSG02 | Inline \| The member code does not exist \| Member not found | e50f4e |
| MSG03 | Inline \| The book is already on loan \| This book is on loan until [due date] | 877b27 |
| MSG04 | Dialog \| The member already holds the maximum number of books \| Loan limit reached (5 books) | cbedbd |
| MSG05 | Dialog \| The member's unpaid fines are above the limit \| Unpaid fines: [amount]. Settle them before borrowing | d387a7 |

## Test cases

### UC-01 Borrow Book

| TC ID | Title | Type | Priority | Source | Preconditions | Test data | Steps | Expected result |
|---|---|---|---|---|---|---|---|---|
| TC-01-01 | Lend an available book to a member | Positive | High | UC-01.NF, UC-01.POST1, UC-01.POST2, UC-01.POST3, BR-01, BR-02, BR-03 | Librarian account lib01 is signed in.<br>Member M-1042 has 1 book on loan, no fines, email m1042@example.test.<br>Book B-207 is Available.<br>Today is 01/03/2027. | Member code: M-1042<br>Book code: B-207 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Confirm the loan.<br>4. Open the member's loan list.<br>5. Open the details of B-207.<br>6. Open the mailbox of the member. | 1. After step 1, the member's name and 1 current loan are displayed.<br>2. After step 3, MSG01 is displayed: "Loan created. Due date: 15/03/2027".<br>3. The loan list shows B-207, due 15/03/2027.<br>4. B-207 has status On loan.<br>5. One email with the due date 15/03/2027 was received. |
| TC-01-02 | Unknown member code | Negative | Medium | UC-01.AF1a | lib01 is signed in.<br>No member has code M-9999. | Member code: M-9999 | 1. Enter the member code. | 1. MSG02 is displayed: "Member not found".<br>2. No member data is shown.<br>3. The member code can be entered again. |
| TC-01-03 | Book already on loan | Negative | High | UC-01.AF3a | lib01 is signed in.<br>M-1042 has 1 book on loan and no fines.<br>B-300 is on loan to M-2000 until 10/03/2027. | Member code: M-1042<br>Book code: B-300 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Open the loan list of M-1042, then of M-2000. | 1. MSG03 is displayed: "This book is on loan until 10/03/2027".<br>2. M-1042 still has 1 book on loan.<br>3. B-300 is still on loan to M-2000. |
| TC-01-04 | Fifth book is accepted | Boundary | High | BR-01 | lib01 is signed in.<br>M-1100 has 4 books on loan and no fines.<br>B-207 is Available. | Member code: M-1100<br>Book code: B-207 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Confirm the loan.<br>4. Open the member's loan list. | 1. MSG01 is displayed.<br>2. The loan list shows 5 books, including B-207. |
| TC-01-05 | Sixth book is refused | Boundary | High | UC-01.AF4a, BR-01 | lib01 is signed in.<br>M-1101 has 5 books on loan and no fines.<br>B-207 is Available. | Member code: M-1101<br>Book code: B-207 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Open the member's loan list and the details of B-207. | 1. MSG04 is displayed: "Loan limit reached (5 books)".<br>2. The loan list still shows 5 books, without B-207.<br>3. B-207 is still Available. |
| TC-01-06 | Fines exactly at the limit | Boundary | High | BR-02 | lib01 is signed in.<br>M-1200 has no loans and unpaid fines of 50,000 VND.<br>B-207 is Available. | Member code: M-1200<br>Book code: B-207 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Confirm the loan.<br>4. Open the member's loan list. | 1. MSG01 is displayed.<br>2. The loan list shows B-207. |
| TC-01-07 | Fines just above the limit | Boundary | High | UC-01.AF4b, BR-02 | lib01 is signed in.<br>M-1201 has no loans and unpaid fines of 50,001 VND.<br>B-207 is Available. | Member code: M-1201<br>Book code: B-207 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Open the member's loan list and the details of B-207. | 1. MSG05 is displayed: "Unpaid fines: 50,001 VND. Settle them before borrowing".<br>2. The loan list is empty.<br>3. B-207 is still Available. |
| TC-01-08 | Due date falls in the next month | Boundary | Medium | BR-03, UC-01.POST1 | lib01 is signed in.<br>M-1042 has 1 book on loan and no fines.<br>B-207 is Available.<br>Today is 20/02/2027. | Member code: M-1042<br>Book code: B-207 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Confirm the loan.<br>4. Open the member's loan list. | 1. MSG01 is displayed: "Loan created. Due date: 06/03/2027".<br>2. The loan list shows B-207, due 06/03/2027. |
| TC-01-09 | Email Service is down | Negative | Medium | UC-01.AF7a | lib01 is signed in.<br>M-1042 has 1 book on loan and no fines.<br>B-207 is Available.<br>The Email Service is switched off in the test environment. | Member code: M-1042<br>Book code: B-207 | 1. Enter the member code.<br>2. Enter the book code.<br>3. Confirm the loan.<br>4. Open the member's loan list and the details of B-207. | 1. A message is displayed [pending Q1].<br>2. The loan list shows B-207.<br>3. B-207 has status On loan. |

## Open questions

| # | Item | Question | Cases affected | Owner |
|---|---|---|---|---|
| Q1 | UC-01.AF7a | Which message is shown when the email cannot be sent (MSG?? in the use case), and is the email sent again later? | TC-01-09 | BA |
| Q2 | UC-01.NF | May two librarians lend the same copy at the same moment? The use case does not say what the second one sees. | None yet | BA |
