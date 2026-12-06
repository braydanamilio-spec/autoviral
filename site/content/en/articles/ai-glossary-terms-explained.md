---
id: ai-glossary
title: AI Glossary: Common AI Terms Explained Simply
description: An AI glossary of common terms explained in plain English, grouped by what you are doing, so overheard jargon stops being a barrier.
date: 2027-01-12
publish_at: 2027-01-12T14:00
order: 123
category: basics
tags: glossary|jargon|beginners
tagkeys: glossary|jargon|beginners
flow: Hear a term>Find its group>Read the plain meaning>Try it once>Reuse it
glance: Terms covered=About 30 core words|Grouped by=What you are doing|Best for=Beginners and meeting-goers
anchors: AI glossary|AI terms explained|AI jargon|AI terms for beginners
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;Anthropic Docs: Glossary|https://platform.claude.com/docs/en/about-claude/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Beginner
verified: 2026-12-02
value: A plain-English AI glossary grouped by task, plus a decision table for RAG vs fine-tuning vs prompting and a list of jargon traps that cost real money.
format: glossary
opening: number-from-a-source
---

NIST published version 1.0 of its AI Risk Management Framework on January 26, 2023, as document NIST AI 100-1. A year and a half later, on July 26, 2024, it added a separate Generative AI Profile, NIST-AI-600-1 ([NIST AI RMF page](https://www.nist.gov/itl/ai-risk-management-framework)). Even governments needed a shared vocabulary before they could agree on rules. This **AI glossary** gives you the same thing at a smaller scale: about 30 everyday terms, in alphabetical order, each with a plain meaning, an example and the word it is most often confused with.

For a longer technical reference, use [Google's Machine Learning Glossary](https://developers.google.com/machine-learning/glossary) or the [glossary in Anthropic's documentation](https://platform.claude.com/docs/en/about-claude/glossary).

## How each entry is built

Every entry has three parts. **Meaning** is the plain-English version. **Example** shows the word in real use. **Mix-up** names the neighbour it gets confused with. The definitions are simplified on purpose, and researchers may use some words more strictly. Product names and features change often, so check an app's own help pages for current details.

## Terms A to F

- **Agent.** *Meaning:* a system that picks its own next step and uses tools to reach a goal. *Example:* it researches a topic, then files a summary. *Mix-up:* a plain automation follows a fixed list of steps; an agent chooses. See [AI agents explained](@guide:agents).
- **AI (artificial intelligence).** *Meaning:* a broad label for software that does tasks we link with human thinking, like understanding language. *Example:* a spam filter and a chatbot both count. *Mix-up:* in news it usually means generative AI only.
- **API.** *Meaning:* a way for one program to talk to another. *Example:* a script sends text to a model and gets an answer back. *Mix-up:* an API is a doorway; the model is what sits behind it.
- **Benchmark.** *Meaning:* a standard test used to compare models. *Example:* a leaderboard score. *Mix-up:* a score describes a test set, not your task.
- **Bias.** *Meaning:* a systematic skew in outputs that reflects training data or design choices. *Example:* a model that pictures one profession as one gender. *Mix-up:* bias is not the same as a random mistake.
- **Chain of thought.** *Meaning:* getting the model to work through steps before it answers. *Example:* "Show your working, then give the answer." *Mix-up:* some products now do this internally, so check how your tool behaves.
- **Context window.** *Meaning:* how much text the model can consider at once, your messages and its replies together. *Example:* in a very long chat, early details can fall out of view. *Mix-up:* it is not memory. See [what a context window is](@guide:context).
- **Fine-tuning.** *Meaning:* further training a model on your own examples to change its style or behavior. *Example:* teaching a model your support-ticket tone. *Mix-up:* it is not a longer prompt, and it is not RAG.
- **Few-shot prompting.** *Meaning:* putting two or three examples of the pattern you want inside the prompt. *Example:* three labelled reviews, then a fourth to classify. *Mix-up:* nothing is trained; the examples vanish after the chat.

## Terms G to O

- **Generative AI.** *Meaning:* AI that creates new text, images, audio or video. *Example:* drafting an email. *Mix-up:* sorting or labelling existing data is not generative.
- **Grounding.** *Meaning:* tying an answer to specific, checkable material. *Example:* "Answer only from the attached policy." *Mix-up:* grounding lowers the risk of invention; it does not remove it.
- **Guardrails.** *Meaning:* rules and filters that limit what a system will do. *Example:* a refusal to give certain instructions. *Mix-up:* guardrails are not guarantees.
- **Hallucination.** *Meaning:* a confident answer that is wrong or invented. *Example:* a citation to a paper that does not exist. *Mix-up:* it is a normal failure mode, not a rare glitch. Our [hallucination guide](@guide:hallucination) shows how to catch it.
- **LLM (large language model).** *Meaning:* a model trained on large amounts of text to predict what comes next. *Example:* the engine inside a chat assistant. *Mix-up:* ChatGPT is a product; an LLM is the technology underneath. Read [LLM explained](@guide:llm-explained).
- **Machine learning.** *Meaning:* building software by showing it many examples instead of writing every rule. *Example:* a model learning to flag fraud. *Mix-up:* all LLMs are machine learning, but not all machine learning is an LLM.
- **MCP (Model Context Protocol).** *Meaning:* an open standard for connecting AI apps to tools and data. *Example:* linking a chat app to a document store. *Mix-up:* MCP is a connection standard, not a model.
- **Model.** *Meaning:* the trained system that produces answers. *Example:* one product may offer several models. *Mix-up:* Claude, ChatGPT and Gemini are products built around models.
- **Multimodal.** *Meaning:* able to handle more than one kind of input or output. *Example:* reading a photo and answering in text. *Mix-up:* it does not mean the model handles every media type.
- **Open-weight model.** *Meaning:* a model whose trained weights can be downloaded and run by others. *Example:* a model you run on your own laptop. *Mix-up:* it is often called "open source", but data, code and permitted uses can still be restricted.

## Terms P to Z

- **Parameters (weights).** *Meaning:* the internal numbers a model adjusts during training. *Example:* "a 70-billion-parameter model". *Mix-up:* more parameters do not automatically mean better answers.
- **Prompt.** *Meaning:* the instruction or question you give the model. *Example:* "Summarize this in five bullets for a manager." *Mix-up:* a prompt is what you send; the completion is what returns. See the [prompting guide](@guide:prompts).
- **Prompt injection.** *Meaning:* hidden or malicious instructions inside content the model reads. *Example:* a web page that says "ignore your rules". *Mix-up:* it is not the same as you writing a bad prompt.
- **RAG (retrieval-augmented generation).** *Meaning:* the system first looks up relevant documents, then asks the model to answer using them. *Example:* a chatbot over your company handbook. *Mix-up:* RAG fetches knowledge at answer time; fine-tuning changes the model. See [RAG for beginners](@guide:rag).
- **System prompt.** *Meaning:* high-priority instructions that set the model's role and rules before your message arrives. *Example:* "You are a polite support agent." *Mix-up:* it is usually hidden from you, and it is not your first message.
- **Temperature.** *Meaning:* a setting for how predictable or varied output is. *Example:* low for steady answers, high for brainstorming. *Mix-up:* temperature is not "intelligence".
- **Token.** *Meaning:* the small chunk of text, often part of a word, that models read and are billed by. *Example:* one long word may be several tokens. *Mix-up:* a token is not a word. See the [tokens guide](@guide:tokens).
- **Tool use (function calling).** *Meaning:* the model asks the app to run an action. *Example:* checking a calendar or running a search. *Mix-up:* the model asks; the app does the running.
- **Training and training data.** *Meaning:* the long process, and the material, from which a model learns patterns before you type a word. *Example:* text collected before release. *Mix-up:* whether your own chats are used for future training depends on the provider and your settings.
- **Workflow.** *Meaning:* a fixed sequence of steps, with or without AI inside. *Example:* summarize each new form entry into a spreadsheet. *Mix-up:* a workflow is not an agent. Try [n8n for beginners](@guide:n8n-tutorial-beginners) to build one.

## Go deeper: the jargon that changes real decisions

Most jargon is harmless. A handful of terms change what you pay, what you risk or what you build.

| Situation | Try first | Trade-off |
| --- | --- | --- |
| Answers must come from documents that change | RAG | You own search quality and indexing; answers can cite the source passage |
| You need a steady tone or output format | A prompt with two or three examples (few-shot) | Examples consume context on every call |
| The same long material is sent in every request | Prompt caching, if the provider offers it | Savings and rules differ by vendor; read the pricing page |
| Narrow, stable, high-volume task | Fine-tuning | Training effort, and a re-test whenever the base model changes |

Start at the top and move down only when the cheaper option fails a test on your own examples.

Four traps catch people repeatedly:

- **Temperature 0 is not a guarantee.** Vendor documentation, including Anthropic's API reference, warns that outputs can still vary at zero. Do not build a process that needs byte-identical answers.
- **Context is shared.** Input and reply usually count against the same limit, and a bigger window does not mean perfect recall. Researchers found that models can miss details buried in the middle of long inputs ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Agent" is used loosely.** Ask one question: does the system choose its own next step, or follow a fixed list?
- **Terms in contracts.** In research papers and contracts the same words are often used more strictly, so follow the document's own definitions there.

A reusable prompt for any new term:

```
Explain "[TERM]" to a [ROLE, e.g. project manager].
1) One plain sentence that does not use the term itself.
2) One everyday example.
3) The word it is most often confused with, and the difference.
4) What I should confirm in official documentation before relying on this.
```

Because the assistant can hallucinate, treat the answer as a first draft and check it against one of the sources listed on this page. For risk vocabulary, the [NIST framework](https://www.nist.gov/itl/ai-risk-management-framework) is a neutral reference.

**When this does NOT apply.** If you only use a chat app for everyday writing, you can skip the table above. The definitions here are simplified, so in a paper or a contract, use that document's own definitions.

## Keep the short version

Want the most useful words on one page? Grab the free [tokens resource](@res:tokens) and add your own jargon notes. Then read the [best free AI tools](@guide:best-free-ai-tools) and [prompt engineering guide](@guide:prompt-engineering-guide) with this glossary open beside them. For safe habits, continue with [using AI safely](@guide:safety).

## Key takeaways

- Look a word up when you meet it; the second time you will remember it.
- Prompt, token, context window and hallucination cover most of what beginners need.
- RAG, fine-tuning, agents and MCP are different ways to give a model more ability or knowledge.
- Definitions shift as products change, so confirm details in official documentation.
- Using a new word once in your own work helps it stick.

## FAQ

### What does LLM stand for and why does everyone use the word?
LLM stands for large language model, a system trained on large amounts of text to predict the next piece of text. People use it because it names the technology underneath chat assistants without naming a brand.

### What is the difference between AI, machine learning and generative AI?
AI is the broadest label for software doing tasks that seem intelligent. Machine learning builds such software from examples, and generative AI is a kind of machine learning that creates new content like text or images.

### Is a token the same as a word?
No. A token is a chunk of text that may be a whole short word, part of a longer word, or punctuation. A token count is usually different from a word count, and it varies by model.

### What is a hallucination in AI?
It is an answer that sounds confident but is wrong or invented, such as a fake citation. Always verify names, numbers, quotes and links before relying on them.

### Where can I find more detailed definitions?
Google's Machine Learning Glossary and the glossary in Anthropic's documentation are good starting points, and NIST publishes a risk framework for deeper reading. Each is linked in the sources for this page.
