---
id: ai-crawlers
title: Chặn bot AI bằng robots.txt mà vẫn hiện trên AI search
description: Bot nào dùng để huấn luyện, bot nào để tìm kiếm, mẫu robots.txt dán được ngay, và đoạn Python kiểm tra vì thư viện chuẩn có thể trả lời khác nhau.
order: 201
category: workflows
tags: robots.txt|bot AI|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Chọn mục tiêu>Tra đúng tên bot>Viết robots.txt>Chạy kiểm tra>Xem log máy chủ
glance: Huấn luyện=GPTBot, ClaudeBot|Tìm kiếm=OAI-SearchBot, Claude-SearchBot|Không phải=hàng rào bảo mật
anchors: chặn bot AI|robots.txt cho AI|chặn GPTBot|llms.txt là gì
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;Đề xuất llms.txt|https://llmstxt.org/
related: safety, mcp, tokens
level: Người mới
value: Mẫu robots.txt tách bot huấn luyện khỏi bot tìm kiếm, bộ khớp luật theo RFC 9309 chạy được, và kết quả đo cho thấy Python 3.9.6 và 3.15.2 đọc cùng một tệp ra đáp án khác nhau.
format: mini-project
opening: question
date: 2026-12-30
publish_at: 2026-12-30T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Làm sao không cho bài viết của bạn đi vào dữ liệu huấn luyện AI, mà vẫn được trích dẫn khi người ta hỏi ChatGPT hay Claude? Trả lời ngắn: trong `robots.txt`, **chặn bot huấn luyện** (`GPTBot`, `ClaudeBot`, token `Google-Extended`) và **đừng chặn bot tìm kiếm** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Dán mẫu này vào tệp `robots.txt` ở gốc tên miền:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Nhớ đổi `/private/` và địa chỉ sitemap thành của bạn. Muốn tạo bằng giao diện, dùng [công cụ tạo robots.txt và llms.txt](/vi/apps/llms-txt-robots-generator/).

## Bot nào làm việc gì

Bảng dưới tóm tắt tài liệu của từng hãng, chúng tôi đọc ngày 05/12/2026. Tên bot và chính sách có thể đổi, hãy mở nguồn trước khi sửa tệp thật.

| Tên trong robots.txt | Hãng | Mục đích theo tài liệu | Ghi chú |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Dữ liệu có thể dùng để huấn luyện | Cài đặt độc lập với bot tìm kiếm |
| `OAI-SearchBot` | OpenAI | Hiển thị trang trong ChatGPT search | Chặn thì không xuất hiện trong câu trả lời tìm kiếm, vẫn có thể là liên kết điều hướng |
| `ChatGPT-User` | OpenAI | Truy cập do người dùng yêu cầu | robots.txt "may not apply" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Thu thập nội dung có thể dùng huấn luyện | Có hỗ trợ `Crawl-delay` |
| `Claude-SearchBot` | Anthropic | Cải thiện kết quả tìm kiếm | Chặn có thể giảm hiển thị |
| `Claude-User` | Anthropic | Mở trang để trả lời câu hỏi của người dùng | Chặn thì Claude không lấy được trang đó cho người hỏi |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Huấn luyện mô hình Gemini sau này và [grounding trong sản phẩm Gemini](https://developers.google.com/crawling/docs/google-extended); không ảnh hưởng Google Search | Không có user-agent HTTP riêng; chặn có thể khiến bạn không còn là nguồn ở đó |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Kết quả tìm kiếm Perplexity | Hãng nói không dùng để huấn luyện mô hình nền |
| `Perplexity-User` | Perplexity | Truy cập do người dùng yêu cầu | Hãng nói thường bỏ qua robots.txt |

Các dòng "do người dùng yêu cầu" cho thấy giới hạn: robots.txt không đảm bảo chặn được mọi lượt đọc.

## Ba điều robots.txt không làm được

- **Không phải bảo mật.** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) ghi rõ các luật này không phải hình thức cấp quyền truy cập. Tài liệu riêng tư phải đứng sau đăng nhập.
- **Không xoá trang khỏi Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) nói trang bị chặn vẫn có thể được lập chỉ mục nếu có nơi khác liên kết tới. Muốn loại khỏi kết quả, dùng `noindex` hoặc mật khẩu.
- **Không lấy lại dữ liệu đã thu.** Anthropic mô tả việc chặn `ClaudeBot` là tín hiệu để loại tài liệu **tương lai** khỏi tập huấn luyện.

## Cái bẫy khi tự viết luật

RFC 9309 quy định: luật **khớp dài nhất** thắng, nếu `Allow` và `Disallow` dài bằng nhau thì nên chọn `Allow`. Nhiều người lại nghĩ luật viết trước thắng.

Chúng tôi chạy cùng một tệp bằng `urllib.robotparser` trong [thư viện chuẩn Python](https://docs.python.org/3/library/urllib.robotparser.html). Tệp có `Disallow: /private/` đứng trước `Allow: /private/press/`:

| Python | Bot tìm kiếm có được đọc `/private/press/a`? |
| --- | --- |
| 3.9.6 | Không (luật đứng trước thắng) |
| 3.15.2 | Có (đúng kiểu khớp dài nhất) |

Chúng tôi chỉ thử hai phiên bản này, trên macOS. Hệ quả thực tế: đừng tin một công cụ kiểm tra khi chưa biết nó khớp luật theo cách nào. Để an toàn với cả hai kiểu đọc, đặt dòng `Allow` hẹp **trước** dòng `Disallow` rộng.

## Kiểm tra tệp của bạn trong 5 phút

Đoạn mã dưới chỉ dùng thư viện chuẩn. Thay nội dung `ROBOTS` bằng tệp của bạn rồi chạy `python3 check_robots.py`. Cột `rfc` là bộ khớp luật chúng tôi viết theo RFC 9309 (bản rút gọn, đủ cho `*` và `$`), cột `stdlib` là kết quả của Python trên máy bạn.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

Kết quả cần đọc với tệp mẫu (tệp của bạn cho giá trị theo luật của bạn): `GPTBot` phải là `False` với mọi đường dẫn, còn `OAI-SearchBot` phải là `True` với `/guide/`. Nếu hai cột khác nhau, tệp của bạn đang phụ thuộc vào cách đọc. Hãy đổi thứ tự dòng.

Một chi tiết dễ sai: khi có nhóm riêng cho một bot, bot đó **chỉ** dùng nhóm riêng, không cộng thêm nhóm `*`. Trong mẫu đầu bài, `GPTBot` bị chặn toàn bộ nên không sao. Nhưng nếu bạn tạo nhóm riêng cho một bot chỉ để thêm `Crawl-delay`, hãy chép lại các dòng `Disallow` vào nhóm đó.

## Có cần llms.txt không?

[llms.txt](https://llmstxt.org/) là một **đề xuất** công bố tháng 9/2024: tệp Markdown, thường đặt ở gốc trang, bắt buộc có tiêu đề H1; tóm tắt và danh sách liên kết là tuỳ chọn. Nó không chặn gì cả.

Với Google Search, [tài liệu chính thức](https://developers.google.com/search/docs/appearance/ai-features) nói họ không dùng tệp này và có nó cũng không giúp hay hại thứ hạng. Nên coi đây là phần thêm cho công cụ nào chịu đọc, không phải mẹo SEO.

## Đi sâu hơn

Sau khi đăng tệp, mở `https://example.com/robots.txt` (thay bằng tên miền của bạn) để chắc máy chủ trả đúng nội dung. Theo RFC 9309, bot không nên dùng bản lưu đệm quá 24 giờ (trừ khi không tải được), và OpenAI ghi thay đổi cho tìm kiếm mất khoảng 24 giờ.

Rồi xem log máy chủ. Chuỗi user-agent có thể giả mạo, nên muốn chặn ở tường lửa hãy đối chiếu với danh sách IP mà hãng công bố (OpenAI và Perplexity có). Anthropic lưu ý chặn IP không đảm bảo giữ được lựa chọn từ chối.

Đọc thêm: [dùng AI an toàn](@guide:safety), [token là gì](@guide:tokens), [MCP là gì](@guide:mcp), [bảo mật dữ liệu và cài đặt riêng tư](@guide:settings) và [lỗi bịa thông tin của AI](@guide:hallucination).

## Câu hỏi thường gặp

### Chặn GPTBot có làm mất lượt xem từ ChatGPT không?

Theo tài liệu OpenAI, `GPTBot` và `OAI-SearchBot` được cài đặt độc lập. Chặn `GPTBot` nhưng cho phép `OAI-SearchBot` là cấu hình hợp lệ.

### Chặn Google-Extended có tụt hạng Google không?

Google mô tả `Google-Extended` là token điều khiển, tách khỏi `Googlebot` dùng cho Search. Đừng chặn `Googlebot` nếu bạn còn muốn xuất hiện trên Google.

### Muốn chặn hết bot AI thì sao?

Bảng chỉ gồm OpenAI, Anthropic, Google và Perplexity. Thêm các tên này vào nhóm `Disallow: /`, cùng những bot khác bạn thấy trong log; robots.txt không đảm bảo chặn hết. Bạn sẽ đổi lấy việc ít được trích dẫn trên các công cụ tìm kiếm AI, và vẫn không chặn được hết lượt truy cập do người dùng yêu cầu.

### Bao lâu nên xem lại?

Vài tháng một lần. Hãng có thể thêm tên bot mới, và một tên không được liệt kê sẽ rơi vào nhóm `*`.
