---
id: claude-md-project-setup
title: Claude Code CLAUDE.md Setup: A Practical Guide
description: Set up CLAUDE.md in Claude Code so it remembers your project rules every session. Learn where the file goes, what to write and what to avoid.
date: 2027-01-07
publish_at: 2027-01-07T14:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|Project setup
tagkeys: claude-code|claude-md|project-setup
flow: Run /init>Trim the draft>Add rules>Import files>Review often
glance: Best for=Repeated project instructions|Aim for=Short and specific|Remember=It is context, not enforcement
anchors: CLAUDE.md|Claude Code CLAUDE.md setup|CLAUDE.md file|Claude Code project setup
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Intermediate
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: A verifiable-rules CLAUDE.md template, a path-scoped rule file, and a decision table for what belongs in CLAUDE.md versus rules versus permissions or hooks, with a test to prove the file is actually followed.
---

The Claude Code docs suggest keeping each CLAUDE.md under about 200 lines, because longer files use more context and can reduce how well instructions are followed ([memory docs](https://code.claude.com/docs/en/memory)). Most files that break that limit do not fail because of one big mistake. They fail through dozens of small, reasonable-looking lines.

So instead of another overview, this is a teardown. Below is one realistic file, labelled **example** (we wrote it for this article; it is not from a real project). We take it apart line by line, then show the repaired version. If you are new to the tool, start with our [Claude Code beginner guide](@guide:claude-code) and the official [overview](https://code.claude.com/docs/en/overview).

## The example: a CLAUDE.md that looks fine and is not

```markdown
# My App
This is a web app. It uses TypeScript and React and a Node backend.
We love clean code. Write good code and be careful.
The project has these files: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 more lines)
Always use tabs. Never use tabs. (see style guide)
Tests: npm test
The db password is hunter2 for staging.
Please don't touch the generated folder, it is really important!!!
For auth, see the long essay below.
(180 lines of pasted auth design essay)
```

Nothing here is malicious. Each line was added by someone with a good reason. Now the dissection.

## Line by line: what is wrong and why

| Example line | Problem | Why it hurts |
| --- | --- | --- |
| "It uses TypeScript and React and a Node backend." | Claude can read this from the code | Costs context, adds no information |
| "Write good code and be careful." | Not verifiable | Nobody, including Claude, can tell whether it was followed |
| A list of every file | Duplicates the repository | Goes stale; the docs say the `/doctor` trim cuts directory layouts and other content Claude can derive from the codebase |
| "Always use tabs. Never use tabs." | Contradiction | The docs warn Claude may pick either one |
| "db password is hunter2" | Secret in a committed file | It lands in version control; use environment variables or permission rules |
| "Please don't touch the generated folder!!!" | A hard rule written as text | The docs treat CLAUDE.md as context, not enforcement |
| "(180 lines of essay)" | Long explanation inline | Pushes the file past the 200-line guide; link or import instead |

Two facts from the docs explain most of the table. First, CLAUDE.md is **context, not enforced configuration**; for actions that must never happen they point to hooks and permissions. Second, **specific and concise works best**: the more precise the instruction, the more consistently it is followed. Our explainer on the [context window](@guide:context) shows why every extra line has a cost, and the [tokens guide](@guide:tokens) explains why that cost repeats in every session.

### After: the repaired file

```markdown
# <Project name>
<!-- Maintainer note: block-level HTML comments are stripped before loading, so they cost no context -->

## Commands
- Install: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Rules
- Run tests and lint before saying a task is done.
- Do not edit `<src/generated/>`; regenerate with `<npm run codegen>`.
- Ask before adding a new dependency.
- Use TypeScript strict mode; API handlers live in `src/api/`.

## More detail
@docs/architecture.md
```

Every surviving line is checkable ("did the tests run?"), is something Claude cannot guess, or points to a longer file. Replace the angle-bracket parts and delete any line you cannot verify.

Imports are not a free pass. The `@path/to/file` syntax expands the imported file into context alongside the importing file, so, as the docs make clear, it helps organization but does not reduce context cost. Wrap a path in backticks if you only want to mention it.

### Where each fixed line should live

Several lines in the example were really in the wrong place. This table follows the memory docs.

| You want to... | Use | Why |
| --- | --- | --- |
| Share commands and conventions with the team | Project `CLAUDE.md` (`./CLAUDE.md` or `./.claude/CLAUDE.md`) | Loaded every session, versioned in git |
| Keep personal preferences across all projects | `~/.claude/CLAUDE.md` | Applies everywhere |
| Keep personal sandbox URLs or test data | `CLAUDE.local.md`, gitignored | Private, same loading as CLAUDE.md |
| Set company-wide standards | A managed policy file | Set by IT |
| Apply rules only to some files | `.claude/rules/*.md` with a `paths` field | Loads only when Claude touches matching files |
| Guarantee something never happens | Permission rule or a hook | Enforced by the client, not by model judgment |

Files from your working directory and the directories above it load at session start, and subdirectory files load on demand. They are combined rather than overriding each other, so a parent file, your user file and a nested file can quietly contradict one another.

A path-scoped rule, saved as `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Every endpoint validates input and returns the standard error shape.
```

And the permission rule that replaces "please don't touch it!!!". This blocks reading a secrets file; check the permissions section of the official docs, reachable from the [overview](https://code.claude.com/docs/en/overview), for current syntax before relying on it.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Do it on your own file

1. Open your project in a terminal and start Claude Code.
2. Run `/init`. Per the docs it analyzes the codebase and drafts commands and conventions; if a CLAUDE.md exists it suggests improvements instead of overwriting.
3. Apply the teardown table to the draft: delete the obvious, resolve contradictions, remove secrets.
4. Add what Claude cannot guess: team habits, hidden traps, intentional oddities.
5. Test it. Start a fresh session and ask "What commands do you know for this project?" Then give a task that should trigger one rule, such as editing the generated folder, and see whether Claude declines or asks. If a rule is ignored, make it shorter and more concrete before adding emphasis.
6. Commit the file; keep private notes in the local file and add it to `.gitignore`.

Keep it healthy: when you correct Claude on the same thing twice, add a line; once a month delete rules that no longer apply; open `/memory` to manage memory settings. CLAUDE.md is also different from auto memory: CLAUDE.md is what you write, auto memory is what Claude learns. Pair the file with good prompting habits from [writing better prompts](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide).

## For the curious: agents, AGENTS.md and limits

Claude Code can act as an agent that reads files, runs commands and uses connected tools. Anthropic's article on [building effective agents](https://www.anthropic.com/research/building-effective-agents) recommends clear instructions and sensible limits, which is what a project notes file provides. To extend what the tool can reach, read about the [Model Context Protocol](https://modelcontextprotocol.io) and our [MCP server tutorial](@guide:mcp-server-tutorial); for small agents in practice see [AI agents examples](@guide:ai-agents-examples). If your repository already has an `AGENTS.md`, the docs say Claude can read it when no CLAUDE.md exists, and a CLAUDE.md can import it to avoid duplicate rules. Details depend on your version, so check the docs.

**When this does NOT apply.** For a one-off script or a throwaway folder, a notes file is overkill; just state the task. A notes file never replaces tests, code review or permissions for anything risky.

Want a quick reference while you tidy your file? Download our free [Claude Code cheat sheet](@res:claude-code) and keep the commands and setup steps beside your terminal.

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
