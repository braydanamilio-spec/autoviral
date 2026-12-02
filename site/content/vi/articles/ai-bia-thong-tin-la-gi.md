---
id: hallucination
title: AI bịa thông tin (hallucination) là gì? Cách phòng tránh
description: Hallucination là gì, vì sao AI bịa thông tin, rủi ro cao ở đâu và thói quen giúp bạn phát hiện, giảm thông tin bịa khi dùng AI hằng ngày.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
sources: OpenAI - Why language models hallucinate|https://openai.com/index/why-language-models-hallucinate/;;Ji et al. - Survey of Hallucination in Natural Language Generation|https://arxiv.org/abs/2202.03629;;Anthropic - Reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;NIST - AI Risk Management Framework (có Generative AI Profile)|https://www.nist.gov/itl/ai-risk-management-framework
verified: 2026-12-02
value: A risk-tiered verification table, a copy-paste quote-first prompt that makes unsupported claims retractable, and a list of failure modes where checking the AI with the AI does not work.
---

Bạn nhờ một trợ lý AI cung cấp nguồn tham khảo và nhận được một trích dẫn rất gọn gàng, có tác giả, tạp chí và năm xuất bản. Bạn đi tìm thì bài báo đó không hề tồn tại. Đây chính là **hallucination** (ảo giác, hay còn gọi là AI bịa thông tin): đầu ra nghe trôi chảy và tự tin nhưng sai, không có căn cứ hoặc bị bịa ra. Đây là một trong những giới hạn quan trọng nhất bạn cần hiểu nếu dùng AI cho những việc có ý nghĩa.

Tin tốt là hallucination không phải phép màu ngẫu nhiên. Nó có quy luật, và vài thói quen đơn giản sẽ giúp bạn bắt được phần lớn. Bài viết này giải thích ngắn gọn chuyện gì đang diễn ra và đưa ra quy trình thực tế để phát hiện và giảm thiểu.

## Hallucination là gì?

Hallucination là câu trả lời không dựa trên thực tế hoặc trên tài liệu bạn cung cấp, nhưng lại được trình bày như thể là thật. Các dạng thường gặp:

- một sự kiện, ngày tháng hoặc tên người bị bịa
- trích dẫn, đường link hoặc câu nói sai hay không có thật
- hàm, cài đặt hoặc câu lệnh phần mềm không tồn tại
- bản tóm tắt tự tin về một tài liệu nhưng nói điều tài liệu không hề nói
- khẳng định về một sự kiện mà mô hình không thể biết

Lưu ý rằng hallucination không phải là nói dối theo nghĩa của con người. Mô hình không có ý định lừa bạn. Nó chỉ tạo ra đoạn văn trông có vẻ đúng.

## Vì sao hallucination xảy ra?

Ở mức khái niệm, mô hình ngôn ngữ được huấn luyện để dự đoán đoạn văn nào có khả năng xuất hiện tiếp theo. Qua một lượng văn bản khổng lồ, nó học được quy luật ngôn ngữ và nhiều kiến thức chung. Nhưng nhiệm vụ cốt lõi của nó là tạo ra văn bản **hợp lý**, chứ không phải kiểm tra văn bản **đúng**.

Một phân tích của [OpenAI](https://openai.com/index/why-language-models-hallucinate/) cho rằng cách huấn luyện và đánh giá hiện nay thường thưởng cho việc đoán hơn là thừa nhận không chắc, và [khảo sát của Ji và cộng sự](https://arxiv.org/abs/2202.03629) tổng hợp nguyên nhân cùng cách đo hallucination. Từ đó có một số hệ quả:

- **Trôi chảy không phải là bằng chứng.** Một câu mượt mà vẫn có thể sai. Mô hình dùng cùng giọng tự tin cho điều nó nắm chắc lẫn điều nó chỉ nhớ mang máng.
- **Chỗ trống bị lấp đầy.** Khi thiếu thông tin, mô hình vẫn có thể tạo ra thứ khớp với hình dạng của một câu trả lời, ví dụ một trích dẫn trông giống trích dẫn thật.
- **Kiến thức bị nén.** Huấn luyện không lưu một cơ sở dữ liệu sự kiện gọn gàng. Chi tiết hiếm có thể bị mờ hoặc mất.
- **Kiến thức có mốc dừng.** Mô hình có thể không biết sự kiện gần đây, trừ khi nó tra cứu được hoặc bạn cung cấp.
- **Câu hỏi có thể dẫn dắt.** Nếu bạn hỏi "Báo cáo năm 2019 của X nói gì về Y?", mô hình có thể mặc định báo cáo đó tồn tại và bịa thêm chi tiết.

Điều này không có nghĩa mô hình vô dụng. Nó có nghĩa là bạn nên coi đầu ra là **bản nháp cần kiểm chứng**, nhất là khi rủi ro cao.

## Rủi ro cao ở đâu?

Hallucination không xảy ra đều ở mọi nơi. Hãy đặc biệt cẩn thận với:

| Vùng rủi ro cao | Lý do |
| --- | --- |
| Sự kiện ít người biết | Ít tư liệu huấn luyện nên mô hình đoán |
| Con số, thống kê và ngày tháng | Dễ tạo ra giá trị hợp lý nhưng sai |
| Trích dẫn, link và câu nói | Định dạng dễ bắt chước mà không có thật |
| Sự kiện gần đây | Kiến thức có thể đã cũ |
| Chi tiết kỹ thuật chuyên sâu | Tên, tham số, phiên bản chính xác dễ bị nhòe |
| Chi tiết pháp lý, y tế, tài chính | Sai sót có thể gây hại thật |
| Suy luận dài nhiều bước | Lỗi nhỏ ban đầu kéo theo các bước sau |

Rủi ro thấp hơn, dù không bao giờ bằng không, gồm viết lại văn bản bạn đưa, lên ý tưởng, định dạng và giải thích các khái niệm phổ biến.

## Cách phát hiện hallucination

Hãy đưa những thói quen này vào quy trình của bạn:

1. **Tìm các chi tiết cụ thể.** Tên, con số, ngày tháng, câu trích và link là những thứ cần kiểm tra trước.
2. **Tự xác minh trích dẫn.** Tìm tiêu đề và tác giả trong thư viện, cơ sở dữ liệu hoặc trang của nhà xuất bản. Nếu không tìm thấy, hãy coi như nó không có thật.
3. **Mở link.** Kiểm tra trang có tồn tại và có thực sự nói đúng như câu trả lời khẳng định không.
4. **Đối chiếu nguồn thứ hai.** Dùng tài liệu tham khảo đáng tin, tài liệu chính thức hoặc chuyên gia.
5. **Yêu cầu mô hình chỉ ra căn cứ.** "Đoạn nào trong văn bản hỗ trợ điều này?" có thể lộ ra một khẳng định thiếu căn cứ.
6. **Hỏi lại theo cách khác.** Nếu câu trả lời thay đổi giữa các lần, hãy coi nó là không chắc chắn.
7. **Cảnh giác với câu trả lời quá hoàn hảo.** Một đáp án gọn gàng cho câu hỏi mơ hồ hoặc hiếm gặp đáng bị nghi ngờ.

Để có một quy trình in ra được, hãy dùng checklist kiểm tra thông tin miễn phí ở cuối bài.

## Cách giảm hallucination

Bạn không thể loại bỏ hoàn toàn, nhưng có thể giảm xác suất.

### Đưa văn bản nguồn cho mô hình

Kỹ thuật mạnh nhất là cung cấp tài liệu và yêu cầu mô hình trả lời **chỉ dựa trên đó**. Ví dụ:

```
Chỉ trả lời dựa trên đoạn văn nằm giữa thẻ <document>.
Nếu câu trả lời không có trong văn bản, hãy nói "Không tìm thấy trong tài liệu."
Trích nguyên câu bạn đã dùng.

<document>
...dán văn bản vào đây...
</document>
```

Khi nguồn quá lớn để dán, kỹ thuật **retrieval-augmented generation** sẽ tự động lấy các đoạn liên quan. Bài [RAG cho người mới](@guide:rag) giải thích chi tiết.

### Cho phép mô hình nói "tôi không biết"

Mô hình thường cố tỏ ra hữu ích bằng cách luôn trả lời. Bạn có thể thay đổi điều đó:

- "Nếu bạn không chắc, hãy nói rõ và giải thích điều gì chưa chắc."
- "Tách phần bạn tự tin khỏi phần bạn đang đoán."
- "Đừng bịa nguồn. Nếu không nêu được nguồn thật, hãy nói như vậy."

Cách này không khiến mô hình hoàn toàn chuẩn xác về độ tự tin, nhưng giảm việc bị ép phải đoán.

### Thu hẹp nhiệm vụ

Prompt mơ hồ dễ sinh ra nội dung độn. Yêu cầu rõ ràng, cụ thể sẽ giúp ích, như trong bài [viết prompt tốt hơn](@guide:prompts). Hãy chia việc dài thành các bước và kiểm tra từng bước.

### Dùng công cụ biết tra cứu

Một số trợ lý có thể tìm kiếm web hoặc mở tệp. Những câu trả lời này thường có căn cứ tốt hơn, nhưng vẫn phải kiểm tra: mô hình có thể đọc sai hoặc tóm tắt quá đà. Hãy ưu tiên câu trả lời có kèm nguồn, và mở những nguồn đó.

### Kiểm chứng tương xứng với mức rủi ro

Một buổi lên ý tưởng thông thường cần ít kiểm tra. Nội dung y tế, pháp lý, tài chính hay sắp xuất bản cần kiểm chứng đầy đủ, và thường cần một người có chuyên môn.

## Quy trình kiểm chứng nhanh

1. Đánh dấu mọi khẳng định có thể kiểm tra: tên, con số, ngày tháng, câu trích, link.
2. Gắn nhãn từng mục là **đã kiểm**, **chưa kiểm** hoặc **đã bỏ**.
3. Xác minh bằng nguồn gốc hoặc nguồn có thẩm quyền.
4. Thay phần không xác minh được bằng cách diễn đạt dè dặt, hoặc xóa đi.
5. Ghi lại những nguồn bạn đã dùng.

## Đi sâu hơn: kiểm chứng theo mức rủi ro và prompt trích dẫn trước

**Khung quyết định.** Đừng kiểm chứng mọi thứ như nhau, vì sẽ tốn thời gian mà vẫn sót. Hãy phân tầng:

| Mức rủi ro | Ví dụ | Mức kiểm chứng tối thiểu |
| --- | --- | --- |
| Thấp | ý tưởng, viết lại văn bản của bạn | đọc lướt, sửa giọng văn |
| Vừa | email gửi khách, số liệu trong báo cáo nội bộ | mở nguồn, đối chiếu từng con số |
| Cao | y tế, pháp lý, tài chính, nội dung xuất bản | nguồn gốc + người có chuyên môn duyệt |

Đánh đổi: kiểm chứng càng kỹ càng chậm. Khung quản lý rủi ro của [NIST](https://www.nist.gov/itl/ai-risk-management-framework) cũng chọn cách xử lý theo mức độ rủi ro thay vì một quy tắc cho tất cả.

**Prompt "trích dẫn trước".** Tài liệu của [Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) khuyên với tài liệu dài, hãy yêu cầu mô hình trích nguyên văn trước rồi mới phân tích, và rút lại khẳng định nào không tìm được trích dẫn hỗ trợ. Mẫu để dán (thay phần trong ngoặc nhọn):

```
Dựa CHỈ vào <document> bên dưới.
Bước 1: trích nguyên văn các câu liên quan tới {câu hỏi của bạn}, đánh số.
Nếu không có, ghi "Không tìm thấy trích dẫn phù hợp."
Bước 2: trả lời, mỗi ý ghi số trích dẫn hỗ trợ. Ý nào không có trích dẫn thì bỏ.
<document>{dán văn bản}</document>
```

Cách kiểm tra: dò vài câu trích bằng chức năng tìm kiếm trong tài liệu gốc. Câu nào không có trong bản gốc là dấu hiệu mô hình vẫn bịa. Trích dẫn cũng tốn thêm [token](@guide:tokens) và cần văn bản vừa trong [cửa sổ ngữ cảnh](@guide:context).

**Những cách thất bại thường gặp:**

- Dùng chính AI đó để "kiểm tra lại" mà không có nguồn ngoài: nó có thể bênh câu sai.
- Chỉ kiểm câu đầu, bỏ qua các con số ở giữa.
- Tin link vì định dạng đẹp mà không mở.
- Nhờ AI tìm web rồi coi kết quả là đã xác minh; hãy đọc trang gốc.
- So sánh nhiều lần chạy: [Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) gợi ý chạy cùng prompt nhiều lần và xem chỗ khác nhau, nhưng ba lần cùng sai vẫn là sai.

Giữ quy tắc an toàn chung trong bài [dùng AI an toàn](@guide:safety) và nếu mô hình có thể hành động (xem [AI agent](@guide:agents)), hãy giữ bước duyệt của con người.

**Khi lời khuyên này KHÔNG áp dụng.** Với việc sáng tạo thuần túy (truyện, slogan, lên ý tưởng) thì "sai sự thật" không phải lỗi, nên không cần trích dẫn. Với tác vụ chỉ định dạng hoặc dịch văn bản ngắn, kiểm chứng đầy đủ là quá mức; đọc lướt là đủ.

## Key takeaways

- Hallucination là đầu ra trôi chảy, tự tin nhưng sai hoặc không có căn cứ.
- Mô hình dự đoán văn bản hợp lý nên có thể lấp chỗ trống bằng chi tiết bịa.
- Rủi ro tăng với sự kiện ít người biết, con số, trích dẫn và sự kiện gần đây.
- Kiểm tra chi tiết cụ thể, mở nguồn và đối chiếu các khẳng định quan trọng.
- Giảm rủi ro bằng cách đưa văn bản nguồn, cho phép "tôi không biết", thu hẹp nhiệm vụ và kiểm chứng tương xứng mức rủi ro.

Muốn có bản in được? Hãy tải checklist kiểm tra thông tin AI miễn phí bên dưới.

## Nguồn (đã kiểm tra 2026-12-02)

- [OpenAI - Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)
- [Ji et al. - Survey of Hallucination in Natural Language Generation](https://arxiv.org/abs/2202.03629)
- [Anthropic - Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [NIST - AI Risk Management Framework (có Generative AI Profile)](https://www.nist.gov/itl/ai-risk-management-framework)

## Câu hỏi thường gặp

### Hallucination có nghĩa là AI đang nói dối không?

Không. Nói dối cần có chủ ý. Mô hình tạo ra văn bản khớp với quy luật, và đôi khi văn bản đó sai. Tuy vậy, tác động đến bạn là tương tự, nên việc kiểm chứng vẫn quan trọng.

### Các mô hình mới hơn có hết hoàn toàn hallucination không?

Các nhà cung cấp luôn cố giảm hallucination, nhưng không nên cho rằng nó đã biến mất. Hãy coi mọi mô hình đều có thể sai và xem tài liệu hiện hành để biết các giới hạn đã biết.

### Hỏi lại "Bạn chắc chứ?" có sửa được câu trả lời sai không?

Không đáng tin cậy. Mô hình có thể đổi một đáp án đúng hoặc bênh vực một đáp án sai. Tốt hơn là yêu cầu nó trích đoạn trong văn bản nguồn của bạn, hoặc tự kiểm tra bằng một nguồn độc lập.

### Có tìm kiếm web là đủ để tránh hallucination không?

Nó giúp ích nhưng không đảm bảo. Trợ lý vẫn có thể đọc sai một trang hoặc trích nguồn không hỗ trợ khẳng định. Hãy mở nguồn và đọc đúng đoạn liên quan.

### Tôi có thể tin AI khi tóm tắt tài liệu của chính mình không?

Tóm tắt văn bản bạn cung cấp thường ít rủi ro hơn trả lời theo trí nhớ, nhưng sai sót vẫn xảy ra, như bỏ sắc thái hoặc thêm chi tiết. Hãy kiểm tra ngẫu nhiên các ý chính với bản gốc.
