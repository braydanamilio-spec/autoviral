---
id: structured-output
title: AI trả về JSON đúng cấu trúc: cách làm chắc chắn
description: Dùng structured output theo JSON Schema rồi kiểm tra lại bằng mã. Có script Python chạy được, vòng thử lại và các lỗi cần xử lý.
order: 204
category: prompting
tags: structured output|JSON|viết prompt
tagkeys: structured-output|json|prompting
flow: Định nghĩa schema>Bật structured output>Xem lý do dừng>Kiểm tra bằng mã>Thử lại kèm lỗi
glance: Nên dùng=schema do API ép|Vẫn cần=kiểm tra trong mã|Chú ý=từ chối và bị cắt
anchors: AI trả về JSON|LLM structured output|ép AI trả về JSON|JSON Schema cho LLM
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Trung cấp
value: Bộ kiểm tra và vòng thử lại chỉ dùng thư viện chuẩn, đã chạy thử, chặn được các giá trị Python mặc định vẫn nhận, kèm bảng triệu chứng và cách sửa.
format: troubleshooting
opening: answer-first
date: 2027-01-06
publish_at: 2027-01-06T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Muốn AI trả về JSON ổn định, hãy làm ba việc. Một, bật tính năng **structured output** của nhà cung cấp kèm JSON Schema, đừng chỉ viết "trả lời bằng JSON". Hai, xem vì sao câu trả lời dừng lại. Ba, **tự kiểm tra kết quả bằng mã** và thử lại có giới hạn, gửi kèm đúng thông báo lỗi. Schema giữ được hình dạng của câu trả lời. Nó không chứng minh giá trị bên trong là đúng.

## Vì sao câu "hãy trả về JSON" hay hỏng

Prompt là lời đề nghị, không phải ràng buộc. Câu trả lời nhìn ổn trong khung chat vẫn có thể làm chương trình của bạn báo lỗi. Các triệu chứng quen thuộc:

| Triệu chứng | Nguyên nhân thường gặp | Cách sửa |
| --- | --- | --- |
| Có lời dẫn trước JSON | Mô hình đang trò chuyện | Dùng structured output; nếu không thì từ chối và thử lại |
| JSON nằm trong khối mã | Thói quen định dạng của khung chat | Chỉ gỡ đúng một lớp bao ngoài |
| Bị đứt giữa chừng | Chạm giới hạn token đầu ra | Xem lý do dừng, tăng giới hạn |
| Số lại thành chuỗi | Chưa nói rõ kiểu dữ liệu | Ghi kiểu trong schema và kiểm tra |
| Tự nghĩ ra nhóm mới | Trường để ngỏ | Dùng `enum` |
| Đúng khuôn, sai giá trị | Mô hình đoán | Kiểm tra nghiệp vụ, người duyệt |

Các dòng đầu là lỗi định dạng. Dòng cuối là chuyện [AI bịa thông tin](@guide:hallucination), bộ phân tích cú pháp không giải quyết được.

## Ba mức kiểm soát

**Mức 1: chỉ dùng prompt.** Liệt kê các trường, đưa một ví dụ, yêu cầu chỉ trả về đối tượng JSON. Cách này dùng được ở mọi nơi, kể cả ứng dụng chat, nhưng không bảo đảm gì. Bạn có thể xem cách [viết prompt tốt hơn](@guide:prompts) và soạn yêu cầu bằng [công cụ tạo prompt](/vi/apps/prompt-builder/).

**Mức 2: JSON mode.** Chế độ này cho ra JSON hợp lệ nhưng không ép theo schema của bạn. [Hướng dẫn của OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) nói rõ: cả JSON mode và Structured Outputs đều cho JSON hợp lệ, chỉ cách sau mới bám schema, và nên dùng nó khi có thể.

**Mức 3: đầu ra bị ràng buộc bởi schema.** Bạn gửi JSON Schema cùng yêu cầu. Đây là lựa chọn nên ưu tiên.

## Mỗi nhà cung cấp gọi thế nào

Tên tham số dưới đây được đọc từ trang chính thức ngày 2026-12-05. Chúng có thể đổi, hãy mở trang gốc trước khi chép.

| Nhà cung cấp | Đặt schema ở đâu | Điều cần biết |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, kiểu `json_schema` | Đối tượng cần `additionalProperties: false`; schema thô không hỗ trợ giới hạn số và độ dài chuỗi |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, kiểu `json_schema`, `strict: true` | Phải xử lý riêng trường hợp từ chối và trả lời dở dang |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` với `mime_type: application/json` và `schema` | Chỉ hỗ trợ một phần JSON Schema; vài từ khoá không được ép |

Mỗi bên chỉ hỗ trợ **một phần** JSON Schema, và phần đó khác nhau. Với Claude API, hàm hỗ trợ trong SDK có thể bỏ ràng buộc không được hỗ trợ khỏi phần gửi đi mà vẫn kiểm tra theo schema gốc. Nếu gửi schema thô có tính năng không hỗ trợ, bạn nhận lỗi 400.

Nếu bạn muốn mô hình gọi hàm của mình chứ không phải trả lời, hãy dùng tool calling. Đó là trường hợp thường gặp ở [AI agent](@guide:agents) và [MCP](@guide:mcp).

## Thiết kế schema để mô hình điền đúng

- Đặt tên trường theo ý nghĩa: `ngay_giao`, đừng đặt `d1`.
- Dùng `enum` cho lựa chọn đóng. Thêm giá trị `khac` hoặc `khong_ro` để mô hình không bị ép phải đoán.
- Cho phép `null` khi đầu vào có thể thiếu thông tin.
- Hạn chế lồng nhiều tầng. Trang của Gemini cảnh báo schema quá lớn hoặc quá sâu có thể bị từ chối.
- Thêm `description` cho trường dễ hiểu nhầm.

Luật của công việc để trong [system prompt](@guide:system-prompts), còn hình dạng dữ liệu để trong schema. Đừng giữ hai bản mô tả khác nhau cho cùng một trường.

## Kiểm tra và thử lại (chạy được)

Script chỉ cần Python 3.9 trở lên, không dùng mạng, không cần API key. Một mô hình giả trả về ba câu cố định: câu có lời dẫn, câu sai kiểu, câu đúng nhưng nằm trong khối mã. Thông báo trong mã để tiếng Anh để bạn có thể gửi thẳng lại cho mô hình.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Lưu thành `check_json.py` rồi chạy `python3 check_json.py`. Kết quả chúng tôi chạy ngày 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Phép thử này kiểm tra bộ lọc và vòng lặp, không đánh giá mô hình nào. Khi dùng thật, thay hàm lambda bằng hàm gọi API và trả về `(text, stop_reason)`. Hai chuỗi `refusal` và `max_tokens` là giá trị của Claude; với bên khác, bạn đổi giá trị của họ sang hai tên này.

Nếu câu trả lời bị cắt, thử lại với cùng giới hạn nhiều khả năng vẫn hỏng. Hãy tăng giới hạn đầu ra trong hàm `ask`. Xem [token là gì](@guide:tokens) để hiểu giới hạn được tính ra sao.

## Những cái bẫy schema không che được

**Từ chối và bị cắt.** [Trang của Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) cho biết khi mô hình từ chối, phản hồi vẫn có mã 200 với `stop_reason: "refusal"` và nội dung có thể không khớp schema. Dừng vì `max_tokens` thì kết quả có thể dở dang. OpenAI mô tả trường `refusal` và trạng thái `incomplete`.

**Chữ hoa, chữ thường trong enum.** Cũng trang đó cho biết Claude không bảo đảm cách viết hoa của chuỗi `enum` và `const`. Khi dùng Claude, hãy so sánh không phân biệt hoa thường rồi đổi về giá trị chuẩn. Mã mẫu ở trên cố ý so khớp chặt.

**Python khá dễ dãi.** Theo [tài liệu module json](https://docs.python.org/3/library/json.html), `json.loads` chấp nhận `NaN`, `Infinity` và chỉ giữ giá trị cuối khi khoá bị lặp. Hai hàm hook trong script chặn cả hai. Một số cực lớn như `1e999` vẫn được đọc thành vô cực, còn số nguyên 400 chữ số được đọc nguyên vẹn nhưng quá lớn để đổi sang float, nên cần chặn trên cho `price` (bạn tự đặt mức).

**`True` cũng là số nguyên.** Trong Python, `isinstance(True, int)` trả về đúng, nên script dùng `type(...) is int`.

**Đầu vào không tin cậy.** JSON hợp lệ trích từ email vẫn có thể mang giá trị do kẻ xấu cài vào. Đọc cách [chống prompt injection](@guide:prompt-injection) trước khi cho hệ thống tự hành động.

## Khi nào lời khuyên này không hợp

Nếu người đọc trực tiếp câu trả lời, văn bản thường dễ dùng hơn. Nếu đầu ra là bài viết dài, nhét cả vào một chuỗi JSON chỉ thêm rủi ro ký tự thoát. Còn nếu một quy tắc hay biểu thức chính quy trích được chính xác, có thể bạn không cần đến mô hình.

## Đi sâu hơn

Giải mã có ràng buộc (constrained decoding) giới hạn những token mô hình được phép sinh, để đầu ra khớp ngữ pháp dựng từ schema. Anthropic nêu vài hệ quả cần tính trước. Lần đầu dùng một schema sẽ chậm hơn vì phải biên dịch. Ngữ pháp được lưu đệm 24 giờ kể từ lần dùng cuối. Schema phức tạp có thể bị từ chối với lỗi 400, trong đó trường tuỳ chọn và kiểu hợp làm tăng độ phức tạp.

Thứ tự khoá cũng đáng chú ý. Trên Claude API, các trường bắt buộc được xuất trước, trường tuỳ chọn sau. Đừng để bộ đọc dữ liệu phụ thuộc vào thứ tự.

Bản thân JSON Schema có thể được lưu đệm tách khỏi tin nhắn, nên đừng đưa dữ liệu cá nhân hay bí mật vào tên trường hoặc giá trị `enum`.

Cuối cùng, hãy đo trên dữ liệu của chính bạn. Giữ một tệp gồm đầu vào thật và kết quả mong đợi, chạy lại sau mỗi lần đổi prompt, schema hay mô hình. Đếm riêng hai con số: số câu trượt kiểm tra, và số câu qua kiểm tra nhưng sai nội dung.

## Câu hỏi thường gặp

### Structured output có bảo đảm câu trả lời đúng không?

Không. Nó chỉ ràng buộc hình dạng. Tài liệu Gemini cũng khuyên luôn kiểm tra giá trị trong ứng dụng của bạn.

### Không dùng API thì có lấy được JSON không?

Được, bạn nêu danh sách trường và một ví dụ trong khung chat. Hãy coi kết quả là chưa kiểm chứng và cho qua bộ phân tích trước khi dùng.

### Có nên để mã tự sửa JSON hỏng?

Nên thận trọng. Gỡ một lớp khối mã bao ngoài ít rủi ro. Tự đoán dấu ngoặc còn thiếu có thể biến câu trả lời bị cắt thành dữ liệu sai nhưng trông đầy đủ. Hãy thử lại.

### Nên cho thử lại mấy lần?

Chọn một số nhỏ cố định; mã mẫu dùng ba. Nếu vẫn hỏng, ghi log đầu vào và chuyển cho người xử lý, vì có lẽ schema hoặc prompt cần sửa.
