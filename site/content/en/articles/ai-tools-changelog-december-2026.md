---
id: ai-changelog-2026-12
title: What Changed in AI Tools, December 2026: A Dated Changelog
seo_title: AI Tools Changelog December 2026: What to Do This Week
description: Twelve dated changes from official Claude, OpenAI, Gemini, GitHub Copilot and n8n changelogs, with who is affected and what to do this week.
order: 254
category: agents-tools
tags: Claude API|AI coding|n8n
tagkeys: claude-api|coding|n8n
flow: Read the three big themes>Scan the dated entries>Run the deadline check>Fix what hits you>Re-check the pages
glance: Entries=12, dated 2026-11-09 to 2026-12-04|Window=last ~45 days|Next hard date=2026-12-15 (gemini-4-argon)
anchors: AI tools changelog December 2026|what changed in AI tools|Claude API deprecations December 2026|Gemini 2.5 deprecation
sources: Claude API release notes|https://platform.claude.com/docs/en/release-notes/overview;;Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude Code releases (GitHub)|https://github.com/anthropics/claude-code/releases;;OpenAI API changelog|https://developers.openai.com/changelog;;Gemini API changelog|https://aistudio.google.com/docs/changelog;;GitHub changelog: Copilot code review dependency scans|https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/;;GitHub changelog: pull_request_target blocked by default|https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/;;GitHub changelog: targeted organization model rules retired|https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/;;n8n release notes|https://docs.n8n.io/release-notes/
related: claude-code, caching, mcp, n8n-tutorial-beginners
level: Intermediate
value: Twelve dated changes filtered for action, a ranked view of which ones break things, and a runnable script that prints deadlines and scans a repo for retired model IDs.
format: changelog
opening: situation
date: 2026-12-06
publish_at: 2099-01-01T00:00
verified: 2026-12-06
code_test: run
---

On Monday your nightly job fails. Nothing in your code changed. The model ID you hard-coded last spring was retired on Sunday, and the error log is the first you hear of it. That is what most AI tool changes feel like: small lines in a changelog that you only read after they bite.

This page reads those lines for you. It lists twelve changes from the official changelogs of Anthropic (Claude API and Claude Code), OpenAI, Google Gemini, GitHub Copilot and n8n, dated between 9 November and 4 December 2026. For each one you get the date, what changed, who it affects and one thing to do this week. We left out launches that need no action from you, and anything we could not trace to an official page.

## The short version: three things matter this month

Most of the twelve entries fall into three groups. Here is our view of them, in order of risk.

1. **Old model IDs are going away, and they fail in two different ways.** Claude Sonnet 4.5 now returns an error. Gemini 2.5 Pro and 2.5 Flash do not error; Google quietly routes them to other models. The quiet route is the more dangerous one, because your app keeps working while its answers, speed and cost change under you.
2. **Prices moved up after introductory periods.** Gemini 4 Carbon's introductory price ended on 30 November. If you budgeted on the launch price, your December bill will be higher.
3. **Safer defaults landed in the coding toolchain.** GitHub now blocks a risky Actions trigger in affected public repos by default, and Copilot code review can scan new dependencies. These are good changes, but a default flip can break a bot that worked yesterday.

If you only have ten minutes, run the script in the next-but-one section against your repo, then read the entries it flags.

## The changelog, newest first

### 2026-12-04 · Gemini API: implicit cache now survives longer

- **What changed:** For Gemini 4 models, prompt prefixes evicted from the implicit cache are kept on SSD for up to 12 hours, at no extra storage fee. Projects with zero data retention (ZDR) stay on in-memory caching.
- **Who it affects:** Apps that resend the same long system prompt or document, with gaps of minutes to hours between calls.
- **Do this week:** Compare your cached-token share before and after this date. If you use ZDR, expect no change. Background on why caching cuts cost: [prompt caching](@guide:caching).
- **Source:** [Gemini API changelog](https://aistudio.google.com/docs/changelog)

### 2026-12-04 · Claude Code v2.1.337: plugins from git, skills in the background

- **What changed:** `/plugin install <git address>` accepts `git@`, `https://` or `owner/repo` addresses in the terminal. Running skills gain "Run in background" in Desktop, cloud and Remote Control sessions. A bug where `/loop` tasks ran twice after forking a session was fixed.
- **Who it affects:** Teams that share Claude Code plugins through private repos; anyone who uses `/loop`.
- **Do this week:** Update, then pin plugin installs to repos you control. Installing from a git address runs code from that repo, so treat it like any dependency. New to the tool? Start with [Claude Code basics](@guide:claude-code).
- **Source:** [Claude Code releases](https://github.com/anthropics/claude-code/releases)

### 2026-12-03 · Copilot code review: dependency and license scans (preview)

- **What changed:** When a pull request adds or updates packages, Copilot code review can check them against the GitHub Advisory Database and flag licenses outside a built-in list. Low-severity advisories are not reported. Both scans are off by default and are in public preview.
- **Who it affects:** Copilot Pro, Pro+, Max, Business and Enterprise users. Using the scans adds to the AI credits a review uses.
- **Do this week:** Turn on "Dependency vulnerabilities" under Settings, Copilot, Code review on one busy repo and watch the credit use for a week. Note that the license scan does not use your enterprise license policy, so it does not replace a real license check.
- **Source:** [GitHub changelog, 3 Dec](https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/)

### 2026-12-03 · Claude Code v2.1.335: remote MCP as a connector, Interrupt hook

- **What changed:** `claude mcp add --web` adds a remote MCP server as a claude.ai connector from the terminal (paid plans). A new `Interrupt` hook event fires when a turn is interrupted. Tab completion arrived for `/model`, `/effort`, `/mcp` and other arguments.
- **Who it affects:** People who set up [MCP servers](@guide:mcp) for a team, and anyone with hooks for logging or cleanup.
- **Do this week:** If a hook cleans up temp files at the end of a turn, add an `Interrupt` handler too, or that cleanup never runs when someone presses stop.
- **Source:** [Claude Code releases](https://github.com/anthropics/claude-code/releases)

### 2026-12-02 · GitHub Actions: `pull_request_target` blocked by default

- **What changed:** In affected public repositories on GitHub Free, Team and Enterprise Cloud, workflows triggered by `pull_request_target` are blocked unless an Actions event policy allows them. Private and internal repos are not affected.
- **Who it affects:** Maintainers of public repos whose AI review bots, labelers or comment bots run on that trigger, because it gives fork pull requests access to the base repo's secrets.
- **Do this week:** Open Policy insights and look for blocked runs. Move each workflow to `pull_request` if it can live without secrets. Only allow the old trigger, scoped to one workflow file, after you confirm it never runs untrusted PR code with secrets. Our [API key safety guide](@guide:api-key-safety) covers what to do if a key already leaked.
- **Source:** [GitHub changelog, 2 Dec](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)

### 2026-12-01 · Gemini API: 2.5 Pro and 2.5 Flash rerouted, Carbon at full price

- **What changed:** `gemini-2.5-pro` is deprecated and routed to `gemini-3.8-flash`; `gemini-2.5-flash` is deprecated and routed to `gemini-3.5-flash-lite`. `gemini-2.5-flash-lite` is **not** deprecated. `gemini-4-argon` is deprecated and leaves AI Studio on 15 December, routing to `gemini-4-carbon`. Carbon and Argon standard rates ($4.00 input, $20.00 output per million tokens) apply since the introductory period ended on 30 November.
- **Who it affects:** Anyone calling these IDs, including tools and scripts you forgot about.
- **Do this week:** Search your code for the IDs (the script below does this and skips the `-lite` variant). Re-run your quality checks on the new target model; a "Pro" request answered by a Flash model is a real change. Update cost sheets to the $4/$20 rate.
- **Source:** [Gemini API changelog](https://aistudio.google.com/docs/changelog)

### 2026-12-01 · Copilot: targeted organization model rules are closing

- **What changed:** GitHub is closing the preview of targeted organization model rules for Copilot Business and Enterprise; enterprises not already using them cannot start. On 12 January 2027 GitHub migrates remaining rules and removes the feature.
- **Who it affects:** Enterprise admins who used these rules to allow a model only in some organizations.
- **Do this week:** Write down which model is on in which organization, then set it in each organization's model settings and delete the rules yourself. If you wait, the automatic migration can set a model your enterprise disabled to "Let organizations decide", so it may end up enabled in more organizations than you intended.
- **Source:** [GitHub changelog, 1 Dec](https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/)

### 2026-11-30 · Claude API: Sonnet 4.5 retired, Opus 4.8 fast mode removed

- **What changed:** `claude-sonnet-4-5-20250929` and `claude-sonnet-4-5` now return an error; Anthropic recommends Claude Sonnet 5.5. `speed: "fast"` on `claude-opus-4-8` now errors; fast mode needs Claude Opus 5.5.
- **Who it affects:** Any app, agent or Managed Agents config still pinned to these. If your fast-mode requests can fall back to `claude-opus-4-8`, check that model's fallback entry too.
- **Do this week:** Move to Sonnet 5.5 and re-test. On price, the [pricing page](https://platform.claude.com/docs/en/about-claude/pricing) lists Sonnet 4.5 at $3/$15 and Sonnet 5.5 at $2/$10 per million tokens, but it also says Claude 4.7 and later models use a tokenizer that makes about 30% more tokens for the same text. Measure your own token counts before you celebrate the lower rate. Hitting errors? See [rate limits and 429s](@guide:rate-limit-429) for retry basics.
- **Source:** [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)

### 2026-11-23 · Claude API: Opus 4.5 deprecated, retires 22 January 2027

- **What changed:** `claude-opus-4-5-20251101` and `claude-opus-4-5` are deprecated. They retire on the API on 22 January 2027. The recommended replacement is Claude Opus 5.5.
- **Who it affects:** Workloads pinned to Opus 4.5.
- **Do this week:** Nothing breaks yet, so this is the cheap time to switch. Opus 5.5 is listed at $4/$20 per million tokens against $5/$25 for Opus 4.5, with the same tokenizer caveat as above.
- **Source:** [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)

### 2026-11-17 · OpenAI: GPT-6.2 models and cheaper background windows

- **What changed:** `gpt-6.2-astra` and `gpt-6.2-sol` were released in the Responses and Chat Completions APIs; tool calling with them requires the Responses API. A Responses API beta added two-hour and eight-hour background completion windows at token rates 30% and 40% below Standard. The changelog also says new models will not support Flex processing.
- **Who it affects:** Teams on Chat Completions that use tools, and batch-style jobs that can wait.
- **Do this week:** If you plan to adopt GPT-6.2 with tools, budget time to move that path to the Responses API. For overnight jobs, test the eight-hour window instead of Flex.
- **Source:** [OpenAI API changelog](https://developers.openai.com/changelog)

### 2026-11-17 · n8n 3.3: archive agents, renamed export flag

- **What changed:** Agents can be archived instead of deleted, and restored later. Watch out: on the n8n MCP server the `delete_agent` tool is replaced by `archive_agent`, and the package export flag `includeArchivedWorkflows` is renamed `includeArchived`.
- **Who it affects:** Anyone who scripts package exports or drives n8n through its MCP server tools. Agents are still marked Preview.
- **Do this week:** Before upgrading, search your scripts for the two old names. If you are just starting, our [n8n tutorial](@guide:n8n-tutorial-beginners) is the gentler entry point.
- **Source:** [n8n release notes](https://docs.n8n.io/release-notes/)

### 2026-11-09 · Claude API: Fable 5.2 and Mythos 5.2, with breaking changes

- **What changed:** `claude-fable-5-2` and `claude-mythos-5-2` launched at $8 input and $40 output per million tokens; Mythos 5.2 is limited to organizations verified through Anthropic's programs. Anthropic lists four changes from Fable 5.1 that can break code: with `prefix_mismatch_behavior` unset, a failed prefix check returns a 400 error; thinking blocks work only in the account that produced them (or a linked one); other models cannot read those blocks, so they are dropped without an error when you switch models; and the `computer_20251124` tool returns a 400 error everywhere except Amazon Bedrock. Both models need 30-day data retention and are not available under zero data retention unless Anthropic authorizes it.
- **Who it affects:** Fable 5.1 users thinking of upgrading, and computer-use agents.
- **Do this week:** Do not swap the model string blindly. Run your test suite on 5.2 first and watch for the two 400 cases and for thinking blocks that silently disappear.
- **Source:** [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)

## Run the deadline check on your own repo

This script does two jobs. It prints every hard date from the entries above with the days left, and it scans a folder for strings that need action. Note the `(?!-lite)` part: without it, a naive search for `gemini-2.5-flash` would also flag `gemini-2.5-flash-lite`, which Google says is not deprecated.

```python
import os, re, tempfile
from datetime import date

TODAY = date(2026, 12, 6)  # use date.today() when you re-run this

# Dates copied from the official changelogs listed in this article (checked 2026-12-06).
DEADLINES = [
    ("2026-11-30", "Claude API: claude-sonnet-4-5 retired (requests error)"),
    ("2026-12-01", "Gemini API: gemini-2.5-pro and gemini-2.5-flash rerouted"),
    ("2026-12-02", "GitHub Actions: pull_request_target blocked in affected public repos"),
    ("2026-12-15", "Gemini: gemini-4-argon leaves AI Studio"),
    ("2027-01-12", "Copilot: targeted organization model rules removed"),
    ("2027-01-22", "Claude API: claude-opus-4-5 retired"),
]

def days_left(today=TODAY):
    for d, what in DEADLINES:
        n = (date.fromisoformat(d) - today).days
        state = "PAST" if n < 0 else "%3d days left" % n
        print("%s  %-14s %s" % (d, state, what))

# Strings that need action. The lookahead keeps gemini-2.5-flash-lite out:
# Google says that model is NOT deprecated.
PATTERNS = {
    r"claude-sonnet-4-5": "retired 2026-11-30, move to Claude Sonnet 5.5",
    r"claude-opus-4-5": "deprecated, retires 2027-01-22",
    r"gemini-2\.5-pro": "deprecated 2026-12-01, now routed to gemini-3.8-flash",
    r"gemini-2\.5-flash(?!-lite)": "deprecated 2026-12-01, now routed to gemini-3.5-flash-lite",
    r"gemini-4-argon": "leaves AI Studio 2026-12-15",
    r"pull_request_target": "check GitHub Policy insights",
    r"includeArchivedWorkflows": "n8n 3.3 renamed it to includeArchived",
}

def scan(root):
    hits = []
    for folder, _, files in os.walk(root):
        for name in files:
            path = os.path.join(folder, name)
            try:
                lines = open(path, encoding="utf-8").read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for no, line in enumerate(lines, 1):
                for pat, why in PATTERNS.items():
                    if re.search(pat, line):
                        hits.append((os.path.relpath(path, root), no, pat, why))
    return hits

days_left()

# Demo on a throwaway folder; point scan() at your own repo instead.
with tempfile.TemporaryDirectory() as demo:
    os.makedirs(os.path.join(demo, ".github", "workflows"))
    open(os.path.join(demo, "app.py"), "w").write(
        'MAIN = "claude-sonnet-4-5"\nCHEAP = "gemini-2.5-flash-lite"\nOLD = "gemini-2.5-flash"\n')
    open(os.path.join(demo, ".github", "workflows", "bot.yml"), "w").write(
        "on:\n  pull_request_target:\n")
    print()
    for f, no, pat, why in scan(demo):
        label = pat.split("(?")[0].replace("\\", "")
        print("%s:%d  %s  -> %s" % (f, no, label, why))
```

Output in this run (macOS, Python 3.15.2, 6 December 2026):

```text
2026-11-30  PAST           Claude API: claude-sonnet-4-5 retired (requests error)
2026-12-01  PAST           Gemini API: gemini-2.5-pro and gemini-2.5-flash rerouted
2026-12-02  PAST           GitHub Actions: pull_request_target blocked in affected public repos
2026-12-15    9 days left  Gemini: gemini-4-argon leaves AI Studio
2027-01-12   37 days left  Copilot: targeted organization model rules removed
2027-01-22   47 days left  Claude API: claude-opus-4-5 retired

app.py:1  claude-sonnet-4-5  -> retired 2026-11-30, move to Claude Sonnet 5.5
app.py:3  gemini-2.5-flash  -> deprecated 2026-12-01, now routed to gemini-3.5-flash-lite
.github/workflows/bot.yml:2  pull_request_target  -> check GitHub Policy insights
```

Line 2 of `app.py` (the `-lite` model) is correctly not flagged. To scan your project, replace the demo block with `for hit in scan("/path/to/repo"): print(hit)`. A hit is a prompt to look, not proof of a problem: a string in a comment or a test fixture is fine.

## Go deeper: what the changelogs do not say

**Silent routing is a quality change you did not approve.** When an ID errors, you notice. When it is routed, you do not. Google's note says requests to `gemini-2.5-pro` go to `gemini-3.8-flash`. Whether that model is better or worse for your task is not something a changelog can tell you. Our opinion: treat a routed model like a new model. Re-run the small eval you trust (even 20 saved prompts with expected answers) and log the model name the API reports back, not the one you asked for.

**Lower list price is not lower cost.** Two entries show it. Claude Sonnet 5.5 has a lower per-token rate than 4.5, but Anthropic's pricing page notes a newer tokenizer that produces about 30% more tokens for the same text. Gemini 4 Carbon kept its ID but left its introductory price. In both cases the only number that matters is your measured cost per finished task. For the method, see [how to estimate agent cost](@guide:agent-cost).

**Default flips hit automation first.** The `pull_request_target` block and the Copilot model-rule migration both change what happens when nobody is looking. Humans see a banner; bots just fail or, worse, gain access. That is why this page puts them above the shiny launches.

**What is still unknown.** The changelogs do not say how long routed Gemini IDs will keep routing before they error, whether existing OpenAI models keep Flex processing now that new ones will not, or how much the Copilot dependency scans add to credit use in practice. We list these as open questions, not facts.

## How we compiled this (method note)

- **Pages read on 2026-12-06:** the Claude API release notes, the Claude API pricing page, the Claude Code GitHub releases page (dates come from there; the CHANGELOG.md file shows versions without dates), the OpenAI API changelog, the Gemini API changelog, the GitHub changelog filtered to Copilot plus three individual posts, and the n8n release notes. The latest entry on every source was 4 December 2026 or earlier.
- **Filter:** entries older than about 45 days were dropped (for example the n8n 2.45 scheduler change of 20 October). Pure launches with no action for existing users were dropped too. Every remaining claim was matched against the page text; we did not use press coverage or social posts.
- **What we did not do:** we did not call any of these APIs or measure model quality. The only thing we ran is the stdlib script above, on a demo folder.
- **To re-check:** open the five changelog pages in the source list and search for the IDs in the script. For Claude Code, `claude --version` shows what you have installed; the releases page shows what is current. For the Gemini routing, the response metadata from your own call shows which model actually answered.

## Pitfalls, and when this page does not apply

- **Reading this after mid-January 2027.** Two deadlines here fall on 12 and 22 January 2027. After that the list is history; use the method note to build a fresh one.
- **Using a cloud partner instead of the vendor API.** Anthropic's pricing page notes that retired Claude models may still be available on some cloud platforms such as Amazon Bedrock. If you call Claude through a partner, check that partner's own deprecation page.
- **Assuming every Gemini 2.5 model is affected.** It is not; `gemini-2.5-flash-lite` stays.
- **Treating the Copilot license scan as compliance.** It uses a built-in list, not your company's policy.
- **Comparing chat apps, not APIs.** Most entries here are API and developer-tool changes. If you only use the chat apps, our [ChatGPT vs Claude vs Gemini](@guide:compare) guide is the better read.

## Sources (checked 2026-12-06)

- [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)
- [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Claude Code releases on GitHub](https://github.com/anthropics/claude-code/releases)
- [OpenAI API changelog](https://developers.openai.com/changelog)
- [Gemini API changelog](https://aistudio.google.com/docs/changelog)
- [GitHub changelog: Copilot code review dependency scans](https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/)
- [GitHub changelog: pull_request_target blocked by default](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)
- [GitHub changelog: targeted organization model rules retired](https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/)
- [n8n release notes](https://docs.n8n.io/release-notes/)

## FAQ

### Which change is most likely to break my app right now?

The Claude Sonnet 4.5 retirement, because requests to it already return errors. Next are the Gemini 2.5 Pro and Flash reroutes, which do not error but change the model that answers.

### Is gemini-2.5-flash-lite deprecated too?

No. Google's changelog says `gemini-2.5-flash-lite` is not deprecated. Only `gemini-2.5-pro` and `gemini-2.5-flash` were deprecated on 1 December 2026.

### Will moving from Sonnet 4.5 to Sonnet 5.5 cut my bill?

Maybe. The listed rate is lower ($2/$10 against $3/$15 per million tokens), but Anthropic says newer models produce about 30% more tokens for the same text. Measure tokens on your own prompts before and after.

### Why are some entries from November in a December changelog?

The page covers changes you still need to act on in December. We include entries up to about 45 days old if they carry a deadline or a breaking change.

### How often will this page be updated?

It is a dated snapshot for December 2026. Each entry carries its own date and source link, so you can check whether anything has moved since.
