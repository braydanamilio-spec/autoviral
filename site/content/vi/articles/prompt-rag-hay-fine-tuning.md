---
id: choose-approach
title: Prompt, RAG hay fine-tuning: cây quyết định
description: Cây quyết định chọn giữa prompt, RAG và fine-tuning: trả lời từng câu hỏi, dừng ở nhánh đầu tiên khớp, kèm bảng đánh đổi, phép tính hòa vốn và mẫu ca thử.
date: 2026-12-02
order: 16
resource: choose-approach
related: rag, prompts, context
verified: 2026-12-02
value: Quy tắc quyết định chẩn đoán trước (thiếu kiến thức hay hành vi không nhất quán), phép tính token tăng thêm của RAG cho mỗi truy vấn với giả định nêu rõ, và mẫu ca đánh giá chép-dán để so sánh prompt, RAG và fine-tuning trên cùng đầu vào.
format: decision-tree
opening: command-or-code
---

```
nếu mô_hình_thiếu_dữ_kiện_của_tôi:    dùng RAG
nếu hành_vi_lệch_khi_chạy_lớn:       sửa prompt trước, rồi mới cân nhắc fine-tuning
còn lại:                             viết prompt tốt hơn và đo kết quả
```

Ba dòng mã giả trên là tóm tắt cả bài. Khi một mô hình AI đa dụng chưa cho kết quả như ý, có ba hướng cải thiện: viết **prompt** tốt hơn, nối nó với tài liệu của bạn bằng **RAG (truy xuất để tăng cường sinh văn bản)**, hoặc **fine-tuning** trên các ví dụ của riêng bạn. Nhiều người nhảy thẳng sang hướng phức tạp nhất vì nghe có vẻ "xịn" nhất. Hướng dẫn tối ưu độ chính xác của OpenAI lại coi prompt engineering là điểm bắt đầu và coi RAG, fine-tuning là các công cụ bổ sung ([OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)). Vì vậy bài này đi từ tình huống của bạn: trả lời từng câu hỏi bên dưới và dừng ở nhánh đầu tiên khớp.

## Mỗi hướng thật sự thay đổi điều gì

- **Prompt** thay đổi điều bạn *hỏi* và cách hỏi. Xem [viết prompt tốt hơn](@guide:prompts) và [system prompt](@guide:system-prompts).
- **RAG** thay đổi điều mô hình *nhìn thấy* khi trả lời: hệ thống tìm đoạn liên quan trong tài liệu của bạn lúc có câu hỏi rồi đặt vào prompt. Bài [RAG cho người mới](@guide:rag) giải thích cơ chế.
- **Fine-tuning** thay đổi cách mô hình *cư xử theo mặc định*, bằng việc huấn luyện tiếp trên các cặp đầu vào và đầu ra lý tưởng. Mô hình nào được hỗ trợ và phương pháp ra sao tùy nhà cung cấp, nên hãy xem tài liệu hiện hành, ví dụ [hướng dẫn fine-tuning của OpenAI](https://developers.openai.com/api/docs/guides/fine-tuning).

Công sức và chi phí tăng dần theo thứ tự đó, nên chỉ chuyển sang bước sau khi có bằng chứng cho thấy cần.

## Cây quyết định

```
BẮT ĐẦU: kết quả AI của tôi chưa đủ tốt
|
+-- Q0. Tôi đã viết định nghĩa "tốt" và có 20-50 ca thử chưa?
|     +-- CHƯA -> làm trước (xem "Bước 0" bên dưới), rồi quay lại
|     +-- RỒI  -> tiếp tục
|
+-- Q1. Câu trả lời sai hoặc mơ hồ vì chỉ dẫn chưa rõ,
|        thiếu định dạng, hoặc chưa có ví dụ?
|     +-- CÓ    -> PROMPT. Sửa chỉ dẫn, thêm ví dụ, đo lại.
|     |            Xong? -> DỪNG.   Chưa? -> Q2
|     +-- KHÔNG -> Q2
|
+-- Q2. Mô hình cần dữ kiện nó chưa từng thấy, dữ kiện hay đổi
|        (chính sách, sổ tay, tài liệu mới), hoặc phải dẫn nguồn?
|     +-- CÓ    -> RAG (kèm luật trong prompt: "không biết thì nói không biết").
|     |            Xong? -> DỪNG.   Chưa? -> Q3
|     +-- KHÔNG -> Q3
|
+-- Q3. Hành vi (giọng văn, lược đồ chặt, nhóm phân loại riêng)
|        vẫn lệch khi chạy khối lượng lớn, hoặc prompt đã phình to?
|     +-- CÓ    -> Q4
|     +-- KHÔNG -> quay lại Q1: nhiều khả năng vấn đề vẫn nằm ở prompt
|
+-- Q4. Tôi có nhiều ví dụ tốt đã gán nhãn và người bảo trì chúng không?
      +-- CÓ    -> FINE-TUNE cho hành vi (không phải cho dữ kiện), rồi chạy lại bộ thử
      +-- KHÔNG -> ở lại PROMPT + RAG, hoặc tái cấu trúc prompt
```

## Bước 0: lập bộ đánh giá (Q0)

Dù đi nhánh nào, bạn cũng cần cách biết nó có hiệu quả không. Thu thập **20 đến 50 đầu vào thực tế** kèm ghi chú câu trả lời tốt cần có gì, thêm các ca khó và ca biên, trong đó có vài ca mà đáp án đúng là "tôi không biết". Chọn cách chấm đơn giản: đạt hoặc không đạt, hay thang ngắn về độ đúng, định dạng và giọng điệu. Chạy trước và sau mỗi thay đổi, lưu kết quả. Đừng sửa prompt dựa trên chính những ca bạn dùng để báo cáo kết quả: hãy để riêng vài ví dụ cho lần kiểm tra cuối. Nếu không đo được sự cải thiện, bạn không thể biết một hướng tốn kém có đáng hay không.

Bộ ca đánh giá dùng chung cho cả ba hướng có thể lưu mỗi ca một dòng (JSONL):

```
{"input": "<CÂU_HỎI_THẬT>", "expected": "<Ý_CẦN_CÓ>", "must_not": "<ĐIỀU_KHÔNG_ĐƯỢC_NÓI>", "type": "knowledge|style|refuse"}
```

Chạy cùng 30 ca qua: (a) prompt cơ bản, (b) prompt cải tiến, (c) cộng RAG, (d) bản fine-tune. Ghi tỉ lệ đạt theo từng `type`, bạn sẽ thấy hướng nào sửa được loại lỗi nào.

## Đọc các nhánh: khuyến nghị và đánh đổi

| | Prompt | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Sửa được | Chỉ dẫn, giọng điệu, định dạng, ví dụ | Kiến thức thiếu hoặc hay đổi | Hành vi nhất quán, prompt ngắn hơn |
| Tốc độ cập nhật | Vài phút | Nhanh bằng tốc độ lập chỉ mục lại | Phải huấn luyện lại |
| Chi phí chính | Token mỗi lần gọi | Chuẩn bị tài liệu, truy xuất, thêm token và độ trễ | Công làm dữ liệu cộng huấn luyện |
| Rủi ro chính | Đầu ra vẫn dao động | Truy xuất sai đoạn | Kiến thức nhúng bị lỗi thời; ví dụ tệ dạy thói quen tệ |
| Không hợp để | Dữ kiện mô hình chưa từng thấy | Đổi sâu văn phong hay kỹ năng | Thêm hoặc cập nhật dữ kiện |

| Triệu chứng | Nhánh |
| --- | --- |
| Câu trả lời mơ hồ hoặc sai định dạng | Prompt |
| Mô hình không biết chính sách của công ty, hoặc thông tin đổi hằng tuần | RAG |
| Cần dẫn nguồn | RAG |
| Mô hình bịa về dữ liệu của công ty | RAG cộng luật "nói không biết" |
| Cùng một giọng văn hoặc lược đồ chặt mọi lần, khối lượng lớn | Fine-tune, sau khi đã thử prompt |
| Prompt phình to với quy tắc và ví dụ | Tái cấu trúc, hoặc cân nhắc fine-tuning |

Nhiều hệ thống thực tế kết hợp cả ba: prompt tốt, RAG cho dữ kiện và đôi khi một mô hình fine-tune cho hành vi. Hãy thêm từng thứ một và xác nhận mỗi thứ cải thiện kết quả đánh giá của bạn.

**Ví dụ minh họa (giả định, không phải khách hàng thật).** Đội hỗ trợ muốn trả lời từ trung tâm trợ giúp: Q1 không, Q2 có, nên dùng prompt cho giọng điệu rồi thêm RAG, vì bài viết thay đổi và fine-tuning không nên là bước đầu. Đội marketing cần mô tả sản phẩm đúng giọng thương hiệu: prompt kèm ví dụ trước, chỉ cân nhắc fine-tuning trên các mô tả đã duyệt nếu hàng trăm kết quả mỗi ngày vẫn lệch. Công ty gắn nhãn email đến vào 12 nhóm nội bộ: một prompt có định nghĩa nhóm và ví dụ có thể đã đủ; nếu khối lượng lớn và cần chi phí hay độ nhất quán, mô hình nhỏ được fine-tune có thể đáng giá, nhưng chỉ sau khi đánh giá cho thấy lợi ích. Đội pháp chế cần câu trả lời dựa trên hợp đồng hiện hành: RAG kèm trích dẫn và người duyệt, vì fine-tuning không đảm bảo chính xác về từng tài liệu cụ thể.

## Đi sâu hơn: chẩn đoán, hòa vốn và lỗi vận hành

**Chẩn đoán trước khi chọn.** Với mỗi câu trả lời sai, hỏi: lỗi này do **thiếu thông tin** (mô hình chưa từng thấy dữ kiện) hay do **hành vi không nhất quán** (đủ thông tin nhưng trình bày lúc đúng lúc sai)? Thiếu thông tin thì xét RAG. Hành vi không nhất quán thì xét prompt rồi fine-tuning. OpenAI cảnh báo thêm RAG vào một vấn đề hành vi có thể chỉ thêm nhiễu. Bài RAG gốc, [Lewis và cộng sự, 2020](https://arxiv.org/abs/2005.11401), đặt vấn đề thế này: dữ kiện lưu trong trọng số mô hình khó truy cập và khó cập nhật, nên một bộ truy xuất cung cấp chúng vào lúc hỏi. Phần thực hành nằm ở [hướng dẫn RAG từng bước](@guide:rag-hands-on-tutorial).

**Chi phí RAG theo mỗi truy vấn (giả định minh họa).** Giả sử mỗi truy vấn kèm 3 đoạn, mỗi đoạn khoảng 500 token, nghĩa là thêm khoảng 1.500 token đầu vào. Với 10.000 truy vấn mỗi tháng, bạn thêm khoảng 15 triệu token đầu vào. Nhân với giá đầu vào hiện hành của mô hình bạn chọn để ra chi phí thêm, rồi so với chi phí một chỉ dẫn dài không cần RAG. Đây là phép tính để bạn thay số, không phải số đo của chúng tôi.

**Hòa vốn của fine-tuning (giả định minh họa).** Giả sử một prompt dài 1.500 token có thể rút gọn còn 300 token sau khi fine-tune, ở mức 100.000 lần gọi mỗi tháng. Token đầu vào tiết kiệm là 1.200 x 100.000 = 120 triệu token mỗi tháng. Khoản tiết kiệm hằng tháng bằng 120 nhân với giá đầu vào của bạn cho mỗi triệu token. Trừ đi công làm dữ liệu và huấn luyện một lần, và kiểm tra giá mỗi token của mô hình đã fine-tune không cao hơn. So thêm với [prompt caching](@guide:caching), vốn có thể cắt cùng khoản chi phí đó mà không cần huấn luyện (xem [tài liệu caching của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)). Nếu tiết kiệm không vượt rõ ràng công sức, hãy ở lại với prompt.

**Lỗi vận hành.** RAG: tài liệu cũ không bị gỡ, chia đoạn cắt giữa ý, truy xuất đúng nhưng mô hình bỏ qua đoạn đó. Fine-tuning: dữ liệu huấn luyện lẫn câu trả lời sai, đổi mô hình nền là phải làm lại, dữ liệu cá nhân rò vào bộ huấn luyện, hoặc mô hình nền sắp bị nhà cung cấp ngừng (hướng dẫn của OpenAI có nêu mốc ngừng nhận tác vụ huấn luyện mới cho một số khách hàng hiện có, xem [hướng dẫn tối ưu mô hình](https://developers.openai.com/api/docs/guides/model-optimization)). Prompt: thêm quy tắc mới làm hỏng quy tắc cũ, nên luôn chạy lại bộ thử. Chung: đổi cùng lúc prompt, truy xuất và mô hình thì sẽ không biết thay đổi nào tạo ra khác biệt.

**Khi nào lời khuyên này không áp dụng:** Nếu tài liệu nhỏ, vừa cửa sổ ngữ cảnh và ít đổi, dán thẳng vào prompt (có thể kèm caching) thường đơn giản hơn RAG; xem [cửa sổ ngữ cảnh](@guide:context). Nếu bạn cần mô hình nhỏ chạy cục bộ hoặc độ trễ rất thấp ở quy mô lớn, fine-tuning có thể hợp lý sớm hơn thứ tự trên. Nếu khối lượng quá nhỏ, mọi công sức kỹ thuật đều tốn hơn số token tiết kiệm được. Còn trong ngành chịu quản lý chặt, quy định có thể đã quyết định sẵn cách làm. Về cách viết prompt, xem [hướng dẫn prompt engineering](@guide:prompt-engineering-guide).

Muốn có bản in của cây quyết định? Hãy tải [bảng chọn Prompt, RAG hay Fine-tuning miễn phí](@res:choose-approach) và để cạnh bộ ca thử của bạn.

## Những điều cần nhớ

- Prompt trước, vì rẻ nhất, nhanh nhất và dễ hoàn tác nhất.
- Dùng RAG khi mô hình cần kiến thức nó không có, hoặc kiến thức hay thay đổi.
- Dùng fine-tuning cho hành vi, phong cách hoặc định dạng nhất quán ở quy mô lớn, không phải để nhồi dữ kiện.
- Lập bộ đánh giá nhỏ trước khi bắt đầu và so sánh sau mỗi thay đổi.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [OpenAI: Fine-tuning guide](https://developers.openai.com/api/docs/guides/fine-tuning)
- [OpenAI: Model optimization](https://developers.openai.com/api/docs/guides/model-optimization)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

## Câu hỏi thường gặp

### Có thể dùng RAG và fine-tuning cùng nhau không?

Có. Cách kết hợp phổ biến là RAG cho dữ kiện và mô hình fine-tune cho phong cách hoặc định dạng nhất quán. Hãy thêm từng thứ một và xác nhận mỗi thứ cải thiện kết quả đánh giá của bạn.

### Fine-tuning có tốt hơn prompt không?

Không tự động. Với nhiều tác vụ, một prompt viết tốt kèm ví dụ là đủ. Fine-tuning đáng giá chủ yếu khi bạn cần hành vi rất nhất quán ở quy mô lớn hoặc muốn prompt ngắn hơn, và khi có dữ liệu huấn luyện tốt.

### RAG có ngăn được việc AI bịa thông tin không?

Nó giảm bằng cách đưa văn bản nguồn thật cho mô hình, nhưng không loại bỏ hoàn toàn. Truy xuất có thể bỏ sót đoạn đúng, và mô hình vẫn có thể hiểu sai điều tìm được. Hãy yêu cầu trích dẫn và kiểm tra các câu trả lời quan trọng.

### Cần bao nhiêu dữ liệu để fine-tune?

Tùy tác vụ, nhà cung cấp và phương pháp, nên hãy xem tài liệu hiện hành. Chất lượng quan trọng hơn số lượng, và bạn còn cần thêm ví dụ để dành cho đánh giá.

### Nếu prompt của tôi quá dài thì sao?

Trước hết hãy dọn gọn: bỏ các quy tắc trùng lặp và giữ lại ví dụ quan trọng. Nếu một phần là tài liệu tham khảo, hãy chuyển sang truy xuất. Nếu đó là hành vi lặp lại ở quy mô rất lớn, cân nhắc fine-tuning hoặc [prompt caching](@guide:caching) để giảm chi phí.
