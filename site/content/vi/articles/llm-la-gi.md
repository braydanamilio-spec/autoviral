---
id: llm-explained
title: LLM là gì? Mô hình ngôn ngữ lớn giải thích dễ hiểu
description: LLM là gì? Hiểu mô hình ngôn ngữ lớn hoạt động ra sao khi chỉ đoán từ tiếp theo, vì sao vẫn viết được cả bài văn và vì sao đôi khi nó nói sai.
date: 2026-12-15
publish_at: 2026-12-15T01:00
order: 113
category: basics
tags: LLM|mô hình ngôn ngữ|kiến thức nền tảng
tagkeys: llm|language-model|basics
flow: Văn bản được chia thành token>Mô hình tính xác suất>Chọn token tiếp theo>Lặp lại nhiều lần>Thành câu trả lời
glance: Cốt lõi=Dự đoán token tiếp theo|Học từ=Lượng văn bản rất lớn|Điểm yếu=Có thể nói sai rất tự tin
anchors: LLM là gì|mô hình ngôn ngữ lớn|LLM hoạt động thế nào|mô hình ngôn ngữ
sources: Google Developers: Introduction to Large Language Models|https://developers.google.com/machine-learning/crash-course/llm;;OpenAI Docs: Embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude Docs: Reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
related: tokens, context, hallucination, prompt-engineering-guide
value: A runnable 15-line temperature/softmax demo that shows why identical prompts give different answers, a cost-and-latency reading of the one-token-at-a-time loop, and a decision table for when an LLM is the wrong tool.
level: Người mới
verified: 2026-12-02
---

Trong lớp học tiếng Việt, cô giáo hay cho trò chơi nối từ: cô nói "hôm nay trời", cả lớp đồng thanh "nắng". Chẳng ai cần hiểu thiên văn học, các em chỉ đoán từ hợp lý tiếp theo dựa trên những gì đã nghe. Bây giờ hãy tưởng tượng một bạn học sinh đã đọc lượng sách báo khổng lồ và chơi trò nối từ đó hàng triệu lần mỗi ngày. Về bản chất, đó là điều xảy ra bên trong ChatGPT, Claude hay Gemini.

Nếu bạn từng thắc mắc **LLM là gì** và làm sao một chương trình "chỉ đoán từ tiếp theo" lại viết được cả bài luận, bài này sẽ giải thích bằng ngôn ngữ đời thường. Bạn sẽ hiểu LLM học thế nào, tạo văn bản ra sao, vì sao nó giỏi một số việc và vì sao nó vẫn có thể nói sai rất tự tin. Chúng tôi dựa vào tài liệu giáo dục của Google và các tài liệu kỹ thuật chính thức, đồng thời tránh những con số mà không ai kiểm chứng được.

## LLM là gì?

LLM là viết tắt của large language model, tức mô hình ngôn ngữ lớn. Khóa học [Machine Learning Crash Course của Google](https://developers.google.com/machine-learning/crash-course/llm) định nghĩa mô hình ngôn ngữ là mô hình ước lượng xác suất để một token hoặc một chuỗi token xuất hiện trong một chuỗi dài hơn. Nói đơn giản: cho một đoạn chữ, mô hình tính xem chữ nào có khả năng đến tiếp theo nhất.

Chữ "lớn" nói đến quy mô của mô hình (số lượng tham số) và lượng dữ liệu dùng để huấn luyện. Google mô tả LLM là bước tiến so với các kiến trúc cũ ở chỗ nó có thể xem xét toàn bộ ngữ cảnh cùng lúc thay vì đọc từng token một theo thứ tự. Các sản phẩm chat mà bạn dùng hằng ngày được xây dựng trên LLM, cộng thêm lớp huấn luyện để trả lời hội thoại và các quy tắc an toàn.

## Token: những mẩu chữ mà mô hình nhìn thấy

LLM không đọc chữ cái hay cả từ như con người. Văn bản được cắt thành các **token**, mẩu nhỏ có thể là một từ, một phần của từ hoặc một dấu câu. Mỗi token ứng với một mã số. Mô hình làm việc với các mã số đó. Bạn có thể tìm hiểu kỹ hơn ở bài [token là gì](@guide:tokens), và tải [cheat sheet về token](@res:tokens) để có sẵn bản tóm tắt.

Vì vậy khi nói "đoán từ tiếp theo", chính xác hơn là "đoán token tiếp theo". Với tiếng Việt, một từ có thể bị tách thành nhiều token, và số token phụ thuộc vào bộ cắt của từng mô hình.

## Đoán từ tiếp theo mà vẫn viết được cả bài luận

Đây là điều khiến nhiều người ngạc nhiên. Hãy xem quá trình từng bước khi bạn gõ "Viết một đoạn giới thiệu về Hà Nội":

1. Câu của bạn được chia thành token.
2. Mô hình tính, cho từng token trong bộ từ vựng, xác suất nó là token kế tiếp.
3. Một token được chọn, thường là token có xác suất cao nhưng có yếu tố ngẫu nhiên nhất định. Mức ngẫu nhiên này liên quan đến các tham số như temperature và top-p, nên cùng một câu hỏi có thể cho các câu trả lời hơi khác nhau.
4. Token vừa chọn được nối vào cuối đoạn văn, rồi cả đoạn mới (gồm câu của bạn và phần đã viết) được đưa lại vào mô hình.
5. Quy trình lặp lại cho đến khi mô hình sinh ra token kết thúc hoặc chạm giới hạn độ dài.

Điều thú vị là để đoán tốt token tiếp theo trên hàng loạt loại văn bản, mô hình phải nắm được ngữ pháp, giọng điệu, cấu trúc lập luận và rất nhiều thông tin về thế giới có trong dữ liệu huấn luyện. Một bài luận mạch lạc xuất hiện vì mỗi token mới đều được chọn dựa trên toàn bộ phần đã viết trước đó, chứ không phải vì mô hình "nghĩ trước" toàn bộ dàn ý như con người.

## LLM học bằng cách nào

Có thể chia việc học thành hai giai đoạn lớn, và chi tiết cụ thể của từng nhà cung cấp thường không công khai đầy đủ:

- **Huấn luyện ban đầu (pre-training).** Mô hình đọc lượng văn bản rất lớn và liên tục luyện tập dự đoán token tiếp theo. Nó điều chỉnh các tham số bên trong để dự đoán ngày càng tốt. Sau giai đoạn này, mô hình biết nối chữ nhưng chưa hẳn biết trò chuyện.
- **Huấn luyện bổ sung để hữu ích và an toàn.** Mô hình được tinh chỉnh bằng các ví dụ hội thoại và phản hồi của con người hoặc quy trình khác, để trả lời theo yêu cầu, từ chối việc nguy hiểm và giữ giọng phù hợp.

Hãy nhớ rằng mô hình không tra cứu internet mỗi lần bạn hỏi, trừ khi sản phẩm có tính năng tìm kiếm hoặc kết nối công cụ. Kiến thức của nó bị "đóng băng" ở thời điểm huấn luyện.

## Những gì LLM làm tốt và làm kém

| LLM thường làm tốt | LLM thường làm kém hoặc cần kiểm tra |
| --- | --- |
| Viết, viết lại, dịch, tóm tắt văn bản | Con số, ngày tháng, trích dẫn chính xác |
| Giải thích khái niệm theo nhiều mức độ | Sự kiện quá mới hoặc rất ít người nhắc |
| Gợi ý ý tưởng, dàn bài, mã nguồn mẫu | Tính toán dài nếu không có công cụ hỗ trợ |
| Phân loại và trích xuất thông tin từ văn bản | Nhận biết khi nào chính nó đang sai |

Nguyên nhân gốc là LLM được tối ưu để tạo văn bản hợp lý, chứ không phải văn bản đúng sự thật. Khi thiếu kiến thức, nó vẫn có thể tạo ra câu nghe rất hợp lý. Hiện tượng này gọi là ảo giác, được bàn trong bài [AI bịa thông tin là gì](@guide:hallucination).

## Ngữ cảnh: bộ nhớ làm việc của mô hình

Mỗi lần trả lời, LLM chỉ "thấy" lượng văn bản nằm trong cửa sổ ngữ cảnh của nó, gồm cả lời nhắc của bạn, tin nhắn trước đó và tài liệu bạn đính kèm. Khi vượt giới hạn, các phần cũ bị cắt hoặc tóm tắt. Bạn có thể đọc chi tiết trong bài [cửa sổ ngữ cảnh](@guide:context). Đây cũng là lý do ở các hệ thống hỏi đáp tài liệu, người ta tìm trước đoạn liên quan rồi mới đưa vào ngữ cảnh, kỹ thuật được nhắc đến trong [tài liệu embeddings của OpenAI](https://developers.openai.com/api/docs/guides/embeddings).

## Đi sâu hơn: vòng lặp từng token và hệ quả thực tế

**Nhiệt độ làm gì, thấy bằng mắt.** Sau mỗi bước, mô hình cho mỗi token ứng viên một điểm (logit), rồi chuyển thành xác suất bằng hàm softmax. Temperature chia các điểm đó trước khi chuyển. Đoạn mã dưới (Python 3, chỉ thư viện chuẩn; các logit là số minh họa của chúng tôi, không phải của mô hình thật) cho thấy hiệu ứng:

```python
# temperature_demo.py - xem nhiệt độ (temperature) thay đổi xác suất chọn token
import math

# logit giả định cho 4 token ứng viên sau "Hôm nay trời" (số minh họa, không phải của mô hình thật)
logits = {"nắng": 3.0, "mưa": 2.0, "đẹp": 1.5, "lạnh": 0.5}

def softmax(logits, temperature):
    scaled = [v / temperature for v in logits.values()]
    m = max(scaled)                                  # trừ max để tránh tràn số
    exps = [math.exp(v - m) for v in scaled]
    total = sum(exps)
    return {tok: e / total for tok, e in zip(logits, exps)}

for t in (0.5, 1.0, 2.0):
    probs = softmax(logits, t)
    print(f"temperature={t}:", {k: round(v, 2) for k, v in probs.items()})
```

Kết quả chạy thử: ở 0.5 token "nắng" chiếm khoảng 84%, ở 2.0 chỉ còn khoảng 42% và các token khác có cơ hội cao hơn. Nhiệt độ thấp cho câu trả lời ổn định hơn, nhiệt độ cao đa dạng hơn nhưng dễ lạc đề. Đó là lý do cùng một prompt có thể cho kết quả khác nhau. Tên và khoảng giá trị tham số khác nhau giữa các nhà cung cấp, hãy xem tài liệu API của nhà cung cấp bạn dùng.

**Hệ quả về chi phí và độ trễ.** Vì mỗi token được sinh ra tuần tự và đưa lại vào mô hình, câu trả lời 300 token đòi hỏi 300 bước sinh, nên câu trả lời dài chậm hơn và thường tốn hơn câu ngắn. Phần chữ bạn gửi vào (prompt, tài liệu) cũng tính vào token. Nhiều dịch vụ tính phí theo token vào và token ra; con số cụ thể phải xem trang giá của nhà cung cấp. Muốn giảm tốn kém khi gửi lại một phần dài lặp đi lặp lại, xem bài [prompt caching](@guide:caching).

**Khi nào KHÔNG nên dùng LLM:**

| Việc | Công cụ phù hợp hơn |
| --- | --- |
| Tính toán chính xác, tổng hợp số liệu | Bảng tính hoặc mã, LLM chỉ giúp viết công thức |
| Tra cứu sự kiện mới, giá hôm nay | Nguồn gốc hoặc tính năng tìm kiếm có dẫn nguồn |
| Quy tắc cố định, cần kết quả giống hệt mỗi lần | Mã thông thường, if-else |
| Cần chứng minh kết quả đúng | Kiểm thử hoặc người chuyên môn |

**Hiểu lầm hay gặp:** "LLM tra cứu cơ sở dữ liệu rồi trả lời" (thường là không, trừ khi sản phẩm có công cụ tìm kiếm); "hỏi lại cùng câu thì sẽ ra cùng đáp án" (không nhất thiết); "nó đã nói chắc chắn nghĩa là đúng" (giọng tự tin không phải bằng chứng).

**Khi mô tả "chỉ đoán token tiếp theo" không đủ:** đó là mô tả cho cơ chế sinh văn bản. Sản phẩm thực tế còn có huấn luyện bổ sung, công cụ bên ngoài, tìm kiếm và đôi khi các bước suy luận ẩn, nên hành vi của một sản phẩm chat không chỉ do vòng lặp này quyết định.

## Cách dùng LLM thông minh trong thực tế

Khi hiểu cơ chế, bạn có vài thói quen đơn giản:

- **Cho ngữ cảnh rõ ràng.** Mô hình đoán tốt hơn khi có thông tin cụ thể, vì vậy hãy nêu mục đích, người đọc và định dạng mong muốn. Xem [hướng dẫn viết prompt](@guide:prompt-engineering-guide).
- **Cho phép nó nói không biết.** [Tài liệu của Anthropic về giảm ảo giác](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) khuyên cho phép mô hình nói "không biết" khi thiếu thông tin.
- **Kiểm chứng thông tin quan trọng.** Đừng dùng LLM như bách khoa toàn thư mà không đối chiếu nguồn.
- **Đừng nhập dữ liệu nhạy cảm** khi chưa hiểu chính sách của nhà cung cấp.
- **Thử nhiều công cụ.** Các mô hình khác nhau mạnh ở những việc khác nhau và thay đổi theo thời gian. Xem [các công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) để bắt đầu.

Muốn nắm chắc phần nền tảng này, hãy tải [cheat sheet token miễn phí](@res:tokens) để có sẵn bản tóm tắt một trang bên cạnh khi làm việc với AI.

## Tóm tắt nhanh

- LLM là mô hình ngôn ngữ lớn, được huấn luyện để dự đoán token tiếp theo dựa trên văn bản trước đó.
- Văn bản dài, mạch lạc xuất hiện vì mô hình lặp lại việc đoán token và đưa kết quả trở lại làm đầu vào.
- Mô hình làm việc với token, không phải chữ cái hay khái niệm theo cách con người nghĩ.
- LLM tối ưu cho văn bản hợp lý chứ không đảm bảo đúng, nên cần kiểm chứng.
- Ngữ cảnh là giới hạn về lượng thông tin mô hình thấy cùng lúc.

## Câu hỏi thường gặp

### LLM khác gì với ChatGPT?

LLM là loại mô hình nền tảng. ChatGPT là một sản phẩm chat do OpenAI làm, dùng các mô hình ngôn ngữ lớn của họ cùng giao diện, quy tắc an toàn và các tính năng bổ sung. Claude và Gemini cũng là sản phẩm xây dựng trên LLM của các hãng khác.

### LLM có thực sự hiểu điều nó viết không?

Đây là câu hỏi còn tranh luận. Điều chắc chắn là mô hình tạo văn bản dựa trên các mẫu thống kê học được, và có thể viết rất tốt nhưng vẫn sai sự thật. Vì vậy hãy xem kết quả như bản nháp cần kiểm tra.

### Vì sao LLM đôi khi bịa thông tin?

Vì nó được tối ưu để tạo ra token hợp lý tiếp theo, chứ không có cơ chế tự kiểm tra sự thật. Khi thiếu dữ liệu, nó vẫn có thể tạo ra câu nghe hợp lý nhưng sai. Cho nguồn tài liệu và yêu cầu dẫn nguồn giúp giảm vấn đề này.

### LLM có tự cập nhật kiến thức mới không?

Không tự động. Kiến thức nền của mô hình dừng ở thời điểm huấn luyện. Sản phẩm có thể bổ sung thông tin mới bằng cách tìm kiếm web hoặc đọc tài liệu bạn cung cấp, nhưng đó là tính năng của sản phẩm chứ không phải mô hình tự học.

### Cần biết toán hay lập trình để dùng LLM không?

Không. Bạn chỉ cần biết nêu yêu cầu rõ ràng bằng ngôn ngữ thường ngày. Hiểu cơ chế cơ bản như bài này sẽ giúp bạn dùng hiệu quả và biết khi nào cần kiểm tra lại.
