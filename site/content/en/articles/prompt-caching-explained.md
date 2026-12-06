---
id: caching
title: Prompt Caching Mini-Project: See Cache Hits in 45 Min
description: Build a small script that proves prompt caching works: write a cache, read it back, break it on purpose, then compute your own break-even point.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Adds a break-even calculation from published price multipliers, a correct cache_control snippet and a hit-rate debugging runbook.
verified: 2026-12-06
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Anthropic's prompt caching documentation says, in essence (our paraphrase), that the provider can reuse a stored prefix of your prompt instead of processing it again, and that the usage report tells you how much was written and how much was read. OpenAI's and Google's guides describe the same idea with their own details. Reading that is easy to nod along to. Seeing the numbers change on your own screen is better.

In this mini-project you will build one small Python script, run it four times, and watch the cache write, hit, break and recover. Plan 30 to 45 minutes and a few cents of API usage. You need an Anthropic API key in the environment and Python 3. If you only use chat apps, you cannot control caching yourself (tools you use may do it behind the scenes), but the mental model below still helps you structure long prompts.

## Why bother: the problem in one paragraph

A language model reads its whole input on every request. Picture a support bot with 6,000 tokens of instructions and a 50-token customer question. Without caching, each of a thousand daily questions makes the model process about 6,050 tokens, and 99 percent of that is identical. Input is billed per [token](@guide:tokens), and long input also takes longer to process. With caching, the provider stores the processed state of the **beginning** of your prompt for a limited time. If the next request starts with exactly the same text, it loads that state and only processes the new part. The answer itself is the same kind of answer; caching changes how input is processed and billed, not the model's behavior.

## Milestone 0: set up (5 minutes)

```
pip install anthropic
export ANTHROPIC_API_KEY="your key"   # never paste it into code or chat
```

Pick a current model name from Anthropic's model list and keep it handy. We use a placeholder below on purpose because model names change.

**Expected result:** `python -c "import anthropic"` prints nothing and exits cleanly.

## Milestone 1: build a prefix that is long enough (5 minutes)

Providers require a minimum prompt length before caching applies. Anthropic lists minimums from 512 to 4,096 tokens depending on the model, and shorter prompts are processed without caching and without an error. So make the stable part clearly long. Save this as `cache_test.py`:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
MODEL = "MODEL_ID_HERE"         # placeholder: pick a current model

SENTENCE = "Refunds are reviewed by the support team within the policy window described in section four. "
STABLE = "You are a support assistant. Follow this policy.\n" + SENTENCE * 400   # long, never changes

def ask(question, prefix=STABLE):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefix,
            "cache_control": {"type": "ephemeral"},   # breakpoint after this block
        }],
        messages=[{"role": "user", "content": question}],
    )
    u = resp.usage
    print("created:", u.cache_creation_input_tokens or 0,
          "| read:", u.cache_read_input_tokens or 0,
          "| uncached:", u.input_tokens)

mode = sys.argv[1]
if mode == "a":
    ask("Summarize the policy in one sentence.")
elif mode == "b":
    ask("What is the review window called?")
elif mode == "c":   # breaks the prefix on purpose
    ask("Summarize the policy in one sentence.", prefix=f"Time: {time.time()}\n" + STABLE)
```

**Expected result:** the file runs with no syntax error. Replace `MODEL_ID_HERE` before the next step.

## Milestone 2: write the cache (5 minutes)

Run `python cache_test.py a`.

**Expected result:** `created` is a large number (the size of your prefix), `read` is 0, `uncached` is small (just your question). Per the docs, total input is read plus created plus uncached tokens. The write may cost a little more than normal input, which is the price of admission.

## Milestone 3: hit the cache (5 minutes)

Within five minutes, run `python cache_test.py b`. The question is different but the prefix is identical.

**Expected result:** `read` is now about the same size as the earlier `created`, `created` is 0 and `uncached` is small. That is a cache hit: you paid the low read price for the long part.

## Milestone 4: break it on purpose (5 minutes)

Run `python cache_test.py c`. This puts a changing timestamp at the very top.

**Expected result:** `read` drops back to 0 and `created` is large again. A tiny change at the beginning invalidated everything after it, because the match must be at the beginning and identical character for character (a prefix match).

Order matters, so this is the layout to keep in real projects:

```
[ stable ] system instructions
[ stable ] reference documents
[ stable ] examples
[ changing ] the user's current question
```

Other common cache breakers: a user name or random ID near the top, reordering examples or tools between requests, tiny edits to the instructions, and a changing item in the middle (everything after the first difference is recomputed).

## Milestone 5: compute your break-even (5 to 10 minutes)

Using Anthropic's published multipliers as checked on 2026-12-06 (write 1.25x for the default 5-minute lifetime, 2x for the 1-hour option, read 0.1x for most models; the docs list lower read multipliers for some newer models, 0.05x for Opus 5.5 and Sonnet 5.5, so use your model's row), cost in units of prefix size times base input price is:

| Requests inside the cache lifetime (N) | Without caching | With caching |
| --- | --- | --- |
| 1 | 1 | 1.25 |
| 2 | 2 | 1.35 |
| 10 | 10 | 2.15 |

The formula is `1.25 + 0.1 x (N - 1)`, assuming every request hits. For one-off prompts caching loses. If requests arrive more than 5 minutes apart, each one pays the write again, and the 1-hour option may fit better. Redo this with your provider's current price list. Other providers differ: OpenAI's [prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) says caching is on by default for supported models and discounts cached input by up to 95 percent depending on the model, and Google's [Gemini caching docs](https://aistudio.google.com/docs/caching) describe implicit caching (no write surcharge) and explicit caching you manage yourself.

**Expected result:** a number for N at which caching starts to win for your own traffic.

## It did not work: runbook

If `read` stays at 0 when you expect hits, go in this order:

1. Is the prefix above the model's minimum length? Short prompts are silently not cached. Add more repeated sentences and retry.
2. Diff the first 500 characters of two requests. Timestamps and IDs are the usual culprit.
3. Are tool definitions or their order changing between calls?
4. Did more than the cache lifetime pass between calls? Run a then b back to back.
5. Is the `cache_control` block on the last stable block, and is the model name the same on both calls?
6. On OpenAI, read `cached_tokens` in the usage details and consider a stable `prompt_cache_key`; keys influence routing but do not guarantee a hit.

## Go deeper

**Where caching fits.** Caching is one cost lever among several. Shorter prompts save tokens of every kind, smaller models cut price per token, [RAG](@guide:rag) avoids sending whole documents, and summarizing history trims long chats. A common design combines a cached [system prompt](@guide:system-prompts), retrieval for relevant documents and a short summary of earlier turns. Cached tokens still occupy the window: caching changes what you pay, not whether they count. See our [context window guide](@guide:context).

**Lifetime and limits.** Stored state is temporary, often minutes, and refreshed when reused. Providers also limit how many cache points you can mark. Durations and minimums change often, so read the current docs for your model.

**Caching you already use.** Many coding assistants use caching behind the scenes so long sessions stay affordable. Keeping a stable project description at the start of the context helps them reuse it. Our [Claude Code guide](@guide:claude-code) explains how project files and sessions fit in.

**Security and privacy.** Cached content is still your data. Read the provider's data-retention terms, and never put per-user secrets into a shared prefix.

**When this does NOT apply.** Low-volume apps, prompts under the minimum, and traffic spread thinly across hours will see little benefit. Chat-app users cannot control any of this. Also, our numbers come from published multipliers and one illustrative script; we did not benchmark latency, so measure your own.

## Key takeaways

- Prompt caching reuses the processed form of an identical prompt prefix.
- It reduces cost and latency for repeated content, not for one-off prompts.
- Put stable content first and variable content last.
- Do not rely on exact prices or time limits from an article. Check the provider's current documentation.
- Verify with the usage numbers that cache hits are happening, as in milestones 2 to 4.

Grab the free [prompt caching checklist](@res:caching) below to audit your own prompts before you ship them.

**Sources (checked 2026-12-06)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## FAQ

### Does prompt caching change the answers I get?

No. It changes how the input is processed and billed, not what the model is asked. Output quality is not meant to be affected.

### How long does a cached prompt last?

It varies by provider and settings. Many caches last a few minutes and are refreshed each time they are used, and some providers offer longer options. Check the documentation for exact figures.

### Do I need to be a developer to use it?

Direct control requires API access. Non-developers benefit indirectly because many AI products use caching internally.

### Is caching the same as the model remembering me?

No. Caching is a temporary performance optimization on identical text. It is not memory of you or your past chats.

### What breaks a cache hit?

Any change in the prefix: different wording, reordered content, a new timestamp, or a different model or tool list. Keep the beginning of the prompt stable.
