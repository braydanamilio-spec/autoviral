---
id: context
title: Context Window Problems: Why Your AI Forgets
description: Troubleshoot context window problems: forgotten instructions, drifting answers, too-long errors and ignored facts, with ranked causes and fixes.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Adds a context-budget formula, a long-document prompt template, a position self-test and a failure-mode list, all tied to primary sources.
verified: 2026-12-06
sources: Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic, Prompting best practices (long context)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: troubleshooting
opening: mistake
---

The most common mistake with long AI chats is blaming the model. "It forgot what I said" feels like carelessness, so people repeat themselves louder. In most cases the model did not forget anything. The text was never on its desk, or it was buried so deep that it barely counted. The desk is the **context window**: the maximum amount of text, measured in [tokens](@guide:tokens), that a model can consider at one time. The model does not remember you between turns. Each reply is written from the text it receives again as input, and the window is the size limit for that input plus the reply it is about to write.

This page is organised by symptom. Find yours, read the likely causes in ranked order, run the quick check, then apply the fix.

## Symptom index

| What you see | Most likely cause | Jump to |
| --- | --- | --- |
| It forgot my first instruction | Old messages were dropped or buried | Symptom 1 |
| Answers get vaguer as the chat grows | Diluted attention on a cluttered window | Symptom 2 |
| "Too long" or a 400 error | Input plus reply exceeds the window | Symptom 3 |
| It misses a fact I pasted | Fact sits in the middle of a very long input | Symptom 4 |
| The chat is slow and expensive | Everything is resent on every turn | Symptom 5 |

## Symptom 1: "It forgot what I told it at the start"

**Likely causes, ranked**

1. The app silently dropped the oldest messages when the window filled. Products handle a full window in three ways: they refuse, they drop old messages, or they summarize older parts and keep the summary.
2. The instruction is still there but is buried under many later messages.
3. A "memory" feature inserted other text that competes with it. Memory saves selected facts and re-inserts them into future chats, so it uses the window again each time.

**How to confirm.** Ask: "Quote my first instruction word for word." If it cannot, the text is gone (cause 1). If it quotes it but ignores it, suspect cause 2.

**Fix.** Restate the key rules in a recent message, keep rules short, and put standing rules in a system prompt where the product allows (see [system prompts](@guide:system-prompts)). For long projects, start a new chat with a summary: "Summarize our decisions, open questions and constraints in under 200 words." This is manual context compression and works in any app.

## Symptom 2: "Answers get worse as the chat gets longer"

**Likely causes, ranked**

1. Clutter. Old, half-relevant text competes with your current question for attention. Anthropic's docs describe this as "context rot": as token count grows, accuracy and recall degrade.
2. Contradictions between early and late instructions.
3. Large tool or search outputs pasted into the chat and never removed.

**How to confirm.** Paste your latest question into a brand-new chat with only the facts it needs. If the answer is clearly better, clutter was the problem.

**Fix.** New task, new chat. Carry over only a short summary. Do not fill the window just because you can: a big window lets you include more, but it can be slower and costlier on every turn.

## Symptom 3: "Message too long" or an API 400 error

**Likely causes, ranked**

1. Input alone exceeds the window.
2. Input fits, but input plus the reserved reply does not.
3. Hidden input you did not count: system prompt, tool definitions, retrieved documents, images, thinking tokens.

**How to confirm.** Count with your provider's tool instead of guessing. As a rough guide, OpenAI's [token help article](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) puts 100 tokens at about 75 English words, so 100,000 tokens is on the order of 75,000 words. Sizes differ by model and plan: Anthropic's [context window documentation](https://platform.claude.com/docs/en/build-with-claude/context-windows) says up to 1 million tokens on some models and 200,000 on others. Check the exact model you use.

**Fix.** Send the relevant slice, not the whole file: paste chapter 3 if only chapter 3 matters, or share a function and its direct dependencies instead of the whole repository. For large document collections, [retrieval (RAG)](@guide:rag) finds the relevant passages for you. Lower the requested reply length if the reply is what tips it over.

## Symptom 4: "It ignored a fact I pasted"

**Likely causes, ranked**

1. Position. Liu et al., ["Lost in the Middle"](https://arxiv.org/abs/2307.03172), found that models use information less reliably when it sits in the middle of a long input than at the start or end.
2. The question is far from the material it refers to.
3. The fact was ambiguous or phrased differently from the question.

**How to confirm.** Run the position self-test in "Go deeper" below. It takes about 10 minutes and gives you evidence for your own model.

**Fix.** Put long material first and the question last, restate the question at the end, and ask the model to quote the passage it relies on. A template is below.

## Symptom 5: "The chat is slow and expensive"

**Likely causes, ranked**

1. The whole conversation is resent each turn, so cost and delay grow with chat length.
2. Big tool outputs are resent on every turn of an agent loop (see our [agents guide](@guide:agents)).
3. A long, unchanged prefix is being recomputed every time.

**How to confirm.** Look at the usage numbers returned by the API or shown by your app. Input tokens growing every turn confirms cause 1.

**Fix.** Summarize history, trim tool results, and reuse stable text with [prompt caching](@guide:caching) where the provider supports it. Caching changes what you pay, not whether the text counts toward the window.

## Go deeper

**Budget formula.** Usable input = window - reserved output - system prompt - tool definitions. Everything in a request counts, including tool results, images and, on many models, thinking tokens. Example with assumed numbers: 200,000 window, 8,000 reserved for the reply, 2,000 system prompt, 3,000 tools leaves about 187,000 for documents and history.

**Limit behavior (Anthropic API, per its docs).** If the input alone exceeds the window, the API returns a 400 error. On newer models, input plus max output can exceed the window and generation then stops with a dedicated stop reason. Other providers differ, so test.

**Template for long documents.** Put the material first and the question last:

```
<documents>
  <document><source>[file name]</source><document_content>[text]</document_content></document>
</documents>
<instructions>[rules, output format, "quote the passage you rely on"]</instructions>
<question>[your question, restated here at the end]</question>
```

Anthropic's [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recommends this order for inputs of 20,000 tokens or more and reports that a query at the end can improve quality in its tests. Treat that as a hint to verify on your task.

**Position self-test (10 minutes).** Pick a long document and a fact you know. Ask the same question with the fact near the start, middle and end. Run each three times and record hits.

| Fact position | Run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- |
| Start | | | |
| Middle | | | |
| End | | | |

This is your own evidence for your own model. Our article does not publish a benchmark.

**Failure modes:**

- Silent truncation in chat apps, so rules vanish.
- Resending huge tool outputs on every turn of an agent.
- Memory features adding hidden text.

**When this does NOT apply.** For short chats and small files, none of this matters. And if a provider offers server-side summarizing of old turns, check how it works before building your own. For coding sessions, how project files and sessions use the window is covered in our [Claude Code guide](@guide:claude-code).

## Key takeaways

- The context window is the maximum tokens a model can handle at once, input and output together.
- Instructions, history, files, tool results and the reply all share that space.
- Long chats can degrade before they hit the limit, so keep them focused.
- Summaries, fresh chats, targeted excerpts and caching are the main fixes.
- Window sizes change often. Check the documentation for your exact model.

Our free [context window checklist](@res:context) below gives you a short routine to run before you paste a big document or continue a long chat. For prompt structure, see our [prompt habits](@guide:prompts).

**Sources (checked 2026-12-06)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## FAQ

### Is the context window the same as the model's memory?

Roughly, it is the model's short-term working memory for the current response. It is not long-term storage. Memory features in some apps are a separate layer that re-inserts saved facts into the window.

### Does a bigger context window always give better answers?

No. A bigger window lets you include more material, but very long inputs can be slower, costlier and sometimes less reliable at using details from the middle. Focused context usually wins.

### Why did the AI forget my first instruction?

Either the conversation exceeded the window and the oldest messages were dropped, or the instruction was buried among many later messages. Restate key rules and keep chats short.

### How can I check how much of the window I have used?

Some apps and APIs display usage. Otherwise, estimate with the rule of about four characters per token or use your provider's token counter.

### Can I make the window bigger?

Not by yourself. It is a property of the model and sometimes of your plan. What you can do is use it more efficiently or pick a model with a larger window.
