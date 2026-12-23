# Kế hoạch kiểm thử: <dự án>, phiên bản <số>

**Quyết định cần đưa ra:** <mở cho ai dùng, trước ngày nào>, người quyết: <tên>

## Đo cái gì

| Tiêu chí | Ngưỡng | Đo bằng | Khi nào |
|---|---|---|---|
| SC-<số> | <số> | <bộ ca / đo khi dùng thật / UAT> | <ngày> |

## Kiểm những phần nào

| Phần | Cách kiểm | Ai làm |
|---|---|---|
| Kết quả của AI, ghép dữ liệu | Bộ ca có đáp án (`fde-testing`) | <tên> |
| Màn hình, luồng, quyền | Test case chức năng (`test-case-writer`) | <tên> |
| Tích hợp: mất kết nối, gửi trùng, dữ liệu trống | Danh sách lỗi trong đặc tả tích hợp | <tên> |
| Dùng được trong công việc | UAT với người dùng (`uat-plan`) | <tên> |

**Không kiểm lần này:** <phần>, vì <lý do>, rủi ro: <rủi ro>

## Điều kiện

- Bắt đầu khi: <bản chạy được trên môi trường thử, đáp án đã duyệt, dữ liệu đã che thông tin cá nhân>
- Dừng giữa chừng khi: <lỗi nghiêm trọng>
- GO khi: mọi ngưỡng đạt, không ca bắt buộc nào trượt, không còn lỗi Nghiêm trọng hoặc Cao

## Lịch và môi trường

| Việc | Ngày | Ai |
|---|---|---|
| Chốt đáp án | <ngày> | <chuyên gia phía khách> |
| Chạy lần 1 | <ngày> | <tên> |
| Sửa và chạy lại toàn bộ | <ngày> | <tên> |

Môi trường: <địa chỉ, phiên bản, dữ liệu>
