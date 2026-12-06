---
id: get-api-key
title: How to Get a Gemini API Key, or a Claude One, Safely
seo_title: How to Get a Gemini API Key (and a Claude Key)
description: How to get a Gemini API key in Google AI Studio or a Claude key in the Console: official steps, billing and data terms, limits and first-use checks.
order: 239
category: workflows
tags: API key|AI security|Gemini API
tagkeys: api-keys|ai-security
flow: Choose provider>Read terms>Create key>Restrict it>Set the variable
glance: Where=official console only|Claude chat plan=billed separately from the API|First rule=never paste the key in a chat
anchors: how to get a Gemini API key|Gemini API key|Claude API key|create an API key
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Beginner
value: Both providers' creation steps side by side, with the decisions to make before and right after creating the key.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T14:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Here is how to get a Gemini API key: **sign in to Google AI Studio, open its [API keys page](https://aistudio.google.com/apikey), create a key, restrict it and store it outside your code**. For Claude, sign in to the Claude Console, open the API keys page, choose Create key, set its expiry and scope, and copy it at once because it is shown only once. The sections below cover what to decide on the way, so the key does not surprise you later.

Button names and screens change. Where this page and the provider's page disagree, follow the provider.

## Decide whether you need a key at all

A key lets a program call a model. You need one to run your own script, or to connect a tool that asks for it. You do not need one to chat in an app or on a website. If the idea is new, read [what an API is](@guide:what-is-api) first. If you only want to try Gemini in chat, the [Gemini beginner guide](@guide:gemini-beginner-guide) is the easier start.

| Question | Gemini API | Claude API |
| --- | --- | --- |
| Where keys are made | Google AI Studio | Claude Console |
| Variable the tools read | `GEMINI_API_KEY` or `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Billing | Free tier exists; paid tier needs billing | Separate from Claude chat plans |
| Limiting a key | Restrict to the Gemini API, and by origin | Expiry and workspace scope |

## Check these before you click

- **Age and terms.** Google's [Gemini API terms](https://aistudio.google.com/docs/terms) require users to be 18 or older. Read the current terms of whichever provider you pick.
- **What happens to your prompts.** On unpaid Gemini services, Google says it uses prompts and responses to improve its products, human reviewers may read them, and you should not submit sensitive, confidential or personal information. Paid services are handled differently, and the terms have their own rules for users in the EEA, Switzerland and the UK. The terms also say that only paid services may be used when you make an app or API client available to users there.
- **Who pays.** [Claude's help centre](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) says API use is billed separately from paid chat plans. Some plans may include API credit, so check what yours says.
- **Whose account.** A work or school account may block key creation, or may require approval. Ask first instead of using a personal key for work data.

## Get a Gemini API key

1. Go to Google AI Studio by typing the address or using a bookmark, and sign in.
2. Open the API keys page. According to the [official key guide](https://aistudio.google.com/docs/api-key), keys are created there. If you already have a Google Cloud project, you may need to import it into AI Studio first.
3. Create a key and choose or confirm the project. Give it a name that says what it is for, if the screen lets you.
4. Copy the key into a password manager or secrets manager. Do not park it in a note app, an email draft or a chat with yourself.
5. Check its restrictions.

Google's guide says new keys created in AI Studio are "auth keys", which are tied to a service account and limited to the Gemini API by default. It also says unrestricted older-style keys are rejected. If you reuse an old key and calls fail, look at this before anything else. For an unrestricted key, the guide shows how to restrict it to the Gemini API only. You can additionally limit which IP addresses or applications may use a key, through the Google Cloud credentials page.

On cost, [the billing page](https://aistudio.google.com/docs/billing) says new accounts start on a free tier with certain models and limits. Moving to the paid tier means linking a billing account, and the page described a minimum prepayment of 5 US dollars or equivalent when checked. It also describes spend caps, and says charges can run past a project cap because billing data lags. A cap is a brake with a delay, not a wall.

## Get a Claude API key

1. Sign in to the [Claude Console](https://platform.claude.com/), or create an account there.
2. Open the API keys page.
3. Choose **Create key**. The [official steps](https://platform.claude.com/docs/en/get-api-key) note that the dialog may first offer other ways to connect.
4. Name the key, then choose how long it lasts, whom it acts as and which workspace it covers.
5. Copy it immediately. The Console shows the full key only once. If you lose it, create a new one.

Expiry cannot be changed after creation, according to the [key reference](https://platform.claude.com/docs/en/manage-claude/api-keys). For a weekend experiment, pick a short one. For something that runs unattended, decide who will rotate it before choosing no expiry. The same reference recommends a personal key for a tool only you run, and a service account key for shared or unattended work.

If the Create key button is missing or greyed out, your role may not allow it, or an organisation administrator may have switched key creation off. Ask them. Do not borrow a colleague's key.

You might also not need a long-lived key at all. [Anthropic's authentication page](https://platform.claude.com/docs/en/manage-claude/authentication) says that on your own computer you can sign in with its command-line tool instead of creating a key. Note that a set `ANTHROPIC_API_KEY` takes priority over that sign-in.

## Hand the key to your program

Both providers document environment variables. In bash or zsh, this reads the value without showing it on screen or writing it into command history:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Paste the key after the first line and press Enter. For Claude, use `ANTHROPIC_API_KEY` in both lines. The variable lasts for that terminal session only, which is a good thing while experimenting. On Windows, set it through the environment variables settings and open a new terminal.

One trap on the Gemini side: Google says that if both `GOOGLE_API_KEY` and `GEMINI_API_KEY` are set, `GOOGLE_API_KEY` wins. An old value there can make a new key look broken.

To confirm the variable exists without printing it, run:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

This only proves the variable is not empty. It does not prove the key is valid. For that, follow the provider's own quickstart, such as [Get started with Claude](https://platform.claude.com/docs/en/get-started), with a very small request. Install any library inside a [Python virtual environment](@guide:python-venv) so your system stays clean.

Storing the key for longer than a session, using a `.env` file, keeping it out of Git and handling a leak are separate topics. They are covered step by step in [how to store API keys safely](@guide:api-key-safety). Read it before your first commit.

## When the first call fails

| What you see | Likely place to look |
| --- | --- |
| Authentication error | Variable empty, wrong name, extra space, expired or disabled key |
| Permission error | Role, workspace or key restrictions |
| Error naming a workspace header | A Claude key scoped to the whole organisation |
| Too many requests | Rate limit or quota for your tier |
| Billing or credit message | Billing setup for that project or account |

For repeated "too many requests" replies, see [429 rate limits and backoff](@guide:rate-limit-429). When you ask for help, send the error type and request ID, never the key.

## Go deeper

**One key per use.** Separate keys for testing and for anything real let you switch one off without breaking the other. Anthropic's [best practices article](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) suggests this, along with watching the usage and log pages.

**Third-party tools.** Pasting a key into someone else's website or app gives them the ability to spend on your account. Anthropic advises doing so only if you trust the developer. Offers of free or cheap keys from strangers are a reason to walk away.

**Never ship a key in an app.** Google's guide says not to hard-code keys into web or mobile apps. Put your own server between the app and the provider.

**Estimate before you loop.** A script that retries or runs on a schedule can use far more than a single test. Learn [how tokens are counted](@guide:tokens) and why [agent costs grow](@guide:agent-cost). Set whatever spending limit your account offers before leaving anything unattended.

**Remove what you do not use.** The Claude Console lets you disable a key, which can be undone, or delete it, which is permanent. Google advises creating and deploying a replacement before disabling an old key that is still in service. If a key has leaked, treat speed as more important than uptime.

## FAQ

### Is a Gemini API key free?

Google describes a free tier with limited models and rate limits. Limits and eligibility can change, so read the billing page for your account before relying on it.

### Does a paid Claude chat plan include an API key?

The API is billed separately from paid chat plans. You create keys in the Claude Console. Check whether your plan includes any API credit.

### I closed the window without copying the Claude key. Can I see it again?

No. The full key is shown once. Delete the unused one and create another.

### Can I use the same key on two computers?

It works technically, but separate keys are easier to trace and switch off. Give each person their own key.

### Should I paste my key into a chatbot to debug my code?

No. Replace it with a placeholder. If you already pasted it, create a new key and retire the old one.
