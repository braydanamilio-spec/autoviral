---
id: claude-code
title: Claude Code Mini-Project: Your First Safe Session
description: A mini-project of under an hour that takes you from install to a reviewed, tested change with Claude Code, with milestones, permissions and a fix-it section.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
format: mini-project
opening: generic-you-situation
value: A bill-splitting exercise with a checkable answer (including a fake fix that passes the examples), a CLAUDE.md template, permission rules and what those rules do not stop.
verified: 2026-12-04
updated: 2026-12-11
code_test: run
sources: Claude Code: Quickstart|https://code.claude.com/docs/en/quickstart;;Claude Code: Memory (CLAUDE.md)|https://code.claude.com/docs/en/memory;;Claude Code: Configure permissions|https://code.claude.com/docs/en/permissions;;Claude Code: Commands|https://code.claude.com/docs/en/commands
ai_review: 0235efbb5aa29426 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-11
---

You have a terminal open and a folder of code you only half understand. You have heard a coding assistant can read the project, change files and run the tests for you, and you would like to try it without risking your work. This mini-project is built for that moment. In under an hour you will install Claude Code, let it explain a project, add one small tested change, and review the result yourself. Features and commands evolve, so treat the official documentation as the source of truth and this page as a map.

**What you will build:** one small, tested change in a throwaway Git repository, plus a short CLAUDE.md and two permission rules.

**Time:** 30 to 60 minutes. **You need:** a terminal (macOS, Linux, or Windows with a supported setup), Git, and an account that includes Claude Code. According to the [quickstart](https://code.claude.com/docs/en/quickstart), that means a Claude subscription (Pro, Max, Ultra, Team or Enterprise), a Claude Console account, or a supported cloud provider. Plans and limits change, so check the current page.

## The build, milestone by milestone

### Milestone 0: make a safe sandbox (5 min)

Use a small project you do not mind breaking: a copy of a side project, or a new folder with one function and one test. Put it under Git and commit, so every change is easy to review and undo.

```
git status          # should say: nothing to commit, working tree clean
git switch -c claude-trial
```

**Expected result:** a clean working tree on a new branch. If `git status` shows changes, commit or stash them first.

### Milestone 1: install and start (10 min)

As of 2026-12-04 the [quickstart](https://code.claude.com/docs/en/quickstart) lists a native installer as recommended for macOS, Linux and WSL (`curl -fsSL https://claude.ai/install.sh | bash`), plus Homebrew, WinGet and Windows variants. Commands change, so confirm on that page before copying. Note that `curl | bash` runs a remote script, so read it first if your policy requires.

```
claude --version
cd path/to/your-project
claude
```

**Expected result:** a version number prints, and the first run walks you through signing in, then shows a prompt where you type requests in normal language.

### Milestone 2: read-only tour (5 min)

Ask: "Give me an overview of this project: what it does, how it is organized and how to run it." You are testing whether it understands your codebase, and learning how it reads files. Nothing should change on disk.

**Expected result:** a plain-language summary. Confirm with `git status` that the tree is still clean.

### Milestone 3: create CLAUDE.md (5 min)

Run `/init`. It analyzes the project and writes a **CLAUDE.md** with build and test commands, conventions and folders that matter. Open it and cut anything wrong or vague. Anthropic's [memory docs](https://code.claude.com/docs/en/memory) say it is treated as context, not enforcement, and suggest keeping each file under about 200 lines. A starting shape (placeholders in brackets):

```markdown
# Project notes
## Commands
- Test: [your test command]
- Lint: [your lint command]
## Rules
- Never edit [generated folder]/
- Ask before adding dependencies
```

**Expected result:** a short CLAUDE.md in the project root with a command that really runs your tests.

### Milestone 4: one small change, with a plan (10 min)

Pick something low-risk: "Add a unit test for the function that parses dates." Start by asking for a plan: "Propose a plan with the files you would change. Do not edit anything yet." Your terminal may offer a plan mode where Claude proposes and waits for approval; press `Shift+Tab` to cycle permission modes, per the quickstart. Then approve.

A good prompt has four parts: the goal and symptom ("Login fails with a 500 error when the email has a plus sign"), how to verify ("Run the tests in `tests/auth`"), boundaries ("Only touch files in `src/billing`") and the relevant file names. More in our [prompt guide](@guide:prompts).

For each permission prompt, read the request. You can approve once, decline and say what you want instead, or, where offered, choose not to be asked again. The [permissions docs](https://code.claude.com/docs/en/permissions) say that choice is saved permanently for a Bash command in that repository, but lasts only until the session ends for file edits. Be most careful with commands that delete, install packages, change system settings or touch the network.

**Expected result:** a plan you understood, then a small diff touching only the files you expected.

### Milestone 5: verify it yourself (5 min)

```
git diff
[your test command]
```

Read the diff. Run the tests yourself rather than trusting "tests pass". Ask Claude to explain anything you do not understand. If it is wrong, say specifically what is wrong.

**Expected result:** the tests pass in your own terminal, and you can explain every changed line. Then `git commit` on your trial branch.

### Milestone 6: lock in two rules (5 min)

The [permissions docs](https://code.claude.com/docs/en/permissions) describe allow, ask and deny rules, checked in the order deny, ask, allow, so a deny always wins. An example based on the docs' own syntax (file location and keys can change, so check the docs):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Put the `*` after the subcommand: the docs warn that `Bash(git * main)` also matches git options you did not intend.

**Expected result:** routine commands stop prompting, while `git push origin main` and reading `.env` with the file tools are blocked.

**This is not a firewall.** The permissions docs say Bash rules match command text: `Bash(git push *)` does not stop `git -C . push origin main`. A `Read` deny rule also cannot stop a Python or Node script that opens the file itself. For operating-system level limits, the docs point to sandboxing.

## A kata with an answer key: catch the fix that only looks right

No project to practice on? Use this one. A function splits an amount in cents between several people and loses the remainder: 100 split three ways gives three shares of 33. Save `split_v1` to a file, commit it, then ask Claude Code:

```
split_v1 must return one share per person, shares must add up to the total,
and no two shares may differ by more than 1. Test many totals and group sizes,
not individual examples. Only edit this file.
```

We ran the script below. All three versions are hand-written, **not Claude output**: the original, a "fix" patched to the example, and a correct one.

```python
def split_v1(total, people):          # original, buggy
    return [round(total / people)] * people

def split_v2(total, people):          # "fix" patched to the example
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):          # real fix
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 examples:", "pass" if examples else "fail", "| failing cases:", bad, "/", 501 * 12)
```

```
v1 | 2 examples: fail | failing cases: 4452 / 6012
v2 | 2 examples: pass | failing cases: 4451 / 6012
v3 | 2 examples: pass | failing cases: 0 / 6012
```

Look at `v2`. It passes both examples and is still wrong across a large part of the input range. If you only supply examples and ask whether tests pass, you cannot tell `v2` from `v3`. State the **properties** instead, then paste whatever Claude writes over `split_v3` and run the check yourself.

## It did not work: quick fixes

- **`claude` is not found after install.** Open a new terminal so the path updates, then re-check `claude --version` against the quickstart.
- **It edits more files than you asked.** Decline, restate the boundary ("only touch `src/billing`") and ask for a plan first.
- **It says the tests pass but they fail for you.** Believe your terminal. Paste the failure back and ask for a fix.
- **Answers drift in a long session.** Use `/clear` for a new task or `/compact` to summarize a long one, per [context window](@guide:context) habits.
- **Prompts never stop.** Resist a broad rule such as `Bash(git *)`: it permits every git subcommand.

## Go deeper: memory, cost and limits

Claude Code works inside a context window that long sessions fill with file contents and command output, and usage is counted in [tokens](@guide:tokens) against your plan or API bill. Keep CLAUDE.md concise, since it is loaded often; the systems behind such tools rely on [prompt caching](@guide:caching) to keep repeated context affordable. The docs say each session starts with a fresh context window, so durable rules belong in CLAUDE.md, not in chat. Claude Code is an [AI agent](@guide:agents) specialized for software work; for a full CLAUDE.md walkthrough see [CLAUDE.md project setup](@guide:claude-md-project-setup), and for connecting tools see the [MCP guide](@guide:mcp).

**Safety habits:** do not keep secrets in files the tool can read; use environment variables and ignore lists. Be careful with untrusted content such as issues or web pages, which can contain text that tries to steer the tool. Try risky experiments on a branch.

**When this does NOT apply.** If you do not use a terminal, Claude Code also exists in the desktop app, web and IDE integrations, where these steps differ. If your team has managed settings, your administrator's rules may override yours. Treat its output like work from a fast junior colleague: useful, often right, always worth reviewing.

Download the free cheat-sheet below (@res:claude-code) to keep the essentials beside your terminal.

## Key takeaways

- Work on a Git branch, start read-only, run `/init`, then make one small change.
- Ask for a plan before edits, and read every permission prompt.
- Verify with your own `git diff` and your own test run.
- Deny rules win; avoid broad allow patterns just to silence prompts.
- Keep sessions focused: `/clear` between tasks, `/compact` for long ones.

### Sources (checked 2026-12-04)

- [Claude Code: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code: Memory (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions)
- [Claude Code: Commands](https://code.claude.com/docs/en/commands)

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
