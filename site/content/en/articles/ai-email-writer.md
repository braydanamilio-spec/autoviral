---
id: ai-email-writer
title: AI Email Writer: Draft Tricky Emails in Your Own Voice
description: Use an AI email writer to draft a tricky client email, tune the tone and keep it sounding like you, without leaking private details or sending errors.
date: 2026-12-24
publish_at: 2026-12-24T14:00
order: 112
category: prompting
tags: AI email writer|email prompts|professional writing
tagkeys: email-writer|email-prompts|professional-writing
flow: Define the goal>Give context>Draft>Tune the tone>Check and send
glance: Best use=Drafts and tone tuning|Never share=Private client data|Final step=You read and send
anchors: AI email writer|write emails with AI|AI email assistant|email prompts|AI to write emails
sources: Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;Google Workspace Help: Help me write in Gmail|https://support.google.com/mail/answer/13955415;;Microsoft Support: Copilot in Outlook|https://support.microsoft.com/en-us/copilot-outlook
related: prompts, safety, prompt-engineering-guide, ai-resume-builder
level: Beginner
verified: 2026-12-02
value: A reusable style-note plus pre-send audit prompt pair for AI-drafted emails, a stakes-based decision table for when to draft with AI at all, and thread-leakage pitfalls most guides ignore.
format: teardown
opening: quote-from-docs
---

Anthropic's prompting guide boils the craft down to a habit you already have: brief the model the way you would brief a capable new colleague who has never seen your project, with clear instructions and the context they lack ([Anthropic: prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), paraphrased). Most **AI email writer** disappointments are a missing brief, not a weak model.

The fastest way to see this is to take one realistic request apart. Below is a typical first attempt, labelled as an example, and we dissect it line by line: what it asks, what the model is forced to guess, and the rewrite that fixes each gap.

## The specimen: one delay email, first attempt

Illustrative example (invented for this teardown; the situation is typical, not a case study). A freelance designer must tell a long-standing client that delivery will be two weeks late. The first prompt:

```text
Write an email to my client saying the project is delayed. Make it professional.
```

A model can only fill the blanks with the most average choices. Expect a draft with "I hope this email finds you well", a vague "unforeseen circumstances", an apology that sounds larger than the problem, and often an invented new date or an offer you never made. Nothing is wrong with the model here. The prompt left four decisions open, and the model made them for you.

## Line-by-line dissection

| Fragment of the prompt | What the model must guess | Failure you will see |
| --- | --- | --- |
| "Write an email" | Length, structure, subject line | Five paragraphs where three sentences would do |
| "to my client" | Relationship, seniority, first name or surname | A stiff opening to someone you know well |
| "the project is delayed" | Why, by how long, what happens next | Invented reason, invented date |
| "Make it professional" | Warm or cold, apologetic or firm | Generic corporate filler |
| (missing) | Rules about what NOT to add | Promises, discounts, admissions of fault |

Every row maps to one of five parts of a good brief: who is writing and reading, the goal, the facts and only the facts, tone and length, and rules. That is the whole system. The rest of this page is annotated rewriting.

## The rewrite, annotated

```text
Write an email from me, a freelance designer, to a client I have       <- who writes, who reads
worked with for two years.                                             <- relationship
Goal: tell them delivery is two weeks later than planned and           <- one goal
propose a call on Thursday.
Facts: their feedback arrived a week late. New delivery date: the 28th.<- facts only
Tone: warm, direct, no grovelling. Under 150 words.                    <- tone and length
Use only the facts above. Do not add promises, discounts or reasons.   <- the rule that saves you
If you need information, ask me. Give two subject line options.
```

(Remove the arrow comments before sending the prompt; they are annotations for this page.)

Before and after, as a diff of what changed in the output behaviour:

```diff
- Write an email to my client saying the project is delayed. Make it professional.
+ Write an email from me, a freelance designer, to a client of two years.
+ Goal: delivery two weeks later; propose a Thursday call.
+ Facts: feedback arrived a week late; new date the 28th.
+ Tone: warm, direct, under 150 words. Use only these facts; ask if unsure.
```

The last two lines carry most of the value. "Use only the facts above" stops invention, and "ask me" turns a silent guess into a question you can answer. For a general guide to this craft, see our [guide to writing better prompts](@guide:prompts) and the [prompt engineering guide](@guide:prompt-engineering-guide).

## Teardown of the voice problem

Even the rewritten brief can produce a draft that sounds like a stranger. Look at three typical symptoms in a draft and the one-line fix for each:

| In the draft | Why it is there | Fix to add to the prompt |
| --- | --- | --- |
| "I hope this finds you well" | Most common opening in training text | "Never use: I hope this finds you well, circle back, exclamation marks" |
| Long, even sentences | No voice sample | Paste two short emails you wrote: "Match sentence length and warmth" |
| Heavy apology | Models lean toward agreeable | "Factual, no admission of fault" (and get legal wording checked by a qualified person if it matters) |

Then edit two or three words by hand so the email carries your fingerprints. If the draft keeps drifting after many edits, restart from your own bullets rather than patching.

## Tone is a parameter, not a gamble

Once the facts are fixed, you can ask for several tones in seconds and choose. A useful starting table:

| Situation | Tone request | Watch for |
| --- | --- | --- |
| Bad news | "Honest, calm, solution-focused" | Hiding the news or over-apologising |
| Late payment | "Polite but firm, clear next step" | Sounding threatening |
| Declining | "Kind, brief, no false hope" | Vague maybes |
| Writing upward | "Respectful, concise, ask first" | Too much background |
| Chasing silence | "Light, no guilt, easy to reply to" | Passive-aggressive phrasing |

For anything with legal, financial or HR consequences, use AI for wording only and have a qualified person review the content.

## Go deeper: the audit prompt, the stakes rule and leaks

A separate second prompt catches what the writing prompt invented. Run it in a new chat, pasting only the draft and your fact list:

```text
FACTS: [your facts]
DRAFT: [the email]
List every date, amount, name, commitment and request in the draft. Mark each as IN FACTS or NOT IN FACTS.
Then list anything a reader could take as a promise. Do not rewrite.
```

Save a reusable style note too, and paste it at the start of each chat: your role, your style, phrases you never use, your sign-off, and the rules "use only the facts I give you; if a fact is missing, ask me". How much of this to apply depends on risk:

| Stakes | Example | Approach |
| --- | --- | --- |
| Low | Meeting reschedule | Draft, skim, send |
| Medium | Delay notice | Your bullets, AI wording, audit prompt, you send |
| High | Contract dispute, HR, legal or regulated notice | Write it yourself; AI may check tone only; get review |
| Emotional | Condolences, apology to a friend | Your own words |

**Privacy.** Email holds other people's information. Replace passwords, bank or card details, identity numbers, health information and confidential terms with placeholders such as [CLIENT] and [AMOUNT], and paste only the last message of a thread, not the whole chain, since old quoted text and other people's details travel with it. Check your tool's data settings; OpenAI documents its options in the [data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq). Follow your employer's AI policy, and see our guide on [using AI safely](@guide:safety).

**Built-in helpers.** Gmail has [Help me write](https://support.google.com/mail/answer/13955415) and Outlook has [Copilot](https://support.microsoft.com/en-us/copilot-outlook). Google's help page says Help me write needs an eligible Google Workspace or Google AI plan and that personal accounts are limited to certain regions (checked 2026-12-02), so read your provider's page to see what applies to you.

**Other pitfalls.** Reply-all and wrong-recipient mistakes are not fixed by better wording, so check To and Cc last. For a second language, ask for a back-translation into your own language to check the meaning. Facts the model cannot know, such as your contract or project status, are where it invents; see [AI hallucinations](@guide:hallucination).

**When this does NOT apply.** Very short routine replies ("Thanks, received") need no system. Teams under strict communication rules, such as regulated finance or healthcare, should use only approved templates and tools.

## Take the template with you

Our free [prompt template cheat sheet](@res:prompts) includes ready-made structures you can adapt for emails, summaries and replies. If you are building a job-search toolkit, pair it with our guide to an [AI resume builder](@guide:ai-resume-builder), and browse the [best free AI tools](@guide:best-free-ai-tools) to choose an assistant.

## Key takeaways

- A weak AI email is usually a weak brief: each vague phrase makes the model guess.
- Use five parts: who, goal, facts, tone and length, and rules such as "use only these facts".
- Fix generic voice with a sample of your writing and a list of banned phrases.
- Run a separate audit prompt on the draft, then read, check To and Cc, and send it yourself.
- Match the effort to the stakes, and never paste private details you would not share.

## FAQ

### Can I use AI to write emails at work?

Often yes, but check your employer's AI policy first, especially if the email includes client or company data. Use approved tools and keep confidential details out of the prompt.

### How do I make AI emails sound less robotic?

Paste a short sample of your real writing, specify the tone and the relationship, and ban phrases you dislike. Then edit a few words by hand. Asking for two or three variations and combining the best parts also works well.

### Is it safe to paste a client's email into ChatGPT?

It depends on the data and your tool's settings. Remove names, numbers and confidential information, or replace them with placeholders, and review the provider's data controls. For regulated or confidential material, use only tools your organisation has approved.

### What is the best AI email writer?

There is no single best one. General assistants such as ChatGPT, Claude and Gemini can draft emails well, and email apps offer built-in helpers. Features, limits and pricing change often, so test a real email on one or two and compare tone and accuracy.

### Should I tell people an email was written with AI?

There is no universal rule. Many people use AI as an editor and treat the email as their own, as long as the content is accurate and they take responsibility for it. Follow your workplace or school policies, and be transparent if asked.
