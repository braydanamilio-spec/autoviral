---
id: tokens
title: Token AI là gì? Sáu lầm tưởng, thực tế và cách đếm
description: Token AI là gì, cách ước lượng (khoảng 4 ký tự hoặc 0,75 từ) và sáu lầm tưởng khiến cuộc chat tốn kém hơn, kèm ví dụ đếm cụ thể.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: token | cửa sổ ngữ cảnh | chi phí | prompt caching | cách đếm
value: Sáu lầm tưởng phổ biến về token, mỗi cái kèm một phép đếm bạn tự lặp lại được, cùng checklist tiết kiệm mười điểm.
image: /img/resources/cheat-sheet-token.svg
image_alt: Biểu đồ cột token đầu vào tăng từ 3.050 lên 3.750 qua ba lượt của một cuộc chat, kèm quy tắc ước lượng token tiếng Anh.
---

Một người bạn dán bản báo cáo ba trang vào khung chat rồi hỏi ba câu ngắn. Cô nghĩ mình chỉ tốn vài trăm token. Nhưng với nhiều ứng dụng chat, cô đã gửi khoảng 10.200 token đầu vào, vì lượt nào cũng gửi kèm bản báo cáo thêm một lần. Các con số dưới đây là ví dụ với giả định nêu rõ, không phải số đo của một sản phẩm cụ thể.

![Token đầu vào tăng dần theo từng lượt chat|Ví dụ: báo cáo 3.000 token và ba câu hỏi ngắn. Minh họa, không phải số đo thực tế.](/img/resources/cheat-sheet-token.svg)

Trang này đi qua sáu lầm tưởng về token. Với mỗi lầm tưởng, bạn có thực tế, một phép đếm tự làm lại được và cách tự kiểm tra. Checklist để in nằm ở cuối trang.

## Trước hết, token là gì

Token là một mẩu văn bản mà mô hình đọc hoặc viết ra. Nó có thể là nguyên một từ, một phần của từ, một dấu câu hoặc một đoạn mã. Một chương trình gọi là tokenizer cắt văn bản của bạn thành các mẩu này trước khi mô hình nhìn thấy. Xem [hướng dẫn LLM dễ hiểu](@guide:llm-explained) để biết bước này nằm ở đâu trong cả quá trình.

Với văn bản tiếng Anh thông thường, quy tắc gần đúng sau đủ dùng để lên kế hoạch:

| Mục | Số token xấp xỉ |
| --- | --- |
| 1 token | khoảng 4 ký tự hoặc 0,75 từ |
| 100 từ | 130 đến 140 |
| 1 trang (500 từ) | 650 đến 700 |
| 1.000 từ | 1.300 đến 1.400 |

Đây chỉ là số ước lượng. Số chính xác tùy vào mô hình, vì mỗi dòng mô hình có tokenizer riêng.

## Lầm tưởng 1: "Một token là một từ"

**Thực tế:** Một token thường nhỏ hơn hoặc lớn hơn một từ. Từ ngắn, thông dụng thường là một token. Từ dài hoặc hiếm bị tách thành nhiều mảnh. Số, emoji và mã nguồn thường bị tách ra rất vụn.

**Cách đếm:** Lấy 1.000 từ tiếng Anh. Với 0,75 từ mỗi token, ta chia: 1.000 / 0,75 = khoảng 1.333 token, khớp với bảng trên.

**Cách kiểm tra:** Dán văn bản của bạn vào công cụ đếm token của nhà cung cấp. Anthropic có tài liệu về [đếm token](https://docs.anthropic.com/en/docs/build-with-claude/token-counting), và OpenAI có [trang tokenizer](https://platform.openai.com/tokenizer) cho các mô hình của họ.

## Lầm tưởng 2: "Chỉ phần tôi gõ mới được tính"

**Thực tế:** Cả hai chiều đều được tính: token đầu vào (phần bạn gửi) và token đầu ra (phần mô hình viết). Nhà cung cấp thường định giá riêng cho hai loại. Hãy xem trang giá hiện hành của nhà cung cấp để biết mức giá thật.

**Cách đếm:** Bạn gửi một bản yêu cầu 500 từ (khoảng 675 token) và nhận về câu trả lời 800 từ (khoảng 1.075 token). Lượt đó dùng tổng cộng khoảng 1.750 token, và hơn một nửa là phần trả lời.

**Cách kiểm tra:** Hầu hết API trả về trường usage, cho biết số token vào và ra của mỗi lời gọi. Trong ứng dụng chat, hãy tìm chỉ báo mức dùng hoặc mức ngữ cảnh nếu có.

## Lầm tưởng 3: "Mỗi tin nhắn mới bắt đầu từ số không"

**Thực tế:** Mô hình không có trí nhớ giữa các lời gọi. Để cuộc trò chuyện tiếp diễn, ứng dụng gửi lại các tin nhắn trước đó. Vì vậy, lượt sau thường lớn hơn lượt trước.

**Ví dụ đếm (theo giả định của chúng tôi):** Một báo cáo 3.000 token. Mỗi câu hỏi 50 token. Mỗi câu trả lời 300 token. Ứng dụng gửi lại toàn bộ ở mỗi lượt và không rút gọn lịch sử.

| Lượt | Phần được gửi | Token đầu vào | Đầu ra |
| --- | --- | --- | --- |
| 1 | báo cáo + câu hỏi | 3.050 | 300 |
| 2 | lượt 1 (đầu vào + trả lời) + câu hỏi mới | 3.400 | 300 |
| 3 | lượt 2 (đầu vào + trả lời) + câu hỏi mới | 3.750 | 300 |
| Tổng | | 10.200 | 900 |

Nếu bạn mở một chat mới chỉ với đúng phần cần thiết (giả sử 500 token), ba lượt sẽ rẻ hơn nhiều. Một số ứng dụng cắt bớt hoặc nén tin nhắn cũ, nên tổng thực tế của bạn có thể khác.

**Cách kiểm tra:** Gọi API hai lần rồi so số token đầu vào được báo về, hoặc xem thanh đo ngữ cảnh nếu ứng dụng có.

## Lầm tưởng 4: "Cửa sổ ngữ cảnh lớn nghĩa là nên lấp đầy nó"

**Thực tế:** Cửa sổ ngữ cảnh là mức tối đa mô hình xử lý được trong một cuộc trò chuyện, tính cả đầu vào lẫn đầu ra. Đó là giới hạn, không phải mục tiêu. Cửa sổ càng đầy thì càng tốn tiền và càng chậm, và đoạn quan trọng dễ bị chìm giữa phần còn lại. [Tài liệu về cửa sổ ngữ cảnh của Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) giải thích điều gì lấp đầy cửa sổ. [Hướng dẫn cửa sổ ngữ cảnh](@guide:context) của chúng tôi nói về mặt thực hành.

**Cách đếm:** Giả sử cửa sổ của bạn là 200.000 token. Một cuốn sách 600 trang, mỗi trang khoảng 650 token, sẽ vào khoảng 390.000 token, tức là không vừa. Một chương 10 trang (khoảng 6.500 token) thì vừa thoải mái và thường cho câu trả lời sắc hơn.

**Cách kiểm tra:** Hỏi một câu có đáp án nằm ở giữa một đoạn dán dài và xem mô hình có tìm ra không. Rồi hỏi lại, lần này chỉ dán phần liên quan.

## Lầm tưởng 5: "Ngôn ngữ khác và mã nguồn tốn như nhau"

**Thực tế:** Quy tắc 4 ký tự chỉ dành cho văn xuôi tiếng Anh. Nhiều ngôn ngữ khác, mã nguồn, JSON và bảng thường cần nhiều token hơn để diễn đạt cùng một ý. Mức chênh lệch tùy vào tokenizer, nên chúng tôi không đưa ra hệ số cố định.

**Cách đếm:** Đừng đoán. Lấy cùng một đoạn văn ở hai ngôn ngữ, đưa cả hai qua công cụ đếm rồi so tổng.

**Cách kiểm tra:** Luôn đếm trên dữ liệu thật của bạn khi khối lượng lớn hoặc việc lặp lại nhiều lần.

## Lầm tưởng 6: "Suy luận và công cụ là miễn phí"

**Thực tế:** Một số mô hình tiêu token cho phần suy luận nội bộ trước khi đưa ra câu trả lời hiển thị. Các lời gọi công cụ và kết quả của chúng cũng đi vào ngữ cảnh. Hãy xem tài liệu của nhà cung cấp để biết các phần này được đếm và tính phí ra sao với mô hình bạn dùng.

**Cách đếm:** Một agent gọi công cụ tìm kiếm năm lần, mỗi kết quả khoảng 800 token, sẽ cộng thêm khoảng 4.000 token trước khi viết ra chữ nào. Xem [hướng dẫn về AI agent](@guide:agents) để biết vòng lặp phình ra thế nào.

**Cách kiểm tra:** Đọc các trường usage sau một lần chạy có dùng công cụ, đừng chỉ nhìn văn bản hiển thị.

## Lỗi thường gặp

- Chỉ ước lượng dựa trên câu trả lời nhìn thấy mà quên phần lịch sử được gửi lại.
- Dán cả tài liệu trong khi chỉ cần một đoạn.
- Để một cuộc chat mở nhiều ngày cho đủ thứ chủ đề không liên quan.
- Tin vào quy tắc 4 ký tự cho mã, bảng hoặc văn bản không phải tiếng Anh.
- Cắt token quá tay đến mức prompt mất phần ngữ cảnh mà mô hình cần. Ít token hơn chưa chắc đã tốt hơn; mục tiêu là ít token hơn nhưng đúng token cần thiết.

## Đi sâu hơn

**Mỗi tokenizer một khác.** Cùng một văn bản cho ra số đếm khác nhau ở các mô hình khác nhau, nên ngân sách tính theo tokenizer này có thể lệch khi sang tokenizer khác. Hãy đếm bằng tokenizer của chính mô hình bạn sẽ gọi.

**Cache làm thay đổi giá của phần đầu vào lặp lại.** Nếu bạn gửi cùng một bộ chỉ dẫn hoặc tài liệu dài ở mọi lời gọi, [prompt caching](@guide:caching) có thể giảm chi phí cho phần lặp đó. Mức hỗ trợ, kích thước tối thiểu và thời hạn khác nhau tùy nhà cung cấp, nên hãy đọc tài liệu hiện hành. Xem [tài liệu prompt caching của Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Truy xuất thay vì dán.** Nếu nguồn lớn, [truy xuất (RAG)](@guide:rag) chỉ gửi các đoạn liên quan cho từng câu hỏi.

**Chọn mô hình.** Mô hình nhỏ hơn thường đủ cho tác vụ đơn giản. [Hướng dẫn chọn mô hình](@guide:choosing-an-ai-model) có phương pháp quyết định.

**Khi nào lời khuyên này không áp dụng.** Nếu bạn dùng gói chat trọn gói và không bao giờ gọi API, có thể bạn không trả tiền theo token. Dù vậy, giới hạn ngữ cảnh và tốc độ vẫn còn đó.

## Câu hỏi thường gặp

### 1.000 từ là bao nhiêu token?

Với văn xuôi tiếng Anh, khoảng 1.300 đến 1.400. Hãy coi đây là ước lượng và đếm bằng công cụ của nhà cung cấp khi cần chính xác.

### Tôi có trả tiền cho token mà tôi không thấy không?

Có thể. Lịch sử được gửi lại, system prompt, kết quả công cụ và phần suy luận đều có thể được tính. Hãy xem các trường usage mà nhà cung cấp trả về.

### Prompt ngắn hơn có luôn cho câu trả lời tốt hơn không?

Không. Hãy cắt phần lặp lại và phần không liên quan, nhưng giữ những dữ kiện mà mô hình không tự biết được. [Hướng dẫn thói quen viết prompt](@guide:prompts) cho thấy nên giữ gì.

### Vì sao cuộc chat dài của tôi tệ dần?

Ngữ cảnh dần đầy nội dung cũ, và các dữ kiện chính có thể bị chìm mất. Hãy tóm tắt cuộc trò chuyện rồi mở chat mới kèm bản tóm tắt đó.

### Token có giống nhau ở mọi mô hình không?

Không. Mỗi dòng mô hình có tokenizer và cách đếm riêng.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Anthropic: đếm token](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: cửa sổ ngữ cảnh](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: công cụ tokenizer](https://platform.openai.com/tokenizer)

## Bài liên quan

- [Token là gì? Bài đầy đủ](@guide:tokens)
- [Cửa sổ ngữ cảnh giải thích](@guide:context)
- [Prompt caching giải thích](@guide:caching)
- [Phân tích prompt: từ yếu đến mạnh](@res:prompts)
- [RAG cho người mới](@guide:rag)

## Checklist để in {#print}

### Token là gì

- [ ] Token là một mẩu văn bản: một từ, một phần của từ, một dấu câu hoặc một đoạn mã.
- [ ] Cả token đầu vào (phần tôi gửi) và token đầu ra (phần mô hình viết) đều được tính.
- [ ] Cửa sổ ngữ cảnh = số token tối đa trong một cuộc trò chuyện, gồm cả đầu vào và đầu ra.

### Quy tắc kinh nghiệm (văn bản tiếng Anh)

- [ ] 1 token khoảng 4 ký tự hoặc 0,75 từ.
- [ ] 100 từ là 130 đến 140 token; 1 trang (500 từ) là 650 đến 700; 1.000 từ là 1.300 đến 1.400.
- [ ] Ngôn ngữ khác, mã nguồn và dữ liệu có nhiều định dạng thường cần nhiều token hơn; tôi dùng công cụ đếm token của nhà cung cấp để có số chính xác.

### Tiết kiệm

- [ ] Tôi mở chat mới khi đổi chủ đề.
- [ ] Tôi yêu cầu định dạng và độ dài đầu ra cụ thể.
- [ ] Tôi chỉ dán phần liên quan của tài liệu.
- [ ] Tôi đã bỏ chữ ký, phần đầu trang lặp lại và các đoạn văn mẫu thừa.
- [ ] Tôi thay các lời giải thích dài bằng danh sách gạch đầu dòng ngắn.
- [ ] Tôi tái sử dụng chỉ dẫn cố định bằng prompt caching khi nhà cung cấp hỗ trợ.
- [ ] Tôi dùng mô hình nhỏ hơn cho tác vụ đơn giản.
- [ ] Tôi đã kiểm tra số token thực tế với những việc quan trọng hoặc tốn kém.
- [ ] Tôi biết rằng suy luận và kết quả từ công cụ có thể thêm token.
- [ ] Tôi nhờ mô hình tóm tắt các cuộc trò chuyện dài trước khi tiếp tục.

### Hãy nhớ

- [ ] Ít token hơn nhưng đúng chỗ: một prompt tập trung thường tốn ít hơn và cho câu trả lời tốt hơn.
