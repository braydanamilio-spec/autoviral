---
id: tokens
title: What Are Tokens in AI? A Plain-English Guide
description: Tokens are the units AI models read, write and bill by. Learn how they work, how to estimate them and how to spend fewer of them.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Adds a verified token-counting snippet, a worked cost calculation for growing chats, and a failure-mode list with primary-source links.
verified: 2026-12-02
---

If you have ever used ChatGPT, Claude or Gemini, you have met the word **token**. It shows up in pricing pages, usage limits and error messages such as "maximum context length exceeded". Yet most explanations either skip it or bury it in math. This guide explains tokens in plain English, shows how to estimate them without any tools, and gives you practical habits that save money and time.

## What is a token?

A token is the smallest piece of text an AI language model works with (see also our [plain-English LLM guide](@guide:llm-explained)). Before a model reads your message, a program called a **tokenizer** chops the text into pieces. Those pieces are tokens. The model never sees letters or whole sentences the way you do. It sees a sequence of token IDs, which are just numbers that point to entries in a fixed vocabulary.

A token can be:

- a whole common word, such as `the` or `water`
- a part of a longer or rarer word, such as `un` + `believ` + `able`
- a single character or punctuation mark
- a space combined with the word that follows it
- a chunk of code, such as `def` or `();`

The exact split depends on the model's tokenizer. Different model families use different tokenizers, so the same sentence can produce a different token count in different products.

## A quick way to estimate tokens

You do not need software for a rough estimate. OpenAI's [help article on tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) gives a rule of thumb for ordinary English text: **one token is about four characters, or about three quarters of a word**. That means:

| Text | Rough size in tokens |
| --- | --- |
| One short sentence | 15 to 25 |
| A paragraph of about 100 words | 130 to 140 |
| One page of about 500 words | 650 to 700 |
| A 5,000-word article | 6,500 to 7,000 |

Treat these as ballpark figures. Real counts vary with vocabulary, formatting and language. If you need an exact number, use the token counter that your provider offers. Anthropic offers a [token counting endpoint](https://platform.claude.com/docs/en/build-with-claude/token-counting), OpenAI publishes the open-source [tiktoken](https://github.com/openai/tiktoken) library, and Google's Gemini API has a [count tokens method](https://aistudio.google.com/docs/tokens).

## Why other languages and code often cost more

Tokenizers are built from large text collections, and English usually dominates them. As a result, English words are often a single token, while words in Portuguese, German, French or Vietnamese may be split into more pieces. The same idea expressed in two languages can therefore use noticeably different numbers of tokens. The difference depends on the tokenizer, so there is no single multiplier you can trust.

Code and structured data behave in a similar way. Indentation, brackets, quotes and long variable names all add tokens. A pretty-printed JSON file with deep nesting can be much heavier than the same information written as a short list.

The practical lesson: **measure, do not guess**, especially when you work in several languages or paste a lot of code.

## Why tokens matter

### 1. Tokens set the price

Most AI APIs charge per token. You usually pay one rate for **input tokens** (what you send) and a different, often higher, rate for **output tokens** (what the model writes back). Subscriptions such as chat apps hide this behind a monthly price, but they still limit how much you can use, and those limits are tied to token consumption.

### 2. Tokens set the memory limit

Every model has a **context window**, the maximum number of tokens it can handle in one conversation. Your prompt, the earlier messages, any attached files and the model's answer all count toward it. When you hit the limit, the app either refuses, cuts off old messages or summarizes them. Our guide to the [context window](@guide:context) covers this in depth.

### 3. Tokens affect speed

Models generate text one token at a time. A longer answer takes longer to arrive, and a longer input takes longer to process. If you want faster replies, ask for shorter outputs.

### 4. Tokens affect quality

More tokens are not always better. A huge, unfocused prompt can bury the important instruction. Giving the model exactly what it needs, and no more, often improves the answer as well as lowering the cost.

## How to spend fewer tokens

Here are habits that work with almost any tool.

1. **Start new chats for new topics.** A long conversation is re-sent to the model on every turn, so old, irrelevant messages keep costing you.
2. **Be specific about the output.** "Summarize in five bullet points" is cheaper and more useful than an open-ended request.
3. **Paste only what is needed** (our [prompt-writing habits](@guide:prompts) show how). Instead of a whole document, paste the relevant section, or ask the model to work from a short summary you wrote.
4. **Remove boilerplate.** Email signatures, repeated headers and long disclaimers add tokens without adding meaning.
5. **Use structure wisely.** A tidy bullet list is usually lighter than long paragraphs of context, but deeply nested JSON can be heavier than plain text.
6. **Reuse stable instructions.** If you send the same long instructions every time, look into [prompt caching](@guide:caching), which many providers offer to cut the cost of repeated text.
7. **Choose the right model size.** Smaller models cost less per token and are often enough for simple tasks such as classification or formatting.

## Common misunderstandings

**"One token equals one word."** Not true. Short common words are often one token, but long words, names and numbers can take several.

**"Tokens are only about what I type."** Also not true. System instructions, earlier messages, uploaded files, tool results and the model's reply all count.

**"If the answer is short, the bill is small."** Some models spend extra tokens on internal reasoning before they answer, and those reasoning tokens may be billed as output. Check your provider's documentation for how this works with the model you use.

**"All providers count the same way."** They do not. Always check the counter for the specific model you are using.

## A small worked example

Imagine you paste a 3,000-word report and ask for a summary. Using the rule of thumb, the report is roughly 4,000 tokens. You add a 50-word instruction, about 70 tokens, and receive a 200-word summary, about 270 tokens. In that single turn you sent about 4,070 input tokens and received about 270 output tokens. If you now ask a follow-up question in the same chat, many apps send the whole earlier exchange again, so the next turn begins with more than 4,300 tokens before you have typed a word. That is why starting a fresh chat, or asking the model to work from a short summary, saves so much.

## Go deeper

**How counting really works.** Most tokenizers use a form of byte pair encoding: frequent character sequences become single vocabulary entries, rare ones are split. That is why `water` may be one token and a rare name several. Vocabularies change between model generations. Anthropic's docs say Claude 4.7 and later models use a newer tokenizer that produces roughly 30 percent more tokens for the same text, so recount before you reuse an old estimate for budgeting.

**Count it yourself (OpenAI encodings only).** Install with `pip install tiktoken`, then:

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # check the tiktoken README for the encoding your model uses
samples = {
    "en": "Where is the nearest train station?",
    "pt": "Onde fica a estação de trem mais próxima?",   # replace with your own text
    "code": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "chars ->", len(enc.encode(text)), "tokens")
```

This does not count Claude or Gemini tokens. For those, use the provider endpoints linked below. Run it on your real prompts, not on our samples.

**Cost calculation (stated assumptions).** Suppose a chat starts with a 1,000-token system prompt and every turn adds 500 tokens (your message plus the reply), with no caching. Turn *n* sends about 1,000 + 500 x (n - 1) input tokens. Over 10 turns you are billed for about 32,500 input tokens, although the chat itself ends at roughly 6,000 tokens. Cost is `(input x price_in + output x price_out) / 1,000,000`, using the per-million prices on your provider's pricing page.

**Failure modes to watch:**

- Estimating from word counts for Vietnamese, Portuguese, code or JSON, where the ratio shifts.
- Forgetting hidden input: tool definitions, system prompts, retrieved documents.
- Forgetting that reasoning tokens can count as output.
- Setting a low output limit and getting a reply cut mid-sentence.
- Treating a token count as exact. Anthropic calls its count an estimate.

**When this advice does NOT apply.** If you only use a flat-rate chat app and never hit limits, counting tokens is not worth your time. The four-character rule is also English-centric. For other languages, measure.

## Key takeaways

- A token is a small chunk of text, roughly four characters of English.
- Input and output are both counted, and both are usually billed.
- Context windows are measured in tokens, so tokens limit how much a model can "remember" at once.
- Language, code and formatting change the count, so use a real counter when it matters.
- Short, focused prompts, fresh chats and caching are the easiest savings.

Want a one-page reminder? Download the free [token cheat-sheet](@res:tokens) below and keep it next to your keyboard.

**Sources (checked 2026-12-02)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken on GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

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
