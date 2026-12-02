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
---

Sam opens a chat assistant to polish a message to a landlord and, halfway through, realizes the conversation includes a home address, a lease number and a phone number. He closes the tab and wonders: where did that text just go, who can see it, and is it being used to train anything? He has used the same account for a year and never opened its settings.

If that sounds familiar, this **AI privacy settings checklist** is a ten-minute tune-up for the accounts you already have. It covers the controls most chat assistants share: training use, memory, history, sharing and account type. Menu names and defaults change, so treat the steps as a guide and confirm them on each provider's current help page.

## Before you start: what privacy means here

When you send a message to a chat assistant, it travels to the provider's servers, where it is processed to produce an answer. What happens next depends on the provider, your plan and your settings. Typical questions include:

- Is the conversation **stored** in your history, and for how long?
- Can it be used to **improve models** (training)?
- Does the assistant **remember** facts about you across chats?
- Can staff or reviewers **read** conversations in some cases, such as safety checks or feedback?
- Can you **share or export** chats, and who can open shared links?

No setting makes sharing sensitive data risk-free. The best privacy move is still not to paste something you could not afford to leak. Our guide on [using AI safely](@guide:safety) and the article [is ChatGPT safe](@guide:is-chatgpt-safe) go further into that mindset.

## The ten-minute checklist

Set a timer and work down this list for each assistant you use.

1. **Know which account type you have.** Personal, work and school accounts follow different rules. Business and enterprise plans are often governed by separate terms, and on work or school accounts your administrator may control some settings.
2. **Find the training setting.** Look for wording about improving models.
3. **Find the memory setting.** Decide whether you want personalization between chats.
4. **Review history and activity.** Decide how long chats should stay.
5. **Know the temporary or incognito mode.** Use it for one-off sensitive questions.
6. **Check shared links and connected apps.** Remove what you no longer use.
7. **Protect the account itself.** Use a strong, unique password and two-step verification.
8. **Decide your no-paste list.** Write down what never goes into a chat.
9. **Delete what you do not need.** Old chats with personal details are worth clearing.
10. **Set a reminder** to review again in a few months.

## Settings by assistant

The names below come from the providers' help pages at the time of writing, but they have been renamed before, so use them as search terms rather than exact promises.

### ChatGPT

OpenAI's help pages describe a **Data controls** area in Settings. On personal Free, Plus and Pro workspaces, sharing for model improvement is on by default, and you can turn off "Improve the model for everyone" while keeping your history. The setting applies across your devices. Memory is a separate control, so check both. **Temporary chats** do not appear in history, do not create or update memories and are not used to improve models, though OpenAI says they may be kept for up to 30 days for safety purposes. Business and Enterprise workspaces are covered by separate terms. Read the current [OpenAI data controls page](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) for details, including how feedback buttons can affect a conversation.

### Claude

On consumer plans (Free, Pro, Max), Anthropic lets you choose whether your chats and coding sessions may be used to improve Claude, in the Privacy settings; its help page currently calls this Model Improvement. Incognito chats are not used to improve Claude even when that setting is on, and conversations flagged for safety review may still be used for safety work. Commercial products such as Claude for Work and the API are covered by separate terms. See the [Claude privacy center](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) for the current text.

### Gemini

Google's Gemini help describes **Gemini Apps Activity**, also called Keep Activity, which controls whether your conversations are saved to your Google account. Defaults depend on your account and region. When it is off, Google says conversations can still be kept for a limited period to provide the service and process feedback, so read the page for the current duration. There are also auto-delete options and a "turn off and delete" choice. Work and school accounts may not let you change these settings. Check Google's [Gemini Apps Activity help page](https://support.google.com/gemini/answer/13278892).

## A comparison to keep in mind

| Control | What it usually does | What it does not do |
| --- | --- | --- |
| Training opt-out | Stops future chats being used to improve models | Remove data already used or stored |
| Memory off | Stops personalization across chats | Delete past chats by itself |
| Temporary or incognito chat | Skips memory and training use | Make the content invisible to every system |
| Deleting a chat | Removes it from your view and history | Guarantee instant erasure everywhere |
| Strong account security | Protects against someone logging in as you | Control what the provider does with data |

## Build safer habits around the settings

Settings are half the job. The rest is what you type.

- **Redact before you paste.** Replace names, addresses, account numbers and health details with placeholders like [CLIENT] or [ADDRESS].
- **Use the minimum.** Paste the paragraph that matters, not the whole file.
- **Check connectors.** Plugins, browser extensions and connected apps can widen what an assistant can reach. Review and remove those you do not use.
- **Beware of pasted content from others.** Hidden instructions in documents or web pages can steer an assistant, a risk called prompt injection.
- **Check answers.** Privacy and accuracy go together; our [hallucination guide](@guide:hallucination) shows how to verify outputs.
- **Mind long chats.** What you wrote earlier stays in the conversation's context, which our [context window guide](@guide:context) explains.

If you use AI at work, follow your employer's policy first, and ask before pasting client or customer data. For prompts that avoid private details altogether, see the [prompting guide](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide). The [best free AI tools](@guide:best-free-ai-tools) article also notes what free tiers typically trade off.

## Go deeper: classify first, then scrub

Settings only help if you know what you are protecting. A simple three-colour rule makes the decision in seconds.

### Data classification before you paste

| Colour | Examples | Rule |
| --- | --- | --- |
| Green | Public text, your own published writing | Paste freely |
| Amber | Internal notes, names, drafts, anything about customers | Redact, use temporary mode, or use an approved work account |
| Red | Passwords, card and ID numbers, health data, regulated or contract-protected data | Never paste into a consumer chat |

### A local redaction script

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

It does not catch names, street addresses or free-text secrets, so read the result before you paste. Treat it as a safety net, not a guarantee.

### Details that surprise people

- **Temporary does not mean zero retention.** OpenAI's help page says temporary chats can still be retained for up to 30 days for safety purposes, although they are not used to improve models.
- **Feedback buttons can copy a whole conversation.** Anthropic's privacy page says that using thumbs up or down stores the related conversation for up to five years, and that conversations flagged for safety review may be used for safety work.
- **Saving a temporary chat changes its status.** OpenAI notes that a saved temporary chat follows your regular settings.
- **Shared links and connectors outlive your attention.** Review them in each app's settings.

These points come from the provider pages linked above, checked on 2026-12-02, and such terms change.

### When this advice does not apply

On a managed work or school account, your administrator's policy and contract override personal toggles, so ask them first. And no setting helps if someone else gets into your account, so two-step verification still comes first.

## Run your tune-up now

Print or save the free [safety checklist](@res:safety), open each assistant's settings, and tick through the ten steps while the timer runs.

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
