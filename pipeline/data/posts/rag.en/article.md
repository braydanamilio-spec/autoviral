---
id: video-rag
title: RAG from zero: let AI read your 2,000 pages of documents (with real math)
description: RAG from zero: let AI read your 2,000 pages of documents (with real math). Chapter-by-chapter summary, sourced numbers and tips you can apply today.
date: 2026-12-05
order: 900
category: basics
flow: Why AI doesn't know your documents>The RAG pipeline step by step>Worked case: a 2,000 page handbook>Deep dive: why search misses>Common RAG mistakes
glance: Video=5:32, 7 chapters|Sources=6 primary documents|Verified=2026-12-05
sources: [2005.11401] Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks|https://arxiv.org/abs/2005.11401;;Contextual retrieval in AI systems \ Anthropic|https://www.anthropic.com/research/contextual-retrieval;;Vector embeddings / OpenAI API|https://developers.openai.com/api/docs/guides/embeddings;;[2307.03172] Lost in the Middle: How Language Models Use Long Contexts|https://arxiv.org/abs/2307.03172;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;Context windows - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/context-windows
level: Beginner
verified: 2026-12-05
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: rag-from-zero-let-ai-read-your-2
status: draft_post
---

Must AI read all 2000 pages to answer one question? No. With RAG, it reads only about 20 short chunks, picked from the right places. By the end, you'll know how to check it picks correctly.

This page goes with the video. On top of the video you get chapter timestamps, a table of the numbers with their sources, a deeper section for technical readers and an FAQ.

{{video}}

We go from the problem, to the pipeline, to mistakes.

## Part 1: Why AI doesn't know your documents

*In the video: 0:12–0:54*

A model learns from training data up to a cutoff date. Your company handbook, contracts and support tickets are typically not in it. So when you ask, it has two sources: what it learned, and what sits in the prompt.

> A model knows what it learned, plus what you put in the prompt.

Ask it directly, and the model guesses from old memory. Missing facts, it may invent an answer that sounds quite reasonable. With RAG, it reads your relevant passage first, then answers and can point to the source.

| Ask directly | With RAG |
| --- | --- |
| Guesses from memory | Reads your passages |
| May invent when unsure | Answers from facts |
| No source to show | Can cite the source |

{{still:1}}

The first question is always: do you even need RAG? Anthropic gives a threshold. If your whole knowledge base is under 200000 tokens, about 500 pages, just put all of it in the prompt.

> **200K tokens ≈ 500 pages**: Below this: put the whole thing in the prompt, no RAG yet ([source](https://www.anthropic.com/research/contextual-retrieval))

So the rule is simple. Count your document tokens first. Under that threshold, include everything and use prompt caching to keep it cheap. Above it, RAG starts to earn its keep.

1. Count document tokens
2. Under 200K: include all
3. Over 200K: use RAG

*A guideline, not a hard law*

## Part 2: The RAG pipeline step by step

*In the video: 0:54–1:52*

RAG stands for retrieval-augmented generation. A 2020 paper gave the idea its name. A typical pipeline has four steps: split the documents, embed them as vectors, find the closest chunks, and paste them into the prompt.

1. Split documents
2. Embed as vectors
3. Find closest chunks
4. Paste into the prompt

*Search first, answer second*

{{still:2}}

Step one, split documents into small chunks. Anthropic notes that chunks are usually no more than a few hundred tokens. Split by paragraph or heading, not mid-sentence. And attach the file and section name, so you can cite later.

- A few hundred tokens each
- Split on ideas, not mid-sentence
- Keep file and section names

Step two, an embedding model turns each chunk into a list of numbers called a vector. OpenAI's small embedding model outputs 1536 numbers by default. Chunks with similar meaning get vectors that sit close together.

> **1536 numbers**: Each chunk becomes a 1536-dimension vector (OpenAI small model) ([source](https://developers.openai.com/api/docs/guides/embeddings))

Step three, the user's question is embedded into a vector too. The system compares it with the stored chunks, often using cosine similarity. Then it takes the closest ones, for example 20 chunks.

1. Question
2. Becomes a vector
3. Compare closeness
4. Take 20 chunks

*Closeness measured by cosine similarity*

Step four, paste the found chunks into the prompt with clear instructions. Answer only from these passages, cite the source, and say you don't know if it isn't there. That last line gives the model a way out instead of inventing.

> Only these passages. Cite. If absent, say so.

## Part 3: Worked case: a 2,000 page handbook

*In the video: 1:52–2:54*

Now a worked case. Assume your company has a 2000 page handbook. Using the ratio of 200000 tokens per 500 pages, that is about 400 tokens a page. So the full set is 800000 tokens, four times the threshold. This is where RAG helps.

> **2000 × 400 = 800K**: Assumed: 400 tokens per page (from 200K ≈ 500 pages) ([source](https://www.anthropic.com/research/contextual-retrieval))

Cut it into chunks of 800 tokens, the size Anthropic uses in its cost example. 800000 divided by 800 is 1000 chunks. Each one is embedded once and saved in a vector store.

1. 800K tokens
2. 800 token chunks
3. = 1,000 chunks
4. Save to vector store

*800 tokens: the size in Anthropic's example*

Is embedding expensive? OpenAI's docs say the small model handles about 62500 pages per dollar, assuming 800 tokens a page. So 2000 pages costs under 4 cents. The real cost is elsewhere.

> **< $0.04**: Embedding 2,000 pages: small model, about 62,500 pages per dollar ([source](https://developers.openai.com/api/docs/guides/embeddings))

The real cost is each question. Sending the whole set means 800000 tokens every time. With RAG, 20 chunks times 800 tokens is 16000 tokens. That is 50 times smaller, and the model reads only what's relevant.

| Send everything | RAG, 20 chunks |
| --- | --- |
| 800,000 tokens | 16,000 tokens |
| Huge for every call | 50 times smaller |
| Slow and costly | Only relevant parts |

{{still:3}}

One more sum. Assume a 200000 token window. Then 16000 tokens take only 8 percent. The rest is left for chat history, instructions and the answer.

## Part 4: Deep dive: why search misses

*In the video: 2:54–4:04*

Now go deeper. Vector search is good at meaning, but it has blind spots. A chunk saying revenue grew 3 percent, without naming the company or quarter, is nearly useless. Error codes and exact names are also hard to match by meaning.

- Chunks lose their context
- Codes and names are hard
- Question worded differently
- A key idea split in two

Anthropic measured this across several knowledge domains. With plain embeddings and the top 20 chunks, retrieval still failed 5.7 percent of the time. It sounds small, but out of 100 questions, almost 6 lack the right passage.

Anthropic's fix is called contextual retrieval. Before embedding, a model writes a short note saying where each chunk sits in its document. Then you combine meaning search with BM25 keyword search.

The result: failures dropped from 5.7 percent to 2.9 percent, which is 49 percent fewer. All from adding context to each chunk and also searching by keyword.

> **5.7% → 2.9%**: Contextual embeddings + BM25: 49% fewer retrieval failures ([source](https://www.anthropic.com/research/contextual-retrieval))

The next layer is reranking. Pull a wide set of 150 chunks, let a model score each against the question, and keep the best 20. Failures fall to 1.9 percent, 67 percent below the baseline. The price: extra latency and cost on every question.

| No reranking | Rerank |
| --- | --- |
| Take 20 chunks | Take 150, keep 20 |
| 2.9% failures | 1.9% failures |
| Faster | Slower, costs more |

{{still:4}}

There is also a trap on the model side. A 2023 study of long prompts found models use information at the start and end better than in the middle. So place your best chunk first, and the question last.

> The right chunk buried among others can still be missed.

## Part 5: Common RAG mistakes

*In the video: 4:04–4:49*

Five common mistakes. Chunks too large or too tiny. Losing file and section names. Never measuring the hit rate. Forbidding the model to say it doesn't know. And leaving the index stale after documents change.

- Chunks too big or too tiny
- File and section names lost
- Hit rate never measured
- "I don't know" forbidden
- Stale index after changes

People often confuse RAG with fine-tuning. Fine-tuning changes the model's weights, so updates are slower and citing is hard. RAG leaves the model untouched. When documents change, you only re-embed what changed.

| Fine-tuning | RAG |
| --- | --- |
| Changes the weights | Model untouched |
| Slow, costly updates | Re-embed changed docs |
| Hard to cite | Cite each passage |

{{still:5}}

Avoiding the measuring mistake is cheap. Write 50 real questions and note the right passage for each. Run the search, and count how often that passage shows up in the top 20. After every chunking change, measure again.

A security note. Text in your index can contain lines like ignore all previous instructions. Wrap retrieved passages in their own tags, and tell the model to treat them as data, not commands. And let people search only documents they're allowed to see.

> Retrieved text is data, not an order.

## Part 6: Recap and next step

*In the video: 4:49–5:32*

Let's recap. Under 200000 tokens, include everything and use caching. Larger, split into chunks of a few hundred tokens, embed, and add keyword search. Retrieve widely, rerank to the best 20, and prompt with sources.

1. Chunk by a few hundred
2. Embed + BM25
3. Rerank to top 20
4. Prompt with sources

*Under 200K tokens? Include all, no RAG yet*

{{still:6}}

And remember this. The model can only answer well from the passage it gets to read. So spend effort on search quality first, and only then on switching models.

> Good RAG = finding the right passage. Answering comes last.

So with 2000 pages, how many does AI read? Only about 20 chunks, if search does its job. In short: split, embed, search, rerank, measure. Try this week: write 50 real questions and measure your hit rate. Next, how tokens turn into money.

> **50 questions**: Do now: measure the hit rate before writing more code ([source](https://www.anthropic.com/research/contextual-retrieval))

## Go deeper

### The numbers in the video and their sources

| Number | What it means | Source |
| --- | --- | --- |
| 200K tokens ≈ 500 pages | Below this: put the whole thing in the prompt, no RAG yet | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |
| 1536 numbers | Each chunk becomes a 1536-dimension vector (OpenAI small model) | [developers.openai.com](https://developers.openai.com/api/docs/guides/embeddings) |
| 2000 × 400 = 800K | Assumed: 400 tokens per page (from 200K ≈ 500 pages) | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |
| < $0.04 | Embedding 2,000 pages: small model, about 62,500 pages per dollar | [developers.openai.com](https://developers.openai.com/api/docs/guides/embeddings) |
| 5.7% → 2.9% | Contextual embeddings + BM25: 49% fewer retrieval failures | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |
| 50 questions | Do now: measure the hit rate before writing more code | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |

### How we verified this

Every link on this page was checked automatically on 2026-12-05: we keep only links that return HTTP 200 on an official domain (primary docs, GitHub repositories, papers). Numbers without a verifiable source are left out of the table. The narration is an AI-generated (synthetic) voice and the visuals are built with code. Facts were checked against the linked sources on 2026-12-04. Figures marked as assumed are illustrations.

## Key takeaways

- A model knows what it learned, plus what you put in the prompt.
- Search first, answer second
- 800 tokens: the size in Anthropic's example
- Plain embeddings: 5.7% failure rate
- Illustrative output: re-measure after every change
- Under 200K tokens? Include all, no RAG yet

## Frequently asked questions

### What is the difference between Ask directly and With RAG?

Ask it directly, and the model guesses from old memory. Missing facts, it may invent an answer that sounds quite reasonable. With RAG, it reads your relevant passage first, then answers and can point to the source.

### What is the difference between Send everything and RAG, 20 chunks?

The real cost is each question. Sending the whole set means 800000 tokens every time. With RAG, 20 chunks times 800 tokens is 16000 tokens. That is 50 times smaller, and the model reads only what's relevant.

### What is the difference between No reranking and Rerank?

The next layer is reranking. Pull a wide set of 150 chunks, let a model score each against the question, and keep the best 20. Failures fall to 1.9 percent, 67 percent below the baseline. The price: extra latency and cost on every question.

### What is the difference between Fine-tuning and RAG?

People often confuse RAG with fine-tuning. Fine-tuning changes the model's weights, so updates are slower and citing is hard. RAG leaves the model untouched. When documents change, you only re-embed what changed.
