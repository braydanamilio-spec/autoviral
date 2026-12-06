---
id: n8n-tutorial-beginners
title: n8n Tutorial for Beginners: Build a Weekly Report
description: An n8n tutorial for beginners: learn triggers, nodes and executions, build a first scheduled workflow, add AI safely and understand the license.
date: 2026-12-03
publish_at: 2026-12-03T14:00
order: 101
category: workflows
tags: Automation|n8n|Beginners
tagkeys: automation|n8n|beginners
flow: Pick one chore>Add a trigger>Connect nodes>Test each step>Publish and monitor
glance: Core idea=Trigger plus actions|Best for=Repetitive chores|Watch out=License and secrets
anchors: n8n tutorial|n8n tutorial for beginners|n8n workflow|workflow automation|automate repetitive tasks
sources: n8n: Build your first workflow|https://docs.n8n.io/build-your-first-workflow;;n8n license FAQ|https://docs.n8n.io/n8n-community-license/community-license/license-faq;;n8n Community Edition features|https://docs.n8n.io/deploy/host-n8n/community-edition-features/;;n8n error handling|https://docs.n8n.io/flow-logic/error-handling;;n8n workflow templates|https://n8n.io/workflows/
related: agents, safety, automate-email-with-n8n, best-free-ai-tools, prompt-engineering-guide
level: Beginner
value: An error-workflow setup, a fail-loudly Code node snippet and a stated-assumptions break-even calculation for deciding whether a chore is worth automating.
verified: 2026-12-02
format: mini-project
opening: myth
---

**Myth: automation is for developers, so a beginner should not touch it.** The official [first workflow tutorial](https://docs.n8n.io/build-your-first-workflow) builds a working workflow from nodes on a canvas, and a basic scheduled message needs no code. What you do need is a small chore with clear rules and the patience to test one step at a time. That is what this mini-project is: a weekly sales message that builds itself, finished in a single sitting.

Plan for roughly 30 to 60 minutes. That is our planning estimate, not a measured figure, and it assumes you already have an n8n instance (cloud trial or your own self-hosted copy) and a spreadsheet or API with a few rows of sample data. The exact buttons may differ as the product evolves, so keep the official tutorial open beside this page.

## What you are building

Every Monday at 8:00, a workflow reads the newest row of a sales sheet, writes one sentence such as "Sales this week: 42 orders" (the number is only an illustration) and sends it to you first, then to your team. Three ideas cover everything you need:

| Idea | Meaning | In this project |
| --- | --- | --- |
| Trigger | The first node, what starts a run: a schedule, a form, a webhook, a chat message | Schedule Trigger, Mondays at 8 |
| Node | One job each: fetch, change, send, save. Output of one is input of the next | Read sheet, Edit Fields, Send message |
| Execution | A recorded run; failed nodes are identifiable | The log you read when something breaks |

n8n is a good fit when you repeat steps between apps, the rules are clear, and you may want an AI step in the middle. It is a poor fit for work that needs judgment every time or happens once a year.

## Before you start: cloud or self-hosted

| Option | Good for | Things to know |
| --- | --- | --- |
| Cloud | Fastest start, no server to manage | The official tutorial mentions a free trial; check current pricing and limits |
| Self-hosted | Learning, personal projects, control over your data | You manage updates, backups, security and uptime |

n8n describes its Community edition as free for self-hosting under the Sustainable Use License, with limits on commercial use. The [license FAQ](https://docs.n8n.io/n8n-community-license/community-license/license-faq) explains that building automations for clients on your own instance can be fine, but letting clients create or edit workflows themselves, or hosting n8n as a service, is restricted. Check the [Community edition features](https://docs.n8n.io/deploy/host-n8n/community-edition-features/) page for what is included. Plans change.

## Build it: six milestones

### Milestone 1: write the chore as plain steps

Do: write "Every Monday at 8, read the newest row of the sales sheet, write one sentence, send it." Expected result: a three-line description you could hand to a colleague. If you cannot write it plainly, the chore is not ready to automate.

### Milestone 2: add the trigger

Do: add a Schedule Trigger, set Monday and 8:00, and check the time zone setting. Expected result: running the node by hand produces an output item with date and time fields, and the node shows a green check mark.

### Milestone 3: read the data

Do: add a node for your spreadsheet service, or an HTTP Request node if the data comes from an API. Connect it with credentials entered through n8n's credential screen, never pasted into a node field. Expected result: executing the node shows your rows as items you can inspect.

### Milestone 4: shape the message

Do: add an Edit Fields node and build the text with expressions that insert real values. If an expression gets awkward, use the Code node below. Expected result: one item containing a field called `message` with your sentence.

### Milestone 5: add the action, to yourself

Do: add a node that sends a message or email, and set the recipient to yourself. Expected result: the message arrives and looks right. Switch to the team only after a few clean runs.

### Milestone 6: run it whole, then publish

Do: run the full workflow once, then publish. Per the official tutorial, publishing is what makes a schedule run automatically. Expected result: every node green, one message delivered, and an execution entry you can open later.

```javascript
// Code node ("Run Once for All Items"): build the Monday message
// Field names are placeholders for your own data; check the Code node docs for your version.
const rows = $input.all();                 // all items from the previous node
if (rows.length === 0) {
  throw new Error("No rows found, check the sheet");  // fails loudly, triggers the error workflow
}
const latest = rows[rows.length - 1].json; // assumes the newest row is last
return [{ json: { message: `Sales this week: ${latest.orders} orders` } }];
```

## It did not work

Start from the symptom, then open the failing execution and read which node broke.

| Symptom | Likely cause | Check or fix |
| --- | --- | --- |
| Schedule never fires | Workflow not published | Publish it; a manual test run does not schedule anything |
| Fires at the wrong hour | Time zone mismatch | Check the workflow and instance time zone, especially after daylight-saving changes |
| Read node returns nothing | Wrong sheet, range or credentials | Execute the node alone and inspect its output |
| Message says "undefined" | Field name in the expression does not match the data | Open the previous node's output and copy the exact field name |
| Green run, empty message | Silent success: nothing validated the input | Add a check that throws, as in the Code node above |
| Two messages sent | A failed execution was re-run | Add a "sent" flag or an approval step before sending |

## Optional: add an AI step safely

Once the basic workflow runs, an AI step can summarise a long text, classify messages as urgent or normal, extract names and dates, or draft a reply for you to review. The official tutorial mentions an n8n assistant that can help describe a workflow in plain language. Self-hosted users may need their own AI provider account, so check the current setup instructions. Keep the step small and checkable: ask for a fixed format as in our [prompt engineering guide](@guide:prompt-engineering-guide), and put a human approval before anything that reaches customers. To see where automations turn into decision-making systems, read about [AI agents](@guide:agents).

An automation acts without you watching, so mistakes repeat. Start read-only, use test data, give credentials the least permission needed, add an approval before irreversible actions such as emailing a list, and never paste secrets into prompts or screenshots. Our guide to [using AI safely](@guide:safety) goes deeper, and the [MCP server tutorial](@guide:mcp-server-tutorial) covers giving an assistant tools through a standard protocol. Browse the [workflow templates](https://n8n.io/workflows/) for ideas, reading each one before you run it, and see the [best free AI tools](@guide:best-free-ai-tools) if budget is tight.

## Go deeper: make the workflow trustworthy

A first workflow that runs once proves little. The question is what happens in week nine, when the spreadsheet gets an empty row or the API times out.

### Error workflow, step by step

n8n documents a dedicated [error workflow](https://docs.n8n.io/flow-logic/error-handling) pattern. Create a new workflow whose first node is an **Error Trigger**, add a node that notifies you, and save it as "Error Handler". Open the workflow you want to watch, go to Options, then Settings, and set **Error workflow** to the handler. Save. When the monitored workflow fails, the handler runs, and one handler can serve many workflows. Per the docs, the data it receives includes the execution ID, error message and workflow name, and has a different shape if the trigger itself failed.

### Is the chore worth automating?

Assume 10 minutes a week by hand, 50 working weeks, and 2 hours to build and test. Hand work is about 500 minutes (8.3 hours) a year, so break-even is roughly 12 weeks, before maintenance. If you must also fix it monthly for 15 minutes, add 3 hours a year and break-even moves to about 19 weeks. These are assumptions to replace with your own numbers, not benchmarks.

### Credentials and scope

One shared admin credential for everything turns a small bug into a big one. Create one narrow credential per workflow where the service allows it.

**When this advice does NOT apply.** For a yearly chore, or one that needs judgment each time, a checklist beats automation. And if your use is client-facing, the license FAQ, not this article, decides what you may build.

Want a map of how simple automations turn into agents? Download the [AI agents checklist](@res:agents) and use it to decide which of your chores deserves a workflow first.

## Key takeaways

- n8n connects apps with a trigger followed by nodes, and every run is an execution you can inspect.
- Start with one small, rule-based chore and test each node before publishing.
- Send to yourself first; switch recipients only after clean runs.
- Cloud is faster to start; self-hosting gives control but adds maintenance and license rules.
- Add AI in small, checkable steps with a human approval before irreversible actions.

## FAQ

### Is n8n free?

The self-hosted Community edition is described by n8n as free under its Sustainable Use License, with limits on commercial use. The cloud product has its own plans and a trial. Check the current pricing and license pages before committing.

### Do I need to code to use n8n?

Not for simple workflows, since you connect nodes on a canvas. Some tasks use expressions or small code snippets, which are easier if you know a little programming, but many beginner workflows need none.

### Is n8n better than other automation tools?

It depends on your needs. n8n is popular for flexibility and the option to self-host, while other tools may be simpler for quick, no-maintenance setups. Test your own use case in each tool's free option, if available.

### Can I add ChatGPT or Claude to an n8n workflow?

Yes, workflows can include AI steps through available nodes or API connections, depending on the provider and your setup. You will usually need an account or API key for the AI service. Check n8n's current docs for supported integrations.

### What is the difference between an automation and an AI agent?

An automation follows steps you defined in advance. An AI agent decides some of its own steps toward a goal. Beginners should start with fixed workflows and add agent-like behaviour only with tight limits and approvals.
