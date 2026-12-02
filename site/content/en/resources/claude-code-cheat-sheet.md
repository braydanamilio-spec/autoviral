---
id: claude-code
title: Claude Code Beginner Cheat-Sheet (printable)
description: First-session steps, common slash commands, safe habits and a prompt pattern for coding tasks.
date: 2026-11-24
---

## First session

- [ ] Project is in a Git repository and committed.
- [ ] I installed Claude Code using the official, current instructions.
- [ ] I started it from the project folder with `claude`.
- [ ] I asked for a read-only overview of the project first.
- [ ] I ran `/init` and edited the generated CLAUDE.md.
- [ ] I made one small change and reviewed the diff.

## Commands (type `/help` for the current list)

| Command | Use |
| --- | --- |
| `/help` | List commands |
| `/init` | Create a starting CLAUDE.md |
| `/clear` | Start fresh for a new task |
| `/compact` | Summarize a long session |
| `/model` | Pick a model |

## Prompt pattern for code

```
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

For big jobs add: "Propose a plan first. Do not edit anything yet."

## Safety

- [ ] Commit before big changes; use a branch for experiments.
- [ ] Read every command before approving, especially delete, sudo and installs.
- [ ] No secrets in files the tool can read; use environment variables.
- [ ] Run the tests and read `git diff` before committing.
- [ ] Be careful with untrusted text from issues and web pages.

## Keep context lean

- [ ] `/clear` between unrelated tasks.
- [ ] `/compact` when a long task has bulky history.
- [ ] Keep CLAUDE.md short and accurate.

Commands and features change. The official documentation is the source of truth.
