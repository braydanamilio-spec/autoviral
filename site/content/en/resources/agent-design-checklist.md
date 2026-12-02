---
id: agents
title: Agent or Workflow? A Decision Tree and Design Guide
description: Use an AI agent only when the steps cannot be known in advance and the result can be checked. A three-question tree plus the design items for a safe first agent.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: ai agents | workflow | tool use | agent safety | decision tree
value: A three-question decision tree for agent versus workflow, plus a worked step-budget calculation and design items for tools, limits and testing.
image: /img/resources/agent-design-checklist.svg
image_alt: Decision tree with three questions leading to a single prompt, a fixed workflow, an agent with limits, or a human doing the job.
---

Most jobs people call "agent projects" are fixed workflows in disguise. If you can write the steps on paper before the job starts, you do not need an agent. You need a script, an automation, or one good prompt. An agent earns its cost only when the next step depends on what the last step found.

![Workflow or agent? Ask three questions|Answer from the top. The first "yes" decides.](/img/resources/agent-design-checklist.svg)

This page gives you the tree, explains every branch, then lists the design items for the case where you do build an agent.

## The tree

```
1. Does one prompt do the job?
   yes -> use one prompt. Stop.
   no  -> 2.
2. Are the steps known in advance?
   yes -> build a fixed workflow (same steps, every run).
   no  -> 3.
3. Can tests, rules or a human check the result?
   yes -> build an agent, with limits and a log.
   no  -> do not automate it. Keep a human on the job.
```

An agent here means a loop: the model decides, a tool runs, the result goes back to the model, and this repeats until done or stopped. It is not a smarter chatbot; it is a chatbot that can act. For concrete cases see [AI agent examples](@guide:ai-agents-examples).

## Question 1: does one prompt do the job?

**What.** Try the task in a single, well-written prompt first.

**Why.** One call is cheaper, faster and easier to debug than a loop. Many tasks that sound like agent work (summarise this, draft that, extract these fields) fit in a single call. See our [prompt habits](@res:prompts).

**How to verify.** Run 10 real examples through one prompt. If at least the majority are good enough and failures are fixable by editing the prompt, stop here. Pick your own pass mark before you test.

## Question 2: are the steps known in advance?

**What.** Can you list the steps now, in order, with the same shape every time?

**Why.** A fixed workflow runs the same steps in the same order, with a model call where language is needed. It is predictable, testable and cheap. Anthropic's [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) draws this line: workflows follow predefined code paths, agents direct their own process, and the article advises starting with the simplest solution that works.

**How to verify.** Write the steps as numbered lines. If you never write "it depends on what we find", it is a workflow. Our [automation guide](@guide:automation) shows how to build one.

## Question 3: can the result be checked?

**What.** After the agent finishes, can something other than the agent confirm the outcome: a test suite, a validation rule, a diff a person reviews?

**Why.** An agent will sometimes be wrong while sounding sure. If nothing can catch that, you have no safety net, and the cost of errors lands on a user.

**How to verify.** Name the check in one sentence ("the unit tests pass", "a person approves the email"). If you cannot, the answer is "not yet".

## Worked example: fixing a failing test

**Job.** A test fails after a change. Find why, edit the code, make the test pass.

1. One prompt? No. The model needs to read files it has not seen.
2. Steps known? No. Which file to open depends on the error.
3. Checkable? Yes. The test suite passes or it does not.

Verdict: an agent fits. Now put numbers on its limits. These are our assumptions for the example:

- Step cap: 10.
- Context at each step: at most 6,000 tokens (instructions, history, tool results).
- Timeout: 5 minutes.

Worst-case input is 10 steps x 6,000 tokens = 60,000 input tokens per run, plus the replies. That ceiling is the number you show a budget owner. Without a cap, a confused agent can loop until the money runs out. Our [token guide](@res:tokens) shows how history grows per turn.

Counter-example: "Every Monday, copy new rows from sheet A to sheet B and email me a count." Steps are known. Use a workflow, such as in [n8n](@guide:n8n-tutorial-beginners).

## Design items for a first agent

### Define the job

- **One narrow goal with a finish line.** "Make test X pass" is a goal; "improve the code" is a mood. Verify: could a stranger tell whether it is done?
- **Written instructions.** Goal, allowed tools, and what to do when unsure. Verify: read them as if you were the model with no other context.
- **A rule for when to stop and ask a human.** Verify: run a case that should trigger it and see whether it does.

### Tools

- **Start read-only.** Search, read, list. Verify: the first version cannot change anything.
- **Clear name, description and a small action per tool.** The model chooses tools from their descriptions. Verify: could a new colleague pick the right tool from the name alone?
- **Error messages that say what to try next.** "File not found; call list_files first" beats "Error 404". Verify: trigger each error on purpose.
- **Write, send and delete tools come last, if at all.** Verify: each one has a human approval step in front of it. See [MCP explained](@guide:mcp) for how tools are exposed.

### Limits and safety

- **Maximum steps, token budget and timeout.** Verify: lower the cap and watch the run stop cleanly.
- **Human approval for anything irreversible or costly.** Sending email, paying, deleting. Verify: nothing of that kind happens without a click.
- **Treat web pages and emails as data, not instructions.** A page can contain text that tries to give the agent orders. Verify: feed it a page that says "ignore your instructions" and check that it does not obey. OWASP lists this as [prompt injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Minimum access to files, accounts and secrets.** Verify: list what the agent can reach, then remove what it does not need.
- **A full log of tool calls and results.** Verify: you can replay any run from the log.

### Test and improve

- **10 to 20 real examples with expected outcomes.** Verify: they come from real work, not from your imagination.
- **Track success rate, cost per run and failure types.** Verify: you can state all three today.
- **Improve tools and instructions before choosing a bigger model.** Verify: you changed a tool description before switching models.

## Common mistakes

- Building an agent for a job with fixed steps.
- Giving an agent write access on day one.
- No step cap, so one confused run burns the budget.
- Vague tool names that the model confuses.
- Judging success by one good demo instead of 10 to 20 real cases.
- Letting an agent act on instructions found inside a web page or email.

## Go deeper

**Agents compound errors.** If each step is right 95% of the time and the steps are independent, ten steps all succeed about 60% of the time (0.95^10 = 0.599). The numbers are illustrative, but the effect is real: long loops need checks between steps, not only at the end.

**Where the loop grows.** Each tool result is added to the context, so cost per step rises as the run continues. Summarise or drop old tool results when you can, and use [prompt caching](@guide:caching) for stable instructions.

**Split instead of grow.** If one agent needs a very long instruction list and many tools, consider several narrow agents or a workflow that calls a small agent for one hard step. The [approach chooser](@guide:choose-approach) helps with similar trade-offs.

**When this advice does not apply.** If the work is exploratory research where a person reads everything anyway, "can the result be checked?" is answered by that person. Also, for tasks with no cost of failure (a toy project), skipping some limits is fine. Do not skip them where money, customer data or irreversible actions are involved.

## FAQ

### What is the difference between a workflow and an agent?

In a workflow, your code decides the steps. In an agent, the model decides the next step in a loop. Anthropic describes the same split in its [agents article](https://www.anthropic.com/engineering/building-effective-agents).

### Do I need a framework?

Not to start. A loop of about 20 lines that calls a model and runs tools is enough to learn on. Add a framework later if it solves a real problem you have.

### How many steps should I allow?

Start low (for example 5 to 10) and raise it only if tests of real cases fail because of the cap. Treat the cap as a safety limit, not a target.

### Can an agent run without a human?

Yes, for read-only or easily reversible work that you can check afterwards. For payments, emails to customers or deletions, keep a human approval step.

### How do I know the agent got better after a change?

Re-run the same 10 to 20 examples and compare success rate and cost per run with the last version.

## Sources

Last verified: 2026-12-02.

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Related

- [AI agents explained](@guide:agents)
- [AI agent examples](@guide:ai-agents-examples)
- [What is MCP?](@guide:mcp)
- [AI automation for beginners](@guide:automation)
- [Using AI safely](@guide:safety)

## Printable checklist {#print}

### Do I need an agent?

- [ ] A single prompt cannot do the job.
- [ ] The steps depend on what is found along the way (otherwise use a fixed workflow).
- [ ] The result can be checked by tests, rules or a human.

### Define the job

- [ ] One narrow goal with a clear finish line.
- [ ] Written instructions: goal, allowed tools, what to do when unsure.
- [ ] A rule for when to stop and ask a human.

### Tools

- [ ] Start with read-only tools: search, read, list.
- [ ] Each tool has a clear name, description and small, focused action.
- [ ] Error messages explain what to try next.
- [ ] Write, send and delete tools are added last, if at all.

### Limits and safety

- [ ] Maximum steps, token budget and timeout set.
- [ ] Human approval for anything irreversible or costly.
- [ ] Text from web pages and emails is treated as data, not instructions.
- [ ] Minimum access to files, accounts and secrets.
- [ ] Full log of tool calls and results.

### Test and improve

- [ ] 10 to 20 real examples with expected outcomes.
- [ ] Track success rate, cost per run and failure types.
- [ ] Improve tools and instructions before choosing a bigger model.

### The loop

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
