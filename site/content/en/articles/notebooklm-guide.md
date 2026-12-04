---
id: notebooklm-guide
title: NotebookLM Tutorial: Turn PDFs Into a Study Partner
description: A NotebookLM tutorial for beginners: add PDFs and notes as sources, ask cited questions, make study guides and check the answers yourself.
date: 2026-12-08
publish_at: 2026-12-08T14:00
order: 103
category: workflows
tags: NotebookLM|Research|Free tools
tagkeys: notebooklm|research|free-tools
flow: Gather sources>Upload to a notebook>Ask cited questions>Generate study aids>Verify the citations
glance: Best for=Questions about your own files|Key feature=Inline citations|Watch out=Check every citation
anchors: NotebookLM tutorial|NotebookLM|NotebookLM guide|source-grounded notebook|chat with your PDFs
sources: NotebookLM Help|https://support.google.com/notebooklm/answer/16164461;;Google: NotebookLM is now Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM now Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Beginner
value: A claim-ledger template and citation-drift failure list that make source-grounded answers verifiable instead of merely cited.
format: story-case
opening: definition-contrast
verified: 2026-12-02
---

NotebookLM is not a chatbot that knows things. It is a reader that only knows what you hand it. That difference decides how you should use it, how far you should trust it and what can still go wrong, and this **NotebookLM tutorial** is built around one illustrative case that shows all three.

One note on naming first. Google announced in July 2026 that NotebookLM is now called Gemini Notebook. Older articles, videos and some help pages still say NotebookLM, and this guide uses both names for the same product family.

## What it is, and what it is not

Google's [help page](https://support.google.com/notebooklm/answer/16164461) describes adding sources such as PDFs, websites, YouTube videos, audio files, Google Docs and Google Slides to a notebook, with chat answers grounded in those sources and shown with inline citations. So it is a source-grounded notebook, not a general assistant that happens to accept uploads.

The rename is covered in Google's own post, [NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), and in a [Workspace Updates note](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) that says existing shared notebooks and links keep working. Menus, plans and availability differ by account and region, so treat any step list, including ours, as a pattern and follow what your screen shows.

The mechanism underneath is retrieval: find passages in your files, answer from them. Our [RAG guide](@guide:rag) explains the idea, and the [context window guide](@guide:context) explains why a model cannot simply read unlimited text at once.

## Illustrative case: twelve PDFs and a literature review

This scenario is illustrative, not a report of a real test. A student has twelve files for a literature review: three journal articles, a policy report, lecture slides and several scanned handouts. She has read two. A general chatbot cannot see the files, and scrolling through ten more for one remembered statistic is slow.

The story as a timeline:

```text
1. Create one notebook for this review only. Add the twelve files. Rename them ("Smith 2023 survey", not "scan_0034").
2. Ask broad:   "What are the main arguments in these sources, and where do they disagree?"
3. Answer:      four themes, each with citations.
4. Click the citation for theme 2. The passage describes an OPPOSING view.
   -> the answer overstated agreement.
5. Ask again:   "Rewrite theme 2 using only sources that support it, and list the sources that argue the opposite."
6. Ask:         "Define <key term> in each source. Quote the wording."
   -> two authors use the term differently. That becomes a paragraph in the review.
7. She writes her own analysis and cites the original works. The tool told her where to read; it did not write the paper.
```

## What the case shows

Three things carry over to your own work.

**The first answer is a map, not a finding.** Step 4 is the whole lesson: a citation sitting next to a sentence does not prove the sentence. Treat the first answer as a list of places to read.

**Narrowing beats re-asking.** Step 5 changed the instruction, not just the wording. Asking for the opposing sources forces the tool to show what it left out. Good evidence-seeking prompts look like these:

- "List every claim about X, with the source of each."
- "Compare how Source A and Source B define Y. Quote the exact wording."
- "What does this document say about Z? If it does not say, tell me so."

The last one matters most. A grounded tool lowers the risk of invented facts, but it cannot remove it. For more on sharper requests, see our [prompt engineering guide](@guide:prompt-engineering-guide).

**Generated aids are drafts.** The help page lists output types such as study guides, briefings, Audio Overviews and mind maps, and related pages cover flashcards and quizzes. Availability changes, so look at the options inside your own notebook.

| Output | Check before trusting |
| --- | --- |
| Study guide | Missing or distorted points |
| Flashcards and quizzes | Wrong or ambiguous questions |
| Audio overview | Spoken summaries can smooth over nuance |
| Briefing or report | Citations and dates |
| Mind map | Whether the links between ideas are real |

## Where the case could have gone wrong

If any of these had applied to the student, the same workflow would have failed quietly.

- A missing, outdated or wrong source gives missing, outdated or wrong answers. The tool cannot know a newer edition exists.
- Scanned handouts with columns, tables or footnotes can be extracted badly. Spot-check a table against the PDF.
- Confidential or personal documents need a policy check first. Read Google's terms and your organisation's rules, and see our guide to [using AI safely](@guide:safety).
- Coursework has its own rules. Follow your school's policy; our [AI tools for students](@guide:ai-tools-for-students) guide covers it.

For free alternatives and companions, see the [best free AI tools](@guide:best-free-ai-tools). If you hit a limit on sources or file size, check Google's current help pages, since limits and plan features change.

## Go deeper: a claim ledger and citation drift

Never copy tool output straight into your work. Log each claim you actually use.

```text
| Claim (my wording) | Source file | Page / section | Verified by opening the passage? | Notes |
| ------------------ | ----------- | -------------- | -------------------------------- | ----- |
| <claim>            | <file>      | <p. 12>        | yes / no                         |       |
```

A prompt that feeds it:

```text
List the five most important claims about <topic>. For each give: the claim in one sentence,
the source name, and the exact supporting sentence. If a claim has no direct support, say "no direct support".
```

The failure to watch is **citation drift**: the cited passage is near the claim but does not support it. Read the sentence, not just the page number. Retrieval also has a blind spot: if the right passage is never retrieved, the answer can miss it without telling you, so ask the notebook to list what it could not find.

Which tool fits which situation:

| Situation | Best fit | Trade-off |
| --- | --- | --- |
| Many files, need cited answers | Source-grounded notebook | Check the plan's current source limits |
| One short document | Paste it into any assistant | Fast, but no citation interface |
| Facts beyond your files | General assistant plus web checks | More risk of invented details |
| Confidential material | Neither, until policy is checked | Anonymise or skip |

**When this advice does NOT apply.** If your sources are tiny, or you need an answer that is not in them, a notebook adds friction. And a ledger is overkill for casual reading; use it when you will quote, cite or decide on the result.

Before you rely on any answer, run through the [hallucination checklist](@res:hallucination), which gives you a simple routine for catching confident but wrong statements.

## Key takeaways

- NotebookLM, now called Gemini Notebook, answers from the sources you add and shows inline citations.
- One topic per notebook gives clearer answers than a mixed pile of files.
- Ask for evidence and for what is missing, then open the citations yourself.
- Study guides, quizzes and audio summaries are drafts to check, not finished facts.
- Limits, features and names change, so use Google's current help pages as your reference.

## FAQ

### What is NotebookLM used for?

It is used to ask questions about, summarise and organise your own documents, such as PDFs, web pages and notes. Answers come from your sources and include citations. Students, researchers and professionals use it to understand large collections of reading faster.

### Is NotebookLM the same as Gemini Notebook?

Google announced in July 2026 that NotebookLM is now called Gemini Notebook. Existing notebooks and links are said to keep working, and some help pages and tutorials still use the old name. Check Google's current pages for details about your account.

### Is NotebookLM free?

Availability and limits depend on your Google account type and change over time, so we do not quote any numbers here. Check Google's current help pages and your account's plan details to see what is included.

### Can NotebookLM make mistakes?

Yes. Grounding in sources reduces made-up answers but does not eliminate misreadings, missing context or errors from poorly extracted text. Open the citations and compare against the original document.

### Can I upload private or confidential documents?

Only if you have the right to share them and you have read the product's privacy terms and your organisation's policies. If you are unsure, do not upload the file. Use public or anonymised material while you learn the tool.
