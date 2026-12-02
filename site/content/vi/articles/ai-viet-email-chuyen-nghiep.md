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
sources: Claude Docs: Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;NCSC: ChatGPT và các mô hình ngôn ngữ lớn, rủi ro là gì|https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk
related: prompts, safety, ai-resume-builder, prompt-engineering-guide
value: A reusable voice-profile plus email-brief template with hard guardrails against invented promises, a decision table for when to draft by AI versus by hand, and a pre-send checklist built around the failure modes AI emails actually have.
level: Người mới
verified: 2026-12-02
format: teardown
opening: quote-from-docs
---

Hướng dẫn viết prompt của Anthropic rút nghề này về một thói quen bạn đã có sẵn: giao việc cho mô hình như giao cho một đồng nghiệp giỏi nhưng mới vào, chưa từng thấy dự án của bạn, với chỉ dẫn rõ ràng và phần bối cảnh mà họ đang thiếu ([Anthropic: prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), diễn đạt lại). Phần lớn những lần **dùng AI viết email chuyên nghiệp** mà thấy thất vọng là do bản giao việc thiếu, không phải do mô hình yếu.

Cách nhanh nhất để thấy điều đó là mổ xẻ một yêu cầu thực tế. Dưới đây là lần thử đầu điển hình, gắn nhãn là ví dụ, và chúng tôi phân tích từng dòng: nó yêu cầu gì, mô hình buộc phải đoán gì, và bản viết lại vá từng lỗ hổng ra sao.

## Mẫu vật: email báo trễ, lần thử đầu

Ví dụ minh họa (dựng riêng cho bài mổ xẻ này; tình huống điển hình, không phải ca có thật). Một nhà thiết kế làm tự do phải báo với một khách quen lâu năm rằng bàn giao sẽ trễ hai tuần. Prompt đầu tiên:

```text
Viết email gửi khách hàng báo dự án bị trễ. Viết cho chuyên nghiệp.
```

Mô hình chỉ có thể lấp chỗ trống bằng những lựa chọn trung bình nhất. Hãy chờ một bản nháp có "Kính gửi Quý khách", câu "do một số lý do khách quan" mơ hồ, lời xin lỗi to hơn sự việc, và thường là một ngày giao mới hoặc một ưu đãi mà bạn chưa từng đưa ra. Mô hình không có lỗi gì ở đây. Prompt bỏ ngỏ bốn quyết định, và mô hình quyết định thay bạn.

## Mổ xẻ từng dòng

| Mảnh của prompt | Điều mô hình buộc phải đoán | Lỗi bạn sẽ thấy |
| --- | --- | --- |
| "Viết email" | Độ dài, cấu trúc, tiêu đề | Năm đoạn trong khi ba câu là đủ |
| "gửi khách hàng" | Quan hệ, vai vế, xưng hô anh, chị hay quý khách | Mở đầu cứng nhắc với người đã quen |
| "báo dự án bị trễ" | Vì sao, trễ bao lâu, bước tiếp theo | Bịa lý do, bịa ngày |
| "Viết cho chuyên nghiệp" | Ấm hay lạnh, xin lỗi hay dứt khoát | Sáo ngữ công sở |
| (thiếu) | Điều KHÔNG được thêm | Lời hứa, giảm giá, nhận lỗi |

Mỗi hàng ứng với một trong năm phần của một bản giao việc tốt: ai viết và ai đọc, mục đích, sự thật và chỉ sự thật, giọng và độ dài, và các luật. Chỉ có vậy. Phần còn lại của trang là viết lại có chú thích.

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

Trước và sau, dạng diff về điều đã đổi trong cách mô hình ứng xử:

```diff
- Viết email gửi khách hàng báo dự án bị trễ. Viết cho chuyên nghiệp.
+ Viết email từ tôi, nhà thiết kế tự do, gửi khách hai năm; tôi xưng "em", gọi "anh".
+ Mục đích: trễ hai tuần; đề xuất gọi điện thứ Năm.
+ Sự thật: phản hồi chậm một tuần; ngày giao mới là 28.
+ Giọng ấm, thẳng, dưới 150 từ. Chỉ dùng các sự thật này; thiếu thì hỏi.
```

Hai dòng cuối mang phần lớn giá trị. "Chỉ dùng các sự thật trên" chặn việc bịa, còn "hãy hỏi tôi" biến một lần đoán âm thầm thành câu hỏi để bạn trả lời. Muốn nắm nghề này rộng hơn, xem [hướng dẫn viết prompt tốt hơn](@guide:prompts) và [hướng dẫn prompt toàn diện](@guide:prompt-engineering-guide).

## Mổ xẻ vấn đề giọng văn

Ngay cả bản giao việc đã viết lại vẫn có thể cho ra bản nháp nghe như người lạ. Ba triệu chứng điển hình trong bản nháp và cách vá một dòng cho từng cái:

| Trong bản nháp | Vì sao có | Dòng cần thêm vào prompt |
| --- | --- | --- |
| "Kính mong Quý khách thông cảm" | Cụm mở đầu, kết thúc quá phổ biến trong dữ liệu huấn luyện | "Không dùng: kính mong thông cảm, vô cùng tiếc nuối, dấu chấm than" |
| Câu dài, đều đều | Không có mẫu giọng | Dán hai email ngắn bạn từng viết: "Bắt chước độ dài câu và độ ấm" |
| Xin lỗi nặng nề | Mô hình nghiêng về chiều lòng | "Nêu sự việc, không nhận lỗi" (và nếu quan trọng, nhờ người có chuyên môn duyệt lời lẽ pháp lý) |

Sau đó hãy tự sửa hai ba chữ bằng tay để email mang dấu vân tay của bạn. Nếu bản nháp cứ trôi đi sau nhiều lần sửa, hãy làm lại từ các gạch đầu dòng của bạn thay vì vá tiếp.

## Giọng là một tham số, không phải canh bạc

Khi sự thật đã cố định, bạn có thể xin vài giọng khác nhau trong vài giây rồi chọn. Bảng khởi đầu:

| Tình huống | Yêu cầu về giọng | Coi chừng |
| --- | --- | --- |
| Tin xấu | "Thành thật, bình tĩnh, hướng đến giải pháp" | Giấu tin hoặc xin lỗi quá đà |
| Nhắc thanh toán | "Lịch sự nhưng dứt khoát, nêu bước tiếp theo" | Nghe như đe dọa |
| Từ chối | "Tử tế, ngắn, không gieo hy vọng hão" | Những chữ "có thể" lửng lơ |
| Viết lên cấp trên | "Tôn trọng, ngắn gọn, hỏi trước" | Dài dòng bối cảnh |
| Nhắc người im lặng | "Nhẹ, không trách, dễ trả lời" | Giọng mỉa mai ngầm |

Với bất cứ việc gì có hệ quả pháp lý, tài chính hay nhân sự, chỉ dùng AI cho phần câu chữ và nhờ người có chuyên môn duyệt nội dung.

## Đi sâu hơn: prompt kiểm tra, quy tắc theo mức rủi ro và rò rỉ

Một prompt thứ hai riêng biệt sẽ bắt những gì prompt viết đã bịa ra. Chạy nó trong một cuộc trò chuyện mới, chỉ dán bản nháp và danh sách sự thật:

```text
SỰ THẬT: [các sự thật của bạn]
BẢN NHÁP: [email]
Liệt kê mọi ngày, số tiền, tên, cam kết và yêu cầu có trong bản nháp. Đánh dấu từng mục là CÓ TRONG SỰ THẬT hoặc KHÔNG CÓ TRONG SỰ THẬT.
Sau đó liệt kê mọi điều người đọc có thể hiểu là lời hứa. Không viết lại.
```

Hãy lưu thêm một ghi chú phong cách dùng lại được và dán vào đầu mỗi cuộc trò chuyện: vai trò của bạn, phong cách, cụm bạn không bao giờ dùng, lời chào kết, và luật "chỉ dùng sự thật tôi đưa; thiếu thì hỏi tôi". Áp dụng bao nhiêu tùy mức rủi ro:

| Mức rủi ro | Ví dụ | Cách làm |
| --- | --- | --- |
| Thấp | Dời lịch họp | Soạn, đọc lướt, gửi |
| Trung bình | Báo trễ hạn | Gạch đầu dòng của bạn, AI chỉnh câu chữ, prompt kiểm tra, bạn tự gửi |
| Cao | Tranh chấp hợp đồng, nhân sự, thông báo pháp lý hoặc thuộc lĩnh vực có quản lý | Tự viết; AI chỉ soát giọng; nhờ người duyệt |
| Cảm xúc | Chia buồn, xin lỗi bạn bè | Lời của chính bạn |

**Quyền riêng tư.** Email chứa thông tin của người khác. Hãy thay mật khẩu, thông tin ngân hàng hay thẻ, số định danh, thông tin sức khỏe và điều khoản bảo mật bằng chỗ giữ chỗ như [KHÁCH] và [SỐ TIỀN], và chỉ dán thư cuối của chuỗi, không dán cả chuỗi, vì phần trích dẫn cũ và thông tin người khác đi kèm theo. Cơ quan an ninh mạng [NCSC của Anh](https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk) khuyên đừng đưa thông tin nhạy cảm vào các công cụ ngôn ngữ công khai, và trang [Data controls của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) mô tả các tùy chọn về dữ liệu. Hãy theo chính sách AI của nơi làm việc, và xem [dùng AI an toàn](@guide:safety).

**Trợ lý có sẵn trong ứng dụng.** Gmail có [Help me write](https://support.google.com/mail/answer/13955415) và Outlook có [Copilot](https://support.microsoft.com/en-us/copilot-outlook). Trang trợ giúp của Google nêu rằng Help me write cần gói Google Workspace hoặc Google AI đủ điều kiện và tài khoản cá nhân bị giới hạn ở một số khu vực (kiểm tra ngày 2026-12-02), nên hãy đọc trang của nhà cung cấp để biết điều gì áp dụng cho bạn.

**Các bẫy khác.** Gửi nhầm người hoặc trả lời tất cả không được vá bằng câu chữ hay hơn, nên hãy kiểm tra ô Đến và Cc sau cùng. Với ngôn ngữ thứ hai, hãy xin bản dịch ngược về tiếng Việt để kiểm tra nghĩa. Những điều mô hình không thể biết, như hợp đồng hay tiến độ dự án của bạn, là chỗ nó bịa; xem [ảo giác AI](@guide:hallucination).

**Khi nào điều này KHÔNG phù hợp.** Những thư trả lời thường lệ rất ngắn ("Cảm ơn, em đã nhận") không cần hệ thống gì. Các nhóm có quy định truyền thông nghiêm ngặt, như tài chính hay y tế có quản lý, chỉ nên dùng mẫu và công cụ đã được duyệt.

## Mang mẫu đi cùng

[Mẫu prompt cheat sheet](@res:prompts) miễn phí của chúng tôi có sẵn các cấu trúc để bạn chỉnh cho email, tóm tắt và thư trả lời. Nếu đang chuẩn bị bộ công cụ tìm việc, hãy ghép với bài [viết CV bằng AI](@guide:ai-resume-builder), và xem [công cụ AI miễn phí](@guide:best-free-ai-tools) để chọn trợ lý.

## Tóm tắt nhanh

- Email AI tệ thường là do bản giao việc tệ: mỗi cụm mơ hồ buộc mô hình phải đoán.
- Dùng năm phần: ai, mục đích, sự thật, giọng và độ dài, và các luật như "chỉ dùng các sự thật này".
- Vá giọng chung chung bằng mẫu văn của bạn và danh sách cụm cấm.
- Chạy một prompt kiểm tra riêng trên bản nháp, rồi đọc, kiểm tra ô Đến và Cc, và tự bấm gửi.
- Công sức tương xứng với mức rủi ro, và đừng dán thông tin riêng tư mà bạn không muốn chia sẻ.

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
