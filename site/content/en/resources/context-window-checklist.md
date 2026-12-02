---
id: context
title: Context Window Checklist (printable)
description: A short routine to run before pasting a big document or continuing a long AI chat.
date: 2026-11-19
---

## Before you paste

- [ ] Do I need the whole document, or only one section?
- [ ] Did I remove boilerplate (headers, signatures, repeated text)?
- [ ] Did I write the goal and output format in one or two sentences?
- [ ] Is the question placed next to, or repeated after, the material?

## During a long chat

- [ ] Is the topic still the same? If not, start a new chat.
- [ ] Did the model stop following an early instruction? Restate it.
- [ ] Have I used more than about 20 turns? Ask for a summary.
- [ ] Am I leaving room for a long answer?

## The 200-word handoff summary

Copy this prompt when a chat gets long:

```
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Paste the result as the first message of a new chat.

## What fills the window

| Part | Counts? |
| --- | --- |
| System instructions | Yes |
| All earlier messages | Yes |
| Pasted or attached files | Yes |
| Tool and search results | Yes |
| The reply being written | Yes |

## Remember

Window sizes differ by model and plan and change often. Check the documentation of the model you use.
