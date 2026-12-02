---
id: choose-approach
title: Prompt, RAG hay fine-tuning: cách chọn
description: So sánh trực diện prompt, RAG và fine-tuning: bảng chấm điểm có trọng số, bảng triệu chứng và bộ thử 30 ca để chọn trước khi tốn tiền.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompt | rag | fine-tuning | đánh giá | chọn giải pháp
value: Bảng chấm điểm có trọng số và cách tự thử với bộ ca nhỏ để chọn giữa prompt, RAG và fine-tuning bằng bằng chứng thay vì thói quen.
image: /img/resources/bang-chon-prompt-rag-fine-tuning.svg
image_alt: Biểu đồ cột điểm có trọng số của prompt, RAG và fine-tuning trong một dự án bot hỗ trợ ví dụ
---

Một nhóm làm bot hỗ trợ khách hàng. Câu trả lời lịch sự nhưng sai về chính sách hoàn tiền. Người này bảo "cần fine-tuning". Người kia bảo "cần cơ sở dữ liệu vector". Cả hai đều đoán. Lỗi ở đây là thiếu thông tin, và trong ba lựa chọn chỉ có một cách sửa đúng chỗ đó. Bài này đặt ba lựa chọn cạnh nhau, rồi chỉ cách chấm điểm bằng số liệu của chính bạn.

![Điểm có trọng số ví dụ: prompt 33, RAG 45, fine-tuning 20 (dự án giả định)|Điểm có trọng số cho một dự án ví dụ. Trọng số của bạn sẽ khác.](/img/resources/bang-chon-prompt-rag-fine-tuning.svg)

## Ba lựa chọn trong một hơi

- **Prompt** thay đổi câu bạn hỏi. Bạn viết chỉ dẫn rõ hơn, thêm ví dụ, quy định định dạng.
- **RAG** (sinh nội dung có truy xuất) thay đổi thứ mô hình nhìn thấy. Phần mềm của bạn tìm đúng đoạn văn và đưa vào prompt. Xem [RAG cho người mới](@guide:rag).
- **Fine-tuning** thay đổi cách mô hình cư xử. Bạn huấn luyện thêm trên các ví dụ về đầu ra mong muốn.

Một quy tắc hữu ích từ hướng dẫn về độ chính xác của OpenAI: chia vấn đề thành **vấn đề ngữ cảnh** (mô hình thiếu kiến thức) và **vấn đề hành vi** (định dạng, giọng văn, cách suy luận thiếu nhất quán). Vấn đề ngữ cảnh dẫn đến RAG. Vấn đề hành vi dẫn đến fine-tuning. Cả hai đều bắt đầu từ prompt, vì viết prompt tốt buộc bạn định nghĩa "tốt" là gì.

## So sánh trực diện

| Tiêu chí | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Thay đổi cái gì | Câu hỏi | Bằng chứng trong prompt | Thói quen của mô hình |
| Sửa lỗi thiếu thông tin | Chỉ khi bạn dán vào | Có, đây là việc của nó | Kém; thông tin dễ lỗi thời |
| Thông tin đổi mỗi tuần | Dán lại | Lập chỉ mục lại tài liệu | Huấn luyện lại |
| Chỉ ra nguồn | Chỉ khi đã dán nguồn | Có, biết đoạn nào được dùng | Không |
| Sửa giọng văn, định dạng, văn phong nghiêm ngặt | Thường được, nếu có ví dụ | Không phải việc của nó | Có, ở quy mô lớn |
| Thời gian thử | Vài phút | Vài giờ đến vài ngày | Vài ngày trở lên |
| Ai bảo trì | Người giữ prompt | Người giữ tài liệu | Người giữ dữ liệu huấn luyện |
| Lỗi điển hình | Prompt phình to, dễ vỡ | Bộ truy xuất trả sai đoạn | Dữ liệu huấn luyện ít hoặc khác dữ liệu thật |

Hãy coi bảng này là điểm khởi đầu. Tính năng và giới hạn của nhà cung cấp thay đổi, nên đọc tài liệu hiện hành trước khi quyết định (xem Nguồn).

## Chấm điểm cho dự án của bạn

Chọn 4 đến 6 tiêu chí quan trọng với bạn. Gán mỗi tiêu chí trọng số từ 1 đến 3. Chấm mỗi lựa chọn từ 1 (tệ) đến 5 (tốt). Nhân rồi cộng lại.

Đây là một bot hỗ trợ giả định. Trọng số và điểm là giả định để minh họa, không phải số đo thật.

| Tiêu chí | Trọng số | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| Câu trả lời luôn cập nhật | 3 | 2 | 5 | 1 |
| Phải trích nguồn | 3 | 2 | 5 | 1 |
| Văn phong nhất quán | 2 | 3 | 3 | 5 |
| Cài đặt ít công | 2 | 5 | 3 | 1 |
| Bảo trì ít | 1 | 5 | 3 | 2 |

Tổng có trọng số: prompt = 3x2 + 3x2 + 2x3 + 2x5 + 1x5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

RAG thắng vì độ cập nhật và trích nguồn có trọng số cao nhất. Đổi trọng số thì kết quả đổi. Nếu bot cần đúng một giọng văn cứng nhắc cho hàng triệu câu trả lời và kiến thức ít thay đổi, fine-tuning sẽ lên. Điều quan trọng không phải người thắng. Điều quan trọng là lựa chọn giờ đã được viết ra và có thể tranh luận.

## Bạn thấy triệu chứng nào?

| Bạn thấy | Nguyên nhân có thể | Bước đầu tiên |
| --- | --- | --- |
| Trả lời mơ hồ hoặc sai định dạng | Yêu cầu chưa rõ | Prompt tốt hơn, thêm 2 hoặc 3 ví dụ |
| Không biết tài liệu của bạn | Thiếu ngữ cảnh | RAG, hoặc dán thẳng nếu vừa |
| Thông tin hay đổi | Kiến thức lỗi thời | RAG |
| Cần chỉ ra câu trả lời đến từ đâu | Không truy vết được | RAG kèm tên nguồn |
| Cùng một giọng nghiêm ngặt, khối lượng lớn, prompt cứ dài ra | Hành vi | Fine-tuning, hoặc tinh gọn prompt trước |

## Bộ thử 30 ca bạn chạy được trong tuần này

Trước mọi bước tốn kém, hãy đo. Hướng dẫn của OpenAI gợi ý bộ đánh giá từ 20 câu trở lên, có đáp án đúng. Tài liệu của Anthropic bổ sung rằng bộ đánh giá nên phản ánh công việc thật và có cả ca biên.

1. Viết **30 câu hỏi thực tế** lấy từ phiếu hỗ trợ hoặc email thật. Gồm 5 câu hóc búa và 3 câu mà đáp án đúng là "tôi không biết".
2. Với mỗi câu, viết đáp án mong đợi trong một dòng.
3. Định nghĩa ba phép kiểm, mỗi phép 1 điểm: **đúng**, **đúng định dạng**, **đúng giọng văn**. Điểm tối đa = 90.
4. Để riêng 10 ca. Đừng chỉnh theo chúng. Đó là bài kiểm tra cuối.
5. Chạy prompt hiện tại. Ghi điểm, và với mỗi lỗi ghi nguyên nhân: thiếu thông tin, sai định dạng, sai giọng, bịa chi tiết.
6. Đổi **một** thứ. Chạy lại đúng 30 ca đó.

Một lượt ví dụ với số giả định: prompt gốc được đúng 18/30, định dạng 21/30, giọng văn 27/30 = 66/90 (73%). Trong 12 câu sai, 10 câu do thiếu thông tin. Đó là vấn đề ngữ cảnh, nên bạn thêm truy xuất trên tài liệu chính sách. Chạy lại được đúng 27/30, định dạng 21/30, giọng văn 27/30 = 75/90 (83%). Định dạng không nhúc nhích, nghĩa là truy xuất không phải thuốc chữa cho 9 lỗi đó. Bước rẻ tiếp theo là prompt chặt hơn kèm hai ví dụ, không phải fine-tuning.

## Lỗi thường gặp

- **Fine-tuning để thêm thông tin.** Nó dạy thói quen tốt nhưng giữ thông tin hay đổi rất tệ. Dùng truy xuất cho thông tin.
- **Dựng RAG cho ba trang tài liệu.** Nếu văn bản vừa trong prompt, cứ dán vào.
- **Không có mốc gốc.** Không có điểm ban đầu thì không biết thay đổi có giúp được không.
- **Thử trên chính các ca đã chỉnh.** Hãy giữ một tập riêng.
- **Đổi ba thứ cùng lúc.** Bạn sẽ không biết cái nào có tác dụng.

## Đào sâu cho người có kinh nghiệm

**Truy xuất cần điểm riêng.** Nếu đoạn đúng không bao giờ tới được mô hình, prompt nào cũng không cứu được. Với mỗi câu thử, ghi lại đoạn đúng có nằm trong các kết quả đầu hay không. Sửa cách chia đoạn và tìm kiếm trước khi đụng đến phần sinh.

**Kết hợp là chuyện bình thường.** Cấu hình trưởng thành thường gồm prompt tốt, truy xuất cho kiến thức, và đôi khi một lần fine-tune nhỏ cho định dạng hoặc văn phong. Hướng dẫn của OpenAI nói chỉ kết hợp fine-tuning với RAG khi cả ngữ cảnh lẫn hành vi đều cần cải thiện.

**Chất lượng dữ liệu fine-tuning quan trọng hơn số lượng.** Ví dụ huấn luyện phải giống đầu vào thật, và bạn cần tập kiểm định giữ riêng. Hãy lên kế hoạch ai sẽ làm mới dữ liệu khi sản phẩm đổi.

**Chi phí là giả định, không phải hằng số.** So chi phí mỗi yêu cầu (prompt dài hơn do truy xuất) với chi phí huấn luyện một lần và quy định lưu trữ của nhà cung cấp. Dùng trang giá hiện hành của họ, không dùng con số từ bài này.

**Khi lời khuyên này không áp dụng.** Lĩnh vực liên quan an toàn cần chuyên gia rà soát ngoài các phép thử này. Việc rất nhỏ thì không cần gì cả: viết prompt và chạy.

## Câu hỏi thường gặp

### Có nên luôn bắt đầu bằng prompt không?
Gần như luôn luôn. Nó rẻ, nhanh và buộc bạn định nghĩa thế nào là thành công. Chỉ chuyển sang bước khác khi phép thử cho thấy khoảng trống mà prompt không lấp được.

### RAG có tốt hơn fine-tuning không?
Chúng giải quyết hai vấn đề khác nhau. RAG đưa kiến thức vào lúc hỏi. Fine-tuning định hình hành vi. Chọn theo triệu chứng, không theo mốt.

### Bao nhiêu ca thử là đủ?
Từ 20 đến 50 ca thực tế là điểm khởi đầu hợp lý, như trong hướng dẫn của OpenAI. Càng nhiều càng tốt nếu có. Nhớ thêm ca hóc búa và ca "tôi không biết".

### Có thể fine-tune để mô hình biết tài liệu của tôi không?
Nó có thể học được một phần nội dung, nhưng cập nhật chậm và không chỉ ra được nguồn. Với tài liệu hay đổi, truy xuất phù hợp và an toàn hơn.

### Nếu phép thử cho thấy prompt đã đủ thì sao?
Dừng lại. Lựa chọn rẻ nhất vượt qua phép thử của bạn là lựa chọn đúng.

## Nguồn

Kiểm chứng lần cuối: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis và cộng sự, Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Xem thêm

- [RAG cho người mới](@guide:rag)
- [RAG thực hành từng bước](@guide:rag-hands-on-tutorial)
- [Hướng dẫn prompt engineering](@guide:prompt-engineering-guide)
- [Vì sao AI bịa thông tin](@guide:hallucination)
- [Cửa sổ ngữ cảnh là gì](@guide:context)

## Checklist in được {#print}

### Thứ tự nên theo

- [ ] Định nghĩa câu trả lời tốt trông như thế nào.
- [ ] Thử prompt trước.
- [ ] Thêm RAG nếu mô hình thiếu kiến thức.
- [ ] Cân nhắc fine-tuning cho hành vi, văn phong hoặc định dạng ở quy mô lớn.

### Đánh giá

- [ ] Tôi đã viết 20 đến 50 ca thử thực tế.
- [ ] Tôi đã thêm ca hóc búa và ca "tôi không biết".
- [ ] Tôi đã định nghĩa cách chấm: đúng, đúng định dạng, đúng giọng văn.
- [ ] Tôi đã để riêng một số ca làm bài kiểm tra cuối.
- [ ] Tôi đã đo trước khi thay đổi bất cứ thứ gì.
- [ ] Tôi mỗi lần chỉ đổi một thứ và chạy lại đúng các ca đó.

### Trước khi chọn phương án tốn kém

- [ ] Tôi đã chứng minh prompt không đủ.
- [ ] Tôi biết ai sẽ bảo trì tài liệu hoặc dữ liệu huấn luyện.
- [ ] Tôi đã kiểm tra tài liệu hiện hành của nhà cung cấp về hỗ trợ và giới hạn.

Prompt trước, truy xuất cho kiến thức, fine-tune cho hành vi, và để bằng chứng quyết định.
