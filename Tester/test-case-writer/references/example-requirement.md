# Example requirement (library, invented)

## UC-01 Borrow Book

| **Primary Actors** | Librarian | **Secondary Actors** | Email Service |
|---|---|---|---|
| **Description** | As a librarian, I want to lend a book to a member, so that the library knows who holds each copy and until when. |
| **Preconditions** | The librarian is signed in. |
| **Postconditions** | A loan exists for the member and the book, due 14 days after today (BR-03).<br>The book has status On loan.<br>The member receives an email with the due date. |
| **Normal Flow** | **Borrow Book**<br>1. The librarian enters the member code.<br>2. The system displays the member's name and current loans.<br>3. The librarian enters the book code.<br>4. The system verifies that the member may borrow (BR-01, BR-02).<br>5. The librarian confirms the loan.<br>6. The system creates the loan, sets the book to On loan and displays MSG01.<br>7. The system sends the due date through the Email Service. |
| **Alternative Flow** | **Step 1_Member code does not exist**<br>The system displays MSG02 and shows no member data.<br>The use case continues at Step 1 of the Normal Flow.<br><br>**Step 3_Book is already on loan**<br>The system displays MSG03 and does not add the book.<br>The use case continues at Step 3 of the Normal Flow.<br><br>**Step 4_Member has reached the loan limit**<br>The system displays MSG04 and creates no loan (BR-01).<br>The use case ends.<br><br>**Step 4_Member owes too much**<br>The system displays MSG05 and creates no loan (BR-02).<br>The use case ends.<br><br>**Step 7_Email Service is unavailable**<br>The system keeps the loan and displays MSG??.<br>The use case ends. |
