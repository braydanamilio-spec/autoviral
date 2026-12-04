---
id: llm-explained
title: What Is an LLM? Large Language Models Explained Simply
description: What is an LLM? Learn in plain English how a large language model predicts the next word, learns from text, and still writes essays and code.
date: 2026-12-25
publish_at: 2026-12-25T14:00
order: 113
category: basics
tags: what is an LLM|large language models|how AI works
tagkeys: llm|language-models|how-ai-works
flow: Text becomes tokens>Model predicts next token>Repeat many times>Training shapes the guesses>Tools and checks
glance: Core trick=Predict the next token|Learned from=Huge amounts of text|Main limit=Fluent is not the same as true
anchors: what is an LLM|large language model|LLM explained|how LLMs work|large language models
sources: Vaswani et al., Attention Is All You Need (arXiv)|https://arxiv.org/abs/1706.03762;;Ouyang et al., Training language models to follow instructions with human feedback (arXiv)|https://arxiv.org/abs/2203.02155;;Google for Developers: Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: tokens, context, hallucination, prompts
level: Beginner
verified: 2026-12-02
value: A runnable 15-line temperature and softmax demo that makes next-token sampling tangible, plus a decision table for when an LLM, a search engine or ordinary code is the right tool.
format: explainer-deep
opening: question
---

If a large language model only guesses the next word, how can it write a whole essay? The honest answer is that "guessing the next word" is a much richer job than it sounds, and this guide explains **what an LLM is** by taking the machine apart in layers. An LLM, or large language model, is the technology behind ChatGPT, Claude, Gemini and many other assistants. You need no maths, but we do go all the way down to a runnable demo.

## One analogy: autocomplete that read a library

Picture the suggestion bar above your phone keyboard. It offers three words after "see you". Now imagine a version trained not on your texts but on an enormous collection of books, articles, code and conversations, and trained to follow instructions rather than only to continue sentences. Give it "The cat sat on the" and it favours "mat" or "floor". Give it a paragraph, then ask it to keep going, and it keeps choosing the next piece, again and again.

The analogy has limits, and we mark them as we go. A phone keyboard looks at the last word or two. An LLM looks at everything in the conversation so far. That difference is where the essay comes from.

## The whole machine in one diagram

```text
your text
   |
   v
[ 1. Tokenizer ]    "The cat sat" -> [The][ cat][ sat]  -> numbers
   |
   v
[ 2. Transformer ]  many layers; attention decides which earlier
   |                tokens matter for the next one
   v
[ 3. Scores ]       one score per possible next token
   |
   v
[ 4. Sampling ]     softmax -> probabilities -> pick one (temperature)
   |
   v
new token --> appended to the text --> back to step 1 (repeat)
```

Every reply is this loop run many times. Training decides the numbers inside step 2. Everything else is bookkeeping.

## Internals, layer by layer

### Tokens: what the model actually reads

Models do not read words as you do. Text is cut into **tokens**: sometimes a whole word, sometimes part of a word, a punctuation mark or a space. Each token becomes a list of numbers. Limits, speed and billing are usually counted in tokens, not words. Our guide to [what tokens are](@guide:tokens) has examples, and the free [tokens cheat sheet](@res:tokens) helps you estimate costs and limits.

### Attention: how "it" finds its noun

The key invention is the **transformer**, introduced in the 2017 paper [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Its attention mechanism lets the model weigh which earlier tokens matter most for the next one. In "The trophy did not fit in the suitcase because it was too big", attention helps connect "it" with "trophy", not "suitcase". Stacking many such layers lets the model hold the thread of an essay for paragraphs. This is the part the phone-keyboard analogy cannot explain.

### Training: where the numbers come from

Training happens in stages, and details differ between companies.

| Stage | What happens | Effect |
| --- | --- | --- |
| Pre-training | Reads a very large body of text and learns to predict next tokens | Language skill, broad knowledge |
| Instruction tuning | Trained on examples of questions and good answers | Follows requests instead of just continuing text |
| Feedback training | Human or automated feedback ranks answers; the model is nudged toward preferred ones | More helpful, safer, better formatted |
| Evaluation | Teams test for errors, bias and misuse | Fixes and new versions |

The paper on [training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) describes one influential way to do the feedback stage. Google's free [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) is a structured next step.

### Why an essay emerges

To predict the next token well across billions of sentences, a model has to pick up grammar, style, common facts, how arguments are structured and how code is formatted. An essay is not planned like a human plan. It emerges from thousands of well-informed next-token choices, each conditioned on everything before it. That also explains why a model can start a sentence confidently and argue itself into a corner: it does not always know the ending when it writes the beginning.

## See sampling with your own eyes

The model outputs a score (a logit) for every possible next token. A softmax turns scores into probabilities, and temperature rescales them before one token is chosen. This runs on any Python 3. The scores are made up for illustration, not taken from a real model:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # subtract max for numeric stability
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["mat", "floor", "sofa", "democracy"]
logits = [4.0, 3.0, 2.5, -2.0]          # made-up scores
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

At temperature 0.2 "mat" gets about 0.99; at 2.0 it falls to about 0.47 and unlikely words gain share. Low temperature makes output steadier, high temperature more varied. Even at very low settings, hosted models are often not perfectly reproducible, so do not build a test that needs identical text twice. Our [prompts guide](@guide:prompts) shows how to experiment with these settings, and [Anthropic's prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) covers the instruction side.

## Where the analogy breaks: limits and the right tool

**What an LLM is not.** It is not a search engine: unless connected to a search or document tool, it generates text from patterns rather than looking things up. It is not a database of facts: it stores statistical patterns, so it can blend or invent details. And its fluency is a property of the writing, not a guarantee of accuracy.

**Why it makes things up.** The goal is a plausible continuation, so when reliable information is missing the most plausible text can be false. This is more likely with obscure facts, recent events, exact quotes, numbers and references. See [AI hallucinations](@guide:hallucination).

**Memory is the context window.** The model only "sees" the tokens inside its window: your messages, its replies and any files or tool results. It carries no hidden memory of past chats unless a memory feature is on. See the [context window guide](@guide:context).

**Cost and knowledge limits.** In the standard transformer design, attention work grows faster than linearly with input length, which is one reason long inputs cost more and run slower. Providers bill by tokens and publish current prices. The model also knows nothing after its training data ends unless a tool supplies it.

| Job | Best fit | Why |
| --- | --- | --- |
| Draft, rephrase, summarise supplied text | LLM | Language is its strength |
| Look up a current fact | Search engine, or an LLM with search | Needs fresh, citable sources |
| Exact arithmetic, dates, counts | Code or a calculator | Deterministic and testable |
| Answers from your documents | LLM plus retrieval | Gives it the right text to read |

Practical habits follow from the mechanism: be specific (see [writing better prompts](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide)), supply source text when facts matter, verify names, numbers, dates and citations, and treat the first answer as a draft. Our [best free AI tools](@guide:best-free-ai-tools) list shows how assistants differ.

**When this does NOT apply.** The "predict the next token" picture is accurate for the core mechanism, but real products add training stages, tools, search and sometimes extra reasoning steps. For those systems, "it only guesses the next word" understates what the whole product does, while "it understands" overstates it. Sizes of models are often unpublished, so be sceptical of any single parameter count you see quoted.

## Practise with tokens

The quickest way to feel how an LLM works is to look at tokens and context in practice. Open our free [tokens cheat sheet](@res:tokens), try one of your own prompts and see how a longer message uses more of the window. Once you have seen that, next-token prediction stops being an abstraction.

## Key takeaways

- An LLM is a large language model trained to predict the next token in text.
- Attention over earlier tokens, repeated in a loop, is what turns prediction into essays, code and conversation.
- Training combines reading large amounts of text with instruction examples and feedback.
- It is not a search engine or a database, and fluent text can still be false.
- Give context and source text, and verify important details.

## FAQ

### What is an LLM in simple words?

An LLM is a computer program trained on a huge amount of text to predict what comes next in a sentence. By doing that many times, it can answer questions, summarise, translate and write. It does not look up answers unless it is connected to tools.

### Is ChatGPT an LLM?

ChatGPT is a chat product built on large language models. The model is the engine; the app adds the chat interface, safety rules and sometimes tools such as search or file reading. Claude and Gemini work similarly.

### How do LLMs learn?

They first learn language patterns by predicting text from very large datasets. Then they are tuned with examples of good answers and with feedback so that they follow instructions and behave more helpfully. Companies differ in methods and rarely publish all details.

### Why do LLMs get facts wrong?

They generate plausible text rather than retrieve verified facts. When information is rare, missing or ambiguous, the most plausible continuation can be false. Give the model source material and verify anything important.

### Does an LLM think or understand?

That is debated. It can perform tasks that look like reasoning, yet it works by processing numbers learned from text and can fail in surprising ways. It is safest to treat it as a powerful text tool whose output you review, not as an infallible mind.
