---
id: rag
title: Build a Tiny RAG on Your Own Docs and Test It
description: Build a tiny RAG in about 25 lines of Python, run a 17-question test set and see where retrieval fails: 11 of 12 literal questions hit, 0 of 5 paraphrases.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: rag | retrieval | test set | chunking | embeddings | evaluation
value: A runnable 25-line retriever, a 17-question test set with our real results, and a way to tell retrieval failures from generation failures.
image: /img/resources/rag-starter-checklist.svg
image_alt: Flow from documents to chunks to index to top results, with test scores of 11 of 12 for literal questions and 0 of 5 for paraphrased ones.
---

We built a small RAG over three short documents and asked it 17 questions. On 12 questions that reused the documents' own words, the right chunk came first 11 times. On 5 questions that said the same thing in different words, it came first **0 times**. That gap is the real lesson of RAG: the pipeline is easy, and the test set is what tells you if it works.

![Tiny RAG pipeline and our test results|Documents, chunks, index, top results, and the 17-question score](/img/resources/rag-starter-checklist.svg)

This is a mini-project. You will build the retriever, write a test set, read the results and decide what to change. If you want the concept first, read [RAG for beginners](@guide:rag). If you want a full tutorial with a handbook, see [the step-by-step RAG tutorial](@guide:rag-hands-on-tutorial).

## Why start with a tiny version

RAG means: before the model answers, your code looks up the most relevant text and puts it in the prompt. Most failures happen in that lookup, not in the model. A tiny version lets you watch the lookup fail, on data small enough to read yourself.

**Our doc set.** The three original checklists of this resource family (RAG, context window, prompt caching), as they were before this rewrite. After splitting at `##` headings and dropping sections under 8 words we had **16 chunks** and about 450 content words. It is small, but it is real text with real overlap between topics (all three mention "prompt", "question" and "answer"), which is what makes retrieval hard.

## Step 1: Decide if you need RAG at all

- **The material is too large to paste into every prompt.** Why: pasting is simpler and often better. Verify: count tokens (about 100 tokens per 75 English words, per [OpenAI's help article](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). If everything fits your model's window with room for the answer, paste it and stop. See [prompting vs RAG vs fine-tuning](@guide:choose-approach).
- **One small, real use case.** Why: "chat with all our documents" cannot be tested. Verify: you can write 20 questions for it.
- **Who may see which documents.** Why: retrieval ignores permissions unless you add them. Verify: pick two users with different rights and check that a chunk from a restricted file never reaches the other user's prompt.

## Step 2: Prepare and split

Clean first: remove menus, duplicates and old versions. Then split along headings and paragraphs, with a little overlap if sections are long. Every chunk keeps its file name and heading, so an answer can cite it. Our script does this in a few lines.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

We ran this on 2026-12-02 with Python 3. It scores chunks by shared words weighted by rarity (a TF-IDF style score). It uses **no embeddings**, so it is a keyword retriever. That is deliberate: it is the baseline an embedding model has to beat.

## Step 3: Embed and store (the real version)

In a production RAG you replace `score` with this: embed every chunk once with one embedding model, store the vectors in an index, embed each question with **the same model** and take the nearest chunks. Mixing two models gives meaningless distances. Verify: store the model name next to the index and refuse to query with a different one.

## Step 4: Answer from the passages

Send the top 3 to 5 chunks to the model with strict instructions. Use hybrid search (keywords plus vectors) if exact terms such as product codes matter. The prompt:

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

Verify: ask one question whose answer is not in your documents. The right reply is "I could not find it". If the model answers anyway, tighten the prompt before touching anything else.

## Step 5: The test set and our results

Write 20 questions with a known answer and a known source. We wrote 17: 12 that reuse the documents' words and 5 paraphrases. For each, we recorded the rank of the correct chunk.

| Question set | Questions | Right chunk ranked 1st | Right chunk in top 3 |
| --- | --- | --- | --- |
| Literal (reuses document words) | 12 | 11 | 12 |
| Paraphrased (same meaning, other words) | 5 | 0 | 1 |

Four of the paraphrases and where they landed:

| Question | Correct chunk | Rank we got (of 16) |
| --- | --- | --- |
| Which things get billed against my token budget? | What fills the window | 6 |
| My bill did not drop after the change, what now? | Verify (caching) | 12 |
| How do I stop the bot from making things up? | Prompt for the generation step | 16 |
| Is it safe to ship this to customers? | Launch | 15 |

Rank 16 of 16: the correct chunk came last. These are **retrieval problems**: the right passage never reached the model, so no prompt change can fix them. Mark every miss as retrieval (wrong chunks) or generation (right chunks, bad answer). The fix depends on which.

**Caveat.** We wrote the 12 literal questions after reading the chunks, so that score is optimistic. Real users sound more like the paraphrases.

## Step 6: Change one thing at a time

Next experiments, in this order, each rerun on the same 17 questions:

1. Swap the keyword score for embeddings. Paraphrases should improve.
2. Add hybrid search, so exact terms still match.
3. Try chunk sizes. Too small loses context; too large dilutes the match.
4. Add a re-ranker over the top 10 to pick the best 3.
5. Only then edit the prompt.

If a change helps one set and hurts another, keep the old setting. Change two things at once and you will not know which one worked.

## Before you launch

Show sources to users, give them a way to report a bad answer, remove or label old document versions, and check the privacy policy of every provider involved. The printable list below has the full set.

## Common mistakes

- Testing with questions copied from the documents, then trusting the score.
- Changing chunking and prompt in the same run.
- Leaving old document versions in the index.
- Hiding sources: without a citation nobody can check an answer.
- Skipping the "not found" test, so the bot invents answers.

## Go deeper

**Metrics.** The numbers above are hit rate at k (is the right chunk in the top k). For several relevant chunks per question, add recall at k and a rank-aware score. Keep them apart from answer quality, which needs human or rubric grading.

**Contextual retrieval.** Anthropic's [contextual retrieval post](https://www.anthropic.com/news/contextual-retrieval) describes adding short chunk-specific context before embedding to reduce lost-context misses. Test it on your own set; do not assume gains transfer.

**Security.** Retrieved text is untrusted input. A document can contain instructions aimed at the model, and chunks from restricted files must be filtered before they reach the prompt.

**When our advice does not apply.** If your data fits in the window, if you need exact database answers (use SQL), or if you need a new skill rather than new facts, RAG is probably the wrong tool.

## FAQ

### How many test questions do I need?

Start with 20: enough to see a pattern, few enough to grade by hand. Add every real user failure to the set later.

### Is a keyword retriever "real" RAG?

The retrieval step can be keyword, vector or hybrid. Our keyword version is a baseline to beat, not a recommendation.

### Why did retrieval fail when the answer was in the documents?

The question and the passage share meaning but not words. Embeddings, hybrid search and better chunk titles usually help. Measure rather than guess.

### Do I need a vector database?

For a few hundred chunks, a file and an in-memory index are fine. Move to a vector store when size or speed forces you.

### Can RAG stop hallucinations completely?

No. It lowers them by giving the model sources, but the model can still misread passages. Citations let readers check. See [AI hallucinations explained](@guide:hallucination).

## Sources

Last verified: 2026-12-02.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OpenAI API docs: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Our test numbers come from our own run of the script above on 2026-12-02. They apply to that tiny doc set only.

## Related

- [RAG for beginners: skeptic's questions answered](@guide:rag)
- [RAG tutorial step by step](@guide:rag-hands-on-tutorial)
- [Prompting vs RAG vs fine-tuning](@guide:choose-approach)
- [Context window explained](@guide:context)
- [Context window troubleshooting](@res:context)

## Printable checklist {#print}

### Decide

- [ ] The material is too large to paste into every prompt.
- [ ] I picked one small, real use case (for example an FAQ or a manual).
- [ ] I know who may see which documents (access rules).

### Prepare the knowledge

- [ ] Documents collected and cleaned (menus, duplicates removed).
- [ ] Split into chunks along headings and paragraphs, with a little overlap.
- [ ] Each chunk keeps its title and source so it can be cited.
- [ ] Embeddings created with one embedding model, used for both chunks and questions.
- [ ] Chunks and embeddings stored in an index (vector store or database with vector search).

### Answer

- [ ] The question is embedded with the same model.
- [ ] Top 3 to 5 chunks retrieved (try hybrid search for exact terms).
- [ ] The prompt says: answer only from the passages, cite [n], say if not found.

### Test

- [ ] 20 test questions with known answers and source pages.
- [ ] Each result marked correct, partly correct or wrong.
- [ ] For each failure I noted: retrieval problem or generation problem.
- [ ] I change one thing at a time: chunk size, hybrid search, re-ranking, prompt.

### Launch

- [ ] Sources are visible to users.
- [ ] There is a way to report a bad answer.
- [ ] Old document versions are removed or labeled.
- [ ] Privacy policies of all providers involved are checked.
