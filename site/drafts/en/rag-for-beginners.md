---
id: rag
title: RAG for Beginners: Skeptic's Questions Answered
description: Retrieval-augmented generation explained through a skeptic's questions: when to skip it, why search misses the right passage, and how to check yours.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, agents
value: A small keyword-search experiment we ran (exact codes, same words, paraphrases), paste-versus-retrieve token arithmetic, and a decision table.
verified: 2026-12-04
updated: 2026-12-04
code_test: run
sources: Lewis et al.: Retrieval-Augmented Generation|https://arxiv.org/abs/2005.11401;;Anthropic: Contextual Retrieval|https://www.anthropic.com/research/contextual-retrieval;;Liu et al.: Lost in the Middle|https://arxiv.org/abs/2307.03172;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: qa-interview
opening: mistake
ai_review: d50883d884a6b7d3 2026-12-05 AI reviewer (not the author)
---

The most common RAG mistake is building it too early: a vector database, an embedding pipeline and a chunking script for a three-page policy that would have fitted in the prompt. The reverse mistake is pasting a thousand pages into every request and wondering why answers are slow, costly and vague. This page is a Q&A built from the questions a skeptical colleague asks before approving a project, with one small experiment you can rerun.

## The basics

**Q: What is RAG in one sentence?**
Before the model answers, your software looks up relevant text in a source you trust and puts it into the prompt. The full name, retrieval-augmented generation, comes from [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401), which paired a language model with a searchable index of Wikipedia.

**Q: Does the model learn my documents?**
No. Nothing in the model changes. It reads the retrieved passages for this one request, like an open-book exam.

**Q: What are the moving parts?**
Ahead of time: collect, clean, split into chunks, index. Per question: search, take the best chunks, build a prompt, generate.

```
question -> search the index -> top chunks
                                    |
  instructions + chunks + question -> model -> answer + sources
```

**Q: What instruction should the generation step use?**

```
Answer using only the passages below.
If they do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].

[1] ...
[2] ...

Question: ...
```

## Should we build it at all?

**Q: Why not paste everything?**
If it fits, often you should. Anthropic's [contextual retrieval article](https://www.anthropic.com/research/contextual-retrieval) says that for a knowledge base under 200,000 tokens (about 500 pages) you can include the whole thing in the prompt, helped by [prompt caching](@guide:caching).

**Q: What does retrieval save?**
Arithmetic, not a measurement. Assumptions: 400 tokens per chunk, 5 chunks per question, 600 tokens of instructions and question, 1,000 questions.

```python
CHUNK, K, FIXED, QUESTIONS = 400, 5, 600, 1000

print("corpus tokens   paste all (M tokens)   retrieve top 5 (M tokens)")
for corpus in (2_000, 20_000, 200_000):
    paste = (corpus + FIXED) * QUESTIONS / 1e6
    rag = (min(corpus, CHUNK * K) + FIXED) * QUESTIONS / 1e6
    print(f"{corpus:>13,}   {paste:>20.1f}   {rag:>25.1f}")
```

```text
corpus tokens   paste all (M tokens)   retrieve top 5 (M tokens)
        2,000                    2.6                         2.6
       20,000                   20.6                         2.6
      200,000                  200.6                         2.6
```

At 2,000 tokens retrieval saves nothing. At 200,000 the gap is large, although cached reads would narrow the price gap, and the [context window](@guide:context) still has to hold the corpus.

**Q: Paste, RAG or fine-tuning?**

| Your situation | Try first | Trade-off |
| --- | --- | --- |
| Small, stable material | Paste it, cache it | Cost grows with every question |
| Large or frequently changing facts | RAG | You own indexing and evaluation |
| Need a house style, not facts | Better prompts, then fine-tuning | Does not give citable, easily updated facts |

More detail in [choosing an approach](@guide:choose-approach).

## The experiment: where plain search fails

**Q: Why not just use keyword search?**
Try it. Below are six invented help-desk passages and a basic BM25 scorer, a standard keyword ranking formula. We ask three kinds of question.

```python
import math, re
from collections import Counter

docs = [
    "Reset your password from the sign-in page using the link we email you.",
    "Refunds are paid back to the original card within ten working days.",
    "Error E-4012 means the payment gateway timed out. Retry after one minute.",
    "Annual leave requests need manager approval two weeks in advance.",
    "Laptops must be encrypted and locked when you leave your desk.",
    "Error E-4210 means the uploaded file is larger than the size limit.",
]

def words(s):
    return re.findall(r"[a-z0-9-]+", s.lower())

def bm25(query, docs, k1=1.5, b=0.75):
    toks = [words(d) for d in docs]
    avg = sum(map(len, toks)) / len(toks)
    scores = []
    for t in toks:
        tf, s = Counter(t), 0.0
        for q in set(words(query)):
            n = sum(q in other for other in toks)
            if tf[q]:
                idf = math.log(1 + (len(toks) - n + 0.5) / (n + 0.5))
                s += idf * tf[q] * (k1 + 1) / (tf[q] + k1 * (1 - b + b * len(t) / avg))
        scores.append(s)
    return scores

tests = {
    "exact code": [("What is E-4012?", 2), ("E-4210", 5)],
    "same words": [("reset password link", 0), ("annual leave approval", 3)],
    "paraphrase": [("I forgot my login", 0), ("when do I get my money back", 1),
                   ("how do I book a holiday", 3), ("secure my computer", 4)],
}
for kind, cases in tests.items():
    hits = 0
    for q, right in cases:
        s = bm25(q, docs)
        best = max(range(len(docs)), key=s.__getitem__)
        hits += s[best] > 0 and best == right
    print(f"{kind:<11} top-1 correct: {hits}/{len(cases)}")
```

```text
exact code  top-1 correct: 2/2
same words  top-1 correct: 2/2
paraphrase  top-1 correct: 0/4
```

Read it as an illustration, not a benchmark: eight questions we wrote ourselves, on six sentences. The pattern is the useful part. Keywords nail codes and shared wording, and struggle when the user's words differ from the document's.

**Q: So embeddings fix that?**
An embedding turns text into numbers so that similar meanings sit close together, which helps with paraphrases. We did not run an embedding model here. Embeddings have the mirror weakness: Anthropic's article gives the example of an error code that semantic search may miss while BM25 matches it exactly. That is why many systems combine both (hybrid search).

## How it fails

**Q: Why do RAG answers go wrong?** Check in this order:

- The right passage was never indexed, or an outdated version is still there.
- A chunk cut a table in half or lost its heading.
- Search ranked the right passage too low.
- Too many loose chunks distracted the model, or too few missed the answer.
- The model ignored or over-read the passages. See [hallucinations](@guide:hallucination).

**Q: If it cites a source, can I trust it?**
Only after checking that the passage supports the claim. A citation shows what was retrieved, not that it was read correctly.

**Q: Is it private?**
Filter by the asker's permissions *before* retrieval, and read the data policy of every service that sees your text. See the [privacy checklist](@guide:ai-privacy-checklist).

## Go deeper

**Q: What did others measure?**
In the same Anthropic article, adding a short explanatory context to each chunk lowered the top-20 retrieval failure rate from 5.7% to 3.7% with embeddings, to 2.9% when also combined with BM25, and to 1.9% with reranking. Those are their data sets; yours will differ.

**Q: Does the order of chunks matter?**
It can. [Liu et al.](https://arxiv.org/abs/2307.03172) found models often did best when the needed information was at the start or end of a long input. Keep the chunk count small.

**Q: What about hostile documents?**
Retrieved text can carry instructions aimed at the model. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) advises least privilege, clearly separating untrusted content and human approval for privileged actions. This matters more when an [AI agent](@guide:agents) does the retrieving.

**Q: How do I check my own retrieval?**
Write 20 real questions, note which passage answers each, and count how often it appears in the top results. Fix search before touching the answering prompt. The [hands-on RAG tutorial](@guide:rag-hands-on-tutorial) builds that harness step by step.

**Q: When does this not apply?**
"Summarize every contract" needs all documents, not the top five. And a ready-made "chat with your files" product may hide chunking and search settings, leaving you only the answers and citations to check.

Plan your first project with the free starter checklist (@res:rag).

### Sources (checked 2026-12-04)

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic, Contextual retrieval](https://www.anthropic.com/research/contextual-retrieval)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## FAQ

### What does RAG stand for?

Retrieval-augmented generation: the model's output is helped by text retrieved at question time.

### Does RAG stop hallucinations completely?

No. Models can still misread or go beyond the passages. Strict instructions, citations and testing help.

### Do I need a vector database?

Not for a small prototype. A file or an in-memory index can be enough.

### How big should chunks be?

There is no universal size. Respect headings and tables, then test sizes against your own questions.
