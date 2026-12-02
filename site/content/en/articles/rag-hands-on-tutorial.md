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
---

On her first week at a new company, Sam asked the chatbot a simple question: "How many days notice do I need to give for a holiday?" The assistant answered confidently, and it was completely made up, because it had never seen the company handbook. A colleague suggested the fix: stop asking the model to remember, and start handing it the right page. That idea is what this **RAG tutorial step by step** is about.

RAG stands for retrieval-augmented generation. In short, your system finds the most relevant pieces of your own documents and gives them to a language model along with the question. If you want the concept first, read our [beginner's explanation of RAG](@guide:rag). Here we will build the whole pipeline in plain language, one chunk at a time, and show where it tends to break.

## The big picture in one minute

A RAG system has two phases.

1. **Indexing (done once, and again when documents change):** collect documents, split them into chunks, turn each chunk into a numeric fingerprint called an embedding and store them.
2. **Answering (done for every question):** turn the question into an embedding, find the chunks whose fingerprints are closest, paste those chunks into the prompt and ask the model to answer using only them.

The original idea was described in a research paper by [Lewis and colleagues](https://arxiv.org/abs/2005.11401) and has since become a standard way to connect models with private or fast-changing information, without retraining them. If you are unsure whether RAG is even the right tool, our [prompt writing guide](@guide:prompts) shows how far good instructions alone can go.

## Step 1: Choose a small, clean set of documents

Start with something you know well, such as a staff handbook, a product FAQ or your own study notes. Ten to thirty pages is plenty for a first try. Quality matters more than quantity:

- Remove duplicates and outdated versions.
- Convert scans and images to real text; a model cannot read a picture of a page unless you use an OCR step.
- Keep headings, because they carry meaning.
- Note the document name, section and date for each file, so you can cite them later.

Also think about confidentiality. If the handbook contains personal data or secrets, decide where it may be processed. Our guide to [using AI safely](@guide:safety) is a good reminder before you upload anything.

## Step 2: Split the text into chunks

A model cannot search a whole book at once, so you cut the text into pieces. This is called chunking, and it is the step beginners underestimate most.

- **Too big:** a chunk contains many topics, so the match is blurry and you waste space in the model's [context window](@guide:context).
- **Too small:** a chunk loses meaning. A sentence such as "It is 14 days" is useless without knowing what "it" is.

Practical guidance that works for a first version:

- Split along natural boundaries such as headings and paragraphs, not at random character counts.
- Aim for chunks of a size that holds one complete idea, often a paragraph or a few, and experiment from there; there is no universal best number.
- Allow a small overlap between neighbouring chunks so ideas that cross a boundary are not cut in half.
- Store metadata with each chunk: file, heading, page and date.

Anthropic describes a related problem and a remedy in its post on [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval): a chunk can lose the context of the document it came from, so you can add a short explanation of where the chunk fits before indexing it. The post reports that adding context and combining keyword and embedding search reduced failed retrievals in Anthropic's own tests (for example from 5.7% to 2.9% for the top 20 chunks, and lower with reranking). Treat those numbers as the company's results on its own data, and measure on your documents.

## Step 3: Turn chunks into embeddings

An embedding is a list of numbers that represents the meaning of a text so that similar meanings sit close together. You send each chunk to an embedding model, which returns a vector, and you store it with the chunk text and metadata. [OpenAI's embeddings guide](https://developers.openai.com/api/docs/guides/embeddings) is one readable explanation; other providers offer similar models, and many open-source ones can run on your own machine.

Two practical rules:

- **Use the same embedding model for the chunks and for the questions.** Mixing models breaks the comparison.
- **Keep track of the model name,** because if you change it later you must re-embed everything.

Embedding usage is usually billed by tokens, which is one reason to understand them; see our guide to [tokens](@guide:tokens) and check each provider's current pricing page.

## Step 4: Store and search

Where do the vectors go? For a small project, anything works: a simple file, a lightweight local database or a spreadsheet-sized list in memory. Larger systems use a vector database. The search itself is simple: embed the question, compare it with every stored vector and return the top few chunks, often three to five to start.

Many teams improve results by combining meaning-based search with keyword search, because exact terms such as product codes or policy numbers are matched better by keywords. Another common upgrade is a reranking step that re-orders the retrieved chunks. Add these only after your basic version works and you can measure the difference.

## Step 5: Write the answering prompt

This is where your prompt skills matter, and our [prompt writing guide](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide) help. A reliable pattern:

> You are an assistant for our staff handbook. Answer the question using only the excerpts below. If the answer is not in the excerpts, say "I could not find this in the handbook." After each claim, cite the source in brackets with file and section.
>
> Excerpts:
> [chunk 1 with source]
> [chunk 2 with source]
>
> Question: ...

The three important parts are the boundary ("only the excerpts"), the permission to say "I don't know" and the demand for citations. Without them, a model will often fall back on its own memory and fill gaps with plausible guesses.

## Step 6: Test like a sceptic

Before anyone relies on the assistant, build a small test set of 15 to 30 real questions with known answers from the handbook. Include some that are not covered at all. Then check:

- **Retrieval:** did the right chunk appear in the top results? If not, fix chunking, metadata or search before touching the prompt.
- **Faithfulness:** does the answer say only what the excerpts say?
- **Refusals:** does it say "I could not find this" when it should?
- **Citations:** do they point to the real source section?
- **Freshness:** when a policy changes, how do you update the index?

Remember that RAG reduces made-up answers; it does not eliminate them. See our guide on [AI hallucinations](@guide:hallucination) for more checks.

## No-code and low-code routes

You do not have to write code to try the idea.

| Route | Good for | Limit |
| --- | --- | --- |
| Upload documents to a source-grounded assistant such as NotebookLM or to a chat product's file feature | Quick personal experiments | Less control over chunking and retrieval |
| A no-code automation tool plus an AI step and a knowledge store | Small team assistants | Costs and limits vary, so check pricing |
| A short script with an embedding model and a vector store | Learning and full control | Needs programming skills |

If you want your assistant to fetch data from tools instead of a static folder, our [MCP server tutorial](@guide:mcp-server-tutorial) shows another way to connect AI to live information. For a first no-code build, our overview of [best free AI tools](@guide:best-free-ai-tools) lists places to start.

## Common mistakes

- Indexing messy documents and expecting clean answers.
- Using huge chunks, which leads to vague retrieval.
- Forgetting to tell the model what to do when nothing relevant is found.
- Never testing with questions that have no answer.
- Treating the assistant as an authority on legal or HR matters rather than a search helper that points to the source.

## Go deeper: test retrieval before you touch the prompt

Most RAG failures are retrieval failures. This standard-library Python script chunks a handbook by headings, searches it and measures recall@k on questions you wrote. Its `embed` function is a toy bag-of-words stand-in so it runs offline; replace it with a real embedding model call, and keep the rest.

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    """Split on markdown headings, then into overlapping word windows."""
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

Build `chunks`, then `vectors = embed([c["text"] for c in chunks])`, then call `recall_at_k` with 15 to 30 real questions. If it is below roughly 0.8 on questions that are answerable (your own threshold), fix chunking or search first.

**Decision table**

| Symptom | Likely cause | Try |
| --- | --- | --- |
| Right document, wrong paragraph | Chunks too large | Smaller chunks along headings |
| Answer cut off mid-idea | Chunks too small, no overlap | More overlap, keep heading in chunk |
| Misses codes and exact terms | Embeddings blur them | Add keyword search (hybrid) |
| Right chunk ranked 6th | Weak ranking | Reranking, or raise k |

**Security and operations:** treat retrieved text as untrusted, because a document can contain instructions aimed at the model (prompt injection). Enforce access control at retrieval time, so people only get chunks they may read. Store the embedding model name and re-embed after any change. Log which chunks were used for each answer.

**Cost as a calculation:** embedding cost is roughly (total tokens in all chunks) x (provider's price per token), once, plus re-embedding on change. Count tokens with a tokenizer and check the current price; answering cost scales with k x chunk size per question.

**When this advice does NOT apply.** If your whole handbook fits comfortably in the model's context window and rarely changes, pasting it in may beat building a pipeline. If you need exact, structured answers, such as totals, a database query is the better tool.

## Start with a checklist

Before you build, run through our free [RAG starter checklist](@res:rag). It turns the steps above into a one-page plan covering documents, chunking, testing and safety, so that you catch problems on paper instead of in front of your colleagues.

## Key takeaways

- RAG finds relevant pieces of your documents first, then asks the model to answer from them.
- The pipeline is: clean documents, chunks, embeddings, search, prompt with citations, test.
- Chunking quality often decides the result; split by meaning, keep metadata and add a little overlap.
- Instruct the model to answer only from excerpts and to say when it cannot find something.
- Test with real and unanswerable questions; RAG lowers hallucinations but does not remove them.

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
