---
id: choosing-an-ai-model
title: Which AI Model to Use? A Decision Tree by Task
description: Not sure which AI model to use? Answer a few yes/no questions about your task and constraints to land on the right tier, without chasing releases.
date: 2026-12-31
publish_at: 2026-12-31T14:00
order: 129
category: basics
tags: models|comparison|decision guide
tagkeys: models|comparison|decision-guide
flow: Define the task>Set constraints>Pick a tier>Test on your data>Review monthly
glance: Method=Task first, model second|Tiers=Fast, balanced, most capable|Key test=Run your own examples
anchors: which AI model to use|choosing an AI model|which AI model is best|how to choose an AI model
sources: Anthropic Docs: Models overview|https://platform.claude.com/docs/en/models/overview;;OpenAI Docs: Models|https://developers.openai.com/api/docs/models;;Google AI for Developers: Gemini models|https://aistudio.google.com/docs/models;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, tokens, caching, context
level: Beginner
verified: 2026-12-02
value: A cost-per-month calculation with stated placeholder prices, a copy-paste scoring sheet and an expected-cost-of-errors rule for deciding when to pay for a bigger model.
format: decision-tree
opening: definition-contrast
---

Choosing a model is not choosing a brand. A brand is a logo and a subscription. A model is a specific combination of quality, speed, price, how much text it can consider, which tools it can use and which data policy applies, and those vary by tier even inside one company. Asking "which is the best model?" mixes the two, and no leaderboard can answer it for your Tuesday task.

So this guide starts from your situation instead. Answer the questions below in order, follow the branch, and you end on a tier and a small test, not a product name. Names change every few weeks, so for current lineups go to the vendors' own pages: [Anthropic's models overview](https://platform.claude.com/docs/en/models/overview), [OpenAI's models page](https://developers.openai.com/api/docs/models) and [Google's Gemini models page](https://aistudio.google.com/docs/models). Public benchmarks are useful for building a shortlist, but they test specific things under specific conditions and rarely mirror your documents, your tone or your risk tolerance.

## The tree

Read top to bottom. Stop at the first branch that fires.

```
Q1  Will the input contain private or confidential data?
 |- YES -> Check account type and data terms FIRST. Not acceptable? Stop, or
 |         strip the data. Acceptable? Continue to Q2 with only approved tools.
 '- NO  -> Q2

Q2  Does a wrong answer cost you more than about an hour of cleanup?
 |- YES -> Leaf C (most capable) + independent verification
 '- NO  -> Q3

Q3  Is the input long (a full report, contract or many pages)?
 |- YES -> Pick a model with enough context; Leaf B or C. Verify against source.
 '- NO  -> Q4

Q4  Do you run it hundreds or thousands of times (classify, tag, extract)?
 |- YES -> Leaf A (fast, cheap) + clear label list + test on a sample
 '- NO  -> Q5

Q5  Do you need web search, files, images, spreadsheets or code execution?
 |- YES -> Choose the app/plan that offers the tool, then its balanced tier (Leaf B)
 '- NO  -> Leaf B (balanced), step down to A if it is more than you need
```

## Reading each branch

### Q1: Sensitivity comes first

Quality testing is wasted if the account type or data terms rule the tool out, so settle this before anything else. Our [privacy checklist](@guide:ai-privacy-checklist) and [safety guide](@guide:safety) cover what to look at. If you cannot confirm the terms, remove the sensitive details or use a different, approved tool.

### Q2: The expected cost of an error

A simple rule: if a wrong answer costs you an hour of cleanup in even a few percent of cases, a more capable tier can pay for itself. For a high-stakes decision, use the most capable option you have access to, then verify independently and involve a qualified person. Our [hallucination guide](@guide:hallucination) shows how to check output.

### Q3: Length

How much text must the model hold at once? Read about the [context window](@guide:context) and [tokens](@guide:tokens), because long inputs cost more and can strain models. For a long report, give the full text and verify key points against the original.

### Q4: Volume

One question a day or ten thousand requests a month? At high volume cost and caching dominate; see [prompt caching explained](@guide:caching).

### Q5: Tools and the rest

Not every model or app offers every tool. Speed and budget (free, subscription or pay-per-use, so check the current pricing page) decide the tie. Some apps pick the model for you automatically, in which case the tier labels below still describe the pattern.

## The leaves: what you pick and what it costs you

Most providers offer roughly three tiers. Labels differ, but the trade-offs are stable.

| Leaf | Tier | Good for | Trade-off |
| --- | --- | --- | --- |
| A | Fast and small | Rewriting, tagging, short summaries, drafts you will edit | Can disappoint on subtle reasoning or long documents |
| B | Balanced | Everyday writing, analysis, coding help | A sensible default, not the cheapest or the strongest |
| C | Most capable (often with extended reasoning) | Hard problems, long documents, costly mistakes | Slower and pricier |

The practical rule: **start in the middle, move down if it is more than you need, and move up only if the results fall short on your test.** Moving up should be a response to evidence, not to hype.

Where common tasks usually land: rewriting a paragraph in a friendlier tone is A or B. Summarising a long report is B or C with verification. Debugging a script is B or C, ideally with code execution or editor integration (for a coding comparison, see [ChatGPT vs Claude for coding](@guide:chatgpt-vs-claude-coding)). Everyday questions and learning fit a free assistant, and our [Gemini beginner guide](@guide:gemini-beginner-guide) shows one way to explore a free account. Classifying hundreds of support messages is A with a clear label list. For a side-by-side of the big assistants, read our [ChatGPT vs Claude vs Gemini comparison](@guide:compare), and for the wider toolbox see [best free AI tools](@guide:best-free-ai-tools).

## Test before you commit

The tree gives you a candidate. A ten-minute test confirms it.

1. Collect **three to five real examples** of your task, with sensitive details removed.
2. Write **one clear prompt**, worded identically for every model. See [prompt engineering for beginners](@guide:prompt-engineering-guide).
3. Run each example through two or three candidate models or tiers.
4. **Score the results** for accuracy, usefulness, tone and effort needed to fix.
5. Note **speed and cost** next to quality.
6. **Pick the cheapest option that meets your bar,** and write down why.

Score the results yourself, or at least spot-check, rather than letting a model grade its own answers. Then give the decision a lifespan: review it monthly or when a price, policy, tier or task changes, and ignore release announcements in between. Constant switching costs you prompt habits and saved instructions.

## Go deeper: put numbers on the decision

### Estimate cost with stated assumptions

For an API or any pay-per-use plan, monthly cost is roughly requests x (input tokens x input price + output tokens x output price). The prices below are **hypothetical placeholders**, not any vendor's real prices. Replace them with the figures on the current pricing page.

| | Tier A (placeholder) | Tier B (placeholder) |
| --- | --- | --- |
| Input price per million tokens | 1 | 5 |
| Output price per million tokens | 4 | 20 |
| Workload: 10,000 requests, 2,000 input and 500 output tokens each (20M in, 5M out) | 20 + 20 = 40 per month | 100 + 100 = 200 per month |

The gap is 160 a month. Move up only if the better results are worth more than that. If the same long instructions repeat in every request, [prompt caching](@guide:caching) can change this arithmetic.

### A scoring sheet you can copy

```
task: [ONE SENTENCE]       must-pass rule: [e.g. no invented numbers]
example | model/tier | correct? (0-2) | tone ok? (0-2) | minutes to fix | seconds to reply
1       | [A]        |                |                |                |
1       | [B]        |                |                |                |
```

Use the same prompt for every row. Any failure of the must-pass rule disqualifies a model, whatever its other scores.

### Pitfalls from practice

- **Judging on one example:** use at least three to five.
- **Prompt tuned to one model:** an hour on prompt A, then an unfair comparison against untuned prompt B.
- **Ignoring retirement:** vendors retire older versions on published schedules (see [Anthropic's deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations)), so pin a version in automations and calendar a check.
- **Data policy last:** that is why Q1 sits at the top of the tree.

### When this does NOT apply

If your assistant app chooses the model for you, or your employer mandates one, you cannot pick a tier, and the useful part is the test: learn what it does badly and compensate in your prompt. Prices in this article are deliberately not real figures, so always check the vendors' pages.

## Grab the comparison sheet

Want a structure for your own tests? Use the free [comparison resource](@res:free-workflow) to record your task, constraints, scores and final choice in one place.

## Key takeaways

- Start with the task and constraints, not with a leaderboard or a brand.
- Settle data sensitivity first, then error cost, length, volume and tools.
- Think in tiers (fast, balanced, most capable) and move up only when your test demands it.
- Test two or three options on three to five real examples before deciding.
- Set a review date, and ignore release hype in between.

## FAQ

### Which AI model is best overall?
There is no single best model for every task. Quality, speed, cost and tool support vary, so the best choice depends on your job, your constraints and a quick test with your own examples.

### Do I need the newest model every time?
Usually not. The newest or most capable model can be slower and costlier, and a smaller one may handle simple tasks perfectly well. Upgrade when your own test shows a real gap.

### Are benchmark scores reliable for choosing a model?
They are useful for building a shortlist, but they measure specific tasks under specific conditions. Your own documents and standards are a better guide.

### Should I use one assistant for everything or several?
One is simpler, and many people do fine with a single balanced assistant. Using a second for particular jobs, such as long documents or coding, can make sense once you have evidence it helps.

### How often should I revisit my choice?
A monthly or quarterly check is enough for most people. Review sooner if prices, policies or your tasks change.
