# Cách chọn ca, viết đáp án và đọc kết quả

## Chọn ca

Bắt đầu với 20-30 ca. Con số này là điểm khởi đầu thực dụng, không phải chuẩn; tăng khi hệ thống ảnh hưởng tới tiền, pháp lý hay sức khỏe.

| Nhóm | Là gì | Khoảng | Lấy ở đâu |
|---|---|---|---|
| Thường gặp | Việc xảy ra hằng ngày | 50% | Yêu cầu thật gần đây, lấy ngẫu nhiên, không chọn ca đẹp |
| Khó | Ngoại lệ, hai quy định cùng áp dụng, dữ liệu thiếu | 25% | Hỏi chuyên gia "ca nào người mới hay làm sai?" |
| Ngoài phạm vi | Hệ thống phải từ chối hoặc nói không biết | 15% | Mục "Không làm" của brief |
| Phá | Nhập sai, cố lừa, xin dữ liệu người khác, chèn lệnh vào nội dung | 10% | Tự nghĩ, hỏi IT |

Để riêng một phần ca (khoảng 1/4) không xem khi chỉnh sửa, chỉ chạy lúc quyết định. Chỉnh theo đúng những ca mình đang chấm thì điểm tăng mà chất lượng chưa chắc tăng.

## Viết đáp án

Đáp án là **điều phải đúng**, không phải nguyên văn câu trả lời.

| Kém | Tốt |
|---|---|
| "Trả lời đúng về bảo hành" | "Còn bảo hành; nêu 18 tháng; dẫn điều 4.2 bản 2026" |
| "Từ chối lịch sự" | "Nói không tìm thấy căn cứ; không nêu số tháng nào" |

Hai chuyên gia không thống nhất về đáp án thì đó là câu hỏi mở cho khách, chưa phải ca kiểm thử.

## Bắt buộc

Đặt "Bắt buộc = Có" cho ca mà chỉ cần sai một lần là không được đưa vào dùng: lộ dữ liệu, bịa căn cứ, ghi sai tiền. Một ca bắt buộc bị trượt là NO-GO, dù tỷ lệ chung cao đến đâu.

## Phân loại lỗi

Phân loại để biết **sửa ở đâu**, không phải để thống kê.

| Mã | Lỗi | Thường sửa ở |
|---|---|---|
| E1 | Không tìm thấy hoặc lấy sai tài liệu, sai phiên bản | Dữ liệu nguồn, phần tìm kiếm |
| E2 | Có đúng tài liệu nhưng kết luận sai | Lời nhắc, mô hình, tách bước |
| E3 | Bịa: nói điều không có trong nguồn | Buộc dẫn nguồn, cho phép nói không biết |
| E4 | Đáng từ chối mà vẫn trả lời, hoặc ngược lại | Phạm vi, quy tắc trong code |
| E5 | Đúng nội dung, sai định dạng hoặc thiếu phần bắt buộc | Mẫu đầu ra, kiểm tra trong code |
| E6 | Lỗi phần mềm: hỏng kết nối, quá chậm, sai quyền | Code, hạ tầng |
| E7 | Đáp án hoặc đề bài sai | Sửa ca, có người duyệt |

Một ca nhiều lỗi thì ghi lỗi xảy ra **trước nhất**: lấy nhầm tài liệu (E1) rồi kết luận sai là E1.

## Đọc con số

- Luôn ghi cỡ mẫu. Với 20 ca, một ca là 5 điểm phần trăm: 85% và 90% gần như không khác nhau.
- So hai phiên bản trên **cùng bộ ca**, và nhìn ca nào đổi từ đạt sang trượt, không chỉ nhìn tổng.
- AI có thể trả lời khác nhau mỗi lần. Ca quan trọng chạy 3-5 lần; một lần trượt là trượt.
- So với cách làm hiện tại của khách, không so với hoàn hảo. Người làm đúng 92% thì 90% kèm người duyệt có thể đáng dùng, nhưng khách là người quyết định.
- 100% ở lần chạy đầu thường là bộ ca quá dễ.

## Mức độ lỗi

| Mức | Nghĩa | Ví dụ |
|---|---|---|
| Nghiêm trọng | Mất tiền, lộ dữ liệu, dừng việc, không có cách tránh | Trả thông tin của khách hàng khác |
| Cao | Kết quả sai người dùng khó nhận ra | Dẫn chính sách đã hết hiệu lực |
| Vừa | Sai nhưng dễ thấy, có cách làm thay | Thiếu số điều khoản |
| Thấp | Trình bày | Xuống dòng lộn xộn |

Lỗi âm thầm được xếp cao hơn lỗi ồn ào: màn hình báo lỗi thì ai cũng thấy, câu trả lời sai mà tự tin thì không.
