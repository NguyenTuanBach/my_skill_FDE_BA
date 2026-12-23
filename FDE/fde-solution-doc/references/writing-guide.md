# Cách viết những phần khó

Ví dụ dùng chung một dự án giả định: trợ lý tra cứu bảo hành cho 6 nhân viên CSKH.

## Luồng hiện tại và luồng mới

Viết thành một bảng, mỗi dòng một bước. Bước nào không đổi thì ghi "Như cũ", bước nào biến mất thì ghi "Bỏ". Cột cuối buộc mình nói rõ lợi ích.

| Bước | Hiện tại | Mới | Khác gì |
|---|---|---|---|
| 1 | Nhân viên đọc yêu cầu | Như cũ | |
| 2 | Mở thư mục 40 file PDF, đoán tên file | Dán yêu cầu vào trợ lý | Bỏ bước tìm file |
| 3 | Đọc, tìm điều khoản | Đọc gợi ý kèm điều khoản, số phiên bản | Thấy ngay bản nào còn hiệu lực |
| 4 | Viết câu trả lời | Sửa gợi ý rồi gửi | Người vẫn chịu trách nhiệm |

Luồng nhiều nhánh thì vẽ thêm bằng `flowchart-bpmn`.

## Khi hỏng thì sao

| Kém | Tốt |
|---|---|
| "Hệ thống xử lý lỗi phù hợp" | "Dịch vụ AI không trả lời trong 20 giây: hiện 'Chưa gợi ý được, anh/chị tra thủ công', mở sẵn thư mục chính sách. Không tự thử lại quá 2 lần." |

Với mỗi phần phụ thuộc, trả lời bốn câu: chết thì sao, chậm thì sao, trả về sai thì sao, ai được báo.

## Ghi dữ liệu vào hệ thống của khách

Đọc nhầm thì hiển thị sai; ghi nhầm thì phải đi sửa dữ liệu thật. Với mỗi thao tác ghi, nêu:

1. **Chống trùng:** gửi lại cùng một yêu cầu có tạo hai bản ghi không? Dùng mã duy nhất nào?
2. **Không rõ kết quả:** mất kết nối sau khi gửi thì kiểm tra xem đã ghi chưa, rồi mới gửi lại.
3. **Duyệt:** ai bấm xác nhận, giới hạn bao nhiêu mỗi lần?
4. **Hoàn tác:** sửa lại bằng cách nào, trong bao lâu?

Chưa trả lời được cả bốn thì bản đầu tiên chỉ nên đọc.

## Ánh xạ dữ liệu

Lấy bản ghi thật (đã che thông tin cá nhân) để điền, đừng chép từ tài liệu API. Chỗ hay sai: ngày giờ và múi giờ, ô trống khác số 0, mã trùng giữa hai chi nhánh, tiếng Việt có dấu, trường "bắt buộc" nhưng thực tế để trống.

| Trường nguồn | Ví dụ thật | Trường đích | Quy đổi | Khi trống hoặc sai |
|---|---|---|---|---|
| `ngay_mua` | `03/04/2026` | `purchase_date` | ngày/tháng/năm sang ISO | Hỏi nhân viên, không đoán |

## Phần có AI

Nêu thêm:

- AI **được** quyết gì và **không được** quyết gì; ai là người bấm nút cuối.
- Nguồn nó được phép dùng, và nó làm gì khi nguồn không có câu trả lời.
- Phép tính, quyền và kiểm tra dữ liệu nằm trong code, không nằm trong lời nhắc: lời nhắc hướng dẫn AI, không ngăn được nó.
- Phiên bản mô hình và lời nhắc đang chạy, tỷ lệ đạt của bộ ca (`fde-testing`), và khi đổi một trong hai thì phải chạy lại bộ ca.
- Chi phí ước tính cho một lần dùng, kèm phép tính.

## Quyết định quan trọng

| Quyết định | Đã bỏ phương án | Lý do | Xét lại khi |
|---|---|---|---|
| Gợi ý cho nhân viên, không trả lời thẳng khách | Chatbot công khai | Trả lời sai thì phải đền, chưa có số liệu về độ đúng | Đạt SC-01 bốn tuần liền |
