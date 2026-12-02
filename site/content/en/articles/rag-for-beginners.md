---
id: rag
title: RAG for Beginners: Give AI Your Own Documents
description: Retrieval-augmented generation explained simply: how RAG works, when to use it instead of fine-tuning, and how to build a first version.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, agents
---

AI assistants know a lot, but they do not know **your** documents: your company handbook, your product manuals, your notes. They also stop learning at a training cutoff date. **Retrieval-augmented generation**, almost always shortened to **RAG**, is the most common way to bridge that gap. This guide explains how RAG works, what its parts are, where it goes wrong, and how to build a small first version.

## The idea in one sentence

RAG means: **before the model answers, look up relevant information from a trusted source and put it into the prompt**, so the model answers using that material instead of relying on memory alone.

It is like an open-book exam. The student (the model) is still the one writing the answer, but they are allowed to check the textbook first, and you can see which pages they used.

## Why not just paste everything into the prompt?

If your material is short, you can, and you should. For a 3-page policy, pasting it is simpler than building anything. The problem appears when the material is large. Every model has a limited [context window](/guides/context-window-explained/), and even when a big collection fits, sending all of it with every question is slow and expensive, and can bury the relevant part. RAG solves this by sending only the **few most relevant pieces** for each question.

## How RAG works: the pipeline

A typical RAG system has two phases.

### Phase 1: Prepare the knowledge (done ahead of time)

1. **Collect** your documents: PDFs, web pages, wiki pages, support tickets, notes.
2. **Clean** them: remove menus, duplicates and obvious noise.
3. **Split into chunks**: break each document into passages, for example a few hundred words each, often with a little overlap so ideas are not cut in half. Splitting along natural boundaries such as headings and paragraphs usually works better than cutting at a fixed length.
4. **Create embeddings**: an embedding model turns each chunk into a list of numbers that captures its meaning. Chunks about similar topics end up with similar numbers.
5. **Store** the embeddings and the original text in a **vector database** or a search index. Many general-purpose databases now support vector search as well.

### Phase 2: Answer a question (every time someone asks)

1. **Embed the question** with the same embedding model.
2. **Retrieve** the chunks whose embeddings are closest to the question. This is called similarity search.
3. **Build the prompt**: instructions, the retrieved chunks, and the question.
4. **Generate** the answer, ideally with references to which chunks were used.

```
question -> embed -> search the index -> top chunks
                                         |
        prompt = instructions + chunks + question -> model -> answer + sources
```

## Embeddings in plain words

An embedding is a way to place text on a huge invisible map, so that texts with similar meanings sit close together. "How do I reset my password?" and "I forgot my login" sit near each other even though they share few words. That is why RAG can find relevant passages even when the wording differs, which keyword search alone often misses.

Many production systems combine both: keyword search for exact terms such as product codes, and embedding search for meaning. This is often called **hybrid search**.

## RAG versus fine-tuning

People often ask whether they should "train the model on our data". Fine-tuning and RAG solve different problems.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Best for | Facts, documents, frequently changing information | Style, format, specialized behavior |
| Updating knowledge | Replace or add documents | Retrain the model |
| Can show sources | Yes | Not naturally |
| Setup effort | Moderate | Higher |
| Risk of outdated answers | Low if the index is refreshed | Higher |

For "answer questions from our documents", RAG is usually the right first choice.

## Where RAG goes wrong

RAG is not automatic accuracy. Most failures come from a few causes:

- **Bad chunks.** If a chunk cuts a table in half or loses its heading, the model sees confusing text.
- **Wrong retrieval.** The right passage exists but is not in the top results. Fixes include better chunking, hybrid search, and re-ranking the results with another model.
- **Too much or too little context.** Retrieving ten loosely related chunks can distract the model. Retrieving one can miss the answer.
- **The model ignores the sources.** Tell it explicitly: answer only from the provided passages, and say "I don't know" if the answer is not there.
- **Stale or contradictory documents.** Old versions of a policy in the index lead to old answers. Keep the index current and label versions.
- **Sensitive data exposure.** If every user's questions search the same index, make sure access rules are respected, so people only retrieve what they are allowed to see.

## A simple instruction for the generation step

```
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].

Passages:
[1] ...
[2] ...

Question: ...
```

This single prompt prevents many hallucinations and makes answers easier to check.

## How to build your first RAG, step by step

1. **Pick a small, real use case**: for example, a 30-page FAQ or a folder of product manuals.
2. **Write 20 test questions** with the correct answers and the pages where they live. This is your evaluation set.
3. **Start with a simple setup**: split by headings, embed with a hosted embedding model, store in a lightweight vector store or even a local file for a prototype.
4. **Retrieve the top 3 to 5 chunks** and use the instruction above.
5. **Run your 20 questions** and mark each answer correct, partly correct or wrong. Note whether the failure was retrieval or generation.
6. **Improve one thing at a time**: chunk size, hybrid search, re-ranking, prompt wording.
7. **Show sources to users** and add a way to report bad answers.

Frameworks and managed services exist that automate much of this, and several AI products include built-in "chat with your files" features. Those are a good way to learn the concept before writing code.

## When you do not need RAG

- Your material fits comfortably in the prompt, possibly with [prompt caching](/guides/prompt-caching-explained/) to keep repeated reads cheap.
- The task needs reasoning or writing, not fact lookup.
- The knowledge is small and stable enough to include in the instructions.

## RAG and agents

An [AI agent](/guides/ai-agents-explained/) can use retrieval as one of its tools, deciding when to search, what to search for, and whether to search again if the first results are weak. Many modern systems are a blend of both ideas.

## Key takeaways

- RAG retrieves relevant text first, then asks the model to answer from it.
- The pipeline: chunk, embed, store, retrieve, generate with citations.
- It is better than fine-tuning for changing facts, and it can show sources.
- Quality depends mostly on chunking, retrieval and clear instructions.
- Test with a fixed question set before trusting it.

Use the free starter checklist below when you plan your first project.

## FAQ

### What does RAG stand for?

Retrieval-augmented generation: the model's generation is augmented with retrieved information.

### Does RAG stop hallucinations completely?

No. It reduces them by grounding answers in provided text, but models can still misread or over-generalize. Citations, strict instructions and evaluation help.

### Do I need a vector database?

For a small prototype, not necessarily. A simple file or in-memory index may be enough. For large or frequently updated collections, a vector database or a database with vector search is practical.

### How big should chunks be?

There is no universal number. Many projects start with a few hundred words and adjust after testing. Respect natural boundaries such as headings, and test several sizes against your question set.

### Is RAG private?

It depends on where your documents and embeddings are stored and which services process them. Read the data policies of every provider involved, and keep access controls in place.
