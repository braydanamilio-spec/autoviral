---
id: function-calling
title: Function calling (tool use) là gì? Ví dụ Python
description: Mô hình không tự chạy hàm: nó đề nghị, mã của bạn chạy rồi gửi kết quả lại. Kèm vòng lặp gọi công cụ bằng thư viện chuẩn và các chốt an toàn.
order: 208
category: agents-tools
tags: function calling|tool use|AI agent
tagkeys: function-calling|tool-use|ai-agent
flow: Mô tả công cụ>Mô hình đề nghị gọi>Kiểm tra đề nghị>Chạy mã của bạn>Trả kết quả
glance: Ai chạy mã=ứng dụng của bạn|Nối lời gọi với kết quả=mã định danh lời gọi|Bắt buộc=kiểm tra và giới hạn lượt
anchors: function calling là gì|tool use LLM|AI gọi hàm|cách dùng function calling
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Trung cấp
value: Vòng lặp gọi công cụ chạy offline, đã thử, xử lý lời gọi song song, tên hàm lạ, tra cứu lỗi và thao tác ghi bị từ chối, kèm bảng tên trường của ba API.
format: explainer-deep
opening: definition-contrast
date: 2027-01-25
publish_at: 2027-01-25T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Function calling, còn gọi là tool use, cho phép mô hình ngôn ngữ **đề nghị** chương trình của bạn chạy một hàm. Nó không cho mô hình tự chạy hàm đó. Bạn mô tả các hàm, mô hình trả về tên hàm và tham số, mã của bạn quyết định có chạy hay không, rồi gửi kết quả lại để mô hình hoàn tất câu trả lời.

Khác biệt này rất quan trọng. Mô hình chỉ đề xuất; ứng dụng của bạn mới là bên hành động, và cũng là bên chịu trách nhiệm về hậu quả.

## Một vòng trao đổi, nói đơn giản

Hãy hình dung một khách hàng hỏi bot hỗ trợ xem đơn hàng A100 đang ở đâu. Mô hình chưa từng thấy cơ sở dữ liệu của bạn. Trình tự diễn ra như sau:

1. Ứng dụng gửi câu hỏi kèm mô tả công cụ `get_order`.
2. Mô hình trả lời, đại ý: "hãy gọi `get_order` với `order_id` là A100".
3. Mã của bạn tra đơn hàng.
4. Ứng dụng gửi một yêu cầu mới gồm các tin nhắn trước đó và kết quả tra cứu.
5. Mô hình viết câu trả lời, hoặc đề nghị gọi thêm một công cụ khác.

Bước 2 đến 4 có thể lặp lại. Một vòng lặp chạy cho đến khi mô hình thôi đề nghị chính là phần lõi của hầu hết [AI agent](@guide:agents).

Việc này khác với [bắt AI trả về JSON đúng cấu trúc](@guide:structured-output). Structured output định hình **câu trả lời** bạn nhận được. Function calling là **yêu cầu hành động** xuất hiện giữa cuộc trò chuyện.

## Một định nghĩa công cụ gồm những gì

Một định nghĩa có ba phần: tên, mô tả và schema cho tham số. Trong Claude API, đó là `name`, `description` và `input_schema`. [Tài liệu chính thức](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) nói mô tả chi tiết là yếu tố quan trọng nhất, hơn hẳn mọi yếu tố khác, đối với chất lượng gọi công cụ.

Một mô tả sơ sài chỉ ghi "Lấy đơn hàng". Một mô tả tốt nói rõ công cụ trả về gì, khi nào nên dùng, khi nào không, và từng tham số có dạng ra sao. Ví dụ:

```text
get_order: Tra một đơn hàng theo mã (một chữ cái rồi đến các chữ số).
Trả về trạng thái và thành phố nhận. Dùng khi người dùng hỏi về một đơn
cụ thể. Không tìm được theo tên khách và không thay đổi dữ liệu.
```

Quy tắc ứng xử chung của trợ lý nên đặt trong [system prompt](@guide:system-prompts), còn quy tắc riêng của một hàm thì đặt trong mô tả của hàm đó.

## Cùng một ý, ba bộ tên gọi

Các tên dưới đây được lấy từ trang chính thức ngày 2026-12-05. Hãy mở trang gốc kiểm tra trước khi chép.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Mô hình đề nghị | khối `tool_use` | mục `function_call` | bước `function_call` |
| Tham số | đối tượng `input` | `arguments`, chuỗi JSON cần phân tích | `arguments` |
| Mã lời gọi | `id` | `call_id` | `id` |
| Bạn trả lời | `tool_result` kèm `tool_use_id` | `function_call_output` kèm `call_id` | `function_result` kèm `call_id` |

Với Claude API, phản hồi muốn dùng một công cụ phía ứng dụng sẽ có `stop_reason: "tool_use"`. Kết quả được đặt trong tin nhắn `user` ngay sau tin nhắn của trợ lý, mỗi lời gọi có đúng một kết quả, và các khối kết quả phải đứng trước mọi đoạn văn bản.

Claude còn có **server tool**, ví dụ tìm kiếm web, chạy ở phía Anthropic. Bài này nói về công cụ chạy trong mã của bạn.

## Vòng lặp gọi công cụ chạy được

Script chỉ dùng thư viện chuẩn của Python, không cần API key, không cần mạng. Một đoạn kịch bản soạn sẵn đóng vai mô hình và dùng các khối theo kiểu Claude. Nó đề nghị tra hai đơn cùng lúc, rồi đề nghị hủy đơn, rồi gọi một công cụ không tồn tại. Chuỗi trong mã để tiếng Anh.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

Lưu thành `tool_loop.py` rồi chạy `python3 tool_loop.py`. Kết quả chúng tôi chạy ngày 2026-12-05:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Đọc kết quả từng dòng:

- `t1` thành công, nên dữ liệu được trả về như một kết quả bình thường.
- `t2` thất bại. Vòng lặp không bị sập mà gửi lý do kèm `is_error`, để mô hình tự sửa hoặc báo cho người dùng.
- `t3` là thao tác sẽ làm thay đổi dữ liệu, và hàm `approve` đã từ chối. Không đơn nào bị hủy, và dòng `assert` cuối cùng kiểm tra điều đó.
- `t4` không có trong danh sách. Chỉ những tên bạn đã đăng ký mới được chạy.

Phép thử này kiểm tra vòng lặp và các chốt chặn, không đánh giá khả năng phán đoán của mô hình nào. Khi dùng API thật, hãy thay `lambda` bằng một hàm gửi `messages` cùng các định nghĩa công cụ, rồi trả về `content` và `stop_reason` của phản hồi. Mã mẫu coi khối đầu tiên là câu trả lời cuối và chỉ bắt `LookupError`. Mã thật cần tìm đúng khối văn bản, xử lý các lý do dừng khác và bắt những lỗi mà hàm của bạn thực sự có thể ném ra.

## Quy tắc cần có trước khi cho nó đụng vào dữ liệu thật

Schema chỉ cho mô hình biết nên gửi gì. Mã của bạn vẫn phải tự kiểm tra.

- **Chỉ cho phép tên đã đăng ký.** Tra hàm trong một từ điển. Đừng đưa chuỗi do mô hình chọn vào `eval`, `getattr` trên module hay shell.
- **Kiểm tra tham số.** Xem kiểu, khoảng giá trị và quyền sở hữu. Mã đơn đúng định dạng vẫn có thể là đơn của người khác.
- **Lấy danh tính từ phiên đăng nhập.** Mã người dùng phải đến từ hệ thống đăng nhập, không lấy từ tham số mô hình gửi.
- **Kiểm soát thao tác ghi.** Xóa, thanh toán, gửi đi đều cần người xác nhận hoặc một quy tắc cứng trong mã.
- **Giới hạn số lượt.** Mã mẫu dừng sau năm lượt. Không có giới hạn, một vòng lặp lạc hướng sẽ cứ thế tốn tiền.
- **Trả kết quả gọn.** Chỉ đưa các trường mô hình cần, không đổ cả bản ghi trong cơ sở dữ liệu.

Kết quả công cụ thường mang văn bản từ bên ngoài như email hay trang web. Anthropic khuyên coi nội dung đó là không đáng tin vì nó có thể chứa chỉ thị nhắm vào mô hình. Hãy đọc cách [chống prompt injection](@guide:prompt-injection) trước khi nối công cụ đọc nội dung của người khác với công cụ có quyền hành động.

Muốn có bản in các câu hỏi thiết kế, hãy dùng [checklist thiết kế agent](@res:agents).

## Khi nào không nên dùng

Nếu chương trình đã biết cần gọi hàm nào, cứ gọi thẳng hàm đó. Một bước cố định như "lấy đơn hàng rồi tóm tắt" không cần mô hình quyết định: bạn tự tra cứu, rồi đưa kết quả vào prompt. Cách này dễ kiểm thử hơn và ít chỗ hỏng hơn.

Tool use phát huy tác dụng khi việc chọn công cụ phụ thuộc vào điều người dùng viết. Nếu muốn nhiều ứng dụng AI dùng chung một bộ công cụ, hãy xem [MCP](@guide:mcp), một giao thức để công bố công cụ.

## Đi sâu hơn

**Định nghĩa công cụ tốn token.** Tên, mô tả, schema đều được gửi đi như đầu vào, các khối lời gọi và kết quả cũng vậy. Xem [token là gì](@guide:tokens), và thử [công cụ ước tính chi phí agent](/vi/apps/agent-cost-estimator/) để thấy vòng lặp gửi lại lịch sử tăng ra sao.

**Quá nhiều công cụ khiến mô hình dễ chọn sai.** OpenAI gợi ý, như một mốc tham khảo không bắt buộc, nên giữ dưới 20 hàm khả dụng ở đầu mỗi lượt. Trang của Gemini nói độ chính xác khi chọn công cụ giảm dần khi số công cụ tăng. Hãy gộp các công cụ gần trùng nhau và chỉ nạp công cụ ít dùng khi cần.

**Schema nghiêm ngặt.** Claude và OpenAI đều có `strict: true`. Với OpenAI, chế độ này yêu cầu `additionalProperties: false` ở mỗi đối tượng và mọi thuộc tính phải nằm trong `required`; giá trị tùy chọn được thể hiện bằng cách cho phép `null`. Chế độ nghiêm ngặt chỉ giữ đúng cấu trúc, không bảo đảm giá trị hợp lý. Nếu khi gỡ lỗi bằng tay bạn gặp tham số là một chuỗi JSON hỏng, [công cụ sửa JSON](/vi/apps/llm-json-fixer/) giúp bạn tìm ra chỗ sai.

**Điều khiển việc chọn công cụ.** Mỗi API có thiết lập `tool_choice`: tự động, bắt buộc hoặc không dùng, với cách viết khác nhau. Anthropic ghi rõ một số mô hình không chấp nhận kiểu bắt buộc dùng công cụ, nên hãy kiểm tra trước khi dựa vào nó.

**Lời gọi song song.** Một phản hồi có thể chứa nhiều lời gọi, và bạn phải xử lý hết. Thao tác đọc có thể chạy cùng lúc, còn thao tác ghi thì cần cân nhắc thứ tự trước khi chạy song song.

**Thử lại.** API của mô hình có thể từ chối yêu cầu giữa chừng vòng lặp. Hãy gửi lại yêu cầu API, đừng chạy lại các công cụ đã chạy, và xem cách [xử lý lỗi 429](@guide:rate-limit-429). Với công cụ ghi, hãy lưu lại mã các lời gọi đã thực hiện để khi khởi động lại không bị chạy trùng.

**Đo lường.** Giữ một danh sách câu hỏi kèm công cụ và tham số mong đợi, gồm cả những câu không nên gọi công cụ nào. Chạy lại danh sách này sau mỗi lần đổi mô tả hay mô hình, như trong bài [kiểm thử câu trả lời AI](@guide:llm-eval).

## Câu hỏi thường gặp

### Mô hình có tự chạy mã của tôi không?

Với công cụ do bạn định nghĩa thì không. Nó trả về một lời đề nghị, còn ứng dụng của bạn mới là bên chạy. Server tool do nhà cung cấp làm sẵn là ngoại lệ, vì chúng chạy trên hạ tầng của nhà cung cấp.

### Function calling có phải là agent không?

Không. Một lời gọi và một câu trả lời là function calling. Agent thường lặp lại nhiều vòng, chọn bước tiếp theo dựa trên kết quả trước đó cho đến khi đạt mục tiêu hoặc chạm giới hạn.

### Công cụ lỗi thì nên trả gì?

Trả về một thông báo lỗi ngắn và cụ thể, ví dụ mã đơn nào không tồn tại. Với Claude API, đặt `is_error` là true. Đừng gửi kèm stack trace hay thông tin bí mật.

### Vì sao API từ chối kết quả công cụ của tôi?

Với Claude API, nguyên nhân hay gặp là thiếu kết quả cho một lời gọi, chen tin nhắn khác giữa lời gọi và kết quả, hoặc đặt văn bản trước khối kết quả.

### Mô hình có tự bịa giá trị tham số không?

Có. Anthropic lưu ý rằng khi yêu cầu của người dùng thiếu một giá trị bắt buộc, mô hình có thể tự suy ra một giá trị. Hãy kiểm tra, và hỏi lại người dùng khi việc đó quan trọng.
