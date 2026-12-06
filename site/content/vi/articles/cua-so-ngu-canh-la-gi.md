---
id: context
title: Cửa sổ ngữ cảnh: vì sao AI quên và cách sửa
description: Cửa sổ ngữ cảnh là gì, điều gì lấp đầy nó, vì sao chat dài kém dần và cách quản lý khi dùng ChatGPT, Claude hay Gemini, kèm ví dụ tính ngân sách.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Công thức tính ngân sách ngữ cảnh, mẫu prompt cho tài liệu dài, bài tự kiểm tra vị trí và danh sách lỗi thường gặp, tất cả gắn với tài liệu gốc.
verified: 2026-12-02
format: troubleshooting
opening: mistake
---

Sai lầm phổ biến nhất khi chat AI dài là đổ lỗi cho mô hình. "Nó quên điều tôi dặn" nghe như mô hình cẩu thả, nên người ta nhắc lại, gắt hơn. Trong phần lớn trường hợp, mô hình không quên gì cả. Đoạn chữ đó chưa bao giờ nằm trên bàn của nó, hoặc bị chôn sâu đến mức gần như không được để ý tới. Cái bàn đó là **cửa sổ ngữ cảnh** (context window): lượng văn bản tối đa, đo bằng [token](@guide:tokens), mà mô hình xem xét cùng lúc. Mô hình không nhớ bạn giữa các lượt. Mỗi câu trả lời được viết từ phần văn bản được gửi lại làm đầu vào, và cửa sổ là giới hạn kích thước của đầu vào đó cộng với câu trả lời sắp viết.

Trang này sắp xếp theo triệu chứng. Hãy tìm triệu chứng của bạn, đọc các nguyên nhân có thể (thường gặp nhất trước), chạy phép kiểm tra nhanh rồi áp dụng cách sửa.

## Mục lục triệu chứng

| Bạn thấy gì | Nguyên nhân thường gặp nhất | Đến mục |
| --- | --- | --- |
| Nó quên chỉ dẫn đầu tiên của tôi | Tin cũ bị bỏ hoặc bị chôn | Triệu chứng 1 |
| Câu trả lời mơ hồ dần khi chat dài ra | Sự chú ý bị loãng vì cửa sổ bừa bộn | Triệu chứng 2 |
| Báo "quá dài" hoặc lỗi 400 | Đầu vào cộng câu trả lời vượt cửa sổ | Triệu chứng 3 |
| Nó bỏ sót dữ kiện tôi đã dán | Dữ kiện nằm giữa một đầu vào rất dài | Triệu chứng 4 |
| Chat chậm và đắt | Mọi thứ bị gửi lại ở mỗi lượt | Triệu chứng 5 |

## Triệu chứng 1: "Nó quên điều tôi dặn lúc đầu"

**Nguyên nhân có thể, thường gặp nhất trước**

1. Ứng dụng âm thầm bỏ các tin nhắn cũ nhất khi cửa sổ đầy. Sản phẩm xử lý cửa sổ đầy theo ba cách: từ chối, bỏ tin cũ, hoặc tóm tắt phần cũ và giữ bản tóm tắt.
2. Chỉ dẫn vẫn còn đó nhưng bị chôn dưới nhiều tin nhắn sau.
3. Tính năng "memory" chèn thêm văn bản khác, tranh chỗ với chỉ dẫn. Memory lưu một số dữ kiện chọn lọc rồi chèn lại vào các cuộc chat sau, nên mỗi lần lại chiếm chỗ trong cửa sổ.

**Cách xác nhận:** Hỏi: "Trích nguyên văn chỉ dẫn đầu tiên của tôi." Nếu nó không trích được, văn bản đã mất (nguyên nhân 1). Nếu trích được nhưng vẫn làm ngơ, nhiều khả năng là nguyên nhân 2.

**Cách sửa:** Nhắc lại quy tắc chính trong một tin gần đây, giữ quy tắc ngắn, và đặt quy tắc thường trực vào system prompt nếu sản phẩm cho phép (xem [system prompt](@guide:system-prompts)). Với dự án dài, hãy mở chat mới kèm bản tóm tắt: "Tóm tắt các quyết định, câu hỏi còn mở và ràng buộc của chúng ta trong dưới 200 từ." Đây là cách nén ngữ cảnh thủ công và dùng được ở mọi ứng dụng.

## Triệu chứng 2: "Càng chat dài, câu trả lời càng tệ"

**Nguyên nhân có thể, thường gặp nhất trước**

1. Sự bừa bộn. Văn bản cũ, ít liên quan vẫn nằm đó, tranh sự chú ý với câu hỏi hiện tại. Tài liệu Anthropic gọi đây là "context rot": số token càng tăng, độ chính xác và khả năng nhớ lại càng giảm. Xem thêm [bài về context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
2. Mâu thuẫn giữa chỉ dẫn đầu và chỉ dẫn sau.
3. Kết quả công cụ hoặc kết quả tìm kiếm lớn bị dán vào chat và không bao giờ được dọn đi.

**Cách xác nhận:** Dán câu hỏi mới nhất vào một chat hoàn toàn mới, chỉ kèm những dữ kiện nó cần. Nếu câu trả lời tốt hơn rõ rệt, bừa bộn chính là vấn đề.

**Cách sửa:** Việc mới thì mở chat mới, chỉ mang theo một bản tóm tắt ngắn. Đừng lấp đầy cửa sổ chỉ vì còn chỗ: cửa sổ lớn cho phép đưa vào nhiều hơn, nhưng mỗi lượt có thể chậm và đắt hơn.

## Triệu chứng 3: "Tin nhắn quá dài" hoặc lỗi API 400

**Nguyên nhân có thể, thường gặp nhất trước**

1. Chỉ riêng đầu vào đã vượt cửa sổ.
2. Đầu vào vừa, nhưng đầu vào cộng chỗ chừa cho câu trả lời thì không.
3. Đầu vào ẩn mà bạn chưa đếm: system prompt, định nghĩa công cụ, tài liệu truy xuất, hình ảnh, token suy luận.

**Cách xác nhận:** Hãy đếm bằng công cụ của nhà cung cấp thay vì đoán. Để hình dung, theo [bài trợ giúp của OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) 100 token xấp xỉ 75 từ tiếng Anh, nên 100.000 token cỡ 75.000 từ. Kích thước khác nhau theo mô hình và gói: [tài liệu về cửa sổ ngữ cảnh của Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) nêu tới 1 triệu token ở một số mô hình và 200.000 ở các mô hình khác. Hãy kiểm tra đúng mô hình bạn dùng.

**Cách sửa:** Gửi đúng phần liên quan, không gửi cả tệp: chỉ chương 3 quan trọng thì dán chương 3, hoặc chia sẻ hàm cần sửa cùng phần phụ thuộc trực tiếp thay vì cả kho mã. Với bộ tài liệu lớn, [truy xuất (RAG)](@guide:rag) tự tìm đoạn liên quan. Nếu chính độ dài câu trả lời bạn yêu cầu làm tràn cửa sổ, hãy giảm nó xuống.

## Triệu chứng 4: "Nó bỏ qua dữ kiện tôi đã dán"

**Nguyên nhân có thể, thường gặp nhất trước**

1. Vị trí. Nghiên cứu ["Lost in the Middle" (Liu và cộng sự)](https://arxiv.org/abs/2307.03172) cho thấy mô hình dùng thông tin kém tin cậy hơn khi thông tin nằm ở giữa một đầu vào dài, so với khi nằm ở đầu hoặc cuối.
2. Câu hỏi nằm xa tài liệu mà nó nhắc tới.
3. Dữ kiện mơ hồ hoặc diễn đạt khác với câu hỏi.

**Cách xác nhận:** Chạy bài tự kiểm tra vị trí ở mục "Đi sâu hơn" bên dưới. Bài này mất khoảng 10 phút và cho bạn bằng chứng trên chính mô hình mình dùng.

**Cách sửa:** Đặt tài liệu dài lên trước và câu hỏi ở cuối, nhắc lại câu hỏi ở cuối, và yêu cầu mô hình trích đoạn nó dựa vào. Mẫu prompt nằm ở phần dưới.

## Triệu chứng 5: "Chat chậm và đắt"

**Nguyên nhân có thể, thường gặp nhất trước**

1. Cả cuộc trò chuyện bị gửi lại ở mỗi lượt, nên chi phí và độ trễ tăng theo độ dài chat.
2. Kết quả công cụ lớn bị gửi lại ở mỗi vòng lặp của agent (xem [bài về agent](@guide:agents)).
3. Một phần mở đầu dài, không đổi, bị tính lại mỗi lần.

**Cách xác nhận:** Xem số liệu usage mà API trả về hoặc ứng dụng hiển thị. Nếu token đầu vào tăng sau mỗi lượt, đó là nguyên nhân 1.

**Cách sửa:** Tóm tắt lịch sử, cắt bớt kết quả công cụ, và tái sử dụng phần ổn định bằng [prompt caching](@guide:caching) ở nhà cung cấp có hỗ trợ. Caching thay đổi số tiền bạn trả, chứ không thay đổi việc văn bản có được tính vào cửa sổ hay không. Nếu bạn làm việc qua API, Anthropic còn có [compaction phía máy chủ](https://platform.claude.com/docs/en/build-with-claude/compaction) (bản beta theo tài liệu hiện hành) và [context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) để xóa bớt kết quả công cụ cũ.

## Đi sâu hơn

**Công thức ngân sách.** Đầu vào dùng được = cửa sổ - chỗ chừa cho đầu ra - system prompt - định nghĩa công cụ. Mọi thứ trong yêu cầu đều tính, kể cả kết quả công cụ, hình ảnh và, ở nhiều mô hình, token suy luận. Ví dụ với số giả định: cửa sổ 200.000, chừa 8.000 cho câu trả lời, system prompt 2.000, công cụ 3.000 thì còn khoảng 187.000 cho tài liệu và lịch sử. Hãy đếm bằng [bộ đếm token](@guide:tokens) đúng với mô hình của bạn.

**Hành vi khi tràn (API Anthropic, theo tài liệu của họ).** Nếu riêng đầu vào đã vượt cửa sổ, API trả lỗi 400. Ở các mô hình mới hơn, đầu vào cộng `max_tokens` có thể vượt cửa sổ, khi đó mô hình dừng tạo câu trả lời với một `stop_reason` riêng. Nhà cung cấp khác có thể xử lý khác, hãy tự thử.

**Mẫu cho tài liệu dài.** Đặt tài liệu lên trước, câu hỏi ở cuối:

```
<documents>
  <document><source>[tên tệp]</source><document_content>[văn bản]</document_content></document>
</documents>
<instructions>[quy tắc, định dạng đầu ra, "trích đoạn bạn dựa vào"]</instructions>
<question>[câu hỏi của bạn, nhắc lại ở cuối]</question>
```

[Hướng dẫn prompting của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) khuyên thứ tự này cho đầu vào từ 20.000 token trở lên và cho biết đặt câu hỏi ở cuối có thể cải thiện chất lượng trong các thử nghiệm của họ. Hãy coi đó là gợi ý để tự kiểm chứng trên tác vụ của bạn.

**Tự kiểm tra vị trí (10 phút).** Chọn một tài liệu dài và một dữ kiện bạn biết. Hỏi cùng một câu với dữ kiện ở gần đầu, giữa và cuối. Chạy mỗi vị trí ba lần và ghi số lần trả lời đúng.

| Vị trí dữ kiện | Lần 1 | Lần 2 | Lần 3 |
| --- | --- | --- | --- |
| Đầu | | | |
| Giữa | | | |
| Cuối | | | |

Đây là bằng chứng của riêng bạn cho mô hình của bạn. Bài này không công bố benchmark nào.

**Lỗi thường gặp:**

- Chat bị cắt âm thầm nên quy tắc biến mất.
- Gửi lại kết quả công cụ khổng lồ ở mỗi vòng lặp của agent.
- Tính năng memory chèn thêm văn bản ẩn.

**Khi nào lời khuyên này không áp dụng:** với chat ngắn và tệp nhỏ, những điều trên không đáng bận tâm. Nếu nhiệm vụ thật sự cần đọc toàn bộ văn bản (như đối chiếu hợp đồng từ đầu đến cuối), cắt bớt sẽ làm mất ý: hãy chọn mô hình có cửa sổ lớn và kiểm tra kết quả. Nếu nhà cung cấp có sẵn việc tóm tắt lượt cũ ở phía máy chủ, hãy xem nó hoạt động ra sao trước khi tự xây. Với phiên lập trình, cách tệp dự án và phiên làm việc chiếm cửa sổ được giải thích trong [hướng dẫn Claude Code](@guide:claude-code). Cách viết chỉ dẫn gọn có trong [bài về prompt](@guide:prompts).

## Những điều cần nhớ

- Cửa sổ ngữ cảnh là số token tối đa mô hình xử lý cùng lúc, gồm cả đầu vào và đầu ra.
- Chỉ dẫn, lịch sử, tệp, kết quả công cụ và câu trả lời cùng chia sẻ không gian đó.
- Chat dài có thể kém đi trước khi chạm giới hạn, nên hãy giữ chúng tập trung.
- Bản tóm tắt, chat mới, trích đoạn có chọn lọc và caching là những cách sửa chính.
- Kích thước cửa sổ thay đổi thường xuyên. Hãy xem tài liệu của đúng mô hình bạn dùng.

[Checklist về cửa sổ ngữ cảnh](@res:context) miễn phí bên dưới cho bạn một quy trình ngắn để chạy trước khi dán một tài liệu lớn hoặc tiếp tục một cuộc chat dài.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu và cộng sự: Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [Anthropic Engineering: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## Câu hỏi thường gặp

### Cửa sổ ngữ cảnh có phải là bộ nhớ của mô hình không?

Gần như vậy, nó là bộ nhớ làm việc ngắn hạn của mô hình cho câu trả lời hiện tại. Nó không phải nơi lưu trữ dài hạn. Tính năng bộ nhớ ở một số ứng dụng là một lớp riêng, chèn lại các thông tin đã lưu vào cửa sổ.

### Cửa sổ ngữ cảnh lớn hơn có luôn cho câu trả lời tốt hơn không?

Không. Cửa sổ lớn cho phép đưa vào nhiều tài liệu hơn, nhưng đầu vào rất dài có thể chậm hơn, đắt hơn và đôi khi kém tin cậy hơn trong việc dùng các chi tiết nằm ở giữa. Ngữ cảnh gọn và tập trung thường cho kết quả tốt hơn.

### Vì sao AI quên chỉ dẫn đầu tiên của tôi?

Hoặc cuộc trò chuyện đã vượt cửa sổ và các tin nhắn cũ nhất bị bỏ đi, hoặc chỉ dẫn bị chìm giữa nhiều tin nhắn sau đó. Hãy nhắc lại các quy tắc chính và giữ chat ngắn.

### Làm sao biết tôi đã dùng bao nhiêu cửa sổ?

Một số ứng dụng và API hiển thị mức sử dụng. Nếu không, hãy ước lượng bằng quy tắc khoảng bốn ký tự một token hoặc dùng công cụ đếm token của nhà cung cấp.

### Tôi có thể làm cửa sổ lớn hơn không?

Không tự làm được. Đó là thuộc tính của mô hình và đôi khi của gói dịch vụ. Bạn chỉ có thể dùng nó hiệu quả hơn hoặc chọn mô hình có cửa sổ lớn hơn.
