---
id: free-workflow
title: Free AI Tools Workflow: A Working Checklist
description: A checklist that chains free AI tools for planning, research, drafting, editing and visuals, with a limits log and a rule for when to pay.
date: 2026-11-25
order: 8
resource: free-workflow
related: prompts, tokens, rag
format: checklist
opening: command-or-code
value: A CSV limits log pre-filled from official pages, a script that flags missing cells and stale rows, and a staged checklist with a pay-or-rotate rule.
verified: 2026-12-04
updated: 2026-12-04
code_test: run
code_data: limits.csv
sources: Gemini Notebook (NotebookLM): usage limits|https://support.google.com/notebooklm/answer/17670842;;Gemini Notebook (NotebookLM): plans|https://support.google.com/notebooklm/answer/16213268;;Gemini API Additional Terms|https://aistudio.google.com/docs/terms;;OpenAI: Data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
ai_review: 62e3641be400d095 2026-12-05 AI reviewer (not the author)
---

```
Tool | Stage | Limit type | Reset | Trains on my data? | Commercial use OK? | Source URL | Date checked
```

That one line is the most useful habit in this guide: a **limits log**, one row per free tool. Free tiers change often, so the durable skill is checking them quickly, not memorizing numbers. Below is the whole workflow as a checklist you can tick through for every project: plan, research, draft, edit, visuals, publish. Every figure below carries the date we checked it; reopen the vendor's page before relying on it.

## Setup: before you start any project

- [ ] Create the limits log (above) in a plain text file you control, so notes can move between tools.
- [ ] For each tool you plan to use, fill in its row from the official page, not from a blog.
- [ ] Re-check any row older than a month before depending on it.
- [ ] Turn off training or history where the tool lets you (see the privacy group below).
- [ ] Decide which tool is for which stage, so the biggest model is saved for the hard step.

## A starter log you can run

We filled three rows from official pages on 2026-12-04. `unknown` means we did not find the answer on the pages we opened; it does not mean unlimited. Save this as `limits.csv`:

```text
tool,limit,reset,input_used_to_improve,source,checked
ChatGPT personal,unknown,unknown,on by default (can turn off),help.openai.com/en/articles/7730893-data-controls-faq,2026-12-04
Gemini API unpaid,unknown,unknown,yes (EEA/CH/UK differ),aistudio.google.com/docs/terms,2026-12-04
Gemini Notebook no plan,100 notebooks; 50 sources each,every 5 h up to a weekly cap,no unless you send feedback,support.google.com/notebooklm/answer/16213268,2026-12-04
```

Run this in the same folder. It marks rows older than 30 days and lists what you still have to look up:

```python
import csv, datetime

today = datetime.date(2026, 12, 4)    # change to datetime.date.today()
with open("limits.csv", newline="") as f:
    for row in csv.DictReader(f):
        age = (today - datetime.date.fromisoformat(row["checked"])).days
        gaps = [k for k, v in row.items() if v == "unknown"]
        status = "STALE" if age > 30 else "fresh"
        print(row["tool"], "|", status, "| to look up:", ", ".join(gaps) or "nothing")
```

```
ChatGPT personal | fresh | to look up: limit, reset
Gemini API unpaid | fresh | to look up: limit, reset
Gemini Notebook no plan | fresh | to look up: nothing
```

Read the `input_used_to_improve` column before the limit column. The [Gemini API terms](https://aistudio.google.com/docs/terms) say that for unpaid services human reviewers may read your input and output, and tell you not to submit sensitive, confidential or personal information. Users in the EEA, Switzerland and the UK are treated differently. On personal ChatGPT, [rating an answer](https://help.openai.com/en/articles/7730893-data-controls-faq) can send that whole conversation to training even after you opted out. Temporary chats are not used to improve models, though they may be kept for up to 30 days for safety. The Gemini Notebook [plans page](https://support.google.com/notebooklm/answer/16213268) says your data is not used to train it unless you provide feedback, and that feedback may be reviewed together with your queries, uploads and the answers.

## Stage 1 and 2: plan and research

- [ ] Write four lines in your own words: the goal, the audience, the format and the constraints (length, deadline, tone).
- [ ] Paste them into a general assistant and ask for an outline plus the questions it needs answered. Use the habits from our [prompt guide](@guide:prompts): clear goal, context, format.
- [ ] Load trustworthy sources into a document-based research tool such as Google's NotebookLM. It is the [RAG](@guide:rag) idea packaged as a product.
- [ ] Ask for summaries, comparisons and quotes **with locations**, then open the locations.
- [ ] Prefer primary sources: official documentation, papers, company announcements.
- [ ] Treat any statistic without a source as unverified, and do not publish it. The [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) is a good primary reference for thinking about AI risk.
- [ ] Write down the date you checked each fast-changing fact.

## Stage 3 and 4: draft and edit

- [ ] Give the assistant the outline, your notes and the audience; ask for one section at a time. Short, specific requests use fewer [tokens](@guide:tokens).
- [ ] Paste a short sample of your own writing and ask it to match the tone.
- [ ] If you hit a limit, switch tools for the next section or wait for the reset.
- [ ] Switch roles for editing: use the assistant as editor, not author. Ask it to list claims needing a source, find overlong sentences, flag jargon, and check names, dates and numbers.
- [ ] Read the piece aloud yourself and fix anything that sounds wrong.
- [ ] Run a plain spell and grammar check.

## Stage 5 and 6: visuals and publish

- [ ] Check the license and usage terms for commercial use of generated or template images.
- [ ] Add alt text to important images.
- [ ] Do not generate misleading images of real people.
- [ ] Disclose AI-generated media where the platform requires it or readers would reasonably want to know.
- [ ] Verify facts and numbers against sources, and make sure no private or confidential information is included.
- [ ] Click every link; confirm disclosures (AI assistance, affiliate links) are present.
- [ ] Have a human, preferably not only the author, read it.
- [ ] After publishing, note what readers asked or misunderstood and feed it into your next plan.

## Making free limits last

- [ ] Use the smallest tool that does the job.
- [ ] Start fresh chats for new tasks so old context does not pile up (see the [context window guide](@guide:context)).
- [ ] Batch questions into one well-structured message.
- [ ] Cap the output: "five bullets" or a word limit.
- [ ] Keep a prompt library of templates that already work.
- [ ] Plan heavy tasks around quota resets.

## Privacy group

- [ ] Read the privacy settings of every free tool. Free services may handle data differently from paid or business plans.
- [ ] Never paste passwords, customer lists, unreleased financials or other confidential material into a tool you have not vetted.
- [ ] Use the [privacy checklist](@guide:ai-privacy-checklist) for the full settings walk-through.

## Go deeper: what the primary sources say, and when to pay

**Checked 2026-12-04.** Google's help pages now title NotebookLM as "Gemini Notebook". Its [usage limits page](https://support.google.com/notebooklm/answer/17670842) gives no fixed number for the free "standard" tier, says quota refreshes every 5 hours until a weekly limit, and warns that limits may change. Its [plans page](https://support.google.com/notebooklm/answer/16213268) lists 100 notebooks per user and 50 sources per notebook without a plan. OpenAI's [data controls page](https://help.openai.com/en/articles/7730893-data-controls-faq) says the "Improve the model for everyone" setting is on by default for personal accounts and can be turned off while keeping history. For a product-by-product comparison see [best free AI tools](@guide:best-free-ai-tools).

**Decision rule: when to pay.** Pay only if all three hold: the same limit blocks you at least weekly, the task earns or saves you money, and no free alternative covers that stage. Otherwise rotate tools by stage. The trade-off: rotating costs copy-paste time, and your notes must live in a plain file you control.

**Pitfalls**

- Trusting a blog's quoted limit; numbers go stale in weeks.
- Feedback buttons can change what is eligible for training on some services. Read the settings page, not only the toggle name.
- Mixing client or customer material into a free consumer account.
- Publishing a number the assistant produced without opening its source.

**When this does NOT apply.** If you work under an employer or school account, the organization's terms and data controls replace the consumer rules above; ask your administrator. Teams that need audit trails or guaranteed limits should look at business plans instead.

Download the free workflow checklist below (@res:free-workflow) and reuse it for every project.

## Key takeaways

- Chain tools by stage: plan, research, draft, edit, visuals, publish.
- Keep a limits log filled from official pages and re-check it monthly.
- Treat AI as drafting and editing help, not as a source of truth.
- Pay for one proven bottleneck, not for every tool.
- Protect privacy and disclose AI assistance where appropriate.

### Sources (checked 2026-12-04)

- [Gemini Notebook (NotebookLM): usage limits](https://support.google.com/notebooklm/answer/17670842)
- [Gemini Notebook (NotebookLM): plans](https://support.google.com/notebooklm/answer/16213268)
- [Gemini API Additional Terms](https://aistudio.google.com/docs/terms)
- [OpenAI: Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## FAQ

### Which free AI tool is the best?

There is no single best tool. Different assistants are stronger at different tasks, and their free plans and models change often. Try two or three on your own tasks and keep the ones that suit you.

### Can I use AI-generated content commercially?

Often yes, but it depends on each tool's terms, on local law and on the platform where you publish. Read the license terms and disclose AI use when required.

### How do I avoid wrong facts?

Ask for sources, open them, cross-check with primary documents and never publish unverified statistics. Models can sound confident when they are wrong.

### Do free plans protect my data?

Not necessarily. Terms vary. Check the privacy settings and avoid pasting confidential material.

### What if I run out of free usage mid-project?

Save your notes in a plain file, switch to another tool for the next step, or wait for the reset. Planning in stages makes this easy.
