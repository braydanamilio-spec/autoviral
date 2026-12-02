---
id: is-chatgpt-safe
title: ChatGPT có an toàn không? Điều gì xảy ra sau khi bấm Enter
description: ChatGPT có an toàn không? Hiểu hành trình tin nhắn của bạn, cách tắt dùng dữ liệu huấn luyện, chat tạm thời và những thông tin tuyệt đối không nên gõ vào.
date: 2026-12-11
publish_at: 2026-12-11T01:00
order: 109
category: basics
tags: an toàn AI|quyền riêng tư|ChatGPT
tagkeys: ai-safety|privacy|chatgpt
flow: Bạn gõ tin nhắn>Gửi đến máy chủ>Mô hình tạo câu trả lời>Lưu trong lịch sử>Có thể dùng để cải thiện mô hình
glance: Rủi ro chính=Dữ liệu bạn tự nhập vào|Kiểm soát=Cài đặt dữ liệu, chat tạm thời|Nguyên tắc=Không nhập thứ bạn không muốn lộ
anchors: ChatGPT có an toàn không|ChatGPT an toàn|dùng ChatGPT an toàn|quyền riêng tư khi dùng ChatGPT
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;NCSC: ChatGPT và các mô hình ngôn ngữ lớn, rủi ro là gì|https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk;;Google Developers: Introduction to Large Language Models|https://developers.google.com/machine-learning/crash-course/llm
related: safety, hallucination, best-free-ai-tools, prompt-engineering-guide
value: A data-classification decision table plus a small runnable redaction script (emails, phone numbers, ID and card numbers, API keys) to run before pasting text into any chatbot, and an honest list of what such masking cannot catch.
level: Người mới
verified: 2026-12-02
---

Minh, một nhân viên văn phòng, đang soạn báo cáo thì dừng lại trước một câu hỏi: nếu mình dán đoạn hợp đồng này vào ChatGPT, nó đi đâu? Anh gõ nửa chừng rồi xóa, vì không chắc. Câu hỏi "**ChatGPT có an toàn không**" nghe đơn giản nhưng câu trả lời trung thực là: tùy bạn gõ gì, dùng loại tài khoản nào và đã chỉnh cài đặt ra sao.

Để trả lời sáng suốt, hãy đi theo hành trình của một tin nhắn từ lúc bạn bấm Enter. Khi hiểu từng chặng, bạn sẽ biết rủi ro nằm ở đâu, chỗ nào đã có công tắc để kiểm soát và chỗ nào chỉ có thể tự cẩn thận. Bài viết này dựa trên tài liệu trợ giúp chính thức của OpenAI và khuyến nghị của cơ quan an ninh mạng Anh ([NCSC](https://www.ncsc.gov.uk/blog-post/chatgpt-and-large-language-models-whats-the-risk)). Chính sách có thể đổi, nên hãy đối chiếu với trang gốc.

## Hành trình của một tin nhắn

1. **Trình duyệt hoặc ứng dụng gửi tin nhắn đến máy chủ của nhà cung cấp.** Văn bản của bạn rời khỏi máy và đến hạ tầng của họ. Nghĩa là nó không còn chỉ nằm trong tay bạn.
2. **Mô hình xử lý và tạo câu trả lời.** Mô hình ngôn ngữ (xem [giới thiệu của Google](https://developers.google.com/machine-learning/crash-course/llm)) chia văn bản thành token, dự đoán từng phần của câu trả lời rồi gửi lại. Bạn có thể xem giải thích ở bài [token là gì](@guide:tokens).
3. **Cuộc trò chuyện được lưu trong lịch sử** của tài khoản, trừ khi bạn dùng chế độ không lưu. Bạn nhìn lại được nó ở thanh bên.
4. **Tùy cài đặt và loại tài khoản, nội dung có thể được dùng để cải thiện mô hình.** Đây là chặng khiến nhiều người lo nhất, và cũng là chặng bạn có công tắc để chỉnh.
5. **Một số trường hợp nội dung có thể được con người xem xét**, chẳng hạn vì lý do an toàn hoặc khi bạn gửi phản hồi. Chi tiết nằm ở chính sách của nhà cung cấp.

## Những gì tài liệu chính thức nói

Theo trang [Data controls in ChatGPT của OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) (kiểm tra ngày 2026-12-02):

- Với tài khoản cá nhân (Free, Plus, Pro), tùy chọn "Improve the model for everyone" mặc định bật. Tắt đi thì các cuộc trò chuyện sẽ không dùng để huấn luyện, nhưng việc đó **không xóa** các cuộc trò chuyện đã lưu.
- Gửi phản hồi bằng nút thích hoặc không thích có thể khiến toàn bộ cuộc trò chuyện liên quan đủ điều kiện được dùng để huấn luyện, kể cả khi bạn đã tắt tùy chọn.
- Chat tạm thời (Temporary Chat) không hiện trong lịch sử, không tạo hay cập nhật bộ nhớ và không dùng để cải thiện mô hình, nhưng có thể được giữ tối đa 30 ngày vì mục đích an toàn.
- Không gian làm việc loại Business, Enterprise, Edu theo mặc định không dùng nội dung để huấn luyện mô hình, và tổ chức có thể đặt chính sách lưu giữ riêng.

Đây là bản tóm tắt, không thay cho trang gốc. Nếu bạn dùng ChatGPT qua công ty, hãy hỏi bộ phận CNTT xem công ty cấp loại tài khoản nào và có quy định gì.

## Rủi ro thật sự nằm ở đâu

Phần lớn sự cố không đến từ "ChatGPT bị tin tặc tấn công" mà đến từ cách người dùng sử dụng. Cơ quan NCSC của Anh khuyên không đưa thông tin nhạy cảm vào truy vấn gửi cho các mô hình ngôn ngữ công khai, và nên giả định rằng câu hỏi của bạn có thể bị lộ hoặc bị đọc. Các nhóm rủi ro chính gồm:

### Dữ liệu bạn tự nhập

Thông tin cá nhân, hợp đồng, mã nguồn nội bộ, dữ liệu khách hàng, mật khẩu hay khóa API đều không nên dán vào chatbot công khai. Nếu một thứ gây rắc rối khi bị công khai, đừng gõ nó vào.

### Câu trả lời sai nhưng nghe rất tự tin

Mô hình có thể bịa chi tiết, trích dẫn không tồn tại hoặc sai về luật, y tế, tài chính. Đây là vấn đề về độ tin cậy, không phải quyền riêng tư, nhưng cũng là một dạng "không an toàn". Hãy đọc [bài về ảo giác của AI](@guide:hallucination) và dùng [danh sách kiểm tra thông tin AI](@res:hallucination) để kiểm chứng.

### Tài khoản và tiện ích bên ngoài

Mật khẩu yếu, dùng chung tài khoản, hoặc cài tiện ích trình duyệt "ChatGPT miễn phí" lạ có thể lộ cuộc trò chuyện của bạn. Hãy dùng ứng dụng chính thức, bật xác thực hai lớp nếu có và cẩn trọng với các liên kết lạ.

### Nội dung do người khác đưa vào

Khi bạn dán một trang web hay tệp của người lạ vào để tóm tắt, nội dung đó có thể chứa chỉ dẫn ẩn nhằm đánh lừa mô hình. Với việc quan trọng, hãy đọc kết quả với tâm thế phản biện.

## Bảng: nên và không nên gõ gì

| Có thể gõ khá yên tâm | Nên che hoặc tránh |
| --- | --- |
| Câu hỏi kiến thức phổ thông | Số căn cước, hộ chiếu, số thẻ ngân hàng |
| Văn bản công khai cần tóm tắt | Hợp đồng, tài liệu mật của công ty |
| Ý tưởng viết lách đã bỏ tên thật | Mật khẩu, khóa API, mã nguồn nội bộ |
| Dữ liệu mẫu giả để học công thức | Hồ sơ bệnh án, thông tin khách hàng thật |

## Năm bước để dùng ChatGPT an toàn hơn

1. **Vào cài đặt dữ liệu** và xem tùy chọn cho phép dùng cuộc trò chuyện để cải thiện mô hình. Tắt đi nếu bạn không muốn.
2. **Dùng chat tạm thời** cho những câu hỏi bạn không muốn lưu trong lịch sử, nhớ rằng nó vẫn có thể được giữ ngắn hạn vì an toàn.
3. **Che thông tin định danh** trước khi dán: thay tên thật bằng "Khách A", số tiền thật bằng số mẫu khi chỉ cần cấu trúc.
4. **Kiểm chứng điều quan trọng** bằng nguồn gốc, đặc biệt là số liệu, luật và lời khuyên chuyên môn.
5. **Dọn lịch sử định kỳ** và kiểm tra quy định của nơi làm việc trước khi dùng cho dữ liệu công ty.

## Đi sâu hơn: phân loại dữ liệu và che trước khi dán

**Khung quyết định theo loại dữ liệu.** Thay vì hỏi chung chung "an toàn không", hãy hỏi "loại dữ liệu này cho phép đi đâu":

| Loại dữ liệu | Cách xử lý hợp lý |
| --- | --- |
| Công khai (bài báo, tài liệu đã đăng) | Dán thoải mái, nhớ kiểm chứng kết quả |
| Nội bộ nhưng không nhạy cảm | Chỉ dùng tài khoản công ty cấp, theo quy định của công ty |
| Cá nhân, khách hàng, hợp đồng | Che định danh trước, hoặc dùng công cụ được công ty duyệt |
| Mật khẩu, khóa API, bệnh án, số thẻ | Không bao giờ dán |

Lý do tài khoản quan trọng: theo trang trợ giúp của OpenAI, không gian làm việc Business, Enterprise, Edu mặc định không dùng nội dung để huấn luyện, còn tài khoản cá nhân thì mặc định cho phép. Cùng một đoạn văn, hai loại tài khoản cho hai mức rủi ro khác nhau.

**Script che nhanh (Python 3, chạy trên máy bạn, không gửi gì đi đâu):**

```python
# redact.py - che thông tin dễ nhận ra trước khi dán vào chatbot
# Dùng: python3 redact.py < ban_nhap.txt
import re, sys

RULES = [
    (r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]"),
    (r"sk-[A-Za-z0-9_-]{16,}", "[API_KEY]"),               # dạng khóa phổ biến, chỉnh theo nhà cung cấp của bạn
    (r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)", "[SO_THE]"),       # số thẻ 13-19 chữ số
    (r"(?<!\d)\d{12}(?!\d)", "[SO_DINH_DANH]"),             # dãy 12 chữ số (ví dụ căn cước)
    (r"(?<!\d)(?:\+84|0)\d{9}(?!\d)", "[SDT]"),            # số điện thoại Việt Nam
]

text = sys.stdin.read()
for pattern, label in RULES:
    text = re.sub(pattern, label, text)
print(text)
```

Script chỉ bắt các mẫu có định dạng cố định. Nó **không** bắt tên người, tên công ty, địa chỉ hay một câu như "dự án X sắp thâu tóm Y", nên bạn vẫn phải đọc lại bằng mắt.

**Lỗi hay gặp:**

- Tin rằng tắt "Improve the model" là xong. Nó không xóa chat đã lưu, và phản hồi thích/không thích có thể khiến cuộc trò chuyện đó được dùng để huấn luyện.
- Che tên nhưng giữ chi tiết đủ để suy ra người (chức danh hiếm, địa điểm, số tiền đặc thù).
- Dán đoạn văn từ web lạ rồi làm theo kết quả mà không đọc lại, vì nội dung đó có thể chứa chỉ dẫn ẩn.
- Dùng tiện ích trình duyệt không rõ nguồn gốc có quyền đọc trang.

**Khi lời khuyên này không phù hợp:** nếu công ty bạn có hợp đồng và quy định riêng cho công cụ AI, quy định đó thắng bài này. Nếu dữ liệu thuộc diện luật bắt buộc (y tế, tài chính, dữ liệu trẻ em), che bằng script không đủ; hãy hỏi bộ phận pháp chế.

Nhiều thói quen hơn có trong bài [dùng AI an toàn](@guide:safety). Nếu muốn một bản tóm tắt in ra được, hãy tải [danh sách kiểm tra an toàn miễn phí](@res:safety) ở cuối bài.

## Còn các chatbot khác thì sao?

Cùng nguyên tắc áp dụng cho Claude, Gemini và các công cụ khác. Mỗi nhà cung cấp có cài đặt dữ liệu, thời gian lưu giữ và chính sách riêng, và chúng thay đổi theo thời gian. Đừng giả định rằng công cụ này giống công cụ kia. Khi thử công cụ mới, hãy tìm trang trợ giúp về dữ liệu của họ trước, và xem thêm [các công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) để biết có những lựa chọn nào. Với việc nhập liệu, bạn cũng nên học cách [viết prompt](@guide:prompt-engineering-guide) mà không cần đưa dữ liệu thật vào.

Câu trả lời cho Minh là: anh không dán nguyên hợp đồng. Anh xóa tên các bên và số tiền, chỉ hỏi về cấu trúc điều khoản, rồi tự đối chiếu với bản thật. Cách làm đó vừa tiện vừa hạn chế rủi ro.

## Tóm tắt nhanh

- ChatGPT không "tự nhiên nguy hiểm" hay "tuyệt đối an toàn". Mức rủi ro phụ thuộc vào dữ liệu bạn nhập và cài đặt bạn chọn.
- Tin nhắn của bạn được gửi đến máy chủ của nhà cung cấp và thường được lưu trong lịch sử.
- Tắt tùy chọn cải thiện mô hình không xóa cuộc trò chuyện đã lưu, và chat tạm thời vẫn có thể được giữ ngắn hạn vì an toàn.
- Không nhập thông tin nhạy cảm, bí mật công ty, mật khẩu hay khóa API.
- Luôn kiểm chứng câu trả lời quan trọng vì mô hình có thể sai.

## Câu hỏi thường gặp

### ChatGPT có đọc và lưu cuộc trò chuyện của tôi không?

Cuộc trò chuyện thường được lưu trong lịch sử tài khoản, trừ khi bạn dùng chat tạm thời. Việc nội dung có được dùng để huấn luyện hay không phụ thuộc vào loại tài khoản và cài đặt của bạn. Hãy xem trang Data Controls của OpenAI để biết chính sách hiện hành.

### Tắt lịch sử trò chuyện có xóa dữ liệu của tôi không?

Không nhất thiết. Theo tài liệu của OpenAI, tắt tùy chọn cải thiện mô hình không xóa hay ẩn các cuộc trò chuyện đã lưu. Chat tạm thời không hiện trong lịch sử nhưng vẫn có thể được giữ tối đa 30 ngày vì mục đích an toàn.

### Có nên nhập thông tin công ty vào ChatGPT không?

Chỉ khi công ty cho phép và bạn dùng loại tài khoản được duyệt. Nếu không chắc, hãy giả định đó là thông tin không được đưa ra ngoài và hỏi bộ phận CNTT hoặc pháp chế trước.

### ChatGPT có bị hack không?

Mọi dịch vụ trực tuyến đều có rủi ro, nhưng sự cố thường gặp hơn là lộ tài khoản do mật khẩu yếu hoặc tiện ích giả mạo. Hãy dùng mật khẩu riêng, bật xác thực hai lớp nếu có và chỉ dùng ứng dụng chính thức.

### Trẻ em có dùng ChatGPT an toàn được không?

Hãy kiểm tra độ tuổi tối thiểu và điều khoản của dịch vụ, và có người lớn đồng hành. Trẻ cần được hướng dẫn không chia sẻ thông tin cá nhân và biết rằng câu trả lời của AI có thể sai.
