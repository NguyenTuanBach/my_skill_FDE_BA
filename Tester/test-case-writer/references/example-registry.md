# Example registers (library, invented)

| ID | Rule Definition |
|---|---|
| BR-01 | A member may hold at most 5 books at the same time. |
| BR-02 | A member whose unpaid fines exceed 50,000 VND may not borrow. |
| BR-03 | A loan is due 14 days after the day it is created. |

| # | Message code | Message Type | Context | Content |
|---|---|---|---|---|
| 1 | MSG01 | Toast | The loan is created | Loan created. Due date: [due date] |
| 2 | MSG02 | Inline | The member code does not exist | Member not found |
| 3 | MSG03 | Inline | The book is already on loan | This book is on loan until [due date] |
| 4 | MSG04 | Dialog | The member already holds the maximum number of books | Loan limit reached (5 books) |
| 5 | MSG05 | Dialog | The member's unpaid fines are above the limit | Unpaid fines: [amount]. Settle them before borrowing |
