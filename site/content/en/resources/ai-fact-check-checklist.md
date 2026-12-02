---
id: hallucination
title: AI Fact-Check Checklist: How to Verify an AI Answer
description: How to fact-check an AI answer in 20 minutes: a worked case with six claims, the eight claim types to always verify, and a printable checklist.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: ai hallucinations | fact-checking | verifying ai answers | citations | prompting for accuracy
value: A worked case showing exactly how six claims in one AI answer were checked, fixed or cut, plus the claim types that deserve a check every time.
image: /img/resources/ai-fact-check-checklist.svg
image_alt: Table of six claims from one AI answer, each with the check done and the result: two kept, two fixed, two removed.
---

An AI answer with six facts in it will often have two that are wrong or unfindable. That is not a promise about any one model. It is a reason to check before you publish. Below is a worked case, then the checklist behind it.

![Six claims from one AI answer and what the check found|Illustrative scenario: made-up numbers, real method.](/img/resources/ai-fact-check-checklist.svg)

## The case: a pitch with six "facts"

**Clearly labelled: this is an illustrative scenario, not a real event. The company, names and numbers are invented to show the method.**

Mai runs a small shop that sells e-bikes. She has a bank meeting on Friday. On Wednesday evening she asks an AI assistant: "Give me a short market overview of e-bikes, with statistics, one academic source and one expert quote."

The answer comes back in seconds. It looks polished. It has six checkable claims:

1. The e-bike market grew 38% in 2023.
2. A 2022 paper by "Chen and Ruiz" shows e-bikes cut commuter car trips.
3. A quote from the CEO of a well-known brand: "Riders want range above everything."
4. A link to an industry report.
5. The leading brand was founded in 2015.
6. A typical battery lasts 80 km.

Mai does not trust the tone. She does what the checklist says: highlight every claim that can be checked, then open each source.

### What she found (about 20 minutes)

| # | Claim | What she did | Result |
| --- | --- | --- | --- |
| 1 | 38% growth | Searched the original market report | The report says 12%. **Fixed.** |
| 2 | Chen and Ruiz, 2022 | Searched title and authors in a paper database | No such paper. **Removed.** |
| 3 | CEO quote | Searched the interview transcript | Not there. **Removed.** |
| 4 | Industry report link | Opened it, read the matching page | Works, says what the answer says. **Kept.** |
| 5 | Founded in 2015 | Checked the brand's official site | Correct. **Kept.** |
| 6 | 80 km battery | Read the manufacturer's spec sheet | 60 km for that model. **Fixed.** |

Two kept, two fixed, two removed. Notice the pattern. The answer was right where it was *general* (a founding year, an easy link). It was wrong where it was *precise and hard to look up*: a percentage, a paper, a quote.

Mai sent a cleaner brief with three solid facts and a note on where each came from. The bank asked about the 12%. She had the report open.

## Why this keeps happening

A language model writes the most likely next words. It does not look facts up unless you give it a search tool or your own text. When it does not know, a fluent guess is as easy to produce as a true statement. So a wrong answer sounds exactly like a right one. That is why we say: fluent does not mean true.

## Step 1: before you ask

These four habits remove many errors before they exist.

- **Paste the source text** when the answer must come from a document. The model then summarizes your text instead of its memory. Verify: ask "Which sentence supports this?" and find it.
- **Say "If you are not sure, say so."** It gives the model a safe exit. Verify: try it on a question you know has no answer; a good reply admits it.
- **Ask it not to invent sources, links or quotes.** It will not stop all of it, but the number of fake items drops. Verify: check that every link opens.
- **Keep the task narrow.** "Summarize this page in five bullets" is safer than "tell me everything about e-bikes." Verify: count how many claims you must now check; fewer is better.

## Step 2: the eight claim types to always check

| Claim type | Why it fails | How to verify |
| --- | --- | --- |
| Names, titles, job roles | People change roles; names get mixed | Official website or trusted directory |
| Numbers and statistics | Plausible digits are easy to produce | Original report or dataset |
| Dates and recent events | Training data has a cut-off | Reliable news or official announcement |
| Citations and papers | Titles can be stitched from real words | Search title and author in a library or database |
| Links | Addresses can look right and lead nowhere | Open them and read the relevant part |
| Quotes | The model paraphrases, then adds quote marks | Find the original text |
| Code, commands, settings | Options change by version | Official documentation and a test run |
| Legal, medical, financial points | Rules depend on place and person | Qualified professional or official source |

## Step 3: after the answer

Work through this order. It is the same one Mai used.

1. **Highlight every claim that can be checked.** If you cannot say what would prove it wrong, it is an opinion, not a fact.
2. **Open each source and confirm it says what the answer claims.** A real source can still be quoted wrongly.
3. **Cross-check important points with a second, independent source.** Two pages that copy each other are one source.
4. **For document answers, ask "Which part of my text supports this?"** Then find that part yourself.
5. **Re-ask the question in a different way and compare.** If the answers disagree, treat both as unverified.
6. **Remove or soften anything you could not verify.** "Reports suggest" is honest only if a report exists.
7. **Note the sources you used.** Next week you will not remember.
8. **Ask a qualified person to review high-stakes content.** Health, law, money and safety belong here.

## Common mistakes

- **Checking only the claim that looks odd.** Hallucinations often look ordinary.
- **Asking the same model "are you sure?"** It may agree or flip without any new evidence. Use an outside source.
- **Trusting a source because it exists.** Read the page; many wrong claims cite real documents.
- **Skipping the check because the tool has web search.** Search helps, but the summary of what it found can still be wrong.

## Go deeper

Researchers describe two broad kinds of hallucination: output that contradicts the provided source, and output that cannot be supported by any source. Your first fix differs. For the first kind, tighten the context and instructions. For the second, add retrieval or verification. A survey of the field gives the taxonomy, and OpenAI has published an analysis arguing that training and evaluation reward guessing over admitting uncertainty, which helps explain why models guess confidently.

Retrieval-augmented generation (see [RAG for beginners](@guide:rag)) reduces unsupported answers but does not remove them: the model can ignore, misread or over-trust retrieved text. In your own pipeline, log each claim with its source and test a fixed question set after every change.

**Where this advice does not apply.** For brainstorming, naming or first drafts, a full fact-check wastes time. Match the effort to the stakes. A wrong joke is cheap; a wrong dose is not.

## FAQ

### Can I make an AI stop hallucinating?

No. You can reduce it with source text, narrow tasks and permission to say "I don't know," but you cannot remove it. Plan to verify anything that matters.

### Do citations from an AI with web search count as verified?

No. Open the link and read the matching passage. The citation shows where the tool looked, not that the summary is right.

### How long should checking take?

Scale it to the stakes. In the case above, six claims took about 20 minutes. A casual draft may need two minutes of skimming.

## Sources

Last verified: 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Related

- [AI hallucinations explained](@guide:hallucination)
- [Using AI safely](@guide:safety)
- [RAG for beginners](@guide:rag)
- [Safe AI use checklist](@res:safety)
- [Write better prompts](@guide:prompts)

## Printable checklist {#print}

### Before you ask

- [ ] I pasted the source text when the answer must come from a document.
- [ ] I told the model: "If you are not sure, say so."
- [ ] I asked it not to invent sources, links or quotes.
- [ ] I kept the task narrow and specific.

### High-risk claims: always check

| Claim type | How to verify |
| --- | --- |
| Names, titles, job roles | Official website or trusted directory |
| Numbers and statistics | Original report or dataset |
| Dates and recent events | Reliable news or official announcement |
| Citations and papers | Search the title and author in a library or database |
| Links | Open them and read the relevant part |
| Quotes | Find the original text |
| Code, commands, settings | Official documentation and a test run |
| Legal, medical, financial points | Qualified professional or official source |

### After the answer

- [ ] I highlighted every claim that can be checked.
- [ ] I opened each source and confirmed it says what the answer claims.
- [ ] I cross-checked important points with a second, independent source.
- [ ] I asked "Which part of my text supports this?" for document-based answers.
- [ ] I re-asked the question differently and compared the answers.
- [ ] I removed or softened anything I could not verify.
- [ ] I noted the sources I used.
- [ ] I asked a qualified person to review high-stakes content.

### Red flags

- Very precise details on an obscure topic
- Sources you cannot find
- Answers that change when you ask again
- Confident tone with no stated basis

### Remember

AI output is a draft. Fluent does not mean true.
