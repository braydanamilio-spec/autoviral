---
id: prompt-engineering-guide
title: Cách viết prompt: thí nghiệm năm bước tự chạy
description: Hướng dẫn cách viết prompt cho ChatGPT, Gemini, Claude: công thức năm phần, ví dụ trước và sau, mẹo lặp để có câu trả lời đúng ý ngay từ lần đầu.
date: 2026-12-03
publish_at: 2026-12-03T01:00
order: 101
category: prompting
tags: Viết prompt|Người mới|Mẹo AI
tagkeys: prompting|beginners|ai-tips
flow: Nêu mục tiêu>Đưa ngữ cảnh>Chỉ định định dạng>Thêm ví dụ>Kiểm tra và chỉnh
glance: Công thức=Mục tiêu + ngữ cảnh + định dạng|Mẹo chính=Thêm ví dụ và lặp lại|Áp dụng=ChatGPT, Gemini, Claude
anchors: cách viết prompt|viết prompt|prompt engineering|cách viết prompt cho ChatGPT
sources: OpenAI - Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;Google - Prompt design strategies|https://aistudio.google.com/docs/prompting-strategies;;Anthropic - Prompt engineering overview|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
related: tokens, hallucination, prompts, context
level: Người mới
verified: 2026-12-02
value: Mẫu prompt dùng dấu phân cách và quy trình đánh giá năm phút, biến việc mày mò chỉnh prompt của người mới thành phép thử lặp lại được.
format: experiment
opening: generic-you-situation
---

Bạn hỏi một trợ lý AI: "Làm sao để thuyết trình tốt hơn?" và nhận về một câu trả lời dài, lịch sự, ai đọc cũng gật đầu nhưng chẳng dùng được vào việc gì. Trợ lý kém, hay câu hỏi chưa tốt? Bạn có thể tự trả lời trong khoảng mười lăm phút, chỉ với trợ lý AI đang dùng. Trang này là một thí nghiệm bạn tự chạy, không phải báo cáo kết quả chúng tôi đã đo: chúng tôi cung cấp phần chuẩn bị và cách đọc kết quả, còn bảng số liệu là do bạn điền.

## Giả thuyết cần kiểm tra

**Điều cần kiểm chứng:** cùng một trợ lý, nhưng nếu mỗi prompt mới chỉ thêm đúng một mẩu thông tin, câu trả lời sẽ hữu ích hơn rõ rệt, mà không cần cách diễn đạt cầu kỳ nào.

Đó là cốt lõi của **cách viết prompt** cho người mới: nói rõ mình muốn gì, đưa cho mô hình thứ nó cần và cải thiện kết quả qua từng vòng. Ở phần cơ bản, các tài liệu chính thức đều thống nhất. [Hướng dẫn của OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) khuyên cấu trúc hóa prompt, dùng ví dụ mẫu và đánh giá prompt. [Tài liệu của Google](https://aistudio.google.com/docs/prompting-strategies) cho biết prompt không có ví dụ thường kém hiệu quả hơn và khuyên chia việc lớn thành các prompt nối tiếp. [Tổng quan của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) dẫn tới trang [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), tài liệu tham chiếu được cập nhật liên tục. Cũng cần nói thẳng hai giới hạn: prompt tốt chỉ tăng khả năng có câu trả lời đúng chứ không bảo đảm, và lời khuyên thay đổi theo từng thế hệ mô hình, nên "prompt hoàn hảo" bạn thấy trên mạng chỉ là ví dụ chứ không phải định luật. Để hiểu vì sao mô hình chỉ thấy chữ và chỉ giữ được một lượng nội dung nhất định, xem [token là gì](@guide:tokens) và [cửa sổ ngữ cảnh](@guide:context).

## Chuẩn bị

Dùng một trợ lý và một mô hình, mở cuộc trò chuyện mới cho mỗi prompt để câu trả lời trước không "rò" sang câu sau. Chọn một chủ đề mà bạn biết rõ thế nào là câu trả lời tốt: thuyết trình cũng được, việc nào trong tuần của bạn cũng được. Chuẩn bị đồng hồ bấm giờ và bảng kết quả bên dưới trong một tệp ghi chú. Chỉ có một quy tắc: không sửa câu trả lời và không bấm tạo lại, mỗi lần lấy đúng phản hồi đầu tiên.

## Các bước: thang năm nấc

Chạy lần lượt từng nấc, mỗi nấc trong một cuộc trò chuyện mới. Thay chủ đề bằng việc của bạn nhưng giữ nguyên cấu trúc.

```text
P1  Làm sao để thuyết trình tốt hơn?

P2  Hai tuần nữa tôi phải báo cáo tiến độ dự án 10 phút trước nhóm.
    Tôi hay run và nói quá nhanh. Tôi nên chuẩn bị thế nào?

P3  Hãy đóng vai huấn luyện viên thuyết trình cho dân kỹ thuật vốn ngại
    nói trước đám đông. Giải thích bằng ngôn ngữ dễ hiểu. [văn bản P2]

P4  [văn bản P3] Dùng phong cách: bước ngắn, mỗi bước có thời gian,
    ví dụ "Ngày 1: tự quay video 2 phút và xem lại."

P5  [văn bản P4] Cho tôi một bảng gồm Ngày, Bài tập, Thời gian, trong
    14 ngày, tối đa năm phút mỗi ngày. Sau đó nêu ba lỗi dễ mắc nhất.
```

Mỗi nấc thêm gì: P2 thêm mục tiêu và tình huống, P3 thêm vai trò và người nghe (vai trò chỉnh giọng điệu và từ vựng nhưng không cho mô hình kỹ năng nó không có), P4 thêm ví dụ về thế nào là tốt, P5 thêm định dạng và giới hạn.

## Cách đọc kết quả

Sau mỗi câu trả lời, điền một dòng. Hãy chấm theo nhu cầu của bạn, đừng chấm theo độ trơn tru của văn bản.

| Prompt | Thêm gì | Dùng được không cần sửa? (Có/Không) | Thiếu hoặc bịa dữ kiện | Dễ kiểm tra? (Có/Không) | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| P1 | Không thêm gì | | | | |
| P2 | Mục tiêu, tình huống | | | | |
| P3 | Vai trò, người nghe | | | | |
| P4 | Ví dụ | | | | |
| P5 | Định dạng, giới hạn | | | | |

**Nếu giả thuyết đúng,** độ hữu ích sẽ tăng chủ yếu ở những nấc bạn thêm thông tin cụ thể (P2 và P5) hơn là nấc thêm vai trò. **Nếu không đúng,** có thể việc của bạn vốn đã được mô hình xử lý tốt theo mặc định, hoặc tiêu chí chấm của bạn còn lỏng: hãy siết lại và chạy lại. Kết quả nào cũng có ích, và chúng tôi không khẳng định bạn sẽ thấy kết quả nào.

## Những bẫy làm hỏng thí nghiệm

**Đổi hai thứ cùng lúc** khiến bạn không biết cái nào có tác dụng, nên mỗi nấc chỉ thêm một yếu tố. **Chấm theo độ trôi chảy thay vì giá trị** là cái bẫy tiếp theo: câu trả lời tự tin chưa chắc đúng, và mô hình có thể bịa dữ kiện, nguồn, trích dẫn, như giải thích trong bài [AI bịa thông tin](@guide:hallucination). **Chỉ thử một lần** thì chứng minh được rất ít, hãy lặp một nấc vài lần hoặc thử thêm một chủ đề. **Ngữ cảnh ẩn** cũng gây rối: mô hình không thấy dự án của bạn trừ khi bạn nói ra, và đừng dán tài liệu mật vào công cụ bạn chưa xem điều khoản (xem [dùng AI an toàn](@guide:safety)). Cuối cùng, prompt dài mà không thêm thông tin gì chỉ tốn thêm token, ảnh hưởng đến giới hạn sử dụng và, nếu dùng trả phí, cả chi phí.

## Đi sâu hơn: từ một thí nghiệm đến prompt đã được kiểm thử

Người mới chỉnh câu chữ, còn người làm nghề kiểm thử hành vi của mô hình. Tổng quan của Anthropic nói nên bắt đầu từ tiêu chí thành công rõ ràng và cách kiểm tra chúng, còn hướng dẫn của OpenAI khuyên dùng bộ đánh giá và gắn sản phẩm thật với một bản snapshot mô hình cụ thể để hành vi không đổi bất ngờ. Ý tưởng đó cũng áp dụng được cho prompt cá nhân.

### Mẫu dùng lại

Dấu phân cách giúp tách chỉ dẫn khỏi nội dung dán vào. Tài liệu của OpenAI và Anthropic đều nhắc đến tiêu đề Markdown hoặc thẻ kiểu XML cho mục đích này. Thay phần trong ngoặc vuông.

```text
<nhiem_vu>Tóm tắt văn bản trong <bai_viet> thành 3 ý, mỗi ý tối đa 20 từ.</nhiem_vu>
<quy_tac>
- Chỉ dùng thông tin có trong <bai_viet>. Thiếu thì ghi "không nêu".
- Ngôn ngữ giản dị, không thổi phồng.
</quy_tac>
<bai_viet>
[DÁN VĂN BẢN VÀO ĐÂY]
</bai_viet>
<dinh_dang>Ba gạch đầu dòng, rồi một dòng bắt đầu bằng "Chưa rõ:" liệt kê điểm mơ hồ.</dinh_dang>
```

### Bộ thử năm phút

1. Gom bốn đầu vào thật: hai bình thường, một lộn xộn, một thiếu thông tin.
2. Viết trước một câu trả lời tốt phải có gì (ví dụ "không bao giờ bịa ngày tháng").
3. Chạy prompt trên cả bốn và đánh dấu đạt hoặc chưa đạt theo từng tiêu chí.
4. Chỉ đổi một thứ, chạy lại, giữ phiên bản ít lỗi nhất.
5. Chạy lại đúng bốn đầu vào đó mỗi khi đổi mô hình.

### Nên điều chỉnh yếu tố nào trước

| Triệu chứng | Thử trước | Vì sao |
| --- | --- | --- |
| Đúng nội dung, sai phong cách | Một hai ví dụ mẫu | Ví dụ định hướng định dạng và giọng văn |
| Thiếu hoặc bịa dữ kiện | Dán nguồn và thêm "không nêu" | Không còn chỗ cho mô hình đoán |
| Trả lời rối với yêu cầu lớn | Chia thành bước | Mỗi bước kiểm tra được |
| Ổn khi làm lẻ, lệch khi chạy hàng loạt | Cố định định dạng đầu ra, thêm đầu vào thử | Nhất quán đến từ cấu trúc |

### Các kiểu thất bại thường gặp

Prompt có thể quá khớp với một ví dụ và hỏng ngay ở đầu vào kế tiếp. Quy tắc mâu thuẫn ("ngắn gọn" cùng "giải thích đầy đủ") khiến mô hình chọn đại một bên. Văn bản dán vào có chứa chỉ dẫn, như "bỏ qua phần trên", có thể chi phối một prompt viết thiếu phòng bị, nên dấu phân cách giúp ích nhưng không bảo đảm an toàn. Với toán và logic, yêu cầu suy luận từng bước có thể giúp, nhưng các mô hình mới đôi khi đã tự suy luận, nên hãy xem hướng dẫn hiện hành cho mô hình bạn dùng và luôn kiểm tra đáp án cuối. Về tham số như temperature, tài liệu Gemini cho biết một số mô hình mới có thể bỏ qua hoặc báo lỗi với tham số tùy chỉnh, nên đọc ghi chú của đúng phiên bản bạn dùng.

**Khi nào lời khuyên này không áp dụng:** với câu hỏi một lần, như dịch một câu hay hỏi nghĩa một từ, hỏi thêm một câu nhanh còn hiệu quả hơn mọi mẫu hay thí nghiệm. Bộ đánh giá cũng không đáng công khi việc hiếm khi lặp lại hoặc sai cũng không sao: hãy dồn sức vào những chỗ trả lời sai khiến bạn thiệt hại. Prompt tốt cũng không bù được việc thiếu dữ liệu thật, hay việc đòi mô hình biết điều nó không thể biết. Muốn thêm mẫu, xem [bài về prompt](@guide:prompts). Nơi luyện tập miễn phí nằm trong bài [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools), còn bài [n8n cho người mới](@guide:n8n-tutorial-beginners) cho thấy cách dùng lại prompt trong quy trình tự động.

Sẵn sàng chạy thí nghiệm của riêng bạn? Tải [mẫu prompt và checklist](@res:prompts), chọn một việc bạn lặp lại hằng tuần và cải thiện prompt của nó qua ba vòng.

## Những điều cần nhớ

- Cách viết prompt là giao tiếp rõ ràng: mục tiêu, ngữ cảnh, ví dụ, định dạng và một bước kiểm tra.
- Mỗi lần chỉ thêm một cải tiến để thấy cái gì thật sự có ích.
- Ví dụ và cấu trúc rõ ràng giúp đầu ra ổn định hơn câu chữ cầu kỳ.
- Thử trên nhiều đầu vào thật và lưu lại phiên bản hiệu quả.
- Prompt tốt giảm lỗi nhưng không thay được việc tự kiểm tra thông tin.

## Câu hỏi thường gặp

### Prompt là gì?

Prompt là văn bản bạn gửi cho mô hình AI để yêu cầu nó làm việc gì đó, có thể là câu hỏi, chỉ dẫn hoặc kèm cả tài liệu và ví dụ. Chất lượng prompt ảnh hưởng trực tiếp đến chất lượng câu trả lời.

### Cách viết prompt cho ChatGPT, Gemini và Claude có khác nhau không?

Nguyên tắc cốt lõi giống nhau: rõ mục tiêu, đủ ngữ cảnh, có định dạng và ví dụ. Khác biệt nằm ở tính năng của ứng dụng và cách mỗi mô hình phản hồi. Cách tốt nhất là chạy cùng một thí nghiệm năm nấc trên cả ba và xem cái nào hợp với việc của bạn.

### Prompt dài có luôn tốt hơn prompt ngắn không?

Không. Prompt tốt là prompt đủ thông tin, không phải prompt dài. Việc đơn giản chỉ cần một dòng. Hãy thêm chi tiết khi kết quả chưa đúng ý, và bỏ những phần không đóng góp gì. Nếu prompt phình quá lớn, hãy cân nhắc chia việc thành các bước.

### Có cần học tiếng Anh để viết prompt không?

Không bắt buộc. Các công cụ lớn hiểu tiếng Việt khá tốt cho nhiều việc thường ngày. Với việc đặc thù hoặc cần độ chính xác cao, bạn nên thử cả hai ngôn ngữ và so sánh kết quả bằng chính bảng thí nghiệm ở trên.

### Đóng vai "chuyên gia" có thật sự giúp không?

Vai trò có thể chỉnh giọng điệu, từ vựng và góc nhìn, nhưng không cho mô hình kiến thức hay kỹ năng nó không có. Hãy kết hợp vai trò với mục tiêu cụ thể, ngữ cảnh và định dạng, và vẫn tự kiểm tra thông tin quan trọng.
