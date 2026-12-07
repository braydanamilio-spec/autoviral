---
id: context
title: Why the AI Forgot Your Instructions: Context Window Troubleshooting
description: Why a long chat gets worse: five symptoms, their causes and fixes, plus a 200-word handoff prompt and token arithmetic for a typical 20-turn chat.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: context window | long chat | forgetting | handoff summary | tokens | long documents
value: A symptom-to-fix table for long chats and big pastes, a copy-ready handoff prompt, and token arithmetic showing why most "forgetting" is not a full window.
image: /img/resources/context-window-checklist.svg
image_alt: Table mapping five symptoms of a long AI chat, such as ignored rule or cut-off reply, to their likely cause and the fix.
---

Your chat was great for ten minutes. Then the AI stopped following your format, repeated itself, or ignored the last page of your document. The usual guess is "the window is full". Often it is not. A 20-turn chat with one 6,000-word document pasted in is about 17,000 tokens (we show the arithmetic below), far below the limits of most current models. The cause is usually clutter, position or drift, and each has a different fix.

![Symptoms of a long chat, their causes and fixes|Five symptoms mapped to cause and fix](/img/resources/context-window-checklist.svg)

Use this page like a repair manual: find the symptom, check the cause, apply the fix, then verify. For the background, read [the context window explained](@guide:context).

## First, what is in the window

The context window is everything the model reads for one reply. Every part below counts, and the reply you are waiting for takes space too.

| Part | Counts? |
| --- | --- |
| System instructions | Yes |
| All earlier messages | Yes |
| Pasted or attached files | Yes |
| Tool and search results | Yes |
| The reply being written | Yes |

Window sizes differ by model and plan and change often. Anthropic's [context window documentation](https://platform.claude.com/docs/en/build-with-claude/context-windows) lists different limits for different models, so check the exact model you use. Some apps also trim or summarise old messages without telling you; if behaviour changes suddenly, suspect that too.

## Symptom 1: "It ignored the last part of my document"

**Likely cause.** You pasted far more than the task needed, so the useful part sits in the middle of a long input. Liu et al. ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) found that models use information less reliably when it sits in the middle of a long input than at the start or end.

**Fix.**

- Ask: do I need the whole document, or one section? Paste the section.
- Remove boilerplate: headers, signatures, repeated text.
- State the goal and output format in one or two sentences.
- Put the question next to the material, or repeat it after. Anthropic's [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) suggests placing long documents first and the query at the end for long inputs, and says this can improve quality in its tests. Treat it as a hint to verify on your task.

**Verify.** Ask a question whose answer is only in the middle section. If it still misses, split the document and ask once per section.

## Symptom 2: "It stopped following my early instruction"

**Likely cause.** Instructions from turn 1 compete with everything said since. A rule given once, far back, is easy to lose.

**Fix.** Restate the rule in one short line at the start of your next message. For rules you need always, put them in a system prompt or project instruction instead of the chat. See [system prompts explained](@guide:system-prompts).

**Verify.** After restating, ask for one test output and check it. If the rule works again for a few turns, drift was the cause.

## Symptom 3: "The chat got longer and the quality got worse"

**Likely cause.** Topic drift. The chat holds three subjects, and old detail pulls answers sideways.

**Fix.**

- Is the topic still the same? If not, start a new chat.
- Passed about 20 turns? Ask for a summary and continue in a fresh chat. The 20 is our rule of thumb, not a documented limit.
- Use the handoff prompt below.

**Verify.** In the new chat, ask one question that needs the old decisions. If the summary is good, the answer matches.

### The 200-word handoff summary

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Paste the result as the first message of a new chat. Read it before pasting: a wrong summary carries a wrong fact into the new chat.

## Symptom 4: "The answer stopped in the middle"

**Likely cause.** Input and output share the window. A huge paste leaves little room for a long reply.

**Fix.** Leave room for a long answer: shorten the input, or ask for the output in parts ("write sections 1 to 3 first"). **Verify:** the reply now ends with a normal finish, not mid-sentence.

## Symptom 5: "It repeats or contradicts itself"

**Likely cause.** Earlier messages contain both versions of a decision (draft one and draft two), and the model has no reason to prefer the latest.

**Fix.** Say which is final: "Ignore draft 1. Version 3 is current." Or start a new chat with only the final text.

## Worked example: how big is a 20-turn chat?

Assumptions (ours, for illustration): your messages average 80 words, replies average 250 words, you pasted one 6,000-word document, and 100 tokens is about 75 English words (OpenAI's [help article](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Real tokenisers vary, so treat it as an estimate.

- Words per turn: 80 + 250 = 330, so 20 turns is 6,600 words.
- Add the document: 6,600 + 6,000 = 12,600 words.
- Tokens: 12,600 / 0.75 = **16,800 tokens**.

If your model's window is 200,000 tokens, that is 8.4 percent. Nothing has fallen out of the window. So "it forgot" here is about attention and clutter, not capacity. Trimming the document to the one relevant 1,500-word section would cut the total to 8,100 words, about 10,800 tokens.

## Common mistakes

- Starting the answer with "the window is full" before measuring.
- Continuing a chat that mixes several jobs.
- Pasting a whole report for a question about one table.
- Trusting a handoff summary without reading it.
- Assuming a large advertised window means equal quality across all of it.

## Go deeper

**Cost and speed.** Every turn resends the whole history, so a long chat costs more each turn and responds slower. If the opening part is identical across requests, [prompt caching](@guide:caching) can make that repeated prefix cheaper.

**Tools and search results.** Agents fill the window with tool output. Ask tools for small results, and clear or summarise old ones.

**Retrieval instead of pasting.** If you keep needing parts of a large corpus, [RAG](@guide:rag) sends only the relevant pieces each time.

**Where our advice does not apply.** If your tool manages context for you (automatic summaries, memory features), some steps are already done. Check its documentation. The 20-turn figure and the 200-word limit are habits that work for us, not specifications.

## FAQ

### How do I know how many tokens I used?

Use your provider's token counter or the usage field in the API response. Chat apps often show nothing, so estimate: 100 tokens is about 75 English words.

### Should I always start a new chat for each task?

For unrelated tasks, yes. For one connected task, keep one chat and summarise when it gets long.

### Does a bigger window fix forgetting?

It removes the hard limit, not the attention problems. Position and clutter still matter, so keep inputs focused.

### Where should I put my question in a long prompt?

Next to the material, or repeated after it. Check which works better on your own task.

### Is the handoff summary safe for private data?

It copies whatever the chat contained. Remove anything you would not paste into a new tool. See [using AI safely](@guide:safety).

## Sources

Last verified: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

The token arithmetic is our own estimate from the stated assumptions, not a measurement.

## Related

- [Context window explained](@guide:context)
- [What are tokens](@guide:tokens)
- [Prompt caching explained](@guide:caching)
- [RAG for beginners](@guide:rag)
- [Build a tiny RAG and test it](@res:rag)

## Printable checklist {#print}

### Before you paste

- [ ] Do I need the whole document, or only one section?
- [ ] Did I remove boilerplate (headers, signatures, repeated text)?
- [ ] Did I write the goal and output format in one or two sentences?
- [ ] Is the question placed next to, or repeated after, the material?

### During a long chat

- [ ] Is the topic still the same? If not, start a new chat.
- [ ] Did the model stop following an early instruction? Restate it.
- [ ] Have I used more than about 20 turns? Ask for a summary.
- [ ] Am I leaving room for a long answer?

### When it gets long

- [ ] I used the 200-word handoff summary and pasted it as the first message of a new chat.
- [ ] I remember what fills the window: instructions, earlier messages, files, tool results and the reply.
- [ ] I checked the documentation of my model, because window sizes differ and change often.
