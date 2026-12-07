---
id: rag
title: RAG for Beginners: Skeptic's Questions Answered
description: Retrieval-augmented generation explained through the questions a skeptical colleague asks: what it is, when to skip it, how it fails and how to test it.
date: 2026-11-22
order: 5
resource: rag
value: A measurable retrieval check, a decision table for paste vs RAG vs fine-tuning, and sourced failure modes.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
related: context, caching, settings, choose-approach, agents
format: qa-interview
opening: mistake
---

The most common RAG mistake is building it too early: a team stands up a vector database, an embedding pipeline and a chunking script for a three-page policy that would have fit in the prompt. The reverse mistake is just as common: pasting a thousand pages into every request and wondering why it is slow, costly and vague. This page is a Q&A, built from the questions a skeptical colleague tends to ask before approving a RAG project. Answers are short on purpose.

## The basics

**Q: What is RAG in one sentence?**
Before the model answers, your software looks up relevant text from a trusted source and puts it into the prompt, so the model answers from that material instead of from memory alone. The name is retrieval-augmented generation.

**Q: Why not just paste all our documents into the prompt?**
If they fit, do exactly that. Every model has a limited [context window](@guide:context), and even when a large collection fits, sending all of it with every question is slow, expensive and can bury the relevant passage. RAG sends only the few most relevant pieces for each question.

**Q: What are the moving parts?**
Two phases. Ahead of time you collect, clean, split into chunks, embed and store the documents. For each question you embed the question, retrieve the closest chunks, build a prompt and generate.

```
question -> embed -> search the index -> top chunks
                                         |
        prompt = instructions + chunks + question -> model -> answer + sources
```

**Q: What is an embedding, really?**
A list of numbers that places a piece of text on a map of meaning. "How do I reset my password?" and "I forgot my login" land close together despite sharing few words. That is why retrieval finds passages that keyword search misses. Many production systems combine both, often called hybrid search, so exact terms such as product codes still match.

## The skeptic's objections

**Q: Isn't fine-tuning the "proper" way to teach a model our data?**
Usually not for facts. Fine-tuning changes behaviour and style; it does not give you reliable, citable, easily updated knowledge.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Best for | Facts, documents, changing information | Style, format, specialised behaviour |
| Updating knowledge | Replace or add documents | Retrain the model |
| Can show sources | Yes | Not naturally |
| Setup effort | Moderate | Higher |

**Q: Does RAG stop hallucinations?**
No. It reduces them by grounding the answer in supplied text. Models can still misread a passage, merge two passages wrongly or answer beyond what the text says. See [hallucinations](@guide:hallucination) for the general picture.

**Q: Can I trust the answer if it cites a source?**
Only if you check that the cited passage supports the claim. A citation proves what was retrieved, not that the model read it correctly. Sample citations by hand.

**Q: What instruction should the generation step use?**
Something blunt:

```
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].

Passages:
[1] ...
[2] ...

Question: ...
```

**Q: Is it private?**
That depends on where documents and embeddings are stored and which services process them. Read each provider's data policy and keep access controls in place. See also the [privacy checklist](@guide:ai-privacy-checklist).

## Decisions

**Q: When should I skip RAG?**
When the material fits comfortably in the prompt (possibly with [prompt caching](@guide:caching) to keep repeated reads cheap), when the task is reasoning or writing rather than fact lookup, or when the knowledge is small and stable enough to live in the instructions.

**Q: How do I choose between paste, RAG and fine-tuning?**

| Your situation | Try first | Trade-off |
| --- | --- | --- |
| Under a few dozen pages, rarely changing | Paste it all, cache it | Simple, but cost grows with every question |
| Hundreds of pages, changing weekly | RAG with hybrid search | You own chunking, indexing and evaluation |
| Answers need a house style, not facts | Better prompts, then fine-tuning | Fine-tuning does not add reliable, citable facts |

**Q: How does RAG relate to agents?**
An [AI agent](@guide:agents) can use retrieval as one tool, deciding when to search, what to search for and whether to search again when results are weak. Many modern systems blend both.

## How it fails

**Q: Why do RAG systems give bad answers?**
Mostly for five reasons, roughly in the order you should check them:

- Bad chunks: a chunk cuts a table in half or loses its heading.
- Wrong retrieval: the right passage exists but is not in the top results. Better chunking, hybrid search and re-ranking help.
- Wrong amount of context: ten loosely related chunks distract; one chunk may miss the answer.
- The model ignores the sources: tell it explicitly to answer only from them.
- Stale or contradictory documents: old policy versions in the index produce old answers.

**Q: What about access control?**
Filter by the asker's permissions before retrieval, not after generation. Otherwise a user can receive text they should never see.

## Go deeper: make retrieval measurable

**Q: How do I know whether my retrieval is any good?**
Measure it before touching the prompt. The sketch below assumes `pip install sentence-transformers numpy`; the model name is one common small option that this page did not confirm in the docs, so check the [Sentence Transformers docs](https://www.sbert.net/) for current choices.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...chunk 0 text...", "...chunk 1 text..."]   # your own chunks
tests = [("How do I reset my password?", 0)]           # (question, index of the right chunk)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # unit vectors, so dot product = cosine

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"hit rate@3: {hits}/{len(tests)}")
```

Run it on 20 questions you wrote yourself. If the right chunk is missing from the top 3, fix retrieval first. The number it prints is yours, not a benchmark.

**Q: What are the failure modes experts worry about?**

- **Orphan chunks.** A chunk saying "revenue grew 3%" does not name the company. Anthropic's [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) write-up prepends a short explanation to each chunk; on its own test sets it reports top-20 retrieval failures falling from 5.7% to 2.9% when combined with keyword search (your results will differ).
- **Position bias.** Models use information in the middle of long inputs less reliably than at the start or end ([Liu et al.](https://arxiv.org/abs/2307.03172)). Put the best chunks first and keep the count small.
- **Poisoned documents.** A retrieved page can contain instructions aimed at the model. Treat retrieved text as data and follow [OWASP's prompt-injection guidance](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): least privilege, labelled untrusted content, human approval for risky actions.

**Q: When does all this NOT apply?**
If your whole corpus fits in one prompt, skip the pipeline. If questions need reasoning across many documents at once (for example "summarise every contract"), plain top-k retrieval is a poor fit; consider agentic search or pre-summarising. The original idea is in [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401); treat it as background, not a recipe. For a code-first build, follow the [hands-on RAG tutorial](@guide:rag-hands-on-tutorial).

## Your first build, in seven lines

1. Pick a small real use case, such as a 30-page FAQ.
2. Write 20 test questions with correct answers and the pages they live on.
3. Split by headings, embed, store in a lightweight index.
4. Retrieve the top 3 to 5 chunks and use the instruction above.
5. Mark each answer correct, partly correct or wrong, and note whether retrieval or generation failed.
6. Change one thing at a time: chunk size, hybrid search, re-ranking, wording.
7. Show sources to users and give them a way to report bad answers.

Use the free starter checklist below (@res:rag) when you plan your first project.

## Key takeaways

- RAG retrieves relevant text first, then asks the model to answer from it.
- Skip it when the material fits in the prompt.
- It beats fine-tuning for changing facts, and it can show sources.
- Quality depends mostly on chunking, retrieval and blunt instructions.
- Test with a fixed question set before trusting it.

### Sources (checked 2026-12-06)

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers documentation](https://www.sbert.net/)

## FAQ

### What does RAG stand for?

Retrieval-augmented generation: the model's generation is augmented with retrieved information.

### Does RAG stop hallucinations completely?

No. It reduces them by grounding answers in provided text, but models can still misread or over-generalise. Citations, strict instructions and evaluation help.

### Do I need a vector database?

For a small prototype, not necessarily. A simple file or in-memory index may be enough. For large or frequently updated collections, a vector database or a database with vector search is practical.

### How big should chunks be?

There is no universal number. Many projects start with a few hundred words and adjust after testing. Respect natural boundaries such as headings, and test several sizes against your question set.

### Is RAG private?

It depends on where your documents and embeddings are stored and which services process them. Read the data policies of every provider involved, and keep access controls in place.
