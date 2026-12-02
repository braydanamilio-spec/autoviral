---
id: hallucination
title: AI Hallucinations Explained: Why Models Make Things Up
description: What AI hallucinations are, why they happen, where the risk is highest and the habits that help you catch and reduce made-up answers.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
---

You ask an AI assistant for a source and it gives you a neat citation, with authors, a journal and a year. You search for it and the paper does not exist. This is a **hallucination**: output that sounds fluent and confident but is false, unsupported or invented. It is one of the most important limits to understand if you use AI for anything that matters.

The good news is that hallucinations are not random magic. They follow patterns, and a few habits will catch most of them. This guide explains what is going on in plain terms and gives you a practical routine for detecting and reducing them.

## What is an AI hallucination?

A hallucination is an answer that is not grounded in reality or in the material you provided, yet is presented as if it were true. Common forms include:

- an invented fact, date or name
- a fake or wrong citation, link or quotation
- a made-up function, setting or command in software
- a confident summary of a document that says something the document does not say
- a claim about an event the model could not know about

Note that hallucinations are not lies in the human sense. The model has no intention to deceive. It simply produced text that looked right.

## Why hallucinations happen

At a conceptual level, a language model is trained to predict what text is likely to come next. Over huge amounts of text it learns patterns of language and a great deal of general knowledge. But its core job is producing **plausible** text, not checking **true** text.

Several consequences follow:

- **Fluency is not evidence.** A smooth sentence can be wrong. The model uses the same confident style for facts it knows well and facts it half-remembers.
- **Gaps get filled.** When the model lacks the information, it may still produce something that fits the pattern of an answer, such as a citation that looks like a citation.
- **Knowledge is compressed.** Training does not store a neat database of facts. Rare details may be blurry or missing.
- **Knowledge has a cutoff.** The model may not know about recent events unless it can search or you provide the information.
- **Questions can push toward answers.** If you ask "What did the 2019 report by X say about Y?" the model may assume the report exists and fill in details.

None of this means models are useless. It means you should treat output as a **draft to verify**, especially when stakes are high.

## Where the risk is higher

Hallucinations are not equally likely everywhere. Be extra careful with:

| Higher-risk area | Why |
| --- | --- |
| Obscure facts | Little training material, so the model guesses |
| Numbers, statistics and dates | Easy to produce plausible but wrong values |
| Citations, links and quotations | The format is easy to imitate without being real |
| Recent events | Knowledge may be out of date |
| Niche technical details | Exact names, parameters and versions are easy to blur |
| Legal, medical and financial specifics | Errors can cause real harm |
| Long, multi-step reasoning | Small early mistakes carry through |

Lower risk, though never zero, includes rewriting text you supplied, brainstorming, formatting, and explaining widely known concepts.

## How to detect hallucinations

Build these habits into your routine:

1. **Look for specifics.** Names, numbers, dates, quotes and links are the claims to check first.
2. **Verify citations yourself.** Search for the title and author in a library, database or the publisher's site. If you cannot find it, assume it is not real.
3. **Open links.** Check that the page exists and actually says what the answer claims.
4. **Cross-check with a second source.** Use a trusted reference, official documentation or an expert.
5. **Ask the model to show its basis.** "Which part of the text supports this?" can reveal an unsupported claim.
6. **Re-ask in a different way.** If the answer changes between attempts, treat it as uncertain.
7. **Beware of too-perfect answers.** A tidy response to a vague or obscure question deserves suspicion.

For a printable routine, use our free fact-check checklist at the end of this guide.

## How to reduce hallucinations

You cannot eliminate them, but you can lower the odds.

### Give the model the source text

The strongest technique is to supply the material and ask the model to answer **only from it**. For example:

```
Answer using only the text between the <document> tags.
If the answer is not in the text, say "Not found in the document."
Quote the sentence you used.

<document>
...paste text here...
</document>
```

When the source is too big to paste, a technique called **retrieval-augmented generation** fetches relevant passages automatically. Our guide to [RAG for beginners](/guides/rag-for-beginners/) explains it.

### Ask for uncertainty and permission to say "I don't know"

Models often try to be helpful by always answering. You can change this:

- "If you are not sure, say so and explain what is uncertain."
- "Separate what you are confident about from what you are guessing."
- "Do not invent sources. If you cannot name a real one, say so."

This does not make the model perfectly calibrated, but it reduces forced guessing.

### Make the task narrower

Vague prompts invite filler. Clear, specific requests help, as covered in our guide to [writing better prompts](/guides/write-better-prompts/). Break long jobs into steps and check each step.

### Use tools that look things up

Some assistants can search the web or open files. Those answers can be better grounded, but still check them: the model may misread or over-summarize a page. Prefer answers that show their sources, and open those sources.

### Verify in proportion to the stakes

A casual brainstorm needs little checking. A medical, legal, financial or published claim needs full verification, and often a qualified human.

## A quick verification workflow

1. Highlight every claim that can be checked: names, numbers, dates, quotes, links.
2. Mark each as **checked**, **unchecked** or **removed**.
3. Verify with a primary or authoritative source.
4. Replace anything you cannot verify with a hedge, or delete it.
5. Keep a note of the sources you used.

## Key takeaways

- A hallucination is fluent, confident output that is false or unsupported.
- Models predict plausible text, so they can fill gaps with invented details.
- Risk rises for obscure facts, numbers, citations and recent events.
- Check specifics, open sources and cross-check important claims.
- Reduce risk by supplying source text, allowing "I don't know," narrowing tasks and verifying in proportion to the stakes.

Want a printable version? Download the free AI fact-check checklist below.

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
