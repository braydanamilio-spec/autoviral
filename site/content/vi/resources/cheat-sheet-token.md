---
id: tokens
title: Cheat-sheet về token (bản in)
description: Một trang với quy tắc ước lượng token, bảng kích thước và checklist 10 điểm để tiêu tốn ít token hơn.
date: 2026-11-18
---

## Token là gì

- Token là một mẩu văn bản: một từ, một phần của từ, một dấu câu hoặc một đoạn mã.
- Cả token đầu vào (phần bạn gửi) và token đầu ra (phần mô hình viết) đều được tính.
- Cửa sổ ngữ cảnh = số token tối đa mô hình xử lý được trong một cuộc trò chuyện, gồm cả đầu vào và đầu ra.

## Quy tắc kinh nghiệm (văn bản tiếng Anh)

| Mục | Số token xấp xỉ |
| --- | --- |
| 1 token | khoảng 4 ký tự hoặc 0,75 từ |
| 100 từ | 130 đến 140 |
| 1 trang (500 từ) | 650 đến 700 |
| 1.000 từ | 1.300 đến 1.400 |

Các ngôn ngữ khác, mã nguồn và dữ liệu định dạng nặng thường cần nhiều hơn. Muốn con số chính xác, hãy dùng công cụ đếm token của nhà cung cấp.

## Checklist tiết kiệm

- [ ] Tôi mở chat mới khi đổi chủ đề.
- [ ] Tôi yêu cầu định dạng và độ dài đầu ra cụ thể.
- [ ] Tôi chỉ dán phần liên quan của tài liệu.
- [ ] Tôi đã bỏ chữ ký, tiêu đề lặp lại và phần thừa.
- [ ] Tôi thay các lời giải thích dài bằng danh sách gạch đầu dòng ngắn.
- [ ] Tôi tái sử dụng chỉ dẫn cố định bằng prompt caching khi nhà cung cấp hỗ trợ.
- [ ] Tôi dùng mô hình nhỏ hơn cho tác vụ đơn giản.
- [ ] Tôi đã kiểm tra số token thực tế với những việc quan trọng hoặc tốn kém.
- [ ] Tôi biết rằng suy luận và kết quả từ công cụ có thể thêm token.
- [ ] Tôi nhờ mô hình tóm tắt các cuộc trò chuyện dài trước khi tiếp tục.

## Hãy nhớ

Ít token hơn, token tốt hơn: một prompt tập trung thường tốn ít hơn và cho câu trả lời tốt hơn.
