---
id: get-api-key
title: Cách lấy API key Gemini hoặc Claude cho an toàn
seo_title: Cách lấy API key Gemini và Claude an toàn
description: Cách lấy API key Gemini trong Google AI Studio hoặc key Claude trong Console: các bước chính thức, thanh toán, điều khoản dữ liệu và giới hạn key.
order: 239
category: workflows
tags: API key|bảo mật AI|Gemini API
tagkeys: api-keys|ai-security
flow: Chọn nhà cung cấp>Đọc điều khoản>Tạo key>Giới hạn key>Đặt biến
glance: Nơi tạo=chỉ trang chính thức|Gói chat Claude=tính tiền riêng với API|Quy tắc đầu=không dán key vào chat
anchors: cách lấy API key Gemini|lấy API key Claude|tạo API key|Google AI Studio API key
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Người mới
value: Đặt cạnh nhau cách tạo key của hai nhà cung cấp, kèm các quyết định cần làm trước và ngay sau khi tạo.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-09
publish_at: 2027-03-09T01:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Cách lấy API key Gemini tóm gọn như sau: **đăng nhập Google AI Studio, mở [trang API key](https://aistudio.google.com/apikey), tạo key, giới hạn nó và cất ở ngoài mã nguồn**. Với Claude, bạn đăng nhập Claude Console, mở trang API key, chọn tạo key, đặt thời hạn và phạm vi, rồi chép ngay vì key chỉ hiện một lần. Phần dưới nói về những điều cần quyết định dọc đường, để sau này cái key không làm bạn bất ngờ.

Tên nút và giao diện có thể đổi. Nếu bài này khác trang của nhà cung cấp, hãy theo nhà cung cấp.

## Trước hết, bạn có cần key không

Key cho phép một chương trình gọi mô hình AI. Bạn cần nó khi tự chạy script, hoặc nối một công cụ đòi key. Chat trên app hay website thì không cần. Nếu khái niệm còn lạ, đọc [API là gì](@guide:what-is-api) trước. Nếu chỉ muốn thử trò chuyện với Gemini, bài [Gemini cho người mới](@guide:gemini-beginner-guide) dễ bắt đầu hơn.

| Câu hỏi | Gemini API | Claude API |
| --- | --- | --- |
| Tạo key ở đâu | Google AI Studio | Claude Console |
| Biến công cụ đọc | `GEMINI_API_KEY` hoặc `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Thanh toán | Có bậc miễn phí; bậc trả phí cần bật thanh toán | Tính riêng với gói chat Claude |
| Cách giới hạn key | Chỉ cho Gemini API, và theo nguồn gọi | Thời hạn và phạm vi workspace |

## Kiểm tra trước khi bấm

- **Độ tuổi và điều khoản.** [Điều khoản Gemini API](https://aistudio.google.com/docs/terms) của Google yêu cầu người dùng từ 18 tuổi. Chọn nhà cung cấp nào thì đọc điều khoản hiện hành của họ.
- **Prompt của bạn đi đâu.** Với dịch vụ Gemini không trả phí, Google cho biết họ dùng prompt và câu trả lời để cải thiện sản phẩm, người rà soát có thể đọc, và bạn không nên gửi thông tin nhạy cảm, mật hay cá nhân. Dịch vụ trả phí được xử lý khác, và điều khoản có quy định riêng cho người dùng ở EEA, Thuỵ Sĩ và Anh. Điều khoản cũng ghi chỉ được dùng dịch vụ trả phí khi bạn cung cấp ứng dụng hay công cụ gọi API cho người dùng ở các nơi đó.
- **Ai trả tiền.** [Trung tâm trợ giúp Claude](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) cho biết API được tính tiền riêng với gói chat trả phí. Một số gói có thể kèm tín dụng API, nên hãy xem gói của bạn ghi gì.
- **Tài khoản của ai.** Tài khoản công ty hay trường học có thể chặn tạo key hoặc đòi phê duyệt. Hãy hỏi trước, đừng lấy key cá nhân xử lý dữ liệu công việc.

## Lấy API key Gemini

1. Vào Google AI Studio bằng cách tự gõ địa chỉ hoặc dùng dấu trang, rồi đăng nhập.
2. Mở trang API key. Theo [hướng dẫn chính thức về key](https://aistudio.google.com/docs/api-key), key được tạo ở đó. Nếu đã có dự án Google Cloud, có thể bạn cần nhập dự án vào AI Studio trước.
3. Tạo key, chọn hoặc xác nhận dự án. Nếu được đặt tên, hãy đặt tên nói rõ key dùng cho việc gì.
4. Chép key vào trình quản lý mật khẩu hoặc trình quản lý bí mật. Đừng để trong ứng dụng ghi chú, thư nháp hay tin nhắn gửi cho chính mình.
5. Kiểm tra phần giới hạn của key.

Hướng dẫn của Google cho biết key mới tạo trong AI Studio là "auth key", gắn với một tài khoản dịch vụ và mặc định chỉ dùng cho Gemini API. Trang này cũng nói key kiểu cũ không có giới hạn sẽ bị từ chối. Nếu dùng lại key cũ mà gọi lỗi, hãy xem điểm này đầu tiên. Với key chưa giới hạn, hướng dẫn chỉ cách giới hạn nó chỉ cho Gemini API. Bạn còn có thể giới hạn địa chỉ IP hoặc ứng dụng được dùng key, tại trang thông tin xác thực của Google Cloud.

Về chi phí, [trang thanh toán](https://aistudio.google.com/docs/billing) cho biết tài khoản mới bắt đầu ở bậc miễn phí với một số mô hình và hạn mức. Muốn lên bậc trả phí phải liên kết tài khoản thanh toán, và lúc kiểm tra trang nêu mức trả trước tối thiểu 5 đô la Mỹ hoặc tương đương. Trang cũng mô tả trần chi tiêu, và lưu ý tiền có thể vượt trần của dự án vì dữ liệu tính cước đến trễ. Trần là phanh có độ trễ, không phải bức tường.

## Lấy API key Claude

1. Đăng nhập [Claude Console](https://platform.claude.com/), hoặc tạo tài khoản tại đó.
2. Mở trang API keys.
3. Chọn **Create key**. [Các bước chính thức](https://platform.claude.com/docs/en/get-api-key) lưu ý hộp thoại có thể gợi ý cách kết nối khác trước.
4. Đặt tên key, rồi chọn thời hạn, key hành động thay ai và thuộc workspace nào.
5. Chép ngay. Console chỉ hiện đầy đủ key một lần. Nếu làm mất, bạn tạo key mới.

Theo [tài liệu về key](https://platform.claude.com/docs/en/manage-claude/api-keys), thời hạn không đổi được sau khi tạo. Thử nghiệm cuối tuần thì chọn hạn ngắn. Việc chạy tự động không người trông thì quyết định ai sẽ xoay key trước khi chọn không hết hạn. Cũng tài liệu này khuyên dùng key cá nhân cho công cụ chỉ mình bạn chạy, và key của tài khoản dịch vụ cho việc dùng chung hoặc tự động.

Nếu nút tạo key biến mất hoặc bị mờ, có thể vai trò của bạn không được phép, hoặc quản trị viên tổ chức đã tắt việc tạo key. Hãy hỏi họ. Đừng mượn key của đồng nghiệp.

Cũng có khi bạn không cần key dùng lâu dài. [Trang xác thực của Anthropic](https://platform.claude.com/docs/en/manage-claude/authentication) cho biết trên máy của mình, bạn có thể đăng nhập bằng công cụ dòng lệnh của họ thay vì tạo key. Lưu ý: nếu đã đặt `ANTHROPIC_API_KEY` thì key đó được ưu tiên hơn phiên đăng nhập.

## Đưa key cho chương trình

Cả hai nhà cung cấp đều hướng dẫn dùng biến môi trường. Trong bash hoặc zsh, đoạn sau đọc giá trị mà không hiện lên màn hình và không ghi vào lịch sử lệnh:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Dán key sau dòng đầu rồi nhấn Enter. Với Claude, thay bằng `ANTHROPIC_API_KEY` ở cả hai dòng. Biến chỉ tồn tại trong phiên terminal đó, rất hợp lúc thử nghiệm. Trên Windows, đặt biến trong phần cài đặt biến môi trường rồi mở terminal mới.

Một cái bẫy phía Gemini: Google cho biết nếu cả `GOOGLE_API_KEY` và `GEMINI_API_KEY` cùng được đặt thì `GOOGLE_API_KEY` được ưu tiên. Giá trị cũ ở đó có thể khiến key mới trông như bị hỏng.

Để xác nhận biến đã có mà không in giá trị, chạy:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Lệnh này chỉ chứng tỏ biến không rỗng, chưa chứng tỏ key hợp lệ. Muốn biết, hãy làm theo phần bắt đầu nhanh của nhà cung cấp, ví dụ [Get started with Claude](https://platform.claude.com/docs/en/get-started), với một yêu cầu thật nhỏ. Nếu cần cài thư viện, cài trong [môi trường ảo Python](@guide:python-venv) cho máy gọn gàng.

Cất key lâu hơn một phiên, dùng tệp `.env`, giữ key khỏi Git và xử lý khi lộ là chuyện riêng. Bài [cách lưu API key an toàn](@guide:api-key-safety) đi từng bước. Hãy đọc trước lần commit đầu tiên.

## Khi lần gọi đầu bị lỗi

| Bạn thấy | Nên kiểm tra |
| --- | --- |
| Lỗi xác thực | Biến rỗng, sai tên, thừa dấu cách, key hết hạn hoặc bị tắt |
| Lỗi quyền | Vai trò, workspace hoặc giới hạn của key |
| Lỗi đòi header workspace | Key Claude có phạm vi toàn tổ chức |
| Quá nhiều yêu cầu | Giới hạn tốc độ hoặc hạn mức của bậc đang dùng |
| Thông báo thanh toán hay tín dụng | Thiết lập thanh toán của dự án hoặc tài khoản |

Nếu liên tục bị báo quá nhiều yêu cầu, xem [lỗi 429 và cách thử lại](@guide:rate-limit-429). Khi nhờ người khác giúp, gửi loại lỗi và mã yêu cầu, không bao giờ gửi key.

## Đi sâu hơn

**Mỗi việc một key.** Tách key thử nghiệm và key dùng thật giúp bạn tắt cái này mà cái kia vẫn chạy. [Bài hướng dẫn thực hành tốt](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) của Anthropic gợi ý như vậy, cùng với việc theo dõi trang mức sử dụng và log.

**Công cụ bên thứ ba.** Dán key vào website hay app của người khác là trao cho họ khả năng tiêu tiền của bạn. Anthropic khuyên chỉ làm khi bạn tin nhà phát triển. Ai rao key miễn phí hoặc giá rẻ thì nên tránh xa.

**Đừng nhúng key vào ứng dụng.** Hướng dẫn của Google bảo không viết cứng key trong app web hay di động. Hãy đặt máy chủ của bạn giữa ứng dụng và nhà cung cấp.

**Ước tính trước khi chạy lặp.** Script tự thử lại hoặc chạy theo lịch có thể dùng nhiều hơn hẳn một lần thử. Tìm hiểu [token được đếm thế nào](@guide:tokens) và vì sao [chi phí chạy agent tăng nhanh](@guide:agent-cost). Đặt giới hạn chi tiêu mà tài khoản cho phép trước khi để thứ gì tự chạy.

**Dọn key không dùng.** Claude Console cho phép vô hiệu hoá key, có thể bật lại, hoặc xoá, là vĩnh viễn. Google khuyên tạo và triển khai key thay thế trước khi tắt key cũ đang phục vụ. Còn nếu key đã lộ, hãy ưu tiên chặn nhanh hơn là giữ cho hệ thống không gián đoạn.

## Câu hỏi thường gặp

### API key Gemini có miễn phí không?

Google mô tả một bậc miễn phí với số mô hình và hạn mức giới hạn. Hạn mức và điều kiện có thể đổi, nên đọc trang thanh toán áp dụng cho tài khoản của bạn trước khi dựa vào nó.

### Đã trả tiền gói chat Claude thì có sẵn API key không?

API được tính tiền riêng với gói chat. Bạn tạo key trong Claude Console. Hãy xem gói của mình có kèm tín dụng API hay không.

### Tôi đóng cửa sổ mà chưa chép key Claude, xem lại được không?

Không. Key đầy đủ chỉ hiện một lần. Xoá key bỏ đó và tạo key khác.

### Dùng một key trên hai máy được không?

Về kỹ thuật thì được, nhưng key riêng dễ truy vết và dễ tắt hơn. Mỗi người nên có key của mình.

### Có nên dán key vào chatbot để nhờ sửa lỗi code?

Không. Thay bằng giá trị giả. Nếu đã lỡ dán, tạo key mới và bỏ key cũ.
