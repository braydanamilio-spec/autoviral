---
id: tokens
title: What Are Tokens in AI? A Plain-English Guide
description: Tokens are the units AI models read, write and bill by. Learn how they work, how to estimate them and how to spend fewer of them.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
---

If you have ever used ChatGPT, Claude or Gemini, you have met the word **token**. It shows up in pricing pages, usage limits and error messages such as "maximum context length exceeded". Yet most explanations either skip it or bury it in math. This guide explains tokens in plain English, shows how to estimate them without any tools, and gives you practical habits that save money and time.

## What is a token?

A token is the smallest piece of text an AI language model works with. Before a model reads your message, a program called a **tokenizer** chops the text into pieces. Those pieces are tokens. The model never sees letters or whole sentences the way you do. It sees a sequence of token IDs, which are just numbers that point to entries in a fixed vocabulary.

A token can be:

- a whole common word, such as `the` or `water`
- a part of a longer or rarer word, such as `un` + `believ` + `able`
- a single character or punctuation mark
- a space combined with the word that follows it
- a chunk of code, such as `def` or `();`

The exact split depends on the model's tokenizer. Different model families use different tokenizers, so the same sentence can produce a different token count in different products.

## A quick way to estimate tokens

You do not need software for a rough estimate. OpenAI's documentation gives a rule of thumb for ordinary English text: **one token is about four characters, or about three quarters of a word**. That means:

| Text | Rough size in tokens |
| --- | --- |
| One short sentence | 15 to 25 |
| A paragraph of about 100 words | 130 to 140 |
| One page of about 500 words | 650 to 700 |
| A 5,000-word article | 6,500 to 7,000 |

Treat these as ballpark figures. Real counts vary with vocabulary, formatting and language. If you need an exact number, use the token counter that your provider offers. Anthropic, OpenAI and Google all publish tools or API endpoints for counting tokens.

## Why other languages and code often cost more

Tokenizers are built from large text collections, and English usually dominates them. As a result, English words are often a single token, while words in Portuguese, German, French or Vietnamese may be split into more pieces. The same idea expressed in two languages can therefore use noticeably different numbers of tokens. The difference depends on the tokenizer, so there is no single multiplier you can trust.

Code and structured data behave in a similar way. Indentation, brackets, quotes and long variable names all add tokens. A pretty-printed JSON file with deep nesting can be much heavier than the same information written as a short list.

The practical lesson: **measure, do not guess**, especially when you work in several languages or paste a lot of code.

## Why tokens matter

### 1. Tokens set the price

Most AI APIs charge per token. You usually pay one rate for **input tokens** (what you send) and a different, often higher, rate for **output tokens** (what the model writes back). Subscriptions such as chat apps hide this behind a monthly price, but they still limit how much you can use, and those limits are tied to token consumption.

### 2. Tokens set the memory limit

Every model has a **context window**, the maximum number of tokens it can handle in one conversation. Your prompt, the earlier messages, any attached files and the model's answer all count toward it. When you hit the limit, the app either refuses, cuts off old messages or summarizes them. Our guide to the [context window](/guides/context-window-explained/) covers this in depth.

### 3. Tokens affect speed

Models generate text one token at a time. A longer answer takes longer to arrive, and a longer input takes longer to process. If you want faster replies, ask for shorter outputs.

### 4. Tokens affect quality

More tokens are not always better. A huge, unfocused prompt can bury the important instruction. Giving the model exactly what it needs, and no more, often improves the answer as well as lowering the cost.

## How to spend fewer tokens

Here are habits that work with almost any tool.

1. **Start new chats for new topics.** A long conversation is re-sent to the model on every turn, so old, irrelevant messages keep costing you.
2. **Be specific about the output.** "Summarize in five bullet points" is cheaper and more useful than an open-ended request.
3. **Paste only what is needed.** Instead of a whole document, paste the relevant section, or ask the model to work from a short summary you wrote.
4. **Remove boilerplate.** Email signatures, repeated headers and long disclaimers add tokens without adding meaning.
5. **Use structure wisely.** A tidy bullet list is usually lighter than long paragraphs of context, but deeply nested JSON can be heavier than plain text.
6. **Reuse stable instructions.** If you send the same long instructions every time, look into [prompt caching](/guides/prompt-caching-explained/), which many providers offer to cut the cost of repeated text.
7. **Choose the right model size.** Smaller models cost less per token and are often enough for simple tasks such as classification or formatting.

## Common misunderstandings

**"One token equals one word."** Not true. Short common words are often one token, but long words, names and numbers can take several.

**"Tokens are only about what I type."** Also not true. System instructions, earlier messages, uploaded files, tool results and the model's reply all count.

**"If the answer is short, the bill is small."** Some models spend extra tokens on internal reasoning before they answer, and those reasoning tokens may be billed as output. Check your provider's documentation for how this works with the model you use.

**"All providers count the same way."** They do not. Always check the counter for the specific model you are using.

## A small worked example

Imagine you paste a 3,000-word report and ask for a summary. Using the rule of thumb, the report is roughly 4,000 tokens. You add a 50-word instruction, about 70 tokens, and receive a 200-word summary, about 270 tokens. In that single turn you sent about 4,070 input tokens and received about 270 output tokens. If you now ask a follow-up question in the same chat, many apps send the whole earlier exchange again, so the next turn begins with more than 4,300 tokens before you have typed a word. That is why starting a fresh chat, or asking the model to work from a short summary, saves so much.

## Key takeaways

- A token is a small chunk of text, roughly four characters of English.
- Input and output are both counted, and both are usually billed.
- Context windows are measured in tokens, so tokens limit how much a model can "remember" at once.
- Language, code and formatting change the count, so use a real counter when it matters.
- Short, focused prompts, fresh chats and caching are the easiest savings.

Want a one-page reminder? Download the free token cheat-sheet below and keep it next to your keyboard.

## FAQ

### How many tokens are in 1,000 words?

For ordinary English, about 1,300 to 1,400 tokens, using the rule of thumb of three quarters of a word per token. Other languages and code can produce higher counts, so use your provider's counter for an exact figure.

### Are spaces and punctuation counted as tokens?

Yes, they are part of the text the tokenizer processes. Spaces are usually attached to the following word, and punctuation marks are often separate tokens.

### Do images and files use tokens too?

Most modern models can accept images, PDFs and other files, and these are converted into tokens as well. The amount depends on the file type, size and the provider's rules, so check the documentation for your model.

### Why does the same text give different token counts in different tools?

Each model family has its own tokenizer with its own vocabulary. Different vocabularies split the same text in different ways, so counts differ.

### Can I see token usage in a chat app?

Some apps show usage or warn you when a conversation is getting long. If yours does not, estimate with the four-characters rule or paste your text into a token counter from the provider.
