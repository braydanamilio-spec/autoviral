---
id: ai-agents-examples
title: AI Agents Examples: 3 Small Real Ones and 1 to Skip
description: See practical AI agents examples for everyday chores, how each one works step by step, and why one popular idea should never be built.
date: 2026-12-17
publish_at: 2026-12-17T14:00
order: 115
category: agents-tools
tags: AI agents|Examples|Automation
tagkeys: ai-agents|examples|automation
flow: Pick a chore>Give tools>Set limits>Review output>Expand slowly
glance: Best for=Repeatable chores|Key risk=Too much autonomy|Start with=One tool, read-only
anchors: AI agents examples|examples of AI agents|small AI agents|real AI agents
sources: Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents;;Model Context Protocol|https://modelcontextprotocol.io;;Human-in-the-loop for AI tool calls (n8n docs)|https://docs.n8n.io/advanced-ai/human-in-the-loop-tools;;Claude Code overview|https://code.claude.com/docs/en/overview
related: agents, mcp, mcp-server-tutorial, n8n-tutorial-beginners
level: Beginner
verified: 2026-12-02
value: A workflow-versus-agent decision rule, a copy-paste read-only agent contract with an UNKNOWN rule, and a confident-mistake test you can run in an afternoon.
---

Picture a Friday afternoon. Mara, who runs a small design studio, has three chores she keeps putting off: sorting the week's receipts, turning scattered meeting notes into a task list, and checking a folder of drafts for broken links. She also has a fourth idea, tempting and a little reckless: an assistant that answers every client email on its own. Three of these ideas make good small agents. One should never be built the way she imagines it.

If you have been searching for **AI agents examples** that are real rather than hype, this guide walks through exactly that mix. You will see what each agent does, which tools it needs, where it can go wrong and why the fourth idea is the one to skip. If you want the definitions first, read our [plain-English guide to AI agents](@guide:agents) and come back.

## What makes something an agent, in one minute

A chatbot answers a question. An agent pursues a goal: it looks at a situation, chooses an action, uses a tool, reads the result and decides what to do next, repeating until the job is done or it gets stuck. Anthropic's engineering write-up on [building effective agents](https://www.anthropic.com/research/building-effective-agents) draws a useful line: workflows follow paths you wrote in advance, while agents decide their own steps. The same article advises starting with the simplest thing that works and adding autonomy only when it clearly helps.

That advice is the backbone of every example below. In practice, most useful "agents" in small teams are closer to constrained workflows with a language model in the middle, and that is fine. Constraints are what make them trustworthy.

Every agent in this guide has the same four parts:

- **A goal** written in one plain sentence.
- **Tools** it may use, such as reading files, searching, or creating a draft.
- **Limits** on what it can touch and what it must never do.
- **A human checkpoint** before anything irreversible happens.

## Example 1: The receipt sorter

Mara drops photos and PDFs of receipts into one folder. The agent reads each file, extracts the date, vendor, amount and a suggested category, and writes one row per receipt into a spreadsheet.

How to build the small version:

1. Create a dedicated folder and give the agent access to that folder only.
2. Ask it to output a fixed set of columns, nothing more.
3. Add a column named "needs review" that the agent fills whenever a field is unclear.
4. Read the sheet yourself before it reaches your accountant.

Where it breaks: blurry photos, unusual currencies and totals that include tips. The model may guess instead of admitting doubt, so tell it explicitly: "If you cannot read a value, write UNKNOWN. Never estimate." Our piece on [AI hallucinations](@guide:hallucination) explains why this instruction matters.

## Example 2: The meeting-notes-to-tasks agent

This one takes a transcript or messy notes and produces a list of action items with an owner and a due date, but only when those details were actually stated. It is a good first agent because the input is text you already have and the output is easy to check against the source.

A few habits make it reliable:

- Quote the sentence each task came from, so you can verify it in seconds.
- Mark any owner or date that was not spoken as "not stated".
- Keep the output short enough to read in one minute.
- Never let it send tasks to teammates automatically at first; paste them yourself.

If the notes are long, remember that every model has a limited working memory. Understanding the [context window](@guide:context) helps you decide when to split a transcript into parts.

## Example 3: The link and file checker

A coding-style agent can open a folder of drafts, find every link, test whether it responds and report the broken ones. Tools such as [Claude Code](@guide:claude-code) are built for this kind of read, run and report loop, and the official [Claude Code overview](https://code.claude.com/docs/en/overview) describes how it works with files and commands on your machine.

This agent shows the most important safety idea: **start read-only**. Let it report problems first. Only after you trust the report should you allow it to propose edits, and even then, review a diff before accepting anything.

## The agent to skip: auto-replying to every client email

Back to Mara's tempting fourth idea. An agent that reads every incoming client message and sends a reply by itself looks efficient, but it combines the three riskiest properties at once:

- **Irreversible actions**: a sent email cannot be unsent.
- **Open-ended input**: clients can write anything, including text that tries to steer the model.
- **High stakes**: a wrong price, promise or tone can damage a relationship.

Prompt injection is a real concern whenever an agent reads untrusted text and can act on it. Our guide to [using AI safely](@guide:safety) covers this in detail. The better design is an agent that drafts replies into your drafts folder, flags urgent messages and waits for you to press send. The n8n documentation describes this exact pattern as [human-in-the-loop review for AI tool calls](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools), recommended for actions like sending external messages.

## Comparing the four ideas

| Idea | Input | Risk if wrong | Verdict |
| --- | --- | --- | --- |
| Receipt sorter | Files you control | Wrong number in a sheet | Good first agent |
| Notes to tasks | Your own text | Missed or invented task | Good, with source quotes |
| Link checker | Your drafts | Wasted time | Good, keep it read-only |
| Auto-reply to clients | Outside messages | Lost trust, leaked data | Skip, draft only |

## How to give an agent its tools

Agents become more useful when they can reach real systems, and this is where standards help. The [Model Context Protocol](https://modelcontextprotocol.io) is an open standard for connecting AI apps to tools and data, and our explainer on [MCP](@guide:mcp) shows how servers expose actions. When you are ready to wire up your own, the [MCP server tutorial](@guide:mcp-server-tutorial) walks through it. If you prefer a visual builder, [n8n for beginners](@guide:n8n-tutorial-beginners) lets you connect a model to apps without writing much code.

Whichever route you pick, apply the same rules:

1. Grant the minimum access needed, ideally read-only.
2. Use a separate account or token with narrow permissions.
3. Log every action so you can see what happened.
4. Keep a human approval step before anything that sends, deletes or pays.

Tool lists and features change often, so check each product's current documentation before you rely on a specific capability.

## A simple test before you trust any agent

Run it ten times on real examples you already know the answers to. Count how often it was right, how often it said "unsure" and how often it confidently got something wrong. That last number is the one that matters. If you cannot tolerate even one confident mistake in a task, the agent should draft and a person should decide.

Also write down what the agent costs you to supervise. An agent that saves ten minutes but needs ten minutes of checking is not a win yet. Improve the instructions, narrow the input or reduce the output until checking takes a fraction of the time doing it by hand would.

If you want a structured way to plan this, the [prompt writing guide](@guide:prompts) helps you turn a vague goal into precise instructions, which is most of the work in a good agent.

## Go deeper: workflow or agent, and a contract you can paste

Most chores do not need a free-roaming agent. Use this rule of thumb, which follows the distinction in Anthropic's [building effective agents](https://www.anthropic.com/research/building-effective-agents) write-up:

| If the steps are... | Build a... | Why |
| --- | --- | --- |
| Always the same order (read file, extract, write row) | Fixed workflow with one model call inside | Cheaper, repeatable, easy to debug |
| Same goal, but the path depends on what it finds | Agent with a short tool list and a step cap | Flexibility is worth the extra cost and variance |
| Touches money, customers or deletion | Agent or workflow that only drafts, plus an approval step | A wrong action cannot be undone |

Here is a small, reusable contract for the receipt sorter. Paste it as the system prompt and change the parts in angle brackets.

```text
Goal: read each receipt in <FOLDER> and output one CSV row.
Columns: date (YYYY-MM-DD), vendor, total, currency, category, needs_review.
Rules:
- Use only the file contents. Never estimate or infer.
- If a value is unreadable or missing, write UNKNOWN and set needs_review=yes.
- Do not move, rename or delete any file.
- Stop after <20> files and report how many rows you wrote.
```

Pitfalls we see again and again in practice:

- **No step cap.** An agent that loops on a failing tool can burn time and paid usage. Set a maximum number of steps.
- **Broad tools "just in case".** Every extra tool is extra attack surface. Remove what the chore does not need.
- **Trusting the summary line.** "All done" is a claim, not evidence. Spot-check rows against the originals.
- **Untrusted text next to powerful tools.** Emails, web pages and shared documents can contain instructions aimed at the model. Never let content you do not control sit in the same agent as a send, delete or pay tool.
- **Checking only average accuracy.** One confident wrong total hurts more than ten honest UNKNOWN cells.

For approvals, n8n's [human review for tool calls](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools) lets a person approve or deny a specific tool call, through channels such as Slack, Gmail or Telegram, before it runs. That is a practical way to apply the "draft, then decide" rule without writing code.

**When this advice does NOT apply.** If a task is purely deterministic, such as renaming files by a fixed pattern, a normal script is safer than any agent. And if you work in a regulated setting, such as payroll or medical records, your organisation's policy comes before any tip here.

Ready to design your own? Grab our free [agent design checklist](@res:agents) and walk through goal, tools, limits and review points before you build anything.

## Key takeaways

- Good small agents have one clear goal, a few tools and firm limits.
- Start read-only, then allow drafts, then allow actions, in that order.
- Always keep a human approval step before sending, deleting or paying.
- Ask the agent to say "unknown" instead of guessing, and verify against sources.
- Skip fully autonomous replies to outside messages; draft and review instead.
- Measure confident mistakes, not just average accuracy.

## FAQ

### What are some simple examples of AI agents?

Simple examples include a receipt sorter that fills a spreadsheet, a tool that turns meeting notes into tasks with quoted sources, and a checker that finds broken links in a folder of drafts. Each has one goal, limited access and an easy way to verify the result.

### Is a chatbot the same as an AI agent?

Not quite. A chatbot responds to a prompt, while an agent can take several steps toward a goal, use tools and react to results. Many products blend both, so look at whether the system can act on its own, not just talk.

### Can I build an AI agent without coding?

Often yes. Visual automation tools such as n8n let you connect a model to apps and add approval steps with little or no code. For more flexible work you may eventually want to learn a little scripting, but you can learn a lot with no-code tools first.

### Are AI agents safe to use with my accounts?

They can be, if you limit what they can reach. Use narrow permissions, separate tokens, read-only access where possible and human approval for sensitive actions. Never give an agent your main administrator login.

### Which AI agent should a beginner build first?

Choose a read-only chore on files you control, such as summarizing notes into tasks or listing broken links. The input is yours, the output is easy to check and a mistake costs little. Add more power only after it proves reliable.
