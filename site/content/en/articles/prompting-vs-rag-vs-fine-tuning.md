---
id: choose-approach
title: Prompting vs RAG vs Fine-Tuning: Which One Should You Use?
description: A simple decision order for improving AI results: prompt first, add RAG for knowledge, and fine-tune for behavior at scale. Includes examples.
date: 2026-12-02
order: 16
resource: choose-approach
related: rag, prompts, context
format: decision-tree
opening: command-or-code
value: Two calculations we ran: whether a pass-rate gain on 30 test cases is distinguishable from noise, and a break-even comparison where a cached long prompt beats fine-tuning under stated assumptions.
verified: 2026-12-04
updated: 2026-12-07
code_test: run
sources: OpenAI: Optimizing LLM accuracy|https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy;;OpenAI: Model optimization|https://developers.openai.com/api/docs/guides/model-optimization;;OpenAI: Deprecations (self-serve fine-tuning timeline)|https://developers.openai.com/api/docs/deprecations;;Lewis et al.: Retrieval-Augmented Generation|https://arxiv.org/abs/2005.11401;;Anthropic: Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching
ai_review: a6ca3a1f2fa294db 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-07
---

```
if the_model_lacks_my_facts:      use RAG
elif behavior_drifts_at_scale:    fix the prompt, then maybe fine-tune
else:                             write a better prompt and measure
```

That pseudo-code is the whole guide in three lines. When a general AI model does not give the results you want, there are three ways to improve it: write better **prompts**, connect it to your documents with **retrieval-augmented generation (RAG)**, or **fine-tune** it on your own examples. People often jump to the most complicated option because it sounds the most serious. Start from your situation instead, answer the questions below, and stop at the first branch that fits.

## What each option actually changes

- **Prompting** changes what you *ask* and how. See [writing better prompts](@guide:prompts) and [system prompts](@guide:system-prompts).
- **RAG** changes what the model *can see* when it answers. Our [RAG for beginners](@guide:rag) guide covers the mechanics.
- **Fine-tuning** changes how the model *behaves by default*. Availability, supported models and methods differ by provider, so check the current documentation, for example OpenAI's [fine-tuning and optimization guide](https://developers.openai.com/api/docs/guides/model-optimization).

Effort and cost rise in that order, so earn each step with evidence.

## The decision tree

```
START: my AI results are not good enough
|
+-- Q0. Do I have a written definition of "good" and 20-50 test cases?
|     +-- NO  -> build them first (see "Step zero" below), then come back
|     +-- YES -> continue
|
+-- Q1. Is the answer wrong or vague because of unclear instructions,
|        missing format, or no examples?
|     +-- YES -> PROMPT. Improve instructions, add examples, measure.
|     |          Fixed? -> STOP.   Not fixed? -> Q2
|     +-- NO  -> Q2
|
+-- Q2. Does the model need facts it never saw, or facts that change
|        (policies, manuals, recent documents), or must it cite sources?
|     +-- YES -> RAG (plus a prompt rule: "say I don't know").
|     |          Fixed? -> STOP.   Not fixed? -> Q3
|     +-- NO  -> Q3
|
+-- Q3. Is behavior (voice, strict schema, your own categories) still
|        inconsistent at high volume, or is the prompt huge?
|     +-- YES -> Q4
|     +-- NO  -> go back to Q1: the problem is probably still the prompt
|
+-- Q4. Do I have many good, labeled examples and an owner to maintain them?
      +-- YES -> FINE-TUNE for behavior (not for facts), then re-run the tests
      +-- NO  -> stay with PROMPT + RAG, or restructure the prompt
```

## Step zero: build an evaluation set (Q0)

Whichever branch you take, you need a way to know whether it worked.

1. Collect **20 to 50 realistic inputs** with notes on what a good answer includes. Add tricky and edge cases, including a few where the right answer is "I don't know."
2. Decide **simple scoring**: pass/fail, or a short rubric covering correctness, format and tone.
3. Run **before and after** each change, and keep the results.
4. **Never tune on the same cases you report.** Keep some examples aside as a final check.

If you cannot measure improvement, you cannot know whether a costly approach was worth it.

### Is 27 out of 30 really better than 24 out of 30?

Before you credit a change, check how much 30 cases can tell you. We computed a Wilson 95% interval for each score, and a sign test for the cases that flipped between two versions. The scores are examples, and the maths assumes the cases are independent and representative.

```python
import math

def wilson(passed, n, z=1.96):
    p = passed / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return mid - half, mid + half

for passed, n in [(24, 30), (27, 30), (160, 200), (180, 200)]:
    lo, hi = wilson(passed, n)
    print(f"{passed}/{n}: 95% interval {lo:.0%} to {hi:.0%}")

def sign_test(fixed, broke):   # only cases whose result changed
    n, k = fixed + broke, min(fixed, broke)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)

for fixed, broke in [(3, 0), (4, 1), (8, 0)]:
    print(f"fixed {fixed}, broke {broke}: p = {sign_test(fixed, broke):.3f}")
```

```
24/30: 95% interval 63% to 90%
27/30: 95% interval 74% to 97%
160/200: 95% interval 74% to 85%
180/200: 95% interval 85% to 93%
fixed 3, broke 0: p = 0.250
fixed 4, broke 1: p = 0.375
fixed 8, broke 0: p = 0.008
```

The intervals for 24/30 and 27/30 overlap widely. Running both versions on the same cases helps, yet three fixes and no breakage still gives p = 0.25. Eight clean fixes is much stronger evidence. A small set is excellent for finding failures and weak for ranking two close options, so grow it before spending on training.

## Reading the branches: recommendations and trade-offs

| | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Fixes | Instructions, tone, format, examples | Missing or changing knowledge | Consistent behavior, short prompts |
| Update speed | Minutes | As fast as you re-index | Retrain |
| Main cost | Tokens per call | Document prep, retrieval, extra tokens and delay | Data work plus training |
| Main risk | Output still varies | Wrong passage retrieved | Stale baked-in facts, bad examples teach bad habits |
| Poor fit for | Facts the model never saw | Changing deep style or skills | Adding or updating facts |

| Symptom | Branch |
| --- | --- |
| Answer is vague or wrong format | Prompt |
| Model does not know our policies, or information changes weekly | RAG |
| Needs to cite sources | RAG |
| Makes up facts about our data | RAG plus "say I don't know" |
| Same strict voice or schema every time, at high volume | Fine-tune, after prompting is tested |
| Prompt has grown enormous with rules and examples | Restructure, or consider fine-tuning |

Many real systems combine them: a good prompt, RAG for facts and, occasionally, a fine-tuned model for behavior. Add them one at a time and confirm each one improves your evaluation results.

**Illustrative walk-throughs.** A support team wants answers from its help center: Q1 no, Q2 yes, so prompt for tone and add RAG, since articles change and fine-tuning would be a poor first move. A marketing team needs product descriptions in a precise brand voice: prompt with examples first, and consider fine-tuning on approved descriptions only if hundreds of daily outputs still drift. A legal team wants answers grounded in current contracts: RAG with citations and human review, because fine-tuning does not guarantee accuracy about specific documents.

## Under the hood: sources, break-even and failure modes

The original RAG paper, [Lewis et al. 2020](https://arxiv.org/abs/2005.11401), framed the problem this way: facts stored in model weights are hard to access and update, so a retriever supplies them at question time. OpenAI's [accuracy guide](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy) separates context problems (RAG) from behavior problems (fine-tuning). Its optimization guide puts evals and prompt engineering first and lists fine-tuning for needs such as consistent formatting, shorter prompts and a smaller model for one task.

**Break-even with the cache included (all prices invented, replace with yours).** A 1,500-token prompt might shrink to 300 tokens after fine-tuning, at 100,000 calls a month. The comparison most people skip is the third one: the same long prompt, cached.

```python
CALLS = 100_000        # per month, assumed
PRICE = 1.00           # made-up price per million input tokens
ONE_OFF = 2_000.00     # made-up cost of data preparation and training

def monthly(tokens, mult=1.0):
    return tokens * CALLS * PRICE * mult / 1_000_000

options = {"long prompt": monthly(1500),
           "long prompt, cache reads 0.1x": monthly(1500, 0.1),
           "short prompt after fine-tune": monthly(300)}
for name, cost in options.items():
    print(f"{name:30} {cost:7.2f} per month")
saving = options["long prompt"] - options["short prompt after fine-tune"]
print(f"months to repay fine-tuning, no cache: {ONE_OFF / saving:.1f}")
```

```
long prompt                     150.00 per month
long prompt, cache reads 0.1x    15.00 per month
short prompt after fine-tune     30.00 per month
months to repay fine-tuning, no cache: 16.7
```

Under these assumptions the cached long prompt costs less per month than the short fine-tuned one, with nothing to train. The sketch ignores cache writes and expiry, output tokens, and any different price for a fine-tuned model. Real read multipliers and minimum cacheable lengths depend on the model (some require 2,048 or 4,096 tokens, so a 1,500-token prompt would not be cached there), see [Anthropic's caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) and our [caching guide](@guide:caching).

**Failure modes:** fine-tuning on facts that change monthly; RAG over messy documents with no test of retrieval quality; no held-out test set, so gains are imagined; changing prompt, retrieval and model at once so nothing can be attributed; and fine-tuning a model that the provider is retiring. Check availability: OpenAI's [deprecations page](https://developers.openai.com/api/docs/deprecations) shows self-serve fine-tuning winding down. Organizations that never ran a fine-tuning job can no longer create one, no organization can create new self-serve jobs starting December 15, 2026, and inference on a tuned model lasts only until its base model is retired. So a new fine-tune there is not a realistic plan for most readers.

**When this does NOT apply:** tiny volumes where any engineering costs more than the tokens saved, or regulated settings where policy dictates the approach. For retrieval details, see the [hands-on RAG tutorial](@guide:rag-hands-on-tutorial) and the [context window guide](@guide:context).

Want a printable version of the tree? Download the free [Prompt, RAG or Fine-Tune decision sheet](@res:choose-approach) and keep it beside your test cases.

## Key takeaways

- Prompt first, because it is the cheapest, fastest and easiest to reverse.
- Use RAG when the model needs knowledge it does not have, or knowledge that changes.
- Use fine-tuning for consistent behavior, style or format at scale, not to inject facts.
- Build a small evaluation set before you start, and compare after every change.

**Sources (checked 2026-12-04)**

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [OpenAI: Model optimization](https://developers.openai.com/api/docs/guides/model-optimization)
- [OpenAI: Deprecations (self-serve fine-tuning timeline)](https://developers.openai.com/api/docs/deprecations)
- [Lewis et al.: Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

## FAQ

### Can I use RAG and fine-tuning together?

Yes. A common pattern is RAG for facts and a fine-tuned model for consistent style or format. Add them one at a time and confirm each one improves your evaluation results.

### Is fine-tuning better than prompting?

Not automatically. For many tasks a well-written prompt with examples is enough. Fine-tuning pays off mostly when you need highly consistent behavior at large scale or want shorter prompts, and when you have good training data.

### Does RAG stop hallucinations?

It reduces them by giving the model real source text, but it does not eliminate them. Retrieval can miss the right passage, and the model can still misread what it finds. Ask for citations and verify important answers.

### How much data do I need to fine-tune?

It depends on the task, the provider and the method, so check current documentation. Quality matters more than quantity, and you will also need extra examples reserved for evaluation.

### What if my prompt is getting too long?

First tidy it: remove duplicate rules and keep the examples that matter. If part of it is reference material, move that into retrieval. If it is behavior you repeat at huge scale, consider fine-tuning or [prompt caching](@guide:caching) to cut cost.
