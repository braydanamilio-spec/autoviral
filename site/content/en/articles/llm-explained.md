---
id: llm-explained
title: What Is an LLM? Large Language Models Explained Simply
description: What is an LLM? Learn in plain English how a large language model predicts the next word, learns from text, and still writes essays and code.
date: 2026-12-15
publish_at: 2026-12-15T14:00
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
---

A student once asked her teacher a fair question: "If it only guesses the next word, how can it write a whole essay?" The teacher smiled and played a game. "The cat sat on the..." The class said "mat". "Once upon a..." Everyone said "time". Then she asked them to keep going, one word at a time, for a full paragraph, and the room slowly realised that guessing the next word, over and over, can build something that looks like thought. That game is the heart of this guide to **what an LLM is**.

An LLM, or large language model, is the technology behind ChatGPT, Claude, Gemini and many other assistants. You do not need maths to understand the main ideas. By the end you will know what the model is doing, how it learned, why it is sometimes confidently wrong and what that means for how you use it.

## What does LLM stand for?

LLM means **large language model**.

- **Language** because it works with text (and in many modern systems also images, audio or code).
- **Model** because it is a mathematical system that has learned patterns from examples, not a database of facts and not a person.
- **Large** because it contains a huge number of adjustable internal numbers, called parameters, and was trained on a very large amount of text. Exact sizes vary by model and are often not published, so be sceptical of any single number you see quoted.

A good everyday picture is autocomplete on your phone, scaled up enormously and trained to follow instructions. The prediction idea is the same; the ability is far greater.

## Step 1: Text becomes tokens

Models do not read words the way you do. Text is cut into small pieces called **tokens**: sometimes a whole word, sometimes part of a word, a punctuation mark or a space. Each token is converted into a list of numbers. Everything the model does happens on those numbers.

This matters in practice because limits, speed and billing are usually counted in tokens, not words. Our guide to [what tokens are](@guide:tokens) explains it with examples, and our free [tokens cheat sheet](@res:tokens) lets you estimate costs and limits.

## Step 2: Predict the next token

Given all the tokens so far, the model produces a probability for every possible next token. "The cat sat on the" gives high probability to "mat", "floor" and "sofa", and tiny probability to "democracy". Then one token is chosen, added to the text and the whole process repeats.

That is the entire loop for generating a reply:

1. Read all the tokens in the conversation.
2. Calculate probabilities for the next token.
3. Pick one, following a setting that controls how adventurous the choice is.
4. Add it to the text.
5. Repeat until the answer is finished.

The choice in step 3 is why the same question can give different answers. Settings such as temperature control how much randomness is allowed; our [prompting guide](@guide:prompts) shows how to experiment with them.

## Step 3: How can guessing produce an essay?

Here is the part that surprises people. To predict the next token well across billions of sentences, a model has to pick up many things about language and the world described in it: grammar, style, common facts, how arguments are structured, how code is formatted, what a polite refusal sounds like. Prediction is a simple goal, but doing it well requires building a rich internal picture of how text works.

A key invention here is the **transformer**, introduced in the 2017 paper [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Its attention mechanism lets the model weigh which earlier tokens matter most for the next one. In "The trophy did not fit in the suitcase because it was too big", attention helps connect "it" with "trophy" and not "suitcase". Stacking many layers of this lets the model hold the thread of an essay for paragraphs.

An essay, then, is not planned like a human plan. It emerges from thousands of well-informed next-token choices, each conditioned on everything before it. This also explains why a model can start a sentence confidently and then argue itself into a corner: it does not always know the ending when it writes the beginning.

## How an LLM learns

Training happens in stages. The details differ between companies, but the broad picture is similar.

| Stage | What happens | Effect |
| --- | --- | --- |
| Pre-training | The model reads a very large collection of text and learns to predict missing next tokens | Language skill and broad knowledge |
| Instruction tuning | It is trained on examples of questions and good answers | Follows requests instead of just continuing text |
| Feedback training | Human or automated feedback ranks answers, and the model is nudged toward preferred ones | More helpful, safer, better formatted |
| Ongoing evaluation | Teams test for errors, bias and misuse | Fixes and new versions |

The research paper on [training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) describes one influential way to do the feedback stage. Google's free [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) is a good next step if you want a more structured introduction.

## What an LLM is not

Three misunderstandings cause most disappointment:

- **It is not a search engine.** Unless it is connected to a search or document tool, it generates text from patterns, not by looking things up.
- **It is not a database of facts.** It stores statistical patterns, not neat records, so it can blend or invent details.
- **It does not understand like a person.** It can reason impressively in many cases, yet it can also fail on simple problems. Treat its fluency as a feature of the writing, not a guarantee of accuracy.

## Why LLMs make things up

Because the goal is a plausible continuation, a model may produce a plausible but false statement when it lacks reliable information. This is a hallucination. It is more likely when you ask about obscure facts, recent events, exact quotes, numbers and references. Our guide to [AI hallucinations](@guide:hallucination) gives practical ways to reduce and detect them.

## What an LLM remembers: the context window

During a conversation, the model only "sees" the tokens inside its context window: your messages, its replies and any files or tool results. Anything outside is invisible to it. It does not carry hidden memories of your past chats unless a memory feature is switched on. Our guide to the [context window](@guide:context) explains why long chats drift and how to restart cleanly.

## How to use this knowledge

Understanding the mechanism leads to better habits:

- **Be specific.** The more context you give, the better the predictions. See our guide to [writing better prompts](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide).
- **Provide the source text** when facts matter, instead of trusting memory.
- **Verify** names, numbers, dates and citations.
- **Iterate.** Treat the first answer as a draft and ask for improvements.
- **Choose the right tool.** Our list of [best free AI tools](@guide:best-free-ai-tools) shows how different assistants fit different jobs, and features change often.

## Go deeper: sampling, limits and the right tool

**See sampling with your own eyes.** The model outputs a score (a logit) for every possible next token. A softmax turns the scores into probabilities, and temperature rescales them before sampling. This runs on any Python 3. The scores are made up for illustration, not taken from a real model:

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

At temperature 0.2 "mat" gets about 0.99; at 2.0 it falls to about 0.47 and unlikely words gain share. Low temperature makes output steadier, high temperature more varied. Even at very low settings, hosted models are often not perfectly reproducible, so do not build a test that needs identical text twice.

**Limits worth knowing.**

- *Context cost:* in the standard transformer design, attention work grows faster than linearly with input length, which is one reason long inputs cost more and are slower. Providers bill by tokens and publish the current prices.
- *Knowledge cutoff:* the model knows nothing after its training data ends unless a search or document tool supplies it.
- *Fluency is not calibration:* a wrong answer and a right one can sound equally sure.

**Which tool for which job**

| Job | Best fit | Why |
| --- | --- | --- |
| Draft, rephrase, summarise supplied text | LLM | Language is its strength |
| Look up a current fact | Search engine, or an LLM with search | Needs fresh, citable sources |
| Exact arithmetic, dates, counts | Code or a calculator | Deterministic and testable |
| Answers from your documents | LLM plus retrieval | Gives it the right text to read |

**Pitfalls from practice:** asking for exact quotes or references from memory, trusting arithmetic written in prose, and hiding key instructions in the middle of a very long prompt.

**When this advice does NOT apply.** The "predict the next token" picture is accurate for the core mechanism, but real products add training stages, tools, search and sometimes extra reasoning steps. For those systems, "it only guesses the next word" understates what the whole product does, while "it understands" overstates it.

## Practise with tokens

The quickest way to feel how an LLM works is to look at tokens and context in practice. Open our free [tokens cheat sheet](@res:tokens), try one of your own prompts and see how a longer message uses more of the window. Once you have seen that, next-token prediction stops being an abstraction.

## Key takeaways

- An LLM is a large language model trained to predict the next token in text.
- Repeating that prediction many times, guided by attention over earlier tokens, produces essays, code and conversation.
- Training combines reading large amounts of text with instruction examples and feedback.
- It is not a search engine or a database, and fluent text can still be false.
- You get better results by giving context and source text and by verifying important details.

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
