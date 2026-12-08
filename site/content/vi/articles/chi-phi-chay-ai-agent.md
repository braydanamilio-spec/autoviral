---
id: agent-cost
title: Chi phí chạy AI agent: vì sao tăng nhanh và cách tính
description: Công thức và đoạn Python tính tiền một lượt chạy agent theo số bước, giá Claude API ngày 2026-12-06, và mức giảm khi dùng prompt caching.
order: 202
category: agents-tools
tags: AI agent|chi phí API|prompt caching
tagkeys: ai-agent|cost|prompt-caching
flow: Đếm token cố định>Đếm token mỗi bước>Chọn số bước>Tính có và không cache>Đặt giới hạn
glance: Gốc rễ=lịch sử gửi lại mỗi bước|20 bước=595.000 token đầu vào (giả định)|Việc đầu tiên=giới hạn số bước
anchors: chi phí chạy AI agent|giá AI agent|tính tiền Claude API|prompt caching tiết kiệm bao nhiêu
sources: Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Trung cấp
value: Mô hình tính chi phí theo số bước có thể chạy ngay, bảng giá ba mô hình Claude có và không có caching, và các cách giảm chi phí xếp theo mức hiệu quả.
format: experiment
opening: number-from-a-source
date: 2026-12-16
publish_at: 2026-12-16T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Claude Sonnet 5.5 có giá 2 USD cho một triệu token đầu vào và 10 USD cho một triệu token đầu ra ([bảng giá](https://platform.claude.com/docs/en/about-claude/pricing), xem ngày 2026-12-06). Nghe thì rẻ. Nhưng với giả định bên dưới, một agent chạy 20 bước phải đọc **595.000 token đầu vào** và tốn khoảng **1,29 USD một lượt** nếu không dùng cache, hoặc **0,29 USD** nếu cache. Chạy 100 lượt mỗi ngày thì hai cách chênh nhau khoảng 100 USD.

Đây là phép tính dựa trên giả định, không phải hóa đơn thật. Bên dưới có công thức để bạn thay bằng số của mình. Muốn tính nhanh, hãy dùng [công cụ ước tính chi phí agent](/vi/apps/agent-cost-estimator/).

## Vì sao chi phí tăng nhanh hơn số bước

API không tự nhớ giúp bạn. Ở mỗi bước, [agent](@guide:agents) gửi lại system prompt, định nghĩa công cụ, toàn bộ lời gọi công cụ và kết quả trước đó. Vì vậy bước thứ 20 phải trả tiền cho mọi thứ của 19 bước trước đó.

Gọi `S` là phần cố định, `H` là phần mỗi bước thêm vào lịch sử, `n` là số bước. Tổng token đầu vào:

```text
n × S + H × n × (n − 1) / 2
```

Số hạng thứ hai tăng theo bình phương của số bước. Với `S` = 6.000 và `H` = 2.500: 5 bước đọc 55.000 token, 20 bước đọc 595.000, 40 bước đọc 2.190.000. Tăng gấp đôi số bước (từ 20 lên 40) làm token đầu vào tăng khoảng 3,7 lần.

## Giả định của bài

| Thông số | Giá trị | Bạn lấy số thật ở đâu |
| --- | --- | --- |
| System prompt và công cụ | 6.000 token | [Đếm token](https://platform.claude.com/docs/en/build-with-claude/token-counting) trước khi gửi |
| Kết quả công cụ mỗi bước | 2.000 token | Đếm token, hoặc lấy mức tăng tổng đầu vào giữa hai bước trừ đi đầu ra của bước trước |
| Đầu ra mỗi bước | 500 token | Trường `usage` |
| Cache | ghi 5 phút, mọi bước cách nhau dưới 5 phút | Trường đọc và ghi cache trong `usage` |

Định nghĩa công cụ cũng tính là token đầu vào. Trang giá còn nêu một system prompt về công cụ mà API tự chèn thêm, ví dụ 286 token với Sonnet 5.5 ở chế độ `auto`. Chúng tôi đã tính phần này vào con số 6.000.

## Giá dùng trong bài

Đơn vị là USD cho một triệu token, lấy từ [trang giá của Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) ngày 2026-12-06:

| Mô hình | Đầu vào | Ghi cache 5 phút | Đọc cache | Đầu ra |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompt tối đa 100.000 token) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Giá đọc cache bằng 0,05 lần giá đầu vào trên Sonnet 5.5 và Opus 5.5, và 0,1 lần trên Haiku 5.5, theo bảng giá. Haiku 5.5 có bậc giá cao hơn khi prompt quá 100.000 token (đầu vào 0,50, đầu ra 2,50). Agent chạy nhiều bước rất dễ vượt mốc này.

## Chạy phép tính

Lưu thành `agent_cost.py`, sửa `SYSTEM`, `PER_STEP`, `OUT` và các số bước trong vòng lặp `(5, 20, 40)`, rồi chạy `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Kết quả khi chúng tôi chạy script (USD mỗi lượt):

| Mô hình | 5 bước | 20 bước | 40 bước |
| --- | --- | --- | --- |
| Haiku 5.5, không cache / cache | 0,0067 / 0,0036 | 0,0645 / 0,0171 | vượt 100.000 token, bậc giá khác |
| Sonnet 5.5, không cache / cache | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, không cache / cache | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

Ở Sonnet 5.5 chạy 40 bước, caching rẻ hơn gần 7 lần. Ở 5 bước chỉ rẻ hơn khoảng 2 lần, vì chưa có nhiều thứ để đọc lại.

## Các cách giảm chi phí, theo thứ tự ưu tiên

1. **Giới hạn số bước.** Đặt `max_steps` trong vòng lặp để dừng agent khi nó bị kẹt.
2. **Bật [prompt caching](@guide:caching).** Giữ phần đầu prompt cố định: chỉ cần chèn một dấu thời gian ở đầu chỉ dẫn là cache mất tác dụng. Xem [tài liệu](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) về độ dài tối thiểu và thời gian sống.
3. **Cắt kết quả công cụ.** Chỉ trả về 20 dòng liên quan thay vì cả tệp. Trong công thức, `H` nằm ở số hạng bình phương nên giảm nó có tác dụng lớn.
4. **Tóm tắt lịch sử** khi [cửa sổ ngữ cảnh](@guide:context) gần đầy, và chấp nhận rằng sau đó cache phải ghi lại từ đầu.
5. **Chọn mô hình theo việc.** Việc phân loại hay trích xuất có thể giao cho mô hình rẻ hơn, miễn là bạn đã đo chất lượng trước. Xem [cách chọn mô hình](@guide:choosing-an-ai-model).

Thử tính nhanh cách số 3 bằng công thức: ở 20 bước, giảm kết quả công cụ từ 2.000 xuống 500 token sẽ đưa token đầu vào từ 595.000 xuống 310.000, tức giảm gần một nửa.

## Đo thật trước khi tin

Mỗi phản hồi API có trường `usage`. Hãy ghi lại cho từng lượt chạy: số bước, token đầu vào, token ghi cache, token đọc cache và token đầu ra. Nếu từ bước thứ hai trở đi token đọc cache vẫn bằng 0 thì cache không hoạt động.

Sau 20 đến 50 lượt chạy thật, đem ước tính so với nhật ký. Độ phân tán quan trọng hơn con số trung bình: chỉ vài lượt chạy 60 bước cũng có thể chiếm phần lớn hóa đơn.

## Đi sâu hơn

Cách tính trên bỏ qua vài thứ: ghi cache loại 1 giờ đắt hơn, phí công cụ phía máy chủ (trang giá ghi tìm kiếm web 10 USD cho 1.000 lượt, chưa tính token), lượt thử lại khi lỗi, và [token suy luận](https://platform.claude.com/docs/en/build-with-claude/thinking): ba mô hình này bật sẵn tính năng này và tính tiền như đầu ra (vì thế 500 token đầu ra mỗi bước phải gồm cả phần này). Nếu khoảng cách giữa hai bước vượt thời gian sống của cache, bạn trả tiền ghi lại.

Đọc thêm: [token là gì](@guide:tokens), [AI agent là gì](@guide:agents) và [công cụ tính tiết kiệm cache](/vi/apps/prompt-caching-calculator/).

## Câu hỏi thường gặp

### Agent chạy trong ứng dụng trả theo gói thuê bao có tính tiền như vậy không?

Không. Bài này tính cho API trả tiền theo token. Gói thuê bao có hạn mức và quy tắc riêng.

### Đầu vào hay đầu ra quan trọng hơn?

Với các mô hình trên, mỗi token đầu ra đắt gấp 5 lần token đầu vào, nhưng agent chạy nhiều bước thì đọc rất nhiều. Trong ví dụ Sonnet 20 bước không cache, đầu vào là 1,19 USD, đầu ra 0,10 USD.

### Cache có làm câu trả lời kém đi không?

Cache chỉ dùng lại phần prompt đã được xử lý, không thay đổi nội dung bạn gửi. Việc của bạn là giữ phần đầu prompt giống hệt nhau giữa các lần gọi.

### Làm sao chặn hóa đơn bất ngờ?

Đặt giới hạn số bước và token trong mã, đặt hạn mức chi tiêu trong trang quản trị API, và bật cảnh báo khi một lượt chạy vượt ngưỡng bạn chọn.
