---
id: ai-privacy-checklist
title: Bảo mật dữ liệu khi dùng AI: rà soát tài khoản trong 10 phút
description: Bảo mật dữ liệu khi dùng AI: danh sách rà soát 10 phút cho ChatGPT, Claude, Gemini về lịch sử trò chuyện, huấn luyện mô hình, quyền truy cập và thói quen.
date: 2026-12-28
publish_at: 2026-12-28T01:00
order: 126
category: basics
tags: bảo mật dữ liệu|quyền riêng tư|dùng AI an toàn
tagkeys: ai-privacy|data-security|safe-use
flow: Liệt kê tài khoản AI>Xem cài đặt dữ liệu>Tắt quyền không cần>Xóa dữ liệu cũ>Đặt quy tắc dán dữ liệu
glance: Thời gian=Khoảng 10 phút|Áp dụng cho=ChatGPT, Claude, Gemini|Kết quả=Danh sách cài đặt đã rà soát
anchors: bảo mật dữ liệu khi dùng AI|quyền riêng tư khi dùng AI|bảo mật dữ liệu AI|dữ liệu cá nhân khi dùng AI
sources: OpenAI - Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Anthropic - How do I change my privacy settings|https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings;;Google - Gemini Apps Activity|https://support.google.com/gemini/answer/13278892;;NIST - AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, is-chatgpt-safe, best-free-ai-tools
level: Người mới bắt đầu
value: A risk table separating account takeover, training use, retention and injection, plus a runnable local redaction script for Vietnamese phone numbers, emails and 12-digit IDs.
verified: 2026-12-02
---

Tối chủ nhật, anh Dũng mở lại lịch sử ChatGPT để tìm một đoạn email cũ và giật mình. Trong hàng chục cuộc trò chuyện có bảng lương nhóm, một đoạn hợp đồng với khách, thậm chí cả ảnh chụp giấy tờ anh nhờ AI "đọc giúp". Anh chưa từng nghĩ mình đã đưa nhiều thứ nhạy cảm đến vậy. Điều anh cần không phải bỏ AI, mà là một buổi rà soát ngắn.

Bài này là bản hướng dẫn **bảo mật dữ liệu khi dùng AI** trong khoảng mười phút, dành cho những tài khoản bạn đã có. Mình không yêu cầu bạn cài thêm công cụ nào. Bạn chỉ cần mở phần cài đặt, kiểm tra vài mục và đặt ra vài quy tắc cho chính mình. Giao diện các ứng dụng thay đổi thường xuyên, vì vậy hãy xem mỗi bước là "tìm mục tương đương" nếu tên gọi khác đi.

## Dữ liệu của bạn đi đâu khi bạn gõ vào chatbot

Khi bạn gửi một tin nhắn, nội dung được gửi đến máy chủ của nhà cung cấp để mô hình xử lý. Từ đó có bốn câu hỏi bạn nên biết trả lời:

- **Lưu bao lâu?** Lịch sử có hiện trong tài khoản của bạn và có thể được giữ thêm một thời gian vì lý do vận hành hoặc an toàn.
- **Có dùng để cải thiện mô hình không?** Nhiều dịch vụ cho người dùng cá nhân có công tắc cho việc này, mặc định có thể khác nhau tùy sản phẩm và thời điểm.
- **Ai có thể xem?** Nhân viên được ủy quyền hoặc người đánh giá có thể xem một số nội dung trong điều kiện nhất định, tùy chính sách.
- **Ai quản lý tài khoản?** Tài khoản công việc hoặc trường học thường do quản trị viên điều khiển cài đặt dữ liệu, không phải bạn.

Mình không nêu con số cụ thể về thời gian lưu cho từng dịch vụ vì chúng thay đổi. Hãy đọc trang trợ giúp hiện hành của từng nhà cung cấp: [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt), [Anthropic](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings) và [Google Gemini](https://support.google.com/gemini/answer/13278892).

## Bước 1: Liệt kê tài khoản AI bạn đang có

1. Mở trình quản lý mật khẩu hoặc hộp thư, tìm email chào mừng từ các dịch vụ AI.
2. Ghi ra: dịch vụ, email đăng ký, tài khoản cá nhân hay công việc.
3. Xóa hoặc đóng những tài khoản bạn không còn dùng, vì mỗi tài khoản cũ là một nơi còn dữ liệu.
4. Bật xác thực hai bước cho tài khoản nào hỗ trợ, và dùng mật khẩu riêng cho từng nơi.

Đây là bước nhàm chán nhưng cho hiệu quả lớn nhất, vì một tài khoản bị chiếm quyền sẽ lộ toàn bộ lịch sử trò chuyện.

## Bước 2: Xem cài đặt dữ liệu của từng dịch vụ

Mỗi nhà cung cấp đặt tên khác nhau. Bảng sau mô tả những mục cần tìm theo trang trợ giúp công khai của họ tại thời điểm viết, bạn hãy đối chiếu với giao diện thực tế.

| Dịch vụ | Mục cần tìm | Điều cần kiểm tra |
| --- | --- | --- |
| ChatGPT | Settings, rồi Data Controls | Công tắc "Improve the model for everyone", cùng chế độ Temporary Chat cho cuộc trò chuyện không lưu vào lịch sử |
| Claude | Settings, rồi Privacy | Công tắc cho phép dùng cuộc trò chuyện để cải thiện mô hình (tên mục có thể thay đổi) và các chế độ riêng tư của ứng dụng nếu có |
| Gemini | Gemini Apps Activity | Bật hoặc tắt hoạt động, thời gian tự động xóa, kiểm soát các ứng dụng được kết nối |

Một vài lưu ý rút ra từ trang trợ giúp của các hãng:

- Tắt công tắc cải thiện mô hình thường áp dụng cho các cuộc trò chuyện mới. Dữ liệu đã dùng trước đó có thể không được rút lại, như Anthropic nêu về dữ liệu đã nằm trong quá trình huấn luyện.
- Trò chuyện tạm thời hoặc ẩn danh có thể không xuất hiện trong lịch sử, nhưng vẫn có thể được giữ trong thời gian ngắn vì lý do an toàn hoặc vận hành. Hãy đọc kỹ mô tả của từng hãng thay vì cho rằng "không lưu là biến mất ngay".
- Với tài khoản Google Workspace hoặc trường học, quản trị viên có thể quyết định cài đặt hoạt động Gemini.
- Các gói doanh nghiệp thường có điều khoản dữ liệu khác với gói cá nhân. OpenAI, chẳng hạn, mô tả riêng chính sách cho gói Business và Enterprise.

## Bước 3: Rà soát kết nối và quyền truy cập

Nhiều trợ lý cho phép kết nối với email, lịch, ổ đĩa hoặc ứng dụng nhắn tin. Càng nhiều quyền, càng nhiều dữ liệu có thể bị đọc, và càng nhiều đường để một chỉ dẫn độc hại đi vào. Hãy kiểm tra:

- Những ứng dụng, tiện ích mở rộng hoặc plugin nào đang được cấp quyền, bỏ cái bạn không dùng.
- Quyền đọc hay quyền ghi, ưu tiên quyền chỉ đọc nếu có thể.
- Tiện ích trình duyệt AI: chúng có thể đọc nội dung các trang bạn đang xem, nên chỉ cài từ nguồn đáng tin.
- Quyền truy cập micro, camera và ảnh trên điện thoại cho ứng dụng AI.

Khi một trợ lý có khả năng hành động như gửi thư hay sửa file, hãy giữ bước xác nhận của bạn. Bài [AI agent là gì](@guide:agents) giải thích vì sao rủi ro tăng khi AI có quyền hành động.

## Bước 4: Dọn lịch sử cũ

1. Mở danh sách cuộc trò chuyện, xem nhanh và xóa những cuộc có thông tin nhạy cảm.
2. Dùng tùy chọn tự động xóa nếu dịch vụ có, ví dụ Gemini cho phép chọn khoảng thời gian tự xóa hoạt động.
3. Với các file đã tải lên, kiểm tra có mục quản lý tệp để xóa không.
4. Nếu cần xóa toàn bộ, tìm tùy chọn xóa dữ liệu hoặc xuất dữ liệu trong phần cài đặt tài khoản, rồi đọc kỹ thông báo vì có thể không hoàn tác được.

## Bước 5: Đặt quy tắc "đừng dán cái này"

Cài đặt chỉ giúp một phần. Thói quen mới là lớp bảo vệ chính. Hãy dán ba cột này lên màn hình hoặc ghi vào ghi chú:

- **Không dán**: mật khẩu, mã OTP, số thẻ, số căn cước, khóa API, dữ liệu sức khỏe của người khác, hợp đồng có điều khoản bảo mật.
- **Ẩn danh trước khi dán**: thay tên khách bằng "Khách A", xóa số điện thoại, địa chỉ, mã đơn hàng thật, rồi mới nhờ AI soạn thảo.
- **Dán được**: văn bản công khai, nháp không nhạy cảm, câu hỏi chung.

Nếu công ty bạn có chính sách dùng AI, hãy làm theo chính sách đó trước tiên. Nếu chưa có, hãy hỏi bộ phận IT hoặc quản lý trước khi đưa dữ liệu khách hàng vào công cụ cá nhân. Bạn có thể đọc thêm trong [dùng AI an toàn](@guide:safety) và bài [ChatGPT có an toàn không](@guide:is-chatgpt-safe).

## Đừng quên rủi ro ngoài quyền riêng tư

Bảo mật không chỉ là chuyện ai thấy dữ liệu của bạn. Câu trả lời của AI cũng có thể sai, và nếu bạn đưa nó vào tài liệu chính thức mà không kiểm tra thì rủi ro nằm ở chính bạn. Hãy đọc [AI bịa thông tin](@guide:hallucination) để nắm cách kiểm tra, và xem [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) để cân nhắc điều khoản dữ liệu trước khi chọn công cụ mới. [Khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework) là tài liệu tham khảo cho doanh nghiệp muốn có quy trình bài bản hơn.

## Đi sâu hơn: mô hình rủi ro và script ẩn danh trước khi dán

### Bốn kiểu rủi ro, mức xử lý khác nhau

| Rủi ro | Ví dụ | Cách giảm hợp lý |
| --- | --- | --- |
| Chiếm tài khoản | Mật khẩu bị lộ, lịch sử bị đọc | Xác thực hai bước, mật khẩu riêng |
| Dữ liệu dùng để huấn luyện | Nội dung trò chuyện mới | Tắt công tắc cải thiện mô hình, dùng trò chuyện tạm thời |
| Lưu giữ vì vận hành, an toàn | Trò chuyện tạm thời vẫn được giữ ngắn hạn | Không dán dữ liệu nhạy cảm dù đã tắt các công tắc |
| Chỉ dẫn độc hại qua kết nối | Trang web, email chứa lệnh giấu | Giảm quyền kết nối, giữ bước xác nhận của người |

Theo trang trợ giúp hiện hành (kiểm tra ngày 2026-12-02), ChatGPT cho biết cuộc trò chuyện tạm thời có thể được giữ tới 30 ngày vì an toàn, còn Gemini mặc định tự xóa hoạt động cũ hơn 18 tháng và cho đổi sang 3 hoặc 36 tháng. Các mức này đổi theo thời gian, nên hãy xem lại trang gốc.

### Script ẩn danh đơn giản (Python 3, chạy tại máy bạn)

Nó thay email, số điện thoại Việt Nam và số 12 chữ số (như số căn cước) bằng nhãn trước khi bạn dán vào chatbot. Nó không bắt được tên người hay địa chỉ, nên bạn vẫn phải đọc lại.

```python
import re, sys
RULES = [
    (r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "[EMAIL]"),
    (r"(?<!\d)(?:\+84|0)(?:[\s.-]?\d){9}(?!\d)", "[SDT]"),
    (r"(?<!\d)\d{12}(?!\d)", "[SO_12_CHU_SO]"),
]
text = sys.stdin.read()
for pattern, label in RULES:
    text = re.sub(pattern, label, text)
print(text)
```

Dùng: `python3 an_danh.py < ban_nhap.txt`. Thử trên một đoạn giả trước khi tin vào nó.

### Lỗi thường gặp

- Ẩn tên khách nhưng để nguyên mã đơn hàng cho phép tra ngược.
- Tải ảnh chụp giấy tờ lên chỉ để "đọc giúp".
- Tưởng tài khoản công ty là riêng tư, trong khi quản trị viên có thể có quyền xem theo chính sách.

**Khi nào lời khuyên này không áp dụng:** nếu công ty bạn đã có công cụ AI được phê duyệt với hợp đồng xử lý dữ liệu riêng, hãy theo chính sách đó, nó có thể khác các mô tả cho tài khoản cá nhân ở trên. Và với dữ liệu chịu quy định chặt (y tế, tài chính), đừng dựa vào script này.

Nếu bạn muốn một bản in sẵn để tick từng mục, hãy tải [checklist dùng AI an toàn](@res:safety) rồi dành mười phút cho mỗi tài khoản. Sau đó, đặt nhắc nhở ba tháng một lần để rà lại.

## Tóm tắt nhanh

- Liệt kê tài khoản AI, đóng cái không dùng và bật xác thực hai bước.
- Tìm công tắc cải thiện mô hình và chế độ trò chuyện tạm thời trong cài đặt của từng dịch vụ.
- Kiểm tra các kết nối với email, ổ đĩa, tiện ích mở rộng và bỏ quyền không cần.
- Xóa lịch sử cũ nhạy cảm và dùng tính năng tự động xóa nếu có.
- Quy tắc quan trọng nhất: ẩn danh hoặc không dán dữ liệu nhạy cảm.
- Cài đặt thay đổi theo thời gian, nên hãy rà lại định kỳ.

## Câu hỏi thường gặp

### Tắt "cải thiện mô hình" thì dữ liệu của tôi có an toàn tuyệt đối không?

Không. Tắt công tắc này thường chỉ ngăn nội dung mới được dùng để huấn luyện, còn dữ liệu vẫn có thể được lưu tạm thời để vận hành hoặc an toàn theo chính sách của nhà cung cấp. Hãy xem công tắc là một lớp bảo vệ chứ không phải lá chắn tuyệt đối.

### Trò chuyện tạm thời hay ẩn danh có thực sự không lưu gì không?

Chúng thường không xuất hiện trong lịch sử và không dùng để huấn luyện theo mô tả của các hãng, nhưng có thể được giữ một thời gian ngắn vì lý do an toàn. Thời hạn cụ thể thay đổi, vì vậy hãy xem trang trợ giúp hiện hành của dịch vụ bạn dùng.

### Có nên dùng tài khoản công ty để hỏi AI việc cá nhân không?

Không nên. Tài khoản công việc có thể do quản trị viên quản lý và có thể bị xem lại theo chính sách công ty. Hãy tách riêng việc cá nhân và việc công việc.

### Làm sao nhờ AI xử lý tài liệu có thông tin khách hàng mà vẫn an toàn?

Ẩn danh trước khi dán: thay tên, số điện thoại, địa chỉ bằng ký hiệu chung. Nếu tài liệu bắt buộc phải giữ nguyên, hãy hỏi bộ phận IT xem công ty có công cụ AI được phê duyệt với điều khoản dữ liệu phù hợp không.

### Bao lâu nên rà soát lại cài đặt?

Khoảng ba tháng một lần, hoặc ngay khi dịch vụ thông báo thay đổi điều khoản hay chính sách quyền riêng tư. Các hãng cập nhật cài đặt khá thường xuyên nên việc rà soát định kỳ rất đáng làm.
