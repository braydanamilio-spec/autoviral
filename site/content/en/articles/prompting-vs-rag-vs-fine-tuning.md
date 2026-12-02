---
id: choose-approach
title: Prompting vs RAG vs Fine-Tuning: Which One Should You Use?
description: A simple decision order for improving AI results: prompt first, add RAG for knowledge, and fine-tune for behavior at scale. Includes examples.
date: 2026-12-02
order: 16
resource: choose-approach
related: rag, prompts, context
value: Adds a trade-off table, a worked break-even calculation for fine-tuning versus a long prompt, and a failure-mode list tied to primary sources.
verified: 2026-12-02
---

When a general AI model does not give you the results you want, there are three main ways to improve it: write better **prompts**, connect it to your documents with **retrieval-augmented generation (RAG)**, or **fine-tune** it on your own examples. People often jump to the most complicated option because it sounds the most serious. That is usually a mistake. This guide gives you a clear order of operations, explains what each approach really fixes, and shows how to decide with evidence instead of guesses.

## The one-sentence version

- **Prompting** changes what you *ask* and how.
- **RAG** changes what the model *can see* when it answers.
- **Fine-tuning** changes how the model *behaves by default*.

Start with the cheapest and fastest to change, and move on only when you can prove it is not enough.

## Approach 1: Prompting

Prompting means writing clear instructions, giving context, showing examples and specifying the output format. See [writing better prompts](@guide:prompts) and [system prompts](@guide:system-prompts).

**Good for:** most tasks. Tone, format, role, step-by-step instructions, few-shot examples, and tasks that rely on general knowledge.

**Effort and cost:** lowest. You can change it in minutes, test it immediately, and undo it. No special infrastructure.

**Limits:** prompts cannot teach the model facts it never saw, such as your private documents, and very long prompts can get costly and unwieldy. Output may still vary.

## Approach 2: RAG

RAG finds relevant passages from your own documents at question time and places them in the prompt, so the model answers using that material. Our [RAG for beginners](@guide:rag) guide covers the mechanics.

**Good for:** questions about knowledge that is private, specialized or changes often: product manuals, policies, a knowledge base, recent documents. It also helps you show sources and reduces made-up answers, because the model is pointed at real text.

**Effort and cost:** medium. You must prepare documents, split them, index them, and keep the index up to date. Each query also adds retrieved text to the prompt, which adds tokens and delay.

**Limits:** quality depends on retrieval. If the right passage is not found, the answer suffers. It does not change the model's writing style or deep skills.

## Approach 3: Fine-tuning

Fine-tuning continues training a model on your own examples of inputs and ideal outputs, so the new behavior is built in. Availability, supported models and methods differ by provider, so check the current documentation, for example OpenAI's [fine-tuning and optimization guide](https://developers.openai.com/api/docs/guides/model-optimization).

**Good for:** consistent **behavior, style or format** at scale: always writing in a house voice, producing a strict structured output, classifying in your own categories, or doing a narrow task reliably with short prompts. It can let you rely less on long instructions.

**Effort and cost:** highest. You need a quality dataset of many examples, careful labeling, evaluation, and a plan to retrain when requirements change. There can be training costs and ongoing maintenance.

**Limits:** it is a poor way to add changing facts. Knowledge baked into a model goes stale, is hard to update or audit, and may not be recalled reliably. Bad training examples teach bad habits.

## The decision order

Follow this ladder:

1. **Define success.** Write what a good answer looks like and build a small evaluation set (more below).
2. **Prompt first.** Improve instructions, add examples, specify the format. Measure.
3. **If the model lacks knowledge, add RAG.** Missing, private or fast-changing information is a retrieval problem.
4. **If behavior is still inconsistent at scale, consider fine-tuning.** Style, format and narrow-task reliability are its strengths.
5. **Combine when needed.** Many real systems use a good prompt, RAG for facts and, occasionally, a fine-tuned model for behavior.

| Symptom | Likely fix |
| --- | --- |
| Answer is vague or wrong format | Better prompt, examples |
| Model does not know our policies | RAG |
| Information changes weekly | RAG |
| Needs to cite sources | RAG |
| Needs the same strict voice or schema every time, at high volume | Fine-tuning, after prompting is tested |
| Prompt has grown enormous with rules and examples | Consider fine-tuning or restructuring |
| Model makes up facts when asked about our data | RAG plus a prompt rule to say "I don't know" |

## Examples (illustrative scenarios)

**A support team wants answers from its help center.** The problem is knowledge, not style. Prompt for tone, then add RAG over the help articles. Fine-tuning would be a poor first move, since articles change.

**A marketing team needs product descriptions in a precise brand voice.** Start with a detailed prompt and a few examples. If hundreds of outputs per day still drift and prompts are long, fine-tuning on approved descriptions may help.

**A company must label incoming emails with 12 internal categories.** A prompt with category definitions and examples may be enough. If volume is large and cost or consistency matter, a fine-tuned smaller model might pay off, but only after an evaluation shows the gain.

**A legal team wants answers grounded in current contracts.** RAG, with citations and human review. Fine-tuning does not guarantee accuracy about specific documents.

## Build an evaluation set first

Whichever route you choose, you need a way to know if it worked.

- Collect **20 to 50 realistic inputs** with notes on what a good answer includes. Add tricky and edge cases.
- Decide **simple scoring**: pass/fail, or a short rubric covering correctness, format and tone.
- Run **before and after** each change, and keep the results.
- **Never tune on the same cases you report**. Keep some examples aside as a final check.
- Include a few cases where the right answer is "I don't know."

If you cannot measure improvement, you cannot know whether a costly approach was worth it.

## Common mistakes

- Fine-tuning to teach facts, which RAG handles better.
- Building RAG when the real problem was an unclear prompt.
- Skipping evaluation and judging by a few impressive examples.
- Changing prompt, retrieval and model at once, so nothing can be attributed.
- Forgetting maintenance: indexes and datasets need owners.

## Go deeper

**Trade-offs at a glance**

| | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Fixes | Instructions, format | Missing or changing knowledge | Consistent behavior, short prompts |
| Update speed | Minutes | As fast as you re-index | Retrain |
| Main cost | Tokens per call | Retrieval plus extra tokens | Data work plus training |
| Main risk | Drift | Wrong passage retrieved | Stale baked-in facts |

The original RAG paper, [Lewis et al. 2020](https://arxiv.org/abs/2005.11401), framed the problem this way: facts stored in model weights are hard to access and update, so a retriever supplies them at question time. OpenAI's [optimization guide](https://developers.openai.com/api/docs/guides/model-optimization) puts evals and prompt engineering first and lists fine-tuning for needs such as consistent formatting, shorter prompts and a smaller model for one task.

**Worked break-even calculation (assumptions are made up, replace with yours).** Suppose a long prompt of 1,500 tokens could shrink to 300 tokens after fine-tuning, at 100,000 calls a month. Saved input: 1,200 x 100,000 = 120 million tokens a month. Monthly saving = 120 x (your input price per million tokens). Subtract the one-off data and training effort, and check that the fine-tuned model's per-token price is not higher. Also compare [prompt caching](@guide:caching), which may cut the same cost with no training (see [Anthropic's caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) for how the prefix is cached). If the saving does not clearly beat the effort, stay with prompting.

**Failure modes**
- Fine-tuning on facts that change monthly.
- RAG over messy documents with no test of retrieval quality.
- No held-out test set, so gains are imagined.
- Fine-tuning a model that the provider is retiring. Check availability: the OpenAI guide notes a cut-off date for new training jobs for existing eligible customers.

**When this advice does NOT apply:** tiny volumes where any engineering costs more than the tokens saved, or regulated settings where policy dictates the approach. For the retrieval details, see [RAG for beginners](@guide:rag) and the [hands-on RAG tutorial](@guide:rag-hands-on-tutorial).

## Key takeaways

- Prompt first, because it is the cheapest, fastest and easiest to reverse.
- Use RAG when the model needs knowledge it does not have, or knowledge that changes.
- Use fine-tuning for consistent behavior, style or format at scale, not as a way to inject facts.
- Effort and cost rise from prompting to RAG to fine-tuning, so earn each step with evidence.
- Build a small evaluation set before you start, and compare after every change.

Want a one-page decision aid? Download the free Prompt, RAG or Fine-Tune decision sheet below.

**Sources (checked 2026-12-02)**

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
