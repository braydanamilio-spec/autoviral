---
id: agent-cost
title: Chi phí chạy AI agent: vì sao tăng nhanh và cách tính
description: Công thức và đoạn Python tính tiền một lượt chạy agent theo số bước, giá Claude API ngày 05/12/2026, và mức giảm khi dùng prompt caching.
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
value: Mô hình chi phí chạy được theo số bước, bảng tính cho ba mô hình Claude có và không có caching, và danh sách đòn bẩy xếp theo tác động.
format: experiment
opening: number-from-a-source
date: 2026-12-16
publish_at: 2026-12-16T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Claude Sonnet 5.5 có giá 2 USD cho một triệu token đầu vào và 10 USD cho một triệu token đầu ra ([bảng giá](https://platform.claude.com/docs/en/about-claude/pricing), xem ngày 05/12/2026). Nghe rẻ. Nhưng một agent chạy 20 bước theo giả định bên dưới đọc **595.000 token đầu vào** và tốn khoảng **1,29 USD một lượt** nếu không dùng cache, hoặc **0,29 USD** nếu cache. Một trăm lượt mỗi ngày là chênh nhau khoảng 100 USD.

Đây là phép tính theo giả định, không phải hoá đơn thật. Phần dưới đưa công thức để bạn thay số của mình. Muốn bấm nhanh, dùng [công cụ ước tính chi phí agent](/vi/apps/agent-cost-estimator/).

## Vì sao tiền tăng nhanh hơn số bước

API không nhớ hộ bạn. Ở mỗi bước, [agent](@guide:agents) gửi lại chỉ dẫn hệ thống, định nghĩa công cụ, toàn bộ lời gọi công cụ và kết quả trước đó. Bước thứ 20 phải trả tiền cho mọi thứ của 19 bước trước.

Gọi `S` là phần cố định, `H` là phần mỗi bước thêm vào lịch sử, `n` là số bước. Tổng token đầu vào:

```text
n × S + H × n × (n − 1) / 2
```

Số hạng thứ hai tăng theo bình phương. Với `S` = 6.000, `H` = 2.500: 5 bước đọc 55.000 token, 20 bước đọc 595.000, 40 bước đọc 2.190.000. Số bước gấp đôi (20 lên 40) làm token đầu vào gấp khoảng 3,7 lần.

## Giả định của bài

| Thông số | Giá trị | Bạn lấy số thật ở đâu |
| --- | --- | --- |
| Chỉ dẫn hệ thống và công cụ | 6.000 token | [Đếm token](https://platform.claude.com/docs/en/build-with-claude/token-counting) trước khi gửi |
| Kết quả công cụ mỗi bước | 2.000 token | Đếm token, hoặc mức tăng tổng đầu vào giữa hai bước trừ đầu ra bước trước |
| Đầu ra mỗi bước | 500 token | Trường `usage` |
| Cache | ghi 5 phút, mọi bước cách nhau dưới 5 phút | Trường đọc và ghi cache trong `usage` |

Định nghĩa công cụ cũng là token đầu vào. Trang giá ghi thêm một đoạn chỉ dẫn dùng công cụ do API chèn, ví dụ 286 token với Sonnet 5.5 ở chế độ `auto`. Chúng tôi coi nó nằm trong 6.000.

## Giá dùng trong bài

USD cho một triệu token, theo [trang giá của Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) ngày 05/12/2026:

| Mô hình | Đầu vào | Ghi cache 5 phút | Đọc cache | Đầu ra |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompt tối đa 100.000 token) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Haiku 5.5 có bậc giá cao hơn khi prompt quá 100.000 token (đầu vào 0,50, đầu ra 2,50). Agent chạy dài rất dễ chạm mốc này.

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

Kết quả chúng tôi chạy được (USD một lượt):

| Mô hình | 5 bước | 20 bước | 40 bước |
| --- | --- | --- | --- |
| Haiku 5.5, không cache / cache | 0,0067 / 0,0036 | 0,0645 / 0,0171 | vượt 100.000 token, bậc giá khác |
| Sonnet 5.5, không cache / cache | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, không cache / cache | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

Ở Sonnet 5.5 chạy 40 bước, caching rẻ hơn gần 7 lần. Ở 5 bước chỉ khoảng 2 lần, vì chưa có nhiều thứ để đọc lại.

## Giảm chi phí theo thứ tự

1. **Giới hạn số bước.** Đặt `max_steps` trong vòng lặp. Đây là chốt chặn cho agent bị kẹt.
2. **Bật [prompt caching](@guide:caching).** Giữ phần đầu prompt không đổi: một dấu thời gian chèn ở đầu chỉ dẫn là đủ làm hỏng cache. Xem [tài liệu](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) về độ dài tối thiểu và thời gian sống.
3. **Cắt kết quả công cụ.** Trả 20 dòng liên quan thay vì cả tệp. Trong công thức, `H` nằm ở số hạng bình phương.
4. **Tóm tắt lịch sử** khi [cửa sổ ngữ cảnh](@guide:context) phình to, và chấp nhận phải ghi cache lại sau đó.
5. **Chọn mô hình theo việc.** Việc phân loại hay trích xuất có thể giao cho mô hình rẻ, miễn là bạn đo chất lượng trước. Xem [cách chọn mô hình](@guide:choosing-an-ai-model).

Tính nhanh đòn bẩy số 3 với công thức: giảm kết quả công cụ từ 2.000 xuống 500 token ở 20 bước đưa token đầu vào từ 595.000 xuống 310.000, gần một nửa.

## Đo thật trước khi tin

Mỗi phản hồi API có trường `usage`. Ghi lại theo từng lượt chạy: số bước, token đầu vào, token ghi cache, token đọc cache, token đầu ra. Nếu token đọc cache bằng 0 từ bước thứ hai, cache đang không hoạt động.

So ước tính với log sau 20 đến 50 lượt thật. Phân bố quan trọng hơn trung bình: vài lượt chạy 60 bước có thể chiếm phần lớn hoá đơn.

## Đi sâu hơn

Mô hình trên bỏ qua vài thứ: giá ghi cache 1 giờ cao hơn, phí công cụ phía máy chủ (trang giá ghi tìm kiếm web 10 USD cho 1.000 lượt, chưa tính token), lượt thử lại khi lỗi, và [token suy luận](https://platform.claude.com/docs/en/build-with-claude/thinking): ba mô hình này bật mặc định và tính vào đầu ra (con số 500 token đầu ra mỗi bước phải gồm cả phần này). Nếu khoảng cách giữa hai bước vượt thời gian sống của cache, bạn trả tiền ghi lại.

Đọc thêm: [token là gì](@guide:tokens), [AI agent là gì](@guide:agents) và [công cụ tính tiết kiệm cache](/vi/apps/prompt-caching-calculator/).

## Câu hỏi thường gặp

### Agent chạy trong ứng dụng thuê bao có tính theo cách này không?

Không. Bài này tính theo API trả theo token. Gói thuê bao có hạn mức và quy tắc riêng.

### Giảm đầu ra hay đầu vào quan trọng hơn?

Giá đầu ra mỗi token cao gấp 5 lần đầu vào ở các mô hình trên, nhưng agent nhiều bước đọc rất nhiều. Trong ví dụ Sonnet 20 bước không cache, đầu vào là 1,19 USD, đầu ra 0,10 USD.

### Cache có làm câu trả lời kém đi không?

Cache dùng lại phần prompt đã xử lý, không đổi nội dung bạn gửi. Điều cần để ý là giữ phần đầu giống hệt nhau.

### Làm sao chặn hoá đơn bất ngờ?

Đặt giới hạn bước và token trong mã, đặt hạn mức chi tiêu ở trang quản trị API, và cảnh báo khi một lượt vượt ngưỡng bạn chọn.
