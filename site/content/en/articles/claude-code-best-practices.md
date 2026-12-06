---
id: claude-code-best-practices
title: Claude Code Best Practices: Old Habits vs the Current Docs
seo_title: Claude Code Best Practices: Habits, Commands, Token Usage
description: Which Claude Code habits the official docs now retire, a CLAUDE.md habit checker in Python, verified commands and how to check token and context usage.
order: 249
category: agents-tools
tags: Claude Code|AI coding|API cost
tagkeys: claude-code|coding|cost
flow: Drop retired habits>Check CLAUDE.md with the script>Add a check Claude can run>Enforce hard rules>Watch /usage and /context
glance: Token usage=/usage (alias /cost)|Context map=/context|Hard rules=hooks and deny rules, not CLAUDE.md
anchors: Claude Code best practices|Claude Code how to check token usage|Claude Code habits|Claude Code commands
sources: Claude Code: best practices|https://code.claude.com/docs/en/best-practices;;Claude Code: manage costs|https://code.claude.com/docs/en/costs;;Claude Code: commands|https://code.claude.com/docs/en/commands;;Claude Code: CLI reference|https://code.claude.com/docs/en/cli-reference;;Claude Code overview|https://code.claude.com/docs/en/overview
related: claude-code, claude-md-project-setup, claude-api-errors-and-cost, claude-code-vs-codex-copilot, context, agent-cost
level: Intermediate
value: Maps each section of the official best-practices page to our existing guides, adds a stdlib CLAUDE.md habit checker with real output, and a command list checked against the official CLI and command references on 2026-12-06.
format: myth-vs-fact
opening: quote-from-docs
date: 2027-03-19
publish_at: 2027-03-19T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---
Anthropic's [best-practices page](https://code.claude.com/docs/en/best-practices) opens with a line that should change how you read old tips: in most cases "your first plain prompt in a fresh session already does the right thing". Yet many of us still type "think hard", write IMPORTANT in capitals, and paste our whole folder tree into `CLAUDE.md`. Those habits made sense a while ago. The current docs say several of them now cost tokens and help little.

This guide sorts the habits into keep and drop, using only the official docs as checked on 6 December 2026. It does not repeat the basics. For install and a first session, see our [Claude Code mini-project](@guide:claude-code). For a line-by-line `CLAUDE.md` repair, see [CLAUDE.md project setup](@guide:claude-md-project-setup). This page is the layer on top: habits, commands and how to see where your tokens go.

## Myth vs fact: seven habits the docs now retire

The best-practices page ends with a table of advice that "current models have made unnecessary". Here is our short version, with what to do instead.

| Old habit (myth) | What the docs say now (fact) | Do this instead |
| --- | --- | --- |
| Manage the context window aggressively | Most current models have a 1M-token window and compaction runs on its own | Still `/clear` between unrelated tasks, for focus and cost |
| Write IMPORTANT or ALL CAPS on rules | Plain wording is followed; heavy emphasis makes Claude over-apply the rule | Shorten the file, or turn an unbreakable rule into a hook or deny rule |
| Use subagents to save context | Running out is rarely the problem now, and each subagent costs extra tokens | Use them for parallel work, noisy output or a fresh reviewer |
| Delegate to a subagent for a better answer | Handing over the same task does not improve the answer | Ask a separate reviewer that never saw your reasoning |
| Type "think hard" or "be thorough" | These are ordinary text; effort is the real control | `/effort high` for tricky work, or `ultrathink` for one turn |
| Tell Claude to keep going, loop until done, don't be lazy | Current models carry on through an agreed task; such lines tend to cause over-work | Give it a check to pass; if it stops short, say `continue`, or use `/goal` or a `Stop` hook when no one watches |
| Describe your architecture in `CLAUDE.md` | Claude reads the repo itself | Write only what is not in the code |

The theme is simple. Older advice worked around model weaknesses. The current advice is to give Claude information it cannot see, a check it can run, and hard limits that do not depend on the model.

## The official page, mapped to our guides

The docs group their advice into a few sections. This table shows where each one is already covered on this site, so you can jump straight to the part you need.

| Docs section | Core advice | Where we cover it |
| --- | --- | --- |
| Deterministic and non-deterministic instructions | Prompts, `CLAUDE.md` and skills are guidance; hooks, deny rules and managed settings are enforced | Decision table in [CLAUDE.md project setup](@guide:claude-md-project-setup) |
| Tell Claude what it can't see | Specific prompts, a short `CLAUDE.md`, path rules, skills, connected tools | [CLAUDE.md setup](@guide:claude-md-project-setup), [agent skills](@guide:agent-skills), [MCP](@guide:mcp) |
| Give Claude a check to run | Tests, a build, a linter; ask for evidence, not "all tests pass" | Milestone 5 of the [mini-project](@guide:claude-code), [reviewing AI code](@guide:review-ai-code) |
| Enforce the rules that can't have exceptions | Hooks, permission rules and the sandbox | Milestone 6 of the [mini-project](@guide:claude-code), [API key safety](@guide:api-key-safety) |
| Change a default | Permission mode, model and effort, subagent cost, context cost | This page, sections below |
| Steer the session | `Esc`, `/rewind`, `/clear` after two failed corrections | This page; checkpoints do not replace [git](@guide:git-for-ai-coding) |
| Let Claude run without you | `claude -p`, turn and budget caps, schedules, worktrees | This page; cost model in [agent cost](@guide:agent-cost) |
| What you can stop doing | The retired habits | The myth vs fact table above |

One change worth knowing if you read our older guides: the docs now say new terminal and VS Code sessions start in auto mode, where a separate classifier model checks risky actions. `Shift+Tab` still cycles the permission modes, Manual included.

## Check your CLAUDE.md for retired habits

This script scans a `CLAUDE.md` for the habits above: emphasis, effort phrases, hard rules written as text, stack or file lists, and strings that look like secrets. It also warns if the file has no test or lint command, because the docs call that command the most useful line. It uses only the Python standard library. With no argument it checks a built-in sample.

```python
# Habit check for a CLAUDE.md, based on the Claude Code best-practices page
# (checked 2026-12-06). Run: python3 lint.py path/to/CLAUDE.md
# With no path it checks the SAMPLE below so you can see the output.
import re, sys

SAMPLE = """# My app
This repo uses React and a Node backend. Files: src/index.ts, src/app.tsx
IMPORTANT: ALWAYS run the tests!!!
Think hard and be thorough on every task.
Never read .env
Staging token: sk-EXAMPLE-not-a-real-key
"""

CHECKS = [
    (r"\b(IMPORTANT|ALWAYS|NEVER|MUST)\b|!!!",
     "emphasis: plain wording works; a rule that cannot bend belongs in a hook or deny rule"),
    (r"(?i)think (hard|harder)|be thorough",
     "effort phrase: use /effort instead of prompt wording"),
    (r"(?i)\bnever (read|edit|touch|push)\b",
     "hard rule as text: enforce it with permissions.deny or a hook"),
    (r"(?i)(uses|built with) (react|node|python|django|typescript)|files?:\s*\S+\.\w+",
     "layout/stack: Claude reads the repo itself; cut it"),
    (r"(?i)(sk-[a-z0-9-]{8,}|password\s*[:=]|token\s*:)",
     "possible secret: remove it from a file the model reads"),
]

def lint(text):
    lines = text.splitlines()
    found = []
    for n, line in enumerate(lines, 1):
        for pattern, advice in CHECKS:
            if re.search(pattern, line):
                found.append((n, advice))
    if len(lines) > 200:
        found.append((0, "%d lines: the memory guide suggests under 200" % len(lines)))
    if not re.search(r"(?i)\b(test|pytest|lint|typecheck|tsc)\b.*[`:]", text):
        found.append((0, "no test/lint command found: the most useful line is the check Claude can run"))
    return found

text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else SAMPLE
results = lint(text)
for n, advice in results:
    print(("line %d: " % n if n else "file:   ") + advice)
print("%d findings" % len(results))
```

Output in this run (macOS 26.5, Python 3.15.2):

```text
line 2: layout/stack: Claude reads the repo itself; cut it
line 3: emphasis: plain wording works; a rule that cannot bend belongs in a hook or deny rule
line 4: effort phrase: use /effort instead of prompt wording
line 5: hard rule as text: enforce it with permissions.deny or a hook
line 6: possible secret: remove it from a file the model reads
file:   no test/lint command found: the most useful line is the check Claude can run
6 findings
```

Run it on your own file with `python3 lint.py CLAUDE.md`. The patterns are our heuristics, not Anthropic's rules, so expect some false alarms. A line like "never push to main" may be a fine reminder if a deny rule also enforces it. Treat each finding as a question, not an order.

## How to check token and context usage

This is the part most people search for. All of it comes from the [costs page](https://code.claude.com/docs/en/costs) and the [commands reference](https://code.claude.com/docs/en/commands).

- **`/usage`** (aliases `/cost` and `/stats`). The Session block shows token usage and an estimated dollar cost, computed locally at list price. The docs say it is meant for API users. On Pro, Max, Ultra, Team and Enterprise plans you also see plan usage bars and a breakdown by skill, subagent, plugin and MCP server. Press `d` or `w` to switch between 24 hours and 7 days. Totals reset when `/clear` starts a new session.
- **Recommendations in `/usage`.** Each row covers a behavior behind at least 10% of recent usage, such as a long `CLAUDE.md` or frequent cache misses. The share says how much usage a row applies to, not how much a fix saves.
- **`/context`**. Shows current context usage as a colored grid, with suggestions for heavy tools and memory files. `/context all` lets you confirm that `CLAUDE.md` loaded.
- **The spinner count.** The number beside the spinner, like `↓ 5.5k tokens`, counts only output from the current turn. It does not include your context.
- **Status line.** You can configure it to show context window usage all the time (`/statusline`).
- **`/insights`**. Writes an HTML report on how you work across recent sessions on this machine. It uses tokens too.
- **Org level.** API users see spend on the Console Cost page; Team and Enterprise admins use the spend report in org analytics.

Two limits matter. The plan figures are approximate and come from local history, so usage on other devices or claude.ai is not included. And the dollar figure is an estimate, not an invoice.

## Command list, checked against the docs

We wanted to verify every command with `claude --help`. The CLI is not installed in the sandbox where this guide was written:

```sh
command -v claude || echo "claude: not installed in this sandbox"
```

```text
claude: not installed in this sandbox
```

So each entry below was checked against the official [CLI reference](https://code.claude.com/docs/en/cli-reference) and [commands page](https://code.claude.com/docs/en/commands) on 6 December 2026. Run `claude --help` on your own machine to confirm, since versions differ.

| Command | What it does (per the docs) |
| --- | --- |
| `claude -c` / `claude -r <name>` | Continue the latest conversation here / resume one by ID or name |
| `claude -p "query"` | Run once without the interactive UI, then exit |
| `claude -n <name>` | Name the session so `claude --resume <name>` finds it |
| `claude -w <name>` | Start in an isolated git worktree |
| `claude doctor` | Read-only install and settings diagnostics, outside a session |
| `--max-turns`, `--max-budget-usd` | Cap turns or estimated spend (print mode only) |
| `--permission-mode`, `--model`, `--effort` | Start with a chosen permission mode, model or effort level |
| `/clear [name]` | Start a new conversation with empty context |
| `/compact [instructions]` | Summarize the conversation to free context, with an optional focus |
| `/rewind` | Roll code and/or conversation back to a checkpoint |
| `/init`, `/memory` | Create a `CLAUDE.md`; edit memory files and auto memory |
| `/doctor`, `/doctor prompt-audit` | Setup checkup; audit instructions for stale or conflicting lines |
| `/model`, `/effort` | Switch model; set effort from `low` to `max` |
| `/permissions`, `/hooks`, `/mcp` | Manage rules, view hooks, manage MCP servers |
| `/btw` | Ask a side question without adding it to the history |

## Go deeper: defaults, cost and unattended runs

**The defaults.** Per the docs, a new session runs Claude Opus 5.5 at medium effort on most plans, delegates to subagents when it sees a reason, and compacts as the conversation grows. Raise effort for bugs in code you did not write or flaky tests. Lower it for quick back-and-forth. The docs warn that `max` tends to overthink ordinary tasks.

**Why long sessions cost more.** Every request resends the whole conversation, so a session holding three old tasks re-reads them on every turn of the fourth. That is discounted while the [prompt cache](@guide:caching) is warm. The docs give the cache about an hour on a subscription and five minutes on an API key. `/clear` costs nothing, while `/compact` is itself a large request. See [context windows](@guide:context) for the mechanics.

**Hard limits beat strong words.** If a `CLAUDE.md` line keeps being missed after you add emphasis, the docs say it probably belongs in a hook. Deny rules hold in every permission mode, including auto. Rules match tool calls, not intent: a deny on reading `.env` does not stop a script that opens the file. Turn on the sandbox for an OS-level limit.

**Before an unattended run**, the docs ask five questions: does it know what done looks like, can it check its work, what may it touch, what stops it, and who signs off. Our opinion: if you cannot answer the fourth with a number (`--max-turns 20`, a spend limit), do not leave it running.

## Pitfalls and when this does not apply

- **Copying old tips.** Advice from before current models may now waste tokens. Check the date on any tip, including ours.
- **Over-enforcing.** The docs warn that every hook and deny rule will sometimes fire wrongly. At forty rules, most are preferences.
- **Trusting "done".** Ask for the command and its output. Checkpoints do not track files changed only by Bash commands, so keep git.
- **Reading `/usage` as a bill.** It is a local estimate. Your plan page or Console is the record.
- **Managed settings.** In a company, admin policy can override your settings, and auto mode can be turned off. Then parts of this page do not apply.
- **Other surfaces.** The desktop app, web and IDE share the engine, but some commands differ. Check the docs for your surface.

## FAQ

### How do I check token usage in Claude Code?

Run `/usage` (or its alias `/cost`). API users see session tokens and an estimated cost. Subscribers also see plan usage bars and a breakdown of what uses the most. Use `/context` to see what fills the context window right now.

### Should I use /clear or /compact?

Use `/clear` when you switch to unrelated work; it is free. Use `/compact` with a focus when you need to keep going on the same task but the history is long. Remember that compacting reads the whole conversation.

### Does writing IMPORTANT in CLAUDE.md still help?

The docs say it probably will not. If a line is ignored, the file may be too long, or the rule may need a hook or deny rule instead.

### What does "think hard" do now?

It is ordinary prompt text. The docs name effort as the control: `/effort high` for a session, or `ultrathink` for one turn.

### Is this the same as the CLAUDE.md guide?

No. The [CLAUDE.md guide](@guide:claude-md-project-setup) repairs one file line by line. This page covers habits, commands and usage checks across a whole session. Keep the free [cheat sheet](@res:claude-code) beside your terminal.
