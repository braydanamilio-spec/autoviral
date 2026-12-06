---
id: is-chatgpt-safe
title: ChatGPT có an toàn không? Điều gì xảy ra sau khi bấm Enter
description: ChatGPT có an toàn không? Hiểu hành trình tin nhắn của bạn, cách tắt dùng dữ liệu huấn luyện, chat tạm thời và những thông tin tuyệt đối không nên gõ vào.
date: 2026-12-17
publish_at: 2026-12-17T01:00
order: 109
category: basics
tags: an toàn AI|quyền riêng tư|ChatGPT
tagkeys: ai-safety|privacy|chatgpt
flow: Bạn gõ tin nhắn>Gửi đến máy chủ>Mô hình tạo câu trả lời>Lưu trong lịch sử>Có thể dùng để cải thiện mô hình
glance: Rủi ro chính=Dữ liệu bạn tự nhập vào|Kiểm soát=Cài đặt dữ liệu, chat tạm thời|Nguyên tắc=Không nhập thứ bạn không muốn lộ
anchors: ChatGPT có an toàn không|ChatGPT an toàn|dùng ChatGPT an toàn|quyền riêng tư khi dùng ChatGPT
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;NCSC: ChatGPT và các mô hình ngôn ngữ lớn, rủi ro là gì|https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk;;Google Developers: Introduction to Large Language Models|https://developers.google.com/machine-learning/crash-course/llm
related: safety, hallucination, ai-writing-detectors, best-free-ai-tools, prompt-engineering-guide
value: Bảng phân loại dữ liệu để quyết định cách xử lý, kèm một script nhỏ chạy được để che thông tin (email, số điện thoại, số căn cước và thẻ, API key) trước khi dán văn bản vào bất kỳ chatbot nào, và danh sách trung thực những gì script không bắt được.
level: Người mới
verified: 2026-12-02
format: qa-interview
opening: number-from-a-source
---

**30 ngày.** Đó là khoảng thời gian tối đa mà trang trợ giúp của OpenAI nói họ có thể giữ bản sao của một cuộc Chat tạm thời (Temporary Chat) vì mục đích an toàn, dù cuộc trò chuyện đó không hiện trong lịch sử của bạn ([Temporary Chat FAQ](https://help.openai.com/en/articles/8914046-temporary-chat-faq), kiểm tra ngày 2026-12-02). Đây là ví dụ rõ cho thấy câu hỏi "**ChatGPT có an toàn không**" không có câu trả lời một chữ: công tắc kiểm soát có thật, hoạt động được, nhưng vẫn kèm một dòng chú thích nhỏ.

Phần dưới là một buổi hỏi đáp, gồm những câu mà một đồng nghiệp hay hoài nghi sẽ hỏi. Câu trả lời ngắn và thẳng. Chúng dựa trên chính các trang trợ giúp của nhà cung cấp. Các trang này hay thay đổi, nên hãy mở bản hiện hành để đối chiếu trước khi dựa vào bất kỳ chi tiết nào.

## Câu trả lời ngắn, và "an toàn" nghĩa là gì

**Hỏi: Vậy cuối cùng là an toàn hay không?**
Đáp: Với những việc thường ngày, ít rủi ro, ChatGPT được dùng rất rộng rãi, và nhà cung cấp có công bố các công tắc để bạn kiểm soát dữ liệu. Nhưng "an toàn" không phải một nhãn chỉ có "có" hoặc "không". Nó tách thành bốn câu hỏi riêng: quyền riêng tư (ai thấy và giữ những gì bạn gõ), độ chính xác (có tin được câu trả lời không), bảo mật (tài khoản hay công cụ kết nối có bị lợi dụng không) và hành vi (nó có bị lừa hay bị dùng để tạo nội dung xấu không).

**Hỏi: Sao phải tách ra?**
Đáp: Vì một công cụ có thể tốt ở mặt này và yếu ở mặt kia. Một cuộc chat riêng tư nhưng câu trả lời sai vẫn là rắc rối. Một câu trả lời đúng nhưng dựa trên dữ liệu lẽ ra bạn không nên chia sẻ cũng là rắc rối.

## Câu hỏi về quyền riêng tư

**Hỏi: Tin nhắn của tôi đi đâu khi bấm Enter?**
Đáp: Văn bản của bạn, cùng tệp hoặc ảnh nếu có, đến máy chủ của nhà cung cấp. Mô hình tạo câu trả lời từ tin nhắn và phần hội thoại trước đó, gọi là [ngữ cảnh](@guide:context), sau khi cắt văn bản thành [token](@guide:tokens). Trong cuộc chat bình thường, hội thoại được lưu vào lịch sử tài khoản. Nếu bật bộ nhớ, một số điều có thể được mang sang các cuộc sau. Từ lúc này, văn bản của bạn không còn chỉ nằm trong tay bạn.

**Hỏi: Nội dung của tôi có dùng để huấn luyện không?**
Đáp: Theo trang [Data controls của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) (kiểm tra 2026-12-02), với tài khoản cá nhân Free, Plus, Pro thì tùy chọn "Improve the model for everyone" mặc định bật, tức nội dung có thể dùng để cải thiện mô hình trừ khi bạn tắt trong Settings, mục Data controls. Không gian làm việc Business, Enterprise, Edu được mô tả là mặc định không dùng để huấn luyện.

**Hỏi: Tắt đi thì dữ liệu bị xóa chứ?**
Đáp: Không. Tắt chỉ chặn việc dùng dữ liệu để huấn luyện, không xóa các cuộc trò chuyện đã lưu. Xóa một cuộc trò chuyện thì bạn không còn thấy nó, còn các trang của nhà cung cấp có mô tả bản sao có thể được giữ bao lâu vì lý do an toàn hoặc pháp lý.

**Hỏi: Chat tạm thời giải quyết hết chứ?**
Đáp: Một phần. Nó không hiện trong lịch sử, không tạo hay cập nhật bộ nhớ và không dùng để huấn luyện, nhưng bản sao giữ tới 30 ngày nêu ở đầu bài cho thấy nó không phải két sắt.

**Hỏi: Có cái bẫy nào tôi khó ngờ tới không?**
Đáp: Có, là nút phản hồi. Theo trang trợ giúp của OpenAI, nếu bạn bấm thích hoặc không thích, toàn bộ cuộc trò chuyện gắn với phản hồi đó có thể được dùng để huấn luyện, kể cả khi bạn đã tắt tùy chọn chung. Với cuộc chat nhạy cảm, đừng bấm các nút này.

**Hỏi: Tuyệt đối không nên gõ gì?**
Đáp: Hãy coi khung chat như bưu thiếp chứ không phải phong bì dán kín. Đừng gõ mật khẩu, mã xác thực một lần, cụm khôi phục ví hay API key. Đừng gõ số căn cước, số hộ chiếu, thẻ ngân hàng. Đừng gõ thông tin riêng của người khác, như hồ sơ bệnh án hay chuyện pháp lý của khách hàng. Đừng gõ tài liệu mật của công ty nếu tổ chức chưa duyệt công cụ và gói đó. Và đừng gõ điều gì bạn không muốn bị đọc to trong một cuộc họp. Khi cần nhờ xử lý văn bản nhạy cảm, hãy thay tên, số và địa điểm bằng ký hiệu như [KHÁCH A], [SỐ TIỀN], rồi tự điền lại thông tin thật. Thói quen này được nói kỹ hơn trong bài [dùng AI an toàn](@guide:safety).

## Câu hỏi về độ chính xác

**Hỏi: Tin được những gì nó nói không?**
Đáp: Không nên tin mù quáng. Nó có thể viết văn trôi chảy mà sai, gọi là hiện tượng bịa thông tin. Một nghiên cứu về trích dẫn thư mục do ChatGPT tạo ra, đăng ở [Scientific Reports](https://www.nature.com/articles/s41598-023-41032-5) (Walters và Wilder, 2023), phát hiện có tài liệu tham khảo bị bịa ra và có sai sót; hãy đọc bài gốc để biết tỷ lệ cụ thể và các mô hình được thử. Điều gì quan trọng, nhất là y tế, pháp lý, tài chính, học thuật, thì phải kiểm chứng.

**Hỏi: Làm sao dễ bắt lỗi hơn?**
Đáp: Hãy yêu cầu nó nêu nguồn, nói rõ mức độ chắc chắn và lập luận từng bước. Cách đặt câu có trong bài [viết prompt tốt hơn](@guide:prompts), còn cách nhận ra lỗi nằm ở bài [AI bịa thông tin](@guide:hallucination).

## Câu hỏi về tài khoản và công cụ đi kèm

**Hỏi: Rủi ro tài khoản thực tế là gì?**
Đáp: Vài thói quen bảo vệ tài khoản cơ bản đã xử lý được phần lớn rủi ro: mật khẩu mạnh và riêng, xác thực hai lớp, dùng ứng dụng hoặc trang chính thức thay vì các bản "ChatGPT miễn phí" nhái và tiện ích trình duyệt đòi đăng nhập của bạn, rà lại các trình kết nối hay ứng dụng đã cấp quyền và gỡ cái không dùng, và đăng xuất trên máy dùng chung.

**Hỏi: Prompt injection là gì?**
Đáp: Khi trợ lý đọc trang web hoặc tài liệu từ nguồn không đáng tin và còn có quyền dùng công cụ, văn bản ẩn trong đó có thể cố điều khiển nó. Hãy thận trọng khi cho một trợ lý như vậy quyền dùng công cụ, và dừng lại nếu câu trả lời bảo bạn bấm, chạy hay cài thứ gì.

## Đi sâu hơn: khớp loại dữ liệu với công tắc

Câu hỏi "có an toàn không" chỉ trả lời được khi bạn phân loại thứ mình sắp dán. Bảng dưới dựa trên trang trợ giúp của OpenAI, kiểm tra ngày 2026-12-02; gói và thiết lập mặc định có thể thay đổi, nên hãy đọc lại.

| Loại dữ liệu | Ví dụ | Cách xử lý đề xuất |
| --- | --- | --- |
| Công khai | Một bài báo đã đăng cần tóm tắt | Chat nào cũng được, nhớ kiểm chứng kết quả |
| Cá nhân, rủi ro thấp | Bản nháp thư xin việc của chính bạn | Tắt huấn luyện hoặc dùng chat tạm thời, bỏ thông tin liên lạc |
| Dữ liệu cá nhân của người khác | Chuỗi email của khách hàng | Che trước, hoặc chỉ dùng công cụ được công ty duyệt |
| Bị quản lý hoặc bí mật | Hồ sơ bệnh án, thông tin đăng nhập, số liệu tài chính chưa công bố | Không dán vào tài khoản cá nhân thông thường |

**Biết mỗi công tắc không làm gì.** Tắt huấn luyện không phải xóa. Chat tạm thời giữ cuộc trò chuyện ngoài lịch sử và ngoài việc huấn luyện, nhưng một bản sao vẫn có thể được giữ tối đa 30 ngày. Xóa một cuộc chat không bảo đảm nó biến mất ngay ở mọi nơi. Business, Enterprise, Edu mặc định không dùng để huấn luyện, nhưng điều đó không thay thế quy định lưu giữ và quyền truy cập riêng của nơi bạn làm việc.

**Script che nhanh.** Biểu thức chính quy bắt được các dạng định danh dễ thấy trước khi bạn dán. Lưu thành `redact.py` rồi chạy `python3 redact.py < ban_nhap.txt`. Mọi thứ chạy ngay trên máy bạn:

```python
# redact.py - che thông tin dễ nhận ra trước khi dán vào chatbot
import re, sys

RULES = [
    (r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]"),
    (r"sk-[A-Za-z0-9_-]{16,}", "[API_KEY]"),            # dạng khóa phổ biến, chỉnh theo nhà cung cấp của bạn
    (r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)", "[SO_THE]"),    # số thẻ 13-19 chữ số
    (r"(?<!\d)\d{12}(?!\d)", "[SO_DINH_DANH]"),          # dãy 12 chữ số (ví dụ căn cước)
    (r"(?<!\d)(?:\+84|0)\d{9}(?!\d)", "[SDT]"),         # số điện thoại Việt Nam
]

text = sys.stdin.read()
for pattern, label in RULES:
    text = re.sub(pattern, label, text)
print(text)
```

Script không bắt được tên người, tên công ty, địa chỉ hay một câu như "dự án X sắp thâu tóm Y", và có thể che nhầm các dãy số dài. Hãy đọc lại kết quả trước khi dán.

**Lỗi hay gặp khi làm thật:** tưởng nút phản hồi vô hại trong cuộc chat riêng tư, để bộ nhớ bật cho chủ đề công việc, cài tiện ích trình duyệt nhái có quyền đọc trang, dán cả chuỗi thư khi chỉ cần một đoạn, và che tên nhưng giữ chi tiết đủ để suy ra người (chức danh hiếm, địa điểm, số tiền đặc thù).

**Khi nào lời khuyên này không áp dụng.** Nếu tổ chức của bạn cấp trợ lý AI theo hợp đồng và điều khoản xử lý dữ liệu riêng, thì chính các điều khoản đó quyết định bạn được dán gì, chứ không phải hướng dẫn dành cho người dùng cá nhân ở đây. Các trợ lý khác như Claude hay Gemini có thiết lập mặc định khác, và việc dùng qua API theo điều khoản riêng. Với dữ liệu thuộc diện luật bắt buộc (y tế, tài chính, dữ liệu trẻ em), che bằng script là chưa đủ; hãy hỏi bộ phận pháp chế.

## Câu hỏi cuối: vậy tôi làm gì cụ thể?

**Hỏi: Cho tôi một quy trình dễ theo.**
Đáp: Tự hỏi bảy câu này trước khi bấm Enter. (1) Có chứa chi tiết riêng tư của ai không? Nếu có, hãy thay đi. (2) Có phải bí mật, key hay mật khẩu không? Nếu có, đừng dán. (3) Cuộc chat có nhạy cảm không? Dùng chat tạm thời hoặc xem cài đặt dữ liệu trước. (4) Tôi có đang làm việc cho cơ quan không? Theo chính sách AI của nơi đó. (5) Tôi có định làm theo câu trả lời không? Nếu có, hãy kiểm chứng. (6) Câu trả lời có bảo tôi bấm, chạy hay cài gì không? Dừng lại kiểm tra. (7) Tôi có định bấm phản hồi trong cuộc chat riêng tư không? Tốt nhất là bỏ qua.

Nếu cần bản để in, hãy tải [checklist dùng AI an toàn](@res:safety) miễn phí. Checklist này dễ chia sẻ cho người thân, sinh viên hay một nhóm vừa bắt đầu dùng chatbot. Nếu còn đang chọn công cụ, [các công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) là điểm khởi đầu, và [hướng dẫn kỹ thuật viết prompt](@guide:prompt-engineering-guide) giúp bạn khai thác tốt mà không phải đưa dữ liệu thật vào. Hãy kiểm chứng điều quan trọng bằng [checklist kiểm tra thông tin AI](@res:hallucination). Về chính sách tài khoản cá nhân, NCSC của Anh cũng [khuyên đừng đưa thông tin nhạy cảm vào các mô hình công khai](https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk).

## Những điều cần nhớ

- "ChatGPT có an toàn không" thực ra là bốn câu hỏi: quyền riêng tư, độ chính xác, bảo mật tài khoản và hành vi.
- Với gói cá nhân, nội dung có thể dùng để cải thiện mô hình trừ khi bạn tắt công tắc dữ liệu; gói doanh nghiệp được mô tả là mặc định không dùng để huấn luyện.
- Chat tạm thời và tùy chọn "Improve the model for everyone" là hai công tắc riêng, và nút phản hồi có tác động riêng.
- Không dán mật khẩu, key, số định danh hay thông tin riêng của người khác.
- Luôn kiểm chứng câu trả lời quan trọng, và bảo vệ tài khoản bằng mật khẩu mạnh cùng xác thực hai lớp.

## Câu hỏi thường gặp

### ChatGPT có đọc và lưu cuộc trò chuyện của tôi không?

Cuộc trò chuyện thường được lưu trong lịch sử tài khoản để bạn quay lại, trừ khi dùng chat tạm thời. Việc nội dung có được dùng để huấn luyện hay không phụ thuộc vào loại tài khoản và cài đặt. Hãy xem trang Data controls của OpenAI để biết chính sách hiện hành.

### Tắt tùy chọn huấn luyện có xóa dữ liệu của tôi không?

Không nhất thiết. Theo tài liệu của OpenAI, tắt tùy chọn cải thiện mô hình không xóa hay ẩn các cuộc trò chuyện đã lưu. Chat tạm thời không hiện trong lịch sử nhưng vẫn có thể được giữ tối đa 30 ngày vì mục đích an toàn.

### ChatGPT có đọc được tệp và mật khẩu trên máy tôi không?

Nó chỉ làm việc với thứ bạn tải lên hoặc dán vào cuộc trò chuyện, hoặc qua các trình kết nối bạn đã chủ động bật. Nó không tự nhìn thấy thiết bị hay mật khẩu đã lưu của bạn, nên đừng bao giờ dán mật khẩu hoặc bí mật vào khung chat.

### Bản trả phí có an toàn hơn bản miễn phí không?

Gói cá nhân trả phí và gói doanh nghiệp là hai thứ khác nhau. OpenAI mô tả các không gian Business, Enterprise, Edu mặc định không dùng để huấn luyện, còn gói cá nhân phụ thuộc cài đặt dữ liệu của bạn. Hãy xem trang của gói đó, đừng cho rằng cứ trả tiền là quyền riêng tư tự khác đi.

### Có dùng ChatGPT cho tài liệu công việc được không?

Chỉ khi nơi bạn làm việc cho phép. Nhiều tổ chức có công cụ, gói và quy tắc riêng về dữ liệu mật. Nếu không chắc, hãy hỏi bộ phận CNTT hoặc pháp chế trước khi dán bất kỳ tài liệu nào của khách hàng hay công ty.
