---
id: choose-approach
title: Bảng chọn Prompt, RAG hay Fine-tuning (bản in)
description: Tờ một trang giúp chọn giữa prompt, RAG và fine-tuning, với bảng triệu chứng và checklist đánh giá.
date: 2026-12-02
---

## Thứ tự nên theo

1. Định nghĩa câu trả lời tốt trông như thế nào.
2. Thử **prompt** trước.
3. Thêm **RAG** nếu mô hình thiếu kiến thức.
4. Cân nhắc **fine-tuning** cho hành vi, phong cách hoặc định dạng ở quy mô lớn.

## Nhìn nhanh

| | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Thay đổi | Điều bạn hỏi | Điều mô hình thấy | Cách mô hình cư xử |
| Tốt nhất cho | Đa số tác vụ, giọng điệu, định dạng | Kiến thức riêng hoặc hay đổi | Phong cách, định dạng nhất quán ở quy mô lớn |
| Công sức | Thấp | Trung bình | Cao |
| Tốc độ thay đổi | Vài phút | Vài giờ đến vài ngày | Lâu hơn |
| Yếu ở | Thiếu dữ kiện | Phong cách và kỹ năng sâu | Thêm dữ kiện hay thay đổi |

## Tôi đang gặp triệu chứng nào?

| Điều tôi thấy | Nên thử |
| --- | --- |
| Trả lời mơ hồ hoặc sai định dạng | Prompt tốt hơn và ví dụ |
| Không biết tài liệu của chúng tôi | RAG |
| Dữ kiện thay đổi thường xuyên | RAG |
| Phải dẫn nguồn | RAG |
| Cùng một giọng văn nghiêm ngặt mọi lần, khối lượng lớn | Fine-tuning |
| Prompt rất dài mà vẫn thiếu nhất quán | Fine-tuning hoặc tái cấu trúc |

## Checklist đánh giá

- [ ] Tôi đã viết 20 đến 50 ca thử thực tế.
- [ ] Tôi đã thêm ca khó và ca "tôi không biết".
- [ ] Tôi đã xác định cách chấm: đúng, đúng định dạng, đúng giọng.
- [ ] Tôi để riêng một số ca làm kiểm tra cuối.
- [ ] Tôi đã đo trước khi thay đổi bất cứ điều gì.
- [ ] Mỗi lần tôi chỉ đổi một thứ và chạy lại cùng các ca.

## Trước khi chọn hướng tốn kém

- [ ] Tôi đã chứng minh prompt là chưa đủ.
- [ ] Tôi biết ai sẽ bảo trì tài liệu hoặc dữ liệu huấn luyện.
- [ ] Tôi đã xem tài liệu hiện hành của nhà cung cấp về hỗ trợ và giới hạn.

## Ghi nhớ

Prompt trước, truy xuất cho kiến thức, fine-tune cho hành vi, và để bằng chứng quyết định.
