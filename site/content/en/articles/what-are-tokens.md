---
id: tokens
title: Tokens in AI: 6 Myths That Cost You Money
description: Six common beliefs about AI tokens, what is actually true, and the primary-source evidence, plus a quick way to count and budget tokens yourself.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Adds a verified token-counting snippet, a worked cost calculation for growing chats, and a failure-mode list with primary-source links.
verified: 2026-12-04
code_test: run
updated: 2026-12-04
sources: OpenAI: What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them;;OpenAI tiktoken|https://github.com/openai/tiktoken;;Anthropic: Token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Google Gemini API: Tokens|https://aistudio.google.com/docs/tokens
format: myth-fact
quiz: Which of these counts toward the tokens of one chat request?|3|Besides your typed message, earlier messages, system instructions, attached files, tool results and the reply itself all count.|Only the message you just typed|Your message and the reply only|Instructions, earlier messages, files, tool results and the reply;;Why can a two-line reply still be expensive?|1|Some models spend reasoning (thinking) tokens before they answer, and those can count toward output.|Hidden reasoning tokens can count as output|The tokenizer charges per line|Short answers are billed at a higher rate;;Can one token count be trusted for every provider?|2|No: each model family has its own tokenizer and vocabulary, so the same text gives different counts.|Yes, a token is a standard unit|No, each family tokenizes differently|Only for English text
opening: generic-you-situation
---

You paste a long report into a chat app, ask for a summary, get a short answer, and assume the job was cheap. Then you see a usage warning, a bigger API bill than you expected, or an error that says the maximum context length was exceeded. Nothing broke. You simply counted in words, while the model counts in **tokens**.

A token is a small piece of text that a model reads and writes, produced by a program called a tokenizer (see our [plain-English LLM guide](@guide:llm-explained) for where that fits). Below are six common assumptions worth checking. Each one is followed by what is true and where you can check it.

## Six myths about tokens

### Myth 1: "One token equals one word"

**What is true.** Short common words are often one token, but long words, rare names, numbers and punctuation can take several. OpenAI's rule of thumb for ordinary English is about four characters, or about three quarters of a word, per token.

**Evidence.** [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) states the rule of thumb and says counts vary. The sizes below are our arithmetic from that rule, not measurements; use them for ballpark figures only:

| English text | Rough size in tokens |
| --- | --- |
| A paragraph of about 100 words | 130 to 140 |
| One page of about 500 words | 650 to 700 |
| A 5,000-word article | 6,500 to 7,000 |

### Myth 2: "Tokens are only what I type"

**What is true.** The count includes system instructions, earlier messages, attached files, tool results and the reply itself. Most APIs bill input and output separately, and output is usually priced higher per token.

**Evidence.** Anthropic's [context windows documentation](https://platform.claude.com/docs/en/build-with-claude/context-windows) lists what fills the window, and your provider's pricing page shows separate input and output rates. This is also why a [context window](@guide:context) fills faster than you expect.

### Myth 3: "A short answer means a small bill"

**What is true.** Some models spend extra tokens on internal reasoning before they answer, and those reasoning (thinking) tokens can count toward output and toward the window. A two-line reply can sit on top of a lot of hidden work.

**Evidence.** The Anthropic context windows page above describes how thinking tokens are treated for the window. Billing rules differ by provider and model, so read the pricing notes for the model you use rather than assuming.

### Myth 4: "Every provider counts the same way"

**What is true.** Each model family has its own tokenizer and vocabulary, so the same text gives different counts. Vocabularies also change between generations of one family.

**Evidence.** Anthropic's [token counting docs](https://platform.claude.com/docs/en/build-with-claude/token-counting) cover Claude counts, OpenAI's open-source [tiktoken](https://github.com/openai/tiktoken) covers OpenAI encodings, and Google documents [Gemini tokens](https://aistudio.google.com/docs/tokens) separately. Anthropic's docs also say Claude 4.7 and later use a newer tokenizer that produces roughly 30 percent more tokens for the same text, so an old estimate can be wrong after a model upgrade.

### Myth 5: "Other languages and code cost the same as English"

**What is true.** Tokenizers are built from large text collections where English usually dominates, so Vietnamese and many other languages are often split into more pieces. Code and pretty-printed JSON add tokens through indentation, brackets, quotes and long names. There is no single multiplier you can trust.

**Evidence.** We wrote 5 pairs of English and Vietnamese sentences with the same meaning and counted them with tiktoken 0.14.0 (2026-12-03). Totals:

| Same 5 sentences | cl100k_base | o200k_base |
| --- | --- | --- |
| English | 53 | 53 |
| Vietnamese (NFC, the usual form) | 111 (2.09x) | 77 (1.45x) |
| Vietnamese (NFD, separate accent marks) | 227 (4.28x) | 191 (3.60x) |

The sentences and the script are in the [site's source](https://github.com/braydanamilio-spec/autoviral/blob/main/scripts/measure_vi_tokens.py). This is a small sample on two OpenAI encodings only, so read it as an example and measure your own text (next section). If a count looks unusually high, try normalising to NFC with `unicodedata.normalize("NFC", text)`.

### Myth 6: "The token count is exact"

**What is true.** Counters are very useful but not perfect for billing forecasts. Anthropic describes its count as an estimate, and the real number can differ slightly.

**Evidence.** The [Anthropic token counting page](https://platform.claude.com/docs/en/build-with-claude/token-counting) says so directly. Use the counter for planning and the usage fields returned with each response for the truth.

## Check it yourself in five minutes

Install with `pip install tiktoken`, then run this on your own text. It counts OpenAI encodings only.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # or tiktoken.encoding_for_model("gpt-4o")
samples = {
    "en": "Where is the nearest train station?",
    "pt": "Onde fica a estação de trem mais próxima?",   # replace with your own text
    "code": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "chars ->", len(enc.encode(text)), "tokens")
```

How to read it: compare characters per token across your samples. If the Portuguese or code line gives fewer characters per token than the English line, your own data confirms myth 5 for that encoding. For Claude or Gemini, use the provider endpoints linked above instead. Run it on your real prompts, not on our samples.

## What a growing chat really costs

Take a worked example with stated assumptions. You paste a 3,000-word report, which is roughly 4,000 tokens by the rule of thumb. Your 50-word instruction is about 70 tokens and the 200-word summary is about 270 tokens. That first turn sends about 4,070 input tokens and receives about 270 output tokens.

Ask a follow-up in the same chat and many apps resend the whole earlier exchange, so the next turn starts above 4,300 tokens before you type a word. Starting a fresh chat, or working from a short summary you wrote, avoids that repeat. If you send the same long instructions on every request, [prompt caching](@guide:caching) can lower the price of the repeated part. Tight, specific requests (our [prompt habits](@guide:prompts)) keep both sides short, and [retrieval (RAG)](@guide:rag) sends only the passages that matter instead of the whole report.

## Go deeper

**How counting really works.** Most tokenizers use a form of byte pair encoding: frequent character sequences become single vocabulary entries and rare ones are split. That is why `water` may be one token and an unusual name several.

**Cost of a long chat (assumptions stated).** Suppose a chat starts with a 1,000-token system prompt and every turn adds 500 tokens (your message plus the reply), with no caching. Turn *n* sends about 1,000 + 500 x (n - 1) input tokens. (This simplification ignores your new message in the turn being sent.) Over 10 turns you are billed for about 32,500 input tokens, although the chat itself ends at roughly 6,000 tokens. Cost is `(input x price_in + output x price_out) / 1,000,000`, using the per-million prices on your provider's pricing page.

**Failure modes to watch:**

- Estimating from word counts for Vietnamese, Portuguese, code or JSON.
- Forgetting hidden input such as tool definitions, system prompts and retrieved documents.
- Setting a low output limit and getting a reply cut mid-sentence.
- Reusing an old estimate after the provider changed the tokenizer.

**When this does NOT apply.** If you only use a flat-rate chat app and never hit limits, counting tokens is not worth your time. The four-character rule is also English-centric. For other languages, measure.

## Key takeaways

- A token is a chunk of text, roughly four characters of English, never exactly a word.
- Input and output are both counted, and both are usually billed.
- Language, code, formatting and the model's tokenizer all change the count, so use a real counter when it matters.
- Fresh chats, focused prompts and caching are the easiest savings.

Want a one-page reminder? Download the free [token cheat-sheet](@res:tokens) below and keep it next to your keyboard.

*Updated 2026-12-04: added our Vietnamese measurement, removed an unsourced estimate.*

**Sources (checked 2026-12-04)**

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
