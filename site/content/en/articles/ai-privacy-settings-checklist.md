---
id: ai-privacy-checklist
title: AI Privacy Settings Checklist: A 10-Minute Tune-Up
description: An AI privacy settings checklist for ChatGPT, Claude and Gemini. Review training, memory, history and sharing in about ten minutes.
date: 2026-12-28
publish_at: 2026-12-28T14:00
order: 126
category: basics
tags: privacy|settings|safety
tagkeys: privacy|settings|safety
flow: Open settings>Check training>Review memory>Clean history>Set habits
glance: Time needed=About ten minutes|Covers=ChatGPT, Claude, Gemini|Key idea=Settings plus habits
anchors: AI privacy settings checklist|AI privacy settings|ChatGPT privacy settings|AI privacy checklist
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Claude Privacy Center: Is my data used for model training?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Google Gemini Help: Gemini Apps Activity|https://support.google.com/gemini/answer/13278892;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: Beginner
verified: 2026-12-02
value: A copy-paste local redaction script and a green/amber/red data-classification table, built on settings details we re-verified against provider help pages on 2026-12-02.
format: checklist
opening: myth
---

The myth: "I turned off training, so my chats are private." Turning off model improvement changes how future conversations may be used. It does not delete saved chats, hide them from every system or protect an account someone else can log into. This **AI privacy settings checklist** is a ten-minute tune-up for accounts you already have, grouped so you can tick items off. Menu names and defaults change, so treat the steps as search terms and confirm each on the provider's current help page.

No setting makes sharing sensitive data risk-free. The best privacy move is still not to paste something you could not afford to leak. Our guide on [using AI safely](@guide:safety) and the article [is ChatGPT safe](@guide:is-chatgpt-safe) cover that mindset.

## The checklist

Set a timer and work through each group for every assistant you use.

### Group 1: Account

- [ ] I know whether this is a personal, work or school account. Business and enterprise plans are often governed by separate terms, and an administrator may control some settings.
- [ ] The account has a strong, unique password and two-step verification.
- [ ] I removed shared links I no longer need.
- [ ] I reviewed connected apps, plugins and browser extensions, and removed those I do not use.

### Group 2: Training and memory

- [ ] I found the training or "improve the model" setting and chose on purpose.
- [ ] I found the memory setting and decided whether I want personalization between chats.
- [ ] I know which chat mode is temporary or incognito, and I use it for one-off sensitive questions.

### Group 3: History

- [ ] I decided how long chats should stay, and set auto-delete where the product offers it.
- [ ] I deleted old chats that contain personal details.
- [ ] I understand that deleting a chat removes it from my view, not necessarily everywhere at once.

### Group 4: Habits

- [ ] I wrote down my no-paste list: passwords, card and ID numbers, health data, and anything I am required to protect.
- [ ] I redact names, addresses and account numbers before pasting (script below).
- [ ] I paste only the paragraph that matters, not the whole file.
- [ ] I set a reminder to repeat this in a few months.

## Where the settings live, by assistant

The names come from the providers' help pages at the time of writing, but they have been renamed before.

| Assistant | Where to look | What the help page says | Source |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | On personal Free, Plus and Pro workspaces, sharing for model improvement is on by default; turn off "Improve the model for everyone" and keep history. Memory is a separate control. Temporary chats skip history, memories and model improvement, but may be kept up to 30 days for safety. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Privacy settings | On consumer plans (Free, Pro, Max) you choose whether chats and coding sessions may improve Claude (called Model Improvement). Incognito chats are not used even when on. Flagged conversations may still be used for safety work. Claude for Work and the API have separate terms. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | Controls whether conversations are saved to your Google account. Defaults depend on account and region. When off, conversations can still be kept for a limited period. Auto-delete and "turn off and delete" exist. Work and school accounts may not allow changes. | [Google](https://support.google.com/gemini/answer/13278892) |

## What each control does and does not do

| Control | What it usually does | What it does not do |
| --- | --- | --- |
| Training opt-out | Stops future chats being used to improve models | Remove data already used or stored |
| Memory off | Stops personalization across chats | Delete past chats by itself |
| Temporary or incognito chat | Skips memory and training use | Make the content invisible to every system |
| Deleting a chat | Removes it from your view and history | Guarantee instant erasure everywhere |
| Strong account security | Protects against someone logging in as you | Control what the provider does with data |

## Go deeper: classify first, then scrub

Settings only help if you know what you are protecting. A three-colour rule makes the decision in seconds.

| Colour | Examples | Rule |
| --- | --- | --- |
| Green | Public text, your own published writing | Paste freely |
| Amber | Internal notes, names, drafts, anything about customers | Redact, use temporary mode, or use an approved work account |
| Red | Passwords, card and ID numbers, health data, regulated or contract-protected data | Never paste into a consumer chat |

This Python script masks obvious patterns on your own computer before you paste. Save it as `scrub.py` and run `python3 scrub.py < draft.txt`.

```python
import re, sys

# Order matters: card numbers first, so the phone pattern does not eat them.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

It does not catch names, street addresses or free-text secrets, so read the result before you paste. It is a safety net, not a guarantee.

Details that surprise people, from the provider pages above, checked on 2026-12-02 (terms change):

- **Temporary does not mean zero retention.** OpenAI says temporary chats can be retained up to 30 days for safety purposes, although they are not used to improve models.
- **Feedback buttons can copy a whole conversation.** Anthropic's page says thumbs up or down stores the related conversation for up to five years.
- **Saving a temporary chat changes its status.** OpenAI notes a saved temporary chat follows your regular settings.
- **Pasted content can carry instructions.** Hidden text in documents or web pages can steer an assistant, a risk called prompt injection. Check answers too; the [hallucination guide](@guide:hallucination) shows how, and what you wrote earlier stays in the conversation's context ([context window guide](@guide:context)).

If you use AI at work, follow your employer's policy first. For prompts that avoid private details altogether, see the [prompting guide](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide). The [best free AI tools](@guide:best-free-ai-tools) article notes what free tiers typically trade off. The [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) is a neutral reference for risk thinking.

**When this does NOT apply.** On a managed work or school account, your administrator's policy and contract override personal toggles, so ask them first. And no setting helps if someone else gets into your account, so two-step verification comes first.

## Run your tune-up now

Print or save the free [safety checklist](@res:safety), open each assistant's settings and tick through the groups while the timer runs.

## Key takeaways

- Privacy has two halves: provider settings and what you choose to paste.
- Look for the training setting, memory, history and temporary-chat mode in each assistant.
- Opting out of training affects future use and does not erase everything.
- Account type matters: work and school accounts follow different rules.
- Redact personal details before you paste, and review your settings every few months.

## FAQ

### How do I stop ChatGPT from training on my chats?
In ChatGPT's Data controls settings, turn off the option about improving the model for everyone. Temporary Chats are also described as not being used for training. Check OpenAI's current help page, since menu names change.

### Does turning off training delete my past conversations?
No. It generally affects how future conversations are used, and your saved chats remain until you delete them. Deleting is a separate step.

### Is incognito or temporary chat completely private?
No. These modes usually skip memory and model-improvement use, but providers may still process the conversation to respond, and rules for safety review can apply. Do not treat them as permission to paste secrets.

### Are work or school AI accounts different?
Often yes. Business and education plans commonly come with separate data terms, and administrators may control the settings. Ask your IT team or read the plan's documentation.

### What should I never paste into an AI chat?
Passwords, financial account numbers, government ID numbers, confidential client data and anything you are legally or contractually required to protect. When in doubt, redact or leave it out.
