---
id: embeddings
title: What Are Embeddings? A Tiny Similarity Search You Can Run
seo_title: What Are Embeddings? Runnable Similarity Search
description: Embeddings turn text into lists of numbers so software can compare meaning. See cosine similarity in plain Python, where it fails and how to test it.
order: 215
category: basics
tags: embeddings|semantic search|cosine similarity
tagkeys: embeddings|semantic-search|how-ai-works
flow: Text>Embedding model>Vector>Compare vectors>Ranked results
glance: Embedding=a list of numbers|Compare with=cosine similarity|Rule=same model for all vectors
anchors: what are embeddings|embeddings explained|cosine similarity example|semantic search for beginners
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Beginner
value: A runnable experiment contrasting meaning-style vectors with spelling-only vectors, showing why word overlap is not meaning, plus a method to test a real model.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

An **embedding** is a list of numbers that stands for a piece of text (or an image, or another item), produced by a model so that items with related meaning get lists that are close together. It is not a summary, and not the words themselves. You compare two lists with a little arithmetic, and the score tells you how related the model considers them. That is the engine behind search by meaning.

The contrast with ordinary search is the point. Keyword search asks "do these texts share words?". Embedding search asks "did the model place these texts near each other?". "I cannot log in" and "Reset your password" share no meaningful word, yet a person sees the link at once.

## A map, in plain words

Imagine pinning sentences on a map. Sentences about passwords cluster in one corner, sentences about refunds in another. An embedding is the coordinates of a pin. Real maps have two coordinates; embeddings have many more, often hundreds or thousands.

[Google's Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) describes an embedding as a vector in an embedding space, where the distance between two items can be read as their relative similarity. It also warns that single dimensions are rarely as understandable as labels such as "dessertness". So do not expect position 17 to mean "money".

Embedding models are relatives of [large language models](@guide:llm-explained), but the output differs. A chat model writes text. An embedding model returns numbers. Both read text as [tokens](@guide:tokens) first.

## What people use them for

[OpenAI's embeddings guide](https://developers.openai.com/api/docs/guides/embeddings) lists uses such as these:

| Use | Question it answers |
| --- | --- |
| Search | Which texts are most related to my query? |
| Clustering | Which messages form groups? |
| Recommendations | What else resembles this item? |
| Anomaly detection | Which item is unlike the rest? |
| Classification | Which label is this text closest to? |

All five are the same move: turn things into vectors, then compare distances.

## Cosine similarity, once

The common score is **cosine similarity**: how much two arrows point the same way. Multiply the matching positions, add them up, then divide by the two lengths. Same direction gives 1. Right angles give 0. Length is ignored, so `[1, 2]` and `[10, 20]` score 1.

A worked example with two positions: take `a = [3, 4]` and `b = [4, 3]`. The matching products are 12 and 12, total 24. Each arrow has length 5. So the score is 24 divided by 25, or 0.96.

OpenAI recommends cosine similarity for its embeddings and notes they are normalised to length 1, so a plain dot product gives the same value. [Claude's documentation](https://platform.claude.com/docs/en/build-with-claude/embeddings) says the same about Voyage AI's embeddings, and states that Anthropic does not offer its own embedding model.

## The experiment: meaning versus spelling

Here is a tiny search you can run with nothing but Python. It has two parts:

- **Meaning-style vectors** that I set by hand, with three labelled positions. No model made them. They show what a good embedding model aims to do.
- **Spelling-only vectors** computed from the text: counts of three-letter pieces. These are real calculations, and they know nothing about meaning.

Save it as `embed_demo.py` and run `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

It prints:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## What the result shows

The first block succeeds because I wrote the answer into the numbers. That is not evidence about any model. It shows only the mechanics: once related texts have nearby vectors, search is a sort by score.

The second block is the real lesson. Using spelling alone, all three queries pick the wrong sentence, with scores near zero. The pairs that belong together share very few three-letter pieces. Closing that gap is the job of a trained embedding model: it learns from large amounts of text which expressions go together, so you do not label positions yourself.

Note also that every search returns something. Even a score of 0.07 produces a "best match". A system that never says "nothing relevant" will confidently show nonsense. Set a minimum score, and choose it from your own test questions, because score ranges differ between models.

## Swap in a real model

Replace the hand-made vectors with a model call. Everything else (`cosine` and `search`) stays. You have two broad choices:

- **A hosted API.** You send text and receive vectors. Check the provider's data terms and current charges before sending anything private.
- **A local library** such as Sentence Transformers. Its [semantic search page](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) explains how to embed a collection and a query into the same space. The model files must be downloaded once, and quality varies.

For languages other than English, look for a multilingual model. The [pretrained models page](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) lists some that cover Vietnamese among many languages, and advises testing candidates on your own task rather than trusting a leaderboard.

One rule never bends: embed the documents and the query with the **same model**. Vectors from different models live on different maps. If you change model, re-embed everything.

Some models want to know whether a text is a query or a document. The [Sentence Transformers page](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) calls short-question-to-long-passage search "asymmetric" and offers separate query and document methods. Voyage's `input_type` parameter serves a similar purpose.

## Test before you trust

Write 20 real queries and mark which text should come first for each. Run the search and count how often the right text is first, and how often it is in the top three. Add a few queries that should match nothing. Then compare two models on the same list. This is the same habit as any [small evaluation](@guide:llm-eval).

Read the misses. Typical causes are very short texts, long texts mixing several topics, internal jargon and exact codes. For codes such as `ERR-4012`, add ordinary keyword search alongside.

## Where this fits with RAG

Retrieval-augmented generation uses embedding search to find passages and hands them to a chat model. This page stops at the search step. For the whole pipeline, read [RAG for beginners](@guide:rag) and then build the [hands-on RAG tutorial](@guide:rag-hands-on-tutorial). If you are unsure whether you need retrieval at all, compare it with other options in [prompting, RAG or fine-tuning](@guide:choose-approach). The [RAG starter checklist](@res:rag) helps plan a first project.

Many useful embedding projects need no chat model: grouping support tickets, spotting near-duplicate questions, or suggesting related articles. Each of those outputs a list you can inspect.

## Go deeper

**Normalise once.** Divide each vector by its length when you store it. Later, cosine similarity is just a dot product, which is cheaper.

**Dimensions cost memory.** A plain calculation: 100,000 vectors times 1,024 numbers times 4 bytes is about 410 megabytes, before any index. Shorter vectors save space; measure what accuracy you lose. If you shorten OpenAI vectors yourself, its guide says to normalise again.

**Search at scale.** Comparing the query with every vector is simple and exact. The Sentence Transformers page suggests this approach for collections up to about a million entries; beyond that, look at approximate nearest neighbour indexes, which trade a little accuracy for speed.

**Similar is not true.** "The shop is open on Sunday" and "The shop is closed on Sunday" are about the same thing and may score as close. Similarity is not agreement or fact checking.

**Stored vectors are data.** Treat them with the same care and access rules as the text they came from.

## Limits of this page

The hand-set vectors illustrate geometry only. I did not run a real embedding model here, so this page makes no claim about how any model scores your sentences. Run your own test list before relying on one.

## Key takeaways

- An embedding is a list of numbers placed so related items sit close.
- Cosine similarity compares direction, not length.
- Use one model for documents and queries.
- Every search returns a top result, so set and test a threshold.
- Similar does not mean correct.

## Frequently asked questions

### Is an embedding the same as a token?

No. A token is a piece of text the model reads. An embedding is a vector describing an item, which can be a whole sentence or document.

### Do I need a vector database?

Not for a small collection. A list in memory and the `search` function above are enough to learn and to test.

### Can I recover the text from an embedding?

An embedding is not designed to be decoded, but do not treat it as anonymous. Protect it like the source text.

### Why is my best match wrong?

Often the text chunk covers several topics, the model is weak for your language, or the query uses an exact code. Look at the misses and add keyword search where terms must match exactly.

Next: [how RAG uses this search](@guide:rag).
