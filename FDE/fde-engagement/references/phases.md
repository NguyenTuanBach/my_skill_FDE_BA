# Năm giai đoạn của một dự án FDE

Thời lượng là gợi ý, tổng hợp từ playbook của Umbrex và Perspective AI; hai nguồn này không khớp nhau hoàn toàn và đều là khung của tác giả, không phải chuẩn. Dự án thật có thể ngắn hoặc dài hơn.

| Giai đoạn | Câu hỏi phải trả lời | Tài liệu nhỏ nhất đủ dùng | Skill | Cổng để đi tiếp |
|---|---|---|---|---|
| 0. Nhận việc (tuần 0) | Có đáng làm không, ai chịu trách nhiệm? | Bản nháp brief | `fde-engagement` | Có người chịu trách nhiệm phía khách và ngày cấp quyền truy cập |
| 1. Tìm hiểu (tuần 1-2) | Vấn đề thật là gì? | Biên bản họp, luồng hiện tại, brief đã chốt | `fde-customer-meeting`, `flowchart-bpmn` | Khách xác nhận bằng văn bản: vấn đề, SC, ngoài phạm vi |
| 2. Dựng thử (tuần 2-4) | Cách này có chạy trên dữ liệu thật không? | Bản dùng thử, bộ ca kiểm thử, một trang giải pháp | `prototype`, `fde-testing`, `fde-solution-doc` | Người dùng thật đã thử; biết tỷ lệ đạt |
| 3. Đưa vào dùng (tuần 5-10) | Chạy ổn định và có người dùng không? | Kế hoạch kiểm thử, đặc tả tích hợp, hướng dẫn vận hành, hướng dẫn một trang | `fde-testing`, `uat-plan`, `fde-solution-doc` | Đạt ngưỡng, có cách quay lui, có người trực |
| 4. Bàn giao (2-6 tuần cuối) | Khách tự chạy được khi mình rời đi không? | Phiếu bàn giao, báo cáo kết quả, danh sách tái sử dụng | `fde-solution-doc`, `fde-engagement` | Người nhận tự xử lý được một sự cố diễn tập |

Kiểm thử không phải một giai đoạn riêng: bộ ca bắt đầu từ giai đoạn 1, lấy từ chính ví dụ khách kể trong buổi họp.

## Xác định đang ở đâu

Không hỏi "đang tuần mấy" mà nhìn bằng chứng. Giai đoạn hiện tại là giai đoạn đầu tiên **chưa qua cổng**, kể cả khi nhóm đã viết code. Đã có bản chạy nhưng chưa ai chốt SC thì vẫn đang ở giai đoạn 1.

## Dấu hiệu cảnh báo

| Dấu hiệu | Thường có nghĩa là | Việc nên làm |
|---|---|---|
| Chỉ nói chuyện với sếp, chưa gặp người dùng | Đang giải bài toán được kể lại | Xin 30 phút ngồi cạnh một người dùng |
| Hai tuần chưa có dữ liệu thật | Rủi ro lớn nhất chưa ai nhận | Báo vàng, ghi tên người và ngày |
| Khách khen demo nhưng không ai dùng lại | Đẹp chứ chưa hữu ích | Xem người dùng làm một ca thật, không hướng dẫn |
| Mỗi tuần thêm một yêu cầu | Ngoài phạm vi chưa được viết ra | Dùng mục Scope change |
| Chỉ mình biết cách sửa | Chưa bàn giao được | Viết hướng dẫn vận hành, cho người nhận làm thử |
| Tài liệu dài hơn thời gian khách có để đọc | Viết để an toàn, không phải để quyết định | Rút về một trang, phần còn lại thành liên kết |

## Mượn từ tài liệu BA

| Tài liệu BA | Rút gọn cho FDE | Khi nào giữ bản đầy đủ |
|---|---|---|
| SRS | Brief một trang có SC | Hợp đồng, đấu thầu hoặc ngành có kiểm toán yêu cầu |
| Đặc tả use case | Bảng luồng hiện tại và luồng mới | Luồng nhiều nhánh, đội khác sẽ code (`uc-company`) |
| User story, AC | Dòng ca kiểm thử có đáp án đúng | Có đội phát triển làm theo sprint (`user-story-ac-writer`) |
| NFR | 3-5 dòng trong giải pháp: tốc độ, bảo mật, chi phí, dữ liệu lưu ở đâu | Hệ thống lớn, có yêu cầu pháp lý (`srs-nfr`) |
