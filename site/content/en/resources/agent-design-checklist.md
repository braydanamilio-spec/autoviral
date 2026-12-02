---
id: agents
title: AI Agent Design Checklist (printable)
description: A checklist for choosing between a workflow and an agent, and for launching a first agent safely.
date: 2026-11-23
---

## Do I need an agent?

- [ ] A single prompt cannot do the job.
- [ ] The steps depend on what is found along the way (otherwise use a fixed workflow).
- [ ] The result can be checked by tests, rules or a human.

## Define the job

- [ ] One narrow goal with a clear finish line.
- [ ] Written instructions: goal, allowed tools, what to do when unsure.
- [ ] A rule for when to stop and ask a human.

## Tools

- [ ] Start with read-only tools: search, read, list.
- [ ] Each tool has a clear name, description and small, focused action.
- [ ] Error messages explain what to try next.
- [ ] Write, send and delete tools are added last, if at all.

## Limits and safety

- [ ] Maximum steps, token budget and timeout set.
- [ ] Human approval for anything irreversible or costly.
- [ ] Text from web pages and emails is treated as data, not instructions.
- [ ] Minimum access to files, accounts and secrets.
- [ ] Full log of tool calls and results.

## Test and improve

- [ ] 10 to 20 real examples with expected outcomes.
- [ ] Track success rate, cost per run and failure types.
- [ ] Improve tools and instructions before choosing a bigger model.

## Loop

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
