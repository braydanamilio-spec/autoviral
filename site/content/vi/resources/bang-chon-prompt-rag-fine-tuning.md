---
id: choose-approach
title: Prompt, RAG hay fine-tuning: cách chọn
description: So sánh trực diện prompt, RAG và fine-tuning: bảng chấm điểm có trọng số, bảng triệu chứng và bộ thử 30 câu hỏi để chọn trước khi tốn tiền.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompt | rag | fine-tuning | đánh giá | chọn giải pháp
value: Bảng chấm điểm có trọng số và cách tự thử với một bộ câu hỏi nhỏ để chọn giữa prompt, RAG và fine-tuning bằng bằng chứng thay vì thói quen.
image: /img/resources/bang-chon-prompt-rag-fine-tuning.svg
image_alt: Biểu đồ cột điểm có trọng số của prompt, RAG và fine-tuning trong một dự án bot hỗ trợ ví dụ
---

Một nhóm đang làm bot hỗ trợ khách hàng. Bot trả lời lịch sự nhưng nói sai về chính sách hoàn tiền. Người này bảo "phải fine-tuning". Người kia bảo "phải có cơ sở dữ liệu vector". Cả hai đều đang đoán. Câu trả lời sai là do thiếu thông tin, và trong ba lựa chọn, có một cách xử lý chuyện này tốt hơn hẳn hai cách còn lại. Trang này đặt ba lựa chọn cạnh nhau, rồi chỉ cách chấm điểm bằng số liệu của chính bạn.

![Điểm có trọng số ví dụ: prompt 33, RAG 45, fine-tuning 20 (dự án giả định)|Điểm có trọng số cho một dự án ví dụ. Trọng số của bạn sẽ khác.](/img/resources/bang-chon-prompt-rag-fine-tuning.svg)

## Tóm gọn ba lựa chọn

- **Prompt** thay đổi cách bạn hỏi. Bạn viết chỉ dẫn rõ hơn, thêm ví dụ, quy định định dạng.
- **RAG** (sinh nội dung có truy xuất) thay đổi những gì mô hình được nhìn thấy. Phần mềm của bạn tìm đúng đoạn văn bản rồi đưa vào prompt. Xem [RAG cho người mới](@guide:rag).
- **Fine-tuning** thay đổi cách mô hình hành xử. Bạn huấn luyện thêm cho mô hình bằng các ví dụ về đầu ra mong muốn.

Hướng dẫn về độ chính xác của OpenAI có một quy tắc hữu ích: chia vấn đề thành **vấn đề ngữ cảnh** (mô hình thiếu kiến thức) và **vấn đề hành vi** (định dạng, giọng văn, cách suy luận thiếu nhất quán). Vấn đề ngữ cảnh thì nghĩ đến RAG. Vấn đề hành vi thì nghĩ đến fine-tuning. Cả hai đều nên bắt đầu từ prompt, vì muốn viết prompt tốt, bạn buộc phải định nghĩa "tốt" là gì.

## So sánh trực diện

| Tiêu chí | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Thay đổi cái gì | Câu hỏi | Bằng chứng trong prompt | Thói quen của mô hình |
| Sửa lỗi thiếu thông tin | Chỉ khi bạn dán vào | Có, đây là việc của nó | Kém; thông tin dễ lỗi thời |
| Thông tin thay đổi hằng tuần | Dán lại | Lập chỉ mục lại tài liệu | Huấn luyện lại |
| Chỉ ra nguồn | Chỉ khi đã dán nguồn vào | Có, biết chunk nào được dùng | Không |
| Sửa giọng văn, định dạng, văn phong nghiêm ngặt | Thường được, nếu có ví dụ | Không phải việc của nó | Có, ở quy mô lớn |
| Thời gian thử | Vài phút | Vài giờ đến vài ngày | Vài ngày trở lên |
| Ai bảo trì | Người phụ trách prompt | Người phụ trách tài liệu | Người phụ trách dữ liệu huấn luyện |
| Lỗi điển hình | Prompt phình to, dễ hỏng | Bộ truy xuất trả về sai chunk | Dữ liệu huấn luyện quá ít hoặc khác xa đầu vào thật |

Hãy coi bảng này là điểm khởi đầu. Tính năng và giới hạn của nhà cung cấp luôn thay đổi, nên hãy đọc tài liệu hiện hành trước khi chốt (xem phần Nguồn).

## Chấm điểm cho dự án của bạn

Chọn 4 đến 6 tiêu chí quan trọng với bạn. Gán cho mỗi tiêu chí trọng số từ 1 đến 3. Chấm mỗi lựa chọn từ 1 (kém) đến 5 (tốt). Nhân lên rồi cộng lại.

Dưới đây là một bot hỗ trợ giả định. Trọng số và điểm chỉ là giả định để minh họa, không phải số đo thật.

| Tiêu chí | Trọng số | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| Câu trả lời luôn cập nhật | 3 | 2 | 5 | 1 |
| Phải trích nguồn | 3 | 2 | 5 | 1 |
| Văn phong thống nhất theo chuẩn riêng | 2 | 3 | 3 | 5 |
| Ít công thiết lập | 2 | 5 | 3 | 1 |
| Ít công bảo trì | 1 | 5 | 3 | 2 |

Tổng có trọng số: prompt = 3x2 + 3x2 + 2x3 + 2x5 + 1x5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

Ở đây RAG thắng vì độ cập nhật và việc trích nguồn có trọng số cao nhất. Đổi trọng số thì kết quả cũng đổi. Nếu bot cần một giọng văn cố định cho hàng triệu câu trả lời và kiến thức gần như không đổi, fine-tuning sẽ vươn lên. Điều quan trọng không nằm ở lựa chọn nào thắng, mà ở chỗ quyết định giờ đã được viết ra và có cơ sở để tranh luận.

## Bạn thấy triệu chứng nào?

| Bạn thấy | Nguyên nhân có thể | Bước đầu tiên |
| --- | --- | --- |
| Trả lời mơ hồ hoặc sai định dạng | Yêu cầu chưa rõ | Prompt tốt hơn, thêm 2 hoặc 3 ví dụ |
| Không biết tài liệu của bạn | Thiếu ngữ cảnh | RAG, hoặc dán thẳng nếu vừa |
| Thông tin hay đổi | Kiến thức lỗi thời | RAG |
| Cần chỉ ra câu trả lời đến từ đâu | Không truy vết được | RAG kèm tên nguồn |
| Cần một giọng văn nghiêm ngặt cho khối lượng lớn, prompt cứ dài ra | Hành vi | Fine-tuning, hoặc rút gọn prompt trước |

## Bộ thử 30 câu hỏi bạn chạy được ngay tuần này

Trước mọi bước tốn kém, hãy đo. Hướng dẫn của OpenAI gợi ý một bộ đánh giá từ 20 câu hỏi trở lên, có sẵn đáp án đúng. Tài liệu của Anthropic bổ sung rằng bộ đánh giá nên phản ánh đúng công việc thật và có cả các trường hợp biên.

1. Viết **30 câu hỏi thực tế** lấy từ phiếu hỗ trợ hoặc email thật, trong đó có 5 câu hóc búa và 3 câu mà đáp án đúng là "tôi không biết".
2. Với mỗi câu, viết đáp án mong đợi trong một dòng.
3. Đặt ba tiêu chí chấm, mỗi tiêu chí 1 điểm: **đúng nội dung**, **đúng định dạng**, **đúng giọng văn**. Điểm tối đa = 90.
4. Để riêng 10 câu và đừng chỉnh prompt theo chúng. Đó là bài kiểm tra cuối.
5. Chạy prompt hiện tại. Ghi điểm, và với mỗi câu trượt thì ghi nguyên nhân: thiếu thông tin, sai định dạng, sai giọng, bịa chi tiết.
6. Chỉ đổi **một** thứ, rồi chạy lại đúng 30 câu đó.

Một lượt ví dụ với số liệu giả định: prompt ban đầu đạt 18/30 về nội dung, 21/30 về định dạng, 27/30 về giọng văn = 66/90 (73%). Trong 12 câu sai nội dung, 10 câu do thiếu thông tin. Đó là vấn đề ngữ cảnh, nên bạn thêm bước truy xuất trên các tài liệu chính sách. Lần chạy lại đạt 27/30 về nội dung, 21/30 về định dạng, 27/30 về giọng văn = 75/90 (83%). Điểm định dạng không nhích chút nào, nghĩa là truy xuất không giải quyết được 9 lỗi đó. Bước rẻ tiếp theo là một prompt chặt chẽ hơn kèm hai ví dụ, chứ chưa phải fine-tuning.

## Lỗi thường gặp

- **Fine-tuning để nạp thêm thông tin.** Fine-tuning dạy thói quen rất tốt nhưng giữ thông tin hay thay đổi rất kém. Hãy dùng truy xuất cho thông tin.
- **Dựng RAG cho ba trang tài liệu.** Nếu văn bản vừa với prompt, cứ dán thẳng vào.
- **Không có điểm gốc.** Không có điểm ban đầu thì không biết thay đổi có giúp ích hay không.
- **Thử trên chính những câu đã dùng để chỉnh.** Hãy giữ riêng một tập để kiểm tra.
- **Đổi ba thứ cùng lúc.** Bạn sẽ không biết thay đổi nào có tác dụng.

## Đi sâu hơn

**Truy xuất cần được chấm điểm riêng.** Nếu đoạn văn đúng không bao giờ đến được mô hình, không prompt nào cứu nổi. Với mỗi câu hỏi thử, hãy ghi lại đoạn đúng có nằm trong nhóm kết quả đầu hay không. Sửa cách chia đoạn và cách tìm kiếm trước khi động đến phần sinh câu trả lời.

**Kết hợp là chuyện bình thường.** Một hệ thống đã chín muồi thường gồm prompt tốt, truy xuất cho phần kiến thức, và đôi khi thêm một lần fine-tune nhỏ cho định dạng hoặc văn phong. Hướng dẫn của OpenAI nói chỉ kết hợp fine-tuning với RAG khi cả ngữ cảnh lẫn hành vi đều cần cải thiện.

**Với dữ liệu fine-tuning, chất lượng quan trọng hơn số lượng.** Ví dụ huấn luyện phải giống đầu vào thật khi vận hành, và bạn cần một tập kiểm định để riêng. Hãy tính trước ai sẽ cập nhật dữ liệu khi sản phẩm thay đổi.

**Chi phí là giả định, không phải hằng số.** Hãy so chi phí mỗi yêu cầu (prompt dài hơn do có truy xuất) với chi phí huấn luyện một lần và quy định triển khai mô hình của nhà cung cấp. Dùng trang giá hiện hành của họ, đừng dùng con số trong bài này.

**Khi nào lời khuyên này không áp dụng.** Lĩnh vực liên quan đến an toàn cần chuyên gia trong ngành rà soát, ngoài các phép thử này. Còn việc rất nhỏ thì không cần những bước trên: viết prompt rồi đưa vào dùng.

## Câu hỏi thường gặp

### Có nên luôn bắt đầu bằng prompt không?
Gần như lúc nào cũng nên. Prompt rẻ, nhanh và buộc bạn định nghĩa thế nào là thành công. Chỉ chuyển sang cách khác khi phép thử cho thấy một khoảng trống mà prompt không lấp được.

### RAG có tốt hơn fine-tuning không?
Chúng giải quyết hai vấn đề khác nhau. RAG đưa kiến thức vào lúc hỏi. Fine-tuning định hình hành vi. Chọn theo triệu chứng, không theo mốt.

### Bao nhiêu câu hỏi thử là đủ?
Từ 20 đến 50 câu hỏi thực tế là điểm khởi đầu hợp lý, như trong hướng dẫn của OpenAI. Có nhiều hơn thì càng tốt. Nhớ có cả câu hóc búa và câu mà đáp án là "tôi không biết".

### Có thể fine-tune để mô hình biết tài liệu của tôi không?
Mô hình có thể học được một phần nội dung, nhưng cập nhật chậm và không chỉ ra được nguồn. Với tài liệu hay thay đổi, truy xuất là lựa chọn an toàn hơn.

### Nếu phép thử cho thấy prompt đã đủ thì sao?
Dừng lại. Lựa chọn rẻ nhất vượt qua phép thử của bạn là lựa chọn đúng.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis và cộng sự, Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Xem thêm

- [RAG cho người mới](@guide:rag)
- [RAG thực hành từng bước](@guide:rag-hands-on-tutorial)
- [Hướng dẫn prompt engineering](@guide:prompt-engineering-guide)
- [Vì sao AI bịa thông tin](@guide:hallucination)
- [Cửa sổ ngữ cảnh là gì](@guide:context)

## Checklist để in {#print}

### Thứ tự nên theo

- [ ] Định nghĩa câu trả lời tốt trông như thế nào.
- [ ] Thử prompt trước.
- [ ] Thêm RAG nếu mô hình thiếu kiến thức.
- [ ] Cân nhắc fine-tuning cho hành vi, văn phong hoặc định dạng ở quy mô lớn.

### Đánh giá

- [ ] Tôi đã viết 20 đến 50 câu hỏi thử thực tế.
- [ ] Tôi đã thêm câu hóc búa và câu "tôi không biết".
- [ ] Tôi đã định nghĩa cách chấm: đúng, đúng định dạng, đúng giọng văn.
- [ ] Tôi đã để riêng một số câu làm bài kiểm tra cuối.
- [ ] Tôi đã đo trước khi thay đổi bất cứ thứ gì.
- [ ] Mỗi lần tôi chỉ đổi một thứ và chạy lại đúng những câu đó.

### Trước khi chọn phương án tốn kém

- [ ] Tôi đã chứng minh prompt không đủ.
- [ ] Tôi biết ai sẽ bảo trì tài liệu hoặc dữ liệu huấn luyện.
- [ ] Tôi đã kiểm tra tài liệu hiện hành của nhà cung cấp về hỗ trợ và giới hạn.

Prompt trước, truy xuất cho kiến thức, fine-tune cho hành vi, và để bằng chứng quyết định.
