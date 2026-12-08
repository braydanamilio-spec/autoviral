---
id: caching
title: Prompt Caching Mini-Project: See Cache Hits in 45 Min
description: Simulate a prompt cache offline, find what breaks the prefix, compute your break-even, then confirm hits with the usage fields of a real API call.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: An offline prefix-cache billing simulator (5-minute vs 1-hour lifetime, four traffic patterns), a break-even table across read multipliers and a prefix-diff tool, all run by us.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic: Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI: Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API: Caching|https://aistudio.google.com/docs/caching;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
ai_review: eb385b2a5bca5c2c 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-08
---

Anthropic's documentation says, in our paraphrase, that the API can resume from a stored prefix of your prompt instead of processing it again, and that the usage report shows how much was written and how much was read. It is easy to nod along to that. The harder question is whether *your* traffic will actually benefit, because the same feature can lower a bill or raise it.

So this mini-project starts offline. In about 45 minutes you will simulate a cache, compute your break-even, build a small tool that finds what breaks a hit, and only then (optionally) spend a few cents confirming it on a real API. Steps 1 to 3 need only Python 3. If you just use chat apps, you cannot control caching yourself, but the layout rule still helps you structure long prompts.

## The mental model in one paragraph

A model processes its input on every request. If a long block of instructions, thousands of [tokens](@guide:tokens), is identical across a thousand questions a day, that work is repeated a thousand times. Prompt caching keeps the processed **prefix** for a limited time. A later request that begins with exactly the same content reads it back at a lower rate. Writing the entry can cost more than ordinary input, so a cache nobody reads is a loss. The answer is produced the same way; only processing and billing change.

## Step 1: break-even, before any code on a server

Take the prefix price at the base input rate as 1. Anthropic's published multipliers (checked 2026-12-04) are 1.25 for a 5-minute write, 2 for a 1-hour write and 0.1 for a read, with lower read rates on some newer models (0.05 and 0.025). Count how many requests are needed before caching is cheaper, assuming every request after the first hits.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

With the 5-minute write, the second request already pays it back. With the 1-hour write you need a third. This covers only the cached prefix, not the changing part or the output.

## Step 2: simulate your traffic

Break-even assumes hits. Real hits depend on the gaps between requests. This **simulation** follows rules from the Anthropic docs: the lifetime is refreshed each time the entry is used and is measured from the start of the request. Assumptions: one stable prefix, requests given as minutes since the start, each request starts exactly at the listed time, and there is no eviction for other reasons.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

This table is the whole decision. With dense traffic both lifetimes work and the cheaper write wins. At one request every 8 minutes, the 5-minute cache is written 20 times and **costs more than no cache**, while the 1-hour cache is far cheaper. At one request every 90 minutes both lose. Replace the lists with timestamps from your own logs.

## Step 3: find what breaks the prefix

The match runs from the very beginning, and Anthropic builds the prefix in the order tools, then system, then messages. One early difference spoils everything after it. This helper compares two requests and shows where they diverge.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

Characters are a stand-in: providers match tokens or content blocks, not characters. The shape of the result is what matters. Keep this order in real projects:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Step 4 (optional): confirm on a real API

We did **not** run this part (it needs your own API key). It follows the request shape in the Anthropic docs. Install `anthropic`, set `ANTHROPIC_API_KEY` in the environment, put a current model name in place of the placeholder, and run it twice within five minutes.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Expect a large first number on the first run and a large second number on the next. Per the docs, `input_tokens` counts only what comes after the last breakpoint, so the true input total is the sum of all three.

If reads stay at zero:

1. Is the prefix above the model's minimum? Anthropic lists 512 to 4,096 tokens depending on the model, and shorter prompts are processed without caching and without an error.
2. Run the diff from step 3 on two real requests.
3. Did tool names, descriptions or parameters change? That invalidates the entire cache.
4. Did more than the lifetime pass between calls?
5. Did you fire requests in parallel? An entry becomes available only after the first response starts.
6. Is `cache_control` on the last block that stays identical, not on a block that changes?

## Go deeper

**Limits that surprise people.** On Anthropic you can set up to 4 breakpoints, and the lookup walks back at most 20 blocks from each, so a conversation that grows by more than that between writes can miss. Caches are not shared between organizations.

**Other providers (checked 2026-12-04).** OpenAI's [guide](https://developers.openai.com/api/docs/guides/prompt-caching) describes a 1,024-token minimum for GPT-5.6 and later, a 1.25x write rate for a default 30-minute lifetime, reads at 0.1x or 0.05x depending on the model, and `cached_tokens` in usage. Google's [Gemini docs](https://aistudio.google.com/docs/caching) describe implicit caching with no write surcharge, a 4,096-token minimum on Gemini 3 and 4 models, and they state that retention is best-effort, with no guaranteed saving.

**Where it fits.** Caching is one lever. Shorter prompts, [retrieval](@guide:rag) instead of whole documents, and summarized history all reduce what you send. Cached tokens still occupy the [context window](@guide:context). A common layout is a cached [system prompt](@guide:system-prompts) followed by the changing material. Coding tools such as [Claude Code](@guide:claude-code) depend on a stable beginning too.

**Privacy.** Cached content is still your data. Read the retention terms, and never put per-user secrets in a shared prefix.

**When this does NOT apply.** Prompts under the minimum, one-off requests and traffic spread far apart. We measured no latency, so we make no latency claim of our own.

Use the free [prompt caching checklist](@res:caching) to audit a prompt before you ship it.

**Sources (checked 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## FAQ

### Does prompt caching change the answers I get?

It changes how input is processed and billed, not what the model is asked.

### How long does a cached prompt last?

It depends on the provider and model: 5 minutes or 1 hour on Anthropic, with other defaults elsewhere. Check the current docs.

### Is caching the same as the model remembering me?

No. It is a temporary optimization for identical content, not memory of you.

### Can caching make my bill bigger?

Yes, where writes cost extra and entries expire before anyone reads them, as the 8-minute row above shows.
