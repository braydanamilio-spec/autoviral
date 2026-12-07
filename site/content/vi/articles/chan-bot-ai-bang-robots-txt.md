---
id: ai-crawlers
title: Chặn bot AI bằng robots.txt mà vẫn hiện trên tìm kiếm AI
description: Bot nào để huấn luyện, bot nào để tìm kiếm, mẫu robots.txt dán dùng ngay, và đoạn Python kiểm tra, vì mỗi bản Python có thể đọc luật khác nhau.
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

Nhớ đổi `/private/` và địa chỉ sitemap thành của bạn. Nếu thích điền biểu mẫu hơn, hãy dùng [công cụ tạo robots.txt và llms.txt](/vi/apps/llms-txt-robots-generator/).

## Bot nào làm việc gì

Bảng dưới tóm tắt tài liệu của chính từng hãng, chúng tôi đọc ngày 2026-12-05. Tên bot và chính sách có thể thay đổi, nên hãy mở nguồn trước khi sửa tệp đang chạy thật.

| Tên trong robots.txt | Hãng | Mục đích theo tài liệu | Ghi chú |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Dữ liệu có thể dùng để huấn luyện | Cài đặt độc lập với bot tìm kiếm |
| `OAI-SearchBot` | OpenAI | Hiển thị trang trong ChatGPT search | Chặn thì trang không xuất hiện trong câu trả lời tìm kiếm; liên kết điều hướng vẫn có thể còn |
| `ChatGPT-User` | OpenAI | Truy cập do người dùng yêu cầu | robots.txt "may not apply" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Thu thập nội dung có thể dùng huấn luyện | Có hỗ trợ `Crawl-delay` |
| `Claude-SearchBot` | Anthropic | Cải thiện kết quả tìm kiếm | Chặn có thể giảm hiển thị |
| `Claude-User` | Anthropic | Mở trang để trả lời câu hỏi của người dùng | Chặn thì Claude không lấy được trang đó cho người hỏi |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Huấn luyện mô hình Gemini sau này và [grounding trong sản phẩm Gemini](https://developers.google.com/crawling/docs/google-extended); không ảnh hưởng Google Search | Không có user-agent HTTP riêng; chặn có thể khiến bạn không còn là nguồn ở đó |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Kết quả tìm kiếm Perplexity | Hãng nói không dùng để huấn luyện mô hình nền |
| `Perplexity-User` | Perplexity | Truy cập do người dùng yêu cầu | Hãng nói thường bỏ qua robots.txt |

Các dòng "do người dùng yêu cầu" cho thấy giới hạn: robots.txt không bảo đảm rằng sẽ không có máy nào đọc trang của bạn.

## Ba điều robots.txt không làm được

- **Không phải bảo mật.** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) ghi rõ các luật này không phải hình thức cấp quyền truy cập. Tài liệu riêng tư phải nằm sau lớp đăng nhập.
- **Không xóa trang khỏi Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) nói trang bị chặn vẫn có thể được lập chỉ mục nếu có nơi khác liên kết tới. Muốn loại khỏi kết quả, dùng `noindex` hoặc mật khẩu.
- **Không lấy lại được dữ liệu đã thu thập.** Anthropic mô tả việc chặn `ClaudeBot` là tín hiệu để loại tài liệu **tương lai** khỏi tập huấn luyện.

## Cái bẫy về thứ tự luật

RFC 9309 quy định: luật **khớp dài nhất** được áp dụng, và nếu một dòng `Allow` và một dòng `Disallow` tương đương nhau thì nên chọn `Allow`. Nhiều người lại nghĩ dòng viết trước sẽ thắng.

Chúng tôi chạy cùng một tệp bằng `urllib.robotparser` trong [thư viện chuẩn Python](https://docs.python.org/3/library/urllib.robotparser.html). Tệp có `Disallow: /private/` đứng trước `Allow: /private/press/`:

| Python | Bot tìm kiếm có được đọc `/private/press/a`? |
| --- | --- |
| 3.9.6 | Không (luật đứng trước thắng) |
| 3.15.2 | Có (đúng kiểu khớp dài nhất) |

Chúng tôi chỉ thử hai phiên bản này, trên macOS. Bài học thực tế: đừng tin một công cụ kiểm tra khi chưa biết nó khớp luật theo cách nào. Để an toàn với cả hai cách đọc, hãy đặt dòng `Allow` hẹp **trước** dòng `Disallow` rộng.

## Kiểm tra tệp của bạn trong 5 phút

Đoạn mã dưới đây chỉ dùng thư viện chuẩn. Thay nội dung `ROBOTS` bằng tệp của bạn rồi chạy `python3 check_robots.py`. Cột `rfc` là bộ khớp luật rút gọn chúng tôi viết theo RFC 9309 (đủ cho `*` và `$`). Cột `stdlib` là câu trả lời của bản Python trên máy bạn.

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

Với tệp mẫu, hãy để ý kết quả sau (tệp của bạn sẽ cho giá trị theo luật của bạn): `GPTBot` phải là `False` với mọi đường dẫn, còn `OAI-SearchBot` phải là `True` với `/guide/`. Nếu hai cột khác nhau, kết quả của tệp đang phụ thuộc vào công cụ nào đọc nó, nên hãy đổi thứ tự các dòng.

Một chi tiết dễ sai: khi có nhóm riêng cho một bot, bot đó **chỉ** dùng nhóm riêng, không cộng thêm nhóm `*`. Trong mẫu đầu bài, `GPTBot` bị chặn toàn bộ nên không mất gì. Nhưng nếu bạn tạo nhóm riêng cho một bot chỉ để thêm `Crawl-delay`, hãy chép cả các dòng `Disallow` vào nhóm đó.

## Có cần llms.txt không?

[llms.txt](https://llmstxt.org/) là một **đề xuất** công bố tháng 9 năm 2024: một tệp Markdown, thường đặt ở gốc trang, bắt buộc có tiêu đề H1, sau đó là phần tóm tắt và danh sách liên kết không bắt buộc. Tệp này không chặn gì cả.

Với Google Search, [tài liệu chính thức](https://developers.google.com/search/docs/appearance/ai-features) nói Google không dùng các tệp này, và có chúng cũng không giúp hay hại gì đến thứ hạng. Hãy coi llms.txt là phần bổ sung cho những công cụ chọn đọc nó, không phải mẹo SEO.

## Đi sâu hơn

Sau khi đưa tệp lên, mở `https://example.com/robots.txt` (thay bằng tên miền của bạn) để chắc chắn máy chủ trả về đúng nội dung. Theo RFC 9309, bot không nên dùng bản cache quá 24 giờ (trừ khi không tải được tệp), và OpenAI cho biết thay đổi liên quan đến tìm kiếm mất khoảng 24 giờ mới có hiệu lực.

Sau đó đọc nhật ký (log) của máy chủ. Chuỗi user-agent có thể bị giả mạo, nên nếu chặn ở tường lửa, hãy đối chiếu với danh sách IP mà hãng công bố (OpenAI và Perplexity có công bố). Anthropic lưu ý chặn theo IP có thể không giữ được lựa chọn từ chối của bạn một cách đáng tin cậy.

Đọc thêm: [dùng AI an toàn](@guide:safety), [token là gì](@guide:tokens), [MCP là gì](@guide:mcp), [bảo mật dữ liệu và cài đặt riêng tư](@guide:ai-privacy-checklist) và [lỗi bịa thông tin của AI](@guide:hallucination).

## Câu hỏi thường gặp

### Chặn GPTBot có làm mất lượt xem từ ChatGPT không?

Theo tài liệu OpenAI, `GPTBot` và `OAI-SearchBot` được cài đặt độc lập. Chặn `GPTBot` nhưng cho phép `OAI-SearchBot` là cấu hình hợp lệ.

### Chặn Google-Extended có tụt hạng Google không?

Google mô tả `Google-Extended` là token điều khiển, tách khỏi `Googlebot` dùng cho Search. Đừng chặn `Googlebot` nếu bạn còn muốn xuất hiện trên Google.

### Muốn chặn hết bot AI thì sao?

Bảng chỉ gồm OpenAI, Anthropic, Google và Perplexity. Thêm các tên này vào nhóm `Disallow: /`, cùng những bot khác bạn thấy trong nhật ký máy chủ; robots.txt không bảo đảm chặn được mọi bot AI. Cái giá là bạn mất cơ hội được trích dẫn trên công cụ tìm kiếm AI, và lượt truy cập do người dùng yêu cầu vẫn có thể xảy ra.

### Bao lâu nên xem lại tệp một lần?

Vài tháng một lần. Các hãng có thể thêm tên bot mới, và tên nào bạn không liệt kê sẽ rơi vào nhóm `*`.
