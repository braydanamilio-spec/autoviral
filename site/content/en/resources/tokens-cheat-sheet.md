---
id: tokens
title: AI Tokens Explained: Myths, Facts and How to Count Them
description: What an AI token is, how to estimate it (about 4 characters or 0.75 word) and six myths that make chats cost more, with worked counting examples.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: tokens | context window | cost | prompt caching | counting
value: Six common token myths, each with a worked count you can repeat, plus a ten-point savings checklist.
image: /img/resources/tokens-cheat-sheet.svg
image_alt: Bar chart showing input tokens growing from 3,050 to 3,750 over three turns of one chat, with the English token rule of thumb.
---

A friend pastes a three-page report into a chat and asks three short questions. She thinks she spent a few hundred tokens. In many chat setups she sent about 10,200 input tokens, because each turn carried the report again. The numbers below are an example with stated assumptions, not a measurement of any one product.

![Input tokens grow with every turn of a chat|Example: a 3,000-token report plus three short questions. Illustration, not a measurement.](/img/resources/tokens-cheat-sheet.svg)

This page walks through six myths about tokens. Each one has the fact, a count you can repeat, and how to check it yourself. A printable checklist is at the end.

## First, what a token is

A token is a chunk of text the model reads or writes. It can be a whole word, part of a word, a punctuation mark or a bit of code. A program called a tokenizer cuts your text into these chunks before the model sees it. See our [plain-English LLM guide](@guide:llm-explained) for where this fits.

For ordinary English, a rough rule works well enough for planning:

| Item | Approximate tokens |
| --- | --- |
| 1 token | about 4 characters or 0.75 words |
| 100 words | 130 to 140 |
| 1 page (500 words) | 650 to 700 |
| 1,000 words | 1,300 to 1,400 |

These are estimates. Exact counts depend on the model, because each model family has its own tokenizer.

## Myth 1: "A token is a word"

**Fact.** A token is often smaller or larger than a word. Common short words are usually one token. Long or rare words split into several pieces. Numbers, emoji and code often split a lot.

**Count it.** Take 1,000 English words. With 0.75 words per token, divide: 1,000 / 0.75 = about 1,333 tokens. That matches the table.

**Verify.** Paste your own text into your provider's token counter. Anthropic documents [token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting), and OpenAI offers a [tokenizer page](https://platform.openai.com/tokenizer) for its models.

## Myth 2: "Only what I type counts"

**Fact.** Both sides count: input tokens (what you send) and output tokens (what the model writes). Providers usually price them separately. Check your provider's current pricing page for the actual rates.

**Count it.** You send a 500-word brief (about 675 tokens) and get an 800-word answer (about 1,075 tokens). That turn used about 1,750 tokens in total, and more than half of them were the reply.

**Verify.** Most APIs return a usage field with input and output counts for each call. In a chat app, look for a usage or context indicator if one exists.

## Myth 3: "Each new message starts from zero"

**Fact.** The model has no memory between calls. To keep a conversation going, the app sends earlier messages again. So each turn tends to be larger than the one before.

**Worked example (our assumptions).** A report of 3,000 tokens. Each question is 50 tokens. Each answer is 300 tokens. The app resends everything every turn and does not shorten the history.

| Turn | What is sent | Input tokens | Output |
| --- | --- | --- | --- |
| 1 | report + question | 3,050 | 300 |
| 2 | turn 1 (input + answer) + new question | 3,400 | 300 |
| 3 | turn 2 (input + answer) + new question | 3,750 | 300 |
| Total | | 10,200 | 900 |

If you had started a fresh chat with only the one section you needed (say 500 tokens), three turns would cost far less. Some apps trim or compress old messages, so your real totals may differ.

**Verify.** Call the API twice and compare the reported input counts, or watch the context meter if your app has one.

## Myth 4: "A bigger context window means I should fill it"

**Fact.** The context window is the maximum a model can handle in one conversation, input and output together. It is a limit, not a goal. A fuller window costs more and is slower, and the relevant passage can get lost among the rest. Anthropic's [context windows documentation](https://platform.claude.com/docs/en/build-with-claude/context-windows) explains what fills the window. Our [context window guide](@guide:context) covers the practical side.

**Count it.** Suppose your window is 200,000 tokens. A 600-page book at about 650 tokens per page is about 390,000 tokens. It does not fit. A 10-page chapter (about 6,500 tokens) fits easily and usually gives a sharper answer.

**Verify.** Ask a question whose answer is in the middle of a long paste and see if the model finds it. Then repeat with only the relevant part.

## Myth 5: "Other languages and code cost the same"

**Fact.** The 4-characters rule is for English prose. Many other languages, source code, JSON and tables usually need more tokens for the same meaning. The size of the difference depends on the tokenizer, so we give no fixed multiplier.

**Count it.** Do not guess. Take the same paragraph in two languages and run both through the counter. Compare the totals.

**Verify.** Always count your real data when the job is large or repeated.

## Myth 6: "Reasoning and tools are free"

**Fact.** Some models spend tokens on internal reasoning before the visible answer. Tool calls and their results also go into the context. Check your provider's documentation to see how these are billed and counted for the model you use.

**Count it.** An agent that calls a search tool five times, each result about 800 tokens, adds about 4,000 tokens before it writes anything. See our [guide to AI agents](@guide:agents) for how loops grow.

**Verify.** Read the usage fields after a tool-using run, not just the visible text.

## Common mistakes

- Estimating from the visible reply alone and forgetting the resent history.
- Pasting a full document when one section is needed.
- Keeping one chat open for days across unrelated topics.
- Trusting the 4-characters rule for code, tables or non-English text.
- Cutting tokens so hard that the prompt loses context the model needs. Fewer tokens is not always better; fewer, better tokens is.

## Go deeper

**Tokenizers differ.** The same text gives different counts under different models, so a budget built on one tokenizer can be off on another. Count with the tokenizer of the model you will call.

**Caching changes the price of repeated input.** If you send the same long instructions or document on every call, [prompt caching](@guide:caching) can lower the cost of the repeated part. Support, minimum sizes and time limits differ by provider, so read the current documentation. See [Anthropic's prompt caching docs](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Retrieval instead of pasting.** If the source is large, [retrieval (RAG)](@guide:rag) sends only the passages that matter for each question.

**Model choice.** A smaller model is often enough for simple tasks. Our [model choice guide](@guide:choosing-an-ai-model) has a decision method.

**When this advice does not apply.** If you use a flat-rate chat plan and never call an API, you may not pay per token. The context limit and speed still apply.

## FAQ

### How many tokens is 1,000 words?

For English prose, about 1,300 to 1,400. Treat it as an estimate and count with your provider's tool when it matters.

### Do I pay for tokens I do not see?

Possibly. Resent history, system instructions, tool results and reasoning can all count. Check the usage fields your provider returns.

### Does a shorter prompt always give a better answer?

No. Cut repeated and irrelevant text, but keep the facts the model cannot know. Our [prompt habits guide](@guide:prompts) shows what to keep.

### Why does my long chat get worse over time?

The context fills with old material, and key facts can get lost. Summarise the thread, then start a new chat with the summary.

### Is a token the same in every model?

No. Each model family has its own tokenizer and its own counting rules.

## Sources

Last verified: 2026-12-02.

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## Related

- [What are tokens? The full article](@guide:tokens)
- [Context window explained](@guide:context)
- [Prompt caching explained](@guide:caching)
- [Prompt teardown: bad to good](@res:prompts)
- [RAG for beginners](@guide:rag)

## Printable checklist {#print}

### What a token is

- [ ] A token is a chunk of text: a word, part of a word, a punctuation mark or a bit of code.
- [ ] Input tokens (what I send) and output tokens (what the model writes) are both counted.
- [ ] Context window = the maximum tokens in one conversation, input and output together.

### Rule of thumb (English text)

- [ ] 1 token is about 4 characters or 0.75 words.
- [ ] 100 words is 130 to 140 tokens; 1 page (500 words) is 650 to 700; 1,000 words is 1,300 to 1,400.
- [ ] Other languages, code and heavily formatted data usually need more; I use my provider's token counter for exact numbers.

### Savings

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

### Remember

- [ ] Fewer, better tokens: a focused prompt usually costs less and gives a better answer.
