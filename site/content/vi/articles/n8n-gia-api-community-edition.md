---
id: n8n-pricing-api-community
title: Giá n8n, API và bản Community: đếm lượt chạy trước khi trả tiền
seo_title: Giá n8n và n8n API: đếm lượt chạy trước
description: So sánh các gói n8n Cloud với bản Community miễn phí, đếm số lượt chạy mỗi tháng bằng script Python, rồi gọi webhook và n8n API từ code.
order: 252
category: workflows
tags: n8n|API|webhook
tagkeys: n8n|api|webhook
flow: Liệt kê trigger>Đếm lượt chạy>Chọn Cloud hay tự host>Tạo API key có giới hạn quyền>Gọi và theo dõi từ code
glance: Đơn vị tính tiền=một lượt chạy production, bao nhiêu bước cũng vậy|Lựa chọn miễn phí=bản Community tự host|Header API key=X-N8N-API-KEY
anchors: giá n8n|n8n community edition|n8n API|webhook n8n|giới hạn execution n8n
sources: n8n pricing|https://n8n.io/pricing/;;n8n Docs: Understand executions (quota counting)|https://docs.n8n.io/build/understand-workflows/understand-executions;;n8n Docs: Community edition features|https://docs.n8n.io/deploy/host-n8n/community-edition-features;;n8n Docs: Try free then choose a plan|https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial;;n8n Docs: API authentication|https://docs.n8n.io/connect/n8n-api/authentication;;n8n Docs: API pagination|https://docs.n8n.io/connect/n8n-api/pagination;;n8n Docs: API rate limits|https://docs.n8n.io/connect/n8n-api/rate-limits;;n8n Docs: Executions API reference|https://docs.n8n.io/connect/n8n-api/build-and-run/executions;;n8n Docs: Webhook node|https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook;;n8n Docs: License FAQ|https://docs.n8n.io/n8n-community-license/community-license/license-faq
related: n8n-tutorial-beginners, n8n-vs-zapier-make, system-vs-user-prompt, n8n-docker, webhook, api-key-safety, rate-limit-429
level: Trung cấp
value: Bảng gói lấy từ trang giá và tài liệu n8n trong cùng một ngày, máy tính bằng thư viện chuẩn áp đúng quy tắc đếm lượt chạy của n8n theo từng loại trigger, và client webhook + REST API đã thử ở đây với một server giả lập chạy trong tiến trình.
format: experiment
opening: situation
date: 2027-03-24
publish_at: 2027-03-24T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Shop online của chị Lan vừa chạy được workflow n8n đầu tiên. Giờ chị muốn thêm ba cái nữa: báo cáo doanh số mỗi giờ, kiểm tra hộp thư năm phút một lần, và một form đặt hàng gửi thẳng vào webhook. Bản dùng thử đang đếm ngược, trang giá thì ghi 2.5K, 10K. Vậy có đủ không, hay nên tự cài n8n lên máy chủ riêng?

Bài này trả lời bằng phép tính, không đoán. Bạn sẽ có bảng gói lấy từ chính trang của n8n (kiểm tra ngày 2026-12-06), một script Python ngắn đếm lượt chạy đúng như tài liệu n8n mô tả, và một client nhỏ để kích hoạt webhook và đọc lịch sử chạy qua n8n API.

Chưa từng dùng n8n? Hãy làm một workflow theo [bài n8n cho người mới](@guide:n8n-tutorial-beginners) trước. Còn đang phân vân công cụ? Đọc [n8n, Zapier hay Make](@guide:n8n-vs-zapier-make). Bài này đi tiếp từ chỗ hai bài kia dừng lại.

## Bạn trả tiền cho một lượt chạy, không phải một bước

Trang giá viết rõ: "An execution is a single run of your entire workflow", tức một execution là một lần chạy trọn workflow. Trang cũng nói số bước và lượng dữ liệu không ảnh hưởng. Workflow 2 node và workflow 40 node tốn như nhau cho mỗi lần chạy.

Điều quyết định là cái gì khởi động lượt chạy. Trang tài liệu [Understand executions](https://docs.n8n.io/build/understand-workflows/understand-executions) liệt kê quy tắc cho các gói trả phí, cả Cloud lẫn tự host:

| Trigger hoặc kiểu chạy | Có tính vào hạn mức? |
| --- | --- |
| Schedule Trigger (hẹn giờ) | Có, mỗi lần kích hoạt, dù kết quả ra sao |
| Trigger dạng polling (ví dụ Google Drive Trigger) | Chỉ khi tìm thấy dữ liệu mới |
| Webhook Trigger | Mỗi request đến làm workflow chạy, kể cả body rỗng `{}` |
| Request webhook hỏng trước khi workflow bắt đầu | Không |
| Chạy tay trong trình soạn | Không |
| Workflow con gọi bằng Execute Sub-workflow | Không, chỉ workflow cha được tính |
| Error workflow | Không |

Từ đây rút ra hai thói quen. Gom logic lớn vào một workflow, hoặc tách thành workflow con, thay vì nối nhiều workflow có trigger riêng. Và coi một webhook công khai như đồng hồ điện mà ai có URL cũng quay được.

## Các gói Cloud và bản Community, đặt cạnh nhau

Số liệu lấy từ [trang giá n8n](https://n8n.io/pricing/) và tài liệu, kiểm tra ngày 2026-12-06. Giá tính bằng euro mỗi tháng, thanh toán theo năm. Trang có nút chuyển sang trả theo tháng, nhưng phần chữ chúng tôi đọc được không có giá tháng, còn nút trả theo năm ghi "Save 17%". Giá đổi thường xuyên, hãy xem lại trang của nhà cung cấp trước khi quyết.

| | Starter | Pro | Business | Bản Community |
| --- | --- | --- | --- | --- |
| Chạy ở đâu | n8n host | n8n host | Chỉ tự host (Cloud đang có danh sách chờ) | Tự host |
| Giá | 20 EUR/tháng | 50 EUR/tháng | 667 EUR/tháng | Miễn phí |
| Lượt chạy mỗi tháng | 2.500 | 10.000 | 40.000 | Không thấy mô tả hạn mức (tài liệu chỉ nói về gói trả phí) |
| Chạy đồng thời | 5 | Tới 50 | Không ghi | Mặc định không giới hạn |
| Giữ log lượt chạy | 7 ngày | 30 ngày | Không ghi | Cơ sở dữ liệu của bạn |
| SSO, môi trường, Git | Không | Không | Có | Không |
| Public API | Có | Có | Có | Có |

Gói Enterprise ghi "Contact Sales", chạy trên Cloud hoặc tự host, và ghi "200+" lượt chạy đồng thời. Mọi gói đều ghi không giới hạn người dùng và số workflow.

**Bản Community** có "almost the complete feature set", gần như đủ tính năng, theo [trang tính năng](https://docs.n8n.io/deploy/host-n8n/community-edition-features). Những thứ không có: biến tùy chỉnh, môi trường (environments), external secrets, lưu dữ liệu nhị phân ra ngoài, log streaming, chế độ multi-main, dự án nhóm, SSO, chia sẻ workflow và credential, và quản lý phiên bản bằng Git. Đăng ký bằng email sẽ nhận một license key miễn phí, mở thêm thư mục, debug trong trình soạn và dữ liệu execution tùy chỉnh.

Miễn phí không có nghĩa là dùng kiểu gì cũng được. [License FAQ](https://docs.n8n.io/n8n-community-license/community-license/license-faq) gọi giấy phép này là Sustainable Use License. Dùng cho việc kinh doanh của chính bạn là được phép. Làm automation cho khách trên máy chủ của bạn cũng được, miễn là khách không thể tự tạo hay sửa các workflow đó. Cho thuê n8n như một dịch vụ để khách tự dựng workflow thì không.

**Bản dùng thử Cloud** cho 14 ngày với tính năng gói Pro, giới hạn 1.000 lượt chạy và sức máy như gói Starter, theo [trang dùng thử](https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial). Không nâng cấp thì n8n xóa instance, và bạn có 90 ngày để tải workflow về. [Tài liệu n8n API](https://docs.n8n.io/connect/n8n-api/) ghi thêm rằng API không dùng được trong thời gian dùng thử.

## Đếm lượt chạy của bạn trong hai phút

Lưu đoạn dưới thành `n8n_count.py`, sửa ba dòng dưới "Your workflows", rồi chạy `python3 n8n_count.py`. Chỉ dùng thư viện chuẩn. Ví dụ dưới đúng là ba workflow của chị Lan.

```python
import math

# Plan figures from n8n.io/pricing, checked 2026-12-06. Prices change: check the page.
PLANS = {  # name: (EUR per month, billed annually; production executions per month)
    "Starter (Cloud)": (20, 2_500),
    "Pro (Cloud)": (50, 10_000),
    "Business (self-hosted)": (667, 40_000),
}
DAYS = 30

def monthly_executions(schedule_fires, polls, webhook_requests):
    """Counting rules from the n8n docs page "Understand executions":
    a Schedule Trigger counts every fire, a polling trigger counts only
    when it finds new data, a webhook counts every request that starts
    the workflow. Manual runs, sub-workflows and error workflows are free.
    The number of nodes in a workflow does not matter."""
    per_day = sum(schedule_fires)
    per_day += sum(math.ceil(n * share) for n, share in polls)
    per_day += webhook_requests
    return per_day * DAYS

# Your workflows, per day. Edit these.
schedule_fires = [24, 1]      # hourly report, daily digest
polls = [(288, 0.10)]         # inbox checked every 5 min, new mail in 10% of checks
webhook_requests = 120        # form submissions

total = monthly_executions(schedule_fires, polls, webhook_requests)
print(f"Production executions per month: {total:,}")
for name, (eur, quota) in PLANS.items():
    verdict = "fits" if total <= quota else "over quota"
    print(f"  {name:24} {quota:>6,}/mo  EUR {eur:>3}  {verdict}, {total / quota:.0%} used")

# How many webhook requests a day could you add before Pro is full?
other = monthly_executions(schedule_fires, polls, 0)
print("Room on Pro for webhooks:", (PLANS["Pro (Cloud)"][1] - other) // DAYS, "requests/day")
```

Kết quả trong lần chạy này (macOS 26.5, Python 3.15.2):

```text
Production executions per month: 5,220
  Starter (Cloud)           2,500/mo  EUR  20  over quota, 209% used
  Pro (Cloud)              10,000/mo  EUR  50  fits, 52% used
  Business (self-hosted)   40,000/mo  EUR 667  fits, 13% used
Room on Pro for webhooks: 279 requests/day
```

Đọc kết quả thế này. Riêng báo cáo mỗi giờ đã là 720 lượt một tháng. Kiểm tra hộp thư là 8.640 lần hỏi, nhưng chỉ khoảng 870 lần được tính vì phần lớn không có thư mới. Webhook mới là khoản lớn nhất: 3.600. Form đông khách, hoặc bị spam, thì dòng webhook tăng trước tiên. Gói Starter đã vượt gấp đôi; Pro dùng hơn một nửa.

Tỉ lệ 10% và tháng 30 ngày là giả định. Hãy xem danh sách execution trong instance của bạn trong một tuần để có số thật.

## Công thức: kích hoạt webhook và đọc lịch sử chạy bằng Python

Có hai cửa để vào n8n từ code. **Webhook node** cho mỗi workflow một URL riêng để khởi động lượt chạy. **Public REST API** ở `/api/v1` cho phép liệt kê, quản lý workflow và execution, với key gửi trong header `X-N8N-API-KEY` ([tài liệu xác thực](https://docs.n8n.io/connect/n8n-api/authentication)). Tạo key ở Settings, mục n8n API.

Ở đây không chạy n8n thật, và sandbox này không cho mở cổng mạng nội bộ. Vì vậy client bên dưới được thử với một **server giả lập chạy trong tiến trình**: một handler giả cắm vào `urllib` của Python. Nó làm theo đúng những gì tài liệu ghi: đường dẫn `/webhook/` và `/webhook-test/`, header API key, `limit`, `cursor` và `nextCursor`, mã 429 kèm `Retry-After`. Nội dung phản hồi của nó được rút gọn, không phải phản hồi thật của n8n.

Trước hết là server giả:

```python
import email.message, io, json, urllib.parse, urllib.request

class FakeN8n(urllib.request.BaseHandler):
    """In-process STAND-IN for an n8n instance, for testing the client only.
    It is NOT n8n. Paths (/webhook/, /webhook-test/, /api/v1/executions),
    the X-N8N-API-KEY header, limit/cursor/nextCursor and the 429 +
    Retry-After behaviour follow the n8n docs. Response bodies are simplified."""
    handler_order = 100  # answer before urllib's real network handler

    def __init__(self, api_key, webhook_token):
        self.api_key, self.webhook_token = api_key, webhook_token
        self.executions = [{"id": i, "workflowId": "wf1",
                            "status": "error" if i in (3, 5) else "success"}
                           for i in range(1, 6)]
        self.throttle_next_api_call = True  # send one 429 to test retries

    def route(self, method, path, query, headers, body):
        if path.startswith("/webhook-test/"):
            return 404, {"message": "test webhook not listening"}, {}
        if path.startswith("/webhook/") and method == "POST":
            if headers.get("x-webhook-token") != self.webhook_token:
                return 403, {"message": "wrong token"}, {}  # no execution recorded
            new_id = len(self.executions) + 1
            self.executions.append({"id": new_id, "workflowId": "wf1", "status": "success"})
            return 200, {"received": json.loads(body or b"{}")}, {}
        if path == "/api/v1/executions" and method == "GET":
            if headers.get("x-n8n-api-key") != self.api_key:
                return 401, {"message": "Unauthorized"}, {}
            if self.throttle_next_api_call:
                self.throttle_next_api_call = False
                return 429, {"message": "Too many requests"}, {"Retry-After": "1"}
            rows = [e for e in self.executions
                    if e["status"] == query.get("status", [e["status"]])[0]]
            limit = min(int(query.get("limit", ["100"])[0]), 250)
            start = int(query.get("cursor", ["0"])[0])
            page = rows[start:start + limit]
            more = start + limit < len(rows)
            return 200, {"data": page, "nextCursor": str(start + limit) if more else None}, {}
        return 404, {"message": "not found"}, {}

    def http_open(self, req):
        url = urllib.parse.urlsplit(req.full_url)
        headers = {k.lower(): v for k, v in req.header_items()}
        status, body, extra = self.route(req.get_method(), url.path,
                                         urllib.parse.parse_qs(url.query), headers, req.data)
        msg = email.message.Message()
        msg["Content-Type"] = "application/json"
        for k, v in extra.items():
            msg[k] = v
        resp = urllib.request.addinfourl(io.BytesIO(json.dumps(body).encode()), msg, req.full_url, status)
        resp.msg = "fake"
        return resp

    https_open = http_open
```

Tiếp theo là client bạn sẽ giữ lại dùng. Gặp 429 nó chờ đúng số giây server yêu cầu rồi thử lại, và nó đi theo `nextCursor` đến trang cuối. Kích thước trang bị chặn ở 250, mức tối đa trong [tài liệu phân trang](https://docs.n8n.io/connect/n8n-api/pagination) (mặc định là 100).

```python
import json, time, urllib.error, urllib.parse, urllib.request

class N8nClient:
    """Small stdlib client: trigger a webhook, page through executions."""

    def __init__(self, base_url, api_key=None, webhook_token=None, opener=None):
        self.base = base_url.rstrip("/")
        self.api_key, self.webhook_token = api_key, webhook_token
        self.opener = opener or urllib.request.build_opener()

    def _call(self, method, path, query=None, body=None, headers=None, tries=3):
        url = self.base + path + ("?" + urllib.parse.urlencode(query) if query else "")
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
        if data is not None:
            req.add_header("Content-Type", "application/json")
        for attempt in range(tries):
            try:
                with self.opener.open(req, timeout=30) as r:
                    return r.status, json.loads(r.read() or b"null")
            except urllib.error.HTTPError as e:
                if e.code == 429 and attempt < tries - 1:
                    wait = int(e.headers.get("Retry-After", "1"))
                    print(f"  429 from server, waiting {wait}s (attempt {attempt + 1})")
                    time.sleep(wait)
                    continue
                return e.code, json.loads(e.read() or b"null")

    def trigger(self, path, payload, test=False):
        prefix = "/webhook-test/" if test else "/webhook/"
        headers = {"X-Webhook-Token": self.webhook_token} if self.webhook_token else {}
        return self._call("POST", prefix + path, body=payload, headers=headers)

    def executions(self, status=None, page_size=100):
        query = {"limit": min(page_size, 250)}  # the API maximum is 250
        if status:
            query["status"] = status
        while True:
            code, page = self._call("GET", "/api/v1/executions", query,
                                    headers={"X-N8N-API-KEY": self.api_key})
            if code != 200:
                raise RuntimeError(f"API returned {code}: {page}")
            yield from page["data"]
            if not page.get("nextCursor"):
                return
            query["cursor"] = page["nextCursor"]
```

Và lần chạy thử với server giả:

```python
fake = FakeN8n(api_key="test-key", webhook_token="s3cret")
opener = urllib.request.build_opener(fake)   # real use: leave opener out
n8n = N8nClient("http://localhost:5678", api_key="test-key",
                webhook_token="s3cret", opener=opener)

print("good token  ->", n8n.trigger("new-lead", {"email": "a@example.com"}))
print("test URL    ->", n8n.trigger("new-lead", {}, test=True))
n8n.webhook_token = "wrong"
print("wrong token ->", n8n.trigger("new-lead", {"email": "b@example.com"}))
n8n.webhook_token = "s3cret"

ids = [e["id"] for e in n8n.executions(page_size=2)]
print("all executions, pages of 2:", ids)
print("failed only:", [e["id"] for e in n8n.executions(status="error")])
bad = N8nClient("http://localhost:5678", api_key="nope", opener=opener)
try:
    list(bad.executions())
except RuntimeError as err:
    print("bad key ->", err)
```

Kết quả trong lần chạy này:

```text
good token  -> (200, {'received': {'email': 'a@example.com'}})
test URL    -> (404, {'message': 'test webhook not listening'})
wrong token -> (403, {'message': 'wrong token'})
  429 from server, waiting 1s (attempt 1)
all executions, pages of 2: [1, 2, 3, 4, 5, 6]
failed only: [3, 5]
bad key -> API returned 401: {'message': 'Unauthorized'}
```

Điều này chứng minh được gì: client dựng đúng URL và header, đi qua cả ba trang, lọc theo trạng thái, chờ một lần khi gặp 429, và báo lỗi khi key sai. Request webhook bị từ chối không tạo thêm execution, khớp với quy tắc trong tài liệu là request hỏng trước khi workflow bắt đầu thì không bị tính. Điều nó không chứng minh: mã trạng thái và nội dung chính xác mà n8n thật trả về. Hãy đối chiếu với instance của bạn.

**Dùng thật:** bỏ tham số `opener=`, đặt `base_url` là địa chỉ instance (Cloud: `https://<name>.app.n8n.cloud`), đọc key từ biến môi trường, và trong Webhook node chọn **Header auth** với đúng tên header và giá trị. Bộ lọc `status` nhận các giá trị như `error`, `success`, `waiting`, theo [tài liệu API executions](https://docs.n8n.io/connect/n8n-api/build-and-run/executions). Đừng để key nằm trong code; cách giữ key có trong bài [lưu API key an toàn](@guide:api-key-safety).

## Đi sâu: những giới hạn gây đau về sau

**URL test và URL production.** Mỗi Webhook node có hai URL. URL test nghe trong 120 giây sau khi bạn bấm "Listen for test event" và hiện dữ liệu trong trình soạn. URL production chỉ chạy sau khi publish và không hiện dữ liệu trong trình soạn ([trang lỗi thường gặp](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/common-issues)). Phần đường dẫn mặc định là `webhook` và `webhook-test`, đổi được bằng `N8N_ENDPOINT_WEBHOOK` và `N8N_ENDPOINT_WEBHOOK_TEST` khi tự host ([biến môi trường endpoint](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/endpoints)).

**Kích thước payload.** [Tài liệu Webhook node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook) ghi tối đa 16 MB. Khi tự host, `N8N_PAYLOAD_SIZE_MAX` đổi được mức này. Với tệp, hãy gửi đường link chứ đừng gửi cả tệp.

**Bảo vệ webhook.** Node có Basic auth, Header auth, JWT auth, n8n User Auth và None, cùng ô "IP(s) Allowlist" trả 403 cho địa chỉ khác. Nếu bên gửi có ký request, hãy kiểm tra chữ ký trong workflow, như bài [webhook là gì](@guide:webhook) hướng dẫn.

**Giới hạn tốc độ API.** Từ n8n 2.47.0, admin có thể bật giới hạn theo từng API key. Mặc định đang tắt. Khi bật, mức mặc định là 1.200 lần đọc và 600 lần ghi mỗi 60 giây cho mọi endpoint, và 1.000 đọc, 500 ghi cho mỗi endpoint ([tài liệu rate limit](https://docs.n8n.io/connect/n8n-api/rate-limits)). Vượt mức sẽ nhận 429 kèm `Retry-After`. Cách xử lý chung có trong bài [lỗi 429 và thử lại](@guide:rate-limit-429).

**Phạm vi quyền của key.** Key có scope dùng được trên mọi gói từ n8n 2.14.0. Trước đó, key không phải Enterprise có toàn quyền. Liệt kê execution cần scope `execution:list`. Script theo dõi chỉ nên có đúng quyền đó.

**Thử lại an toàn.** Từ 2.45.0, request POST có thể mang header `Idempotency-Key`, để lần gửi lại trả về phản hồi đầu tiên thay vì chạy hai lần. Header này không áp cho webhook. Với webhook, hãy tự lọc trùng trong workflow.

**Chạy đồng thời.** Trên Cloud, lượt chạy vượt giới hạn của gói sẽ xếp hàng và chạy lần lượt. Tự host ở chế độ thường thì không giới hạn cho đến khi bạn đặt `N8N_CONCURRENCY_PRODUCTION_LIMIT` ([tài liệu concurrency](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/control-concurrency)).

**Không dùng API?** Đặt `N8N_PUBLIC_API_DISABLED=true` trên máy tự host, như [tài liệu n8n khuyên](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/disable-the-public-api). Phần gia cố máy chủ còn lại nằm trong bài [cài n8n bằng Docker](@guide:n8n-docker).

## Quan điểm của chúng tôi: chọn gói nào

Đây là nhận định, không phải số đo.

- **Dưới khoảng 2.500 lượt và không rành máy chủ:** Starter. Bạn trả tiền để khỏi phải trực đêm. Nhớ log chỉ giữ 7 ngày: lỗi phát hiện vào ngày thứ 8 là mất dấu.
- **Vài webhook đông, hoặc cần 30 ngày lịch sử:** Pro. Chênh lệch so với Starter nhỏ hơn nhiều so với một buổi tối mất trắng vì máy tự host sập.
- **Đã quen chạy máy chủ, hoặc lưu lượng khó đoán:** bản Community. Không thấy mô tả hạn mức lượt chạy, nên webhook bị spam chỉ tốn CPU, không ra hóa đơn. Đổi lại, cập nhật, sao lưu, TLS và khóa mã hóa giờ là việc của bạn.
- **Cần SSO, môi trường hay Git:** đó là Business hoặc Enterprise. Bản Community không có cả ba.

Một đánh đổi hay bị bỏ qua: trên Cloud, trigger chạy loạn hiện ra thành hạn mức bị ăn mòn. Tự host, nó hiện ra thành máy chủ ì ạch lúc 3 giờ sáng. Không bên nào miễn phí.

## Bẫy thường gặp, và khi nào không áp dụng

- **Đếm bước thay vì đếm lượt chạy.** Đó là thói quen từ Zapier và Make. Trong n8n, bước là miễn phí, trigger mới tốn. Bài [chi phí chạy AI agent](@guide:agent-cost) nói về cái bẫy tương tự với lời gọi AI bên trong workflow, khoản này do nhà cung cấp AI tính, không phải n8n.
- **Hẹn giờ mỗi phút "cho chắc".** Thế là 43.200 lượt trong 30 ngày, vượt cả gói Business. Nếu nguồn hỗ trợ, hãy dùng polling: lần hỏi không có dữ liệu thì không bị tính.
- **Thử bằng URL production.** Mỗi request thử là một lượt chạy thật, có tính. Khi đang dựng, dùng URL test.
- **Để hết hạn dùng thử khi còn việc bên trong.** Instance bị xóa. Tải workflow về trước.
- **Không áp dụng** cho hợp đồng Enterprise, ưu đãi Startup mà trang giá nhắc tới, hay phần dùng AI tính bằng credit. Số liệu gói ở đây có thể đã cũ khi bạn đọc, hãy xem lại trang của nhà cung cấp.

## Nguồn (kiểm tra 2026-12-06)

Giá, hạn mức và thời gian giữ log lấy từ [trang giá n8n](https://n8n.io/pricing/). Quy tắc đếm lấy từ [Understand executions](https://docs.n8n.io/build/understand-workflows/understand-executions). Chi tiết API lấy từ các trang xác thực, phân trang, rate limit và executions đã dẫn ở trên. Giới hạn của bản Community lấy từ trang tính năng và license FAQ. Kết quả script là của lần chạy trong sandbox này. Số của bạn sẽ khác.

## Câu hỏi thường gặp

### n8n có miễn phí không?

Bản Community tự host là miễn phí theo Sustainable Use License, có giới hạn về dùng thương mại như cho thuê n8n như một dịch vụ. n8n Cloud có 14 ngày dùng thử, sau đó là các gói trả phí từ 20 EUR mỗi tháng nếu trả theo năm (kiểm tra 2026-12-06).

### Chạy thử có bị tính vào giới hạn execution không?

Không. Chạy tay trong trình soạn, workflow con và error workflow không bị tính. Lượt chạy production do hẹn giờ, polling có dữ liệu mới và webhook khởi động thì bị tính.

### Workflow nhiều node hơn có tốn hơn không?

Không, nếu tính theo execution. Trang giá nói một lượt chạy chỉ tính một lần, dù có bao nhiêu bước hay xử lý bao nhiêu dữ liệu. Nhiều node vẫn có thể làm lượt chạy lâu hơn và tốn thêm phí AI hay API bên ngoài n8n.

### Dùng n8n API trong bản dùng thử được không?

Không. Tài liệu nói API không có trong bản dùng thử. API có trên Cloud Starter, Pro, Enterprise và mọi bản tự host.

### Webhook khác n8n API thế nào?

Webhook khởi động một workflow cụ thể khi có ai gửi dữ liệu tới URL của nó. API dùng để quản lý instance: liệt kê workflow và execution, chạy lại hay dừng lượt chạy, và nhiều việc khác, bằng một API key.
