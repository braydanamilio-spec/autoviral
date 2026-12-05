---
id: agent-skills
title: What Are Agent Skills? How to Write Your First SKILL.md
seo_title: What Are Agent Skills? Write Your First SKILL.md
description: Agent skills are folders of instructions an AI agent loads only when needed. See the SKILL.md format, fix a weak draft, check it in Python and test it.
order: 243
category: agents-tools
tags: agent skills|SKILL.md|AI agents
tagkeys: agent-skills|skill-md|ai-agents
flow: Spot a repeated task>Write the description>Write the steps>Check the file>Test triggering
glance: A skill is=a folder with SKILL.md|Required=name and description|Loaded=in stages, only when needed
anchors: what are agent skills|how to write a SKILL.md|agent skills tutorial|Claude skills
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Intermediate
value: A line-by-line repair of a weak SKILL.md, a runnable stdlib checker for the frontmatter rules, and a should-trigger and should-not-trigger test table.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

A prompt tells a model what to do **this time**. An agent skill is a saved procedure the agent can pick up **whenever a matching task appears**. Concretely, a skill is a folder with a file called `SKILL.md`: a short name and description at the top, then instructions in Markdown, plus optional scripts and reference files. The agent sees the name and description first and opens the rest only when the task calls for it.

The format was developed by Anthropic and released as an [open standard](https://agentskills.io/home) that a number of agent products support. Support for individual features varies, so check your tool's documentation.

## What is inside a skill

The [specification](https://agentskills.io/specification) requires only `SKILL.md`. The other folders are conventions:

```text
weekly-report/
├── SKILL.md        required: metadata and instructions
├── scripts/        optional: code the agent can run
├── references/     optional: documents read on demand
└── assets/         optional: templates and other files
```

Loading happens in stages, which the docs call progressive disclosure:

| Stage | What is loaded | When |
| --- | --- | --- |
| Discovery | `name` and `description` | At startup, for every skill |
| Activation | The body of `SKILL.md` | When the task matches |
| Execution | Referenced files and scripts | Only as needed |

This keeps the [context window](@guide:context) free until a skill is relevant. The specification recommends keeping the main file under 500 lines and moving detail into separate files.

## Skill, project file, MCP server or prompt?

| You need | Reach for |
| --- | --- |
| A one-off request | A normal [well-written prompt](@guide:prompts) |
| Facts and rules that apply to every session | A project file such as [CLAUDE.md](@guide:claude-md-project-setup) |
| A multi-step procedure used now and then | A skill |
| Access to an external system or data | A tool or an [MCP server](@guide:mcp) |
| Something that must happen every single time | Code or a hook, not wording |

The [Claude Code docs](https://code.claude.com/docs/en/skills) make the second line concrete: create a skill when you keep pasting the same procedure into chat, or when a section of CLAUDE.md has grown from a fact into a procedure. A skill and an MCP server can work together: the server provides the action, the skill explains how your team uses it.

## Teardown: a weak draft

This is an example written for the article, not a real project's file.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** breaks the format. A name has at most 64 characters, uses lowercase letters, numbers and hyphens, does not start or end with a hyphen, has no double hyphen, and must match the folder name. Claude's platform also [reserves the words](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) "claude" and "anthropic".

**`description: Helps with reports.`** is valid but useless. This line is what the agent compares with your request. It should say what the skill does **and when to use it**, with words people would really type. It may be up to 1024 characters. Anthropic's [authoring guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) says to write it in the third person.

**The body** only points elsewhere, and the referenced file does not exist in the example. A reader of the file learns no steps, no limits and no output shape.

## The repaired version

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

What changed, and why:

- The description now names the task and the phrases that should trigger it.
- The steps are in order and say what to do when input is missing.
- The rules state limits, including no sending.
- The output has a shape you can check.

The authoring guide also asks you to assume the model is already capable. Do not explain what a report is. Write what it could not know: your headings, your limits, your exceptions.

## Check the file with Python

Save this as `check_skill.py` and run `python3 check_skill.py`. It uses only the standard library. It reads single-line `key: value` fields, so it is a quick lint and not a YAML parser. It is also stricter than the specification about letters, accepting only a to z.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

It prints:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

The "Use when" test is our own habit check, not a rule of the format. For a fuller format check, the specification points to its `skills-ref` reference library.

## Where to put it

In Claude Code, the documented locations are `~/.claude/skills/<skill-name>/SKILL.md` for your own projects and `.claude/skills/<skill-name>/SKILL.md` inside a repository, which you can commit to share. You can let the agent pick the skill or type `/skill-name`. Locations may change and other products differ. Anthropic's overview also notes that custom skills do not sync between claude.ai, the API and Claude Code. If you are new to the tool, begin with the [Claude Code beginner guide](@guide:claude-code).

## Test that it triggers

Open a fresh session so your earlier chat cannot help, then try:

| You type | Should the skill load? |
| --- | --- |
| "Write my weekly report from these notes" | Yes |
| "Summarize what I finished this week" | Yes |
| "Summarize this research paper" | No |
| "What is a status code?" | No |

If it does not load, add the words you actually used to the description and confirm the file is in a loaded location with the frontmatter on line 1. If it loads too often, narrow the description. In Claude Code, a skill with side effects can set `disable-model-invocation: true` so that only you can start it.

Triggering is half the test. Compare the output with and without the skill on the same few inputs. The method in [LLM evaluation for beginners](@guide:llm-eval) works here.

## Safety before you install one

A skill is instructions plus, possibly, code. Treat installing one like installing software.

- Use skills you wrote or that come from a source you trust.
- Read every file, scripts included, for network calls or file access that the purpose does not explain.
- Be wary of skills that fetch content from outside, which can carry [injected instructions](@guide:prompt-injection).
- Do not put passwords or keys in skill files.
- Review pre-approved tools carefully; the `allowed-tools` field is marked experimental in the specification. In Claude Code, a skill inside a repository can use it to run tools without asking you, so check before you work in someone else's repository.
- Look for lines starting with `!` followed by a command, or code blocks opened with three backticks and `!`. Claude Code can run these before the model reads the skill.

The habits in [reviewing AI-written code](@guide:review-ai-code) apply to bundled scripts. For a one-page reference on the tool itself, see the [Claude Code cheat sheet](@res:claude-code).

## Go deeper

**Write test cases early.** Anthropic suggests running the task without a skill first, noting where it fails, building a few test scenarios and then writing only enough to close those gaps.

**Keep references one level deep.** Link supporting files directly from `SKILL.md`. Chains of files pointing to files may be read only partly.

**Use scripts for fragile steps.** A tested script behaves the same each time, and only its output needs to enter context. Say clearly whether the agent should run a script or just read it.

**Mind the environment.** A script that works on your laptop may fail elsewhere. The overview says skills on the Claude API have no network access and cannot install packages at run time.

## Frequently asked questions

### Do I need to code to write a skill?

No. A skill can be a single Markdown file. Scripts are optional.

### Is a skill the same as an agent?

No. The [agent](@guide:agents) is the thing that plans and acts. A skill is knowledge and steps it can load.

### Will a skill always be followed?

No. It is guidance to a model, and the agent may fail to load it or may not follow every line. Enforce hard limits with permissions or code.

### Will my skill work in other tools?

The basic `SKILL.md` format is shared, but extra fields, locations and available tools differ. Test it in each product you plan to use.
