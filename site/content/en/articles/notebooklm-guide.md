---
id: notebooklm-guide
title: NotebookLM Tutorial: Turn PDFs Into a Study Partner
description: A NotebookLM tutorial for beginners: add PDFs and notes as sources, ask cited questions, make study guides and check the answers yourself.
date: 2026-12-05
publish_at: 2026-12-05T14:00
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
verified: 2026-12-02
---

Imani has twelve PDFs on her desktop: three journal articles, a policy report, lecture slides and several scanned handouts for a literature review. She has read two of them. Scrolling through the rest for one remembered statistic is slow, and a general chatbot cannot see her files at all. So she tries a different kind of tool, one that only answers from the documents she gives it, and shows where each answer came from.

This **NotebookLM tutorial** walks through how that works: what the tool is, how to set up a notebook, which questions to ask, what study aids it can produce and how to keep yourself honest about accuracy. One note on naming: Google announced in July 2026 that NotebookLM is now called Gemini Notebook. Older articles, videos and some help pages still say NotebookLM, and this guide uses both names for the same product family.

## What NotebookLM is, and what changed in its name

NotebookLM is Google's AI research assistant built around **sources you choose**. Instead of answering from everything a model was trained on, it works from the PDFs, websites, videos and notes you add to a notebook. Google's [help page](https://support.google.com/notebooklm/answer/16164461) describes adding sources such as PDFs, websites, YouTube videos, audio files, Google Docs and Google Slides, with chat answers grounded in those sources and shown with inline citations.

The name change is covered in Google's own post, [NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), and in a [Workspace Updates note](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) that says existing shared notebooks and links keep working. Menus, plans and availability may differ by account and region, so treat the steps below as a general pattern and follow what your screen shows.

This idea, answering from retrieved documents, is closely related to retrieval-augmented generation. If the concept is new, our guide to [RAG for beginners](@guide:rag) explains it, and the [context window guide](@guide:context) explains why models cannot simply read unlimited text at once.

## Step by step: build your first notebook

1. **Pick one project.** A notebook works best with one topic: a course unit, a research question, a client project. Mixing unrelated subjects makes answers vaguer.
2. **Collect clean files.** Prefer text-based PDFs and documents. Scans and photos may be harder to read, so spot-check them. Remove files you do not have the right to upload.
3. **Create the notebook and add sources.** Upload files, add website links or paste text. Name each source clearly, for example "Smith 2023 survey" rather than "scan_0034".
4. **Ask a broad question first.** For example: "What are the main arguments in these sources, and where do they disagree?"
5. **Click through the citations.** Open the quoted passage and confirm it says what the answer claims.
6. **Ask narrower questions.** Request definitions, comparisons, timelines or a list of open questions.
7. **Save what is useful.** Keep your verified notes in your own document, with source names and page numbers.

If you hit a limit on sources or file size, check Google's current help pages, because limits and plan features change.

## Questions that work well

Treat the notebook like a very fast research assistant who has only read your folder. Strong prompts ask for evidence:

- "List every claim about X, with the source of each."
- "Compare how Source A and Source B define Y. Quote the exact wording."
- "What does this document say about Z? If it does not say, tell me so."
- "Create a timeline from these sources and mark any dates that are unclear."
- "What questions would a skeptic raise about this report?"

The instruction "if it does not say, tell me" is important. A grounded tool lowers the risk of invented facts, but it cannot remove it entirely. For more on writing sharper requests, see our [prompt engineering guide](@guide:prompt-engineering-guide).

## What you can generate from a notebook

The help page lists several output types, and Google continues to add more. Examples named there include study guides, briefings, Audio Overviews and mind maps, and related help pages cover flashcards and quizzes. Google keeps adding output types, and availability can vary, so look at the options inside your own notebook.

| Output | Useful for | Check before trusting |
| --- | --- | --- |
| Study guide | Revision overview | Missing or distorted points |
| Flashcards and quizzes | Active recall | Wrong or ambiguous questions |
| Audio overview | Listening while commuting | Spoken summaries can smooth over nuance |
| Briefing or report | First-draft summaries | Citations and dates |
| Mind map | Seeing structure | Whether links between ideas are real |

Generated material is a draft. Always compare it to the original sources, particularly for numbers, names and legal or medical content.

## Tutorial in action: Imani's literature review

Imani adds her twelve files and asks for the main themes. The tool lists four, each with citations. She opens the citation for one theme and notices the quote is from a paragraph describing an opposing view, so the answer overstated agreement. She asks again: "Rewrite this theme only using sources that support it, and list the sources that argue the opposite." The second answer is more careful.

Then she asks for definitions of a key term across all sources and finds that two authors use it differently. That becomes a paragraph in her review. She never pastes the tool's text directly into her paper. She uses it to find where to read, then writes her own analysis and cites the original works.

## Limits and risks to know

- **It only knows your sources.** If a source is missing, outdated or wrong, the answers will be too.
- **Citations can still be misread.** A cited passage may not fully support the sentence it is attached to.
- **Scanned or messy files** can produce errors in extracted text.
- **Privacy:** read Google's terms and your organisation's rules before uploading confidential, personal or client documents. Our guide to [using AI safely](@guide:safety) covers the habits to follow.
- **Academic rules:** if you use it for coursework, follow your school's policy. See our [AI tools for students](@guide:ai-tools-for-students) guide.
- **Availability and limits change.** Check the current help pages for what your plan includes.

For a wider look at what else is available for free, see the [best free AI tools](@guide:best-free-ai-tools).

## A quick verification routine

1. Open at least two citations for every important claim.
2. Search the original document for key numbers and names.
3. Ask the notebook to list what it could not find in the sources.
4. Compare with a second source when the stakes are high.
5. Keep a short note of what you verified.

## Go deeper: source hygiene and a claim ledger

A grounded tool is only as good as its inputs and your habits around it.

### Decision framework: notebook, chat assistant or pasted text?

| Situation | Best fit | Trade-off |
| --- | --- | --- |
| Many files, need cited answers | Source-grounded notebook | Check the plan's current source limits |
| One short document | Paste it into any assistant | Fast, but no citation interface |
| Need facts beyond your files | General assistant plus web checks | More risk of invented details |
| Confidential material | Neither, until policy is checked | Anonymise or skip |

Under the hood this is retrieval: the tool finds passages in your files and answers from them, which is why our [RAG guide](@guide:rag) explains the same limits. If the right passage is not retrieved, the answer can miss it without telling you.

### Template: the claim ledger

Never copy tool output straight into your work. Log each claim you use.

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

### Failure modes

- **Citation drift.** The cited passage sits next to the claim but does not support it. Always read the sentence.
- **Bad extraction.** Scans with columns, tables or footnotes can scramble. Spot-check a table against the PDF.
- **One mega-notebook.** Unrelated sources blur answers; keep one project per notebook.
- **Outdated sources.** The tool cannot know a newer edition exists.
- **Rename confusion.** Google's [announcement](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) is dated 16 July 2026, so tutorials may use either name.

**When this advice does NOT apply.** If your sources are tiny or you need an answer that is not in them, a notebook adds friction. And a ledger is overkill for casual reading; use it when you will quote, cite or decide on the result.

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
