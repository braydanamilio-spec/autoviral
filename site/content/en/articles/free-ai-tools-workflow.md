---
id: free-workflow
title: A Free AI Tools Workflow: Research, Write, Create
description: A practical, no-cost workflow that chains free AI tools for research, drafting, editing and visuals, with tips for staying within free-tier limits.
date: 2026-11-25
order: 8
resource: free-workflow
value: A limits-log template and a pay-or-rotate rule, backed by the vendors' own current limits and data-control pages.
verified: 2026-12-02
related: prompts, tokens, rag
---

You do not need a pile of paid subscriptions to get real work done with AI. Many assistants and creative tools offer free tiers that are good enough for learning, side projects and small businesses. The trick is not finding one perfect tool but **chaining a few of them in a sensible order** and respecting their limits. This guide shows a repeatable workflow, how to stay within free quotas, and what to watch out for.

A note before we begin: free tiers change often. Products add limits, rename plans and sometimes remove features. We deliberately avoid quoting exact numbers. Before you depend on a tool, check its current pricing and usage page.

## The workflow at a glance

```
1 Plan  ->  2 Research  ->  3 Draft  ->  4 Edit  ->  5 Visuals  ->  6 Publish and review
```

Each stage has a job and a small set of tool types that suit it. Notice that humans stay in charge at the start and the end: you decide what to make, and you approve what goes out.

## Stage 1: Plan (10 minutes)

Write down, in your own words, four things: **the goal** (what should the finished piece do for the reader), **the audience**, **the format** (article, short video script, newsletter, slide outline) and **the constraints** (length, deadline, tone). Paste that into a general-purpose AI assistant and ask for an outline plus a list of questions it would need answered. The assistants from the large AI companies all offer free plans with daily or periodic limits. Using one just for planning keeps you well inside them.

Use the habits from our [prompt guide](@guide:prompts): clear goal, context and format.

## Stage 2: Research (30 minutes)

For reading and understanding sources, tools designed around **your own documents** are very handy. Google's [NotebookLM](https://support.google.com/notebooklm/answer/17670842), for example, lets you add sources and ask questions about them, and it has offered a free tier. This is the [RAG](@guide:rag) idea packaged as a product. Add trustworthy sources, then ask for summaries, comparisons, and quotes with locations so you can check them.

Rules for research with AI:

- Prefer **primary sources** such as official documentation, papers and company announcements.
- Ask for **citations and page or section references**, then actually open them.
- Treat any statistic without a source as unverified (the [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) is a good primary reference for thinking about AI risk). Do not publish it.
- Write down the date you checked a fast-changing fact.

## Stage 3: Draft (30 to 60 minutes)

Now draft with an assistant. Provide the outline, your notes and the audience, then ask for one section at a time. Short, specific requests use fewer [tokens](@guide:tokens) and stay readable. Keep your voice by pasting a short sample of your own writing and asking the model to match its tone.

If you hit a free-tier limit, you can switch to another assistant for the next section, or come back after the limit resets. Keep your notes in a plain text file so you can move between tools without losing your place.

## Stage 4: Edit (20 minutes)

Editing is where quality happens. Use the assistant as an editor rather than an author:

- "List claims in this draft that need a source."
- "Find sentences longer than 25 words and suggest shorter versions."
- "Point out jargon a beginner would not know."
- "Check consistency of names, dates and numbers."

Then read the piece aloud yourself. Fix anything that sounds wrong. Run a plain spell and grammar check as well.

## Stage 5: Visuals and extras (30 minutes)

Free tiers of design tools and AI image generators can produce covers, diagrams and social images. Keep these rules in mind:

- Check the **license and usage terms** for commercial use of generated or template images.
- Add **alt text** to important images so they are accessible.
- Do not generate images of real people in misleading ways.
- Disclose AI-generated media where the platform requires it or where readers would reasonably want to know.

Simple diagrams you draw yourself with a free drawing tool often communicate better than a fancy generated picture.

## Stage 6: Publish and review

Before publishing, run this short check:

1. Facts and numbers verified against sources.
2. No private or confidential information included.
3. Links work and point where you expect.
4. Disclosures present: AI assistance where relevant, affiliate links if any.
5. A human, preferably not only the author, has read it.

After publishing, note what the readers asked or misunderstood and feed that into your next plan.

## Staying within free limits

Free quotas are usually measured in messages, tokens, images or minutes per day or period. To make them last:

1. **Use the smallest tool that does the job.** Keep big models for hard steps.
2. **Start fresh chats** for new tasks so you do not carry old context. See the [context window guide](@guide:context).
3. **Batch your questions** into one well-structured message rather than ten tiny ones.
4. **Cap the output**: ask for "five bullets" or "under 150 words".
5. **Keep a prompt library** of templates that already work so you do not waste turns experimenting.
6. **Plan around resets**: do heavy tasks when your quota refreshes.

## Privacy on free plans

Free services may handle your data differently from paid or business plans. For example, conversations might be used to improve models unless you change a setting. Read the privacy settings, turn off training or history where you can, and never paste passwords, customer lists, unreleased financials or other confidential material into a tool you have not vetted.

## When free is not enough

Consider paying only when a real, repeated bottleneck appears, such as hitting limits daily on a task that earns or saves you money, or needing features like larger context, privacy guarantees or team sharing. Pay for the one bottleneck, not for every tool.

## A sample week

| Day | Task | Tools |
| --- | --- | --- |
| Monday | Choose topic, outline, gather sources | Assistant + document-based research tool |
| Tuesday | Draft sections | Assistant |
| Wednesday | Edit, verify facts | Assistant as editor + your own review |
| Thursday | Visuals, formatting | Free design tool |
| Friday | Publish, schedule, note feedback | Your site or platform |

## Go deeper: a limits log and a decision rule

Free tiers are a moving target, so the durable skill is checking them quickly. This guide is the workflow; the [best free AI tools](@guide:best-free-ai-tools) list compares products, and the [privacy checklist](@guide:ai-privacy-checklist) goes further on data.

**What the primary sources say (checked 2026-12-02).** Google's help pages now title NotebookLM as "Gemini Notebook". Its [usage limits page](https://support.google.com/notebooklm/answer/17670842) gives no fixed number for the free "standard" tier, says quota refreshes every 5 hours until a weekly limit, and warns that limits may change. Its [plans page](https://support.google.com/notebooklm/answer/16213268) lists 100 notebooks per user and 50 sources per notebook without a plan. OpenAI's [data controls page](https://help.openai.com/en/articles/7730893-data-controls-faq) says the "Improve the model for everyone" setting is on by default for personal accounts and can be turned off while keeping history.

**A limits log (copy and fill in, one row per tool).**

```
Tool | Used for (stage) | Limit type (messages/compute/images) | Reset period | Trains on my data? | Commercial use OK? | Source URL | Date checked
[name] | [research] | [from the official page] | [from the page] | [yes/no/setting] | [per terms] | [url] | [date]
```

Re-check any row older than a month before you depend on it.

**Decision rule: when to pay.** Pay only if all three hold: the same limit blocks you at least weekly, the task earns or saves you money, and no free alternative covers that stage. Otherwise rotate tools by stage. Trade-off: rotating costs copy-paste time and means your notes must live in a plain file you control.

**Pitfalls**

- Trusting a blog's quoted limit. Numbers go stale in weeks; open the vendor page.
- Feedback buttons can change what is eligible for training on some services. Read the settings page, not only the toggle name.
- Mixing client or customer material into a free consumer account.
- Publishing a number the assistant produced without opening its source.

**When this advice does NOT apply.** If you work under an employer or school account, the organization's terms and data controls replace the consumer rules above, and you should ask your administrator. Teams that need audit trails or guaranteed limits should look at business plans instead.

## Key takeaways

- Chain tools by stage: plan, research, draft, edit, visuals, publish.
- Use document-based tools for research and verify with primary sources.
- Treat AI as drafting and editing help, not as a source of truth.
- Free tiers change, so check limits and terms yourself.
- Protect privacy and disclose AI assistance where appropriate.

Download the free workflow checklist below (@res:free-workflow) and reuse it for every project.

### Sources (checked 2026-12-02)

- [Gemini Notebook (NotebookLM) usage limits](https://support.google.com/notebooklm/answer/17670842)
- [Gemini Notebook (NotebookLM) plans](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI, Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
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
