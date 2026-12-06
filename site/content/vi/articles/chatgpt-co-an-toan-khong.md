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
value: A data-classification decision table plus a small runnable redaction script (emails, phone numbers, ID and card numbers, API keys) to run before pasting text into any chatbot, and an honest list of what such masking cannot catch.
level: Người mới
verified: 2026-12-02
format: qa-interview
opening: number-from-a-source
---

**30 ngày.** Đó là khoảng thời gian tối đa mà trang trợ giúp của OpenAI nói họ có thể giữ một bản sao của cuộc Chat tạm thời vì mục đích an toàn, dù cuộc trò chuyện ấy không hiện trong lịch sử của bạn ([Temporary Chat FAQ](https://help.openai.com/en/articles/8914046-temporary-chat-faq), kiểm tra ngày 2026-12-02). Đây là ví dụ rõ nhất cho việc câu hỏi "**ChatGPT có an toàn không**" không có đáp án một chữ: công tắc kiểm soát có thật, hoạt động được, và vẫn kèm một chú thích nhỏ.

Phần dưới là buổi hỏi đáp dựng từ những câu mà một đồng nghiệp hay hoài nghi sẽ hỏi. Câu trả lời ngắn và thẳng. Chúng dựa trên chính các trang trợ giúp của nhà cung cấp, vốn hay thay đổi, nên hãy mở bản hiện hành để đối chiếu trước khi dựa vào bất kỳ chi tiết nào.

## Câu trả lời ngắn, và "an toàn" nghĩa là gì

**Hỏi: Vậy cuối cùng là an toàn hay không?**
Đáp: Với việc thường ngày, rủi ro thấp thì nó được dùng rất rộng rãi và nhà cung cấp có công bố các công tắc kiểm soát dữ liệu. Nhưng "an toàn" không phải nhãn có hoặc không. Nó tách thành bốn câu hỏi riêng: quyền riêng tư (ai thấy và giữ những gì bạn gõ), độ chính xác (có tin được câu trả lời không), bảo mật (tài khoản hay công cụ kết nối có bị lợi dụng không) và hành vi (nó có bị lừa hay bị dùng để tạo nội dung xấu không).

**Hỏi: Sao phải tách ra?**
Đáp: Vì một công cụ có thể tốt ở mặt này và yếu ở mặt kia. Một cuộc chat riêng tư nhưng câu trả lời sai vẫn là rắc rối. Một câu trả lời đúng nhưng dựng từ dữ liệu lẽ ra không được chia sẻ cũng vậy.

## Câu hỏi về quyền riêng tư

**Hỏi: Tin nhắn của tôi đi đâu khi bấm Enter?**
Đáp: Văn bản của bạn, cùng tệp hoặc ảnh nếu có, đến máy chủ của nhà cung cấp. Mô hình tạo câu trả lời từ tin nhắn và phần hội thoại trước đó, gọi là [ngữ cảnh](@guide:context), sau khi cắt văn bản thành [token](@guide:tokens). Trong cuộc chat bình thường, hội thoại được lưu vào lịch sử tài khoản. Nếu bật bộ nhớ, một số điều có thể được mang sang các cuộc sau. Chặng này nghĩa là văn bản của bạn không còn chỉ nằm trong tay bạn.

**Hỏi: Nội dung của tôi có dùng để huấn luyện không?**
Đáp: Theo trang [Data controls của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) (kiểm tra 2026-12-02), với tài khoản cá nhân Free, Plus, Pro thì tùy chọn "Improve the model for everyone" mặc định bật, tức nội dung có thể dùng để cải thiện mô hình trừ khi bạn tắt trong Settings, mục Data controls. Không gian làm việc Business, Enterprise, Edu được mô tả là mặc định không dùng để huấn luyện.

**Hỏi: Tắt đi thì dữ liệu bị xóa chứ?**
Đáp: Không. Tắt chỉ chặn việc dùng để huấn luyện, không xóa các cuộc trò chuyện đã lưu. Xóa một cuộc trò chuyện thì nó biến khỏi tầm nhìn của bạn, còn các trang của nhà cung cấp mô tả thời gian bản sao có thể được giữ vì lý do an toàn hoặc pháp lý.

**Hỏi: Chat tạm thời giải quyết hết chứ?**
Đáp: Một phần. Nó không hiện trong lịch sử, không tạo hay cập nhật bộ nhớ và không dùng để huấn luyện, nhưng bản sao 30 ngày ở đầu bài nghĩa là nó không phải két sắt.

**Hỏi: Có cái bẫy nào mình khó ngờ không?**
Đáp: Có, là nút phản hồi. Theo trang trợ giúp của OpenAI, nếu bạn bấm thích hoặc không thích, cả cuộc trò chuyện gắn với phản hồi đó có thể được dùng để huấn luyện kể cả khi bạn đã tắt tùy chọn chung. Với cuộc chat nhạy cảm thì đừng bấm.

**Hỏi: Tuyệt đối không nên gõ gì?**
Đáp: Hãy coi ô chat như bưu thiếp chứ không phải phong bì dán kín. Đừng gõ mật khẩu, mã xác thực một lần, cụm khôi phục ví hay khóa API. Đừng gõ số căn cước, số hộ chiếu, thẻ ngân hàng. Đừng gõ thông tin riêng của người khác, như hồ sơ bệnh án hay chuyện pháp lý của khách hàng. Đừng gõ tài liệu mật của công ty nếu tổ chức chưa duyệt công cụ và gói đó. Và đừng gõ điều gì bạn không muốn bị đọc to trong một cuộc họp. Khi cần nhờ xử lý văn bản nhạy cảm, hãy thay tên, số và địa điểm bằng ký hiệu như [KHÁCH A], [SỐ TIỀN], rồi tự điền lại thông tin thật. Thói quen này được nói kỹ hơn trong bài [dùng AI an toàn](@guide:safety).

## Câu hỏi về độ chính xác

**Hỏi: Tin được những gì nó nói không?**
Đáp: Không nên tin mù quáng. Nó có thể viết văn trôi chảy mà sai, gọi là ảo giác. Một nghiên cứu về trích dẫn thư mục do ChatGPT tạo ra, đăng ở [Scientific Reports](https://www.nature.com/articles/s41598-023-41032-5) (Walters và Wilder, 2023), tìm thấy sự bịa đặt và sai sót trong các tài liệu tham khảo; hãy đọc bài gốc để biết tỉ lệ chính xác và mô hình được thử. Điều gì quan trọng, nhất là y tế, pháp lý, tài chính, học thuật, thì phải kiểm chứng.

**Hỏi: Làm sao dễ bắt lỗi hơn?**
Đáp: Yêu cầu nó nêu nguồn, nói rõ mức chắc chắn và lập luận từng bước. Cách đặt câu có trong bài [viết prompt tốt hơn](@guide:prompts), còn cách nhận ra lỗi nằm ở bài [ảo giác của AI](@guide:hallucination).

## Câu hỏi về tài khoản và công cụ đi kèm

**Hỏi: Rủi ro tài khoản thực tế là gì?**
Đáp: Vệ sinh tài khoản cơ bản lo được phần lớn: mật khẩu mạnh và riêng, xác thực hai lớp, dùng ứng dụng hoặc trang chính thức thay vì các bản "ChatGPT miễn phí" nhái và tiện ích trình duyệt đòi đăng nhập của bạn, rà lại các trình kết nối hay ứng dụng đã cấp quyền và gỡ cái không dùng, và đăng xuất trên máy dùng chung.

**Hỏi: Prompt injection là gì?**
Đáp: Khi trợ lý đọc trang web hoặc tài liệu từ nguồn không đáng tin và còn có quyền dùng công cụ, văn bản ẩn trong đó có thể cố điều khiển nó. Hãy thận trọng khi cho một trợ lý như vậy quyền dùng công cụ, và dừng lại nếu câu trả lời bảo bạn bấm, chạy hay cài thứ gì.

## Đi sâu hơn: khớp loại dữ liệu với công tắc

"Có an toàn không" trở nên trả lời được khi bạn phân loại thứ sắp dán. Bảng dưới phản ánh trang trợ giúp OpenAI kiểm tra ngày 2026-12-02; gói và mặc định có thể đổi, hãy đọc lại.

| Loại dữ liệu | Ví dụ | Cách xử lý đề xuất |
| --- | --- | --- |
| Công khai | Một bài báo đã đăng cần tóm tắt | Chat nào cũng được, nhớ kiểm chứng kết quả |
| Cá nhân, rủi ro thấp | Bản nháp thư xin việc của chính bạn | Tắt huấn luyện hoặc dùng chat tạm thời, bỏ thông tin liên lạc |
| Dữ liệu cá nhân của người khác | Chuỗi email của khách hàng | Che trước, hoặc chỉ dùng công cụ được công ty duyệt |
| Bị quản lý hoặc bí mật | Hồ sơ bệnh án, thông tin đăng nhập, số liệu tài chính chưa công bố | Không dán vào tài khoản dùng cho người tiêu dùng |

**Biết mỗi công tắc không làm gì.** Tắt huấn luyện không phải xóa. Chat tạm thời giữ cuộc trò chuyện ngoài lịch sử và ngoài huấn luyện nhưng một bản có thể được giữ tối đa 30 ngày. Xóa một cuộc chat không đảm bảo biến mất ngay ở mọi nơi. Business, Enterprise, Edu mặc định không dùng để huấn luyện, nhưng điều đó không xóa quy định lưu giữ và quyền truy cập riêng của nơi bạn làm việc.

**Script che nhanh.** Biểu thức chính quy bắt được các dạng định danh dễ thấy trước khi bạn dán. Lưu thành `redact.py` và chạy `python3 redact.py < ban_nhap.txt`, mọi thứ chạy trên máy bạn:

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

**Những cái bẫy hay gặp:** tưởng nút phản hồi vô hại trong cuộc chat riêng tư, để bộ nhớ bật cho chủ đề công việc, cài tiện ích trình duyệt nhái có quyền đọc trang, dán cả chuỗi thư khi chỉ cần một đoạn, và che tên nhưng giữ chi tiết đủ để suy ra người (chức danh hiếm, địa điểm, số tiền đặc thù).

**Khi lời khuyên này không phù hợp.** Nếu tổ chức của bạn cấp trợ lý AI theo hợp đồng và điều khoản xử lý dữ liệu riêng, các điều khoản đó, không phải hướng dẫn mức người dùng cá nhân ở đây, quyết định bạn được dán gì. Các trợ lý khác như Claude hay Gemini có mặc định khác, và việc dùng qua API theo điều khoản riêng. Với dữ liệu thuộc diện luật bắt buộc (y tế, tài chính, dữ liệu trẻ em), che bằng script là chưa đủ; hãy hỏi bộ phận pháp chế.

## Câu hỏi cuối: vậy tôi làm gì cụ thể?

**Hỏi: Cho tôi một quy trình dễ theo.**
Đáp: Chạy qua bảy câu này trước khi bấm Enter. Có chứa chi tiết riêng tư của ai không? Thì thay đi. Có phải bí mật, khóa hay mật khẩu không? Thì đừng dán. Cuộc chat có nhạy cảm không? Dùng chat tạm thời hoặc xem cài đặt dữ liệu trước. Có đang ở cơ quan không? Theo chính sách AI của nơi đó. Mình có định hành động theo câu trả lời không? Thì kiểm chứng. Câu trả lời có bảo mình bấm, chạy, cài gì không? Dừng lại kiểm tra. Có định bấm phản hồi trong cuộc chat riêng tư không? Có lẽ bỏ qua.

Để có bản in ra được, hãy tải [danh sách kiểm tra an toàn miễn phí](@res:safety), dễ chia sẻ cho người thân, sinh viên hay một nhóm vừa bắt đầu dùng chatbot. Nếu còn đang chọn công cụ, [các công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) là điểm khởi đầu, và [hướng dẫn kỹ thuật viết prompt](@guide:prompt-engineering-guide) giúp bạn khai thác tốt mà không phải đưa dữ liệu thật vào. Kiểm chứng điều quan trọng bằng [danh sách kiểm tra thông tin AI](@res:hallucination). Về chính sách tài khoản cá nhân, NCSC của Anh cũng [khuyên đừng đưa thông tin nhạy cảm vào các mô hình công khai](https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk).

## Tóm tắt nhanh

- "ChatGPT có an toàn không" thực ra là bốn câu hỏi: quyền riêng tư, độ chính xác, bảo mật tài khoản và hành vi.
- Với gói cá nhân, nội dung có thể dùng để cải thiện mô hình trừ khi bạn tắt công tắc dữ liệu; gói doanh nghiệp được mô tả là mặc định không dùng để huấn luyện.
- Chat tạm thời và tùy chọn "Improve the model for everyone" là hai công tắc riêng, và nút phản hồi có tác động riêng.
- Không dán mật khẩu, khóa, số định danh hay thông tin riêng của người khác.
- Luôn kiểm chứng câu trả lời quan trọng, và bảo vệ tài khoản bằng mật khẩu mạnh cùng xác thực hai lớp.

## Câu hỏi thường gặp

### ChatGPT có đọc và lưu cuộc trò chuyện của tôi không?

Cuộc trò chuyện thường được lưu trong lịch sử tài khoản để bạn quay lại, trừ khi dùng chat tạm thời. Việc nội dung có được dùng để huấn luyện hay không phụ thuộc vào loại tài khoản và cài đặt. Hãy xem trang Data controls của OpenAI để biết chính sách hiện hành.

### Tắt lịch sử trò chuyện có xóa dữ liệu của tôi không?

Không nhất thiết. Theo tài liệu của OpenAI, tắt tùy chọn cải thiện mô hình không xóa hay ẩn các cuộc trò chuyện đã lưu. Chat tạm thời không hiện trong lịch sử nhưng vẫn có thể được giữ tối đa 30 ngày vì mục đích an toàn.

### ChatGPT có đọc được tệp và mật khẩu trên máy tôi không?

Nó chỉ làm việc với thứ bạn tải lên hoặc dán vào cuộc trò chuyện, hay các trình kết nối bạn đã chủ động bật. Nó không tự thấy thiết bị hay mật khẩu đã lưu của bạn, nên đừng bao giờ dán mật khẩu hoặc bí mật vào ô chat.

### Bản trả phí có an toàn hơn bản miễn phí không?

Gói cá nhân trả phí và gói doanh nghiệp là hai thứ khác nhau. OpenAI mô tả các không gian Business, Enterprise, Edu mặc định không dùng để huấn luyện, còn gói cá nhân phụ thuộc cài đặt dữ liệu của bạn. Hãy xem trang của gói đó thay vì cho rằng trả tiền là tự đổi quyền riêng tư.

### Có dùng ChatGPT cho tài liệu công việc được không?

Chỉ khi nơi bạn làm việc cho phép. Nhiều tổ chức có công cụ, gói và quy tắc riêng về dữ liệu mật. Nếu không chắc, hãy hỏi bộ phận CNTT hoặc pháp chế trước khi dán bất kỳ tài liệu nào của khách hàng hay công ty.
