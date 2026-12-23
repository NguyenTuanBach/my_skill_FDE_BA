# Tích hợp: <hệ thống của mình> với <hệ thống của khách>

Phục vụ: SC-<số> | Người phụ trách phía khách: <tên> | Phía mình: <tên> | Đã thử với dữ liệu thật: <có, ngày | chưa>

## Kết nối

| Mục | Nội dung |
|---|---|
| Cách kết nối | <REST API, file, cơ sở dữ liệu, webhook> |
| Môi trường | Thử: <địa chỉ> / Thật: <địa chỉ> |
| Xác thực | <cách>, bí mật cất ở <nơi>, hết hạn <ngày>, ai gia hạn <tên> |
| Giới hạn | <số lần gọi, kích thước, giờ bảo trì> |
| Tần suất, độ trễ chấp nhận được | <số> |

## Thao tác

| Mã | Đọc / Ghi | Việc | Lệnh gọi | Khi nào gọi |
|---|---|---|---|---|
| OP-1 | <Đọc> | <việc> | <phương thức, đường dẫn> | <sự kiện> |

Ví dụ thật cho từng thao tác (đã che thông tin cá nhân):

```
<yêu cầu gửi đi>
<phản hồi nhận về>
```

## Ánh xạ dữ liệu

| Trường nguồn | Ví dụ thật | Trường đích | Quy đổi | Khi trống hoặc sai |
|---|---|---|---|---|
| <trường> | <giá trị> | <trường> | <quy đổi> | <cách xử lý> |

## Lỗi

| Tình huống | Hệ thống làm gì | Người dùng thấy gì | Báo cho ai |
|---|---|---|---|
| Hết hạn xác thực | <xử lý> | <thông báo> | <tên> |
| Quá giới hạn gọi | <chờ bao lâu, thử lại mấy lần> | <thông báo> | <tên> |
| Mất kết nối giữa lúc ghi | <kiểm tra đã ghi chưa rồi mới gửi lại> | <thông báo> | <tên> |
| Dữ liệu sai định dạng | <xử lý> | <thông báo> | <tên> |

## Chỉ khi có thao tác ghi

Mã chống trùng: <trường> | Người duyệt: <vai trò> | Cách hoàn tác: <cách>
