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

### 5.2 System Messages

| # | Message code | Message Type | Context | Content |
|---|---|---|---|---|
| 1 | MSG01 | Button state | The AI/LLM Service is reading the acceptance letter | AI đang đọc thông tin từ giấy... |
| 2 | MSG02 | Toast (error) | The uploaded file type is not accepted | Loại tệp không được chấp nhận (chỉ [danh sách loại tệp]) |
| 3 | MSG03 | Toast (error) | The uploaded file exceeds the size limit | Tệp vượt quá 10 MB |
| 4 | MSG04 | Toast (error) | The student uploads an acceptance letter after the registration is confirmed | Giấy tiếp nhận chỉ được thay trước khi giảng viên xác nhận hồ sơ |
| 5 | MSG05 | Toast (error) | The AI/LLM Service cannot be reached or times out while reading the acceptance letter | Không đọc được thông tin từ giấy tiếp nhận. [chi tiết lỗi] |
| 6 | MSG06 | Inline, above the suggestion panel | The AI/LLM Service returns no usable field | Không trích được thông tin nào từ giấy; hãy nhập tay |
| 7 | MSG07 | Inline, above the suggestion panel | The student name on the letter differs from the account name | Tên sinh viên trên giấy ([tên trên giấy]) khác tên tài khoản ([tên tài khoản]). |
| 8 | MSG08 | Inline, above the suggestion panel | The student code on the letter differs from the account's student code | Mã sinh viên trên giấy ([mã trên giấy]) khác mã của bạn ([mã sinh viên]). |
| 9 | MSG09 | Status label, under the field | A field value was suggested by the AI and confirmed by the student | Giá trị do AI gợi ý, bạn đã xác nhận |
| 10 | MSG10 | Toast | The registration draft is saved | Đã lưu bản nháp. |
| 11 | MSG11 | Toast (error) | The end date is earlier than the start date | Ngày kết thúc phải sau ngày bắt đầu |
| 12 | MSG12 | Toast (error) | The student changes or submits a registration that is already Submitted or later | Bạn đã nộp hồ sơ thực tập tại [tên doanh nghiệp], đang chờ giảng viên xác nhận: không nộp thêm hồ sơ hay đơn xin đi thực tập |
| 13 | MSG13 | Toast (error) | A mandatory check fails when the student submits the registration | Hồ sơ chưa đạt: [danh sách mục chưa đạt] |
| 14 | MSG14 | Toast (error) | The student has no supervising lecturer at submission | Chưa có giảng viên phụ trách; liên hệ quản trị viên để được phân công |
| 15 | MSG15 | Status label | The registration is submitted and waits for the lecturer | Đã nộp hồ sơ, chờ giảng viên xác nhận |
| 16 | MSG16 | Notification (in-app and email) | The student submits the registration; sent to the supervising lecturer | Hồ sơ thực tập chờ xác nhận: [họ tên sinh viên] đã nộp hồ sơ thực tập. |
| 17 | MSG17 | Inline, in red under the reason field | A decision that needs a reason is sent with an empty reason | Cần nhập lý do cho quyết định này |
| 18 | MSG18 | Notification (in-app and email) | The lecturer confirms the registration; sent to the student | Hồ sơ thực tập đã được xác nhận. Hãy nộp đề cương. |
| 19 | MSG19 | Notification (in-app and email) | The lecturer requests a revision of the registration; sent to the student | Giảng viên yêu cầu sửa hồ sơ thực tập. [lý do] |
| 20 | MSG20 | Notification (in-app and email) | The lecturer rejects the registration; sent to the student | Hồ sơ thực tập bị từ chối. [lý do] |
| 21 | MSG21 | Toast (error) | The record's status changed before the decision was saved | Không thể chuyển [thực thể] từ '[trạng thái hiện tại]' sang '[trạng thái mới]' |
| 22 | MSG22 | Toast (error) | A user opens a registration outside their scope | Bạn không có quyền xem hồ sơ này |
| 23 | MSG23 | Status label | The student opens the outline page before the registration is confirmed | Bạn nộp được đề cương sau khi giảng viên xác nhận hồ sơ. |
| 24 | MSG24 | Button state | The system checks the outline and asks the AI/LLM Service for comments | Đang kiểm tra và nhờ AI nhận xét... |
| 25 | MSG25 | Inline, in the list "Cần sửa trước khi nộp" | The outline is shorter than the minimum length | Đề cương cần ít nhất 50 ký tự (hiện [số ký tự]). |
| 26 | MSG26 | Inline, in the list "Cần sửa trước khi nộp" | A required outline section is missing | Chưa thấy phần "[tên phần]" trong đề cương. |
| 27 | MSG27 | Inline, in the AI comments | The AI/LLM Service finds no learning outcome of the cohort in the outline | Chưa thấy đề cương phủ chuẩn đầu ra nào của khóa; hãy nêu rõ công việc gắn với kiến thức, kỹ năng cần đạt. |
| 28 | MSG28 | Toast | The outline is submitted | Đã nộp đề cương, đã gửi giảng viên duyệt. |
| 29 | MSG29 | Notification (in-app and email) | The student submits an outline; sent to the supervising lecturer | Đề cương chờ duyệt: [họ tên sinh viên] đã nộp đề cương thực tập. |
| 30 | MSG30 | Notification (in-app and email) | The lecturer approves the outline; sent to the student | Đề cương đã được duyệt. Bạn có thể bắt đầu thực tập. |
| 31 | MSG31 | Notification (in-app and email) | The lecturer requests a revision of the outline; sent to the student | Giảng viên yêu cầu sửa đề cương. [lý do] |
| 32 | MSG32 | Notification (in-app and email) | The lecturer rejects the outline; sent to the student | Đề cương bị từ chối. [lý do] |
| 33 | MSG33 | Toast (error) | The AI/LLM Service cannot produce a comment for the lecturer | Không lấy được nhận xét của AI |
