---
id: claude-code
title: Claude Code for Beginners: A First-Session Guide
description: What Claude Code is, how to install and start it, the commands and habits that matter most, and how to stay safe while it edits your files.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
---

Claude Code is Anthropic's coding assistant that runs in your terminal. Unlike a chat window where you copy and paste code back and forth, it can **read your project, edit files, run commands and tests**, and explain what it did, while asking your permission for actions that matter. This guide covers what you need for a calm, productive first session. Features and commands evolve, so treat the official documentation as the source of truth and use this article as a map.

## What Claude Code is, and is not

Claude Code is an [AI agent](/guides/ai-agents-explained/) specialized for software work. You describe a goal in plain language, and it decides which files to open, what to change and which commands to run, looping until it thinks the job is done.

It is good at:

- explaining an unfamiliar codebase
- fixing a bug when you describe the symptom
- adding a small feature or writing tests
- repetitive refactors across many files
- drafting commit messages and documentation

It is **not** a guarantee of correct code. Treat its output the way you would treat work from a fast junior colleague: useful, often right, and always worth reviewing.

## Before you start

You will need:

1. **A computer with a terminal** (macOS, Linux, or Windows with a supported setup).
2. **A project folder**, ideally under version control with Git, so every change is easy to review and undo.
3. **An Anthropic account or compatible access** that includes Claude Code. Plans, limits and supported options change, so check the current documentation for what is included.

Using Git is the single best safety net. Commit before you begin, and you can always compare or revert.

## Installing and starting

The installation method is documented on Anthropic's official Claude Code pages and has changed over time, with options such as a native installer and an npm package. Follow the current instructions there rather than copying commands from a blog post. After installing, the basic start is:

```
cd path/to/your-project
claude
```

The first run walks you through signing in. After that you see a prompt where you type requests in normal language.

## Your first session, step by step

### 1. Ask it to explain the project

Start read-only. Try: "Give me an overview of this project: what it does, how it is organized and how to run it." This teaches you how Claude Code reads files and shows whether it understands your codebase.

### 2. Run `/init`

The `/init` command analyzes the project and creates a file named **CLAUDE.md**. This file is the project's standing instructions: how to build and test, coding conventions, folders that matter, and rules such as "never edit generated files". Claude Code reads it at the start of sessions, so it works like persistent notes. Review and edit it. Short, accurate notes beat long ones.

### 3. Make one small change

Ask for something low-risk: "Add a unit test for the function that parses dates" or "Rename this variable across the project." Watch what it proposes.

### 4. Review the permission prompts

Claude Code asks before editing files or running commands, unless you have allowed them. Read each request. You can approve once, approve for the session, or decline and explain what you want instead. Be most careful with commands that delete, install packages, change system settings or touch the network.

### 5. Check the result yourself

Run the tests. Read the diff with `git diff`. Ask Claude to explain anything you do not understand. If the change is wrong, say specifically what is wrong.

## Commands worth learning first

Commands are typed with a leading slash. The exact list changes between versions, so type `/help` to see what your version offers. These are commonly useful:

| Command | What it is for |
| --- | --- |
| `/help` | Shows available commands |
| `/init` | Creates a starting CLAUDE.md for the project |
| `/clear` | Clears the conversation so a new task starts clean |
| `/compact` | Summarizes the conversation to free up space |
| `/model` | Chooses which model to use |

Your terminal may also let you switch into a **plan mode**, where Claude proposes a plan and waits for your approval before changing anything. This is excellent for larger tasks. Check the documentation for the current keyboard shortcut and behavior.

## Prompts that work well

Everything from our [prompt guide](/guides/write-better-prompts/) applies. For code, add:

- **The goal and the symptom**: "Login fails with a 500 error when the email has a plus sign."
- **How to verify**: "Run the tests in `tests/auth` after the change."
- **Boundaries**: "Do not change the public API" or "Only touch files in `src/billing`."
- **Reference files**: mention the relevant file names so it does not have to search blindly.

For big tasks, ask for a plan first: "Propose a plan with the files you would change. Do not edit anything yet."

## Managing context and cost

Claude Code works inside a [context window](/guides/context-window-explained/), and long sessions fill it with file contents, command output and earlier messages. Usage is also counted in [tokens](/guides/what-are-tokens/) against your plan or API bill. Habits that help:

- Use `/clear` when you switch to an unrelated task.
- Use `/compact` when a long task is still going but the history is bulky.
- Keep CLAUDE.md concise, since it is loaded often. The systems behind such tools rely on [prompt caching](/guides/prompt-caching-explained/) to keep repeated context affordable, so stable project notes help.
- Ask for focused work on specific files instead of "improve everything".

## Safety checklist

- Work in a Git repository and commit before big changes.
- Do not store secrets such as API keys in files the tool can read, unless you are comfortable with that. Use environment variables and a secrets manager, and add secret files to your ignore list.
- Read commands before approving them, especially anything with `rm`, `sudo`, `curl | sh` or package installs.
- Try risky experiments in a separate branch or a throwaway copy of the project.
- Be careful when the tool reads untrusted content, such as issues or web pages, since they can contain text that tries to steer it.
- Review every diff before you commit or deploy.

## Common beginner mistakes

1. **Asking for too much at once.** Break work into small, testable steps.
2. **Skipping CLAUDE.md.** Without notes, you repeat the same instructions every session.
3. **Approving everything without reading.** The prompts are your control point.
4. **Not running tests.** The assistant may say it works. Verify.
5. **Never starting fresh.** Long, tangled sessions drift. Clear and restate the goal.

## Key takeaways

- Claude Code is a terminal agent that reads, edits and runs code with your permission.
- Use Git, start read-only, run `/init`, and make small changes first.
- Learn `/help`, `/clear`, `/compact`, `/model`, and try plan mode for bigger jobs.
- Context and tokens are a budget. Keep sessions focused.
- Always review diffs and test results yourself.

Download the free cheat-sheet below to keep the essentials beside your terminal.

## FAQ

### Do I need to know how to code to use Claude Code?

Basic familiarity helps a lot, because you must judge whether changes are correct and safe. Beginners can use it to learn by asking for explanations, but should keep changes small and reviewed.

### Is Claude Code free?

Access depends on Anthropic's current plans and API pricing, which change. Check the official site for what is included and for usage limits.

### Can Claude Code break my project?

It can make mistakes like any tool. Version control, permission prompts and running tests are your protection. Commit before big changes so you can revert.

### What is CLAUDE.md?

A plain text file in your project that holds instructions and notes for Claude Code, such as how to run tests and which conventions to follow. You can edit it like any document.

### How is it different from a chatbot that writes code?

A chatbot gives you text to copy. Claude Code operates inside your project: it reads files, makes edits, runs commands and checks results in a loop, asking permission along the way.
