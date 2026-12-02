---
id: caching
title: Prompt Caching Experiment: Cost Math and a Test You Can Run
description: Does prompt caching pay off? Worked cost math for an 8,000-token prompt: 10 requests cost 19,200 units instead of 82,000, but spaced requests cost 24% more.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | cost | experiment | break-even | llm api | prefix
value: A worked cost calculation with stated assumptions and symbolic prices, the break-even point, the case where caching loses, and a three-run test to verify cache hits yourself.
image: /img/resources/prompt-caching-checklist.svg
image_alt: Bar comparison of relative cost for 10 requests: 82,000 units without caching, 19,200 with caching inside five minutes, 102,000 when requests are spaced too far apart.
---

Caching is not free money. With the multipliers Anthropic documents, ten requests that share an 8,000-token prefix cost about **19,200 units instead of 82,000** if they arrive inside the cache lifetime. The same ten requests, spaced more than five minutes apart, cost **102,000**, which is 24 percent more than not caching at all. This page shows the math, then a three-run experiment to confirm it on your own prompts.

![Relative cost of ten requests with and without caching|82,000 without caching, 19,200 with caching in the window, 102,000 when requests are spaced too far apart](/img/resources/prompt-caching-checklist.svg)

## The question and the hypothesis

**Question.** For a prompt with a long stable prefix, at what request pattern does caching lower the bill, and when does it raise it?

**Hypothesis.** Caching wins when at least two requests reuse the same prefix before the cache expires, and loses when every request pays the write premium and never gets a hit.

We did not call an API to test this. The numbers below are arithmetic from documented multipliers. The third section gives you the runs to measure it yourself.

## Assumptions (all stated, all changeable)

From Anthropic's [prompt caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), as we read it on 2026-12-02:

- Writing the default 5-minute cache costs **1.25 times** the base input price. The 1-hour option costs **2 times**.
- Reading from the cache costs **0.1 times** the base input price for most models. Some models list a lower read multiplier (0.05 or 0.025), so check yours.
- The default lifetime is 5 minutes, refreshed at no extra cost each time the cached content is used.
- Prompts below a minimum length are not cached and no error is returned. The minimum depends on the model (the page lists 512, 1,024, 2,048 and 4,096 tokens for different models).

Our scenario (illustrative, not a benchmark):

- Stable prefix: T = 8,000 tokens (instructions, reference text, examples).
- New part per request: 200 tokens (the user's question).
- Output tokens ignored, since caching does not change them.
- We measure cost in **token units** at the base input price. Multiply by your price per token to get money. Prices are deliberately left symbolic: take them from your provider's current pricing page.

## Experiment 1: no caching vs caching inside the window

Ten requests, all within 5 minutes.

| Case | Calculation | Token units |
| --- | --- | --- |
| No caching | 10 x (8,000 + 200) | 82,000 |
| Caching, read 0.1 | write 8,000 x 1.25 + 200, then 9 x (8,000 x 0.1 + 200) | 10,200 + 9,000 = 19,200 |
| Caching, read 0.05 | 10,200 + 9 x (400 + 200) | 15,600 |

Savings: 19,200 / 82,000 = 23.4 percent of the original cost, so **76.6 percent less**. With a 0.05 read rate, 81 percent less.

**Break-even.** Prefix cost with caching after N requests is `T x (1.25 + 0.1 x (N - 1))`; without it, `T x N`. Solve `1.25 + 0.1 (N - 1) < N`: N > 1.22. So **the second request already pays off**, if it hits.

## Experiment 2: where caching loses

If requests arrive more than 5 minutes apart, each one finds an expired cache and pays the write again.

| Case | Calculation | Token units |
| --- | --- | --- |
| No caching | 10 x 8,200 | 82,000 |
| Caching, every request misses | 10 x (8,000 x 1.25 + 200) | 102,000 |
| 1-hour cache, gaps under 1 hour | 8,000 x 2 + 200, then 9 x (800 + 200) | 16,200 + 9,000 = 25,200 |

Spaced traffic with the default cache: **24.4 percent more** than no caching. The 1-hour option costs a bigger write but wins if gaps are between 5 and 60 minutes. Work out your real gaps from logs before choosing.

**Day total.** Five bursts of ten requests per day: no caching 5 x 82,000 = 410,000 units; caching 5 x 19,200 = 96,000 units. That is the same 76.6 percent, scaled by your price.

## Experiment 3: run it yourself in three calls

This sketch uses Anthropic's Messages API. We have not run this exact code here; check field names against the documentation. Use a prefix longer than your model's minimum.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

The three numbers are the cache write, cache read and normal input tokens. Per the documentation, total input is the sum of the three. If write and read are both 0, the prompt was not cached.

Expected shape of the result table (fill with your own numbers):

| Run | Write | Read | Normal input |
| --- | --- | --- | --- |
| 1: first call | about T | 0 | about 200 |
| 2: second call, same prefix | 0 | about T | about 200 |
| 3: second call, one timestamp added at the top | about T | 0 | about 200 |

Run 3 shows the classic bug: any change in the prefix recomputes everything after the first difference.

## Structure rules and why each works

Caching reuses the **prefix** of a prompt, so order matters.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Stable content first.** Why: the cache matches from the start. Verify: your read count equals the stable part's size.
- **Changing content last.** Why: the user's question differs every time, so it must sit after the cached part.
- **No timestamps, user names or random IDs near the top.** Why: one changed character early breaks the match. Verify: diff the first 500 characters of two requests.
- **Tools, examples and documents always in the same order.** Why: reordering is a change.
- **Avoid tiny wording edits to the stable part.** Why: every edit forces a new write at the premium price.

## Common mistakes

- Turning caching on for prompts that are one-offs.
- Reading only the total input count, not write and read separately.
- Assuming a hit when the prompt is under the minimum length.
- Putting the current date in the system prompt.
- Comparing providers by headline discount without checking write costs and lifetimes.

## Go deeper

**Other providers.** OpenAI's [prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) describes caching as on by default for supported models, with cached input discounted by an amount that depends on the model. Google's [Gemini caching docs](https://aistudio.google.com/docs/caching) describe implicit caching and explicit caching you manage yourself. The break-even logic is the same; the numbers differ.

**Latency.** Caching can also reduce time to first token for long prefixes. Measure it rather than assume.

**Parallel bursts.** If you fire many identical requests at the same instant, the first may still be writing the cache when the others start. We have not tested this; measure it with the three-call test before relying on it.

**Where our advice does not apply.** Short prompts, one-off tasks and prompts that change at the top gain nothing. And caching changes billing and speed, not the answers.

## FAQ

### Does caching change the model's answers?

No. It changes how repeated input is processed and billed.

### How do I know it worked?

Read the usage fields: a cache read above zero on the second and later requests. If reads stay at zero, diff two consecutive prompts and look at the first difference.

### What if my requests are minutes apart?

Compare the default 5-minute cache with the 1-hour option using your real gaps, as in Experiment 2.

### Is the prefix too short?

Models have a minimum cacheable length. Below it, nothing is cached and no error appears.

### Can I use the same numbers for other providers?

No. Multipliers, minimums and lifetimes differ. Redo the table with their current price list.

## Sources

Last verified: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Prices, minimum lengths and lifetimes change, so recheck them before you rely on any figure here.

## Related

- [Prompt caching explained](@guide:caching)
- [What are tokens](@guide:tokens)
- [Context window explained](@guide:context)
- [System prompts explained](@guide:system-prompts)
- [Why the AI forgot: context troubleshooting](@res:context)

## Printable checklist {#print}

### Is caching right for this prompt?

- [ ] The same long text (instructions, documents, examples) is sent many times.
- [ ] Requests arrive often enough to reuse the cache before it expires.
- [ ] The prompt is longer than the provider's minimum cacheable length.

If all three are true, caching is likely to help.

### Structure

- [ ] Stable content comes first: instructions, reference material, examples.
- [ ] Changing content comes last: the user's current question.
- [ ] No timestamps, user names or random IDs near the top.
- [ ] Tools, examples and documents are always in the same order.
- [ ] I avoid tiny wording edits to the stable part.

### Verify

- [ ] I read the usage report: cache write, cache read and normal input tokens.
- [ ] Cache reads are above zero on the second and later requests.
- [ ] If reads are zero, I diff two consecutive prompts to find the first difference.

### Reminders

- [ ] I checked my provider's current documentation for prices, minimum lengths and lifetimes.
- [ ] I remember that caching does not change answers, only how repeated input is processed and billed.
