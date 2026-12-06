---
id: agent-cost
title: AI Agent Cost: Why It Grows and How to Estimate It
description: A formula and a Python script that price one agent run by step count, using Claude API prices on 6 December 2026, with and without prompt caching.
order: 202
category: agents-tools
tags: AI agent|API cost|prompt caching
tagkeys: ai-agent|cost|prompt-caching
flow: Count fixed tokens>Count tokens per step>Pick step count>Price with and without cache>Set limits
glance: Root cause=history is resent every step|20 steps=595,000 input tokens (assumed)|First fix=cap the steps
anchors: AI agent cost|cost to run an AI agent|Claude API cost calculator|prompt caching savings
sources: Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Intermediate
value: A runnable cost model by step count, a table for three Claude models with and without caching, and levers ranked by effect.
format: experiment
opening: number-from-a-source
date: 2026-12-16
publish_at: 2026-12-16T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Claude Sonnet 5.5 costs $2 per million input tokens and $10 per million output tokens ([pricing page](https://platform.claude.com/docs/en/about-claude/pricing), checked 6 December 2026). That sounds cheap. Yet a 20-step agent run under the assumptions below reads **595,000 input tokens** and costs about **$1.29** without caching, or **$0.29** with it. At a hundred runs a day the gap is about $100.

This is a calculation from stated assumptions, not a real invoice. Below is the formula so you can put in your own numbers. For a quick form, use the [agent cost estimator](/apps/agent-cost-estimator/).

## Why the bill grows faster than the step count

The API does not remember for you. At each step an [agent](@guide:agents) resends the system instructions, tool definitions, and every earlier tool call and result. Step 20 pays for everything from the 19 before it.

Let `S` be the fixed part, `H` what each step adds to the history, and `n` the number of steps. Total input tokens:

```text
n × S + H × n × (n − 1) / 2
```

The second term grows with the square. With `S` = 6,000 and `H` = 2,500: 5 steps read 55,000 tokens, 20 steps read 595,000, 40 steps read 2,190,000. Doubling steps from 20 to 40 multiplies input by about 3.7.

## The assumptions

| Setting | Value | Where your real number comes from |
| --- | --- | --- |
| System prompt and tools | 6,000 tokens | [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) before sending |
| Tool result per step | 2,000 tokens | Token counting, or the growth in total input between steps minus the previous output |
| Output per step | 500 tokens | The `usage` field |
| Cache | 5-minute writes, every step within 5 minutes | Cache read and write fields in `usage` |

Tool definitions are input tokens too. The pricing page also lists a tool-use system prompt the API adds, for example 286 tokens on Sonnet 5.5 with `auto`. We count it inside the 6,000.

## Prices used here

USD per million tokens, from [Anthropic's pricing page](https://platform.claude.com/docs/en/about-claude/pricing) on 6 December 2026:

| Model | Input | 5-minute cache write | Cache read | Output |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompts up to 100,000 tokens) | 0.10 | 0.125 | 0.01 | 0.50 |
| Claude Sonnet 5.5 | 2 | 2.50 | 0.10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0.20 | 20 |

Cache reads cost 0.05 times the input price on Sonnet 5.5 and Opus 5.5 and 0.1 times on Haiku 5.5, as the pricing page lists. Cache reads cost 0.05 times the input price on Sonnet 5.5 and Opus 5.5 and 0.1 times on Haiku 5.5, as the pricing page lists. Haiku 5.5 has a higher tier for prompts over 100,000 tokens ($0.50 input, $2.50 output). A long agent run can easily cross it.

## Run the numbers

Save as `agent_cost.py`, edit `SYSTEM`, `PER_STEP`, `OUT` and the step counts in the `(5, 20, 40)` loop, then run `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Our output, in USD per run:

| Model | 5 steps | 20 steps | 40 steps |
| --- | --- | --- | --- |
| Haiku 5.5, no cache / cache | 0.0067 / 0.0036 | 0.0645 / 0.0171 | over 100,000 tokens, other tier |
| Sonnet 5.5, no cache / cache | 0.135 / 0.069 | 1.290 / 0.288 | 4.580 / 0.667 |
| Opus 5.5, no cache / cache | 0.270 / 0.138 | 2.580 / 0.576 | 9.160 / 1.335 |

On Sonnet 5.5 at 40 steps, caching is nearly 7 times cheaper. At 5 steps it is only about 2 times, because there is little to read back.

## Levers, in order

1. **Cap the steps.** Put `max_steps` in your loop. It stops a stuck agent.
2. **Turn on [prompt caching](@guide:caching).** Keep the start of the prompt unchanged: a timestamp at the top of your instructions is enough to break it. See the [documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) for minimum length and lifetime.
3. **Trim tool results.** Return the 20 relevant lines, not the whole file. `H` sits in the squared term.
4. **Summarise old history** when the [context window](@guide:context) fills, and accept that the cache is written again afterwards.
5. **Match model to task.** Classification or extraction may go to a cheaper model, once you have measured quality. See [choosing a model](@guide:choosing-an-ai-model).

A quick check of lever 3 with the formula: cutting tool results from 2,000 to 500 tokens at 20 steps takes input from 595,000 to 310,000, nearly half.

## Measure before you trust

Every API response has a `usage` field. Log per run: steps, input tokens, cache writes, cache reads, output tokens. If cache reads are zero from the second step on, caching is not working.

Compare the estimate with logs after 20 to 50 real runs. The spread matters more than the average: a few 60-step runs can be most of the bill.

## Go deeper

The model leaves out some things: 1-hour cache writes cost more, server-side tools add fees (the pricing page lists web search at $10 per 1,000 searches, plus tokens), retries after errors, and [thinking tokens](https://platform.claude.com/docs/en/build-with-claude/thinking), which are on by default on these three models and billed as output (the 500 output tokens per step must include them). If the gap between steps exceeds the cache lifetime, you pay to write again.

Related reading: [what tokens are](@guide:tokens), [do you need an agent](@guide:agents) and the [prompt caching calculator](/apps/prompt-caching-calculator/).

## Frequently asked questions

### Do agents inside a subscription app cost the same way?

No. This article prices the pay-per-token API. Subscription plans have their own limits and rules.

### Which matters more, input or output?

Output costs 5 times more per token on the models above, but a multi-step agent reads a lot. In the 20-step Sonnet run without cache, input is $1.19 and output $0.10.

### Does caching make answers worse?

Caching reuses processed prompt text and does not change what you send. The job is keeping the prefix identical.

### How do I avoid a surprise bill?

Set step and token limits in code, set a spend limit in the API console, and alert when one run passes a threshold you choose.
