---
id: automation
title: First Automation Planner: A Filled-In Example You Can Copy
description: Plan your first AI automation in one page. See the planner filled in for a real example, with time saved, the prompt, the safety rules and the test plan.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: ai automation | workflow planning | first automation | n8n | email automation | ai prompt template
value: A planner filled in end to end for one concrete automation, with a time-saved calculation, a working prompt and a test plan you can adapt.
image: /img/resources/first-automation-planner.svg
image_alt: The first automation planner filled in for a shop inbox: goal, trigger, input, AI step, output and owner, all drafts only with human review.
---

A good first automation saves about 40 minutes a week, touches no money and never sends anything by itself. This page shows the planner filled in for one example, so you can see what "good" looks like before you fill in your own.

![The planner filled in for a shop inbox|Example: label and draft replies, drafts only, a human reviews.](/img/resources/first-automation-planner.svg)

## The example: a shop inbox

Dana runs a small online bakery. A shared inbox gets about 25 emails a week, mostly "Where is my order?", "Can I change the date?" and now and then a complaint. She spends about 2 minutes on each: read, decide the type, write a reply. That is about 50 minutes a week.

**Assumptions, stated so you can change them:** 25 emails a week, 2 minutes each by hand, 10 minutes a week to review drafts. Time saved: 50 minus 10 = about 40 minutes a week. If your volume is 5 emails, the saving is small and this is not a good first project.

This example is invented for teaching. Your numbers will differ.

## Step 1: describe it (filled in)

| Field | Dana's answer |
| --- | --- |
| Goal (one sentence) | Label each incoming shop email and save a draft reply, so I spend about 40 minutes less a week. |
| Trigger (what starts it, how often) | A new email arrives in the shared inbox; about 25 a week. |
| Input (exact data received) | Subject line and body text. No attachments. No payment details. |
| AI step (what it should do) | Pick one label (order, complaint, other) and write a short draft in a friendly tone. |
| Output (where the result goes) | A label on the email and a saved draft in the inbox. Nothing is sent. |
| Owner (who reviews) | Dana, every morning; she also checks 10 sample emails each week. |

**Why this works.** Each cell is specific enough that a stranger could build it. If a cell is vague, such as "handle customer emails," the build will be vague too. To verify: hand the table to a friend and ask them to explain what happens when an email arrives. If they guess wrong, rewrite the cell.

## Step 2: is it a good first task? (scored)

| Test | Dana's check |
| --- | --- |
| I do it at least weekly. | Yes, daily. |
| It takes only a few minutes by hand. | Yes, 2 minutes each. |
| A mistake is easy to spot and cheap to fix. | Yes: a wrong label shows at once, and drafts are not sent. |
| I can describe what a good result looks like. | Yes: right label, polite, correct about what the email asks. |
| It is mostly text: summarize, label, draft or extract. | Yes. |
| It does not spend money, delete data or message customers automatically. | Yes: drafts only. |

Six yeses, so it passes. A "no" is a signal, not a ban. If it fails the last test, redesign it (for example, draft instead of send) until it passes.

## Step 3: the prompt (filled in)

A good prompt states the role and task, lists the rules including what to do when unsure, fixes the output format, and includes only the data needed.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Notice three choices. The "needs-attention" label gives the model a safe exit instead of guessing. The fixed two-line format lets a later step read the result reliably. And only subject and body go in: no customer address book, no order database.

## Step 4: safety (filled in)

- **Drafts, not sends.** Dana's tool saves drafts to the inbox. A person presses send.
- **Minimum permissions.** The connection can read the shared inbox and create drafts. It cannot send, delete or open other folders.
- **Secrets in secure settings.** The API key sits in the tool's credential store, not in the prompt or workflow notes.
- **Privacy checked.** Dana read the data and privacy documentation of the AI provider and the automation tool, and chose the training setting on purpose. Customer names and addresses are real personal data. If you handle other people's data, see [Safe AI use](@res:safety).
- **Usage limits.** A monthly spending cap and a limit on runs per day stop a loop from running up a bill.

## Step 5: test (filled in)

| Test input | What Dana expects |
| --- | --- |
| 10 sample emails from last month (names removed) | Labels match her own labels on at least 8 of 10 |
| An empty email body | Label "needs-attention", no draft |
| A 3,000-word forwarded thread | No crash; either a label or "needs-attention" |
| An email in another language | A sensible label or "needs-attention" |
| An email asking for a refund of 500 | Label "complaint" and a draft that makes no promise |

Then she turns on error notifications, makes sure failed items land in a "needs attention" label, and starts with a handful of real emails, not all of them. The "8 of 10" bar is her own choice for a low-stakes draft task. Pick yours before you test, so you do not move the goalposts.

## Step 6: review (filled in)

Every week Dana reads 10 random emails with their labels and drafts. If more than two are wrong, she changes the prompt or pauses the workflow. She also keeps a short written note of the manual process: where emails are, how she labels them, and her standard replies. If the tool breaks, she is not stuck.

## Common mistakes

- **Starting too big.** A first project that sends, pays or deletes will teach you the hard way. Start with drafts.
- **Vague input.** "The customer's message" is not a field. Name the exact data.
- **No exit for the model.** Without "if unsure, say so," it will guess.
- **Testing only with perfect data.** Real inputs are empty, long, rude and odd.

## Go deeper

Treat the workflow as a pipeline of steps, only one of which is an AI step. Put deterministic work (routing, filters, formatting) in ordinary code, and keep the model for the language task. Anthropic's guidance on building agents makes the same point: prefer simple, composable workflows over complex autonomous systems until you have shown you need more.

Two habits pay off early. Validate the model's output before using it: if the label is not an allowed value, send the item to the "needs attention" list. And log each run (label, time, outcome) so you can measure the error rate. In n8n, error workflows can notify you of failed runs.

**Where this does not fit.** If the email contains regulated data, if a wrong draft could harm someone, or if volume is under a few items a week, a manual process or a template reply is better. Not everything needs AI.

## FAQ

### Do I need to code to build this?

No. Visual tools such as n8n, Zapier or Make can run a trigger, an AI step and a draft action. Our [n8n tutorial](@guide:n8n-tutorial-beginners) shows one.

### When should I let it send automatically?

Only after weeks of accurate drafts, for low-risk message types, with a rate limit and an easy way to stop it. Many teams never need to.

## Sources

Last verified: 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (Anthropic documentation)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (n8n documentation)](https://docs.n8n.io/flow-logic/error-handling/)

## Related

- [AI automation for beginners](@guide:automation)
- [n8n tutorial for beginners](@guide:n8n-tutorial-beginners)
- [Automate email with AI and n8n](@guide:automate-email-with-n8n)
- [Safe AI use checklist](@res:safety)
- [Write better prompts](@guide:prompts)

## Printable checklist {#print}

### Step 1: Describe it

| Field | Your answer |
| --- | --- |
| Goal (one sentence) | |
| Trigger (what starts it, how often) | |
| Input (exact data received) | |
| AI step (what it should do) | |
| Output (where the result goes) | |
| Owner (who reviews) | |

### Step 2: Is it a good first task?

- [ ] I do it at least weekly.
- [ ] It takes only a few minutes by hand.
- [ ] A mistake is easy to spot and cheap to fix.
- [ ] I can describe what a good result looks like.
- [ ] It is mostly text: summarize, label, draft or extract.
- [ ] It does not spend money, delete data or message customers automatically.

### Step 3: Write the AI prompt

- [ ] Role and task are stated.
- [ ] Rules are listed, including "if unsure, say so."
- [ ] The output format is fixed (for example, named fields).
- [ ] Only the needed data is included.

### Step 4: Safety

- [ ] Results are saved as drafts or sent for approval.
- [ ] Each connection has minimum permissions.
- [ ] Passwords and keys are stored in secure settings.
- [ ] I checked the privacy settings of every tool involved.
- [ ] Usage limits are set.

### Step 5: Test

- [ ] Ran with sample data, not live data.
- [ ] Tried normal, empty, very long and unusual inputs.
- [ ] Error notifications are on.
- [ ] Failed items go to a "needs attention" list.
- [ ] Started with a handful of real items.

### Step 6: Review

- [ ] I will check a sample of outputs every week.
- [ ] I kept the manual process written down as a backup.
