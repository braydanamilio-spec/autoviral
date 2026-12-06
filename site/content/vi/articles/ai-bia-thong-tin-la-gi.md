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
value: Bảng quyết định theo mức rủi ro, đoạn mã kiểm tra câu trích và bộ 10 câu hỏi thử, biến lời khuyên về chuyện AI bịa thông tin thành quy trình bạn làm được ngay hôm nay.
format: mistakes
opening: generic-you-situation
---

Bạn nhờ một trợ lý AI cho nguồn tham khảo và nhận về một trích dẫn rất gọn gàng: có tác giả, tên tạp chí, năm xuất bản. Bạn mất mười phút đi tìm, và bài báo đó không hề tồn tại. Đó là hiện tượng **AI bịa thông tin** (hallucination): câu trả lời nghe trôi chảy, tự tin nhưng sai, không có căn cứ hoặc bị bịa ra. Giới nghiên cứu đã khảo sát hiện tượng này nhiều năm, chẳng hạn trong [khảo sát của Ji và cộng sự](https://arxiv.org/abs/2202.03629). Mô hình không có ý định lừa bạn; nó chỉ tạo ra đoạn văn trông có vẻ đúng.

Việc AI bịa thông tin có quy luật, và cách người dùng xử lý sai cũng có quy luật. Dưới đây là bảy lỗi hay lặp lại nhất, mỗi lỗi kèm biểu hiện, nguyên nhân và cách sửa.

## Nhóm lỗi về chuyện "trông có vẻ đúng" (1-3)

### Lỗi 1: Coi trôi chảy là đúng

**Biểu hiện:** một đoạn văn mượt và tự tin được chép thẳng vào báo cáo mà không ai kiểm tra.

**Vì sao:** mô hình ngôn ngữ được huấn luyện để dự đoán đoạn văn có khả năng xuất hiện tiếp theo. Việc chính của nó là tạo ra văn bản **hợp lý**, không phải kiểm tra xem văn bản có **đúng** hay không, và nó dùng cùng một giọng tự tin cho điều nắm chắc lẫn điều chỉ nhớ mang máng. Kiến thức trong mô hình lại bị nén chứ không lưu gọn như một cơ sở dữ liệu, nên chi tiết hiếm dễ bị mờ hoặc mất; ngoài ra mô hình còn có mốc dừng kiến thức.

**Cách sửa:** coi mọi đầu ra là bản nháp cần kiểm chứng. Bắt đầu từ những thứ dễ bịa nhất: tên, con số, ngày tháng, câu trích và đường link.

### Lỗi 2: Tin trích dẫn vì nó trông giống trích dẫn

**Biểu hiện:** bạn giữ lại một tài liệu tham khảo vì có tác giả, tạp chí và định dạng nghe hợp lý.

**Vì sao:** **định dạng** của một trích dẫn rất dễ bắt chước mà không cần bài báo thật nào đứng sau. Khi thiếu thông tin, mô hình lấp chỗ trống bằng thứ trông giống một câu trả lời.

**Cách sửa:** tìm tiêu đề và tác giả trong thư viện, cơ sở dữ liệu hoặc trang nhà xuất bản. Không tìm thấy thì coi như không có thật. Mở từng đường link và đọc đúng đoạn được cho là chứng minh cho khẳng định đó.

### Lỗi 3: Hỏi theo kiểu dẫn dắt

**Biểu hiện:** bạn hỏi "Báo cáo năm 2019 của X nói gì về Y?" và nhận một bản tóm tắt chi tiết về một báo cáo chưa từng tồn tại.

**Vì sao:** câu hỏi đã mặc định báo cáo có thật, nên mô hình viết tiếp theo tiền đề đó thay vì phản bác.

**Cách sửa:** hỏi trung tính ("Có báo cáo năm 2019 của X về Y không?") và cho phép từ chối: "Nếu không chắc, hãy nói rõ. Đừng bịa nguồn."

## Nhóm lỗi về câu hỏi phụ và nguồn (4-5)

### Lỗi 4: Dựa vào câu "Bạn chắc chứ?"

**Biểu hiện:** bạn phản bác, mô hình xin lỗi rồi bỏ một đáp án đúng, hoặc bảo vệ một đáp án sai.

**Vì sao:** câu trả lời thứ hai chỉ là một lần tạo văn bản hợp lý khác, không phải một lượt rà soát lại câu trả lời đầu.

**Cách sửa:** hỏi căn cứ: "Trích nguyên câu trong văn bản hỗ trợ điều này." Hoặc hỏi lại theo cách khác; nếu đáp án thay đổi giữa các lần, hãy coi là chưa chắc chắn. Tốt nhất là đối chiếu nguồn độc lập.

### Lỗi 5: Không đưa văn bản nguồn cho mô hình

**Biểu hiện:** bạn hỏi về một tài liệu bằng trí nhớ và nhận bản tóm tắt tự tin nói điều tài liệu không hề nói.

**Vì sao:** không có tư liệu để dựa vào, mô hình quay về những khuôn mẫu chung chung.

**Cách sửa:** đưa văn bản vào và yêu cầu chỉ trả lời dựa trên đó:

```
Chỉ trả lời dựa trên đoạn văn nằm giữa thẻ <document>.
Nếu câu trả lời không có trong văn bản, hãy nói "Không tìm thấy trong tài liệu."
Trích nguyên câu bạn đã dùng.

<document>
...dán văn bản vào đây...
</document>
```

Khi nguồn quá lớn để dán, [RAG](@guide:rag) sẽ tự lấy các đoạn liên quan. Khi dán đoạn dài, hãy nhớ giới hạn của [cửa sổ ngữ cảnh](@guide:context) và việc mô hình có thể không dùng đều mọi phần của đầu vào dài. Yêu cầu mơ hồ cũng dễ dẫn đến nội dung độn, nên hãy thu hẹp yêu cầu như trong bài [viết prompt tốt hơn](@guide:prompts).

## Nhóm lỗi về mức độ kiểm tra (6-7)

### Lỗi 6: Tin rằng có tìm kiếm web là an toàn

**Biểu hiện:** trợ lý có hiện nguồn, thế là bạn thôi không kiểm tra nữa.

**Vì sao:** trợ lý có tìm kiếm vẫn có thể đọc sai một trang, tóm tắt quá đà hoặc trích một nguồn không hề chứng minh cho khẳng định.

**Cách sửa:** mở nguồn và đọc đúng phần liên quan. Ưu tiên câu trả lời có hiện nguồn, và kiểm tra kỹ đến đâu thì tùy mức rủi ro:

| Tình huống | Mức kiểm tra tối thiểu | Đánh đổi |
| --- | --- | --- |
| Lên ý tưởng, viết lại văn bản của bạn | Đọc lướt | Nhanh, ít bảo vệ |
| Số liệu cho ghi chú nội bộ | Mở mọi nguồn, đối chiếu từng con số | Vài phút mỗi trang |
| Hỏi đáp về tài liệu dài | Prompt yêu cầu trích dẫn trước, kèm kiểm tra chuỗi trích (bên dưới) | Prompt dài hơn, tốn thêm [token](@guide:tokens) |
| Xuất bản, pháp lý, y tế, tài chính | Nguồn gốc cộng người có chuyên môn | Chậm nhất, nhưng là cách an toàn duy nhất |

### Lỗi 7: Chỉ kiểm tra khẳng định đầu tiên

**Biểu hiện:** câu mở đầu đúng, thế là mười câu sau lọt qua mà không ai kiểm tra.

**Vì sao:** trong câu trả lời dài nhiều bước, lỗi nhỏ ở đầu kéo theo các bước sau, còn con số, thống kê và chi tiết hiếm chính là chỗ những giá trị nghe hợp lý nhưng sai hay ẩn nấp.

**Cách sửa:** làm một lượt đơn giản. Tô sáng mọi khẳng định có thể kiểm chứng, gắn nhãn **đã kiểm tra**, **chưa kiểm tra** hoặc **đã bỏ**, xác minh với nguồn gốc, thay phần không xác minh được bằng cách diễn đạt dè dặt hoặc xóa, và ghi lại nguồn đã dùng.

## Đi sâu hơn: tỷ lệ bịa thông tin không thể về 0

Một kết quả lý thuyết của [Kalai và Vempala](https://arxiv.org/abs/2311.14648) lập luận rằng một mô hình ngôn ngữ được hiệu chỉnh thống kê buộc phải bịa với những sự kiện "tùy ý" không suy ra được từ dữ liệu huấn luyện, với tần suất xấp xỉ tỷ lệ sự kiện chỉ xuất hiện một lần trong dữ liệu đó. Nói đơn giản: **với sự kiện chỉ xuất hiện đúng một lần (ngày thành lập một công ty nhỏ, số trang của một bài báo ít người biết), mô hình gần như chắc chắn phải đoán.** Hãy coi đó là lý do để thận trọng, không phải số đo của bất kỳ sản phẩm nào. Một [phân tích của OpenAI](https://openai.com/index/why-language-models-hallucinate/) cũng cho rằng cách huấn luyện và đánh giá hiện nay thường thưởng cho việc đoán hơn là thừa nhận không chắc.

[Hướng dẫn của Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) đưa ra các bước theo cùng hướng: cho phép nói "tôi không biết", trích nguyên văn trước rồi mới phân tích, và buộc mỗi khẳng định gắn với một trích dẫn. Tài liệu ghi rõ những cách này giảm chứ không loại bỏ hoàn toàn việc bịa thông tin, và gợi ý chạy cùng prompt nhiều lần rồi xem chỗ khác nhau, dù ba lần cùng sai thì vẫn là sai. [OWASP Top 10 cho ứng dụng LLM](https://genai.owasp.org/llm-top-10/) xếp thông tin sai lệch thành một nhóm rủi ro riêng, còn [khung quản lý rủi ro của NIST](https://www.nist.gov/itl/ai-risk-management-framework) cũng tiếp cận theo mức độ rủi ro thay vì áp một quy tắc cho mọi trường hợp. Với thói quen an toàn rộng hơn, xem [dùng AI an toàn](@guide:safety); nếu mô hình có thể hành động ([AI agent](@guide:agents)), hãy giữ bước duyệt của con người.

### Kiểm tra câu trích, đừng dựa vào cảm giác

Mô hình có thể bịa cả một "câu trích". Đoạn Python thuần (không cần thư viện) dưới đây đánh dấu mọi câu trích không có trong văn bản gốc của bạn:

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

### Bộ 10 câu hỏi thử cho lĩnh vực của bạn

Viết mười câu mà bạn đã biết đáp án: bốn sự kiện phổ biến, ba sự kiện ít người biết, hai câu có tiền đề sai (một báo cáo không tồn tại) và một câu đòi trích dẫn. Chạy bộ câu hỏi trên trợ lý bạn đang dùng, ghi lại số câu đúng, sai và "thừa nhận không biết", rồi chạy lại mỗi khi đổi mô hình. Đây là phép đo của riêng bạn, không phụ thuộc điểm số của ai khác.

**Khi nào lời khuyên này không áp dụng:** với sáng tác, viết truyện hay lên ý tưởng, nội dung "bịa" chính là mục đích, nên kiểm chứng không có ý nghĩa. Với tác vụ có sẵn cách kiểm tra tự động (code có kiểm thử, phép tính bạn tự tính lại được), hãy chạy phần kiểm tra đó thay vì làm thủ công. Với việc chỉ định dạng hoặc dịch đoạn ngắn, đọc lướt là đủ.

Muốn có bản để in? Hãy tải [checklist kiểm tra thông tin AI](@res:hallucination) miễn phí bên dưới.

## Những điều cần nhớ

- AI bịa thông tin là khi câu trả lời trôi chảy, tự tin nhưng sai hoặc không có căn cứ.
- Mô hình dự đoán văn bản hợp lý nên có thể lấp chỗ trống bằng chi tiết bịa.
- Rủi ro tăng với sự kiện ít người biết, con số, trích dẫn và sự kiện gần đây.
- Kiểm tra chi tiết cụ thể, mở nguồn và đối chiếu các khẳng định quan trọng.
- Giảm rủi ro bằng cách đưa văn bản nguồn, cho phép "tôi không biết", thu hẹp nhiệm vụ và kiểm chứng tương xứng mức rủi ro.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [OpenAI - Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)
- [Ji et al. - Survey of Hallucination in Natural Language Generation](https://arxiv.org/abs/2202.03629)
- [Kalai và Vempala - Calibrated Language Models Must Hallucinate](https://arxiv.org/abs/2311.14648)
- [Anthropic - Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST - AI Risk Management Framework (có Generative AI Profile)](https://www.nist.gov/itl/ai-risk-management-framework)

## Câu hỏi thường gặp

### AI bịa thông tin có nghĩa là nó đang nói dối không?

Không. Nói dối cần có chủ ý. Mô hình tạo ra văn bản khớp với quy luật, và đôi khi văn bản đó sai. Tuy vậy, hậu quả với bạn thì như nhau, nên kiểm chứng vẫn quan trọng.

### Các mô hình mới hơn đã hết hẳn chuyện bịa thông tin chưa?

Các nhà cung cấp luôn cố giảm tình trạng này, nhưng đừng cho rằng nó đã biến mất. Hãy coi mọi mô hình đều có thể sai và xem tài liệu hiện hành để biết các giới hạn đã biết.

### Hỏi lại "Bạn chắc chứ?" có sửa được câu trả lời sai không?

Không đáng tin cậy. Mô hình có thể bỏ một đáp án đúng hoặc bảo vệ một đáp án sai. Tốt hơn là yêu cầu nó trích đoạn trong văn bản nguồn của bạn, hoặc tự kiểm tra bằng một nguồn độc lập.

### Có tìm kiếm web là đủ để tránh bịa thông tin không?

Có ích nhưng không đảm bảo. Trợ lý vẫn có thể đọc sai một trang hoặc trích một nguồn không chứng minh cho khẳng định. Hãy mở nguồn và đọc đúng đoạn liên quan.

### Tôi có thể tin AI khi tóm tắt tài liệu của chính mình không?

Tóm tắt văn bản bạn cung cấp thường ít rủi ro hơn trả lời theo trí nhớ, nhưng sai sót vẫn xảy ra, như bỏ sắc thái hoặc thêm chi tiết. Hãy kiểm tra ngẫu nhiên các ý chính với bản gốc.
