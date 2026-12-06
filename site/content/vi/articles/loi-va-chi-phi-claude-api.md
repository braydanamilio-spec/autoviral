---
id: claude-api-errors-and-cost
title: Lỗi và chi phí Claude API: mã lỗi, bảng giá, xem mức dùng
seo_title: Mã lỗi Claude API và cách tính chi phí
description: Toàn bộ mã lỗi Claude API và việc cần làm, script Python tính tiền từ trường usage thật, và nơi xem mức chi tiêu. Giá kiểm tra ngày 2026-12-06.
order: 251
category: agents-tools
tags: Claude API|chi phí API|mã lỗi
tagkeys: claude-api|cost|error-codes
flow: Đọc mã và loại lỗi>Chỉ thử lại lỗi tạm thời>Ghi usage của mỗi phản hồi>Tính tiền bằng script>Đối chiếu với Console
glance: Không thử lại=400, 401, 402, 403, 404, 413|Lỗi về tiền=400 hạn mức tự đặt, 429 trần theo hạng|Số chuẩn=trang Cost trong Console
anchors: mã lỗi Claude API|Claude API lỗi 400|Claude API lỗi 403|cách xem mức dùng Claude API|tính chi phí Claude API
sources: Claude API: lỗi|https://platform.claude.com/docs/en/api/errors;;Bảng giá Claude API|https://platform.claude.com/docs/en/about-claude/pricing;;Claude API: giới hạn tốc độ|https://platform.claude.com/docs/en/api/rate-limits;;Claude: Usage and Cost API|https://platform.claude.com/docs/en/manage-claude/usage-cost-api;;Claude: streaming messages|https://platform.claude.com/docs/en/build-with-claude/streaming
related: agent-cost, rate-limit-429, caching, tokens
level: Trung cấp
value: Một bảng cho mọi mã lỗi Claude API kèm cột có nên thử lại và việc cần kiểm tra trước, script tính tiền từ usage đã ghi (cache, batch, chạy tại Mỹ, hai mức giá Haiku), và đường đi để xem mức dùng thật.
format: troubleshooting
opening: situation
date: 2027-03-23
publish_at: 2027-03-23T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Hôm qua script tóm tắt đơn hàng của bạn chạy ngon. Sáng nay nó dừng với mã `400` và một dòng về hạn mức sử dụng, dù bạn chưa sửa dòng code nào. Hoặc cuối tháng nhìn hóa đơn, con số cao hơn hẳn mức bạn ước. Hai chuyện này chung một gốc: Claude API nói rất rõ cái gì sai và bạn đã dùng bao nhiêu, nhưng chỉ khi bạn đọc đúng trường.

Bài này đi qua cả hai nửa. Trước hết là mọi mã lỗi trên [trang lỗi chính thức](https://platform.claude.com/docs/en/api/errors), đọc ngày 2026-12-06, kèm việc nên làm tiếp. Sau đó là một script Python nhỏ tính tiền từ đối tượng `usage` mà API trả về, và những chỗ để xem chi tiêu thật. Nếu bạn muốn dự đoán một agent tốn bao nhiêu trước khi xây, hãy đọc bài [chi phí chạy AI agent](@guide:agent-cost) trước; bài này là nửa "sau khi chạy": tính tiền những gì đã thật sự chạy.

## Mọi mã lỗi và việc cần làm tiếp

Mỗi lỗi trả về dạng JSON, có đối tượng `error` gồm `type` và `message`, kèm `request_id`. Hãy đọc loại lỗi và thông điệp trước khi làm gì khác.

| Mã | `error.type` | Thường nghĩa là | Thử lại? | Kiểm tra gì trước |
| --- | --- | --- | --- | --- |
| 400 | `invalid_request_error` | Định dạng hoặc nội dung yêu cầu có vấn đề. Cũng xuất hiện khi chạm hạn mức chi tiêu **do chính bạn đặt** | Không | Đọc thông điệp. Thông điệp hạn mức bắt đầu bằng "You have reached your specified" |
| 401 | `authentication_error` | Khóa sai định dạng, đã thu hồi hoặc hết hạn | Không | Đã nạp đúng khóa chưa? Thông điệp bắt đầu "CORS requests are not allowed" nghĩa là gọi thẳng từ trình duyệt: hãy gọi từ máy chủ của bạn |
| 402 | `billing_error` | Vấn đề thanh toán | Không | Thông tin thanh toán trong Claude Console |
| 403 | `permission_error` | Khóa không được phép dùng tài nguyên này | Không | Thiết lập tổ chức và workspace |
| 404 | `not_found_error` | Không tìm thấy tài nguyên | Không | Đường dẫn endpoint và các ID trong URL |
| 409 | `conflict_error` | Yêu cầu xung đột với trạng thái hiện tại của tài nguyên | Sau khi xử lý xung đột | Còn gì khác vừa sửa tài nguyên đó |
| 413 | `request_too_large` | Yêu cầu vượt giới hạn dung lượng (128 MB với Messages) | Không | Gửi ít hơn: chia nhỏ việc hoặc thu nhỏ tệp |
| 429 | `rate_limit_error` | Giới hạn tốc độ, giới hạn tăng tốc (ramp) hoặc trần chi tiêu tháng theo hạng | Tùy | Header `retry-after` và `error.details.error_code` |
| 500 | `api_error` | Lỗi bất ngờ bên trong Anthropic | Có, trừ khi `x-should-retry: false` | Giữ `request_id` để gửi hỗ trợ |
| 504 | `timeout_error` | Yêu cầu quá thời gian khi đang xử lý | Cẩn thận | Dùng streaming hoặc batch cho yêu cầu dài |
| 529 | `overloaded_error` | API tạm quá tải với mọi người dùng | Có, giãn thời gian chờ | Thường không do yêu cầu của bạn; chậm lại |

Vài dòng cần nói thêm:

- **400 có một cái bẫy hay gặp.** Trang lỗi có mục "prefill not supported": các mô hình Claude 4.6 trở về sau từ chối yêu cầu mà tin nhắn cuối là lượt assistant điền sẵn. Nếu bạn chép code mẫu cũ trên mạng, hãy kiểm tra chỗ này trước.
- **429 có ba nguyên nhân.** Trên Messages API, `error_code` là `enforced_spend_limit_reached` khi chạm trần chi tiêu theo hạng, và `ramp_limit_exceeded` khi mức dùng tăng quá gắt. Lỗi 429 do trần chi tiêu không có header `retry-after` và cứ lỗi mãi tới khi được mở lại. Bài [lỗi 429](@guide:rate-limit-429) có sẵn hàm thử lại đã kiểm thử, nên ở đây không lặp lại.
- **413 không tới được API.** Trang lỗi ghi rằng với API của chính Anthropic, Cloudflare trả lỗi này trước.
- **Lỗi có thể tới sau mã 200.** Trong một [stream](https://platform.claude.com/docs/en/build-with-claude/streaming), sự kiện `error` có thể xuất hiện giữa chừng, ví dụ `overloaded_error`. Mã trạng thái đã là 200 nên kiểm tra mã sẽ bỏ sót. Bài [token mỗi giây](@guide:llm-tokens-per-second) có bộ phân tích ném lỗi ra khi gặp sự kiện này.

**SDK đã làm sẵn gì.** Mặc định, SDK chính thức thử lại một yêu cầu lỗi tối đa hai lần. Nó làm theo header `x-should-retry` nếu có; nếu không, nó thử lại lỗi kết nối, quá thời gian, 408, 409, 429 và từ 500 trở lên. Nó chờ theo `retry-after` nếu có, không thì giãn dần từ 0,5 đến 8 giây. Đừng bọc thêm một vòng thử lại nữa bên ngoài mà không tính: thời gian chờ sẽ nhân lên.

## Hai lỗi về tiền trông khác nhau

Đây là chỗ nhiều người nhầm nhất, nên tách riêng:

| Tình huống | Mã | Nhận ra thế nào | Sửa thế nào |
| --- | --- | --- | --- |
| Bạn tự đặt hạn mức chi tiêu cho tổ chức hoặc workspace và đã chạm | 400 `invalid_request_error` | Thông điệp bắt đầu "You have reached your specified API usage limits" (hoặc "workspace API usage limits") | Nâng hoặc bỏ hạn mức trong Console |
| Chạm trần chi tiêu tháng của hạng sử dụng | 429 `rate_limit_error` | `error_code: enforced_spend_limit_reached`, không có `retry-after` | Chờ tới 00:00 UTC ngày 1 tháng sau, hoặc xin lên hạng |

[Trang giới hạn tốc độ](https://platform.claude.com/docs/en/api/rate-limits), xem ngày 2026-12-06, ghi trần tháng là 500 USD cho hạng Start, 1.000 USD cho Build và 200.000 USD cho Scale. Hạng Custom không có trần. Có một ngoại lệ so với bảng trên: hạn mức đặt cho workspace Claude Code có thể trả lỗi 429 kèm header `retry-after` thay vì 400. Các mức này có thể đổi, hãy xem lại trang trước khi lập kế họach dựa vào chúng.

## Tính tiền những gì đã chạy

Mỗi phản hồi có đối tượng `usage`. Trang giới hạn tốc độ liệt kê các trường: `input_tokens` (chỉ token sau điểm cache cuối), `cache_creation_input_tokens`, `cache_read_input_tokens` và `output_tokens`. Tổng đầu vào là tổng ba trường đầu. Tìm kiếm web thêm một bộ đếm trong `server_tool_use`.

Giá dưới đây lấy từ [bảng giá](https://platform.claude.com/docs/en/about-claude/pricing), xem ngày **2026-12-06**, tính bằng USD cho mỗi triệu token. Giá có thể thay đổi: hãy kiểm tra lại trang trước khi dựa vào.

| Mô hình | Đầu vào | Ghi cache 5 phút | Ghi cache 1 giờ | Đọc cache | Đầu ra |
| --- | --- | --- | --- | --- | --- |
| Claude Opus 5.5 | 4 | 5 | 8 | 0,20 | 20 |
| Claude Sonnet 5.5 | 2 | 2,50 | 4 | 0,10 | 10 |
| Claude Sonnet 5 | 2 | 2,50 | 4 | 0,20 | 10 |
| Claude Haiku 5.5, prompt tới 100.000 token | 0,10 | 0,125 | 0,20 | 0,01 | 0,50 |
| Claude Haiku 5.5, prompt trên 100.000 token | 0,50 | 0,625 | 1 | 0,05 | 2,50 |

Cũng trang đó cho biết Batch API rẻ hơn 50% cho đầu vào và đầu ra, chạy suy luận chỉ tại Mỹ (`inference_geo: "us"`) nhân mọi giá token với 1,1 trên các mô hình Claude 4.6 trở về sau, và tìm kiếm web tốn 10 USD cho 1.000 lượt cộng tiền token. Trang còn ghi các mô hình Claude 4.7 trở về sau dùng bộ tách token mới, sinh ra nhiều hơn khoảng 30% token cho cùng một đoạn văn; điều này quan trọng nếu bạn so với hóa đơn cũ. Văn bản tiếng Việt vốn đã tốn token hơn tiếng Anh, xem bài [tiếng Việt tốn bao nhiêu token](@guide:vietnamese-token-cost) và [token là gì](@guide:tokens).

Lưu thành `claude_cost.py`. Sửa `PRICES` khi bảng giá đổi.

```python
import json

# USD per million tokens, Claude API pricing page, checked 2026-12-06.
# (input, 5m cache write, 1h cache write, cache read, output). Re-check before use.
PRICES = {
    "claude-opus-5-5":   (4.00, 5.00, 8.00, 0.20, 20.00),
    "claude-sonnet-5-5": (2.00, 2.50, 4.00, 0.10, 10.00),
    "claude-sonnet-5":   (2.00, 2.50, 4.00, 0.20, 10.00),
    "claude-haiku-5-5":  (0.10, 0.125, 0.20, 0.01, 0.50),   # prompts up to 100,000 tokens
    "claude-haiku-5-5>100k": (0.50, 0.625, 1.00, 0.05, 2.50),
}
WEB_SEARCH_USD = 10 / 1000  # per search, plus tokens

def cost(model, usage, batch=False, us_only=False, cache_ttl="5m"):
    """Price one response from its `usage` object. Returns USD."""
    inp = usage.get("input_tokens", 0)
    write = usage.get("cache_creation_input_tokens", 0)
    read = usage.get("cache_read_input_tokens", 0)
    out = usage.get("output_tokens", 0)
    prompt = inp + write + read  # Haiku 5.5's tier looks at all input tokens
    if model == "claude-haiku-5-5" and prompt > 100_000:
        model = "claude-haiku-5-5>100k"
    p_in, p_w5, p_w1, p_read, p_out = PRICES[model]
    p_write = p_w5 if cache_ttl == "5m" else p_w1
    usd = (inp * p_in + write * p_write + read * p_read + out * p_out) / 1_000_000
    if batch:
        usd *= 0.5   # Batch API: 50% off input and output
    if us_only:
        usd *= 1.1   # inference_geo "us" on models 4.6 and later
    searches = (usage.get("server_tool_use") or {}).get("web_search_requests", 0)
    return usd + searches * WEB_SEARCH_USD

def total_from_log(path, model):
    """Sum a JSONL file where each line is one response's usage object."""
    with open(path) as f:
        return sum(cost(model, json.loads(line)) for line in f if line.strip())
```

Kiểm tra với dữ liệu có hình dạng thật. Đối tượng `usage` đầu tiên được chép từ ví dụ tìm kiếm web trên trang bảng giá.

```python
# The usage object from the web search example on the pricing page
example = {"input_tokens": 105, "output_tokens": 6039,
           "cache_read_input_tokens": 7123, "cache_creation_input_tokens": 7345,
           "server_tool_use": {"web_search_requests": 1}}
for model in ("claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"):
    print(f"{model:18} ${cost(model, example):.4f}")

# Same plain request, normal vs Batch API vs US-only inference
plain = {"input_tokens": 1200, "output_tokens": 300}
print(f"sonnet 5.5 plain ${cost('claude-sonnet-5-5', plain):.4f}  "
      f"batch ${cost('claude-sonnet-5-5', plain, batch=True):.4f}  "
      f"us-only ${cost('claude-sonnet-5-5', plain, us_only=True):.5f}")

# Haiku 5.5 tier switch: 99,000 vs 101,000 prompt tokens, 1,000 output
for prompt in (99_000, 101_000):
    u = {"input_tokens": prompt, "output_tokens": 1000}
    print(f"haiku 5.5, {prompt:,} prompt tokens: ${cost('claude-haiku-5-5', u):.4f}")

# A tiny log, one usage object per line: plain, cache read, cache write
with open("usage_log.jsonl", "w") as f:
    for u in (plain,
              {"input_tokens": 50, "cache_read_input_tokens": 20000, "output_tokens": 400},
              {"input_tokens": 80, "cache_creation_input_tokens": 20000, "output_tokens": 350}):
        f.write(json.dumps(u) + "\n")
print(f"log total on claude-sonnet-5-5: ${total_from_log('usage_log.jsonl', 'claude-sonnet-5-5'):.4f}")
```

Kết quả của chúng tôi (macOS 26.5.2, Python 3.15.2, ngày 2026-12-06). Đây là phép tính trên bảng giá ở trên, nên bạn sẽ ra đúng các số này cho tới khi giá đổi:

```text
claude-haiku-5-5   $0.0140
claude-sonnet-5-5  $0.0897
claude-opus-5-5    $0.1693
sonnet 5.5 plain $0.0054  batch $0.0027  us-only $0.00594
haiku 5.5, 99,000 prompt tokens: $0.0104
haiku 5.5, 101,000 prompt tokens: $0.0530
log total on claude-sonnet-5-5: $0.0652
```

Ba điều đáng chú ý:

1. **Ghi cache chiếm phần lớn trong ví dụ.** Ở dòng Sonnet 5.5, 7.345 token ghi vào cache tốn gấp khoảng 26 lần 7.123 token đọc từ cache. Cache chỉ có lời khi các lần gọi sau đọc lại đúng phần đầu đó. Bài [prompt caching](@guide:caching) giải thích cách giữ nó ổn định.
2. **Bậc giá của Haiku 5.5 là có thật.** Từ 99.000 lên 101.000 token prompt, lần gọi đắt lên khoảng năm lần, vì cả yêu cầu chuyển sang mức giá cao, kể cả phần đọc cache.
3. **Một lần ghi cache có thể nặng hơn nhiều lần gọi thường.** Trong nhật ký ba dòng, yêu cầu ghi 20.000 token vào cache tốn hơn hai yêu cầu kia cộng lại.

## Cách xem mức dùng thật

Phép tính của bạn chỉ là ước lượng. Số của Anthropic mới là hóa đơn. Kiểm tra theo thứ tự này.

1. **Từng phản hồi.** Ghi lại đối tượng `usage` và header `request-id` của mọi lần gọi. Trang lỗi nói mọi phản hồi đều có `request-id`; gửi kèm khi liên hệ hỗ trợ.
2. **Trong Console.** [Trang Usage and Cost API](https://platform.claude.com/docs/en/manage-claude/usage-cost-api) chỉ ra các trang trong Console: Usage tại `platform.claude.com/spending/api-usage` và Cost tại `platform.claude.com/spending/cost`. Tự đặt hạn mức tại `platform.claude.com/spending/spend-limits`. Trang Usage còn có biểu đồ giới hạn tốc độ cho thấy tỉ lệ đọc cache.
3. **Qua API, cho nhóm.** Tổ chức có thể kéo báo cáo bằng Admin API key. Trang này đánh dấu các endpoint dưới đây là bản cũ (legacy) và khuyên dùng Usage and Cost Analytics API mới hơn cho tích hợp mới. Tài khoản Console cá nhân không tạo được Admin API key. Chúng tôi không chạy được lệnh này ở đây vì cần khóa admin:

```sh
curl "https://api.anthropic.com/v1/organizations/usage_report/messages?starting_at=2026-12-01T00:00:00Z&ending_at=2026-12-06T00:00:00Z&group_by[]=model&bucket_width=1d" \
  -H "anthropic-version: 2026-10-21" \
  -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

Cũng trang đó cho biết dữ liệu usage thường xuất hiện trong khoảng 30 phút, dữ liệu chi phí tính theo ngày, và khung thời gian gần nhất có thể chưa đủ. Vì vậy cảnh báo dựa trên nó luôn trễ một chút. Giữ khóa admin xa code ứng dụng; xem bài [lưu API key an toàn](@guide:api-key-safety).

## Đi sâu hơn

**Vì sao số ước lượng lệch với trang Cost.** Thủ phạm hay gặp: token suy nghĩ hoặc token công cụ bạn không đếm, system prompt cho tool use mà API tự thêm (bảng giá ghi 286 token cho Opus 5.5 và Sonnet 5.5 với `auto`), ghi cache 1 giờ bị tính như 5 phút, yêu cầu Haiku vượt 100.000 token, chạy chỉ tại Mỹ, các lần thử lại đều tốn token, và việc dùng playground trong Console không gắn với API key nào. Đối chiếu từng ngày một, nhóm theo mô hình.

**Không có gói miễn phí.** Bảng giá ghi API không có gói miễn phí hay dùng thử tự phục vụ, và mức nạp tối thiểu là 5 USD. Nếu một bài hướng dẫn nói "miễn phí", có lẽ họ đang nói về sản phẩm khác.

**Ý kiến của chúng tôi về hạn mức.** Tự đặt hạn mức chi tiêu thấp hơn hẳn trần của hạng. Khi đó bạn nhận lỗi 400 dễ hiểu, trong tầm kiểm soát của bạn, thay vì lỗi 429 khóa cả tổ chức tới tháng sau. Thêm ngân sách cho từng lượt chạy trong code: gọi `cost()` sau mỗi lần gọi và dừng vòng lặp khi một lượt vượt ngưỡng bạn chọn. Mô hình dự báo trong bài [chi phí chạy AI agent](@guide:agent-cost) giúp bạn chọn ngưỡng đó.

## Lỗi hay gặp, và khi nào không áp dụng

- **So khớp theo chữ trong thông điệp.** Trang lỗi nói có thể xuất hiện `type` và mã lỗi mới, và với một số API chỉ thông điệp mới phân biệt được nguyên nhân. Hãy so theo `type` và `error_code`, rồi tới mã trạng thái, và coi mã lạ là "đừng thử lại mù quáng".
- **Thử lại lỗi 400 hay 401.** Chỉ lặp lại cái sai và có thể chạm giới hạn. Hãy sửa yêu cầu hoặc khóa.
- **Nền tảng đám mây.** Trên Amazon Bedrock hay Google Cloud (Google quản lý), nhà cung cấp đám mây tính tiền theo bảng giá riêng. Bảng trên dành cho Claude API của chính Anthropic.
- **Gói thuê bao.** Các gói của ứng dụng Claude có giới hạn riêng. Bài này chỉ nói về API trả theo token.
- **Fast mode, batch và managed agents** có giá và quy tắc riêng. Script xử lý hệ số batch và chạy tại Mỹ, nhưng không tính fast mode hay phí thời gian phiên.

**Nguồn (kiểm tra ngày 2026-12-06)**

- Anthropic: [Errors](https://platform.claude.com/docs/en/api/errors), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Rate limits](https://platform.claude.com/docs/en/api/rate-limits), [Usage and Cost API](https://platform.claude.com/docs/en/manage-claude/usage-cost-api), [Streaming](https://platform.claude.com/docs/en/build-with-claude/streaming)

## Câu hỏi thường gặp

### Lỗi 400 của Claude API nghĩa là gì?

Yêu cầu có vấn đề về định dạng hoặc nội dung, và thông điệp nói rõ chỗ nào. Nó cũng có thể nghĩa là bạn đã chạm hạn mức chi tiêu do chính mình đặt. Đọc thông điệp; thử lại không giúp gì.

### Vì sao khóa đúng mà vẫn bị 403?

Lỗi 403 `permission_error` nghĩa là khóa hợp lệ nhưng không được phép dùng tài nguyên đó. Kiểm tra workspace của khóa và quyền truy cập của tổ chức trong Console. Khóa sai hoặc hết hạn sẽ cho lỗi 401.

### Lỗi 529 có phải do tôi?

Không. Nó nghĩa là API đang tạm quá tải với mọi người dùng. Giãn thời gian chờ rồi thử lại, và giới hạn số lần thử để một sự cố dài không biến thành cơn bão yêu cầu.

### Làm sao xem mình đã tiêu bao nhiêu?

Mở trang Cost trong Claude Console. Muốn ước lượng tức thời, ghi lại `usage` của mỗi phản hồi và tính bằng script ở trên. Nhóm có Admin API key có thể kéo báo cáo chi phí theo ngày.

### Token đọc từ cache có tính vào giới hạn tốc độ không?

Với giới hạn mặc định, token đọc từ cache không tính vào số token đầu vào mỗi phút, còn token ghi cache thì có, theo trang giới hạn tốc độ. Chúng vẫn bị tính tiền theo giá đọc cache.
