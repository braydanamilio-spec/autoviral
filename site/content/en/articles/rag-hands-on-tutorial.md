---
id: rag-hands-on-tutorial
title: RAG Tutorial Step by Step: Teach AI Your Own Handbook
description: A RAG tutorial step by step: split your handbook into chunks, embed and retrieve them, then let an AI answer from your own documents with sources.
date: 2026-12-13
publish_at: 2026-12-13T14:00
order: 111
category: agents-tools
tags: RAG tutorial|embeddings|knowledge base
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: Gather documents>Split into chunks>Embed and store>Retrieve top matches>Answer with sources
glance: Core idea=Retrieve first, then answer|Hardest part=Good chunks and clean documents|Safety check=Cite and verify sources
anchors: RAG tutorial|RAG tutorial step by step|build a RAG system|how to build RAG|retrieval-augmented generation tutorial
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: rag, context, mcp-server-tutorial, hallucination
level: Intermediate
verified: 2026-12-02
value: A dependency-free, runnable chunk-and-retrieve script with a recall@k test harness, a decision table for chunking and retrieval choices, and the security failure modes (prompt injection, access control) most tutorials skip.
format: mini-project
opening: quote-from-docs
---

The research paper that named RAG, by [Lewis and colleagues](https://arxiv.org/abs/2005.11401), pairs a pretrained text generator with a searchable memory of documents, so the model can look things up instead of relying only on what it memorised (our paraphrase of the paper's abstract). That is the whole idea of retrieval-augmented generation, and you can build a working miniature in under an hour. This **RAG tutorial step by step** is a mini-project: five milestones, each with a result you can check.

If you want the concept first, read our [beginner's explanation of RAG](@guide:rag).

## What you will build, and what you need

You will build a small assistant that answers questions about a staff handbook and cites the section it used. It has two phases: **indexing** (split the document into chunks, turn each into a numeric fingerprint called an embedding, store them) and **answering** (embed the question, find the closest chunks, paste them into the prompt, tell the model to answer only from them).

You need Python 3 (standard library only), a text editor and optionally a chat assistant to paste the final prompt into. Time: 30 to 60 minutes. The embedding step in this project is a toy bag-of-words stand-in so everything runs offline; Milestone 5 shows where a real embedding model plugs in. If you are unsure RAG is the right tool at all, see the "does not apply" note near the end.

Everything below was run by us in a Python 3 environment on 2026-12-02. The outputs shown are what we observed on the tiny sample file, not claims about your documents.

## Milestones

### Milestone 1: create a small, clean source file

Save this as `handbook.md`. It is an invented example handbook, written for this tutorial:

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

Expected result: a four-section file. With your own documents, keep headings (they carry meaning), remove duplicates and old versions, convert scans to real text with OCR, and note file name, section and date for citations. Check confidentiality first; see [using AI safely](@guide:safety).

### Milestone 2: chunk by headings

Save this as `rag.py`. It splits on markdown headings, then into overlapping word windows, and keeps the heading as metadata:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Add this at the bottom, then run `python3 rag.py`:

```python
if __name__ == "__main__":
    chunks = chunk(open("handbook.md").read())
    vectors = embed([c["text"] for c in chunks])
    print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

Expected result (what we saw): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. Each section is shorter than 120 words, so one chunk each. On long sections you would see several chunks per heading.

### Milestone 3: search and read the top match

Append to the `__main__` block:

```python
    q = "How many days can I work from home?"
    for i in search(q, chunks, vectors, 2):
        print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

Expected result (what we saw): the first line starts with `[Remote work]` and contains "up to 3 days per week". The second hit was `[Annual leave]`, which is a reminder that rank 2 is often noise.

### Milestone 4: test like a sceptic

Retrieval is where most RAG systems fail, so measure it before you touch the prompt. Add questions with a known source section:

```python
    tests = [
        ("How many days of annual leave do I get?", "Annual leave"),
        ("How far ahead must I request holiday?", "Annual leave"),
        ("How many days can I work from home?", "Remote work"),
        ("What is the limit for meals on a business trip?", "Expenses"),
        ("Who do I tell if I lose my laptop?", "Security"),
    ]
    print("recall@1", recall_at_k(tests, chunks, vectors, 1))
    print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Expected result (what we saw): `recall@1 0.8` and `recall@3 1.0`. One question missed at rank 1: the meals question went to "Security", because the toy embedding matches shared words and "meals", "business" and "trip" do not appear in the Expenses text, which says "travelling". That miss is the lesson, not a bug in your copy. A real embedding model captures meaning and should handle it better; measure to find out rather than assuming. Use 15 to 30 real questions on your own documents, and include some with no answer at all. Check retrieval, faithfulness, refusals, citations and how you will update the index when a policy changes.

### Milestone 5: assemble the answering prompt

Paste the top chunks into this template and send it to any chat assistant. Our [prompt writing guide](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide) explain why each part is there, as does [Anthropic's prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):

```text
You are an assistant for our staff handbook. Answer the question using only the
excerpts below. If the answer is not in the excerpts, say "I could not find this
in the handbook." After each claim, cite the source in brackets with section name.

Excerpts:
[Remote work] Staff may work from home up to 3 days per week. ...

Question: How many days can I work from home?
```

Expected result: an answer such as "Up to 3 days per week [Remote work]". Then ask something the handbook does not cover, such as the parental leave policy. Expected: the refusal sentence. If the model answers from memory instead, tighten the "only the excerpts" instruction. To go further, replace `embed` with a real embedding model call; use the same model for chunks and questions, record its name, and re-embed everything if you change it. [OpenAI's embeddings guide](https://developers.openai.com/api/docs/guides/embeddings) is one readable reference.

## It did not work

| Symptom | Likely cause | Try |
| --- | --- | --- |
| Right document, wrong paragraph | Chunks too large | Smaller chunks along headings |
| Answer cut off mid-idea | Chunks too small, no overlap | More overlap, keep the heading in the chunk |
| Misses codes and exact terms | Embeddings blur them | Add keyword search (hybrid) |
| Right chunk ranked 6th | Weak ranking | Reranking, or raise k |
| Model ignores the excerpts | Prompt lacks a boundary | Add "only the excerpts" and the refusal sentence |
| `FileNotFoundError` | Wrong folder | Run from the folder containing `handbook.md` |

Add hybrid search or reranking only after the basic version works and you can measure the difference.

## Go deeper: chunk context, security, cost and limits

**Lost context.** A chunk can lose the context of the document it came from. Anthropic's post on [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) adds a short explanation of where the chunk fits before indexing it. It reports that adding context and combining keyword and embedding search reduced failed retrievals in Anthropic's own tests (for example from 5.7% to 2.9% for the top 20 chunks, and lower with reranking). Treat those as the company's results on its own data, and measure on yours.

**Security.** Treat retrieved text as untrusted: a document can contain instructions aimed at the model (prompt injection). Enforce access control at retrieval time so people only get chunks they may read. Log which chunks were used for each answer.

**Cost as a calculation.** Embedding cost is roughly (total tokens in all chunks) x (provider's price per token), once, plus re-embedding on change. Count tokens with a tokenizer (see [tokens](@guide:tokens)) and check the current price. Answering cost scales with k x chunk size per question, and chunks occupy the [context window](@guide:context).

**Live data.** If you want the assistant to fetch data from tools instead of a static folder, see our [MCP server tutorial](@guide:mcp-server-tutorial). RAG lowers hallucinations but does not remove them; see [AI hallucinations](@guide:hallucination).

**When this does NOT apply.** If your whole handbook fits comfortably in the model's context window and rarely changes, pasting it in may beat building a pipeline. If you need exact, structured answers such as totals, a database query is the better tool. A no-code route, such as uploading files to a source-grounded assistant, is fine for personal experiments but gives you less control over chunking and retrieval; costs and limits vary, so check pricing, and see our [best free AI tools](@guide:best-free-ai-tools).

## Start with a checklist

Before you point this at real documents, run through our free [RAG starter checklist](@res:rag). It turns the milestones above into a one-page plan covering documents, chunking, testing and safety, so you catch problems on paper instead of in front of your colleagues.

## Key takeaways

- RAG finds relevant pieces of your documents first, then asks the model to answer from them.
- The pipeline is: clean documents, chunks, embeddings, search, prompt with citations, test.
- Measure retrieval with a recall test before you edit the prompt.
- Tell the model to answer only from excerpts and to say when it cannot find something.
- Test with unanswerable questions too; RAG lowers hallucinations but does not remove them.

## FAQ

### What is RAG in simple terms?

RAG means retrieval-augmented generation. The system searches your documents for the passages most related to a question and gives them to the AI so it can answer from them, instead of relying only on what it learned in training.

### Do I need to code to build a RAG system?

Not for a first experiment. Some assistants let you upload files and ask questions with citations. For more control over chunking, search and costs, a small script or a low-code workflow is the next step.

### What is the difference between RAG and fine-tuning?

RAG gives the model fresh information at question time and is easy to update by changing documents. Fine-tuning changes the model's behaviour through extra training and is better suited to style or format than to facts that change.

### How big should my chunks be?

There is no single best size. Start with chunks that each hold one complete idea, such as a section or a few paragraphs, add a small overlap, and test retrieval on real questions before adjusting.

### Does RAG stop AI from hallucinating?

It lowers the risk because the model has the right text in front of it, but it does not remove it. Poor retrieval, missing documents or a weak prompt can still produce wrong answers, so require citations and verify important claims.
