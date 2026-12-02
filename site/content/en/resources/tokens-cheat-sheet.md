---
id: tokens
title: Token Cheat-Sheet (printable)
description: One page with token rules of thumb, a size table and a 10-point checklist for spending fewer tokens.
date: 2026-11-18
---

## What a token is

- A token is a chunk of text: a word, part of a word, a punctuation mark or a bit of code.
- Input tokens (what you send) and output tokens (what the model writes) are both counted.
- Context window = the maximum tokens a model can handle in one conversation, input and output together.

## Rules of thumb (English text)

| Item | Approximate tokens |
| --- | --- |
| 1 token | about 4 characters or 0.75 words |
| 100 words | 130 to 140 |
| 1 page (500 words) | 650 to 700 |
| 1,000 words | 1,300 to 1,400 |

Other languages, code and heavily formatted data usually need more. For exact numbers use the token counter of your provider.

## Savings checklist

- [ ] I start a new chat when the topic changes.
- [ ] I ask for a specific output format and length.
- [ ] I paste only the relevant part of a document.
- [ ] I removed signatures, repeated headers and boilerplate.
- [ ] I replaced long explanations with a short bullet list.
- [ ] I reuse stable instructions with prompt caching when my provider supports it.
- [ ] I use a smaller model for simple tasks.
- [ ] I checked the real token count for important or expensive jobs.
- [ ] I know that reasoning and tool results can add tokens.
- [ ] I asked the model to summarize long threads before continuing.

## Remember

Fewer, better tokens: a focused prompt usually costs less and gives a better answer.
