---
id: claude-code-vs-codex-copilot
title: Claude Code vs Codex vs GitHub Copilot: Pick by Facts
seo_title: Claude Code vs Codex vs Copilot: A Docs-Only Comparison
description: Claude Code, OpenAI Codex and GitHub Copilot compared only from their own docs and pricing pages (checked 2026-12-06), with a script to pick one.
order: 248
category: agents-tools
tags: Claude Code|AI coding|comparison
tagkeys: claude-code|coding|comparison
flow: List what you already pay for>Read the decision table>Run the picker script>Try one on a branch>Re-check prices
glance: Cheapest way in=Copilot Free or ChatGPT Free|Claude Code needs=a paid plan or API account|Benchmarks used=none
anchors: Claude Code vs Codex|Claude Code vs GitHub Copilot|Codex vs Copilot|AI coding assistant comparison
sources: Claude Code overview|https://code.claude.com/docs/en/overview;;Claude pricing|https://claude.com/pricing;;Claude Code: manage costs|https://code.claude.com/docs/en/costs;;OpenAI Codex docs|https://learn.chatgpt.com/docs;;OpenAI Codex pricing|https://learn.chatgpt.com/docs/pricing;;Codex CLI|https://learn.chatgpt.com/docs/codex/cli;;GitHub Copilot plans|https://github.com/features/copilot/plans;;GitHub Docs: Copilot plans|https://docs.github.com/en/copilot/get-started/plans;;GitHub Docs: about Copilot cloud agent|https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent;;GitHub Docs: install Copilot CLI|https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli
related: chatgpt-vs-claude-coding, claude-code, ai-changelog-2026-12, claude-code-best-practices, review-ai-code
level: Intermediate
value: A side-by-side table built only from the three vendors' own docs and pricing pages fetched on 2026-12-06, plus an editable Python picker that turns your situation into a ranked shortlist.
format: decision-tree
opening: question
date: 2027-03-22
publish_at: 2027-03-22T14:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---
Which coding assistant should you pay for: Claude Code, OpenAI Codex or GitHub Copilot? Most answers online lean on a benchmark, a demo video or a hunch. This page uses none of those. Every fact below comes from the three vendors' own docs and pricing pages, which we fetched on 6 December 2026. Then a short script turns your situation into a ranked shortlist.

We did not test the quality of the code each tool writes. That depends on your language, your repo and this month's models. For a hands-on way to judge quality on your own bug, use our [ChatGPT vs Claude for coding runbook](@guide:chatgpt-vs-claude-coding). This page is about the other half of the decision: price, plans, where each tool runs and what each one is allowed to touch.

## The three tools in one sentence each

- **Claude Code** is Anthropic's agentic coding tool. Its [overview](https://code.claude.com/docs/en/overview) says it "reads your codebase, edits files, runs commands", and runs in the terminal, VS Code and Cursor, JetBrains, a desktop app and the browser.
- **OpenAI Codex** now lives inside ChatGPT. The [Codex docs](https://learn.chatgpt.com/docs) list the ChatGPT desktop, mobile and web apps, the Codex CLI, an IDE extension and Codex Cloud.
- **GitHub Copilot** spans editor completions, agent mode in the IDE, the Copilot CLI, the Copilot app and "Copilot in the cloud", per [GitHub's plan docs](https://docs.github.com/en/copilot/get-started/plans).

All three can work as an [AI agent](@guide:agents): they read files, run commands and loop until a task looks done. The differences that matter for most buyers sit in the table below.

## The decision table (vendor pages only, checked 2026-12-06)

Prices are in US dollars per person per month, before tax. All three vendors say prices and plans can change, so check the provider page before you buy.

| | Claude Code | OpenAI Codex | GitHub Copilot |
| --- | --- | --- | --- |
| Free plan includes it? | No. Claude Free does not list Claude Code | Yes, ChatGPT Free ($0), no usage figures given | Yes, Copilot Free: 2,000 completions a month, "limited chat and agent usage" |
| Cheapest paid way in | Pro: $20 monthly, or $17 a month billed yearly ($200 up front) | ChatGPT Go: $8 | Copilot Pro: $10 |
| Bigger individual plans | Max $100 ("5x Pro usage"), Ultra $200 | Plus $20; Pro from $100 (tiers at $100, $200, $500) | Pro+ $39, Max $100 |
| Team seat | Team Standard $20 yearly / $25 monthly; Premium $100 / $125 | Business $20 per user yearly (2+ users), $25 monthly | Business $19 per granted seat |
| Enterprise | $20 per seat plus usage at API rates, yearly, 20-seat minimum | Contact sales | $39 per granted seat, designed for GitHub Enterprise Cloud |
| How usage is capped | 5-hour and weekly limits on paid plans | Plus and Business: estimates per five-hour period, weekly limits may apply; Pro: no five-hour limit | Monthly AI credits (1 credit = $0.01): Pro 1,500, Pro+ 7,000, Max 20,000, Business 1,900, Enterprise 3,900 |
| Pay per token instead | Claude Console (API) account, or Amazon Bedrock, Google Cloud, Microsoft Foundry | API key: "separate API pricing, not your ChatGPT allowance" | CLI can use your own model provider |
| Cloud / background agent | Web sessions, GitHub Actions, cloud scheduled tasks | Codex Cloud | Copilot in the cloud; not on Free |
| Project instruction file | `CLAUDE.md` (reads `AGENTS.md` if present) | `AGENTS.md` (the CLI's `/init` creates one) | Repository and personal custom instruction files |

Sources for every cell: [Claude pricing](https://claude.com/pricing), [Claude Code overview](https://code.claude.com/docs/en/overview), [Codex pricing](https://learn.chatgpt.com/docs/pricing), [Codex CLI](https://learn.chatgpt.com/docs/codex/cli), [Copilot plans](https://github.com/features/copilot/plans), [GitHub plan docs](https://docs.github.com/en/copilot/get-started/plans) and the [Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli) page.

Three cells deserve a second look:

1. **Usage units do not convert.** "5x Pro usage", "five-hour period estimates" and "1,500 AI credits" are three different meters. You cannot line them up and declare one plan "more generous". Our [tokens explainer](@guide:tokens) shows why the same task can cost very different amounts.
2. **Copilot can host the others, but check the plan.** GitHub's [plans page](https://github.com/features/copilot/plans) marks delegating to third-party agents "like Claude by Anthropic and OpenAI Codex (Preview)" as included on Pro+ and Max. The same page's Pro feature list also mentions third-party agents, and GitHub's plan docs mark the preview row as included on Pro. The pages disagree on Pro, so confirm before you buy Pro for this.
3. **Copilot's cloud agent is GitHub-only.** GitHub's [cloud agent page](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) says it "only works with repositories hosted on GitHub", opens one pull request per task, and stops sessions on GitHub Actions after 59 minutes.

## Which to pick when

This is our opinion, built on the table. It is a starting point, not a verdict.

- **You already pay for ChatGPT, Claude or Copilot.** Start there. Codex is in every ChatGPT plan from Free up. Claude Code is in Pro and above. Copilot Free already has agent mode and the CLI. A free month of trying beats any comparison article.
- **You want to try at no cost.** Claude Code is out unless you use an API account and pay per token. Codex on ChatGPT Free and Copilot Free are the two zero-dollar doors. Neither page promises how far the free usage goes.
- **You live in the terminal and want deep project setup.** Claude Code documents the most knobs here: `CLAUDE.md`, hooks, permission rules, skills and subagents. See our [first safe session](@guide:claude-code) to try it in 45 minutes.
- **Your team's code is on GitHub and work starts from issues.** Copilot's cloud agent works from github.com and opens pull requests there. If your code is on GitLab or a self-hosted server, that agent is not an option.
- **You want to switch between vendors' agents.** Copilot is the only tool in this table that lists other vendors' agents, clearly on Pro+ and Max (Pro is unclear, see above). The feature is marked preview.
- **You need hard spend control for a team.** Pick the plan with a flat seat price and a documented spend limit, and read the vendor's admin page before rollout.

## Run the picker on your own situation

The script below holds the cheapest prices from the table and six questions about you. It scores each tool and prints the reasons. The weights are our opinion: change them if you disagree. It needs only Python 3, no packages.

```python
# Which coding assistant to try first? Facts come from the vendors' own
# pricing pages and docs, checked 2026-12-06. Prices: USD per person per month,
# before tax. Edit PLANS when the pages change, and edit ME for your situation.
PLANS = {
    "Claude Code":    {"cheapest_paid": 20, "team_seat": 25, "free_tier": False},
    "OpenAI Codex":   {"cheapest_paid": 8,  "team_seat": 25, "free_tier": True},
    "GitHub Copilot": {"cheapest_paid": 10, "team_seat": 19, "free_tier": True},
}

ME = {
    "already_pay_for": "chatgpt",   # "claude", "chatgpt", "copilot" or "none"
    "budget_per_person": 20,        # USD per month you can spend
    "people": 3,                    # 1 = just you
    "want_free_trial": False,       # must try at no cost first?
    "want_other_vendors_agents": False,  # Claude and Codex agents inside one tool
    "code_outside_github": True,    # GitLab, Bitbucket, self-hosted git...
}

def pick(me):
    owned = {"claude": "Claude Code", "chatgpt": "OpenAI Codex", "copilot": "GitHub Copilot"}
    scores, why = {}, {}
    for name, p in PLANS.items():
        s, r = 0, []
        price = p["team_seat"] if me["people"] > 1 else p["cheapest_paid"]
        if owned.get(me["already_pay_for"]) == name:
            s += 3; r.append("included in a plan you already pay for")
        if price <= me["budget_per_person"]:
            s += 1; r.append("list price $%d fits your budget" % price)
        else:
            s -= 2; r.append("list price $%d is over budget" % price)
        if me["want_free_trial"]:
            s += 2 if p["free_tier"] else -2
            r.append("has a free plan" if p["free_tier"] else "no free plan includes it")
        if me["want_other_vendors_agents"] and name == "GitHub Copilot":
            s += 2; r.append("Pro+ and Max list third-party agents")
        if me["code_outside_github"] and name == "GitHub Copilot":
            s -= 1; r.append("cloud agent works only with GitHub repos")
        scores[name], why[name] = s, r
    return sorted(scores.items(), key=lambda kv: -kv[1]), why

ranking, why = pick(ME)
for name, s in ranking:
    print("%-15s score %+d  (%s)" % (name, s, "; ".join(why[name])))
seat = PLANS[ranking[0][0]]["team_seat"] if ME["people"] > 1 else PLANS[ranking[0][0]]["cheapest_paid"]
print("First year for %d people at list price: $%d" % (ME["people"], seat * ME["people"] * 12))
```

Output in this run (macOS 26.5, Python 3.15.2). Change `ME` and your result will differ:

```text
OpenAI Codex    score +1  (included in a plan you already pay for; list price $25 is over budget)
GitHub Copilot  score +0  (list price $19 fits your budget; cloud agent works only with GitHub repos)
Claude Code     score -2  (list price $25 is over budget)
First year for 3 people at list price: $900
```

Read the reasons, not just the score. In this example the team already pays for ChatGPT, so Codex comes first even though its $25 monthly seat is over the $20 budget. Paying yearly would bring that seat to $20. The script cannot know that you value something else, such as a tool your team already knows.

## Go deeper: what the price tag hides

**Subscription vs API billing.** Claude Code can run on a subscription or on pay-per-token API billing. Anthropic's [cost page](https://code.claude.com/docs/en/costs) says enterprise deployments average about $13 per developer per active day and $150 to $250 per developer per month, with 90% of users under $30 per active day. That is the vendor's own figure for its own customers, not a guarantee for you. To model an API bill yourself, use our [agent cost calculator](@guide:agent-cost).

**Codex with an API key is a separate bill.** The [Codex pricing page](https://learn.chatgpt.com/docs/pricing) says API-key sessions use API pricing, "not your ChatGPT allowance". So the cheap ChatGPT plan and the API key are two different budgets.

**Copilot credits are money.** One AI credit is $0.01, and the CLI page says credits are "consumed based on the number of tokens processed". Bigger context windows and higher reasoning levels use more. Cloud agent compute draws on a separate GitHub Actions allowance.

**Switching costs are low on paper.** Claude Code's `/init` offers to carry over existing Codex configuration, and both Claude Code and Codex read `AGENTS.md`. Your prompts, hooks and habits are the real switching cost.

**Safety is not a column.** Each tool can run commands on your machine. Work on a branch, read the diff, and keep secrets out of files the tool can read. Our guides on [reviewing AI-written code](@guide:review-ai-code) and [keeping API keys safe](@guide:api-key-safety) apply to all three.

## Pitfalls and when this does not apply

- **Reading the table as a quality ranking.** It is not. It says nothing about which tool writes better code for you.
- **Comparing usage meters.** "5x" on one page and "7,000 credits" on another are not the same unit.
- **Forgetting tax and billing cycle.** Every price above is before tax, and yearly billing changes several of them.
- **Trusting a promotion.** Pages carry dated offers and changes. A price you see today may differ next month.
- **Ignoring your admin.** In a company, the approved tool and data rules may decide for you. Then this page does not apply.
- **Other tools exist.** We compared only these three because they were the ones readers asked about. Cursor, Gemini CLI and others are out of scope here.

## FAQ

### Is Claude Code free?

Not on the Claude Free plan. The pricing page lists Claude Code from Pro upward. You can also use it with a pay-per-token Claude Console account or a supported cloud provider.

### Is Codex included in ChatGPT Plus?

Yes. The Codex pricing page lists Codex in ChatGPT Free, Go, Plus, Pro, Business, Edu and Enterprise. Plus has usage estimates per five-hour period, and weekly limits may also apply.

### Can GitHub Copilot use Claude or Codex?

GitHub's plans page lists third-party agents, naming Claude and Codex, as a preview feature included on Copilot Pro+ and Max. For Pro, GitHub's pages contradict each other on 2026-12-06, so check the current page before you rely on it.

### Which one is best for beginners?

The one you can try at no cost or already pay for. Then follow a safe first session: a branch, a small task, and your own test run. Our [Claude Code mini-project](@guide:claude-code) and the free [cheat sheet](@res:claude-code) show that routine.

### How often do these prices change?

We cannot say. All three vendors note that prices and plans can change. Re-check the linked pages before you buy, and note the date you checked.
