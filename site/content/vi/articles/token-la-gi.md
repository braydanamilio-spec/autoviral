---
id: tokens
title: Token trong AI: 6 hiểu lầm khiến bạn tốn tiền
description: Token là đơn vị mà mô hình AI dùng để đọc, viết và tính phí. Tìm hiểu cách hoạt động, cách ước lượng và cách tiêu tốn ít token hơn.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Đoạn mã đếm token đã chạy kiểm chứng, phép tính chi phí mẫu cho cuộc chat ngày càng dài, và danh sách lỗi thường gặp kèm link đến nguồn gốc.
verified: 2026-12-04
code_test: run
updated: 2026-12-04
sources: OpenAI: What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them;;OpenAI tiktoken|https://github.com/openai/tiktoken;;Anthropic: Token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Google Gemini API: Tokens|https://aistudio.google.com/docs/tokens
format: myth-fact
opening: generic-you-situation
---

Bạn dán một báo cáo dài vào ứng dụng chat, nhờ tóm tắt, nhận về vài dòng ngắn gọn và nghĩ rằng việc này chắc rẻ thôi. Rồi bạn gặp một cảnh báo giới hạn sử dụng, một hóa đơn API cao hơn dự tính, hoặc dòng lỗi "maximum context length exceeded". Không có gì hỏng cả. Bạn đếm bằng từ, còn mô hình đếm bằng **token**.

Token là một mẩu văn bản nhỏ mà mô hình đọc và viết, do một chương trình gọi là tokenizer cắt ra (xem thêm [bài giải thích LLM bằng tiếng thường](@guide:llm-explained) để biết nó nằm ở đâu trong bức tranh chung). Dưới đây là sáu niềm tin phổ biến đáng kiểm tra. Mỗi mục có phần "thực tế" và chỗ để bạn tự kiểm chứng.

## Sáu hiểu lầm về token

### Hiểu lầm 1: "Một token là một từ"

**Thực tế:** Từ ngắn, thông dụng thường là một token, nhưng từ dài, tên riêng, con số và dấu câu có thể chiếm vài token. Quy tắc kinh nghiệm của OpenAI cho tiếng Anh thông thường: mỗi token khoảng bốn ký tự, tức chừng ba phần tư một từ.

**Bằng chứng:** Bài [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) nêu quy tắc này và nói rõ số đếm có thể khác. Các con số dưới đây do chúng tôi suy ra từ quy tắc đó, không phải số đo thực tế; chỉ để tham khảo:

| Văn bản (tiếng Anh) | Số token ước lượng |
| --- | --- |
| Một đoạn khoảng 100 từ | 130 đến 140 |
| Một trang khoảng 500 từ | 650 đến 700 |
| Một bài 5.000 từ | 6.500 đến 7.000 |

### Hiểu lầm 2: "Token chỉ là phần tôi gõ"

**Thực tế:** Số đếm gồm system prompt, các tin nhắn trước đó, tệp đính kèm, kết quả công cụ và cả câu trả lời của mô hình. Hầu hết API tính phí đầu vào và đầu ra riêng, và giá mỗi token đầu ra thường cao hơn.

**Bằng chứng:** [Tài liệu về cửa sổ ngữ cảnh của Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) liệt kê những thứ chiếm chỗ trong cửa sổ, còn trang bảng giá của các nhà cung cấp cho thấy giá đầu vào và đầu ra được tính riêng. Đó cũng là lý do [cửa sổ ngữ cảnh](@guide:context) đầy nhanh hơn bạn nghĩ.

### Hiểu lầm 3: "Câu trả lời ngắn thì hóa đơn nhỏ"

**Thực tế:** Một số mô hình tiêu thêm token cho phần suy luận nội bộ trước khi trả lời, và các token suy luận (thinking) này có thể được tính vào đầu ra cũng như vào cửa sổ. Đằng sau một câu trả lời hai dòng có thể là rất nhiều token suy luận ẩn.

**Bằng chứng:** Trang tài liệu về cửa sổ ngữ cảnh của Anthropic ở trên mô tả cách token suy luận được tính vào cửa sổ. Quy tắc tính phí khác nhau theo nhà cung cấp và mô hình, nên hãy đọc ghi chú giá của đúng mô hình bạn dùng thay vì đoán.

### Hiểu lầm 4: "Nhà cung cấp nào đếm cũng như nhau"

**Thực tế:** Mỗi dòng mô hình có tokenizer và bộ từ vựng riêng, nên cùng một văn bản cho số đếm khác nhau. Ngay trong cùng một dòng, bộ từ vựng cũng có thể đổi qua các thế hệ mô hình.

**Bằng chứng:** [Tài liệu đếm token của Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) dành cho Claude, thư viện mã nguồn mở [tiktoken](https://github.com/openai/tiktoken) dành cho các bộ mã hóa của OpenAI, còn Google mô tả riêng [token của Gemini](https://aistudio.google.com/docs/tokens). Tài liệu của Anthropic cũng ghi rằng từ Claude Opus 4.7 trở đi, mô hình dùng tokenizer mới, cho ra nhiều hơn khoảng 30% token với cùng một văn bản, nên số ước tính cũ có thể sai sau khi nâng cấp mô hình.

### Hiểu lầm 5: "Tiếng Việt và mã nguồn tốn token ngang tiếng Anh"

**Thực tế:** Tokenizer được xây từ những kho văn bản lớn, nơi tiếng Anh thường chiếm đa số, nên tiếng Việt và nhiều ngôn ngữ khác thường bị cắt thành nhiều mảnh hơn. Mã nguồn và JSON định dạng đẹp cũng tốn thêm token vì thụt lề, dấu ngoặc, dấu nháy và tên biến dài. Không có hệ số nhân chung nào đáng tin.

**Bằng chứng:** Chúng tôi viết 5 cặp câu Anh và Việt cùng nghĩa rồi đếm bằng tiktoken 0.14.0 (ngày 2026-12-03). Tổng token:

| 5 câu cùng nghĩa | cl100k_base | o200k_base |
| --- | --- | --- |
| Tiếng Anh | 53 | 53 |
| Tiếng Việt (NFC, dạng thường gặp) | 111 (2,09 lần) | 77 (1,45 lần) |
| Tiếng Việt (NFD, dấu tách rời) | 227 (4,28 lần) | 191 (3,60 lần) |

5 cặp câu và đoạn mã chạy lại nằm trong [mã nguồn của site](https://github.com/braydanamilio-spec/autoviral/blob/main/scripts/measure_vi_tokens.py). Mẫu nhỏ và chỉ gồm hai bộ mã hóa của OpenAI, nên hãy xem đây là ví dụ, rồi đo chính văn bản của bạn (mục tiếp theo). Nếu số đếm của bạn cao bất thường, hãy thử chuẩn hóa về NFC bằng `unicodedata.normalize("NFC", text)`.

### Hiểu lầm 6: "Số đếm token là chính xác tuyệt đối"

**Thực tế:** Bộ đếm rất hữu ích nhưng không dự báo chính xác được hóa đơn. Anthropic mô tả số đếm của mình là ước lượng, và con số thực tế có thể lệch một chút.

**Bằng chứng:** Chính [trang hướng dẫn đếm token của Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) nói vậy. Hãy dùng bộ đếm để lập kế hoạch, còn số liệu thực tế thì lấy từ trường usage trả về kèm mỗi phản hồi.

## Tự kiểm chứng trong năm phút

Cài bằng `pip install tiktoken`, rồi chạy đoạn sau trên văn bản của bạn. Nó chỉ đếm cho bộ mã hóa của OpenAI.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # hoặc tiktoken.encoding_for_model("gpt-4o")
samples = {
    "en": "Where is the nearest train station?",
    "vi": "Ga tàu gần nhất ở đâu vậy bạn?",   # thay bằng văn bản của bạn
    "code": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "ký tự ->", len(enc.encode(text)), "token")
```

Cách đọc kết quả: so sánh số ký tự trên mỗi token giữa các mẫu. Nếu dòng tiếng Việt hoặc mã nguồn cho ít ký tự trên mỗi token hơn dòng tiếng Anh, dữ liệu của bạn đã xác nhận hiểu lầm 5 với bộ mã hóa đó. Với Claude hoặc Gemini, hãy dùng endpoint đếm token của nhà cung cấp đã nêu ở trên. Hãy chạy trên prompt thật của bạn, đừng chỉ tin mẫu của chúng tôi.

## Một cuộc chat dài thật sự tốn bao nhiêu

Lấy một ví dụ có giả định rõ ràng. Bạn dán báo cáo 3.000 từ, khoảng 4.000 token theo quy tắc kinh nghiệm. Chỉ dẫn 50 từ của bạn khoảng 70 token, bản tóm tắt 200 từ khoảng 270 token. Lượt đầu gửi khoảng 4.070 token đầu vào và nhận khoảng 270 token đầu ra.

Hỏi thêm một câu trong cùng cuộc trò chuyện, nhiều ứng dụng sẽ gửi lại toàn bộ phần trao đổi trước, nên lượt sau đã bắt đầu với hơn 4.300 token trước khi bạn gõ chữ nào. Mở chat mới, hoặc làm việc từ một bản tóm tắt ngắn do bạn viết, sẽ tránh được phần lặp đó. Nếu lần nào cũng gửi cùng một đoạn chỉ dẫn dài, [prompt caching](@guide:caching) có thể giảm giá phần lặp lại. Yêu cầu gọn và cụ thể (xem [thói quen viết prompt](@guide:prompts)) giúp cả đầu vào lẫn đầu ra ngắn lại, còn [truy xuất (RAG)](@guide:rag) chỉ gửi những đoạn cần thiết thay vì cả báo cáo.

## Đi sâu hơn

**Cách đếm thực sự hoạt động.** Đa số tokenizer dùng một dạng byte pair encoding: chuỗi ký tự xuất hiện thường xuyên trở thành một mục trong bộ từ vựng, còn chuỗi hiếm thì bị tách nhỏ. Vì thế `water` có thể là một token còn một cái tên lạ thì vài token.

**Chi phí của một cuộc chat dài (giả định nêu rõ).** Giả sử chat bắt đầu bằng system prompt 1.000 token, mỗi lượt thêm 500 token (tin của bạn cộng câu trả lời), không dùng caching. Lượt thứ *n* gửi khoảng 1.000 + 500 x (n - 1) token đầu vào. Qua 10 lượt, bạn bị tính khoảng 32.500 token đầu vào, dù cuộc chat chỉ kết thúc ở khoảng 6.000 token. Chi phí là `(vào x giá_vào + ra x giá_ra) / 1.000.000`, dùng giá theo một triệu token trên trang giá của nhà cung cấp. Ví dụ với giá giả định 3 USD vào và 15 USD ra mỗi triệu token (không phải giá thật của ai), lượt đầu ở mục trên tốn khoảng 0,0163 USD.

**Lỗi thường gặp:**

- Ước lượng từ số từ cho tiếng Việt, tiếng Bồ Đào Nha, mã nguồn hay JSON.
- Quên đầu vào ẩn như định nghĩa công cụ, system prompt, tài liệu truy xuất, hình ảnh và PDF.
- Đặt giới hạn đầu ra quá thấp nên câu trả lời bị cắt giữa chừng.
- Dùng lại số ước tính cũ sau khi nhà cung cấp đổi tokenizer.

**Khi nào lời khuyên này không áp dụng:** nếu bạn chỉ dùng ứng dụng chat theo gói cố định và chưa bao giờ chạm giới hạn, đếm token chỉ tốn công. Quy tắc bốn ký tự cũng thiên về tiếng Anh; với ngôn ngữ khác, hãy tự đo.

## Những điều cần nhớ

- Token là một mẩu văn bản, xấp xỉ bốn ký tự tiếng Anh, không bao giờ chính xác là một từ.
- Cả đầu vào lẫn đầu ra đều được đếm, và thường đều bị tính phí.
- Ngôn ngữ, mã nguồn, định dạng và tokenizer của mô hình đều làm đổi số đếm, nên khi cần chính xác hãy dùng bộ đếm thật.
- Cuộc trò chuyện mới, prompt có trọng tâm và caching là những cách tiết kiệm dễ nhất.

Bạn muốn một bản nhắc nhở một trang? Hãy tải [cheat-sheet về token](@res:tokens) miễn phí bên dưới và để cạnh bàn phím.

*Cập nhật 2026-12-04: thêm số đo tiếng Việt, bỏ một con số ước lượng không có nguồn.*

## Nguồn

Kiểm tra lần cuối: 2026-12-04.

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken trên GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Câu hỏi thường gặp

### 1.000 từ tương đương bao nhiêu token?

Với tiếng Anh thông thường, khoảng 1.300 đến 1.400 token, theo quy tắc ba phần tư từ cho mỗi token. Tiếng Việt, các ngôn ngữ khác và mã nguồn có thể cho số token cao hơn, vì vậy hãy dùng công cụ đếm của nhà cung cấp để có con số chính xác.

### Dấu cách và dấu câu có được tính là token không?

Có, chúng là một phần của văn bản mà tokenizer xử lý. Dấu cách thường được gắn vào từ đứng sau, còn dấu câu thường là token riêng.

### Hình ảnh và tệp đính kèm có tốn token không?

Hầu hết mô hình hiện đại nhận được hình ảnh, PDF và các tệp khác, và chúng cũng được chuyển thành token. Lượng token phụ thuộc loại tệp, kích thước và quy định của nhà cung cấp, nên hãy xem tài liệu của mô hình bạn dùng.

### Vì sao cùng một văn bản lại cho số token khác nhau ở các công cụ khác nhau?

Mỗi dòng mô hình có tokenizer và bộ từ vựng riêng. Bộ từ vựng khác nhau cắt cùng một văn bản theo cách khác nhau, nên số đếm khác nhau.

### Tôi có xem được lượng token đã dùng trong ứng dụng chat không?

Một số ứng dụng hiển thị mức sử dụng hoặc cảnh báo khi cuộc trò chuyện quá dài. Nếu ứng dụng của bạn không có, hãy ước lượng bằng quy tắc bốn ký tự hoặc dán văn bản vào công cụ đếm token của nhà cung cấp.
