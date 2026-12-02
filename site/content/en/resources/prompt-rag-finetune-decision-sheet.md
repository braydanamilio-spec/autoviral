---
id: choose-approach
title: Prompt, RAG or Fine-Tune Decision Sheet (printable)
description: A one-page sheet to decide between prompting, RAG and fine-tuning, with a symptom table and an evaluation checklist.
date: 2026-12-02
---

## The order to follow

1. Define what a good answer looks like.
2. Try **prompting** first.
3. Add **RAG** if the model lacks knowledge.
4. Consider **fine-tuning** for behavior, style or format at scale.

## At a glance

| | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Changes | What you ask | What the model sees | How the model behaves |
| Best for | Most tasks, tone, format | Private or changing knowledge | Consistent style or format at scale |
| Effort | Low | Medium | High |
| Speed to change | Minutes | Hours to days | Longer |
| Weak at | Missing facts | Style and deep skills | Adding changing facts |

## Which symptom?

| What I see | Try |
| --- | --- |
| Vague answers or wrong format | Better prompt and examples |
| Does not know our documents | RAG |
| Facts change often | RAG |
| Must show sources | RAG |
| Same strict voice every time at high volume | Fine-tuning |
| Prompt is huge and still inconsistent | Fine-tuning or restructure |

## Evaluation checklist

- [ ] I wrote 20 to 50 realistic test cases.
- [ ] I included tricky cases and "I don't know" cases.
- [ ] I defined scoring: correct, right format, right tone.
- [ ] I kept some cases aside as a final check.
- [ ] I measured before making any change.
- [ ] I changed one thing at a time and re-ran the same cases.

## Before choosing a costly option

- [ ] I proved prompting is not enough.
- [ ] I know who will maintain the documents or training data.
- [ ] I checked the provider's current documentation for support and limits.

## Remember

Prompt first, retrieve for knowledge, fine-tune for behavior, and let evidence decide.
