---
id: claude-md-project-setup
title: Claude Code CLAUDE.md Setup: A Practical Guide
description: Set up CLAUDE.md in Claude Code so it remembers your project rules every session. Learn where the file goes, what to write and what to avoid.
date: 2026-12-22
publish_at: 2026-12-22T14:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|Project setup
tagkeys: claude-code|claude-md|project-setup
flow: Run /init>Trim the draft>Add rules>Import files>Review often
glance: Best for=Repeated project instructions|Aim for=Short and specific|Remember=It is context, not enforcement
anchors: CLAUDE.md|Claude Code CLAUDE.md setup|CLAUDE.md file|Claude Code project setup
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, mcp-server-tutorial, ai-agents-examples
level: Intermediate
verified: 2026-12-02
value: A verifiable-rules CLAUDE.md template, a path-scoped rule file, and a decision table for what belongs in CLAUDE.md versus rules versus permissions or hooks, with a test to prove the file is actually followed.
---

By the fourth session on the same project, Dana noticed she was typing the same sentences again: "run the tests with this command", "we use tabs here", "never edit the generated folder", "the API lives in this directory". Each new session started from a blank page, so each one needed the same briefing. Then she wrote those sentences down once, in a file at the root of the project, and the repetition stopped.

That file is **CLAUDE.md**, and a good **Claude Code CLAUDE.md setup** is one of the highest-value, lowest-effort things you can do in a project. This guide explains what the file is, where it lives, how to create it, what belongs inside and what to leave out. Product behavior changes, so confirm details in the official [Claude Code memory documentation](https://code.claude.com/docs/en/memory).

## What CLAUDE.md is, and what it is not

According to the Claude Code docs, each session begins with a fresh context window, and CLAUDE.md files carry instructions across sessions. They are plain markdown files you write, and Claude reads them at the start of every session. If you are new to the tool itself, start with our [Claude Code beginner guide](@guide:claude-code) and the official [overview](https://code.claude.com/docs/en/overview).

Two points matter a lot:

- **It is context, not enforced configuration.** The docs say Claude treats these files as context. If you must block an action no matter what, they point to hooks instead of relying on written instructions.
- **Specific and concise works best.** The more precise your instructions, the more consistently they are followed.

CLAUDE.md is also different from auto memory, which is a separate feature where Claude writes its own notes. The docs summarize it simply: CLAUDE.md is what you write, auto memory is what Claude learns.

## Where the file goes

The docs describe several locations, each with a different scope:

| Scope | Typical location | Use for |
| --- | --- | --- |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team-shared project rules, shared through version control |
| User | `~/.claude/CLAUDE.md` | Your personal preferences across all projects |
| Local | `CLAUDE.local.md` in the project root | Private per-project notes, kept out of version control |
| Organization | A managed policy file | Company-wide standards set by IT |

Claude Code loads CLAUDE.md files from your working directory and the directories above it, and files in subdirectories load on demand when Claude works with files there. The files are combined rather than overriding each other. If you keep a local file, add it to your `.gitignore` so it is not committed.

## Step by step: create your first CLAUDE.md

1. **Open your project folder** in a terminal and start Claude Code.
2. **Run `/init`.** The docs say it analyzes your codebase and generates a starting file with build commands, test instructions and conventions it discovers. If a CLAUDE.md already exists, it suggests improvements rather than overwriting it.
3. **Read the draft critically.** Delete anything obvious or wrong.
4. **Add what Claude cannot guess.** These are your team's habits, hidden traps and decisions.
5. **Start a new session** and check that Claude follows the rules. Adjust wording where it does not.
6. **Commit the file** so teammates share it, and keep personal notes in the local file.

You can also edit the file by hand at any time. It is just markdown.

## What to write inside

The docs suggest adding to CLAUDE.md whatever you would otherwise re-explain. Good candidates:

- **Commands**: how to build, test, lint and run the project.
- **Conventions**: naming, formatting and structure that differ from defaults.
- **Architecture notes**: where key parts live and why.
- **Workflows**: how to open a branch, what to check before finishing.
- **Gotchas**: things that look wrong but are intentional.

A compact example:

```markdown
# Project notes

## Commands
- Test: `npm test`
- Lint: `npm run lint`

## Conventions
- Use TypeScript strict mode
- API handlers live in `src/api/`; do not edit `src/generated/`

## Before finishing
- Run tests and lint, then summarize what changed
```

Write instructions that can be verified. "Run the test command before finishing" is checkable; "write good code" is not.

## What to leave out

The docs recommend keeping each file short, targeting under about 200 lines, because longer files use more context and can reduce adherence. Leave out:

- **Things Claude can read from the code itself**, such as a list of every file.
- **Long explanations and tutorials.** Link or import them instead.
- **Contradictory rules.** If two instructions conflict, Claude may pick either one, so review them periodically.
- **Secrets.** Never put passwords, tokens or keys in a file that goes into version control.
- **Anything that must be guaranteed.** Use hooks or permissions for hard rules.

Keeping the file lean also protects your working memory budget, which our explainer on the [context window](@guide:context) covers in detail.

## Importing other files

CLAUDE.md can pull in other files with the `@path/to/file` syntax, for example to reference a README or a workflow guide. Imported files are expanded and loaded into context alongside the file that imports them, relative paths resolve from the importing file, and imports can nest up to a limited depth. The docs make an important point: imports help you organize a long file but do not reduce its context cost, because the imported content loads too. The docs also describe path-scoped rules in a `.claude/rules/` folder for instructions that only matter for certain files, which can keep the main file small.

If you ever need to mention a path without importing it, wrap it in backticks, as the docs describe.

## Keep it healthy over time

A CLAUDE.md file ages like documentation. A routine helps:

1. When you correct Claude on the same thing twice, add a line.
2. Once a month, delete rules that no longer apply.
3. Look for conflicts between the project file, your personal file and any subdirectory files.
4. Open `/memory` in a session to manage memory settings, and check the current docs for what else it offers and for any audit features.

Pair this with good prompting habits. Our guide to [writing better prompts](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide) help you decide which instructions belong in the file and which belong in a single request.

## How it fits with agents and tools

CLAUDE.md is a small piece of a bigger picture. Claude Code can act as an agent that reads files, runs commands and uses connected tools. Anthropic's article on [building effective agents](https://www.anthropic.com/research/building-effective-agents) recommends clear instructions and sensible limits, which is exactly what a project notes file provides. To extend what the tool can reach, read about the [Model Context Protocol](https://modelcontextprotocol.io) and our [MCP server tutorial](@guide:mcp-server-tutorial). For a broader view of what small agents look like in practice, see our piece on [AI agents examples](@guide:ai-agents-examples).

## Go deeper: rules, enforcement and a way to test your file

Put each instruction where it fits. This table follows what the [memory docs](https://code.claude.com/docs/en/memory) say about CLAUDE.md being context rather than enforcement.

| You want to... | Use | Why |
| --- | --- | --- |
| Share commands and conventions with the team | Project `CLAUDE.md` | Loaded every session, versioned in git |
| Apply rules only to some files | `.claude/rules/*.md` with a `paths` field | Loads only when Claude touches matching files, saving context |
| Keep personal sandbox URLs or test data | `CLAUDE.local.md`, gitignored | Private, same loading as CLAUDE.md |
| Guarantee something never happens | Permission rules or a hook | Enforced by the client, not by the model's judgment |

A starter template. Replace the angle-bracket parts and delete lines you cannot verify.

```markdown
# <Project name>
<!-- Maintainer note: block-level HTML comments are stripped before loading, so they cost no context -->

## Commands
- Install: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Rules
- Run tests and lint before saying a task is done.
- Do not edit `<src/generated/>`; regenerate with `<npm run codegen>`.
- Ask before adding a new dependency.

## More detail
@docs/architecture.md
```

A path-scoped rule, saved as `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Every endpoint validates input and returns the standard error shape.
```

To keep something out of reach, write a permission rule in `.claude/settings.json`. This example blocks reading a secrets file; check the permissions section of the official docs, reachable from the [overview](https://code.claude.com/docs/en/overview), for the current syntax before relying on it.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

How to test your file in ten minutes: start a fresh session, ask "What commands do you know for this project?" and check the answer against your file. Then give a task that should trigger one rule, such as editing a generated folder, and see whether Claude declines or asks. If a rule is ignored, make it shorter and more concrete before adding emphasis.

Pitfalls from practice:

- **Growing forever.** Every incident adds a line until nothing is followed. Prune monthly.
- **Hidden conflicts.** A parent folder's CLAUDE.md, your user file and a nested file are all combined. Contradictions make behavior arbitrary.
- **Imports as a trick.** An import loads the whole file, so it does not shrink the context cost.
- **Secrets in the file.** It is committed to git. Use environment variables or permission rules instead.
- **Cost.** A bigger file costs context in every session; our [tokens guide](@guide:tokens) explains why that adds up.

If your repository already has an `AGENTS.md`, the docs say Claude can read it when no CLAUDE.md exists, and a CLAUDE.md can import it to avoid duplicating rules. Details depend on your version, so check the docs.

**When this advice does NOT apply.** For a one-off script or a throwaway folder, a notes file is overkill; just state the task. And a note file never replaces tests, code review or permissions for anything risky.

Want a quick reference while you set up? Download our free [Claude Code cheat sheet](@res:claude-code) and keep the commands and setup steps beside your terminal.

## Key takeaways

- CLAUDE.md stores instructions Claude reads at the start of every session.
- Run `/init` to generate a draft, then trim it and add what is not obvious.
- Keep it short and specific, aiming for under about 200 lines.
- It guides behavior but does not enforce it; use hooks or permissions for hard rules.
- Use user, project and local files for different scopes, and keep secrets out.
- Review the file regularly to remove outdated or conflicting rules.

## FAQ

### What is CLAUDE.md in Claude Code?

It is a markdown file of instructions that Claude Code reads at the start of every session, so you do not have to repeat project rules, commands and conventions. It can exist at project, user, local and organization levels.

### Where should I put the CLAUDE.md file?

For a shared project file, use `./CLAUDE.md` or `./.claude/CLAUDE.md` in the project root and commit it. For personal preferences across projects, use `~/.claude/CLAUDE.md`. For private per-project notes, use a local file and add it to `.gitignore`.

### How long should a CLAUDE.md file be?

The official docs suggest staying under about 200 lines per file, because longer files consume more context and can reduce how well instructions are followed. Move rarely needed details into path-scoped rules or linked files.

### Does Claude always follow CLAUDE.md?

Not guaranteed. The file is treated as context rather than enforced configuration, so concrete and concise instructions work best. For actions that must never happen, use permissions or hooks instead of relying on text.

### Can I generate CLAUDE.md automatically?

Yes. Running `/init` makes Claude analyze your codebase and draft a starting file with commands and conventions it finds. Review and edit that draft, because it cannot know your team's unwritten rules.
