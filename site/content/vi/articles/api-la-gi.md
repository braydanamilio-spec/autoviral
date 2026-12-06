---
id: what-is-api
title: API là gì? Giải thích dễ hiểu cho người dùng AI
description: API cho phép chương trình này yêu cầu chương trình khác. Tìm hiểu request, API key, mã trạng thái, chi phí và chạy thử demo Python không cần mạng.
order: 228
category: basics
tags: API|HTTP|công cụ AI
tagkeys: api|http|ai-tools
flow: Chương trình của bạn>Gửi request kèm key>Máy chủ kiểm tra>Trả response kèm mã>Mã của bạn đọc kết quả
glance: API=hợp đồng giữa các chương trình|Request=phương thức, địa chỉ, header, body|Key=giữ như mật khẩu
anchors: API là gì|API key AI là gì|giải thích API cho người mới|API hoạt động thế nào
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Cơ bản
value: Giải thích API qua đúng các lựa chọn người dùng công cụ AI gặp (chat hay API, key, tính phí), kèm demo gửi và nhận chạy không cần mạng với chín tình huống lỗi.
format: explainer-deep
opening: question
date: 2027-02-19
publish_at: 2027-02-19T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Vì sao bạn đã có tài khoản chat dùng tốt mà công cụ khác vẫn đòi dán "API key"? Vì đó là hai cánh cửa khác nhau. **API** (giao diện lập trình ứng dụng) là cửa dành cho phần mềm: một bộ quy tắc để chương trình này yêu cầu chương trình khác làm gì đó và nhận lại câu trả lời có dạng đoán trước được. Khung chat là cửa dành cho người. Còn key giúp dịch vụ biết tài khoản nào đang gõ cánh cửa dành cho phần mềm.

Nói cụ thể, dùng API của AI nghĩa là chương trình của bạn gửi một **request** (yêu cầu) qua web. Dịch vụ kiểm tra key, làm việc được yêu cầu, rồi trả về **response** (phản hồi) gồm mã trạng thái và dữ liệu. Phần còn lại của bài giải thích lần lượt từng ý trong câu đó.

## Hiểu API mà không cần thuật ngữ

[Từ điển của MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) mô tả API là các tính năng và quy tắc nằm trong một chương trình, cho phép phần mềm khác tương tác với nó, thay vì con người bấm trên màn hình. Trang này cũng gọi nó là một dạng hợp đồng đơn giản.

Chữ đáng nhớ nhất ở đây là "hợp đồng". Bên cung cấp nói rõ bạn được yêu cầu gì, theo dạng nào và sẽ nhận lại gì. Bạn không cần biết bên trong họ làm thế nào. Chừng nào hai bên còn giữ đúng hợp đồng, bên cung cấp có thể thay đổi cách làm bên trong mà chương trình của bạn vẫn chạy bình thường.

Khái niệm này rộng hơn dịch vụ web. Trình duyệt cũng có API cho camera hay vị trí. Khi công cụ AI nói "API", họ thường muốn nói **web API**: bạn dùng hợp đồng đó bằng cách gửi thông điệp qua HTTP, đúng giao thức trình duyệt dùng để tải trang.

## Dùng khung chat hay dùng API?

| Câu hỏi | Ứng dụng chat | API |
| --- | --- | --- |
| Ai thao tác | Bạn gõ | Chương trình của bạn, hoặc công cụ làm thay |
| Bạn gửi gì | Tin nhắn | Dữ liệu có cấu trúc, thường là JSON |
| Nhận lại gì | Chữ trên màn hình | Dữ liệu để mã đọc được |
| Nhận diện bằng gì | Đăng nhập | Key hoặc access token |
| Hợp với | Suy nghĩ, soạn nháp, hỏi một lần | Việc lặp lại, nối các hệ thống |

Đừng mặc định gói chat trả phí đã bao gồm API. Với Claude, [bài trợ giúp của Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) cho biết gói trả phí và Console là hai sản phẩm riêng, API tính tiền riêng. Bài đó cũng nói một số gói có kèm một khoản tín dụng API mỗi tháng. Mỗi nhà cung cấp có điều khoản riêng, nên hãy đọc trang giá trước khi kết nối.

## Bên trong một request có gì

[Trang tổng quan HTTP của MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) liệt kê các phần của một request. Nói theo cách đời thường:

- **Phương thức (method):** loại hành động. `GET` thường để đọc, `POST` để gửi dữ liệu đi xử lý.
- **Địa chỉ (URL):** dịch vụ nào, chức năng nào. Địa chỉ của từng chức năng hay được gọi là endpoint.
- **Header:** các nhãn ghi ngoài phong bì, ví dụ bạn là ai và nội dung theo định dạng gì.
- **Body:** chính nội dung, chẳng hạn đoạn văn bản và các thiết lập, viết bằng JSON.

Một ví dụ thật: [trang tổng quan Claude API](https://platform.claude.com/docs/en/api/overview) ghi địa chỉ gốc `api.anthropic.com` và `POST /v1/messages` để gửi tin nhắn. Trang cũng nêu các header cần có khi gọi HTTP trực tiếp, gồm thông tin xác thực, `anthropic-version` và `content-type`. Thư viện chính thức (SDK) tự thêm phần lớn các mục này.

JSON chỉ là văn bản có các trường đặt tên, ví dụ `{"text": "xin chào"}`. Nếu bạn muốn chính câu trả lời của mô hình theo một cấu trúc cố định, đó là chủ đề khác: xem [cách để AI trả về JSON đúng cấu trúc](@guide:structured-output).

## Dịch vụ trả lại gì

Response gồm **mã trạng thái**, header và thường có body. Hãy đọc mã trước. Ý nghĩa dưới đây theo [bảng mã trạng thái của MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| Mã | Ý nghĩa | Việc làm đầu tiên |
| --- | --- | --- |
| 200 | Yêu cầu thành công | Đọc body |
| 400 | Máy chủ không xử lý vì yêu cầu sai | Kiểm tra body và các trường |
| 401 | Chưa được xác thực | Xem key đã có và đúng chưa |
| 403 | Biết bạn là ai nhưng không cho phép | Xem quyền của tài khoản |
| 404 | Không tìm thấy tài nguyên | Kiểm tra địa chỉ |
| 429 | Gửi quá nhiều trong một khoảng thời gian | Gọi chậm lại; xem [cách xử lý lỗi 429](@guide:rate-limit-429) |
| 500 | Máy chủ gặp sự cố bất ngờ | Chờ rồi thử lại, nhưng giới hạn số lần |

Mã 200 chỉ cho biết việc trao đổi đã thành công. Nó không bảo đảm câu trả lời của AI là đúng. Hãy kiểm tra thông tin quan trọng, vì mô hình có thể [bịa ra thông tin](@guide:hallucination).

## Chạy thử không cần mạng

Script cần Python 3.9 trở lên, không dùng mạng, không cần key thật. Script tạo một đối tượng request thật nhưng không bao giờ gửi đi. Hàm `fake_server` đóng vai bên kia và "tóm tắt" bằng cách trả về câu đầu tiên. Không có AI nào ở đây: mục đích là nhìn thấy hợp đồng. Thông báo trong mã để tiếng Anh, giống cách nhiều API trả lỗi.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Lưu thành `try_api.py` rồi chạy `python3 try_api.py`. Đây là kết quả khi chúng tôi chạy ngày 2026-12-05:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Hãy thay đổi mỗi lần một chỗ và đoán trước mã trạng thái rồi mới chạy. Các dòng `assert` sẽ dừng script nếu một tình huống không còn đúng như mô tả. Để ý thứ tự kiểm tra: địa chỉ, phương thức, key, kích thước, rồi mới đến nội dung. Dịch vụ thật có thứ tự và mã lỗi riêng, nên hãy làm theo tài liệu của họ.

## Key, chi phí và giới hạn

API key giống một mật khẩu có thể tiêu tiền. Đừng để nó trong ảnh chụp màn hình, tài liệu chia sẻ, mã chạy ở trình duyệt hay Git. Bài [cách lưu API key an toàn](@guide:api-key-safety) hướng dẫn nơi cất và việc cần làm khi bị lộ.

API của AI thường tính tiền theo lượng văn bản xử lý, đếm bằng [token](@guide:tokens). Bạn có thể dùng [bảng tra nhanh về token](@res:tokens) để ước lượng. Nhà cung cấp còn giới hạn tốc độ gọi, và có nơi giới hạn cả mức chi. Trang tổng quan Claude ở trên nhắc đến cả hai loại giới hạn này.

Mọi thứ bạn đặt trong request đều rời khỏi máy bạn. Trước khi gửi dữ liệu khách hàng hay dữ liệu cá nhân, hãy đọc điều khoản dữ liệu của nhà cung cấp và rà lại theo [checklist dùng AI an toàn](@res:safety).

## Bạn gặp API ở đâu dù không viết mã

Công cụ tự động hóa nối các ứng dụng qua API và giấu request sau một biểu mẫu. Khi công cụ đó hỏi key, nghĩa là nó sẽ thay bạn gọi dịch vụ bằng tài khoản của bạn. Bài [tự động hóa AI cho người mới](@guide:automation) cho thấy các bước nối với nhau thế nào.

Mô hình AI cũng có thể yêu cầu chương trình của bạn chạy một hàm, và hàm đó có thể lại gọi một API. Đó là [function calling](@guide:function-calling). Còn [MCP](@guide:mcp) là giao thức chung để nối ứng dụng AI với công cụ và dữ liệu, nhờ vậy không phải tự làm từng kết nối từ đầu.

Cũng có chiều ngược lại. Với API, chương trình của bạn đi hỏi. Với [webhook](@guide:webhook), dịch vụ kia chủ động gọi bạn khi có sự kiện.

## Khi nào chưa cần đến API

Nếu một việc mỗi tháng chỉ làm vài lần và bạn tự đọc từng câu trả lời, ứng dụng chat thường là đủ. Dùng API là thêm một key phải giữ, một hóa đơn phải theo dõi và các lỗi phải xử lý. API bắt đầu đáng công khi cùng một dạng đầu vào cứ đến liên tục, hoặc kết quả phải chuyển thẳng sang hệ thống khác.

## Đi sâu hơn

Nhiều web API được gọi là REST hay RESTful, như cách Anthropic mô tả API của họ. Hiểu nôm na là mỗi tài nguyên có một địa chỉ, và bạn thao tác với nó bằng các phương thức HTTP. Đó là một phong cách thiết kế, không bảo đảm hai API sẽ trông giống nhau.

Có ba chi tiết trở nên quan trọng khi mã chạy mà không ai trông. **Timeout:** quyết định chờ tối đa bao lâu. **Thử lại:** đọc lại dữ liệu thường vô hại, nhưng gửi lại một `POST` có thể khiến việc đó chạy hai lần, và bị tính tiền hai lần. Hãy xem tài liệu của nhà cung cấp có cách đánh dấu một yêu cầu lặp lại không. **Phiên bản:** một số API yêu cầu bạn ghi rõ phiên bản, như header `anthropic-version`, để cách API hoạt động không tự thay đổi mà bạn không hay biết.

Kết quả lớn thường được chia trang. Trang tổng quan Claude mô tả các endpoint trả về danh sách: mỗi lần trả một trang, kèm một con trỏ (cursor) để lấy trang tiếp theo. Nếu báo cáo có vẻ thiếu dòng, hãy kiểm tra phân trang trước khi nghi ngờ dữ liệu.

## Câu hỏi thường gặp

### API có giống website không?

Không. Website trả về trang cho người đọc. Web API trả về dữ liệu cho chương trình. Một công ty thường có cả hai, mỗi thứ có quy tắc riêng.

### Không biết lập trình có dùng được API không?

Nhiều khi được. Không ít công cụ chỉ cần bạn dán key. Dù vậy, biết đọc mã trạng thái và biết mình đang gửi dữ liệu gì vẫn giúp ích khi có lỗi.

### Có nên gửi API key cho đồng nghiệp?

Không nên. Nếu nhà cung cấp cho phép, hãy cấp key riêng cho từng người hoặc công cụ để khi cần, bạn thu hồi một key mà không làm hỏng những key khác.

### Vì sao hôm qua gọi được mà hôm nay lỗi?

Đọc mã trạng thái và thông báo lỗi trước. Những chỗ hay gặp là key hết hạn hoặc bị thu hồi, giới hạn tốc độ hoặc mức chi, địa chỉ hay tên mô hình đã đổi, và sự cố phía nhà cung cấp.
