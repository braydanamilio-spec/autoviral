---
id: structured-output
title: How to Get Reliable JSON From an LLM
description: Use schema-constrained structured output, then validate in code. A runnable Python validator with retries, and the failure cases to handle.
order: 204
category: prompting
tags: structured output|JSON|prompting
tagkeys: structured-output|json|prompting
flow: Define a schema>Use structured output>Check stop reason>Validate in code>Retry with the error
glance: Best option=schema enforced by the API|Still needed=checks in your code|Watch=refusals and cut-offs
anchors: LLM structured output|get JSON from an LLM|JSON schema LLM|AI return JSON
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Intermediate
value: A tested stdlib validator and retry loop that rejects the inputs Python accepts by default, plus a symptom-to-fix table.
format: troubleshooting
opening: answer-first
date: 2027-01-06
publish_at: 2027-01-06T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

To get reliable JSON from an LLM, do three things. First, use your provider's **structured output** feature with a JSON Schema, not just the sentence "reply in JSON". Second, check why the reply stopped. Third, **validate the result in your own code** and retry a limited number of times, sending back the exact error. A schema fixes the shape of the answer. It does not prove the values are right.

## Why "please return JSON" breaks

A prompt is a request, not a constraint. The reply may look fine in a chat window and still crash your parser. Typical symptoms and fixes:

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Text before the JSON | The model is being conversational | Structured output; otherwise reject and retry |
| JSON wrapped in a code fence | Chat formatting habit | Strip one outer fence, nothing more |
| Ends in the middle | Output token limit | Check the stop reason, raise the limit |
| Number arrives as a string | Type never specified | Put types in the schema, check them |
| Invented category | Open-ended field | Use `enum` |
| Valid shape, wrong value | The model guessed | Business checks, human review |

The first rows are format problems. The last one is a [hallucination](@guide:hallucination) problem, and no parser can solve it.

## Three levels of control

**Level 1: prompt only.** Describe the fields, give one example, and say to return only the object. This works anywhere, including a chat app, but guarantees nothing. [Writing clearer prompts](@guide:prompts) helps, and the [Prompt Builder](/apps/prompt-builder/) is a place to draft the instruction.

**Level 2: JSON mode.** Some APIs offer a mode that produces valid JSON without enforcing your schema. [OpenAI's guide](https://developers.openai.com/api/docs/guides/structured-outputs) draws this line: both JSON mode and Structured Outputs give valid JSON, but only the latter follows your schema, and it recommends Structured Outputs whenever possible.

**Level 3: schema-constrained output.** You send a JSON Schema with the request. This is the default to reach for.

## What each provider calls it

Names below were read from official pages on 2026-12-05. They change, so open the page before you copy.

| Provider | Where the schema goes | Worth knowing |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, type `json_schema` | Objects need `additionalProperties: false`; numeric and string length limits are not supported in the raw schema |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, type `json_schema`, `strict: true` | Refusals and incomplete replies must be handled separately |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` with `mime_type: application/json` and `schema` | Only a subset of JSON Schema; some keywords are not enforced |

Each supports a **subset** of JSON Schema, and the subsets differ. For the Claude API, SDK helpers can remove unsupported constraints from what is sent and still validate the original ones; with a raw schema, an unsupported feature returns a 400 error.

If the model should call your function rather than answer you, use tool calling instead. That is the usual case in [AI agents](@guide:agents) and [MCP](@guide:mcp) setups.

## Design a schema the model can fill

- Name fields for what they mean: `delivery_date`, not `d1`.
- Use `enum` for closed choices. Add an `other` or `unknown` value so the model is not forced to lie.
- Allow `null` for information that may be absent from the input.
- Keep nesting shallow. Gemini's page warns that very large or deeply nested schemas may be rejected.
- Add `description` text where a field is ambiguous.

Put the task rules in your [system prompt](@guide:system-prompts) and the shape in the schema. Do not maintain two different descriptions of the same fields.

## Validate and retry (runnable)

This script needs only Python 3.9 or later. It uses no network and no key. A fake model returns three fixed replies: one with chatter, one with a wrong type, one fenced but correct.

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

Save it as `check_json.py` and run `python3 check_json.py`. The output of our run on 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

This tests the validator and the loop, not any model. To use it for real, replace the lambda with a function that calls your provider and returns `(text, stop_reason)`. The reason strings `refusal` and `max_tokens` are the ones Claude uses; map other providers' values onto them.

On a cut-off reply, a retry with the same limit will probably fail again. Raise the output limit inside your `ask` function. See [what tokens are](@guide:tokens) for how limits are counted.

## Pitfalls that survive a schema

**Refusals and truncation.** [Anthropic's page](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) says a refusal returns status 200 with `stop_reason: "refusal"`, and the text might not match the schema. A `max_tokens` stop may leave it incomplete. OpenAI describes a `refusal` field and an `incomplete` status.

**Enum capitalisation.** The same Claude page says capitalisation of `enum` and `const` strings is not guaranteed. Compare case-insensitively there, then map to your canonical value. The sample above is strict on purpose.

**Python is lenient.** According to the [json module docs](https://docs.python.org/3/library/json.html), `json.loads` accepts `NaN` and `Infinity`, and keeps only the last value of a repeated key. The two hooks in the script reject both. A huge literal such as `1e999` still parses to infinity, and a 400-digit integer is accepted but too large to convert to a float, hence the upper bound on `price` (set your own).

**`True` is an integer in Python.** `isinstance(True, int)` is true, so the script uses `type(...) is int`.

**Untrusted input.** Valid JSON extracted from an email can still carry an attacker's values. Read [prompt injection defence](@guide:prompt-injection) before acting on it automatically.

## When this advice does not fit

If a person reads the answer, plain text is usually better. If the output is long prose, putting it all in one JSON string adds escaping risk and little value. And if a rule or a regular expression can extract the field exactly, you may not need a model at all.

## Go deeper

Constrained decoding limits which tokens the model may produce so the output fits a grammar built from your schema. Anthropic documents consequences worth planning for: the first use of a schema adds compile latency, compiled grammars are cached for 24 hours from last use, and complex schemas can be rejected with a 400 error. Optional fields and union types add complexity.

Order can matter too. On the Claude API, required properties are emitted first, then optional ones. Do not depend on key order in your parser.

The JSON schema itself may be cached separately from your messages, so do not put personal or secret data in property names or enum values.

Finally, measure on your own data. Keep a file of real inputs with expected outputs, run it after every prompt, schema or model change, and count two numbers separately: replies that fail validation, and replies that pass but are wrong.

## Frequently asked questions

### Does structured output guarantee correct answers?

No. It constrains shape. Gemini's documentation also advises always validating values in your application.

### Can I get JSON from a chat app without an API?

You can ask for it with a field list and an example. Treat the result as unverified and run it through a parser before using it.

### Should my code repair broken JSON automatically?

Be careful. Removing one outer code fence is low-risk. Guessing missing brackets can turn a truncated answer into wrong data that looks complete. Retry instead.

### How many retries should I allow?

Pick a small fixed number; the sample uses three. If it keeps failing, log the input and send it to a person, because the schema or prompt probably needs work.
