# Brief: Trợ lý tra cứu bảo hành

*Ví dụ: công ty, tên người và số liệu đều là giả định.*

Khách hàng: Minh Phát (phân phối thiết bị điện) | Người chịu trách nhiệm phía khách: chị Hạnh, trưởng nhóm CSKH | FDE: Nam | Cập nhật: tuần 2

## Vấn đề

- **Khách yêu cầu:** "Làm cho anh con chatbot trả lời khách 24/7."
- **Vấn đề phía sau:** 6 nhân viên CSKH mất trung bình 12 phút cho một yêu cầu bảo hành, phần lớn để tìm đúng phiên bản chính sách trong 40 file PDF. Tìm nhầm bản cũ thì trả lời sai và phải đền.
- **Căn cứ:** ngồi cạnh 2 nhân viên trong một buổi sáng; đọc 100 yêu cầu đã đóng, 8 yêu cầu dùng nhầm chính sách cũ. Chưa thấy bằng chứng khách cần trả lời ngoài giờ.

## Tiêu chí thành công

| Mã | Tiêu chí | Hiện tại | Mục tiêu | Cách đo | Người xác nhận |
|---|---|---|---|---|---|
| SC-01 | Gợi ý đúng nội dung và đúng điều khoản | 92/100 (người làm) | từ 95% ca kiểm thử | Bộ ca có đáp án chị Hạnh duyệt | Chị Hạnh |
| SC-02 | Không có căn cứ thì phải nói không biết | chưa áp dụng | 100% ca loại này | Bộ ca, nhóm "ngoài tài liệu" | Chị Hạnh |
| SC-03 | Thời gian xử lý một yêu cầu | 12 phút | tối đa 5 phút | Trung bình trên hệ thống ticket, 2 tuần | Anh Tú, IT |
| SC-04 | Nhân viên dùng thật | 0/6 | 5/6 dùng mỗi ngày ở tuần thứ 4 | Nhật ký sử dụng | Chị Hạnh |

## Phạm vi

- **Làm:** nhân viên dán câu hỏi, trợ lý gợi ý câu trả lời kèm điều khoản và phiên bản; nhân viên sửa rồi mới gửi.
- **Không làm:** tự trả lời khách; duyệt đền bù; đọc ảnh hóa đơn.
- **Để sau:** chatbot 24/7, xét lại khi SC-01 giữ được 4 tuần.
- **Lát cắt đầu tiên:** 1 nhóm hàng (máy bơm), 2 nhân viên dùng thử, cuối tuần 3.

## Cần từ khách

| Việc | Ai | Hạn |
|---|---|---|
| 40 file chính sách, ghi rõ bản nào còn hiệu lực | Chị Hạnh | thứ 4 tuần 2 |
| Quyền đọc hệ thống ticket | Anh Tú | thứ 6 tuần 2 |

## Rủi ro và câu hỏi mở

| Mã | Nội dung | Ảnh hưởng nếu sai | Ai trả lời | Hạn |
|---|---|---|---|---|
| Q-01 | Hai chính sách mâu thuẫn thì theo bản nào? | Gợi ý sai có căn cứ, khó phát hiện | Chị Hạnh | tuần 2 |
| Q-02 | Nội dung yêu cầu có được gửi ra dịch vụ AI bên ngoài không? | Phải đổi cách triển khai | Anh Tú | tuần 2 |

Xác nhận của khách: chị Hạnh, qua email, thứ 6 tuần 2
