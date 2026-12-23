# II. Software Requirement Specification

## 1. Overall Requirements

Scope of this version: the pilot covers two core features of VIN-15 (AI-assisted internship support system), Internship Registration and Internship Outline, specified as five use cases. Other features (milestones, weekly journals, exception requests, credit recognition, monitoring agent, policy assistant, dashboard) are out of scope for this version.

### 1.2 Main Workflows

#### 1.2.1 Internship registration and outline approval process

Description: The student builds the registration from the company's acceptance letter with AI help and submits it; the lecturer confirms it; the student then submits the outline, which the system checks and the AI comments on, and the lecturer approves it so that the internship starts. Every decision is made by the lecturer (human in the loop).

![1.2.1 Internship registration and outline approval process](media/image1.png)

Figure 1.2.1 - Internship registration and outline approval workflow

| # | Actor | Condition | Action |
|---|---|---|---|
| 1 | Student | None | Uploads the company's acceptance letter. |
| 2 | AI/LLM Service | None | Reads the letter and returns the field values with their source and confidence. |
| 3 | Student | None | Confirms the suggested values, completes the registration and submits it. |
| 4 | System | None | Checks the registration against the submission rules and notifies the Lecturer. |
| 5 | Lecturer | Registration is acceptable | Confirms the registration. |
| 5a | Lecturer | Registration needs changes | Requests a revision with a reason; the workflow returns to Step 3. |
| 5b | Lecturer | Registration is not acceptable | Rejects the registration with a reason; the workflow ends. |
| 6 | System | Registration confirmed | Creates milestones M1 to M5 and notifies the Student. |
| 7 | Student | None | Writes and submits the internship outline. |
| 8 | System | None | Checks the length and the four required sections, then requests an AI review. |
| 8a | System | Outline fails the rule check | Shows the problems without saving; the workflow returns to Step 7. |
| 9 | AI/LLM Service | None | Returns comments and the learning outcomes the outline covers. |
| 10 | Lecturer | Outline is acceptable | Approves the outline. |
| 10a | Lecturer | Outline needs changes | Requests a revision with a reason; the workflow returns to Step 7. |
| 10b | Lecturer | Outline is not acceptable | Rejects the outline with a reason; the registration is rejected and the workflow ends. |
| 11 | System | Outline approved | Sets the internship to In Progress and accepts milestone M2. |

### 1.3 User Requirements

#### 1.3.1 Actors

| # | Actor | Description |
|---|---|---|
| 1 | Student | A student invited by a lecturer, owner of one internship registration per cohort; prepares and submits the registration and the outline. Sees only their own data. |
| 2 | Lecturer | The supervising lecturer assigned to a student; confirms, returns or rejects the student's registration and outline. Sees only the students they supervise. |
| 3 | AI/LLM Service | External language model service, reached through the AI agent service, that reads uploaded documents and comments on outlines; it only suggests and never changes a status. |
| 4 | LMS | The school's learning management system (behind an adapter); provides the curriculum and course results used for the internship eligibility check. |
| 5 | Email Service | External mail gateway that delivers the email copy of notifications from the outbox. |
| 6 | File Storage | Private object storage (Cloudflare R2, or a local folder in development) that keeps acceptance letters and outline files. |

#### 1.3.2 Use Cases (UC)

| ID | Use Case | Feature | Use Case Description |
|---|---|---|---|
| UC-01 | Extract Acceptance Letter Data | Internship Registration | The student uploads the company's acceptance letter. The AI/LLM Service reads it and the system shows each suggested value with its source and confidence. The student confirms the values and saves the registration as Draft. |
| UC-02 | Submit Internship Registration | Internship Registration | The student runs the submission checks, including the eligibility check from the LMS, and submits the registration. The system sets it to Submitted and notifies the supervising lecturer. |
| UC-03 | Review Internship Registration | Internship Registration | The lecturer reviews a submitted registration and confirms it, requests a revision or rejects it with a reason. Confirmation creates milestones M1 to M5. |
| UC-04 | Submit Internship Outline | Internship Outline | The student writes the four outline sections and submits them. The system checks the rules, asks the AI/LLM Service for comments and learning outcomes, and saves a new version. |
| UC-05 | Review Internship Outline | Internship Outline | The lecturer reviews the outline with the stored AI comments and approves, returns or rejects it. Approval starts the internship and accepts milestone M2. |

#### 1.3.3 Use Case Diagrams

##### 1.3.3.1 UCs for Student

![1.3.3.1 UCs for Student](media/image2.png)

Figure 1.3.3.1 - Use cases of the Student role

##### 1.3.3.2 UCs for Lecturer

![1.3.3.2 UCs for Lecturer](media/image3.png)

Figure 1.3.3.2 - Use cases of the Lecturer role

### 1.4 Screens

#### 1.4.2 Screen Authorization

| Screen | Student | Lecturer |
|---|---|---|
| Internship Registration | X |  |
| Internship Outline | X |  |
| Internship Detail |  | X |

#### 1.4.3 Non-UI Functions

| # | Feature | System Function | Description |
|---|---|---|---|
| 1 | Notification | Email outbox dispatch | A background job sends the queued notification emails through the Email Service and retries a failed email up to five times (BR-20). |
| 2 | Audit | Audit trail | The system writes an append-only audit record for every status change and decision in the same transaction (BR-12). |
