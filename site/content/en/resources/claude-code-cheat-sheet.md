---
id: claude-code
title: Claude Code First Session: Annotated Walkthrough and Cheat Sheet
description: An annotated first Claude Code session with real commands and slash commands, safe habits, a prompt pattern for coding tasks and a printable checklist.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | slash commands | cli | beginners | coding workflow
value: A line-by-line annotated first session, with every command checked against the official Claude Code docs, plus a prompt pattern and safety habits.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: Annotated terminal session showing claude, an overview question, a plan, a diff review and a commit
---

Your first Claude Code session can be done in about ten minutes, and most of the value comes from five moves: start in a clean Git repo, ask a read-only question, plan before editing, make one small change, and read the diff. This page walks through one example session line by line, then collects the commands and habits on a cheat sheet. Commands and features change, so every command here was checked against the official docs on 2026-12-02.

![Annotated first session: claude, overview question, /init, plan, small change, /diff, commit|One session in six moves, each explained below.](/img/resources/claude-code-cheat-sheet.svg)

## Before the session

You need a terminal, a project, and a Claude subscription, Console account or supported cloud provider. The quickstart in the docs lists the install commands for each system. On macOS, Linux and WSL the native installer is:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

If `claude --version` prints a version number followed by `(Claude Code)`, it worked. If your shell says the command is not found, the install folder is not on your PATH; the docs have a fix. Always prefer the current official instructions over any copy, including this one.

Then make sure the project is a Git repository with a clean commit. That is your undo button.

```bash
cd ~/projects/shop-api
git status
```

## The annotated session

This is an **illustrative** session. The replies are condensed paraphrases, not a real recording, and your output will differ. The commands, though, are real. Lines starting with `>` are what you type inside Claude Code. Lines starting with `#` are our notes.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

What each move buys you:

1. **`claude`**. Starts a session in the current folder. Variants from the docs: `claude "task"` starts with a prompt, `claude -p "query"` runs once and exits, `claude -c` continues the latest conversation in this directory, `claude -r` resumes a previous one.
2. **Read-only questions.** The docs' own first examples are "what does this project do?" and "explain the folder structure." If the answer is wrong, your CLAUDE.md or folder structure is the real problem.
3. **`/init`.** Per the commands reference, it initializes the project with a CLAUDE.md guide. CLAUDE.md is instructions you write for Claude; it is loaded each session. Keep it short and accurate.
4. **`/plan`.** Enters plan mode from the prompt, with an optional description. Use it for big or risky jobs.
5. **The prompt pattern.** Five labelled lines remove most guesswork.
6. **`/diff` and tests.** Claude saying "done" is not proof. The docs' best-practices page puts it plainly: give Claude a check to run. Your tests are that check.

## The prompt pattern

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

For big jobs add: "Propose a plan first. Do not edit anything yet." The docs' tip is the same in spirit: be specific. "Fix the login bug where users see a blank screen after entering wrong credentials" beats "fix the bug."

## Commands cheat sheet

| Command | What it does (per the commands reference) |
| --- | --- |
| `/help` | Shows available commands |
| `/init` | Initializes the project with a CLAUDE.md guide |
| `/plan [description]` | Enters plan mode, optionally with a task |
| `/diff` | Reviews working-tree changes, including Claude's edits |
| `/context` | Shows current context usage as a colored grid |
| `/compact [instructions]` | Summarizes the conversation to free up context |
| `/clear` | Starts a new conversation with empty context |
| `/resume [session]` | Resumes a conversation by ID or name, or opens the picker |
| `/rewind` | Rewinds the conversation and/or code to an earlier point |
| `/model [model]` | Switches the model and saves it as default for new sessions |
| `/memory` | Edits CLAUDE.md files and auto memory settings |
| `/permissions` | Manages allow, ask and deny rules for tools |

Type `/` to see everything available to you; the list depends on your version, plugins and skills. Shortcuts from the quickstart: Tab completes, up-arrow recalls history, `Shift+Tab` cycles permission modes.

## Safety habits

- **Commit first, branch for experiments.** Then any bad edit is one `git restore` away. `/rewind` can also roll back conversation and code checkpoints.
- **Know your permission mode.** The best-practices page says new terminal sessions start in auto mode, where a classifier approves routine actions and blocks risky ones; your organization may change that. Press `Shift+Tab` to see or change the mode. Put your "never" rules in deny rules, not in a hope: use `/permissions`.
- **Read commands before approving**, especially delete, `sudo` and installs, when you are asked.
- **No secrets in files Claude can read.** Use environment variables and keep real keys out of the repo.
- **Be careful with untrusted text.** Issues, web pages and pasted logs can contain instructions aimed at the AI. Treat them as data.
- **Run the tests and read `git diff` before committing.**

## Common mistakes

- Starting in a dirty repo, then not knowing which changes are Claude's.
- Editing a huge CLAUDE.md that nobody keeps accurate.
- Asking for "fix everything" instead of one small change.
- Never clearing context between unrelated tasks, so old details leak into new answers.

## Go deeper

**Context is the budget.** Each session begins with a fresh context window. Use `/context` to see usage, `/compact` to summarize a long job (you can pass focus instructions), and `/clear` between unrelated tasks. The docs say conversations are also compacted automatically before the window fills, so manual compaction is for steering what is kept.

**CLAUDE.md versus auto memory.** CLAUDE.md is yours: coding standards, workflows, architecture. Auto memory is notes Claude writes itself from your corrections. See the memory docs for scopes and load limits, and our [CLAUDE.md setup guide](@guide:claude-md-project-setup).

**Rules that cannot have exceptions** belong in deny rules, sandboxing or hooks, not in prompts. A model's judgment can be wrong; the docs say so about auto mode itself.

**Where this advice does not apply.** This page covers the terminal CLI. Desktop, web and IDE versions differ in layout. Also, plans, availability and defaults vary by account and organization.

## FAQ

### Do I need to know Git first?
Enough to commit and look at a diff. Commit before you start so you can undo, and ask Claude to explain any Git command you do not understand.

### What is the difference between `/clear` and `/compact`?
`/clear` starts a new conversation with empty context. `/compact` keeps the same conversation but summarizes it to free space. Use `/clear` between unrelated tasks, `/compact` inside one long task.

### How do I get back a conversation I cleared?
Use `/resume`, or start with `claude -r`. `claude -c` continues the most recent conversation in the current directory.

### Is it safe to let it run commands?
It depends on the permission mode and your deny rules. Read what you are asked to approve, keep secrets out of reach, and review the diff and tests before you commit.

### Why does my command list differ from this page?
Commands vary by version, platform, plan, plugins and skills. Type `/help` or `/` in your session for the real list.

## Sources

Last verified: 2026-12-02.

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Related

- [Claude Code guide](@guide:claude-code)
- [CLAUDE.md project setup](@guide:claude-md-project-setup)
- [Context windows explained](@guide:context)
- [Choosing an AI model](@guide:choosing-an-ai-model)
- [MCP explained](@guide:mcp)

## Printable checklist {#print}

### First session

- [ ] Project is in a Git repository and committed.
- [ ] I installed Claude Code using the official, current instructions.
- [ ] I started it from the project folder with `claude`.
- [ ] I asked for a read-only overview of the project first.
- [ ] I ran `/init` and edited the generated CLAUDE.md.
- [ ] I made one small change and reviewed the diff.

### Commands (type `/help` for the current list)

| Command | Use |
| --- | --- |
| `/help` | List commands |
| `/init` | Create a starting CLAUDE.md |
| `/clear` | Start fresh for a new task |
| `/compact` | Summarize a long session |
| `/model` | Pick a model |

### Prompt pattern for code

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

For big jobs add: "Propose a plan first. Do not edit anything yet."

### Safety

- [ ] Commit before big changes; use a branch for experiments.
- [ ] Read every command before approving, especially delete, sudo and installs.
- [ ] No secrets in files the tool can read; use environment variables.
- [ ] Run the tests and read `git diff` before committing.
- [ ] Be careful with untrusted text from issues and web pages.

### Keep context lean

- [ ] `/clear` between unrelated tasks.
- [ ] `/compact` when a long task has bulky history.
- [ ] Keep CLAUDE.md short and accurate.

Commands and features change. The official documentation is the source of truth.
