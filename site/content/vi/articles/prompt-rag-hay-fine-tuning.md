---
id: choose-approach
title: Prompt, RAG hay fine-tuning: nên chọn cách nào?
description: Thứ tự quyết định đơn giản: prompt trước, RAG cho kiến thức, fine-tuning cho hành vi ở quy mô lớn, kèm cách chẩn đoán, ví dụ và mẫu đánh giá.
date: 2026-12-02
order: 16
resource: choose-approach
related: rag, prompts, context
verified: 2026-12-02
value: A diagnose-first decision rule (missing knowledge vs inconsistent behaviour), a per-query RAG token-overhead calculation with stated assumptions, and a copy-paste eval-case template to compare prompt, RAG and fine-tuning on the same inputs.
---

Khi một mô hình AI đa dụng chưa cho ra kết quả như ý, có ba hướng chính để cải thiện: viết **prompt** tốt hơn, kết nối nó với tài liệu của bạn bằng **RAG (truy xuất để tăng cường sinh văn bản)**, hoặc **fine-tuning** nó trên các ví dụ của riêng bạn. Nhiều người nhảy thẳng sang lựa chọn phức tạp nhất vì nghe có vẻ chuyên nghiệp nhất. Đó thường là sai lầm. Hướng dẫn tối ưu độ chính xác của OpenAI cũng coi prompt engineering là điểm bắt đầu và coi RAG, fine-tuning là các công cụ bổ sung nhau ([OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)). Bài này đưa ra thứ tự thực hiện rõ ràng, giải thích mỗi hướng thật sự giải quyết điều gì, và chỉ cách quyết định bằng bằng chứng thay vì phỏng đoán.

## Tóm tắt trong một câu

- **Prompt** thay đổi điều bạn *hỏi* và cách hỏi.
- **RAG** thay đổi điều mô hình *nhìn thấy* khi trả lời.
- **Fine-tuning** thay đổi cách mô hình *cư xử theo mặc định*.

Hãy bắt đầu từ cách rẻ nhất và dễ đổi nhất, và chỉ chuyển sang cách khác khi bạn chứng minh được là chưa đủ.

## Hướng 1: Prompt

Prompt là viết chỉ dẫn rõ ràng, cung cấp bối cảnh, đưa ví dụ và quy định định dạng đầu ra. Xem [viết prompt tốt hơn](@guide:prompts) và [system prompt](@guide:system-prompts).

**Phù hợp với:** phần lớn tác vụ. Giọng điệu, định dạng, vai trò, hướng dẫn từng bước, ví dụ mẫu và những việc dựa vào kiến thức chung.

**Công sức và chi phí:** thấp nhất. Bạn đổi được trong vài phút, thử ngay và hoàn tác dễ dàng. Không cần hạ tầng đặc biệt.

**Giới hạn:** prompt không dạy được mô hình những sự thật nó chưa từng thấy, như tài liệu riêng của bạn, và prompt quá dài có thể tốn kém, khó quản lý. Đầu ra vẫn có thể dao động.

## Hướng 2: RAG

RAG tìm các đoạn liên quan trong tài liệu của bạn vào lúc có câu hỏi và đặt chúng vào prompt, để mô hình trả lời dựa trên tài liệu đó. Bài [RAG cho người mới](@guide:rag) giải thích cơ chế, [hướng dẫn RAG từng bước](@guide:rag-hands-on-tutorial) cho phần thực hành, và ý tưởng gốc nằm trong [bài báo RAG của Lewis và cộng sự](https://arxiv.org/abs/2005.11401).

**Phù hợp với:** câu hỏi về kiến thức riêng tư, chuyên biệt hoặc hay thay đổi: sách hướng dẫn sản phẩm, chính sách, cơ sở kiến thức, tài liệu mới. Nó cũng giúp bạn dẫn nguồn và giảm việc bịa, vì mô hình được chỉ vào văn bản thật.

**Công sức và chi phí:** trung bình. Bạn phải chuẩn bị tài liệu, chia nhỏ, lập chỉ mục và giữ chỉ mục luôn cập nhật. Mỗi truy vấn còn thêm văn bản truy xuất vào prompt, làm tăng token và độ trễ.

**Giới hạn:** chất lượng phụ thuộc vào khâu truy xuất. Nếu đoạn đúng không được tìm ra, câu trả lời sẽ kém. Nó không thay đổi văn phong hay kỹ năng sâu của mô hình.

## Hướng 3: Fine-tuning

Fine-tuning tiếp tục huấn luyện một mô hình trên các ví dụ đầu vào và đầu ra lý tưởng của riêng bạn, để hành vi mới được tích hợp sẵn. Mô hình nào được hỗ trợ và phương pháp ra sao tùy nhà cung cấp, nên hãy xem tài liệu hiện hành, ví dụ [hướng dẫn fine-tuning của OpenAI](https://developers.openai.com/api/docs/guides/fine-tuning), vốn cũng khuyên xây bộ đánh giá và thử prompt trước.

**Phù hợp với:** **hành vi, phong cách hoặc định dạng** nhất quán ở quy mô lớn: luôn viết theo giọng thương hiệu, tạo đầu ra có cấu trúc nghiêm ngặt, phân loại theo nhóm của riêng bạn, hoặc làm một việc hẹp một cách đáng tin cậy với prompt ngắn. Nó có thể giúp bạn bớt phụ thuộc vào chỉ dẫn dài.

**Công sức và chi phí:** cao nhất. Bạn cần bộ dữ liệu chất lượng với nhiều ví dụ, gán nhãn cẩn thận, đánh giá, và kế hoạch huấn luyện lại khi yêu cầu thay đổi. Có thể có chi phí huấn luyện và bảo trì liên tục.

**Giới hạn:** đây là cách kém để thêm sự kiện hay thay đổi. Kiến thức nhúng vào mô hình sẽ lỗi thời, khó cập nhật hoặc kiểm tra, và có thể không được nhớ lại đáng tin cậy. Ví dụ huấn luyện tệ sẽ dạy thói quen tệ.

## Thứ tự quyết định

Hãy đi theo các bậc thang sau:

1. **Định nghĩa thế nào là thành công.** Viết ra câu trả lời tốt trông ra sao và lập một bộ đánh giá nhỏ (xem bên dưới).
2. **Prompt trước.** Cải thiện chỉ dẫn, thêm ví dụ, quy định định dạng. Đo kết quả.
3. **Nếu mô hình thiếu kiến thức, thêm RAG.** Thông tin thiếu, riêng tư hoặc thay đổi nhanh là vấn đề truy xuất.
4. **Nếu hành vi vẫn thiếu nhất quán ở quy mô lớn, cân nhắc fine-tuning.** Phong cách, định dạng và độ tin cậy ở tác vụ hẹp là thế mạnh của nó.
5. **Kết hợp khi cần.** Nhiều hệ thống thực tế dùng prompt tốt, RAG cho dữ kiện và đôi khi một mô hình fine-tune cho hành vi.

| Triệu chứng | Hướng sửa có khả năng |
| --- | --- |
| Câu trả lời mơ hồ hoặc sai định dạng | Prompt tốt hơn, thêm ví dụ |
| Mô hình không biết chính sách của chúng ta | RAG |
| Thông tin thay đổi hằng tuần | RAG |
| Cần dẫn nguồn | RAG |
| Cần cùng một giọng văn hoặc cấu trúc nghiêm ngặt mọi lần, khối lượng lớn | Fine-tuning, sau khi đã thử prompt |
| Prompt phình to với nhiều quy tắc và ví dụ | Cân nhắc fine-tuning hoặc tái cấu trúc |
| Mô hình bịa khi hỏi về dữ liệu của ta | RAG cộng quy tắc trong prompt: nói "tôi không biết" |

## Ví dụ minh họa (giả định, không phải khách hàng thật)

**Đội hỗ trợ muốn trả lời từ trung tâm trợ giúp.** Vấn đề là kiến thức, không phải phong cách. Dùng prompt cho giọng điệu, rồi thêm RAG trên các bài trợ giúp. Fine-tuning không nên là bước đầu vì bài viết thay đổi.

**Đội marketing cần mô tả sản phẩm đúng giọng thương hiệu.** Bắt đầu với prompt chi tiết và vài ví dụ. Nếu hàng trăm kết quả mỗi ngày vẫn lệch và prompt đã dài, fine-tuning trên các mô tả đã duyệt có thể giúp ích.

**Công ty phải gắn nhãn email đến vào 12 nhóm nội bộ.** Một prompt có định nghĩa nhóm và ví dụ có thể đã đủ. Nếu khối lượng lớn và cần chi phí hay độ nhất quán, một mô hình nhỏ được fine-tune có thể đáng giá, nhưng chỉ sau khi đánh giá cho thấy lợi ích.

**Đội pháp chế muốn câu trả lời dựa trên các hợp đồng hiện hành.** RAG, kèm trích dẫn và người duyệt. Fine-tuning không đảm bảo chính xác về từng tài liệu cụ thể.

## Lập bộ đánh giá trước

Dù chọn hướng nào, bạn cần cách biết nó có hiệu quả không.

- Thu thập **20 đến 50 đầu vào thực tế** kèm ghi chú câu trả lời tốt cần có gì. Thêm các ca khó và biên.
- Quyết định **cách chấm đơn giản**: đạt/không đạt, hoặc thang ngắn về độ đúng, định dạng và giọng điệu.
- Chạy **trước và sau** mỗi thay đổi, và lưu kết quả.
- **Không tinh chỉnh trên đúng những ca bạn dùng để báo cáo.** Hãy để riêng một số ví dụ làm kiểm tra cuối.
- Thêm vài ca mà đáp án đúng là "tôi không biết".

Nếu không đo được sự cải thiện, bạn không thể biết một hướng tốn kém có đáng không.

## Đi sâu hơn

**Chẩn đoán trước khi chọn.** Với mỗi câu trả lời sai, hỏi: lỗi này do **thiếu thông tin** (mô hình chưa từng thấy dữ kiện) hay do **hành vi không nhất quán** (có đủ thông tin nhưng trình bày lúc đúng lúc sai)? Thiếu thông tin thì xét RAG. Hành vi không nhất quán thì xét prompt rồi fine-tuning. OpenAI cảnh báo thêm RAG vào một vấn đề hành vi có thể chỉ thêm nhiễu.

**Tính chi phí RAG theo mỗi truy vấn (giả định minh họa).** Giả sử mỗi truy vấn kèm 3 đoạn, mỗi đoạn khoảng 500 token, nghĩa là thêm khoảng 1.500 token đầu vào. Với 10.000 truy vấn mỗi tháng, bạn thêm khoảng 15 triệu token đầu vào. Nhân với giá đầu vào hiện hành của mô hình bạn chọn để ra chi phí thêm, rồi so với chi phí một chỉ dẫn dài không cần RAG. Đây là phép tính cho bạn thay số, không phải số đo của chúng tôi.

**Mẫu ca đánh giá để dùng chung cho cả ba hướng** (một dòng mỗi ca, ví dụ lưu dạng JSONL):

```
{"input": "<CÂU_HỎI_THẬT>", "expected": "<Ý_CẦN_CÓ>", "must_not": "<ĐIỀU_KHÔNG_ĐƯỢC_NÓI>", "type": "knowledge|style|refuse"}
```

Chạy cùng 30 ca qua: (a) prompt cơ bản, (b) prompt cải tiến, (c) cộng RAG, (d) bản fine-tune. Ghi tỉ lệ đạt theo từng loại `type`; bạn sẽ thấy hướng nào sửa đúng loại lỗi nào.

**Danh sách lỗi khi vận hành:**
- RAG: tài liệu cũ không bị gỡ, chia đoạn cắt giữa ý, truy xuất đúng nhưng mô hình bỏ qua đoạn đó.
- Fine-tuning: dữ liệu huấn luyện lẫn câu trả lời sai, thay mô hình nền là phải làm lại, rò rỉ dữ liệu cá nhân vào bộ huấn luyện.
- Prompt: thêm quy tắc mới làm hỏng quy tắc cũ; luôn chạy lại bộ thử.

**Khi lời khuyên này KHÔNG áp dụng.** Nếu tài liệu nhỏ đủ vừa cửa sổ ngữ cảnh và ít đổi, dán thẳng vào prompt (có thể kèm caching) thường đơn giản hơn RAG. Nếu bạn cần mô hình nhỏ chạy cục bộ hoặc độ trễ rất thấp ở quy mô lớn, fine-tuning có thể hợp lý sớm hơn thứ tự trên. Nếu chưa đo được gì, đừng tuyên bố hướng nào "tốt hơn". Về cách viết prompt, xem [hướng dẫn prompt engineering](@guide:prompt-engineering-guide).

## Những lỗi thường gặp

- Fine-tune để dạy sự kiện, trong khi RAG làm việc đó tốt hơn.
- Xây RAG khi vấn đề thật là prompt chưa rõ.
- Bỏ qua đánh giá và phán đoán dựa trên vài ví dụ gây ấn tượng.
- Đổi cùng lúc prompt, truy xuất và mô hình, nên không biết nguyên nhân.
- Quên bảo trì: chỉ mục và bộ dữ liệu cần có người phụ trách.

## Những điều cần nhớ

- Prompt trước, vì rẻ nhất, nhanh nhất và dễ hoàn tác nhất.
- Dùng RAG khi mô hình cần kiến thức nó không có, hoặc kiến thức hay thay đổi.
- Dùng fine-tuning cho hành vi, phong cách hoặc định dạng nhất quán ở quy mô lớn, không phải để nhồi dữ kiện.
- Công sức và chi phí tăng dần từ prompt đến RAG đến fine-tuning, nên hãy dùng bằng chứng để "xin" từng bước.
- Lập một bộ đánh giá nhỏ trước khi bắt đầu và so sánh sau mỗi thay đổi.

Muốn có một tờ hỗ trợ quyết định? Hãy tải bảng chọn Prompt, RAG hay Fine-tuning miễn phí bên dưới.

**Nguồn (đã kiểm tra 2026-12-02)**

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [OpenAI: Fine-tuning guide](https://developers.openai.com/api/docs/guides/fine-tuning)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

## Câu hỏi thường gặp

### Có thể dùng RAG và fine-tuning cùng nhau không?

Có. Mô hình phổ biến là RAG cho dữ kiện và mô hình fine-tune cho phong cách hoặc định dạng nhất quán. Hãy thêm từng thứ một và xác nhận mỗi thứ cải thiện kết quả đánh giá của bạn.

### Fine-tuning có tốt hơn prompt không?

Không tự động. Với nhiều tác vụ, một prompt viết tốt kèm ví dụ là đủ. Fine-tuning đáng giá chủ yếu khi bạn cần hành vi rất nhất quán ở quy mô lớn hoặc muốn prompt ngắn hơn, và khi có dữ liệu huấn luyện tốt.

### RAG có ngăn được việc AI bịa thông tin không?

Nó giảm bằng cách đưa văn bản nguồn thật cho mô hình, nhưng không loại bỏ hoàn toàn. Truy xuất có thể bỏ sót đoạn đúng, và mô hình vẫn có thể hiểu sai điều tìm được. Hãy yêu cầu trích dẫn và kiểm tra các câu trả lời quan trọng.

### Cần bao nhiêu dữ liệu để fine-tune?

Tùy tác vụ, nhà cung cấp và phương pháp, nên hãy xem tài liệu hiện hành. Chất lượng quan trọng hơn số lượng, và bạn còn cần thêm ví dụ để dành cho đánh giá.

### Nếu prompt của tôi quá dài thì sao?

Trước hết hãy dọn gọn: bỏ các quy tắc trùng lặp và giữ lại ví dụ quan trọng. Nếu một phần là tài liệu tham khảo, hãy chuyển sang truy xuất. Nếu đó là hành vi lặp lại ở quy mô rất lớn, cân nhắc fine-tuning hoặc [prompt caching](@guide:caching) để giảm chi phí; xem [tài liệu caching của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
