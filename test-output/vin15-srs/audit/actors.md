| # | Actor | Description |
|---|---|---|
| 1 | Student | A student invited by a lecturer, owner of one internship registration per cohort; prepares and submits the registration and the outline. Sees only their own data. |
| 2 | Lecturer | The supervising lecturer assigned to a student; confirms, returns or rejects the student's registration and outline. Sees only the students they supervise. |
| 3 | AI/LLM Service | External language model service, reached through the AI agent service, that reads uploaded documents and comments on outlines; it only suggests and never changes a status. |
| 4 | LMS | The school's learning management system (behind an adapter); provides the curriculum and course results used for the internship eligibility check. |
| 5 | Email Service | External mail gateway that delivers the email copy of notifications from the outbox. |
| 6 | File Storage | Private object storage (Cloudflare R2, or a local folder in development) that keeps acceptance letters and outline files. |
