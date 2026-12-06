---
id: choose-approach
title: Prompting vs RAG vs Fine-Tuning: Which One Should You Use?
description: A simple decision order for improving AI results: prompt first, add RAG for knowledge, and fine-tune for behavior at scale. Includes examples.
date: 2026-12-02
order: 16
resource: choose-approach
related: rag, prompts, context
value: Adds a trade-off table, a worked break-even calculation for fine-tuning versus a long prompt, and a failure-mode list tied to primary sources.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks|https://arxiv.org/abs/2005.11401;;OpenAI, model optimization guide|https://developers.openai.com/api/docs/guides/model-optimization;;Anthropic prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching
format: decision-tree
opening: command-or-code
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

The original RAG paper, [Lewis et al. 2020](https://arxiv.org/abs/2005.11401), framed the problem this way: facts stored in model weights are hard to access and update, so a retriever supplies them at question time. OpenAI's optimization guide puts evals and prompt engineering first and lists fine-tuning for needs such as consistent formatting, shorter prompts, a smaller cheaper model for one task, and more examples than fit in one context window.

**Worked break-even calculation (assumptions are made up, replace with yours).** Suppose a long prompt of 1,500 tokens could shrink to 300 tokens after fine-tuning, at 100,000 calls a month. Saved input: 1,200 x 100,000 = 120 million tokens a month. Monthly saving = 120 x (your input price per million tokens). Subtract the one-off data and training effort, and check that the fine-tuned model's per-token price is not higher. Also compare [prompt caching](@guide:caching), which may cut the same cost with no training (see [Anthropic's caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) for how the prefix is cached). If the saving does not clearly beat the effort, stay with prompting.

**Failure modes:** fine-tuning on facts that change monthly; RAG over messy documents with no test of retrieval quality; no held-out test set, so gains are imagined; changing prompt, retrieval and model at once so nothing can be attributed; and fine-tuning a model that the provider is retiring. Check availability: the OpenAI guide says eligible existing customers can create new training jobs until December 15, 2026, provided the base model is still available, and that inference ends when the base model shuts down.

**When this does NOT apply:** tiny volumes where any engineering costs more than the tokens saved, or regulated settings where policy dictates the approach. For retrieval details, see the [hands-on RAG tutorial](@guide:rag-hands-on-tutorial) and the [context window guide](@guide:context).

Want a printable version of the tree? Download the free [Prompt, RAG or Fine-Tune decision sheet](@res:choose-approach) and keep it beside your test cases.

## Key takeaways

- Prompt first, because it is the cheapest, fastest and easiest to reverse.
- Use RAG when the model needs knowledge it does not have, or knowledge that changes.
- Use fine-tuning for consistent behavior, style or format at scale, not to inject facts.
- Build a small evaluation set before you start, and compare after every change.

**Sources (checked 2026-12-06)**

- Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks: [https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)
- OpenAI, model optimization and fine-tuning guide: [https://developers.openai.com/api/docs/guides/model-optimization](https://developers.openai.com/api/docs/guides/model-optimization)
- Anthropic prompt caching: [https://platform.claude.com/docs/en/build-with-claude/prompt-caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)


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
