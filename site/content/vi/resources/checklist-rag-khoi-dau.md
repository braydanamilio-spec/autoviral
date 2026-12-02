---
id: rag
title: Checklist khởi đầu RAG (bản in)
description: Checklist từng bước để lên kế hoạch, xây dựng và kiểm thử dự án retrieval-augmented generation (RAG) đầu tiên của bạn.
date: 2026-11-22
---

## Quyết định

- [ ] Tài liệu quá lớn để dán vào mọi prompt.
- [ ] Tôi đã chọn một trường hợp nhỏ nhưng có thật (ví dụ một bộ FAQ hoặc một cuốn hướng dẫn).
- [ ] Tôi biết ai được xem tài liệu nào (quy tắc truy cập).

## Chuẩn bị kiến thức

- [ ] Đã thu thập và làm sạch tài liệu (bỏ menu, nội dung trùng).
- [ ] Đã chia thành chunk theo tiêu đề và đoạn văn, có chồng lấn một chút.
- [ ] Mỗi chunk giữ tiêu đề và nguồn để có thể trích dẫn.
- [ ] Embedding được tạo bằng một mô hình embedding, dùng cho cả chunk lẫn câu hỏi.
- [ ] Chunk và embedding được lưu trong chỉ mục (kho vector hoặc cơ sở dữ liệu có tìm kiếm vector).

## Trả lời

- [ ] Câu hỏi được embed bằng cùng mô hình.
- [ ] Lấy 3 đến 5 chunk hàng đầu (thử tìm kiếm lai cho các thuật ngữ chính xác).
- [ ] Prompt nêu rõ: chỉ trả lời dựa trên các đoạn, trích dẫn [n], nói rõ nếu không tìm thấy.

## Kiểm thử

- [ ] 20 câu hỏi kiểm thử có đáp án và trang nguồn đã biết.
- [ ] Mỗi kết quả được đánh dấu đúng, đúng một phần hoặc sai.
- [ ] Với mỗi lỗi, tôi ghi lại: lỗi truy xuất hay lỗi sinh câu trả lời.
- [ ] Tôi chỉ thay đổi một thứ mỗi lần: kích thước chunk, tìm kiếm lai, xếp hạng lại, prompt.

## Ra mắt

- [ ] Người dùng nhìn thấy nguồn.
- [ ] Có cách để báo câu trả lời sai.
- [ ] Phiên bản tài liệu cũ đã được gỡ hoặc gắn nhãn.
- [ ] Đã kiểm tra chính sách quyền riêng tư của mọi nhà cung cấp liên quan.

## Prompt cho bước sinh câu trả lời

```
Hãy trả lời câu hỏi chỉ dựa trên các đoạn bên dưới.
Nếu các đoạn không chứa câu trả lời, hãy nói rằng bạn không tìm thấy.
Sau mỗi nhận định, ghi số thứ tự đoạn dạng [2].
```
