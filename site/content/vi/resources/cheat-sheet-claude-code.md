---
id: claude-code
title: Cheat-sheet Claude Code cho người mới (bản in)
description: Các bước buổi đầu, lệnh slash thông dụng, thói quen an toàn và mẫu prompt cho các tác vụ lập trình.
date: 2026-11-24
---

## Buổi làm việc đầu tiên

- [ ] Dự án nằm trong kho Git và đã commit.
- [ ] Tôi cài Claude Code theo hướng dẫn chính thức, hiện hành.
- [ ] Tôi khởi động nó từ thư mục dự án bằng `claude`.
- [ ] Tôi nhờ một bản tổng quan chỉ đọc về dự án trước.
- [ ] Tôi chạy `/init` và chỉnh sửa CLAUDE.md được tạo ra.
- [ ] Tôi thực hiện một thay đổi nhỏ và xem lại diff.

## Lệnh (gõ `/help` để xem danh sách hiện hành)

| Lệnh | Công dụng |
| --- | --- |
| `/help` | Liệt kê các lệnh |
| `/init` | Tạo CLAUDE.md khởi đầu |
| `/clear` | Bắt đầu mới cho một việc mới |
| `/compact` | Tóm tắt một phiên dài |
| `/model` | Chọn mô hình |

## Mẫu prompt cho mã

```
Mục tiêu: [điều gì cần chạy được]
Triệu chứng hoặc ngữ cảnh: [hiện tại đang xảy ra gì]
Tệp: [đường dẫn liên quan]
Ranh giới: [không được động vào gì]
Xác minh: [chạy kiểm thử hoặc lệnh nào]
```

Với việc lớn, thêm: "Hãy đề xuất kế hoạch trước. Chưa chỉnh sửa gì cả."

## An toàn

- [ ] Commit trước các thay đổi lớn; dùng nhánh riêng cho thí nghiệm.
- [ ] Đọc mọi lệnh trước khi duyệt, nhất là xóa, sudo và cài đặt.
- [ ] Không để bí mật trong tệp mà công cụ đọc được; dùng biến môi trường.
- [ ] Chạy kiểm thử và đọc `git diff` trước khi commit.
- [ ] Thận trọng với văn bản không đáng tin từ issue và trang web.

## Giữ ngữ cảnh gọn

- [ ] `/clear` giữa các việc không liên quan.
- [ ] `/compact` khi một việc dài có lịch sử cồng kềnh.
- [ ] Giữ CLAUDE.md ngắn và chính xác.

Lệnh và tính năng có thể thay đổi. Tài liệu chính thức là nguồn đáng tin cậy nhất.
