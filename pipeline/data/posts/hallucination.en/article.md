---
id: video-hallucination
title: Why AI makes things up and sounds sure (and 4 fixes)
description: Why AI makes things up and sounds sure (and 4 fixes). Chapter-by-chapter summary, sourced numbers and tips you can apply today.
date: 2026-12-12
order: 900
category: basics
flow: What a hallucination is>Scoring rewards guessing>Real measurements>Go deeper: facts seen once>4 ways to reduce it
glance: Video=4:50, 7 chapters|Sources=4 primary documents|Verified=2026-12-12
sources: [2509.04664] Why Language Models Hallucinate|https://arxiv.org/abs/2509.04664;;Why Language Models Hallucinate|https://arxiv.org/html/2509.04664v1;;Why language models hallucinate / OpenAI|https://openai.com/index/why-language-models-hallucinate/;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Beginner
verified: 2026-12-12
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: why-ai-makes-things-up-and-sounds-sure
status: draft_post
---

Three chatbots, one simple question, zero right answers. So why does AI make things up, but sound so sure?

This page goes with the video. On top of the video you get chapter timestamps, a table of the numbers with their sources, a deeper section for technical readers and an FAQ.

{{video}}

Researchers asked each chatbot for the title of one author's PhD thesis, back in May two thousand twenty-five.

Three chatbots gave three different titles, with years ranging from two thousand two to two thousand seven.

None of the three titles was correct. And none of the three years was correct either.

Five stops today: what it is, why scoring rewards guessing, real numbers, rare facts, and four fixes.

## Part 1: What a hallucination is

*In the video: 0:26–1:02*

This is called a hallucination. OpenAI defines it as a plausible but false statement made by a language model.

> Hallucination: plausible but false statements.

The danger is the tone. A true sentence and an invented one read equally smooth and specific.

| True answer | Invented answer |
| --- | --- |
| Fluent | Fluent |
| Specific details | Specific details |
| Confident tone | Confident tone |

{{still:1}}

So the writing style alone won't tell you which one is real. You need a check outside the text.

> Style won't tell you what's real. Check outside the text.

A model writes by predicting what text comes next. It picks a likely piece, then another one.

1. Your question
2. Predict next piece
3. Repeat
4. Fluent answer

*One likely piece at a time*

Nothing in that step forces it to look the fact up. Likely text is not a checked fact.

| Likely text | Checked fact |
| --- | --- |
| Sounds right | Looked up |
| Comes from patterns | Has a source |

Ask for the birthday of a little-known person. A blind guess still has a one in three hundred sixty-five chance.

> **1 / 365**: chance a blind birthday guess is right ([source](https://openai.com/index/why-language-models-hallucinate/))

Saying I don't know scores zero, for sure. So under plain accuracy, the guess always looks smarter.

| Say I don't know | Guess a date |
| --- | --- |
| Scores 0 for sure | 1 in 365 chance to score |
| Honest | Looks smarter |

## Part 2: Scoring rewards guessing

*In the video: 1:02–2:01*

Here is the core claim of a paper from two thousand twenty-five, by Kalai and colleagues.

> Our tests reward guessing.

Models hallucinate because training and evaluation reward guessing, instead of admitting they are not sure.

1. Training rewards guessing
2. Evaluation rewards guessing
3. A habit of guessing

*Admitting uncertainty scores nothing*

Think of a multiple choice exam with no penalty. A blank scores nothing. A wild guess might score.

| Leave it blank | Guess anyway |
| --- | --- |
| Scores 0 for sure | Might score |
| Honest | Higher average score |

{{still:2}}

So a smart student answers every question. Models are graded the same way, so they learn the same habit.

> No penalty for wrong answers? Answer every question.

Let's do the math. Assume one hundred hard questions, and each guess is right twenty-five percent of the time.

> **100 × 25%**: assumed: 100 hard questions, 25% chance per guess ([source](https://arxiv.org/html/2509.04664v1))

Guessing all of them earns twenty-five points. Saying I don't know every time earns zero.

| Always guess | Always I don't know |
| --- | --- |
| 25 right | 0 right |
| 25 points | 0 points |

Now change one rule: a wrong answer costs three points. Right still earns one. I don't know earns zero.

> Right +1 · Wrong −3 · I don't know 0

Guessing a hundred questions now wins twenty-five points and loses two hundred twenty-five. That totals minus two hundred.

> **25 − 225 = −200**: assumed: 25 right, 75 wrong × 3 points ([source](https://arxiv.org/html/2509.04664v1))

Silence suddenly wins. Same model, same questions, but one new rule flips the best strategy.

> Change the scoring rule, and silence wins.

The paper suggests stating the confidence target in the question itself, so the model knows the rule.

1. State the target
2. Model knows the rule
3. Below target: abstain

*The rule goes in the prompt*

For example: answer only if more than seventy-five percent sure, because a wrong answer costs three points.

> **75% ↔ −3**: a 75% confidence bar matches a 3-point penalty ([source](https://arxiv.org/html/2509.04664v1))

## Part 3: Real measurements

*In the video: 2:01–3:02*

OpenAI published a comparison on a question set called SimpleQA. It measures three rates for each model.

- Abstention: says I don't know
- Accuracy: right answers
- Error: wrong answers

The older model, o4-mini, almost always answered. It abstained only one percent of the time.

> **1%**: almost always answered ([source](https://openai.com/index/why-language-models-hallucinate/))

The price of always answering: accuracy was twenty-four percent, and the error rate reached seventy-five percent.

> **75%**: accurate 24% · wrong 75% ([source](https://openai.com/index/why-language-models-hallucinate/))

The model gpt-5-thinking-mini abstained on fifty-two percent of questions. It said I don't know far more often.

> Said I don't know on 52% of questions.

Its accuracy was twenty-two percent, about the same. But its error rate fell to twenty-six percent.

> **26%**: accurate 22% · wrong 26% ([source](https://openai.com/index/why-language-models-hallucinate/))

Judge by accuracy alone and the older o4-mini wins, twenty-four percent to twenty-two. A small edge.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Accuracy 24% | Accuracy 22% |
| Small edge | Slightly lower |

{{still:3}}

Judge by errors and it loses badly, seventy-five percent to twenty-six. One single score misleads you.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Errors 75% | Errors 26% |
| Loses badly | Far fewer |

An honest caveat: these are OpenAI's own numbers, on one question set. Your work may differ.

> One vendor, one question set. Measure your own.

So measure it yourself. Pick twenty questions you already know the answers to, then ask the AI each one.

1. 20 known questions
2. Ask the AI each one
3. Sort every answer

*Same 20 questions for every model*

Sort the answers into three piles: right, wrong and I don't know. Then compare two models on the same twenty.

- Right
- Wrong
- I don't know

Don't lump I don't know with wrong. I don't know sends you to check. A confident wrong answer gets believed.

| Confident wrong | I don't know |
| --- | --- |
| You believe it | You go and check |
| Nobody checks | Lower risk |

## Part 4: Go deeper: facts seen once

*In the video: 3:02–3:33*

Why are some questions extra risky? Some facts follow patterns, like grammar. Others don't, like birthdays.

1. Patterned: grammar
2. Arbitrary: birthdays
3. Recall only

*Arbitrary facts follow no pattern*

No amount of reasoning gets you to a birthday. You can only recall it, if you saw it.

> A birthday can't be reasoned out. Only recalled.

The paper gives an example: suppose twenty percent of birthday facts appear exactly once in the training data.

> **20%**: the paper's example: birthday facts seen exactly once ([source](https://arxiv.org/html/2509.04664v1))

Then expect a base model to hallucinate on at least twenty percent of those birthday questions.

1. 20% seen once
2. Base model
3. Hallucinates on at least 20%

*The paper's example, about base models*

By contrast, facts that show up again and again, like Einstein's birthday, are rarely wrong.

| Rare | Common |
| --- | --- |
| Little-known people | Einstein's birthday |
| Niche numbers | Repeated often |
| Must check | Rarely wrong |

{{still:4}}

So the rule of thumb is simple: the rarer the fact, the more you must check it yourself.

> The rarer the fact, the more you check.

## Part 5: 4 ways to reduce it

*In the video: 3:33–4:20*

Anthropic's guide lists ways to reduce hallucinations. Here are four fixes you can use today.

- Allow I don't know
- Quote first
- Cite every claim
- Use only your documents

Fix one: let the AI say I don't know. Add one line to your prompt, telling it not to guess.

Anthropic's guide says giving this permission can drastically reduce false information. It costs one sentence.

> Permission to say I don't know: far less false information.

Fix two: for long documents, make the AI pull exact quotes first, then answer only from those quotes.

1. Long document
2. Exact quotes
3. Answer from quotes

*Then answer from them only*

When should you do this? Anthropic suggests it for documents above twenty thousand tokens.

> **20,000 tokens**: suggested threshold for quote first ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Fix three: require a supporting quote for every claim. If a claim has no quote, it gets withdrawn.

- Every claim needs a quote
- No quote: withdraw the claim

Fix four: restrict the AI to the documents you provide, not its general knowledge.

1. Your documents
2. Answer from them only
3. No general knowledge

*Restrict what it can draw on*

A bonus check: ask the same question several times. Three runs, three different answers? That's likely a guess.

> **3 RUNS · 3 ANSWERS**: different answers = likely guessing ([source](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

But don't over-trust it. A repeated answer can still be wrong. These fixes reduce errors, not remove them.

| Myth | Fact |
| --- | --- |
| A good prompt ends it | It only reduces |
| Same answer means true | Still check the source |

{{still:5}}

## Part 6: From now on, you catch the guess before you trust it

*In the video: 4:20–4:50*

Next episode: MCP, one standard for AI tools.

> Next: MCP, one standard for AI tools

To recap: AI predicts likely text. Scoring rewards guessing. Rare facts carry the highest risk.

1. Predicts likely text
2. Scoring rewards guessing
3. Rare facts = highest risk

*Fluent does not mean true*

{{still:6}}

Try this now: let it say I don't know, demand quotes, ask twice, and check rare facts yourself.

- Let it say I don't know
- Demand quotes
- Ask twice and compare
- Check rare facts yourself

Three chatbots sounded sure and were all wrong because guessing is cheap, so next time, make I don't know safe.

> AI sounds sure because guessing is cheap.

## Go deeper

### The numbers in the video and their sources

| Number | What it means | Source |
| --- | --- | --- |
| 1 / 365 | chance a blind birthday guess is right | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 100 × 25% | assumed: 100 hard questions, 25% chance per guess | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 25 − 225 = −200 | assumed: 25 right, 75 wrong × 3 points | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 75% ↔ −3 | a 75% confidence bar matches a 3-point penalty | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 1% | almost always answered | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 75% | accurate 24% · wrong 75% | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 26% | accurate 22% · wrong 26% | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 20% | the paper's example: birthday facts seen exactly once | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 20,000 tokens | suggested threshold for quote first | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| 3 RUNS · 3 ANSWERS | different answers = likely guessing | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |

### How we verified this

Every link on this page was checked automatically on 2026-12-12: we keep only links that return HTTP 200 on an official domain (primary docs, GitHub repositories, papers). Numbers without a verifiable source are left out of the table. This video uses an AI-generated (synthetic) voice and code-built visuals; facts were checked against the linked sources. Figures marked as assumed are illustrations.

## Key takeaways

- Hallucination: plausible but false statements.
- Our tests reward guessing.
- Said I don't know on 52% of questions.
- Arbitrary facts follow no pattern
- One extra line in the prompt
- Next: MCP, one standard for AI tools

## Frequently asked questions

### What is the difference between True answer and Invented answer?

The danger is the tone. A true sentence and an invented one read equally smooth and specific.

### What is the difference between Likely text and Checked fact?

Nothing in that step forces it to look the fact up. Likely text is not a checked fact.

### What is the difference between Say I don't know and Guess a date?

Saying I don't know scores zero, for sure. So under plain accuracy, the guess always looks smarter.

### What is the difference between Leave it blank and Guess anyway?

Think of a multiple choice exam with no penalty. A blank scores nothing. A wild guess might score.

### What is the difference between Always guess and Always I don't know?

Guessing all of them earns twenty-five points. Saying I don't know every time earns zero.
