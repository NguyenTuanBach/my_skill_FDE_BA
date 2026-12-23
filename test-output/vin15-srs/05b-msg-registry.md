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
