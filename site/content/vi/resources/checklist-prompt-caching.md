---
id: caching
title: Checklist prompt caching (bản in)
description: Checklist trước khi triển khai để cấu trúc prompt sao cho văn bản lặp lại được tái sử dụng và chi phí AI thấp hơn.
date: 2026-11-20
---

## Caching có phù hợp với prompt này không?

- [ ] Cùng một đoạn văn bản dài (chỉ dẫn, tài liệu, ví dụ) được gửi nhiều lần.
- [ ] Yêu cầu đến đủ thường xuyên để tái sử dụng cache trước khi nó hết hạn.
- [ ] Prompt dài hơn độ dài tối thiểu có thể cache của nhà cung cấp.

Nếu cả ba điều đều đúng, caching nhiều khả năng sẽ có ích.

## Cấu trúc

- [ ] Nội dung ổn định đứng trước: chỉ dẫn, tài liệu tham khảo, ví dụ.
- [ ] Nội dung thay đổi đứng sau cùng: câu hỏi hiện tại của người dùng.
- [ ] Không có dấu thời gian, tên người dùng hay ID ngẫu nhiên ở gần đầu.
- [ ] Công cụ, ví dụ và tài liệu luôn theo cùng một thứ tự.
- [ ] Tôi tránh sửa nhỏ lời văn trong phần ổn định.

## Kiểm tra

- [ ] Tôi đã đọc báo cáo sử dụng: token ghi cache, đọc cache và đầu vào xử lý bình thường.
- [ ] Số lần đọc cache lớn hơn không từ yêu cầu thứ hai trở đi.
- [ ] Nếu số đọc bằng không, tôi so sánh hai prompt liên tiếp để tìm chỗ khác biệt đầu tiên.

## Hình dung về tiền tố

```
[ ổn định ]   chỉ dẫn hệ thống
[ ổn định ]   tài liệu tham khảo
[ ổn định ]   ví dụ mẫu
[ thay đổi ]  câu hỏi hiện tại   <- chỉ phần này là mới
```

## Lưu ý

- Giá, độ dài tối thiểu và thời gian sống của cache thay đổi. Hãy xem tài liệu hiện hành của nhà cung cấp.
- Caching không làm thay đổi câu trả lời. Nó thay đổi cách đầu vào lặp lại được xử lý và tính phí.
