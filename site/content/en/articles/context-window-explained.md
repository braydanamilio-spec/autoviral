---
id: context
title: The Context Window Explained: AI's Working Memory
description: What a context window is, what fills it, why long chats get worse, and practical ways to manage it with ChatGPT, Claude or Gemini.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Adds a context-budget formula, a long-document prompt template, a position self-test and a failure-mode list, all tied to primary sources.
verified: 2026-12-02
---

You paste a long document into an AI assistant, ask five questions, and somewhere around question six the answers start drifting. Or the app tells you the conversation is too long. The cause is almost always the same thing: the **context window**. Understanding it turns a confusing limitation into something you can manage on purpose.

## What is a context window?

The context window is the maximum amount of text, measured in [tokens](@guide:tokens), that a model can consider at one time. Think of it as the model's **working memory** or a desk of fixed size. Everything the model needs for the current answer has to fit on the desk. Anything that does not fit is simply invisible to it.

A language model does not remember you between conversations in the way a person does. Each time it replies, it receives the relevant text again as input, and the context window is the size limit for that input plus the reply it is about to write.

## What counts toward the window?

People often assume only their latest message counts. In reality the window usually holds all of these:

- **System instructions** set by the app or by you, such as "You are a helpful tutor."
- **The whole conversation so far**, your messages and the model's earlier answers.
- **Attached or pasted material**: documents, code, spreadsheets, web pages, images.
- **Tool and search results** that the app fetched on your behalf.
- **The reply being written**, which also needs room.

That is why a chat can feel fine for ten turns and then suddenly hit the limit. Every turn adds to the pile.

## How big are context windows?

Sizes have grown a lot over the years, from a few thousand tokens to hundreds of thousands. Anthropic's [context window documentation](https://platform.claude.com/docs/en/build-with-claude/context-windows) says its window is up to 1 million tokens depending on the model, with other models at 200,000. Sizes differ by model and by product tier, and they change often, so check the documentation of the exact model you use rather than relying on a number you saw in an article. As a rough guide, OpenAI's [token help article](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) puts 100 tokens at about 75 English words, so 100,000 tokens is on the order of 75,000 words.

A bigger window is useful, but it is not magic.

## What happens when you hit the limit?

Different products handle a full window differently:

1. **They refuse** and ask you to shorten the input or start a new chat.
2. **They drop the oldest messages** silently, so the model forgets the beginning.
3. **They summarize** older parts of the conversation and keep the summary instead.

Option 2 explains a common complaint: "It forgot what I told it at the start." The instruction was probably pushed out of the window.

## Why long conversations get worse even before the limit

Researchers (Liu et al., ["Lost in the Middle"](https://arxiv.org/abs/2307.03172)) found that models use information less reliably when it sits in the middle of long inputs than at the start or end. Anthropic's docs describe a similar effect as "context rot": as token count grows, accuracy and recall degrade. Even without that effect, a long chat is full of old, half-relevant text that competes for attention with your current question. A giant context can also be slower and more expensive, because more tokens must be processed on every turn.

So a window being large does not mean you should fill it. Treat it as a budget.

## Practical ways to manage the window

### Put the most important instructions where they will be seen

State your goal, constraints and output format clearly, and repeat key rules in a later message if the chat is long. In a long document task, place the question close to the material it refers to, or restate it at the end.

### Start fresh when the topic changes

New task, new chat. You lose nothing important, and the model starts with a clean desk. If you need continuity, write a short summary of decisions so far and paste it into the new chat.

### Summarize instead of dragging everything along

Ask the model: "Summarize our decisions, open questions and constraints in under 200 words." Then start a new chat with that summary. This is manual context compression, and it works in any app.

### Send the relevant slice, not the whole file

If only chapter 3 matters, paste chapter 3. For code, share the function and its direct dependencies rather than the entire repository. For very large collections of documents, consider [retrieval (RAG)](@guide:rag), which finds the relevant passages automatically.

### Reuse repeated context cheaply

If you send the same long instructions or reference material on every request, [prompt caching](@guide:caching) can lower the cost and latency of the repeated part on providers that support it.

### Keep the output budget in mind

The reply needs space too. If you paste a very long input and ask for a very long output, the total may exceed the limit even though the input alone fits.

## Context window versus memory features

Many assistants now offer a "memory" feature that stores facts about you across chats. This is separate from the context window. Memory features save selected information and insert it into future conversations, which means it consumes some of the window again each time. It does not give the model unlimited recall. The window remains the hard limit for any single response.

## A simple mental model

Picture a whiteboard of fixed size. Each turn, you and the app write on it. When it is full, someone must erase something or start a new board. The model can only reason about what is on the board right now. Your job is to keep the board tidy: write what matters, erase what does not, and put the key facts where they are easy to find.

## Go deeper

**Budget formula.** Usable input = window - reserved output - system prompt - tool definitions. Everything in a request counts, including tool results, images and, on many models, thinking tokens. Cached prefixes still occupy the window: caching changes what you pay, not whether they count. Example with assumed numbers: 200,000 window, 8,000 reserved for the reply, 2,000 system prompt, 3,000 tools leaves about 187,000 for documents and history. Count with the provider's tool instead of guessing.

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

**Self-test (10 minutes).** Pick a long document and a fact you know. Ask the same question with the fact near the start, middle and end. Run each three times and record hits. This is your own evidence for your own model; our article does not publish a benchmark.

**Failure modes:**

- Silent truncation in chat apps, so rules vanish.
- Resending huge tool outputs on every turn of an agent.
- Filling the window because you can, then paying for slow, diluted answers.
- Memory features adding hidden text.

**When this advice does NOT apply.** For short chats and small files, none of this matters. And if a provider offers server-side summarizing of old turns, check how it works before building your own.

## Key takeaways

- The context window is the maximum tokens a model can handle at once, input and output together.
- Instructions, history, files, tool results and the reply all share that space.
- Long chats can degrade before they hit the limit, so keep them focused.
- Summaries, fresh chats, targeted excerpts and caching are the main tools.
- Window sizes change often. Check the documentation for your exact model.

Our free [context window checklist](@res:context) below gives you a short routine to run before you paste a big document or continue a long chat. For coding sessions, see [Claude Code](@guide:claude-code), and for prompt structure our [prompt habits](@guide:prompts).

**Sources (checked 2026-12-02)**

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
