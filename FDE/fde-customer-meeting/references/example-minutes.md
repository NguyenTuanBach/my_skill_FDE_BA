# Ví dụ: từ ghi chú thô đến biên bản và email

*Công ty, tên người và số liệu đều là giả định.*

## Ghi chú thô

> họp Minh Phát thứ 3. anh Long GĐ muốn chatbot trả lời khách 24/7, "bên kia họ có rồi". chị Hạnh: thật ra tụi em tìm chính sách mệt nhất, có 40 file, có hôm lấy nhầm bản 2024. mở máy cho xem, tìm 9 phút. ví dụ máy bơm mua 14 tháng, bảo hành 12 nhưng đợt khuyến mãi tháng 3 được 18 nên vẫn được. anh Long: thử nội bộ trước cũng được, ok làm vậy đi. Tú IT chắc gửi được quyền ticket tuần này. dữ liệu gửi ra ngoài thì để hỏi lại. Long hỏi bao giờ xong

## Biên bản

**Điều quan trọng nhất vừa biết:** chỗ mất thời gian là nhân viên tìm đúng bản chính sách, không phải thiếu người trực ngoài giờ.

- **Khách yêu cầu:** chatbot trả lời khách 24/7 (anh Long; lý do nêu ra: đối thủ đã có).
- **Vấn đề phía sau (nhận định của mình):** nhân viên tìm trong 40 file và có lúc lấy nhầm bản cũ. Dựa vào lời chị Hạnh và một lần quan sát; cần thêm số liệu về tỷ lệ nhầm.

| Quyết định | Ai quyết |
|---|---|
| Thử với nhân viên nội bộ trước, chưa mở cho khách hàng | Anh Long |

| Việc | Ai nhận | Hạn |
|---|---|---|
| Cấp quyền đọc ticket | anh Tú `[cần xác nhận]`: "chắc gửi được" chưa phải nhận việc | tuần này `[cần xác nhận]` |
| Trả lời về mốc thời gian | FDE | `[cần xác nhận]` |

| Sự thật | Nguồn |
|---|---|
| Có 40 file chính sách | Chị Hạnh nói |
| Một lần tìm mất 9 phút | Mình quan sát, chỉ một lần, chưa dùng làm số trung bình |

| Ví dụ thật | Kết quả đúng | Ai xác nhận |
|---|---|---|
| Máy bơm mua 14 tháng, bảo hành chuẩn 12 tháng, mua trong đợt khuyến mãi tháng 3 | Còn bảo hành, vì đợt đó được 18 tháng | Chị Hạnh |

| Mã | Câu hỏi mở | Ai trả lời |
|---|---|---|
| Q-02 | Nội dung yêu cầu có được gửi ra dịch vụ AI bên ngoài không? | `[cần xác nhận]` |

## Email gửi khách

> Chào anh Long, chị Hạnh, anh Tú,
>
> Cảm ơn anh chị về buổi trao đổi hôm nay. Em tóm tắt lại:
>
> **Đã thống nhất:** thử với nhân viên CSKH trước, chưa mở cho khách hàng.
>
> **Nhờ anh chị xác nhận:** anh Tú cấp quyền đọc hệ thống ticket trong tuần này được không ạ? Và ai là người trả lời được câu hỏi: nội dung yêu cầu có được gửi ra dịch vụ AI bên ngoài không?
>
> **Bên em:** gửi mốc thời gian sau khi xem dữ liệu.
>
> Có chỗ nào chưa đúng anh chị nhắn em trước thứ Năm nhé.

Email không nhắc "yêu cầu chatbot chưa có căn cứ": đó là nhận định nội bộ, nên nói trực tiếp với anh Long khi đã có số liệu.
