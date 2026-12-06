---
id: webhook
title: Webhook là gì? Cách xác minh chữ ký an toàn
description: Webhook là dịch vụ gọi vào URL của bạn khi có sự kiện. Tự dựng bộ nhận bằng Python: chữ ký HMAC, body thô, chống gửi lại và chống xử lý trùng.
order: 229
category: workflows
tags: webhook|HMAC|bảo mật
tagkeys: webhook|hmac|security
flow: Sự kiện xảy ra>Bên gửi ký body>Bạn xác minh byte gốc>Kiểm tra tuổi và ID>Xếp hàng rồi trả 2xx
glance: Xác minh=trước khi đọc JSON hay hành động|So sánh bằng=hmac.compare_digest|Còn phải lo=gửi lại và trùng lặp
anchors: webhook là gì|xác minh chữ ký webhook|webhook HMAC Python|tấn công phát lại webhook
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: Trung cấp
value: Bộ nhận webhook chỉ dùng thư viện chuẩn, đã chạy thử: kiểm tra với bộ dữ liệu mẫu GitHub công bố, rồi tự thử các ca sửa nội dung, phát lại, trùng lặp, header hỏng và đổi khóa, không cần mạng.
format: mini-project
opening: situation
date: 2027-03-01
publish_at: 2027-03-01T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Hệ thống đơn hàng của bạn cần biết ngay khi khách thanh toán xong, nên bạn đưa cho cổng thanh toán một URL trên máy chủ của mình. Từ lúc đó, bất kỳ ai biết URL ấy cũng có thể gửi vào một tin nhắn ghi "đã trả tiền". Toàn bộ bài toán webhook nằm gọn trong tình huống này.

**Webhook** là một request HTTP, thường là `POST`, mà dịch vụ gửi đến URL của bạn khi có sự kiện. Muốn nhận an toàn, hãy tính HMAC của **body thô** bằng khóa bí mật dùng chung, so sánh với chữ ký trong header bằng phép so sánh thời gian không đổi (constant time), loại bỏ bản gửi cũ hoặc bị lặp, rồi mới hành động. Trong dự án nhỏ này, bạn sẽ dựng các bước kiểm tra đó và tự tấn công thử chúng.

## Webhook khác gì với việc hỏi liên tục?

Khi gọi [API](@guide:what-is-api) thông thường, chương trình của bạn hỏi và dịch vụ trả lời. Muốn biết sự kiện mới theo cách đó, bạn phải hỏi đi hỏi lại, gọi là polling. Webhook đảo chiều việc này.

| | Polling qua API | Nhận webhook |
| --- | --- | --- |
| Ai khởi đầu | Bạn | Bên gửi |
| Cần có | Bộ lập lịch | Địa chỉ HTTPS công khai |
| Rủi ro chính | Gọi thừa, chạm [giới hạn tốc độ](@guide:rate-limit-429) | Bản giả, bản lặp, bản thất lạc |
| Bù lại thế nào | Lần hỏi sau | Bên gửi thử lại hoặc có công cụ gửi lại, nếu họ hỗ trợ |

Trong công cụ không cần viết mã, webhook thường là trigger khởi động workflow. Nếu bạn ở trường hợp này, hãy bắt đầu với [tự động hóa AI cho người mới](@guide:automation) và [kế hoạch tự động hóa đầu tiên](@res:automation), rồi xem công cụ của bạn kiểm tra chữ ký đến đâu.

## Chữ ký hoạt động thế nào

Bạn và bên gửi cùng giữ một khóa bí mật. Bên gửi đưa body qua HMAC với SHA-256, dùng khóa đó, rồi đặt kết quả vào header. Bạn tính lại y như vậy. Nếu khớp, nghĩa là bên gửi biết khóa và các byte đã ký không bị sửa. Chữ ký không giấu nội dung. Việc đó là của HTTPS.

Mỗi nhà cung cấp làm một kiểu, nên hãy chép đúng công thức từ trang tài liệu của họ:

| Nhà cung cấp | Header | Phần được ký |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, giá trị bắt đầu bằng `sha256=` | Payload |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, gồm mục `t=` và `v1=` | Mốc thời gian, dấu chấm, rồi body thô |

Nếu nhà cung cấp có thư viện chính thức, hãy ưu tiên dùng nó. Stripe khuyên dùng thư viện của họ thay vì tự viết phép kiểm tra. Dù vậy, tự viết tay một lần vẫn là cách nhanh nhất để hiểu chỗ nào dễ sai.

## Dự án: bạn sẽ dựng gì

Bản demo dùng header riêng dạng `t=<giây>,v1=<hex>`, mượn ý tưởng của Stripe. Nó **không** thay thế được bộ xác minh của bất kỳ nhà cung cấp nào. Thứ tự các bước:

1. Từ chối khi thiếu khóa bí mật hoặc body quá lớn.
2. Đọc header thật chặt: đúng một mốc thời gian, ít nhất một chữ ký.
3. Tính HMAC trên đúng các byte nhận được.
4. So sánh bằng `hmac.compare_digest`.
5. Kiểm tra mốc thời gian không lệch quá năm phút.
6. Đến đây mới đọc JSON và lấy ID sự kiện.
7. Xếp sự kiện mới vào hàng đợi một lần, và trả lời nhanh.

## Mã chạy được

Cần Python 3.9 trở lên, chỉ dùng thư viện chuẩn, không cần mạng. Đồng hồ được truyền vào dưới dạng số nên lần chạy nào cũng giống nhau. Phép thử đầu tiên tái tạo khóa, payload và chữ ký mẫu mà GitHub công bố. Thông báo trong mã để tiếng Anh.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Lưu thành `hook.py` rồi chạy `python3 hook.py`. Kết quả chúng tôi chạy ngày 2026-12-05:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Đọc kết quả

**Sửa body.** Chỉ cần đổi số tiền là chữ ký hỏng ngay.

**JSON bị viết lại.** Dữ liệu y nguyên nhưng khoảng trắng khác, nên các byte cũng khác. Đây là lỗi cần đề phòng với các framework web: chúng phân tích sẵn body cho bạn, rồi bạn lại tính chữ ký trên bản đã bị viết lại. Trang của Stripe nói rõ họ cần body thô. Hãy đọc byte trước, xác minh, sau đó mới phân tích.

**Chữ ký có ký tự ngoài ASCII.** Theo [tài liệu hmac](https://docs.python.org/3/library/hmac.html), `compare_digest` chỉ nhận chuỗi ký tự khi chuỗi là ASCII. Đổi cả hai vế sang byte giúp header lạ bị từ chối thay vì làm chương trình báo lỗi. Đừng dùng `==`, vì cách so sánh này có thể làm lộ thông tin qua thời gian xử lý.

**Khóa cũ kèm khóa mới.** Header có thể mang nhiều chữ ký, khớp một cái là đủ. Stripe mô tả tình huống này khi đổi khóa.

**Cùng một bản gửi lại.** Bộ nhận trả về 200 nhưng không xếp thêm gì vào hàng đợi. Bản trùng tự nó chưa phải tấn công; trả lỗi có khi chỉ khiến bên gửi thử lại nhiều hơn.

## Chống phát lại và xử lý trùng

Một tin nhắn bị kẻ xấu bắt được, mang chữ ký đúng, sẽ còn hợp lệ mãi nếu bạn không đặt giới hạn. Có hai công cụ giúp bạn. **Mốc thời gian được ký** giúp loại tin cũ; thư viện của Stripe mặc định dung sai năm phút, và mỗi lần thử lại có mốc mới. **Sổ ghi ID đã xử lý** ngăn một sự kiện tác động hai lần.

Cách ký của GitHub áp lên payload, không kèm mốc thời gian. [Trang khuyến nghị của họ](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) chỉ đến header `X-GitHub-Delivery`, giữ nguyên giá trị khi gửi lại. Suy luận của chúng tôi: chữ ký chỉ bao payload chứ không bao header này, nên hãy coi header là công cụ hỗ trợ chống trùng, đồng thời làm cho chính hành động an toàn khi bị lặp lại, ví dụ xem đơn đã được đánh dấu thanh toán chưa.

## Đưa lên máy chủ thật

`receive` chỉ hiểu header của bản demo ở trên. Với GitHub, Stripe hay bên gửi thật khác, hãy thay `verify` bằng công thức hoặc thư viện chính thức của họ, nếu không mọi bản gửi thật đều bị từ chối. Trong framework của bạn, hãy truyền vào chuỗi header và các byte body nguyên vẹn, cùng thời gian hiện tại `int(time.time())`. Sau đó:

- Chỉ phục vụ qua HTTPS, và giữ kiểm tra chứng chỉ ở phía gửi.
- Nạp khóa từ biến môi trường hoặc kho bí mật, không viết trong mã. Xem [cách lưu key an toàn](@guide:api-key-safety).
- Giới hạn kích thước ngay khi đọc, đừng nạp hết vào bộ nhớ rồi mới kiểm tra.
- Thay tập hợp và danh sách trong bộ nhớ bằng cơ sở dữ liệu và hàng đợi thật. Việc ghi ID và việc xếp hàng phải cùng thành công hoặc cùng thất bại, với ràng buộc duy nhất trên ID.
- Trả lời nhanh. GitHub chờ mã 2xx trong 10 giây; Stripe yêu cầu trả trước khi làm việc nặng.
- Đừng dựng bộ nhận công khai bằng `http.server`; [tài liệu của nó](https://docs.python.org/3/library/http.server.html) không khuyến nghị dùng cho môi trường thật.
- Ghi nhật ký lý do từ chối, nhưng không ghi khóa hay toàn bộ payload.

Một số framework chặn `POST` từ bên ngoài bằng cơ chế chống giả mạo yêu cầu liên trang (CSRF). Stripe lưu ý bạn có thể phải tắt cơ chế này cho đường dẫn webhook. Chỉ tắt cho đúng đường dẫn đó, và chỉ khi đã có bước kiểm tra chữ ký.

## Chữ ký hợp lệ không chứng minh được điều gì

Chữ ký không làm cho nội dung trở nên vô hại. Ghi chú của khách nằm trong một sự kiện thật vẫn là chữ do người lạ viết. Nếu bạn đưa nó cho mô hình AI, hãy đọc về [prompt injection](@guide:prompt-injection) và giữ các hành động rủi ro sau bước người duyệt. [Checklist dùng AI an toàn](@res:safety) là lượt soát thêm đáng làm. Nếu là dữ liệu cá nhân, hãy quyết định lưu bao lâu và nói rõ trong chính sách riêng tư.

Nếu thấy chỗ nào sai trong bài, hãy [báo cho chúng tôi](@page:contact).

## Đi sâu hơn

**Thứ tự không được bảo đảm.** Stripe cho biết sự kiện có thể không đến theo thứ tự phát sinh. Đừng để sự kiện "đã tạo" đến muộn ghi đè trạng thái "đã thanh toán" mới hơn. Khi nghi ngờ, hãy lấy đối tượng hiện tại qua API.

**Thất lạc vẫn xảy ra.** Cách thử lại mỗi nơi một khác. Stripe ghi rõ họ tự thử lại với khoảng chờ tăng dần tối đa ba ngày ở chế độ thật. Trang của GitHub thì bảo bạn yêu cầu gửi lại sau khi máy chủ hoạt động trở lại. Khi chưa đọc tài liệu, đừng mặc định là bên gửi sẽ tự thử lại. Một tác vụ đối soát định kỳ giữa dữ liệu của bạn và của nhà cung cấp là lớp dự phòng hợp lý.

**Sao không dùng hàm băm thường?** Ai cũng băm được một body. Chỉ người giữ khóa mới tạo được HMAC khớp. Điều đó cũng có nghĩa là chính bạn tạo được nó, nên chữ ký chứng minh nguồn gốc giữa hai bên, không chứng minh được với người thứ ba.

## Câu hỏi thường gặp

### Gắn một mã bí mật vào URL đã đủ chưa?

Cách đó yếu hơn. URL dễ lọt vào log và ảnh chụp màn hình, còn mã bí mật không cho biết body có bị sửa hay không. Hãy dùng chữ ký khi bên gửi hỗ trợ.

### Nhà cung cấp không ký webhook thì làm sao?

Chỉ coi lời gọi là tín hiệu nhắc. Trước khi hành động, hãy tự lấy dữ liệu thật qua API của họ bằng thông tin xác thực của bạn, và hạn chế truy cập theo những cách họ có ghi trong tài liệu.

### Khóa đúng rồi sao xác minh vẫn trượt?

Kiểm tra xem bạn có tính chữ ký trên byte thô không, khóa có đúng là của endpoint và chế độ đang dùng không, có ghép mốc thời gian hoặc tiền tố đúng mô tả không, và có so hex với hex không.

### Không có URL công khai thì thử được không?

Được. Script ở trên không cần URL nào. Với sự kiện thật, một số nhà cung cấp có công cụ chuyển tiếp như Stripe CLI, còn dịch vụ đường hầm có thể mở tạm một cổng trên máy bạn để thử.
