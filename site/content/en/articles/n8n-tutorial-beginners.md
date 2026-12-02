---
id: n8n-tutorial-beginners
title: n8n Tutorial for Beginners: Build Your First Workflow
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
related: agents, safety, best-free-ai-tools, prompt-engineering-guide
level: Beginner
value: An error-workflow setup, a fail-loudly Code node snippet and a stated-assumptions break-even calculation for deciding whether a chore is worth automating.
verified: 2026-12-02
---

Every Monday morning Lena opens a spreadsheet, copies the newest row of sales numbers, pastes it into a message and sends it to her team. It takes ten minutes. It is also exactly the kind of job she forgets when she is busy, and a reminder to do it is already one more thing on her list. One afternoon she decides to stop doing it by hand and builds a small workflow that does it for her.

This **n8n tutorial for beginners** shows how that kind of workflow is put together. You will learn what n8n is, the three ideas you need (triggers, nodes and executions), how a first workflow is built, where AI fits in, and what to check about security and licensing before you rely on it.

## What n8n is and when it makes sense

n8n is a workflow automation tool. You connect apps and services as building blocks on a canvas, and the workflow runs by itself when something happens or at a set time. It can be used in the cloud or self-hosted. Self-hosting means you run it on your own computer or server.

It is a good fit when:

- you repeat the same steps between apps every day or week
- the steps follow clear rules ("if the value is above a limit, send an alert")
- you want to add an AI step, such as summarising or classifying text, in the middle of an otherwise predictable process

It is a poor fit when the task needs constant human judgment, or when it happens once a year. A small script or doing it by hand may be faster.

## The three ideas you need

### Triggers: what starts the workflow

A trigger is the first node. It could be a time schedule, a form submission, an incoming webhook or a chat message. The official [first workflow tutorial](https://docs.n8n.io/build-your-first-workflow) uses a Schedule Trigger that runs every morning, and notes that other trigger types exist.

### Nodes: what each step does

Each node does one job: fetch data, change data, send a message, write to a table. Nodes are connected left to right, and the data from one node becomes the input of the next. That tutorial uses an HTTP Request node to fetch information, an Edit Fields node to build a short text with expressions, and a data table node to save a row.

### Executions: what happened when it ran

Every run is recorded as an execution. You can test a single node or the whole workflow, and the tutorial notes that successful nodes show green check marks. When something fails, the execution tells you which node broke, which makes fixing much easier than guessing.

## Cloud or self-hosted?

| Option | Good for | Things to know |
| --- | --- | --- |
| Cloud | Fastest start, no server to manage | The official tutorial mentions a free trial; check current pricing and limits |
| Self-hosted | Learning, personal projects, control over your data | You manage updates, backups, security and uptime |

n8n describes its Community edition as free for self-hosting under the Sustainable Use License, with some limits on commercial use. The [license FAQ](https://docs.n8n.io/n8n-community-license/community-license/license-faq) explains that building automations for clients on your own instance can be fine, but letting clients create or edit workflows themselves, or hosting n8n as a service, is restricted. Read it before you use n8n in anything you sell, and check the [Community edition features](https://docs.n8n.io/deploy/host-n8n/community-edition-features/) page to see what is and is not included. Feature lists and plans change.

## Build Lena's first workflow

Here is a generic version of the Monday task. The exact buttons may differ as the product evolves, so use the official tutorial as your guide.

1. **Write the chore as plain steps.** "Every Monday at 8, read the newest row of the sales sheet, write a short message, send it to the team."
2. **Add a trigger.** Choose a Schedule Trigger and set the day and time. Check the time zone setting.
3. **Add a node to read the data.** Use a node for your spreadsheet service, or an HTTP Request node if the data comes from an API. Connect it with your own credentials, entered through n8n's credential screen rather than pasted into a node field.
4. **Shape the data.** Use an Edit Fields node to build the message text, for example "Sales this week: 42 orders", using expressions to insert real values. The number here is only an illustration.
5. **Add the action.** Add a node that sends a message or email, or saves a record.
6. **Test step by step.** Run each node, inspect the data it outputs and fix problems before moving on.
7. **Run the whole workflow once.** Confirm the message arrives and looks right.
8. **Publish it.** Per the official tutorial, publishing is what makes a schedule run automatically.

Tip: start with a test recipient, such as yourself, and switch to the team only after a few clean runs.

## Where AI fits in

Once the basic workflow runs, an AI step can add value in the middle. Good beginner uses include:

- summarising a long text into three bullet points
- classifying incoming messages as "urgent" or "normal"
- extracting names and dates from messy notes
- drafting a reply for you to review

The official tutorial mentions an n8n assistant that can help you describe a workflow in plain language, and that approving each step is part of the process. Self-hosted users may need to configure their own AI provider account, so check the current setup instructions.

Keep the AI step small and checkable. Ask for a fixed format, as described in our [prompt engineering guide](@guide:prompt-engineering-guide), and make a human approve anything that goes to customers. If you want to see how automations grow into systems that make decisions, read about [AI agents](@guide:agents).

## Safety habits for automations

An automation acts without you watching, so mistakes repeat quickly.

- **Start read-only.** Reading data is safer than deleting or sending it.
- **Use a test dataset.** Do not point your first run at real customer records.
- **Limit credentials.** Use accounts with the least permissions needed.
- **Add an approval step** before anything irreversible, such as emailing a list.
- **Never paste secrets into prompts or shared screenshots.**
- **Check what data leaves your system**, especially when a step sends text to an outside AI service.

Our guide to [using AI safely](@guide:safety) goes deeper on these habits. If you later want to give an assistant tools through a standard protocol, see our [MCP server tutorial](@guide:mcp-server-tutorial).

## Next steps once the first workflow works

- Browse the [workflow templates](https://n8n.io/workflows/) for ideas, and read each template before running it.
- Add basic error handling so you hear about failures.
- Document what the workflow does in one paragraph so a colleague, or future you, understands it.
- If you are choosing tools on a tight budget, compare options in our list of the [best free AI tools](@guide:best-free-ai-tools).

## Go deeper: make the workflow trustworthy

A first workflow that runs once proves little. The question is what happens in week nine when the spreadsheet gets an empty row or the API times out.

### Error handling, step by step

n8n documents a dedicated [error workflow](https://docs.n8n.io/flow-logic/error-handling) pattern:

1. Create a new workflow whose first node is an **Error Trigger**, add a node that notifies you, and save it as "Error Handler".
2. Open the workflow you want to watch, go to Options, then Settings, and set **Error workflow** to the handler.
3. Save. When the monitored workflow fails, the handler runs, and one handler can serve many workflows.

Per the docs, the data it receives includes the execution ID, error message and workflow name, and has a different shape if the trigger itself failed.

### A small Code node for the shaping step

If an expression gets awkward, a Code node in "Run Once for All Items" mode can build the message. Field names are placeholders for your own data, and the item format is described in n8n's Code node docs, so check it for your version.

```javascript
// Code node: build the Monday message from the sheet rows
const rows = $input.all();                 // all items from the previous node
if (rows.length === 0) {
  throw new Error("No rows found, check the sheet");  // fails loudly, triggers the error workflow
}
const latest = rows[rows.length - 1].json; // assumes the newest row is last
return [{ json: { message: `Sales this week: ${latest.orders} orders` } }];
```

### Stated-assumptions calculation

Is the chore worth automating? Assume 10 minutes a week by hand, 50 working weeks, and 2 hours to build and test. Hand work is about 500 minutes (8.3 hours) a year, so the break-even is roughly 12 weeks, before maintenance. If you must also fix it monthly for 15 minutes, add 3 hours a year and break-even moves to about 19 weeks. These are your numbers to replace, not benchmarks.

### Failure modes

- **Silent success.** A workflow that sends an empty message still shows green. Validate inputs and fail on purpose.
- **Wrong time zone.** Schedules run in the zone you set; check it after daylight-saving changes.
- **Duplicate runs.** Re-running a failed execution can send twice. Add an approval or a "sent" flag.
- **Credential sprawl.** One shared admin credential for everything turns a small bug into a big one.

**When this advice does NOT apply.** For a yearly chore, or one that needs judgment each time, a checklist beats automation. And if your use is client-facing, the license FAQ, not this article, decides what you may build.

Want a map of how simple automations turn into agents? Download the [AI agents checklist](@res:agents) and use it to decide which of your chores deserves a workflow first.

## Key takeaways

- n8n connects apps with a trigger followed by nodes, and every run is an execution you can inspect.
- Start with one small, rule-based chore and test each node before publishing.
- Cloud is faster to start; self-hosting gives control but adds maintenance and license rules.
- Add AI in small, checkable steps and keep a human approval before irreversible actions.
- Read the license FAQ before using n8n in anything you sell to clients.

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
