---
id: caching
title: Prompt Caching Explained: Pay Less for Repeated Text
description: How prompt caching lets AI providers reuse repeated input, why it can cut cost and latency, and how to structure prompts to benefit.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Adds a break-even calculation from published price multipliers, a correct cache_control snippet and a hit-rate debugging runbook.
verified: 2026-12-02
---

If you build with AI APIs, or use tools built on them, you may notice that most requests repeat the same large block of text: long instructions, a style guide, a codebase summary, a reference document. You pay to process that identical text again and again. **Prompt caching** is a feature several providers offer so that the repeated part can be reused instead of recomputed, which can reduce both cost and waiting time.

This guide explains the idea without assuming you are a developer, then shows what changes if you are one.

## The problem caching solves

A language model reads its whole input every time you send a request. Imagine a support bot whose instructions are 6,000 tokens long, followed by a 50-token customer question. Without caching, each of the thousand daily questions makes the model process roughly 6,050 tokens, and 99 percent of that is identical every time.

That repetition costs money, because input is billed per [token](@guide:tokens), and it costs time, because processing long input takes longer than processing short input.

## What prompt caching actually does

When the provider processes your prompt, it builds an internal representation of that text. With caching, the provider can **store that processed state for the beginning of your prompt** for a short period. If your next request starts with exactly the same text, the provider loads the stored state instead of recomputing it, and only processes the new part.

Key points:

- The match must be at the **beginning** of the prompt and must be **identical**, character for character. This is called a prefix match.
- The stored state is temporary. Providers keep it for a limited time, often minutes, and refresh that time when it is reused. Exact durations vary and can be configurable, so read the documentation.
- The answer you get is the same kind of answer you would get without caching. Caching is an optimization of how the input is processed, not a change to the model's behavior.

## How the pricing typically works

Pricing details change, so treat this as a pattern and confirm numbers on your provider's pricing page.

- Anthropic's [prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) describe a **premium for writing** a prefix (1.25x the base input price for the default 5-minute lifetime, 2x for the 1-hour option) and a **much lower price for reading** (0.1x by default, lower on some models), as checked on 2026-12-02.
- OpenAI's [prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) says caching is on by default for supported models and discounts cached input, by up to 95 percent depending on the model.
- Google's [Gemini caching docs](https://aistudio.google.com/docs/caching) describe implicit caching (on by default, no write surcharge) and explicit caching you manage yourself, with discounted prices for cache hits.

Because writing may cost a bit more, caching pays off when the same prefix is reused several times within the cache lifetime. For a prompt you send only once, it does not help.

## When caching is worth it

Good candidates:

1. **Long system prompts** shared by every user, such as policies, tone guides and tool descriptions.
2. **Reference documents** that many questions are asked about: a manual, a contract, a research paper.
3. **Few-shot examples**, the sample inputs and outputs you include to teach a format.
4. **Multi-turn conversations and agents**, where the earlier part of the conversation is repeated on every turn.
5. **Large codebases or knowledge bases** given as context to a coding assistant.

Poor candidates: short prompts, prompts that change completely on every request, and one-off jobs.

## How to structure prompts for caching

Because only an identical **prefix** can be reused, order matters.

**Put stable content first and changing content last.**

```
[ stable ] system instructions
[ stable ] reference documents
[ stable ] examples
[ changing ] the user's current question
```

Common mistakes that break the cache:

- Putting a timestamp, user name or random ID at the top of the prompt.
- Reordering examples or tools between requests.
- Making tiny edits to the instructions, which change the prefix and start a new cache entry.
- Inserting a changing item in the middle and expecting the text after it to be reused. Everything after the first difference is recomputed.

## Minimum length and other limits

Providers usually require a minimum prompt length before caching applies, and this minimum differs by provider and model. Very short prompts are simply not cached. Providers also limit how many separate cache points you can mark and how long entries live. Always check the current documentation for the model you use, since these details are updated often.

## Caching in tools you already use

You do not have to call an API to benefit. Many coding assistants and chat-based tools use caching behind the scenes so that long conversations and large project contexts stay affordable and responsive. Even then, your habits matter: keeping a stable project description at the start of your context and avoiding unnecessary edits to it helps those systems reuse what they have already processed. If you use an assistant such as Claude Code, our [beginner guide](@guide:claude-code) explains how project files and sessions fit into this.

## Caching versus other cost-saving ideas

| Technique | What it saves | Trade-off |
| --- | --- | --- |
| Prompt caching | Cost and time for repeated input | Needs stable prefixes, temporary storage |
| Shorter prompts | Tokens of every kind | Less detail for the model |
| Smaller models | Price per token | May reduce quality on hard tasks |
| [RAG](@guide:rag) | Avoids sending whole documents | Needs a retrieval setup |
| Summarizing history | Tokens in long chats | Some detail is lost |

These approaches combine well. A common design is a cached [system prompt](@guide:system-prompts), retrieval for the relevant documents, and a short summary of earlier turns.

## How to check that it works

If you use an API, read the usage information returned with each response. Providers report how many input tokens were written to the cache, read from the cache and processed normally. If the "read" number stays at zero when you expect hits, your prefix is probably changing between requests, or the prompt is shorter than the minimum.

## Go deeper

**Break-even calculation.** Assumptions: Anthropic default 5-minute cache, write 1.25x, read 0.1x of base input price (some models read cheaper), prefix of P tokens, N requests inside the cache lifetime, every request hits. Cost in units of P x base price: without caching N; with caching 1.25 + 0.1 x (N - 1). For N = 2 that is 1.35 versus 2. For N = 10 it is 2.15 versus 10. For N = 1 caching costs 1.25 versus 1, so it loses. If requests arrive more than 5 minutes apart, each one pays the write again, and the 1-hour option (2x write) may fit better. Redo this with your provider's current price list.

**Copy-paste example (Anthropic Messages API, Python SDK; check current docs for model names and versions).**

```python
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
resp = client.messages.create(
    model="MODEL_ID_HERE",  # placeholder: pick a current model
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STABLE_INSTRUCTIONS,           # your stable prefix
        "cache_control": {"type": "ephemeral"},     # breakpoint after this block
    }],
    messages=[{"role": "user", "content": "The changing question goes here"}],
)
print(resp.usage.cache_creation_input_tokens, resp.usage.cache_read_input_tokens, resp.usage.input_tokens)
```

Run it twice within five minutes. The first call should report cache creation tokens, the second cache read tokens. Per the docs, total input is read + creation + uncached tokens.

**Runbook when hits stay at zero:**

1. Is the prefix above the model's minimum length? Anthropic lists minimums from 512 to 4,096 tokens depending on model, and shorter prompts are silently processed without caching.
2. Diff the first 500 characters of two requests. Timestamps and IDs are the usual culprit.
3. Are tool definitions or their order changing?
4. Did more than the cache lifetime pass between calls?
5. On OpenAI, read `cached_tokens` in the usage details and consider a stable `prompt_cache_key`; keys influence routing but do not guarantee a hit.

**Security and privacy.** Cached content is still your data. Read the provider's data-retention terms, and never put per-user secrets into a shared prefix.

**When this advice does NOT apply.** Low-volume apps, prompts under the minimum, and traffic spread thinly across hours will see little benefit. Chat-app users cannot control any of this. For where cached tokens sit relative to the window, see our [context window guide](@guide:context).

## Key takeaways

- Prompt caching reuses the processed form of an identical prompt prefix.
- It reduces cost and latency for repeated content, not for one-off prompts.
- Put stable content first and variable content last.
- Do not rely on exact prices or time limits from an article. Check the provider's current documentation.
- Verify with usage reports that cache hits are happening.

Grab the free [prompt caching checklist](@res:caching) below to audit your own prompts before you ship them.

**Sources (checked 2026-12-02)**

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
