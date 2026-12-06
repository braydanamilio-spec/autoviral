---
id: system-vs-user-prompt
title: System prompt và user prompt: cùng một đoạn chat trong ba API
seo_title: System prompt và user prompt: API Claude, OpenAI, Gemini
description: System prompt và user prompt nằm ở đâu trong API Claude, OpenAI và Gemini, đặt cạnh nhau, kèm script Python chạy được để kiểm tra thứ tự vai trò.
order: 247
category: prompting
tags: system prompt|API|viết prompt
tagkeys: system-prompt|api|prompting
flow: Tách quy tắc khỏi yêu cầu>Chọn đúng ô trong API>Dựng mảng messages>Kiểm tra thứ tự vai trò>Thêm quy tắc giữa chừng
glance: System prompt=quy tắc của bạn, mọi lượt|User prompt=yêu cầu lần này|Dạng API=khác nhau theo hãng
anchors: system prompt và user prompt khác nhau|system prompt trong API|developer message là gì|system instruction Gemini
sources: Claude API: Messages reference|https://platform.claude.com/docs/en/api/messages;;Claude: mid-conversation system messages|https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI API reference: Chat Completions|https://developers.openai.com/api/reference/resources/chat;;OpenAI: text generation guide|https://developers.openai.com/api/docs/guides/text;;Gemini API reference: generateContent|https://aistudio.google.com/api-reference/generate-content;;Gemini API: text generation|https://aistudio.google.com/docs/text-generation
related: system-prompts, prompts, caching, prompt-injection, what-is-api
level: Trung cấp
value: Một đoạn hội thoại viết theo đúng định dạng request của ba nhà cung cấp, lấy từ tài liệu của chính họ ngày 2026-12-06, script kiểm tra thứ tự vai trò bằng thư viện chuẩn có kết quả thật, và quy tắc đặt chỉ dẫn thêm vào giữa cuộc chat.
format: head-to-head
opening: mistake
date: 2027-03-17
publish_at: 2027-03-17T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

Một lỗi rất hay gặp: bot chăm sóc khách hàng đã chạy ngon với một nhà cung cấp, bạn chép request sang nhà khác, đổi URL và API key, rồi chờ câu trả lời y như cũ. Kết quả là bot quên quy tắc, hoặc request bị từ chối. Câu chữ không sai. **Ô chứa** mới sai. Mỗi API đặt quy tắc cố định của bạn (system prompt) và câu hỏi của người dùng (user prompt) ở một chỗ khác nhau.

Nếu bạn cần phần nền trước, tức system prompt là gì và viết sao cho tốt, hãy đọc [bài mổ xẻ system prompt](@guide:system-prompts). Bài này đi tiếp từ chỗ đó: hình dạng JSON chính xác trong ba API, thứ tự vai trò mỗi bên chờ đợi, và nên đặt một quy tắc thêm vào giữa chừng ở đâu.

## Khác nhau trong một phút

**System prompt** chứa quy tắc của bạn: vai trò, giọng điệu, giới hạn, định dạng. Nó áp dụng cho mọi lượt. **User prompt** là điều người dùng hỏi ngay lúc này. Tài liệu Anthropic mô tả system prompt là cách đưa cho Claude "context and instructions", tức bối cảnh và chỉ dẫn, ví dụ mục tiêu hay vai trò ([Messages reference](https://platform.claude.com/docs/en/api/messages)). Tài liệu OpenAI viết rằng developer message chứa chỉ dẫn mà mô hình phải theo bất kể người dùng gửi gì ([Chat Completions reference](https://developers.openai.com/api/reference/resources/chat)).

Quy tắc dễ nhớ: thứ gì đúng cho cả cuộc chat thì vào ô system. Nhiệm vụ và dữ liệu của nó vào lượt user. Văn bản không do bạn viết, như trang web hay email khách gửi, thì vào lượt user hoặc kết quả công cụ, không bao giờ vào ô system.

## Đặt cạnh nhau: mỗi phần nằm ở đâu

Mọi dữ kiện dưới đây lấy từ tài liệu tham chiếu của từng nhà cung cấp, đọc ngày 2026-12-06. API thay đổi theo thời gian, nên hãy xem lại trang gốc trước khi đưa lên production.

| | Claude Messages API | OpenAI Chat Completions | Gemini generateContent |
| --- | --- | --- | --- |
| Endpoint | `POST /v1/messages` | Chat Completions | `POST /v1beta/models/{model}:generateContent` |
| Quy tắc đặt ở | Trường `system` cấp ngoài (chuỗi hoặc các khối text) | Message vai trò `developer` trong `messages` | Trường `systemInstruction` cấp ngoài, gồm các `parts` text |
| Tên cũ | | Vai trò `system`; tài liệu nói `developer` thay thế nó "with o1 models and newer" | |
| Vai trò các lượt | `user`, `assistant` | `user`, `assistant` | `user`, `model` |
| Hai lượt cùng vai liền nhau | Được gộp thành một lượt, theo tài liệu | Phần mô tả vai trò chúng tôi đọc không nói | Phần mô tả vai trò chúng tôi đọc không nói |
| Quy tắc thêm sau | Message `role: "system"`, có luật vị trí (xem dưới) | Thêm một message `developer` | Không có vai system trong `contents` |

Còn hai kiểu request mới hơn. Responses API của OpenAI nhận trường `instructions` cấp ngoài, mà [hướng dẫn text](https://developers.openai.com/api/docs/guides/text) nói được ưu tiên hơn message của người dùng, hoặc một message `developer` trong `input`. Hướng dẫn text của Gemini nay giới thiệu endpoint Interactions với `system_instruction` cấp ngoài và trường `input` ([Gemini text generation](https://aistudio.google.com/docs/text-generation)). Bản demo dưới đây chỉ dùng ba định dạng kinh điển trong bảng.

## Chạy bản demo thứ tự vai trò

Script viết một đoạn chat chăm sóc khách hàng ngắn theo cả ba định dạng. Trong đoạn chat có một quy tắc thêm muộn: "luôn kết thúc câu trả lời bằng số điện thoại của tiệm". Script cũng thử một thứ tự sai ở phía Claude. Nó chỉ dùng thư viện chuẩn và không gọi API nào, nên không cần khóa.

```python
import json

# One neutral conversation. "system" = rules from you, the app owner.
CONVERSATION = [
    ("system", "Bạn là trợ lý chăm sóc khách hàng của tiệm sửa xe điện. Trả lời dưới 80 từ."),
    ("user", "Tiệm có sửa xe đạp điện không?"),
    ("assistant", "Có ạ, tiệm sửa hầu hết các hãng xe đạp điện. Anh/chị đặt lịch online hoặc gọi tiệm nhé."),
    ("user", "Kiểm tra pin mất bao lâu?"),
    ("system", "Từ giờ, luôn kết thúc câu trả lời bằng số điện thoại của tiệm."),  # a rule added later
]


def anthropic_body(conv):
    """Claude Messages API: leading system text -> top-level `system`.
    A later system turn may stay in `messages` only right after a user turn,
    and must be last or followed by an assistant turn (else the API returns 400)."""
    lead = []
    while conv and conv[0][0] == "system":
        lead.append(conv[0][1])
        conv = conv[1:]
    messages = []
    for i, (role, text) in enumerate(conv):
        if role == "system":
            before = conv[i - 1][0] if i else None
            after = conv[i + 1][0] if i + 1 < len(conv) else None
            if before != "user" or after not in (None, "assistant"):
                raise ValueError(f"turn {i + len(lead)}: system must follow a user turn and end the list or precede an assistant turn")
        messages.append({"role": role, "content": text})
    return {"model": "MODEL_ID", "max_tokens": 300, "system": "\n".join(lead), "messages": messages}


def openai_chat_body(conv):
    """OpenAI Chat Completions: instructions travel inside `messages` as `developer`
    (the docs say developer replaces system for o1 models and newer)."""
    role_map = {"system": "developer", "user": "user", "assistant": "assistant"}
    return {"model": "MODEL_ID", "messages": [{"role": role_map[r], "content": t} for r, t in conv]}


def gemini_body(conv):
    """Gemini generateContent: rules -> `systemInstruction`; turns use roles 'user' and 'model'.
    There is no system role inside `contents`, so a later rule must go somewhere else.
    Our choice here: append it to systemInstruction and print a warning."""
    rules, contents, notes = [], [], []
    for i, (role, text) in enumerate(conv):
        if role == "system":
            rules.append(text)
            if contents:
                notes.append(f"turn {i}: moved a later system rule into systemInstruction (our choice)")
        else:
            contents.append({"role": "model" if role == "assistant" else "user", "parts": [{"text": text}]})
    body = {"systemInstruction": {"parts": [{"text": r} for r in rules]}, "contents": contents}
    return body, notes


def show(body):
    """Print one key per line and one message per line, so the shapes fit on screen."""
    for key, value in body.items():
        if isinstance(value, list):
            print(f'  "{key}": [')
            for item in value:
                print("    " + json.dumps(item, ensure_ascii=False))
            print("  ]")
        else:
            print(f'  "{key}": ' + json.dumps(value, ensure_ascii=False))


if __name__ == "__main__":
    print("== Claude Messages API (POST /v1/messages)")
    show(anthropic_body(CONVERSATION))
    print("== OpenAI Chat Completions")
    show(openai_chat_body(CONVERSATION))
    body, notes = gemini_body(CONVERSATION)
    print("== Gemini generateContent (POST /v1beta/models/MODEL_ID:generateContent)")
    show(body)
    for note in notes:
        print("note:", note)

    print("== Role-order test: a system turn right after the assistant")
    broken = CONVERSATION[:3] + [("system", "Xưng hô trang trọng."), ("user", "Cảm ơn!")]
    try:
        anthropic_body(broken)
        print("accepted (unexpected)")
    except ValueError as err:
        print("rejected:", err)
```

Kết quả trong lần chạy này (macOS 26.5.2, Python 3.15.2; script chỉ dựng JSON offline nên kết quả của bạn sẽ giống hệt):

```text
== Claude Messages API (POST /v1/messages)
  "model": "MODEL_ID"
  "max_tokens": 300
  "system": "Bạn là trợ lý chăm sóc khách hàng của tiệm sửa xe điện. Trả lời dưới 80 từ."
  "messages": [
    {"role": "user", "content": "Tiệm có sửa xe đạp điện không?"}
    {"role": "assistant", "content": "Có ạ, tiệm sửa hầu hết các hãng xe đạp điện. Anh/chị đặt lịch online hoặc gọi tiệm nhé."}
    {"role": "user", "content": "Kiểm tra pin mất bao lâu?"}
    {"role": "system", "content": "Từ giờ, luôn kết thúc câu trả lời bằng số điện thoại của tiệm."}
  ]
== OpenAI Chat Completions
  "model": "MODEL_ID"
  "messages": [
    {"role": "developer", "content": "Bạn là trợ lý chăm sóc khách hàng của tiệm sửa xe điện. Trả lời dưới 80 từ."}
    {"role": "user", "content": "Tiệm có sửa xe đạp điện không?"}
    {"role": "assistant", "content": "Có ạ, tiệm sửa hầu hết các hãng xe đạp điện. Anh/chị đặt lịch online hoặc gọi tiệm nhé."}
    {"role": "user", "content": "Kiểm tra pin mất bao lâu?"}
    {"role": "developer", "content": "Từ giờ, luôn kết thúc câu trả lời bằng số điện thoại của tiệm."}
  ]
== Gemini generateContent (POST /v1beta/models/MODEL_ID:generateContent)
  "systemInstruction": {"parts": [{"text": "Bạn là trợ lý chăm sóc khách hàng của tiệm sửa xe điện. Trả lời dưới 80 từ."}, {"text": "Từ giờ, luôn kết thúc câu trả lời bằng số điện thoại của tiệm."}]}
  "contents": [
    {"role": "user", "parts": [{"text": "Tiệm có sửa xe đạp điện không?"}]}
    {"role": "model", "parts": [{"text": "Có ạ, tiệm sửa hầu hết các hãng xe đạp điện. Anh/chị đặt lịch online hoặc gọi tiệm nhé."}]}
    {"role": "user", "parts": [{"text": "Kiểm tra pin mất bao lâu?"}]}
  ]
note: turn 4: moved a later system rule into systemInstruction (our choice)
== Role-order test: a system turn right after the assistant
rejected: turn 3: system must follow a user turn and end the list or precede an assistant turn
```

Đọc ba khối từ trên xuống là thấy ngay khác biệt. Claude để quy tắc đầu ở ngoài danh sách, quy tắc muộn ở trong. OpenAI để cả hai quy tắc trong danh sách, đổi tên thành `developer`. Gemini đổi `assistant` thành `model` và không có chỗ cho quy tắc muộn trong `contents`, nên script dời nó lên trên và in ghi chú. Dòng cuối là phép kiểm tra thứ tự: một lượt system đặt ngay sau assistant bị chặn trước khi request kịp gửi đi.

## Quy tắc thêm giữa chừng: ba nhà, ba cách

Đây là chỗ ba API khác nhau nhiều nhất, và cũng là nơi phát sinh phần lớn rắc rối.

**Claude.** Anthropic nay có tài liệu về [system message giữa cuộc hội thoại](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages): một message `role: "system"` nằm trong `messages`. Message có text phải đứng ngay sau một lượt `user` (lượt chứa kết quả công cụ cũng tính), và phải là message cuối hoặc đứng ngay trước một lượt `assistant`. Đặt chỗ khác sẽ nhận lỗi 400. Trang này nói system message sau được ưu tiên hơn system message trước, và thắng cả trường `system` cấp ngoài cho các lượt tiếp theo. Trang cũng nêu lý do nên dùng: sửa trường `system` cấp ngoài là sửa phần đầu prompt, làm mất cache cho mọi thứ phía sau, còn thêm vào cuối thì giữ được phần đã cache. Trang ghi tính năng này không có trên Claude Sonnet 5, nên hãy xem danh sách mô hình ở đó.

**OpenAI.** Chỉ dẫn chỉ là message vai `developer`, nên quy tắc thêm sau là một message `developer` nữa. Với Responses API, hướng dẫn text khuyên dùng `instructions` cấp ngoài cho từng lượt riêng, và cho biết khi nối tiếp bằng `previous_response_id` thì message `developer` đầu tiên vẫn nằm lại trong cuộc hội thoại. Vậy quy tắc cần giữ lâu dài thì đặt vào message `developer` đầu tiên đó.

**Gemini.** Trong `generateContent`, theo [tài liệu tham chiếu](https://aistudio.google.com/api-reference/generate-content), `role` của nội dung "must be either 'user' or 'model'". Vì thế quy tắc phải nằm trong `systemInstruction`. Script nối nó vào đó. Đây là lựa chọn của chúng tôi, không phải cách làm có trong tài liệu, và nó làm thay đổi phần đầu request mỗi lần.

## Ô nào chứa gì: quan điểm của chúng tôi

Ý kiến của chúng tôi, kèm cái được cái mất:

- **Quy tắc cho cả cuộc chat để ở ô system, giữ ổn định.** Phần đầu cố định là điều kiện để [prompt caching](@guide:caching) có lời. Anthropic ghi thứ tự cache là tools, rồi system, rồi messages.
- **Chi tiết theo từng yêu cầu để ở lượt user.** Tên khách hay danh sách đơn hôm nay thay đổi liên tục. Nhét vào ô system thì mỗi lần đổi là vỡ phần đầu đã cache.
- **Văn bản không tin cậy không bao giờ vào ô system.** Trang của Anthropic nói message `system` được coi là đến từ bạn, bên vận hành, còn message `user` đến từ người dùng cuối. Đặt một trang web cào về vào ô system là trao cho nó quyền của bạn. Đó đúng là kẽ hở mà [prompt injection](@guide:prompt-injection) cần.
- **Quy tắc muộn: nối thêm, đừng viết lại.** Với Claude, dùng system message giữa cuộc hội thoại nếu mô hình hỗ trợ. Với OpenAI, thêm message `developer`. Với Gemini, chấp nhận system instruction thay đổi, hoặc nhắc lại quy tắc trong lượt user kế tiếp nếu nó chỉ cần một lần.

Cái giá là thêm chút code: một hàm dựng request như trên thay vì viết JSON tay cho từng nhà. Cái được là đổi nhà cung cấp trở thành bài toán ánh xạ mà bạn kiểm tra được offline.

## Đi sâu hơn: các trường hợp biên đáng biết

**Lượt liền nhau.** Tài liệu Claude nói mô hình được huấn luyện trên các lượt `user` và `assistant` xen kẽ, và các lượt cùng vai liền nhau "will be combined into a single turn", tức sẽ được gộp làm một. Vậy hai message user liền nhau không phải lỗi, nhưng cũng không phải hai lượt riêng.

**Prefill.** Nếu message cuối gửi Claude có vai `assistant`, câu trả lời sẽ viết tiếp từ đó. Cách này gọi là prefill. Tài liệu cảnh báo trên các mô hình không hỗ trợ prefill, kết thúc bằng một message `assistant` dở dang sẽ nhận lỗi 400.

**System prompt không phải két sắt.** Dù đặt ở ô nào, văn bản vẫn có thể bị lộ hoặc bị thuyết phục bỏ qua. Đừng để khóa hay bí mật trong đó; phần rủi ro đã có trong [bài mổ xẻ system prompt](@guide:system-prompts).

**Vòng lặp agent trên Claude.** Nếu người dùng gõ thêm khi agent đang làm việc với công cụ, trang system message giữa chừng khuyên chuyển lời đó thành system message sau kết quả công cụ với đa số mô hình. Riêng Claude Sonnet 5.5 và Haiku 5.5, trang khuyên thêm lời người dùng thành một khối `text` trong chính message `user` đó, vì hai mô hình này có thể coi system message đặt ngay sau kết quả công cụ là văn bản không tin cậy. Nếu bạn làm agent, đọc thêm [function calling là gì](@guide:function-calling).

**Lời khuyên về vai trò từ Anthropic.** Trang [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) nói đặt vai trò trong system prompt giúp Claude tập trung hành vi và giọng điệu, và chỉ một câu cũng tạo khác biệt.

## Cạm bẫy, và khi nào không áp dụng

- **Đừng tin bảng của chúng tôi mãi mãi.** Tên vai trò đã đổi một lần (`system` thành `developer` ở OpenAI). Đọc lại tài liệu mỗi khi nâng SDK hay đổi mô hình.
- **SDK che mất JSON.** Thư viện có thể nhận tham số `system` rồi tự chuyển đổi. Bảng trên là định dạng thật trên đường truyền, thứ bạn thấy trong log và khi gọi HTTP trực tiếp.
- **Kiểu viết tên trường của Gemini.** Tài liệu tham chiếu ghi `systemInstruction`; hướng dẫn Interactions dùng `system_instruction`. Chép đúng kiểu viết từ trang của endpoint bạn gọi.
- **Ứng dụng chat thì khác.** Trong app ChatGPT, Claude hay Gemini bạn không viết JSON. Custom instructions và project đóng vai system ở đó. Bài này dành cho người gọi API.
- **Khi nào không cần bận tâm:** một câu hỏi lẻ không có quy tắc gì thì không cần system prompt. Một user prompt rõ ràng là đủ; xem [cách viết prompt tốt hơn](@guide:prompts). Muốn có khung dựng sẵn, [bảng mẫu prompt](@res:prompts) có các cấu trúc chép được, còn [API là gì](@guide:what-is-api) giải thích phần request và response cơ bản.

## Câu hỏi thường gặp

### System prompt có mạnh hơn user prompt không?

Theo thiết kế thì nặng ký hơn. Hướng dẫn của OpenAI nói developer message được ưu tiên trước message của người dùng, còn Anthropic coi văn bản system là đến từ bên vận hành. Dù vậy nó vẫn chỉ là chỉ dẫn, không phải bảo đảm, nên quy tắc sống còn phải kiểm tra bằng code.

### Viết system prompt vào message user đầu tiên được không?

Thường vẫn chạy, nhưng bạn mất mức ưu tiên cao hơn, và với Claude là mất ranh giới cache gọn gàng. Hãy dùng đúng ô system mà API cung cấp.

### Gemini có vai system trong contents không?

Không có trong `generateContent`. Tài liệu nói vai của nội dung phải là `user` hoặc `model`. Quy tắc đặt trong `systemInstruction`.

### Vai system và developer của OpenAI khác gì nhau?

Tài liệu mô tả hai vai giống hệt nhau và nói với mô hình o1 trở về sau thì dùng `developer`. Hãy xem mô hình của bạn chờ vai nào.

### System message của Claude đặt ở đâu trong danh sách cũng được?

Không. Khi có nội dung text, nó phải đứng sau một lượt `user` và là message cuối hoặc đứng ngay trước một lượt `assistant`. Đặt chỗ khác nhận lỗi 400, theo trang system message giữa chừng của Anthropic.
