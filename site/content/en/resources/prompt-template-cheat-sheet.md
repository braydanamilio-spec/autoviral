---
id: prompts
title: Prompt Template and Teardown: From Weak Prompt to Strong
description: Take one weak prompt apart, rebuild it with a six-line template and seven habits, and learn to diagnose weak AI answers with a symptom-and-fix table.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: prompts | prompt template | prompt engineering | ai writing | troubleshooting
value: A real before-and-after prompt teardown that shows which change fixes which symptom, plus a reusable six-line template.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: Side-by-side comparison of a one-line weak prompt and an improved prompt, with the four changes that matter most.
---

Most weak AI answers come from a thin prompt, not a weak model. "Write a post about our new app" is seven words, and the model has to guess the audience, the length, the tone and the features. This page takes that one prompt apart, rebuilds it in four moves, and shows what each move fixes.

![A one-line prompt, rebuilt in four moves|Before and after. The right-hand prompt supplies facts, audience, format and an exit for missing information.](/img/resources/prompt-template-cheat-sheet.svg)

## The teardown

### Before

```
Write a post about our new app.
```

What the model must guess: who reads it, what the app does, how long the post is, what tone to use, which claims are allowed. A model that has to guess will often produce a long, generic post with features you never built. That is a prompt problem, and you can fix it without changing the tool.

### After

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

This is our own example, written for this page. The prompt has about 100 words, so it costs a few hundred tokens more than the one-liner. See our [token guide](@res:tokens) for how to count that.

### What changed and why

| Change | Where it shows | Why it helps |
| --- | --- | --- |
| Facts supplied | the "Facts" block | The model cannot know your product. Without facts it invents some. |
| Audience named | "small shops, not technical" | Word choice, length and detail follow the reader. |
| Format and limit | "90 words, three bullets" | You get something you can check in seconds. |
| An exit for missing facts | "write UNKNOWN" | The model has a safe option other than making things up. |

The role line is the smallest change in the list. It helps tone a little. The facts and the exit do the heavy lifting.

## The template, one line at a time

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Role.** What it is: a short description of who the model should act as. Why: it sets vocabulary and level. How to verify: read the first two sentences of the answer; do they sound like that person?
- **Goal.** What it is: the purpose of the result. Why: "to announce" and "to persuade" lead to different drafts. How to verify: can you say in one sentence what the output is for?
- **Context.** What it is: the facts and material the model cannot know. Why: it replaces guesses with your data. How to verify: highlight each claim in the answer and find it in your context.
- **Task.** What it is: the single thing to do. Why: mixed tasks give mixed results. How to verify: does the answer do exactly one job?
- **Format.** What it is: structure, length, tone. Why: it makes output checkable and reusable. How to verify: count words and bullets.
- **Quality bar.** What it is: rules, plus permission to say "unknown". Why: it reduces made-up facts. How to verify: test with one fact deliberately removed and check that the answer says UNKNOWN.

## The seven habits

1. **State the goal and the audience.** Without them, the model writes for nobody in particular.
2. **Add the context the model cannot know.** Names, numbers, policies, the pasted source.
3. **Describe the exact output format and length.** "Table with three columns", "150 words".
4. **Include one or two examples when style matters.** A sample sentence teaches tone faster than adjectives.
5. **Split the big task into steps.** Outline first, then draft, then edit. Check each step before the next.
6. **Define what good looks like.** Include "say if unsure".
7. **Iterate with specific feedback.** "Shorten the second bullet and drop the word 'revolutionary'" beats "try again". Our [prompt engineering guide](@guide:prompt-engineering-guide) goes further.

## Diagnose a weak answer

| Symptom | Fix |
| --- | --- |
| Too generic | Add audience and a concrete scenario |
| Wrong format | Specify structure and length |
| Too long | Set a word count or number of items |
| Made-up facts | Supply source text; allow "unknown" |
| Ignores a rule | Put it at the end, short and explicit |
| Inconsistent | Add an example and a checklist |

## Common mistakes

- Pasting a long document and asking something vague about it.
- Giving five goals in one prompt.
- Describing the style with adjectives only ("professional but fun") and no example.
- Asking for facts the model cannot know, then trusting the answer.
- Retrying the same prompt again and again instead of changing it.
- Treating one lucky answer as proof. Run a prompt a few times before you rely on it.

## Go deeper

**Order matters.** Putting a long source text first and the question after it often works better than the reverse. Anthropic's [prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) is the primary reference for patterns such as clear instructions, examples and structured tags.

**Reusable instructions belong in a system prompt.** If you paste the same role and rules every time, move them to a system prompt. See [system prompts explained](@guide:system-prompts). Stable text can also be cached; see [prompt caching](@guide:caching).

**Test prompts like code.** Keep five real inputs and the output you expect. Re-run them after each prompt edit. A change that fixes one case can break another, and you only see that with a fixed test set.

**When this advice does not apply.** Short factual questions need no template. For a quick "what does this error mean?" a plain sentence is fine. Over-specifying can also make output stiff, so drop lines that do not help.

## FAQ

### Do I need a role line every time?

No. It often helps tone, but facts, format and the exit for missing information usually matter more.

### How long should a prompt be?

As long as it needs to carry the facts and constraints, and no longer. The example above is about 100 words.

### Why does the model still add facts I did not give?

Models fill gaps by default. Say "use only the facts above" and allow UNKNOWN. Then verify important claims yourself. Our [hallucination guide](@guide:hallucination) explains why this happens.

### Can I use the same template in any AI tool?

Yes, it is plain text. Different tools treat long inputs and instructions a little differently, so test with a real example.

### Is it safe to paste company data into a prompt?

Not always. Check how your tool uses your conversations before you paste anything private. Our [safety guide](@guide:safety) covers the basics.

## Sources

Last verified: 2026-12-02.

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## Related

- [Write better prompts](@guide:prompts)
- [Prompt engineering guide](@guide:prompt-engineering-guide)
- [System prompts explained](@guide:system-prompts)
- [Token myths and counting](@res:tokens)
- [AI hallucinations explained](@guide:hallucination)

## Printable checklist {#print}

### Fill-in template

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Seven habits

- [ ] I stated the goal and the audience.
- [ ] I added the context the model cannot know.
- [ ] I described the exact output format and length.
- [ ] I included one or two examples when style matters.
- [ ] I split the big task into steps.
- [ ] I defined what good looks like, including "say if unsure".
- [ ] I will iterate with specific feedback, not just "try again".

### Diagnose a weak answer

- [ ] Too generic: I added audience and a concrete scenario.
- [ ] Wrong format: I specified structure and length.
- [ ] Too long: I set a word count or number of items.
- [ ] Made-up facts: I supplied source text and allowed "unknown".
- [ ] Ignores a rule: I put it at the end, short and explicit.
- [ ] Inconsistent: I added an example and a checklist.

### Before you send

- [ ] No passwords, private customer data or confidential files.
- [ ] I know how this tool uses my conversations.
- [ ] I will verify important facts myself.
