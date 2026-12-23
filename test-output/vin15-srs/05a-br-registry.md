## 5. Requirement Appendix

### 5.1 Business Rules

| ID | Rule Definition |
|---|---|
| BR-01 | A student may hold only one internship registration per cohort; once the registration is Submitted or in any later status, the student may not create or submit another registration. |
| BR-02 | An acceptance letter must be a PDF, PNG or JPG file, identified by its content, of at most 10 MB; a registration keeps only one acceptance letter, and a new upload replaces the previous one. |
| BR-03 | A student may upload or replace the acceptance letter only while the registration is Draft, Revision Requested or Submitted. |
| BR-04 | Values extracted by the AI/LLM Service are suggestions: a value is written to the registration only after the student confirms it and saves the draft, and each such value is marked AI-confirmed. |
| BR-05 | A registration may be submitted only when all of these fields are filled: company name, tax code, company address, position, department, mentor name, mentor title, mentor email, mentor phone, job description, acceptance letter number, letter date, signer name and signer title. |
| BR-06 | The tax code must be 10 digits, or 10 digits followed by a hyphen and 3 digits; the mentor email must be a valid email address; the end date may not be earlier than the start date; the internship mode must be Onsite, Remote or Hybrid. |
| BR-07 | A student may submit a registration only after passing (score at least 5.0) every course of the major's curriculum, or when an approved "Support to go on internship" request exists; when the LMS holds no transcript for the student, the eligibility item is a warning and does not block submission. |
| BR-08 | The following checks are warnings that do not block submission and are shown to the lecturer: another registration uses the same tax code, the mentor phone format is invalid, the letter states fewer than 8 weeks (cited to the policy clause in effect), the start date has passed, no acceptance letter is uploaded. |
| BR-09 | A registration may be submitted only when the student has an assigned supervising lecturer. |
| BR-10 | Only the supervising lecturer assigned to the student may view, confirm, return or reject the student's registration and outline; the AI agent and background jobs may not make these decisions. |
| BR-11 | A decision to request a revision or to reject a registration or an outline must include a reason. |
| BR-12 | Every status change and decision writes an append-only audit record (actor, role, status before and after, reason, time) in the same transaction as the change. |
| BR-13 | When a registration is confirmed, the system creates milestones M1 to M5 from the milestone templates and accepts M1; when the acceptance letter gives no dates, the start date is the confirmation date and the end date is 8 weeks later minus one day, marked as estimated. |
| BR-14 | A student may submit an outline only while the registration has status Confirmed. |
| BR-15 | An outline must contain at least 50 characters and the four sections Objective, Tasks, Plan and Expected Results; an outline that violates this rule is not saved. |
| BR-16 | The AI review of an outline is advisory: personal data is masked before the outline is sent to the AI/LLM Service, only learning outcome codes of the cohort catalog are kept, and an unavailable AI/LLM Service does not block submission. |
| BR-17 | Each outline submission creates a new version; submitted content is never edited in place. |
| BR-18 | Approving an outline sets the registration from Confirmed to In Progress and accepts milestone M2 in the same transaction; rejecting an outline sets the registration to Rejected and ends the internship for the cohort. |
| BR-19 | An outline file must be a PDF, PNG, JPG, DOCX, TXT or Markdown file of at most 10 MB. |
| BR-20 | A notification failure never blocks the business action; in-app notifications are stored immediately, and emails are queued and retried up to five times. |
