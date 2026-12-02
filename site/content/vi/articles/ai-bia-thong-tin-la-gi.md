---
id: hallucination
title: 7 lỗi hay mắc khi AI bịa thông tin và cách sửa
description: Hallucination là gì, vì sao AI bịa thông tin, rủi ro cao ở đâu và thói quen giúp bạn phát hiện, giảm thông tin bịa khi dùng AI hằng ngày.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
sources: OpenAI - Why language models hallucinate|https://openai.com/index/why-language-models-hallucinate/;;Ji et al. - Survey of Hallucination in Natural Language Generation|https://arxiv.org/abs/2202.03629;;Anthropic - Reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;NIST - AI Risk Management Framework (có Generative AI Profile)|https://www.nist.gov/itl/ai-risk-management-framework;;Kalai và Vempala - Calibrated Language Models Must Hallucinate|https://arxiv.org/abs/2311.14648;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
verified: 2026-12-02
value: A risk-tiered verification table, a copy-paste quote-first prompt that makes unsupported claims retractable, and a list of failure modes where checking the AI with the AI does not work.
format: mistakes
opening: generic-you-situation
---

Bạn nhờ một trợ lý AI cho nguồn tham khảo và nhận về một trích dẫn rất gọn gàng: có tác giả, tên tạp chí, năm xuất bản. Bạn mất mười phút đi tìm, và bài báo đó không hề tồn tại. Đó là **hallucination** (ảo giác, hay "AI bịa thông tin"): đầu ra nghe trôi chảy, tự tin nhưng sai, không có căn cứ hoặc bị bịa ra. Giới nghiên cứu đã khảo sát hiện tượng này nhiều năm, chẳng hạn trong [khảo sát của Ji và cộng sự](https://arxiv.org/abs/2202.03629). Mô hình không có ý định lừa bạn; nó chỉ tạo ra đoạn văn trông có vẻ đúng.

Hallucination có quy luật, và những sai lầm của người dùng khi đối phó với nó cũng có quy luật. Dưới đây là bảy lỗi người ta lặp đi lặp lại. Mỗi lỗi nêu rõ chuyện gì xảy ra, vì sao, và cách sửa.

## Nhóm lỗi về chuyện "trông có vẻ đúng" (1-3)

### Lỗi 1: Coi trôi chảy là đúng

**Chuyện xảy ra:** một đoạn văn mượt và tự tin được chép thẳng vào báo cáo mà không kiểm.

**Vì sao:** mô hình ngôn ngữ được huấn luyện để dự đoán đoạn văn có khả năng xuất hiện tiếp theo. Nhiệm vụ cốt lõi là tạo văn bản **hợp lý**, không phải kiểm tra văn bản **đúng**, và nó dùng cùng một giọng tự tin cho điều nó nắm chắc lẫn điều nó chỉ nhớ mang máng. Kiến thức còn bị nén chứ không lưu như một cơ sở dữ liệu gọn gàng, nên chi tiết hiếm có thể bị mờ hoặc mất, và còn có mốc dừng kiến thức.

**Cách sửa:** coi mọi đầu ra là bản nháp cần kiểm chứng. Bắt đầu từ những thứ dễ bịa nhất: tên, con số, ngày tháng, câu trích và đường link.

### Lỗi 2: Tin trích dẫn vì nó trông giống trích dẫn

**Chuyện xảy ra:** bạn giữ lại một tài liệu tham khảo vì có tác giả, tạp chí và định dạng nghe hợp lý.

**Vì sao:** **định dạng** của một trích dẫn rất dễ bắt chước mà không cần bài báo thật nào đứng sau. Khi thiếu thông tin, chỗ trống bị lấp bằng thứ khớp với hình dạng của một câu trả lời.

**Cách sửa:** tìm tiêu đề và tác giả trong thư viện, cơ sở dữ liệu hoặc trang nhà xuất bản. Không thấy thì coi như không có thật. Mở từng link và đọc đúng đoạn được cho là hỗ trợ khẳng định.

### Lỗi 3: Hỏi theo kiểu dẫn dắt

**Chuyện xảy ra:** bạn hỏi "Báo cáo năm 2019 của X nói gì về Y?" và nhận một bản tóm tắt chi tiết về một báo cáo chưa từng tồn tại.

**Vì sao:** câu hỏi đã mặc định báo cáo có thật, nên mô hình xây tiếp trên tiền đề thay vì phản bác.

**Cách sửa:** hỏi trung tính ("Có báo cáo năm 2019 của X về Y không?") và cho phép từ chối: "Nếu không chắc, hãy nói rõ. Đừng bịa nguồn."

## Nhóm lỗi về câu hỏi phụ và nguồn (4-5)

### Lỗi 4: Dựa vào câu "Bạn chắc chứ?"

**Chuyện xảy ra:** bạn phản bác, mô hình xin lỗi rồi đổi một đáp án đúng, hoặc bênh vực một đáp án sai.

**Vì sao:** câu trả lời thứ hai là một lần sinh văn bản hợp lý khác, không phải cuộc kiểm toán câu trả lời đầu.

**Cách sửa:** hỏi căn cứ: "Trích nguyên câu trong văn bản hỗ trợ điều này." Hoặc hỏi lại bằng cách khác; nếu đáp án đổi giữa các lần, coi là không chắc. Tốt nhất là đối chiếu nguồn độc lập.

### Lỗi 5: Không đưa văn bản nguồn cho mô hình

**Chuyện xảy ra:** bạn hỏi về một tài liệu bằng trí nhớ và nhận bản tóm tắt tự tin nói điều tài liệu không hề nói.

**Vì sao:** không có tư liệu để dựa vào, mô hình quay về các khuôn mẫu chung.

**Cách sửa:** đưa văn bản vào và yêu cầu chỉ trả lời dựa trên đó:

```
Chỉ trả lời dựa trên đoạn văn nằm giữa thẻ <document>.
Nếu câu trả lời không có trong văn bản, hãy nói "Không tìm thấy trong tài liệu."
Trích nguyên câu bạn đã dùng.

<document>
...dán văn bản vào đây...
</document>
```

Khi nguồn quá lớn để dán, [RAG](@guide:rag) sẽ tự lấy các đoạn liên quan. Với đoạn dán dài, nhớ giới hạn của [cửa sổ ngữ cảnh](@guide:context) và việc đầu vào dài có thể được dùng không đều. Yêu cầu mơ hồ cũng mời gọi nội dung độn, nên hãy thu hẹp nhiệm vụ như trong bài [viết prompt tốt hơn](@guide:prompts).

## Nhóm lỗi về mức độ kiểm tra (6-7)

### Lỗi 6: Tin rằng có tìm kiếm web là an toàn

**Chuyện xảy ra:** trợ lý hiện nguồn, bạn thôi không kiểm nữa.

**Vì sao:** trợ lý có tìm kiếm vẫn có thể đọc sai một trang, tóm tắt quá tay hoặc trích nguồn không hỗ trợ khẳng định.

**Cách sửa:** mở nguồn và đọc đúng phần liên quan. Ưu tiên câu trả lời có hiện nguồn, và để mức kiểm tương xứng rủi ro:

| Tình huống | Mức kiểm tối thiểu | Đánh đổi |
| --- | --- | --- |
| Lên ý tưởng, viết lại văn bản của bạn | Đọc lướt | Nhanh, ít bảo vệ |
| Số liệu cho ghi chú nội bộ | Mở mọi nguồn, đối chiếu từng con số | Vài phút mỗi trang |
| Hỏi đáp về tài liệu dài | Prompt trích dẫn trước kèm kiểm chuỗi (bên dưới) | Prompt dài hơn, tốn thêm [token](@guide:tokens) |
| Xuất bản, pháp lý, y tế, tài chính | Nguồn gốc cộng người có chuyên môn | Chậm nhất, nhưng là cách duy nhất an toàn |

### Lỗi 7: Chỉ kiểm khẳng định đầu tiên

**Chuyện xảy ra:** câu mở đầu khớp, nên mười câu sau đi qua mà không ai kiểm.

**Vì sao:** trong câu trả lời dài nhiều bước, lỗi nhỏ ở đầu kéo theo các bước sau, và con số, thống kê, chi tiết hiếm chính là nơi giá trị hợp lý nhưng sai ẩn nấp.

**Cách sửa:** làm một lượt đơn giản. Tô sáng mọi khẳng định kiểm được, gắn nhãn **đã kiểm**, **chưa kiểm** hoặc **đã bỏ**, xác minh với nguồn gốc, thay phần không xác minh được bằng cách diễn đạt dè dặt hoặc xóa, và ghi lại nguồn đã dùng.

## Đi sâu hơn: sàn hallucination không bằng không

Một kết quả lý thuyết của [Kalai và Vempala](https://arxiv.org/abs/2311.14648) lập luận rằng một mô hình ngôn ngữ được hiệu chỉnh thống kê buộc phải bịa với những sự kiện "tùy ý" không suy ra được từ dữ liệu huấn luyện, với tần suất xấp xỉ tỷ lệ các sự kiện chỉ xuất hiện một lần trong huấn luyện. Nói đơn giản: **sự kiện chỉ xuất hiện đúng một lần (ngày thành lập một công ty nhỏ, số trang một bài báo ít người biết) là nơi việc đoán đã được cài sẵn.** Hãy coi đó là lý do để thận trọng, không phải số đo của bất kỳ sản phẩm nào. Một [phân tích của OpenAI](https://openai.com/index/why-language-models-hallucinate/) cũng cho rằng cách huấn luyện và đánh giá hiện nay thường thưởng cho việc đoán hơn là thừa nhận không chắc.

[Hướng dẫn của Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) đưa ra các bước cùng hướng: cho phép nói "tôi không biết", trích nguyên văn trước rồi mới phân tích, và buộc mỗi khẳng định gắn với một trích dẫn. Tài liệu ghi rõ những cách này giảm chứ không loại bỏ hallucination, và gợi ý chạy cùng prompt nhiều lần rồi xem chỗ khác nhau, dù ba lần cùng sai vẫn là sai. [OWASP Top 10 cho ứng dụng LLM](https://genai.owasp.org/llm-top-10/) xếp thông tin sai lệch thành một nhóm rủi ro riêng, còn [khung quản lý rủi ro của NIST](https://www.nist.gov/itl/ai-risk-management-framework) cũng xử lý theo mức độ rủi ro thay vì một quy tắc cho tất cả. Với thói quen an toàn rộng hơn, xem [dùng AI an toàn](@guide:safety); nếu mô hình có thể hành động ([AI agent](@guide:agents)), hãy giữ bước duyệt của con người.

### Kiểm quote chứ đừng kiểm cảm giác

Mô hình có thể bịa cả một "câu trích". Đoạn Python thuần (không cần thư viện) dưới đây đánh dấu mọi câu trích không có trong văn bản của bạn:

```python
# Thay document.txt và danh sách quotes bằng nội dung của bạn.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # bỏ qua khoảng trắng và hoa/thường

quotes = [
    "dán câu trích 1 từ câu trả lời của AI",
    "dán câu trích 2 từ câu trả lời của AI",
]
for q in quotes:
    status = "TÌM THẤY" if norm(q) in norm(document) else "KHÔNG THẤY - coi như bịa"
    print(f"{status}: {q[:60]}")
```

### Bộ 10 câu hỏi dò cho lĩnh vực của bạn

Viết mười câu mà bạn đã biết đáp án: bốn sự kiện phổ biến, ba sự kiện ít người biết, hai câu có tiền đề sai (một báo cáo không tồn tại) và một câu đòi trích dẫn. Chạy trên trợ lý bạn đang dùng, ghi lại đúng, sai và "thừa nhận không biết", rồi chạy lại mỗi khi đổi mô hình. Đây là phép đo của riêng bạn, không cần điểm số của ai khác.

**Khi lời khuyên này KHÔNG áp dụng.** Với sáng tác, truyện hay lên ý tưởng, nội dung "bịa" chính là mục đích, nên kiểm chứng vô nghĩa. Với tác vụ có bộ kiểm tra tự động (code có test, phép tính bạn tính lại được), hãy chạy bộ kiểm tra thay vì quy trình thủ công. Với việc chỉ định dạng hoặc dịch đoạn ngắn, đọc lướt là đủ.

Muốn có bản in được? Hãy tải [checklist kiểm tra thông tin AI](@res:hallucination) miễn phí bên dưới.

## Những điều cần nhớ

- Hallucination là đầu ra trôi chảy, tự tin nhưng sai hoặc không có căn cứ.
- Mô hình dự đoán văn bản hợp lý nên có thể lấp chỗ trống bằng chi tiết bịa.
- Rủi ro tăng với sự kiện ít người biết, con số, trích dẫn và sự kiện gần đây.
- Kiểm tra chi tiết cụ thể, mở nguồn và đối chiếu các khẳng định quan trọng.
- Giảm rủi ro bằng cách đưa văn bản nguồn, cho phép "tôi không biết", thu hẹp nhiệm vụ và kiểm chứng tương xứng mức rủi ro.

## Nguồn (đã kiểm tra 2026-12-02)

- [OpenAI - Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)
- [Ji et al. - Survey of Hallucination in Natural Language Generation](https://arxiv.org/abs/2202.03629)
- [Kalai và Vempala - Calibrated Language Models Must Hallucinate](https://arxiv.org/abs/2311.14648)
- [Anthropic - Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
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
