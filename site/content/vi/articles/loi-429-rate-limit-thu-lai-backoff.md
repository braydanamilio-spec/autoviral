---
id: rate-limit-429
title: Lỗi API 429 rate limit: thử lại với backoff
description: Chờ theo Retry-After, nếu không có thì backoff kèm ngẫu nhiên, và dừng khi hết hạn mức. Hàm thử lại bằng thư viện chuẩn Python đã chạy thử.
order: 209
category: agents-tools
tags: rate limit|HTTP 429|thử lại
tagkeys: rate-limit|http-429|retry
flow: Đọc mã và nội dung lỗi>Có nên thử lại?>Theo Retry-After>Không có thì backoff>Dừng khi hết ngân sách
glance: Ưu tiên=làm theo Retry-After|Dự phòng=backoff lũy thừa kèm ngẫu nhiên|Đừng thử lại=lỗi chi tiêu hay hạn mức
anchors: lỗi 429|429 Too Many Requests|rate limit API là gì|exponential backoff Python
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Trung cấp
value: Hàm thử lại đã chạy thử, đọc Retry-After, thêm ngẫu nhiên, có ngân sách thời gian và nhận ra lỗi hết hạn mức chi tiêu, kèm bảng phân loại các kiểu 429.
format: decision-tree
opening: question
date: 2027-01-26
publish_at: 2027-01-26T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

API trả về `429 Too Many Requests` thì làm gì? **Chờ, rồi thử lại với số lần có hạn.** Nếu phản hồi có header `Retry-After`, hãy chờ ít nhất chừng đó. Nếu không có, hãy nhân đôi thời gian chờ sau mỗi lần hỏng, thêm chút ngẫu nhiên và đặt mức trần. Nhưng hãy đọc nội dung lỗi trước: có loại 429 báo đã chạm trần chi tiêu hay hết hạn mức (quota), và thử lại bao nhiêu cũng vô ích.

## Mã 429 thực sự nói gì

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) định nghĩa 429 là người dùng đã gửi quá nhiều yêu cầu trong một khoảng thời gian, tức là chạm giới hạn tốc độ (rate limit). Phản hồi có thể kèm `Retry-After`. Chuẩn không quy định máy chủ đếm yêu cầu hay nhận diện bạn thế nào, nên mỗi API có luật riêng.

Với API mô hình ngôn ngữ, "quá nhiều" thường không chỉ là số lượt gọi. [Claude API](https://platform.claude.com/docs/en/api/rate-limits) đo số yêu cầu, token đầu vào và token đầu ra mỗi phút. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) liệt kê yêu cầu và token theo phút, theo ngày, cùng vài loại khác. [Gemini](https://aistudio.google.com/docs/rate-limits) thường đo yêu cầu mỗi phút, token đầu vào mỗi phút và yêu cầu mỗi ngày, tính theo dự án chứ không theo từng API key. Chạm giới hạn nào trước thì bị chặn ở đó.

Vì vậy mười yêu cầu rất dài có thể bị chặn trong khi một trăm yêu cầu ngắn lại qua. Bài [token là gì](@guide:tokens) giải thích đơn vị này, còn [công cụ đếm token](/vi/apps/ai-token-counter/) giúp bạn ước lượng độ lớn của prompt.

## Quyết định trước khi thử lại

Đi từ trên xuống và dừng ở dòng đầu tiên khớp.

1. **Nội dung lỗi nói về chi tiêu, hạn mức hay thanh toán?** Dừng lại và báo cho người phụ trách.
2. **Phản hồi có `Retry-After`?** Chờ ít nhất chừng đó.
3. **Lỗi tạm thời (429, 500, 502, 503, 504, hoặc 529 của Claude)?** Backoff kèm ngẫu nhiên.
4. **Lỗi khác như 400, 401, 403?** Sửa yêu cầu hoặc API key. Thử lại chỉ lặp lại đúng cái sai đó.
5. **Hết số lần hoặc hết thời gian?** Dừng gọn gàng và giữ công việc lại để làm sau.

| Bạn thấy gì | Ý nghĩa | Việc cần làm |
| --- | --- | --- |
| 429 kèm `Retry-After` | Giới hạn tốc độ tạm thời | Chờ rồi thử lại |
| Claude `enforced_spend_limit_reached` | Chạm trần chi tiêu tháng của bậc | Dừng; phản hồi không có `retry-after` |
| OpenAI `insufficient_quota` hoặc `billing_hard_limit_reached` | Hạn mức hoặc thanh toán | Cần người xử lý |
| Claude `ramp_limit_exceeded` | Lưu lượng tăng quá đột ngột | Chờ, rồi tăng từ từ |
| OpenAI `slow_down` | Tốc độ gửi tăng quá nhanh | Giảm tải, tăng dần |
| Claude 529 `overloaded_error` | Dịch vụ quá tải | Backoff; không phải do hạn mức của bạn |

Các tên này đọc từ trang chính thức ngày 2026-12-05. Lưu ý trần chi tiêu và giới hạn tốc độ thông thường của Claude cùng có kiểu lỗi `rate_limit_error`; trên Messages API, `error.details.error_code` giúp phân biệt.

## Hàm thử lại chạy được

Chỉ dùng thư viện chuẩn. Phần giả lập ném ra đối tượng `urllib.error.HTTPError` thật, còn đồng hồ là giả, nên mã chạy offline và xong ngay. Chuỗi trong mã để nguyên tiếng Anh.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Lưu thành `retry429.py` rồi chạy `python3 retry429.py`. Kết quả chúng tôi chạy ngày 2026-12-05:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

Khi thử, hàm ngẫu nhiên luôn trả về cận trên nên con số lặp lại được. Dùng thật thì mỗi lần chờ sẽ khác.

Muốn gọi API thật, hãy viết `send` là hàm thực hiện một lần `urllib.request.urlopen` có `timeout` và trả về dữ liệu đã đọc. Python ném [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) có `code` và `headers`, đúng thứ hàm cần. Lỗi mạng và hết thời gian chờ ném ngoại lệ khác mà mã mẫu không bắt; bạn cần tự quyết định lặp lại chúng có an toàn không.

## Vì sao có từng chi tiết đó

- **`Retry-After` có hai dạng.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) cho phép số giây hoặc ngày giờ kiểu HTTP. Bộ đọc xử lý cả hai và bỏ qua giá trị rác.
- **Gợi ý của máy chủ được ưu tiên hơn công thức của bạn.** Mã mẫu chờ đúng thời gian được gợi ý cộng chút ngẫu nhiên, không bao giờ ít hơn.
- **Độ ngẫu nhiên (jitter) giúp các máy khách gửi lệch giờ nhau.** Nếu nhiều tiến trình cùng hỏng và cùng chờ đúng hai giây, chúng sẽ lại cùng đụng giới hạn.
- **Hai giới hạn chứ không phải một.** Số lần tối đa và tổng ngân sách thời gian. Máy chủ bảo chờ một giờ thì một yêu cầu web không nên treo một giờ.
- **Lỗi cuối được ném lại.** Nơi gọi thấy đúng mã trạng thái thay vì một câu "thất bại" mơ hồ. Lúc đó nội dung lỗi đã được đọc xong, nên muốn ghi log thì hãy lưu nó ngay trong `error_codes`.

## Xem SDK trước khi tự viết vòng lặp

Nhiều SDK đã tự thử lại. Anthropic ghi rằng SDK của họ mặc định thử lại hai lần, gồm lỗi kết nối, hết thời gian chờ, 408, 409, 429 và từ 500 trở lên, đồng thời làm theo `retry-after` và `x-should-retry`. Nếu bạn bọc thêm một vòng lặp năm lần, một yêu cầu có thể thành mười lăm lượt gửi. Hướng dẫn của OpenAI cũng khuyên tương tự: tắt cơ chế thử lại của SDK, hoặc tính cả chúng vào giới hạn của bạn.

Thử lại còn chồng lên nhau qua nhiều tầng. Hàng đợi thử lại worker, worker lại thử lại SDK, thế là số lần của cả ba tầng nhân với nhau. Hãy chọn một tầng duy nhất lo việc thử lại.

## Để ít chạm giới hạn hơn

Backoff là cách phục hồi sau lỗi, không phải cách tăng công suất.

- **Giãn nhịp gửi.** Trang của Claude cho biết giới hạn theo phút có thể được áp trên khoảng thời gian ngắn hơn, nên gửi dồn một lúc vẫn có thể hỏng. Hãy dàn đều công việc.
- **Giới hạn số luồng song song.** Dùng số worker nhỏ, cố định, và để chúng dùng chung một mốc thời gian được phép gửi lại.
- **Đọc header báo dung lượng còn lại.** Claude gửi `anthropic-ratelimit-*`, OpenAI gửi `x-ratelimit-*`. Hãy chậm lại trước khi dung lượng về không.
- **Gửi ít token hơn.** Cắt bớt lịch sử và tài liệu không dùng. Với giới hạn mặc định của Claude API, token đọc từ cache không tính vào giới hạn token đầu vào; xem [prompt caching](@guide:caching) và [checklist caching](@res:caching).
- **Tách việc chạy hàng loạt khỏi luồng phục vụ trực tiếp.** Batch API có giới hạn riêng.
- **Xin nâng giới hạn** khi lưu lượng là có thật và đã đều.

Yêu cầu hỏng không phải là miễn phí: OpenAI nói rõ yêu cầu không thành công vẫn bị tính vào giới hạn mỗi phút, nên gửi dồn dập chỉ làm tình hình tệ hơn.

## Thử lại và tác dụng phụ

Đọc lại thì vô hại. Làm lại một hành động thì chưa chắc. RFC 9110 xếp PUT, DELETE và các phương thức an toàn vào nhóm idempotent; POST không nằm trong đó. 429 thường nghĩa là yêu cầu bị từ chối, nhưng hết thời gian chờ thì bạn không biết việc đã diễn ra chưa.

Điều này đáng chú ý trong vòng lặp agent. Nếu [agent dùng công cụ](@guide:function-calling) đã gửi email rồi yêu cầu mô hình kế tiếp nhận 429, chỉ thử lại yêu cầu mô hình. Đừng chạy lại cả vòng và gửi email lần nữa. Ghi lại việc đã làm, và dùng khóa idempotency nếu dịch vụ đích hỗ trợ.

## Khi nào lời khuyên này không áp dụng

Nếu người dùng đang ngồi chờ trước màn hình, bắt họ đợi lâu là trải nghiệm tệ. Hãy báo là dịch vụ đang bận và cho họ bấm thử lại. Với việc chạy không người trông, ví dụ một [quy trình tự động hóa](@guide:automation) đầu tay, đưa mục lỗi vào hàng đợi và cảnh báo khi nó hỏng liên tục.

## Đi sâu hơn

Tài liệu Claude cho biết API dùng thuật toán **token bucket**: dung lượng được nạp lại liên tục cho đến mức tối đa, không phải đặt lại vào thời điểm cố định. Cách nạp này có lợi cho lưu lượng đều đặn và bất lợi cho kiểu gửi dồn.

Claude còn mô tả **ramp limit**: bạn có thể nhận 429 dù chưa vượt giới hạn mỗi phút, vì mức dùng tăng quá đột ngột. Lời khuyên là giữ ở mức đang chạy ổn rồi tăng từng bước.

Về token đầu ra, cũng trang đó nói `max_tokens` không tính vào giới hạn đầu ra của Claude, chỉ token thực sự sinh ra mới tính. Đừng cho rằng nhà cung cấp khác tính giống vậy.

Cuối cùng, ghi log mỗi lần 429 gồm thời điểm, mô hình, mã lỗi, thời gian chờ đã chọn và mã yêu cầu nếu có. Đếm số lần theo giờ. Thỉnh thoảng gặp một lần là bình thường; gặp đều đặn nghĩa là thiết kế cần giãn nhịp gửi, chứ không phải thêm lượt thử. Agent chạy dài dễ gặp hơn vì lịch sử phình ra, như phân tích trong bài [chi phí chạy AI agent](@guide:agent-cost).

## Câu hỏi thường gặp

### Gặp 429 thì chờ bao lâu?

Có `Retry-After` thì theo nó. Không có thì bắt đầu khoảng một giây, mỗi lần nhân đôi, thêm ngẫu nhiên và đặt trần cho cả một lần chờ lẫn tổng thời gian. Con số trong mã mẫu chỉ là ví dụ, không phải quy định của nhà cung cấp.

### Gửi rất ít mà vẫn bị 429, vì sao?

Có thể bạn chạm giới hạn token hoặc giới hạn ngày, giới hạn khi gửi dồn, ramp limit, hoặc hạn mức chi tiêu. Nội dung lỗi và header thường cho biết là loại nào.

### Tạo thêm API key có giúp không?

Không, nếu giới hạn áp cho tổ chức hoặc dự án. Claude đặt ở cấp tổ chức, Gemini theo dự án, OpenAI theo tổ chức và dự án.

### Có nên thử lại mãi không?

Không. Giới hạn số lần và tổng thời gian, sau đó lưu công việc và báo lỗi.

### 429 có giống 503 hay 529 không?

Không. 429 nói về mức dùng của bạn. 503 và 529 của Claude chỉ ra dịch vụ tạm thời không phục vụ được hoặc quá tải. Cả hai loại đều có thể thử lại với backoff.
