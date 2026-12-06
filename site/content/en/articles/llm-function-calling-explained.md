---
id: function-calling
title: Function Calling (Tool Use) Explained With Python
description: The model does not run your function. It asks, your code runs it and sends the result back. A runnable stdlib tool loop with safety checks.
order: 208
category: agents-tools
tags: function calling|tool use|AI agent
tagkeys: function-calling|tool-use|ai-agent
flow: Describe tools>Model asks for a call>Check the request>Run your code>Return the result
glance: Who runs the code=your application|Link between call and result=a call id|Must have=checks and a turn limit
anchors: function calling explained|LLM tool use|how function calling works|AI call a function
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Intermediate
value: A tested offline tool loop that handles parallel calls, unknown tools, failed lookups and refused write actions, plus a map of the field names in three APIs.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Function calling, also called tool use, lets a language model **ask** your program to run a function. It does not let the model run it. You describe the functions, the model replies with a name and arguments, your code decides whether to execute, and you send the result back so the model can finish its answer.

That difference matters. The model proposes; your application acts, and your application is responsible for what happens.

## The round trip in plain words

Imagine a customer asks a support bot where order A100 is. The model has never seen your database. The exchange goes like this:

1. Your app sends the question plus a description of a `get_order` tool.
2. The model replies, in effect, "call `get_order` with `order_id` A100".
3. Your code looks the order up.
4. Your app sends a new request containing the earlier messages and the result.
5. The model writes the answer, or asks for another tool.

Steps 2 to 4 can repeat. A loop that keeps going until the model stops asking is the core of most [AI agents](@guide:agents).

This is different from [structured JSON output](@guide:structured-output). Structured output shapes the **answer** you receive. Function calling is a **request for action** in the middle of a conversation.

## What a tool definition contains

A definition has three parts: a name, a description and a schema for the parameters. In the Claude API these are `name`, `description` and `input_schema`, and the [documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) calls detailed descriptions by far the most important factor in tool performance.

A weak description says "Gets an order." A useful one says what the tool returns, when to use it, when not to, and what each argument looks like. For example:

```text
get_order: Look up one order by its id (a letter followed by digits).
Returns status and destination city. Use it when the user asks about a
specific order. It cannot search by customer name and changes nothing.
```

Put behaviour rules for the whole assistant in the [system prompt](@guide:system-prompts), and rules about one function in that function's description.

## Same idea, three sets of names

These names were read from official pages on 2026-12-05. Check the page before copying them.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Model asks | `tool_use` block | `function_call` item | `function_call` step |
| Arguments | `input` object | `arguments`, a JSON string to parse | `arguments` |
| Call identifier | `id` | `call_id` | `id` |
| You reply | `tool_result` with `tool_use_id` | `function_call_output` with `call_id` | `function_result` with `call_id` |

On the Claude API, a response that wants a client tool has `stop_reason: "tool_use"`. The results go in a `user` message that comes immediately after the assistant message, with one result for every call, and the result blocks placed before any text.

Claude also offers **server tools**, such as web search, which run on Anthropic's side. This article is about tools that run in your code.

## A tool loop you can run

The script uses only the Python standard library, with no key and no network. A scripted stand-in plays the model and uses Claude-style blocks. It asks for two lookups at once, then a cancellation, then a tool that does not exist.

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

Save it as `tool_loop.py` and run `python3 tool_loop.py`. Our run on 2026-12-05 printed:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Read the output line by line:

- `t1` worked, so the data goes back as a normal result.
- `t2` failed. The loop does not crash; it returns the reason with `is_error`, so a model can correct itself or tell the user.
- `t3` would change data, and the `approve` function said no. Nothing was cancelled, which the final `assert` checks.
- `t4` is not on the list. Only names you registered can run.

This tests the loop and its guards, not any model's judgement. To use a real API, replace the `lambda` with a function that sends `messages` and your tool definitions, and returns the reply's `content` and `stop_reason`. The sample reads the first block as the final text and only handles `LookupError`; real code should look for text blocks, handle other stop reasons and catch the errors your functions can actually raise.

## Rules before you let it touch anything real

The schema tells the model what to send. Your code still has to check it.

- **Allowlist names.** Look the function up in a dictionary. Never pass a model-chosen string to `eval`, `getattr` on a module, or a shell.
- **Validate arguments.** Check types, ranges and ownership. A well-formed order id may belong to another customer.
- **Take identity from the session, not the model.** The user id should come from your login system, never from a tool argument.
- **Gate writes.** Deleting, paying and sending need a human confirmation or a hard rule in code.
- **Cap the turns.** The sample stops after five. Without a cap, a confused loop keeps spending.
- **Keep results small.** Return the fields the model needs, not the whole database row.

Tool results often carry text from outside, such as emails or web pages. Anthropic's guidance is to treat that content as untrusted, because it may contain instructions aimed at the model. Read [prompt injection defence](@guide:prompt-injection) before connecting a tool that reads other people's text to a tool that can act.

For a printable version of the design questions, see the [agent design checklist](@res:agents).

## When you should not use it

If your program already knows which function to call, call it. A fixed step such as "fetch the order, then summarise it" needs no decision by the model: run the lookup yourself and put the result in the prompt. It is cheaper to test and has fewer ways to fail.

Tool use earns its place when the choice depends on what the person wrote. If you want to share the same tools across several AI applications, look at [MCP](@guide:mcp), a protocol for exposing them.

## Go deeper

**Definitions cost tokens.** Names, descriptions and schemas are sent as input, and so are call and result blocks. See [what tokens are](@guide:tokens), and use the [agent cost estimator](/apps/agent-cost-estimator/) to see how a loop that resends history grows.

**Too many tools hurt selection.** OpenAI suggests, as a soft guideline, keeping fewer than 20 functions available at the start of a turn. Gemini's page says selection accuracy declines as candidates grow. Merge near-duplicates and load rare tools only when needed.

**Strict schemas.** Claude and OpenAI both offer `strict: true`. On OpenAI, strict mode requires `additionalProperties: false` on each object and every property listed in `required`; an optional value is expressed by allowing `null`. Strict mode constrains shape, not whether the values are sensible. If arguments arrive as a broken string while you are debugging by hand, the [JSON fixer](/apps/llm-json-fixer/) can help you see why.

**Controlling the choice.** Each API has a `tool_choice` setting: automatic, forced, or none, with different spellings. Anthropic documents that some models reject forced tool use, so check before relying on it.

**Parallel calls.** A single reply may contain several calls. Handle all of them. Run reads together if you like, but think about order before running writes in parallel.

**Retries.** The model API can refuse a request in the middle of a loop. Retry the API request, not the tools that already ran, and see [handling 429 rate limits](@guide:rate-limit-429). For write tools, record which call ids you have executed so a restart does not repeat them.

**Measure it.** Keep a list of questions with the tool and arguments you expect, including questions where no tool should be called. Rerun it after any change to descriptions or models, as in [LLM evals for beginners](@guide:llm-eval).

## Frequently asked questions

### Does the model execute my code?

Not for tools you define. It returns a request, and your application runs it. Server tools provided by a vendor are the exception: they run on the vendor's infrastructure.

### Is function calling the same as an agent?

No. One call and one reply is function calling. An agent usually repeats the loop, choosing the next step from earlier results until a goal or a limit is reached.

### What should I return when a tool fails?

Return a short, specific error, such as which id was not found. On the Claude API, set `is_error` to true. Do not include stack traces or secrets.

### Why does the API reject my tool result?

On the Claude API, common causes are a missing result for one of the calls, another message placed between the call and the result, or text placed before the result blocks.

### Can the model invent argument values?

Yes. Anthropic notes that when a required value is missing from the request, a model may infer one. Validate, and ask the user when it matters.
