---
id: choose-approach
title: Prompting vs RAG vs Fine-Tuning: How to Choose
description: Prompting vs RAG vs fine-tuning compared head to head: a scored decision table, a symptom guide and a 30-case test you can run before spending money.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompting | rag | fine-tuning | evaluation | decision guide
value: A weighted scoring table and a small test-set method that let you pick between prompting, RAG and fine-tuning with evidence instead of habit.
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: Bar chart of a weighted score for prompting, RAG and fine-tuning in an example support-bot project
---

A team builds a support bot. The answers are polite but wrong about the refund policy. Someone says "we need fine-tuning." Someone else says "we need a vector database." Both are guessing. The wrong answers come from missing facts, and one of the three options fixes that far better than the others. This page puts the three options side by side, then shows how to score them with your own numbers.

![Example weighted scores: prompting 33, RAG 45, fine-tuning 20 (hypothetical project)|Weighted score for one example project. Your weights will differ.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## The three options in one breath

- **Prompting** changes what you ask. You write clearer instructions, add examples, set a format.
- **RAG** (retrieval-augmented generation) changes what the model sees. Your software looks up the right text and puts it in the prompt. See [RAG for beginners](@guide:rag).
- **Fine-tuning** changes how the model behaves. You train it further on examples of the output you want.

A useful rule from OpenAI's accuracy guide: split problems into **context problems** (the model lacks knowledge) and **behavior problems** (format, tone, reasoning are inconsistent). Context problems point to RAG. Behavior problems point to fine-tuning. Both start with prompting, because writing a good prompt forces you to define what "good" means.

## Head to head

| Criterion | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| What it changes | The question | The evidence in the prompt | The model's habits |
| Fixes missing facts | Only if you paste them | Yes, this is its job | Poorly; facts go stale |
| Handles facts that change weekly | Paste again | Re-index the document | Retrain |
| Can show sources | Only if pasted | Yes, you know which chunk was used | No |
| Fixes tone, format, strict style | Often, with examples | Not its job | Yes, at scale |
| Time to try | Minutes | Hours to days | Days or more |
| Who maintains it | The prompt owner | Whoever owns the documents | Whoever owns the training data |
| Typical failure | Prompt grows huge and brittle | Retriever returns the wrong chunk | Training data too small or unlike real input |

Treat this table as a starting point. Provider features and limits change, so check the current documentation before you commit (see Sources).

## Score it for your own project

Pick 4 to 6 criteria that matter to you. Give each a weight from 1 to 3. Score each option from 1 (bad) to 5 (good). Multiply, add up.

Here is a hypothetical support bot. The weights and scores are assumptions for illustration, not measurements.

| Criterion | Weight | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| Answers stay current | 3 | 2 | 5 | 1 |
| Must cite a source | 3 | 2 | 5 | 1 |
| Consistent house style | 2 | 3 | 3 | 5 |
| Low setup effort | 2 | 5 | 3 | 1 |
| Low upkeep | 1 | 5 | 3 | 2 |

Weighted totals: prompting = 3x2 + 3x2 + 2x3 + 2x5 + 1x5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

RAG wins here because currency and citations carry the most weight. Change the weights and the answer changes. If this bot needed one rigid voice for millions of replies and had static facts, fine-tuning would climb. The point is not the winner. The point is that the choice is now written down and arguable.

## Which symptom do you see?

| What you see | Likely cause | First move |
| --- | --- | --- |
| Vague answers or wrong format | Unclear request | Better prompt, 2 or 3 examples |
| Does not know your documents | Missing context | RAG, or paste them if they fit |
| Facts change often | Stale knowledge | RAG |
| Needs to show where an answer came from | No traceability | RAG with source names |
| Same strict voice at high volume, prompt keeps growing | Behavior | Fine-tuning, or simplify the prompt first |

## A 30-case test you can run this week

Before any costly step, measure. OpenAI's guide suggests an evaluation set of 20 or more questions with known good answers. Anthropic's docs add that evals should mirror the real task and include edge cases.

1. Write **30 realistic questions** from real tickets or emails. Include 5 tricky ones and 3 where the right answer is "I don't know."
2. For each, write the expected answer in one line.
3. Define three checks, each worth 1 point: **correct**, **right format**, **right tone**. Max score = 90.
4. Set 10 cases aside. Do not tune against them. They are your final check.
5. Run the current prompt. Record the score and, for every miss, the cause: missing fact, wrong format, wrong tone, made-up detail.
6. Change **one** thing. Run the same 30 again.

A worked pass with made-up numbers: baseline prompt scores correct 18/30, format 21/30, tone 27/30 = 66/90 (73%). Of the 12 incorrect answers, 10 are missing facts. That is a context problem, so you add retrieval over the policy documents. The re-run gives correct 27/30, format 21/30, tone 27/30 = 75/90 (83%). Format did not move, which tells you retrieval was not the fix for those 9 misses. A tighter prompt with two examples is the next cheap step, not fine-tuning.

## Common mistakes

- **Fine-tuning to add facts.** It teaches habits well and keeps changing facts badly. Use retrieval for facts.
- **Building RAG for three pages.** If the text fits in the prompt, paste it.
- **No baseline.** Without a first score you cannot tell whether a change helped.
- **Testing on the cases you tuned on.** Keep a held-out set.
- **Changing three things at once.** You will not know what worked.

## Go deeper

**Retrieval needs its own score.** If the right chunk never reaches the model, no prompt can save you. Log, for each test question, whether the correct passage was in the top results. Fix chunking and search before touching the generator.

**Combining is normal.** A common mature setup is a good prompt, retrieval for knowledge, and sometimes a small fine-tune for format or style. OpenAI's guide says to combine fine-tuning with RAG only when both context and behavior need work.

**Fine-tuning data quality beats volume.** Training examples should look like production input, and you need a held-out validation set. Plan who will refresh the data when your product changes.

**Cost is an assumption, not a constant.** Compare per-request cost (longer prompts from retrieval) against one-off training cost and the hosting rules of your provider. Use your provider's current price page, not a number from this guide.

**Where this advice does not apply.** Safety-critical domains need domain review beyond these tests. Very small tasks need none of this: write the prompt and ship.

## FAQ

### Should I always start with prompting?
Yes, in almost every case. It is cheap, fast, and forces you to define success. Move on only when your test shows a gap that prompting cannot close.

### Is RAG better than fine-tuning?
They solve different problems. RAG supplies knowledge at question time. Fine-tuning shapes behavior. Pick by symptom, not by fashion.

### How many test cases are enough?
Twenty to fifty realistic cases is a practical start, as in the OpenAI guide. More is better when you have them. Cover tricky and "I don't know" cases too.

### Can I fine-tune a model to know my documents?
It can pick up some content, but updates are slow and you cannot point to a source. For documents that change, retrieval is the safer fit.

### What if the test shows prompting is already enough?
Then stop. The cheapest option that passes your test is the right one.

## Sources

Last verified: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Related

- [RAG for beginners](@guide:rag)
- [RAG hands-on tutorial](@guide:rag-hands-on-tutorial)
- [Prompt engineering guide](@guide:prompt-engineering-guide)
- [Why AI makes things up](@guide:hallucination)
- [Context windows explained](@guide:context)

## Printable checklist {#print}

### The order to follow

- [ ] Define what a good answer looks like.
- [ ] Try prompting first.
- [ ] Add RAG if the model lacks knowledge.
- [ ] Consider fine-tuning for behavior, style or format at scale.

### Evaluation

- [ ] I wrote 20 to 50 realistic test cases.
- [ ] I included tricky cases and "I don't know" cases.
- [ ] I defined scoring: correct, right format, right tone.
- [ ] I kept some cases aside as a final check.
- [ ] I measured before making any change.
- [ ] I changed one thing at a time and re-ran the same cases.

### Before choosing a costly option

- [ ] I proved prompting is not enough.
- [ ] I know who will maintain the documents or training data.
- [ ] I checked the provider's current documentation for support and limits.

Prompt first, retrieve for knowledge, fine-tune for behavior, and let evidence decide.
