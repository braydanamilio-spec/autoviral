---
id: system-vs-user-prompt
title: System Prompt vs User Prompt: The Same Chat in Three APIs
seo_title: System Prompt vs User Prompt in Claude, OpenAI, Gemini
description: Where system and user prompts go in the Claude, OpenAI and Gemini APIs, side by side, plus a runnable Python demo that checks the role order.
order: 247
category: prompting
tags: system prompt|API|prompting
tagkeys: system-prompt|api|prompting
flow: Split rules from requests>Pick the API slot>Build the messages>Check role order>Add late rules safely
glance: System prompt=your rules, every turn|User prompt=this one request|API shapes=differ per vendor
anchors: system prompt vs user prompt|system prompt in API request|developer message vs system message|Gemini system instruction
sources: Claude API: Messages reference|https://platform.claude.com/docs/en/api/messages;;Claude: mid-conversation system messages|https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI API reference: Chat Completions|https://developers.openai.com/api/reference/resources/chat;;OpenAI: text generation guide|https://developers.openai.com/api/docs/guides/text;;Gemini API reference: generateContent|https://aistudio.google.com/api-reference/generate-content;;Gemini API: text generation|https://aistudio.google.com/docs/text-generation
related: system-prompts, prompts, caching, prompt-injection, what-is-api
level: Intermediate
value: One conversation written in the request shapes of three providers, taken from their own docs on 6 December 2026, a stdlib role-order checker with real output, and a rule for where a late instruction should go.
format: head-to-head
opening: mistake
date: 2027-03-18
publish_at: 2027-03-18T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---

A common mistake: you get a chatbot working with one provider, copy the request to another, change the URL and the key, and expect the same answers. Then the bot forgets its rules, or the request is refused. The words were fine. The **slot** was wrong. Each API keeps your standing rules (the system prompt) and the person's request (the user prompt) in a different place.

If you need the basics first, what a system prompt is and how to write a good one, read [system prompts explained](@guide:system-prompts). This page picks up where that one stops: the exact JSON shape in three APIs, the role order each one expects, and where to put a rule you add halfway through a chat.

## The one-minute difference

The **system prompt** holds your rules: role, tone, limits, format. It applies to every turn. The **user prompt** is what the person asks right now. Anthropic's docs describe the system prompt as a way to give Claude "context and instructions", such as a goal or role ([Messages reference](https://platform.claude.com/docs/en/api/messages)). OpenAI's reference says the developer message holds instructions the model should follow "regardless of messages sent by the user" ([Chat Completions reference](https://developers.openai.com/api/reference/resources/chat)).

So the rule of thumb: what is true for the whole chat goes in the system slot. The task and its data go in the user turn. Text you did not write yourself, such as a web page or a customer email, goes in a user turn or a tool result, never in the system slot.

## Side by side: where each part goes

All facts below come from each provider's own reference, read on 6 December 2026. APIs change, so check the linked pages before you ship.

| | Claude Messages API | OpenAI Chat Completions | Gemini generateContent |
| --- | --- | --- | --- |
| Endpoint | `POST /v1/messages` | Chat Completions | `POST /v1beta/models/{model}:generateContent` |
| Rules go in | Top-level `system` (string or text blocks) | A `developer` message inside `messages` | Top-level `systemInstruction` with text `parts` |
| Old name | | `system` role; the docs say `developer` replaces it "with o1 models and newer" | |
| Turn roles | `user`, `assistant` | `user`, `assistant` | `user`, `model` |
| Same role twice in a row | Combined into one turn, per the docs | Not described in the role text we read | Not described in the role text we read |
| A rule added later | `role: "system"` message, with placement rules (below) | Another `developer` message | No system role inside `contents` |

Two newer request styles also exist. OpenAI's Responses API takes a top-level `instructions` field, which the [text guide](https://developers.openai.com/api/docs/guides/text) says takes priority over user messages, or a `developer` message in `input`. Gemini's text guide now shows an Interactions endpoint with a top-level `system_instruction` and an `input` field ([Gemini text generation](https://aistudio.google.com/docs/text-generation)). The demo below sticks to the three classic shapes in the table.

## Run the role-order demo

This script writes one short support chat in all three shapes. The chat includes a rule added late: "always end with the shop phone number". It also tests a wrong order on the Claude side. It uses only the standard library and calls no API, so it needs no key.

```python
import json

# One neutral conversation. "system" = rules from you, the app owner.
CONVERSATION = [
    ("system", "You are a support assistant for a bike shop. Answer in under 80 words."),
    ("user", "Do you repair e-bikes?"),
    ("assistant", "Yes, we repair most e-bike brands. Book online or call the shop."),
    ("user", "How long does a battery check take?"),
    ("system", "From now on, always end with the shop phone number."),  # a rule added later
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
    broken = CONVERSATION[:3] + [("system", "Be formal."), ("user", "Thanks!")]
    try:
        anthropic_body(broken)
        print("accepted (unexpected)")
    except ValueError as err:
        print("rejected:", err)
```

Output in this run (macOS 26.5.2, Python 3.15.2; this is offline JSON building, so your output should be identical):

```text
== Claude Messages API (POST /v1/messages)
  "model": "MODEL_ID"
  "max_tokens": 300
  "system": "You are a support assistant for a bike shop. Answer in under 80 words."
  "messages": [
    {"role": "user", "content": "Do you repair e-bikes?"}
    {"role": "assistant", "content": "Yes, we repair most e-bike brands. Book online or call the shop."}
    {"role": "user", "content": "How long does a battery check take?"}
    {"role": "system", "content": "From now on, always end with the shop phone number."}
  ]
== OpenAI Chat Completions
  "model": "MODEL_ID"
  "messages": [
    {"role": "developer", "content": "You are a support assistant for a bike shop. Answer in under 80 words."}
    {"role": "user", "content": "Do you repair e-bikes?"}
    {"role": "assistant", "content": "Yes, we repair most e-bike brands. Book online or call the shop."}
    {"role": "user", "content": "How long does a battery check take?"}
    {"role": "developer", "content": "From now on, always end with the shop phone number."}
  ]
== Gemini generateContent (POST /v1beta/models/MODEL_ID:generateContent)
  "systemInstruction": {"parts": [{"text": "You are a support assistant for a bike shop. Answer in under 80 words."}, {"text": "From now on, always end with the shop phone number."}]}
  "contents": [
    {"role": "user", "parts": [{"text": "Do you repair e-bikes?"}]}
    {"role": "model", "parts": [{"text": "Yes, we repair most e-bike brands. Book online or call the shop."}]}
    {"role": "user", "parts": [{"text": "How long does a battery check take?"}]}
  ]
note: turn 4: moved a later system rule into systemInstruction (our choice)
== Role-order test: a system turn right after the assistant
rejected: turn 3: system must follow a user turn and end the list or precede an assistant turn
```

Read the three blocks top to bottom and the differences jump out. Claude keeps the first rule outside the list and the late rule inside it. OpenAI keeps both rules inside the list, renamed to `developer`. Gemini renames `assistant` to `model` and has no place for the late rule in `contents`, so the script moves it up and says so. The last line is the role-order check: a system turn placed right after the assistant is refused before any request is sent.

## The late rule: three providers, three answers

This is where the APIs differ most, and where most of the real trouble sits.

**Claude.** Anthropic now documents [mid-conversation system messages](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages): a `role: "system"` message inside `messages`. A message with text must come right after a `user` turn (a turn with tool results counts) and must either end the list or be followed by an `assistant` turn. Other positions return a 400 error. The page says "later system messages take precedence over earlier ones", and they beat the top-level `system` field for the turns that follow. It also gives the reason to bother: editing the top-level `system` field changes the start of the prompt and invalidates the cache for everything after it, while appending keeps the cached part. The page says the feature is not available on Claude Sonnet 5, so check the model list there.

**OpenAI.** Instructions are just messages with the `developer` role, so a later rule is another `developer` message. In the Responses API, the text guide recommends top-level `instructions` for a single turn, and says that when you chain with `previous_response_id`, the first `developer` message stays in the conversation. So put a rule that must last in that first `developer` message.

**Gemini.** In `generateContent`, a content `role` "must be either 'user' or 'model'", per the [API reference](https://aistudio.google.com/api-reference/generate-content). A rule therefore lives in `systemInstruction`. The script appends it there. That is our choice, not a documented pattern, and it changes the start of the request every time.

## Which slot should hold what: our view

Our opinion, with the trade-offs:

- **Whole-chat rules in the system slot, kept stable.** Stable text at the start is what makes [prompt caching](@guide:caching) pay off. Anthropic documents the cache order as tools, then system, then messages.
- **Per-request detail in the user turn.** The customer's name or today's order list changes each time. Put it in the system slot and every change breaks the cached start.
- **Untrusted text never in the system slot.** Anthropic's page states that a `system` message is treated as coming from you, the operator, and a `user` message from the end user. Putting a scraped page in the system slot hands it your authority. That is the opening [prompt injection](@guide:prompt-injection) needs.
- **Late rules: append, do not rewrite.** On Claude, use a mid-conversation system message where the model supports it. On OpenAI, add a `developer` message. On Gemini, accept that the system instruction changes, or repeat the rule in the next user turn if it only matters once.

The cost of this discipline is a little code: a builder like the one above instead of hand-written JSON per provider. The gain is that switching providers becomes a mapping problem you can test offline.

## Go deeper: edge cases worth knowing

**Consecutive turns.** The Claude reference says models are trained on alternating `user` and `assistant` turns, and that consecutive turns of the same role "will be combined into a single turn". So two user messages in a row are not an error there, but they are not two separate turns either.

**Prefill.** If the last Claude message has the `assistant` role, the answer continues from it. That is called prefill. The reference warns that on models without prefill support, a partial `assistant` message at the end returns a 400 error.

**System prompts are not a vault.** Whatever slot you use, the text can leak or be argued with. Keep keys and secrets out of it; the threat model is covered in [system prompts explained](@guide:system-prompts).

**Agent loops on Claude.** If a person types something while an agent is working with tools, the mid-conversation page says to relay it as a system message after the tool results on most models. On Claude Sonnet 5.5 and Haiku 5.5 it says instead to add the words as a `text` block in the same `user` message, because those models may treat a system message right after a tool result as untrusted. If you build agents, also read [function calling explained](@guide:function-calling).

**Role advice from Anthropic.** The [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) page says setting a role in the system prompt focuses Claude's behaviour and tone, and that even a single sentence makes a difference.

## Pitfalls, and when this does not apply

- **Do not trust our table forever.** Role names already changed once (`system` to `developer` at OpenAI). Re-read the references when you upgrade an SDK or model.
- **SDKs hide the JSON.** Libraries may accept a `system` argument and convert it for you. The table shows the wire format, which is what you see in logs and raw HTTP calls.
- **Gemini field casing.** The reference names the field `systemInstruction`; the Interactions guide uses `system_instruction`. Copy the casing from the page for the endpoint you call.
- **Chat apps are different.** In ChatGPT, Claude or Gemini apps you do not write the JSON. Custom instructions and projects play the system role there. This page is for people calling the API.
- **When it does not matter:** a one-off question with no rules needs no system prompt at all. One clear user prompt is enough; see [writing better prompts](@guide:prompts). For reusable layouts, the [prompt template cheat sheet](@res:prompts) has copyable structures, and [what an API is](@guide:what-is-api) explains the request and response basics.

## FAQ

### Is the system prompt more powerful than the user prompt?

It carries more weight by design. OpenAI's guide says developer messages are prioritised ahead of user messages, and Anthropic treats system text as coming from the operator. It is still guidance, not a guarantee, so enforce critical rules in code.

### Can I put the system prompt in the first user message instead?

It will often work, but you lose the higher priority and, on Claude, the clean caching boundary. Use the system slot the API gives you.

### Does Gemini have a system role in contents?

Not in `generateContent`. The reference says a content role must be `user` or `model`. Rules go in `systemInstruction`.

### What is the difference between OpenAI's system and developer roles?

The reference gives them the same description and says that with o1 models and newer you should use `developer`. Check which one your model expects.

### Can a Claude system message go anywhere in the list?

No. With text content it must follow a `user` turn and either end the list or come right before an `assistant` turn. Other positions return a 400 error, per Anthropic's mid-conversation page.
