---
id: ai-email-writer
title: AI viết email chuyên nghiệp mà vẫn giữ giọng của bạn
description: Cách dùng AI viết email chuyên nghiệp: soạn nháp, chỉnh giọng điệu, giữ phong cách riêng, kiểm tra trước khi gửi và bảo vệ thông tin khách hàng.
date: 2026-12-14
publish_at: 2026-12-14T01:00
order: 112
category: prompting
tags: viết email|công việc|viết prompt
tagkeys: email|career|prompting
flow: Nêu mục đích và người nhận>Nhờ AI soạn nháp>Chỉnh giọng điệu>Sửa theo cách của bạn>Đọc lại rồi gửi
glance: Cần đưa cho AI=Mục đích, người nhận, sự thật|Giữ giọng=Cho một đoạn mẫu của bạn|Trước khi gửi=Bạn tự đọc và duyệt
anchors: AI viết email chuyên nghiệp|viết email bằng AI|AI viết email|nhờ AI soạn email
sources: Claude Docs: Prompt engineering overview|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;OpenAI Help: Data Controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;NCSC: ChatGPT và các mô hình ngôn ngữ lớn, rủi ro là gì|https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk
related: prompts, safety, ai-resume-builder, prompt-engineering-guide
level: Người mới
verified: 2026-12-14
---

Quân là nhân viên kinh doanh và sáng nay anh phải viết một email khó: báo với khách hàng lớn rằng đợt giao hàng sẽ trễ vài ngày. Anh mở chatbot, gõ "viết email xin lỗi khách hàng" và nhận về một bức thư đầy những câu như "chúng tôi vô cùng tiếc nuối vì bất tiện này". Nghe lịch sự, nhưng không giống Quân chút nào. Khách quen của anh sẽ biết ngay đó không phải anh viết.

Đây là điểm mấu chốt khi **dùng AI viết email chuyên nghiệp**: đừng nhờ nó viết thay bạn từ con số không, hãy biến nó thành người soạn nháp và biên tập, còn giọng điệu và quyết định cuối cùng vẫn là của bạn. Bài này đi qua một email khó cụ thể, từ nháp đầu, chỉnh giọng, cho đến kiểm tra trước khi bấm gửi.

## Vì sao email do AI viết thường "nghe lạ"

Mô hình ngôn ngữ học từ lượng văn bản khổng lồ nên có xu hướng chọn cách diễn đạt trung bình, an toàn và hơi dài dòng. Nếu bạn không nói gì thêm, nó sẽ viết giọng "thư công ty chung chung". Ba nguyên nhân thường gặp:

- **Prompt quá ít thông tin.** Không biết bạn là ai, khách là ai, quan hệ ra sao.
- **Không có mẫu giọng.** Mô hình không biết bạn thường mở đầu, kết thúc thế nào.
- **Không giới hạn độ dài.** Kết quả thường dài và lặp ý.

[Hướng dẫn prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) nhấn mạnh việc đưa chỉ dẫn rõ ràng, cho ví dụ và cung cấp ngữ cảnh. Những nguyên tắc đó áp dụng trực tiếp cho email. Bạn có thể đọc thêm trong bài [viết prompt tốt hơn](@guide:prompts).

## Bước 1: Cho AI đủ nguyên liệu

Trước khi gõ prompt, hãy trả lời bốn câu hỏi trong đầu:

1. **Mục đích** của email là gì? (thông báo trễ hạn và đề xuất cách xử lý)
2. **Người nhận** là ai và quan hệ thế nào? (khách lâu năm, thân thiện nhưng tôn trọng)
3. **Sự thật bắt buộc** phải có: lý do, ngày mới dự kiến, điều bạn có thể bù đắp.
4. **Hành động mong muốn** ở người đọc: xác nhận lịch mới trước một thời điểm.

Chỉ đưa sự thật bạn chắc chắn. Nếu chưa biết ngày giao mới chính xác, hãy ghi "chưa có ngày chắc chắn" để AI không tự điền một ngày nghe hợp lý.

## Bước 2: Viết prompt nháp đầu tiên

Ví dụ prompt của Quân:

"Bạn là trợ lý soạn thư giúp tôi. Hãy viết nháp email tiếng Việt gửi khách hàng quen là chị Thu, báo đơn hàng sẽ giao trễ so với dự kiến. Sự thật: lô hàng bị chậm ở khâu kiểm tra chất lượng; ngày giao mới chưa chắc, tôi sẽ báo lại khi có xác nhận; tôi có thể ưu tiên đơn tiếp theo của chị. Giọng thân thiện, chân thành, xưng 'anh' với chị Thu, không dùng sáo ngữ. Tối đa 150 từ. Đừng thêm thông tin nào không có ở trên."

Chú ý ba chi tiết: có cách xưng hô tiếng Việt, có giới hạn độ dài và có câu cấm thêm thông tin. Dòng cuối đặc biệt quan trọng, vì nó giảm nguy cơ mô hình tự hứa hẹn điều bạn không định hứa, như giảm giá hay mốc ngày cụ thể.

## Bước 3: Chỉnh giọng điệu theo vòng ngắn

Sau bản nháp, đừng viết lại cả prompt. Hãy ra lệnh chỉnh nhỏ, mỗi lần một thứ:

- "Ngắn hơn một nửa, vào thẳng vấn đề ở câu đầu."
- "Bớt trang trọng, giống cách nói chuyện với khách quen."
- "Đặt hành động cần chị Thu làm ở cuối thư, một câu rõ ràng."
- "Giữ nguyên các sự thật, chỉ đổi cách diễn đạt."

Tính chất "vòng ngắn" giúp bạn so sánh từng thay đổi và tránh mất phần tốt của bản trước. Nhờ ngữ cảnh của cuộc trò chuyện, mô hình nhớ các yêu cầu trước đó. Nếu cuộc trò chuyện quá dài, hãy bắt đầu lại, xem bài [cửa sổ ngữ cảnh](@guide:context).

## Bước 4: Dạy AI giọng của chính bạn

Cách hiệu quả nhất để email nghe giống bạn là cho nó xem bạn viết thế nào. Dán hai hoặc ba email cũ của bạn (đã xóa thông tin riêng tư) và nói:

"Đây là các email tôi từng viết. Hãy mô tả phong cách của tôi trong năm gạch đầu dòng: cách mở đầu, độ dài câu, từ ngữ hay dùng, cách kết. Sau đó viết lại nháp ở trên theo đúng phong cách đó."

Việc nhờ mô tả phong cách trước cho bạn cơ hội sửa nếu mô hình hiểu sai. Lưu lại đoạn mô tả này làm một "hồ sơ giọng" để dán vào những lần sau. Có thể bạn sẽ nhận ra mình hay mở thư bằng một câu hỏi thăm ngắn, hoặc không bao giờ dùng "kính mong quý khách thông cảm". Những chi tiết nhỏ đó chính là chữ ký của bạn.

## Bước 5: Đọc lại như người nhận

Đây là bước không thể giao cho AI. Hãy in hoặc đọc to lên và kiểm tra:

1. Mọi ngày, số liệu, tên người, tên công ty có đúng không?
2. Có lời hứa nào bạn không định giữ không?
3. Giọng điệu có phù hợp với văn hóa của người nhận không? Email cho đối tác nước ngoài cần khác với thư gửi đồng nghiệp thân.
4. Một người đọc lướt trong mười giây có hiểu cần làm gì không?
5. Tên người nhận và dòng tiêu đề đã đúng chưa?

Nếu email thuộc loại nhạy cảm, như pháp lý, kỷ luật, tài chính, hãy nhờ người có chuyên môn xem lại trước khi gửi. Một số hệ thống email cho phép lưu nháp để bạn đọc lại sau, và đó là thói quen tốt hơn là gửi ngay.

## Bảo vệ thông tin khách hàng khi nhờ AI

Email công việc thường chứa tên khách, số đơn hàng, giá cả. Cơ quan an ninh mạng [NCSC của Anh](https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk) khuyên đừng đưa thông tin nhạy cảm vào các công cụ ngôn ngữ công khai. Trang [Data Controls của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) cũng mô tả các tùy chọn về việc dùng cuộc trò chuyện để cải thiện mô hình và chat tạm thời. Hãy kiểm tra chính sách của công cụ bạn dùng, và xem quy định của công ty.

Mẹo thực tế: thay tên khách bằng "Khách A", bỏ số hợp đồng, rồi điền lại sau khi AI soạn xong. Thêm các thói quen khác ở bài [dùng AI an toàn](@guide:safety). Tương tự, nếu bạn đang chuẩn bị hồ sơ xin việc, hãy xem cách [viết CV bằng AI](@guide:ai-resume-builder) với cùng nguyên tắc: AI biên tập, bạn kiểm chứng.

## Bảng: nên nhờ AI việc gì với email

| Việc | Hiệu quả | Lưu ý |
| --- | --- | --- |
| Soạn nháp theo dàn ý của bạn | Rất tốt | Đưa đủ sự thật |
| Rút gọn, đổi giọng điệu | Rất tốt | Yêu cầu giữ nguyên sự thật |
| Dịch và chỉnh cho đối tác nước ngoài | Tốt | Nhờ người bản ngữ đọc nếu quan trọng |
| Quyết định hứa hẹn, giá, điều khoản | Không nên | Quyết định của bạn |
| Email chứa dữ liệu nhạy cảm | Cẩn thận | Che thông tin trước khi dán |

Khi bạn muốn có sẵn khung prompt cho mọi loại email, hãy tải [mẫu prompt cheat sheet miễn phí](@res:prompts) và lưu "hồ sơ giọng" của bạn cạnh đó. Muốn học thêm nguyên tắc viết prompt cho mọi việc, xem [hướng dẫn prompt toàn diện](@guide:prompt-engineering-guide) và thử các [công cụ AI miễn phí](@guide:best-free-ai-tools).

Cuối cùng, Quân gửi email đã sửa với một câu rất "anh": "Anh xin lỗi chị vì chuyện này, anh sẽ báo chị ngay khi có ngày chắc chắn." Chị Thu trả lời trong vòng một giờ và không hề thấy có gì khác thường.

## Tóm tắt nhanh

- Dùng AI để soạn nháp và biên tập, còn bạn quyết định nội dung và lời hứa.
- Prompt tốt có mục đích, người nhận, sự thật bắt buộc, độ dài và câu cấm bịa thêm.
- Chỉnh theo vòng ngắn, mỗi lần một yêu cầu.
- Dán vài email cũ để AI học giọng của bạn và lưu lại hồ sơ giọng.
- Luôn đọc lại như người nhận trước khi gửi.
- Che thông tin khách hàng khi dán vào chatbot công khai.

## Câu hỏi thường gặp

### Dùng AI viết email có bị phát hiện không?

Email chung chung, nhiều sáo ngữ và dài dòng dễ khiến người đọc nghi ngờ. Khi bạn cho AI xem giọng của mình, giới hạn độ dài và tự chỉnh lại, email đọc tự nhiên hơn. Quan trọng hơn là nội dung phải đúng và do bạn chịu trách nhiệm.

### AI viết email tiếng Việt có tự nhiên không?

Thường khá tốt, nhưng đôi khi cách xưng hô hoặc từ ngữ nghe hơi dịch. Hãy chỉ định rõ cách xưng hô trong prompt và đọc lại để sửa những câu gượng.

### Làm sao để AI không tự thêm thông tin sai vào email?

Chỉ đưa sự thật chắc chắn, thêm câu "không thêm thông tin nào ngoài những gì tôi cung cấp" và tự kiểm ngày, số liệu, cam kết trước khi gửi.

### Có nên dán nguyên email của khách vào chatbot để soạn trả lời?

Chỉ khi bạn đã che thông tin định danh và nhạy cảm, và công ty cho phép. Nếu nội dung bảo mật, hãy chỉ tóm tắt ý chính bằng lời của bạn thay vì dán nguyên văn.

### Nên dùng công cụ nào để viết email?

ChatGPT, Claude, Gemini hay trợ lý tích hợp trong ứng dụng email đều có thể soạn nháp. Chất lượng phụ thuộc phần lớn vào prompt của bạn, và tính năng thay đổi theo thời gian, nên hãy thử một vài công cụ với cùng một email.
