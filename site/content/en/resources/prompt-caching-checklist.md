---
id: caching
title: Prompt Caching Checklist (printable)
description: A pre-launch checklist to structure prompts so repeated text is reused and your AI costs stay lower.
date: 2026-11-20
---

## Is caching right for this prompt?

- [ ] The same long text (instructions, documents, examples) is sent many times.
- [ ] Requests arrive often enough to reuse the cache before it expires.
- [ ] The prompt is longer than the provider's minimum cacheable length.

If all three are true, caching is likely to help.

## Structure

- [ ] Stable content comes first: instructions, reference material, examples.
- [ ] Changing content comes last: the user's current question.
- [ ] No timestamps, user names or random IDs near the top.
- [ ] Tools, examples and documents are always in the same order.
- [ ] I avoid tiny wording edits to the stable part.

## Verify

- [ ] I read the usage report: cache write, cache read and normal input tokens.
- [ ] Cache reads are above zero on the second and later requests.
- [ ] If reads are zero, I diff two consecutive prompts to find the first difference.

## Prefix picture

```
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

## Reminders

- Prices, minimum lengths and lifetimes change. Check your provider's current documentation.
- Caching does not change answers. It changes how repeated input is processed and billed.
