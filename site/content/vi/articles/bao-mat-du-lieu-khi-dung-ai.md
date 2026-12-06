---
id: ai-privacy-checklist
title: Bảo mật dữ liệu khi dùng AI: rà soát tài khoản trong 10 phút
description: Bảo mật dữ liệu khi dùng AI: danh sách rà soát 10 phút cho ChatGPT, Claude, Gemini về lịch sử trò chuyện, huấn luyện mô hình, quyền truy cập và thói quen.
date: 2027-01-15
publish_at: 2027-01-15T01:00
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
value: Bảng rủi ro phân biệt chiếm tài khoản, dùng dữ liệu để huấn luyện, lưu giữ dữ liệu và injection, cùng script che dữ liệu cục bộ chạy được cho số điện thoại, email và số định danh 12 chữ số của Việt Nam.
verified: 2026-12-02
format: checklist
opening: myth
---

Có một niềm tin quen thuộc: "mình tắt huấn luyện rồi nên cuộc trò chuyện là riêng tư." Tắt công tắc cải thiện mô hình chỉ ảnh hưởng đến việc các cuộc trò chuyện *sau này* có được dùng hay không. Nó không xóa những cuộc đã lưu, không ẩn chúng khỏi mọi hệ thống và không bảo vệ tài khoản khi người khác đăng nhập được. Bài này là checklist **bảo mật dữ liệu khi dùng AI** để rà soát trong khoảng mười phút cho những tài khoản bạn đã có, chia nhóm để bạn đánh dấu từng mục. Giao diện thay đổi thường xuyên, vì vậy hãy coi tên mục là từ khóa để tìm, và đối chiếu với trang trợ giúp hiện hành của nhà cung cấp.

Không cài đặt nào khiến việc chia sẻ dữ liệu nhạy cảm hết rủi ro. Cách bảo vệ quyền riêng tư tốt nhất vẫn là đừng dán thứ gì mà bạn không chấp nhận được nếu bị lộ. Tư duy này nằm trong [dùng AI an toàn](@guide:safety) và bài [ChatGPT có an toàn không](@guide:is-chatgpt-safe).

## Danh sách rà soát

Hẹn giờ mười phút và đi qua từng nhóm cho mọi trợ lý bạn dùng.

### Nhóm 1: Tài khoản

- [ ] Tôi biết đây là tài khoản cá nhân, công việc hay trường học. Gói doanh nghiệp thường theo điều khoản riêng và quản trị viên có thể kiểm soát một số cài đặt.
- [ ] Tôi đã đóng các tài khoản AI không còn dùng (liệt kê qua hộp thư hoặc trình quản lý mật khẩu).
- [ ] Mỗi tài khoản có mật khẩu riêng, mạnh, và đã bật xác thực hai bước.
- [ ] Tôi đã gỡ các liên kết chia sẻ không còn cần.
- [ ] Tôi đã xem lại ứng dụng, plugin, tiện ích trình duyệt được cấp quyền và bỏ cái không dùng; ưu tiên quyền chỉ đọc.
- [ ] Tôi đã xem quyền micro, camera, ảnh trên điện thoại của ứng dụng AI.

### Nhóm 2: Huấn luyện và bộ nhớ

- [ ] Tôi đã tìm công tắc "cải thiện mô hình" và chọn có chủ đích.
- [ ] Tôi đã tìm cài đặt bộ nhớ (memory) và quyết định có muốn cá nhân hóa giữa các cuộc trò chuyện không.
- [ ] Tôi biết chế độ trò chuyện tạm thời hoặc ẩn danh nằm ở đâu và dùng nó cho câu hỏi nhạy cảm một lần.

### Nhóm 3: Lịch sử

- [ ] Tôi đã quyết định lịch sử giữ bao lâu và bật tự động xóa nếu dịch vụ có.
- [ ] Tôi đã xóa các cuộc trò chuyện cũ chứa thông tin cá nhân.
- [ ] Tôi đã xem mục quản lý tệp để xóa các tệp từng tải lên.
- [ ] Tôi hiểu xóa một cuộc trò chuyện nghĩa là nó biến mất khỏi tầm nhìn của tôi, chưa chắc biến mất khỏi mọi nơi cùng lúc.

### Nhóm 4: Thói quen

- [ ] Tôi đã viết danh sách "không dán": mật khẩu, mã OTP, số thẻ, số căn cước, API key, dữ liệu sức khỏe của người khác, hợp đồng có điều khoản bảo mật.
- [ ] Tôi ẩn danh tên, số điện thoại, địa chỉ, mã đơn hàng trước khi dán (script ở phần dưới).
- [ ] Tôi chỉ dán đoạn cần thiết, không dán cả tệp.
- [ ] Với việc ở công ty, tôi làm theo chính sách dùng AI của công ty trước.
- [ ] Tôi đặt nhắc nhở ba tháng một lần để rà lại.

## Cài đặt nằm ở đâu theo từng dịch vụ

Tên mục lấy từ trang trợ giúp của các hãng tại thời điểm viết; các mục này từng bị đổi tên.

| Dịch vụ | Mục cần tìm | Trang trợ giúp nói gì | Nguồn |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data Controls | Với gói cá nhân Free, Plus, Pro, việc chia sẻ để cải thiện mô hình mặc định bật; tắt "Improve the model for everyone" mà vẫn giữ lịch sử. Bộ nhớ là công tắc riêng. Temporary Chat không vào lịch sử, bộ nhớ hay cải thiện mô hình, nhưng có thể được giữ tới 30 ngày vì an toàn. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Settings, Privacy | Với gói cá nhân, bạn chọn có cho phép cuộc trò chuyện dùng để cải thiện Claude hay không (tên mục có thể đổi). Gói công việc và API theo điều khoản riêng. | [Anthropic](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings) |
| Gemini | Gemini Apps Activity | Bật hoặc tắt việc lưu hoạt động vào tài khoản Google, đặt thời gian tự xóa, quản lý ứng dụng kết nối. Tài khoản công việc hoặc trường học có thể do quản trị viên quyết định. | [Google](https://support.google.com/gemini/answer/13278892) |

Theo trang trợ giúp hiện hành (kiểm tra ngày 2026-12-02), Gemini mặc định tự xóa hoạt động cũ hơn 18 tháng và cho đổi sang 3 hoặc 36 tháng. Các mức này đổi theo thời gian, hãy xem lại trang gốc.

## Mỗi công tắc làm gì và không làm gì

| Công tắc | Thường làm | Không làm |
| --- | --- | --- |
| Tắt cải thiện mô hình | Ngăn các cuộc trò chuyện mới dùng để huấn luyện | Rút lại dữ liệu đã dùng hoặc đã lưu |
| Tắt bộ nhớ | Ngừng cá nhân hóa giữa các cuộc | Tự xóa các cuộc trò chuyện cũ |
| Trò chuyện tạm thời, ẩn danh | Bỏ qua bộ nhớ và việc huấn luyện | Khiến nội dung vô hình với mọi hệ thống |
| Xóa cuộc trò chuyện | Gỡ khỏi tầm nhìn và lịch sử của bạn | Bảo đảm xóa tức thì ở mọi nơi |
| Bảo mật tài khoản mạnh | Chống người khác đăng nhập thay bạn | Kiểm soát nhà cung cấp xử lý dữ liệu ra sao |

## Đi sâu hơn: phân loại trước, ẩn danh sau

Cài đặt chỉ có ích khi bạn biết mình đang bảo vệ gì. Quy tắc ba màu giúp quyết định trong vài giây:

| Màu | Ví dụ | Quy tắc |
| --- | --- | --- |
| Xanh | Văn bản công khai, bài do chính bạn đã đăng | Dán thoải mái |
| Vàng | Ghi chú nội bộ, tên người, bản nháp, mọi thứ về khách hàng | Ẩn danh, dùng chế độ tạm thời hoặc tài khoản công việc được duyệt |
| Đỏ | Mật khẩu, số thẻ, số căn cước, dữ liệu sức khỏe, dữ liệu chịu quy định hoặc hợp đồng bảo mật | Không bao giờ dán vào chatbot cá nhân |

Bốn kiểu rủi ro cần phân biệt, vì mỗi kiểu có cách xử lý khác nhau:

| Rủi ro | Ví dụ | Cách giảm hợp lý |
| --- | --- | --- |
| Chiếm tài khoản | Mật khẩu bị lộ, lịch sử bị đọc | Xác thực hai bước, mật khẩu riêng |
| Dữ liệu dùng để huấn luyện | Nội dung trò chuyện mới | Tắt công tắc cải thiện mô hình, dùng trò chuyện tạm thời |
| Lưu giữ vì vận hành, an toàn | Trò chuyện tạm thời vẫn được giữ ngắn hạn | Không dán dữ liệu nhạy cảm dù đã tắt các công tắc |
| Chỉ dẫn độc hại qua kết nối | Trang web, email chứa lệnh giấu | Giảm quyền kết nối, giữ bước xác nhận của người |

Script Python dưới đây chạy ngay trên máy bạn: nó thay email, số điện thoại Việt Nam và số 12 chữ số (như số căn cước) bằng nhãn trước khi bạn dán vào chatbot. Lưu thành `an_danh.py` rồi chạy `python3 an_danh.py < ban_nhap.txt`.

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

Nó không bắt được tên người, địa chỉ hay bí mật viết tự do, nên hãy đọc lại kết quả trước khi dán và thử trên một đoạn giả trước. Đây là lưới an toàn, không phải lời bảo đảm.

Vài chi tiết hay gây bất ngờ, lấy từ trang trợ giúp của các hãng, kiểm tra ngày 2026-12-02 (điều khoản có thể đổi):

- **Tạm thời không có nghĩa là không lưu.** OpenAI cho biết trò chuyện tạm thời có thể được giữ tới 30 ngày vì an toàn, dù không dùng để cải thiện mô hình.
- **Nút đánh giá có thể giữ cả cuộc trò chuyện.** Trang của [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) nêu rằng bấm thích hoặc không thích sẽ lưu cuộc trò chuyện liên quan tới năm năm.
- **Lưu một cuộc tạm thời sẽ đổi trạng thái của nó.** OpenAI ghi rằng cuộc tạm thời được lưu sẽ theo cài đặt thông thường của bạn.
- **Nội dung dán vào có thể mang chỉ dẫn.** Chữ giấu trong tài liệu hay trang web có thể điều khiển trợ lý (prompt injection). Hãy giữ bước xác nhận khi AI có quyền hành động, xem [AI agent là gì](@guide:agents).

Câu trả lời của AI cũng có thể sai, nên hãy kiểm tra bằng cách trong [AI bịa thông tin](@guide:hallucination). Khi chọn công cụ mới, xem điều khoản dữ liệu trong [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools). [Khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework) là tài liệu trung lập cho doanh nghiệp muốn quy trình bài bản hơn.

Các lỗi thường gặp: ẩn tên khách nhưng để nguyên mã đơn hàng cho phép tra ngược; tải ảnh chụp giấy tờ lên chỉ để "đọc giúp"; tưởng tài khoản công ty là riêng tư trong khi quản trị viên có thể có quyền xem theo chính sách.

**Khi nào lời khuyên này không áp dụng:** nếu công ty bạn đã có công cụ AI được phê duyệt với hợp đồng xử lý dữ liệu riêng, hãy theo chính sách đó, nó có thể khác các mô tả cho tài khoản cá nhân ở trên. Với dữ liệu chịu quy định chặt như y tế, tài chính, đừng dựa vào script này. Và không cài đặt nào giúp được nếu người khác vào được tài khoản của bạn, nên xác thực hai bước đứng đầu.

## Bắt đầu rà soát ngay

Tải [checklist dùng AI an toàn](@res:safety) bản in sẵn, mở cài đặt của từng trợ lý và đánh dấu qua bốn nhóm trong lúc hẹn giờ chạy.

## Tóm tắt nhanh

- Quyền riêng tư có hai phần: cài đặt của nhà cung cấp và những gì bạn chọn dán vào.
- Tìm công tắc huấn luyện, bộ nhớ, lịch sử và chế độ tạm thời ở mỗi trợ lý.
- Tắt huấn luyện chỉ tác động đến việc dùng về sau, không xóa mọi thứ.
- Loại tài khoản quan trọng: tài khoản công việc và trường học theo quy tắc khác.
- Ẩn danh thông tin cá nhân trước khi dán và rà lại cài đặt mỗi ba tháng.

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
