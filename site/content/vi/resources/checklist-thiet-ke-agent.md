---
id: agents
title: Checklist thiết kế AI agent (bản in)
description: Checklist giúp chọn giữa workflow và agent, đồng thời triển khai agent đầu tiên một cách an toàn.
date: 2026-11-23
---

## Tôi có cần agent không?

- [ ] Một prompt đơn lẻ không làm được việc này.
- [ ] Các bước phụ thuộc vào những gì tìm thấy dọc đường (nếu không, hãy dùng workflow cố định).
- [ ] Kết quả có thể được kiểm tra bằng kiểm thử, quy tắc hoặc con người.

## Xác định công việc

- [ ] Một mục tiêu hẹp với vạch đích rõ ràng.
- [ ] Chỉ dẫn bằng văn bản: mục tiêu, công cụ được phép, việc cần làm khi không chắc.
- [ ] Có quy tắc về lúc nào phải dừng lại hỏi con người.

## Công cụ

- [ ] Bắt đầu với công cụ chỉ đọc: tìm kiếm, đọc, liệt kê.
- [ ] Mỗi công cụ có tên rõ ràng, mô tả rõ và hành động nhỏ, tập trung.
- [ ] Thông báo lỗi giải thích nên thử gì tiếp theo.
- [ ] Công cụ ghi, gửi và xóa được thêm sau cùng, nếu thật sự cần.

## Giới hạn và an toàn

- [ ] Đã đặt số bước tối đa, ngân sách token và thời gian chờ.
- [ ] Con người duyệt mọi việc không thể hoàn tác hoặc tốn kém.
- [ ] Văn bản từ trang web và email được coi là dữ liệu, không phải chỉ dẫn.
- [ ] Quyền truy cập tối thiểu vào tệp, tài khoản và thông tin bí mật.
- [ ] Có log đầy đủ về các lượt gọi công cụ và kết quả.

## Kiểm thử và cải thiện

- [ ] 10 đến 20 ví dụ thật kèm kết quả mong đợi.
- [ ] Theo dõi tỷ lệ thành công, chi phí mỗi lần chạy và các kiểu thất bại.
- [ ] Cải thiện công cụ và chỉ dẫn trước khi chọn mô hình lớn hơn.

## Vòng lặp

```
mục tiêu -> mô hình quyết định -> công cụ chạy -> kết quả trả về mô hình -> lặp lại đến khi xong
```
