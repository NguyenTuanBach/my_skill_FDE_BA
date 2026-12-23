## 3. Functional Requirements

### 3.1 Internship Registration

#### 3.1.1 Internship Registration

This screen allows the student to prepare the internship registration from the company's acceptance letter, review the AI suggestions field by field, run the submission checks and send the registration to the supervising lecturer.

**Mapped Use Case(s):**
- UC-01: Extract Acceptance Letter Data
- UC-02: Submit Internship Registration

The Internship Registration screen allows the Student to:
- Upload or replace the company's acceptance letter.
- Review the values the AI read from the letter, with their source and confidence, and confirm them.
- Complete or correct the company, position and mentor fields and save the draft.
- See the submission checklist, including the internship eligibility item read from the LMS.
- Submit the registration to the supervising lecturer and follow its status.

**Field Description**

| Field Name | Description |
|---|---|
| Trạng thái hồ sơ (Registration status) | Displays the current registration status, for example MSG15 after submission. |
| Tải giấy tiếp nhận / Thay giấy tiếp nhận (Upload acceptance letter) | Allows the student to upload the acceptance letter or replace the current one (BR-02, BR-03); shows MSG01 while the AI reads it. |
| Xem lại giấy tiếp nhận (View acceptance letter) | Opens the stored acceptance letter. |
| Gợi ý của AI (AI suggestions) | Displays each value read from the letter with its source text and confidence, and the identity warnings MSG07 and MSG08 (BR-04). |
| Xác nhận và dùng (Confirm and use) | Copies one suggested value into its form field and marks it AI-confirmed (MSG09). |
| Dùng tất cả (Use all) | Copies every suggested value into the form and marks them AI-confirmed (MSG09). |
| Doanh nghiệp và vị trí (Company and position) | Allows the student to enter the company name, tax code, address, position, department and job description (BR-05, BR-06). |
| Người hướng dẫn (Mentor) | Allows the student to enter the mentor's name, title, email and phone (BR-05, BR-06). |
| Thông tin trên giấy tiếp nhận (Letter details) | Allows the student to enter the letter number, letter date, signer name and signer title (BR-05). |
| Hình thức thực tập (Internship mode) | Allows the student to select Onsite, Remote or Hybrid (BR-06). |
| Thời gian thực tập (Internship period) | Displays the start and end dates read from the letter; the student does not enter them. |
| Lưu bản nháp (Save draft) | Saves the form as Draft and shows MSG10. |
| Kiểm tra hồ sơ (Submission checklist) | Displays each check as passed, failed or warning, with the cited policy clause when one applies (BR-05 to BR-09). |
| Nộp hồ sơ cho giảng viên (Submit to lecturer) | Submits the registration; disabled while the form has unsaved changes or a mandatory check fails (BR-01, BR-09). |

### 3.2 Internship Outline

#### 3.2.1 Internship Outline

This screen allows the student to write the internship outline in four sections, have it checked by rules and commented by the AI, and submit it to the supervising lecturer as a new version.

**Mapped Use Case(s):**
- UC-04: Submit Internship Outline

The Internship Outline screen allows the Student to:
- Load the four sections from an existing outline file.
- Enter the Objective, Tasks, Plan and Expected Results sections.
- Submit the outline and read the rule problems and AI comments.
- Review the submitted versions and the lecturer's feedback.

**Field Description**

| Field Name | Description |
|---|---|
| Trạng thái đề cương (Outline status) | Displays the status of the latest version, or MSG23 while the registration is not Confirmed (BR-14). |
| Tải tệp đề cương (Upload outline file) | Allows the student to load an outline file whose sections the AI fills into the form without saving (BR-19). |
| Mục tiêu (Objective) | Allows the student to enter the internship objectives (BR-15). |
| Nhiệm vụ (Tasks) | Allows the student to enter the tasks to be carried out (BR-15). |
| Kế hoạch (Plan) | Allows the student to enter the schedule of the internship (BR-15). |
| Kết quả dự kiến (Expected Results) | Allows the student to enter the expected results (BR-15). |
| Nộp đề cương / Nộp phiên bản mới (Submit outline) | Submits the outline as a new version (BR-17); shows MSG24 while checking. |
| Cần sửa trước khi nộp (Problems to fix) | Displays the rule problems MSG25 and MSG26 that prevent saving. |
| Nhận xét của AI (AI comments) | Displays the AI summary, comments and MSG27 when no learning outcome is found (BR-16). |
| Các phiên bản đã nộp (Submitted versions) | Displays every submitted version with its status, learning outcomes and the lecturer's reason. |

### 3.3 Internship Review

#### 3.3.1 Internship Detail

This screen allows the lecturer to examine one supervised student's internship record and make the registration and outline decisions, with AI comments shown only as suggestions.

**Mapped Use Case(s):**
- UC-03: Review Internship Registration
- UC-05: Review Internship Outline

The Internship Detail screen allows the Lecturer to:
- Review the registration, the acceptance letter, the values read from it and the submission warnings.
- Confirm the registration, request a revision or reject it with a reason.
- Review the outline versions, the detected learning outcomes and the AI comments.
- Request an AI comment on the outline.
- Approve the outline, request a revision or reject it with a reason.

**Field Description**

| Field Name | Description |
|---|---|
| Tổng quan (Overview) | Displays the student, company, position, mentor, internship period, status and the last decision reason. |
| Giấy tiếp nhận (Acceptance letter) | Opens the student's acceptance letter and displays the values read from it. |
| Cần kiểm tra (Warnings to check) | Displays the non-blocking submission warnings (BR-08). |
| Xác nhận hồ sơ (Confirm registration) | Confirms the registration and creates milestones M1 to M5 (BR-13). |
| Yêu cầu sửa (Request revision) | Opens the reason field and returns the registration or outline to the student (BR-11). |
| Từ chối hồ sơ (Reject registration) | Opens the reason field and rejects the registration (BR-11). |
| Lý do (Reason) | Allows the lecturer to enter the decision reason; shows MSG17 when empty (BR-11). |
| Phiên bản đề cương (Outline versions) | Displays each outline version with its content, learning outcomes and stored AI comments (BR-16). |
| Nhận xét bằng AI (AI comment) | Requests an AI comment for the current view only, labeled as an AI suggestion; shows MSG33 on failure. |
| Duyệt (Approve) | Approves the outline, sets the registration to In Progress and accepts M2 (BR-18). |
| Từ chối đề cương (Reject outline) | Opens the reason field, rejects the outline and the registration (BR-11, BR-18). |
