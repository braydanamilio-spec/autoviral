---
id: hallucination
title: AI Hallucinations: 7 Mistakes People Make and the Fixes
description: What AI hallucinations are, why they happen, where the risk is highest and the habits that help you catch and reduce made-up answers.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: A stakes-based decision table, a quote-verification snippet and a 10-question probe set that turn hallucination advice into a routine you can run today.
verified: 2026-12-02
format: mistakes
opening: generic-you-situation
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai and Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (Anthropic docs)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

You ask an AI assistant for a source and it gives you a neat citation, with authors, a journal and a year. You search for it and the paper does not exist. That is a **hallucination**: output that sounds fluent and confident but is false, unsupported or invented. Researchers have studied it for years, for example in the [survey of hallucination in natural language generation](https://arxiv.org/abs/2202.03629). The model has no intention to deceive; it produced text that looked right.

Hallucinations follow patterns, and so do the errors people make when dealing with them. Below are seven mistakes people make again and again. Each one says what happens, why it happens, and the fix.

## Mistakes about what looks right (1-3)

### Mistake 1: Treating fluent as true

**What happens:** a smooth, confident paragraph gets copied into a report without a check.

**Why:** a language model is trained to predict plausible next text. Its core job is producing **plausible** text, not checking **true** text, and it uses the same confident tone for facts it knows well and facts it half-remembers. Knowledge is also compressed rather than stored as a neat database, so rare details may be blurry or missing, and there is a knowledge cutoff.

**Fix:** treat every output as a draft to verify. Start with the claims that are easiest to fake: names, numbers, dates, quotes and links.

### Mistake 2: Trusting citations because they look like citations

**What happens:** you keep a reference because it has a plausible author, journal and DOI-style format.

**Why:** the *format* of a citation is easy to imitate without any real paper behind it. When the model lacks the information, gaps get filled with something that fits the pattern of an answer.

**Fix:** search the title and author in a library, database or the publisher's site. If you cannot find it, assume it is not real. Open every link and read the passage that is supposed to support the claim.

### Mistake 3: Asking leading questions

**What happens:** you ask "What did the 2019 report by X say about Y?" and get a detailed summary of a report that never existed.

**Why:** the question presupposes the report, so the model builds on the premise instead of challenging it.

**Fix:** ask neutrally ("Is there a 2019 report by X about Y?") and permit a refusal: "If you are not sure, say so. Do not invent sources."

## Mistakes about follow-ups and sources (4-5)

### Mistake 4: Relying on "Are you sure?"

**What happens:** you push back, the model apologizes and changes a correct answer, or defends a wrong one.

**Why:** a second answer is another generation of plausible text, not an audit of the first.

**Fix:** ask for the basis instead: "Quote the sentence in the text that supports this." Or re-ask in a different way. If the answer changes between attempts, treat it as uncertain. Better still, check against an independent source.

### Mistake 5: Not giving the model the source text

**What happens:** you ask about a document from memory and get a confident summary that says something the document does not say.

**Why:** with no material to stand on, the model falls back on general patterns.

**Fix:** supply the text and tell the model to answer only from it:

```
Answer using only the text between the <document> tags.
If the answer is not in the text, say "Not found in the document."
Quote the sentence you used.

<document>
...paste text here...
</document>
```

When the source is too big to paste, [retrieval-augmented generation](@guide:rag) fetches relevant passages automatically. For long pastes, remember the [context window](@guide:context) limit and that long inputs may be used unevenly. A vague request invites filler too, so narrow the task as covered in [writing better prompts](@guide:prompts).

## Mistakes about how much to check (6-7)

### Mistake 6: Believing web search makes it safe

**What happens:** the assistant shows sources, so you stop checking.

**Why:** a search-enabled assistant can misread a page, over-summarize it or cite a source that does not support the claim.

**Fix:** open the sources and read the relevant part. Prefer answers that show their sources, and match your effort to the stakes:

| Situation | Minimum routine | Trade-off |
| --- | --- | --- |
| Brainstorm, rewrite your own text | Skim | Fast, low protection |
| Facts for an internal note | Open every source, spot-check numbers | Minutes per page |
| Answers about a long document | Quote-first prompt plus a string check (below) | Longer prompts, more [tokens](@guide:tokens) |
| Published, legal, medical, financial | Primary source plus a qualified human | Slowest, the only safe option |

### Mistake 7: Checking only the first claim

**What happens:** the opening sentence checks out, so the next ten go through unchecked.

**Why:** in long, multi-step answers, small early mistakes carry through, and numbers, statistics and obscure details are exactly where plausible-but-wrong values hide.

**Fix:** use a simple pass. Highlight every checkable claim, mark each as **checked**, **unchecked** or **removed**, verify against a primary source, replace what you cannot verify with a hedge or delete it, and keep a note of the sources.

## Go deeper: the floor is not zero

A theoretical result by [Kalai and Vempala](https://arxiv.org/abs/2311.14648) argues that a statistically calibrated language model must hallucinate on "arbitrary" facts that cannot be derived from its training data, at roughly the rate those facts appear only once in training. In plain words: **one-off facts (a small company's founding date, a minor paper's page number) are where guessing is built in.** Treat this as a reason for caution, not as a measurement of any product.

Anthropic's own [hallucination guidance](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) lists the same core moves: permit "I don't know", extract word-for-word quotes first, and make each claim cite a quote. It states these reduce hallucinations but do not eliminate them. The [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) treats misinformation as a risk category in its own right, and for safe habits beyond facts see [using AI safely](@guide:safety).

### Verify the quotes, not the vibes

A model can invent a "quote". This small script (plain Python, no libraries) flags any quote that is not in your text:

```python
# Placeholders: replace document.txt and the quotes list.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # ignore spacing and case

quotes = [
    "paste quote 1 from the AI answer",
    "paste quote 2 from the AI answer",
]
for q in quotes:
    status = "FOUND" if norm(q) in norm(document) else "NOT FOUND - treat as invented"
    print(f"{status}: {q[:60]}")
```

### A 10-question probe set for your own domain

Write ten questions whose answers you already know: four common facts, three obscure ones, two with a false premise (a report that does not exist) and one asking for a citation. Run them in the assistant you use, record right, wrong and "admitted not knowing", and repeat after a model change. This is your own measurement, so you need no one else's score.

**When this advice does NOT apply:** for creative writing, fiction or brainstorming, "invented" content is the point and verification is pointless. For tasks with a deterministic checker (code with tests, math you can recompute), run the checker instead of a manual routine.

Want a printable version? Download the free [AI fact-check checklist](@res:hallucination) below.

## Key takeaways

- A hallucination is fluent, confident output that is false or unsupported.
- Models predict plausible text, so they can fill gaps with invented details.
- Risk rises for obscure facts, numbers, citations and recent events.
- Check specifics, open sources and cross-check important claims.
- Reduce risk by supplying source text, allowing "I don't know," narrowing tasks and verifying in proportion to the stakes.

**Sources (checked 2026-12-02)**

- [Survey of Hallucination in Natural Language Generation, Ji et al.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai and Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, Anthropic docs](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## FAQ

### Do hallucinations mean the AI is lying?

No. Lying requires intent. The model produces text that fits patterns, and sometimes that text is wrong. The effect on you is similar, though, so verification still matters.

### Will newer models stop hallucinating completely?

Providers work to reduce hallucinations, but it is unwise to assume they are gone. Treat any model as capable of errors and check its current documentation for known limitations.

### Does asking "Are you sure?" fix a wrong answer?

Not reliably. The model may change a correct answer or defend a wrong one. Better to ask it to cite the passage in your source text, or to check the claim with an independent source.

### Is using web search enough to avoid hallucinations?

It helps, but it is not a guarantee. The assistant can misread a page or cite a source that does not support the claim. Open the sources and read the relevant part.

### Can I trust AI for summaries of my own documents?

Summaries of text you supply are generally lower risk than answering from memory, but errors still happen, such as missing nuance or adding details. Spot-check key points against the original.
