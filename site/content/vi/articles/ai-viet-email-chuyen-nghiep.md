---
id: ai-email-writer
title: AI viết email chuyên nghiệp mà vẫn giữ giọng của bạn
description: Cách dùng AI viết email chuyên nghiệp: soạn nháp, chỉnh giọng điệu, giữ phong cách riêng, kiểm tra trước khi gửi và bảo vệ thông tin khách hàng.
date: 2026-12-22
publish_at: 2026-12-22T01:00
order: 112
category: prompting
tags: viết email|công việc|viết prompt
tagkeys: email|career|prompting
flow: Nêu mục đích và người nhận>Nhờ AI soạn nháp>Chỉnh giọng điệu>Sửa theo cách của bạn>Đọc lại rồi gửi
glance: Cần đưa cho AI=Mục đích, người nhận, sự thật|Giữ giọng=Cho một đoạn mẫu của bạn|Trước khi gửi=Bạn tự đọc và duyệt
anchors: AI viết email chuyên nghiệp|viết email bằng AI|AI viết email|nhờ AI soạn email
sources: Claude Docs: Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;NCSC: ChatGPT và các mô hình ngôn ngữ lớn, rủi ro là gì|https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk
related: prompts, safety, ai-resume-builder, prompt-engineering-guide
value: Mẫu hồ sơ giọng văn kết hợp bản tóm tắt email dùng lại được, có rào chắn cứng chống lời hứa bịa, bảng quyết định khi nào để AI soạn hay tự viết tay, và checklist trước khi gửi xoay quanh các lỗi email AI thực sự hay mắc.
level: Người mới
verified: 2026-12-02
format: teardown
opening: quote-from-docs
---

Hướng dẫn viết prompt của Anthropic gói gọn cả kỹ năng này vào một thói quen bạn vốn đã có: giao việc cho mô hình như giao cho một đồng nghiệp giỏi nhưng mới vào, chưa từng biết gì về dự án của bạn, kèm chỉ dẫn rõ ràng và phần bối cảnh họ còn thiếu ([Anthropic: prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), diễn đạt lại). Phần lớn những lần thất vọng khi **dùng AI viết email chuyên nghiệp** là do giao việc thiếu thông tin, không phải do mô hình kém.

Cách nhanh nhất để thấy điều đó là mổ xẻ một yêu cầu thực tế. Dưới đây là một lần thử đầu tiên điển hình (có ghi rõ là ví dụ), và chúng tôi phân tích từng dòng: nó yêu cầu gì, mô hình buộc phải đoán những gì, và bản viết lại lấp từng chỗ hổng ra sao.

## Ví dụ mẫu: email báo trễ, lần thử đầu

Ví dụ minh họa (dựng riêng cho bài này; tình huống thường gặp, không phải chuyện có thật). Một nhà thiết kế làm tự do phải báo với một khách quen lâu năm rằng sản phẩm sẽ bàn giao trễ hai tuần. Prompt đầu tiên:

```text
Viết email gửi khách hàng báo dự án bị trễ. Viết cho chuyên nghiệp.
```

Mô hình chỉ có thể lấp chỗ trống bằng những lựa chọn tầm thường nhất. Bạn sẽ nhận được một bản nháp mở đầu bằng "Kính gửi Quý khách", một câu mơ hồ kiểu "do một số lý do khách quan", lời xin lỗi nặng nề hơn mức cần, và thường kèm một ngày giao mới hoặc một ưu đãi mà bạn chưa hề hứa. Mô hình không có lỗi gì ở đây. Prompt bỏ ngỏ bốn quyết định, và mô hình đã quyết thay bạn.

## Phân tích từng dòng

| Cụm trong prompt | Điều mô hình buộc phải đoán | Lỗi bạn sẽ thấy |
| --- | --- | --- |
| "Viết email" | Độ dài, cấu trúc, tiêu đề | Năm đoạn trong khi ba câu là đủ |
| "gửi khách hàng" | Quan hệ, vai vế, xưng hô anh, chị hay quý khách | Mở đầu cứng nhắc với người đã quen |
| "báo dự án bị trễ" | Vì sao, trễ bao lâu, bước tiếp theo | Bịa lý do, bịa ngày |
| "Viết cho chuyên nghiệp" | Ấm hay lạnh, xin lỗi hay dứt khoát | Sáo ngữ công sở |
| (thiếu) | Điều **không** được thêm vào | Lời hứa, giảm giá, nhận lỗi |

Mỗi hàng ứng với một trong năm phần của một yêu cầu giao việc tốt: ai viết và ai đọc, mục đích, sự thật và chỉ sự thật, giọng văn và độ dài, và các luật. Chỉ cần vậy thôi. Phần còn lại của bài là bản viết lại kèm chú thích.

## Bản viết lại, có chú thích

```text
Viết email từ tôi, một nhà thiết kế làm tự do, gửi khách đã hợp tác      <- ai viết, ai đọc
hai năm. Tôi xưng "em", gọi khách là "anh".                              <- quan hệ, xưng hô
Mục đích: báo bàn giao trễ hai tuần so với kế hoạch và đề xuất           <- một mục đích
gọi điện vào thứ Năm.
Sự thật: phản hồi của anh gửi chậm một tuần. Ngày giao mới: 28.          <- chỉ sự thật
Giọng: ấm, thẳng, không quỵ lụy. Dưới 150 từ.                            <- giọng và độ dài
Chỉ dùng các sự thật trên. Không thêm lời hứa, giảm giá hay lý do.       <- luật cứu bạn
Nếu thiếu thông tin, hãy hỏi tôi. Cho hai phương án tiêu đề.
```

(Xóa các chú thích sau mũi tên trước khi gửi prompt; chúng chỉ để chú giải trên trang này.)

So sánh trước và sau dưới dạng diff, cho thấy những gì đã thay đổi trong cách mô hình xử lý:

```diff
- Viết email gửi khách hàng báo dự án bị trễ. Viết cho chuyên nghiệp.
+ Viết email từ tôi, nhà thiết kế tự do, gửi khách hai năm; tôi xưng "em", gọi "anh".
+ Mục đích: trễ hai tuần; đề xuất gọi điện thứ Năm.
+ Sự thật: phản hồi chậm một tuần; ngày giao mới là 28.
+ Giọng ấm, thẳng, dưới 150 từ. Chỉ dùng các sự thật này; thiếu thì hỏi.
```

Hai dòng cuối có giá trị nhất. "Chỉ dùng các sự thật trên" chặn việc bịa, còn "hãy hỏi tôi" biến một lần đoán lặng lẽ thành câu hỏi để bạn trả lời. Muốn nắm kỹ năng này rộng hơn, xem [hướng dẫn viết prompt tốt hơn](@guide:prompts) và [hướng dẫn prompt toàn diện](@guide:prompt-engineering-guide).

## Phân tích vấn đề giọng văn

Ngay cả với prompt đã viết lại, bản nháp vẫn có thể nghe như do người lạ viết. Dưới đây là ba triệu chứng điển hình và một dòng cần thêm để sửa từng cái:

| Trong bản nháp | Vì sao có | Dòng cần thêm vào prompt |
| --- | --- | --- |
| "Kính mong Quý khách thông cảm" | Cụm mở đầu, kết thúc quá phổ biến trong dữ liệu huấn luyện | "Không dùng: kính mong thông cảm, vô cùng tiếc nuối, dấu chấm than" |
| Câu dài, đều đều | Không có mẫu giọng | Dán hai email ngắn bạn từng viết: "Bắt chước độ dài câu và độ ấm" |
| Xin lỗi nặng nề | Mô hình nghiêng về chiều lòng | "Nêu sự việc, không nhận lỗi" (và nếu quan trọng, nhờ người có chuyên môn duyệt lời lẽ pháp lý) |

Sau đó hãy tự tay sửa vài chữ để email mang dấu ấn của bạn. Nếu bản nháp càng sửa càng lệch, hãy làm lại từ các gạch đầu dòng của chính bạn thay vì vá tiếp.

## Giọng văn là thứ bạn chọn được, không phải chuyện may rủi

Khi các sự thật đã cố định, bạn có thể xin vài giọng văn khác nhau chỉ trong vài giây rồi chọn. Bảng gợi ý để bắt đầu:

| Tình huống | Yêu cầu về giọng | Coi chừng |
| --- | --- | --- |
| Tin xấu | "Thành thật, bình tĩnh, hướng đến giải pháp" | Giấu tin hoặc xin lỗi quá đà |
| Nhắc thanh toán | "Lịch sự nhưng dứt khoát, nêu bước tiếp theo" | Nghe như đe dọa |
| Từ chối | "Tử tế, ngắn, không gieo hy vọng hão" | Những chữ "có thể" lửng lơ |
| Viết lên cấp trên | "Tôn trọng, ngắn gọn, hỏi trước" | Dài dòng bối cảnh |
| Nhắc người im lặng | "Nhẹ, không trách, dễ trả lời" | Giọng mỉa mai ngầm |

Với bất cứ việc gì có hệ quả pháp lý, tài chính hay nhân sự, chỉ dùng AI cho phần câu chữ và nhờ người có chuyên môn duyệt nội dung.

## Đi sâu hơn: prompt kiểm tra, quy tắc theo mức rủi ro và rò rỉ

Một prompt thứ hai, chạy riêng, sẽ bắt được những gì prompt viết đã bịa ra. Hãy chạy nó trong một cuộc trò chuyện mới, chỉ dán bản nháp và danh sách sự thật:

```text
SỰ THẬT: [các sự thật của bạn]
BẢN NHÁP: [email]
Liệt kê mọi ngày, số tiền, tên, cam kết và yêu cầu có trong bản nháp. Đánh dấu từng mục là CÓ TRONG SỰ THẬT hoặc KHÔNG CÓ TRONG SỰ THẬT.
Sau đó liệt kê mọi điều người đọc có thể hiểu là lời hứa. Không viết lại.
```

Hãy lưu thêm một ghi chú phong cách dùng lại được và dán vào đầu mỗi cuộc trò chuyện: vai trò của bạn, phong cách, cụm bạn không bao giờ dùng, lời chào kết, và luật "chỉ dùng sự thật tôi đưa; thiếu thì hỏi tôi". Áp dụng đến đâu thì tùy mức rủi ro:

| Mức rủi ro | Ví dụ | Cách làm |
| --- | --- | --- |
| Thấp | Dời lịch họp | Soạn, đọc lướt, gửi |
| Trung bình | Báo trễ hạn | Gạch đầu dòng của bạn, AI chỉnh câu chữ, prompt kiểm tra, bạn tự gửi |
| Cao | Tranh chấp hợp đồng, nhân sự, thông báo pháp lý hoặc thuộc ngành bị quản lý chặt | Tự viết; AI chỉ soát giọng văn; nhờ người duyệt |
| Cảm xúc | Chia buồn, xin lỗi bạn bè | Lời của chính bạn |

**Quyền riêng tư.** Email chứa thông tin của người khác. Hãy thay mật khẩu, thông tin ngân hàng hay thẻ, số định danh, thông tin sức khỏe và điều khoản bảo mật bằng nhãn thay thế như [KHÁCH] và [SỐ TIỀN]. Chỉ dán thư cuối cùng của chuỗi, đừng dán cả chuỗi, vì phần trích dẫn cũ và thông tin của người khác sẽ đi kèm theo. Cơ quan an ninh mạng [NCSC của Anh](https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk) khuyên đừng đưa thông tin nhạy cảm vào các công cụ ngôn ngữ công khai, và trang [Data controls của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) mô tả các tùy chọn về dữ liệu. Hãy theo chính sách AI của nơi làm việc, và xem [dùng AI an toàn](@guide:safety).

**Trợ lý có sẵn trong ứng dụng.** Gmail có [Help me write](https://support.google.com/mail/answer/13955415) và Outlook có [Copilot](https://support.microsoft.com/en-us/copilot-outlook). Trang trợ giúp của Google nêu rằng Help me write cần gói Google Workspace hoặc Google AI đủ điều kiện và tài khoản cá nhân bị giới hạn ở một số khu vực (kiểm tra ngày 2026-12-02), nên hãy đọc trang của nhà cung cấp để biết điều gì áp dụng cho bạn.

**Lỗi khác hay gặp.** Câu chữ hay đến đâu cũng không cứu được lỗi gửi nhầm người hay bấm trả lời tất cả, nên hãy kiểm tra ô Đến và Cc vào bước cuối cùng. Với ngôn ngữ thứ hai, hãy xin bản dịch ngược về tiếng Việt để kiểm tra nghĩa. Những điều mô hình không thể biết, như hợp đồng hay tiến độ dự án của bạn, là chỗ nó bịa; xem [AI bịa thông tin](@guide:hallucination).

**Khi nào lời khuyên này không áp dụng.** Những thư trả lời thường lệ rất ngắn ("Cảm ơn, em đã nhận") không cần hệ thống gì. Các nhóm có quy định truyền thông nghiêm ngặt, như tài chính hay y tế, chỉ nên dùng mẫu và công cụ đã được duyệt.

## Mang mẫu đi cùng

[Cheat sheet mẫu prompt](@res:prompts) miễn phí của chúng tôi có sẵn các khung để bạn chỉnh cho email, tóm tắt và thư trả lời. Nếu đang chuẩn bị bộ công cụ tìm việc, hãy ghép với bài [viết CV bằng AI](@guide:ai-resume-builder), và xem [công cụ AI miễn phí](@guide:best-free-ai-tools) để chọn trợ lý.

## Những điều cần nhớ

- Email AI viết dở thường là do giao việc sơ sài: mỗi cụm mơ hồ buộc mô hình phải đoán.
- Dùng năm phần: ai, mục đích, sự thật, giọng và độ dài, và các luật như "chỉ dùng các sự thật này".
- Sửa giọng văn chung chung bằng mẫu văn của bạn và danh sách cụm từ cấm dùng.
- Chạy một prompt kiểm tra riêng trên bản nháp, rồi đọc, kiểm tra ô Đến và Cc, và tự bấm gửi.
- Bỏ công sức tương xứng với mức rủi ro, và đừng dán thông tin riêng tư mà bạn không muốn chia sẻ.

## Câu hỏi thường gặp

### Dùng AI viết email có bị phát hiện không?

Email chung chung, nhiều sáo ngữ và dài dòng dễ khiến người đọc nghi ngờ. Khi bạn cho AI xem giọng của mình, giới hạn độ dài và tự chỉnh lại, email đọc tự nhiên hơn. Quan trọng hơn là nội dung phải đúng và do bạn chịu trách nhiệm.

### Có nên dán nguyên email của khách vào chatbot để soạn trả lời?

Chỉ khi bạn đã che thông tin định danh và nhạy cảm, và nơi làm việc cho phép. Nếu nội dung bảo mật, hãy chỉ tóm tắt ý chính bằng lời của bạn thay vì dán nguyên văn.

### Làm sao để AI viết email tiếng Việt nghe tự nhiên?

Chỉ định rõ cách xưng hô, dán một mẫu văn thật của bạn, cấm vài cụm sáo ngữ, rồi tự sửa vài chữ. Xin hai ba phương án và ghép phần hay nhất cũng hiệu quả.

### Công cụ nào viết email tốt nhất?

Không có công cụ tốt nhất duy nhất. ChatGPT, Claude, Gemini hay trợ lý tích hợp trong ứng dụng email đều soạn nháp được. Tính năng, giới hạn và giá thay đổi thường xuyên, nên hãy thử một email thật trên một hai công cụ và so giọng văn, độ chính xác.

### Có cần nói với người nhận rằng email được viết bằng AI không?

Không có quy tắc chung. Nhiều người dùng AI như biên tập viên và coi email là của mình, miễn nội dung đúng và họ chịu trách nhiệm. Hãy theo quy định của nơi làm việc hay trường học, và minh bạch nếu được hỏi.
