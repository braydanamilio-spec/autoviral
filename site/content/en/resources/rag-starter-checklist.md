---
id: rag
title: RAG Starter Checklist (printable)
description: A step-by-step checklist to plan, build and test your first retrieval-augmented generation project.
date: 2026-11-22
---

## Decide

- [ ] The material is too large to paste into every prompt.
- [ ] I picked one small, real use case (for example an FAQ or a manual).
- [ ] I know who may see which documents (access rules).

## Prepare the knowledge

- [ ] Documents collected and cleaned (menus, duplicates removed).
- [ ] Split into chunks along headings and paragraphs, with a little overlap.
- [ ] Each chunk keeps its title and source so it can be cited.
- [ ] Embeddings created with one embedding model, used for both chunks and questions.
- [ ] Chunks and embeddings stored in an index (vector store or database with vector search).

## Answer

- [ ] The question is embedded with the same model.
- [ ] Top 3 to 5 chunks retrieved (try hybrid search for exact terms).
- [ ] The prompt says: answer only from the passages, cite [n], say if not found.

## Test

- [ ] 20 test questions with known answers and source pages.
- [ ] Each result marked correct, partly correct or wrong.
- [ ] For each failure I noted: retrieval problem or generation problem.
- [ ] I change one thing at a time: chunk size, hybrid search, re-ranking, prompt.

## Launch

- [ ] Sources are visible to users.
- [ ] There is a way to report a bad answer.
- [ ] Old document versions are removed or labeled.
- [ ] Privacy policies of all providers involved are checked.

## Prompt for the generation step

```
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```
