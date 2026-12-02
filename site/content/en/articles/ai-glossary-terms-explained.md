---
id: ai-glossary
title: AI Glossary: Common AI Terms Explained Simply
description: An AI glossary of common terms explained in plain English, grouped by what you are doing, so overheard jargon stops being a barrier.
date: 2026-12-25
publish_at: 2026-12-25T14:00
order: 123
category: basics
tags: glossary|jargon|beginners
tagkeys: glossary|jargon|beginners
flow: Hear a term>Find its group>Read the plain meaning>Try it once>Reuse it
glance: Terms covered=About 35 core words|Grouped by=What you are doing|Best for=Beginners and meeting-goers
anchors: AI glossary|AI terms explained|AI jargon|AI terms for beginners
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;Anthropic Docs: Glossary|https://platform.claude.com/docs/en/about-claude/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, agents, hallucination
level: Beginner
verified: 2026-12-02
value: A plain-English AI glossary grouped by task, plus a decision table for RAG vs fine-tuning vs prompting and a list of jargon traps that cost real money.
---

Picture a Monday meeting. Someone says the team should "add RAG, tighten the system prompt, and watch the token bill," and a colleague nods along. You nod too, then quietly open a browser tab to look up what half of it means. If that sounds familiar, this **AI glossary** is for you.

Instead of an alphabetical list that you will never read from top to bottom, the terms below are **grouped by what you are doing**: using a chatbot, writing prompts, checking answers, building automations, or staying safe. Find the situation you are in, read the plain-English meaning, and move on. For a longer, more technical reference, try [Google's Machine Learning Glossary](https://developers.google.com/machine-learning/glossary) or the [glossary in Anthropic's documentation](https://platform.claude.com/docs/en/about-claude/glossary).

## How to use this glossary

You do not need to memorize anything. Treat the glossary like a map legend: look a term up when you meet it, and the second time you will probably remember it.

A few ground rules make the definitions easier to trust:

- The definitions are simplified on purpose. Researchers may use some words more precisely than we do here.
- Product features and names change often. Where a term is tied to a specific app, check the app's own help pages for current details. The [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) is a good neutral reference for the risk-related vocabulary.
- If two sources define a word differently, the context of the conversation usually tells you which meaning is intended.

## Group 1: What the model is

These are the "nouns" you will hear first.

- **AI (artificial intelligence):** a broad label for software that does tasks we normally associate with human thinking, such as understanding language or recognizing images. In everyday news it usually means generative AI.
- **Machine learning:** a way of building software by showing it many examples instead of writing every rule by hand.
- **Model:** the trained system that produces answers. ChatGPT, Claude and Gemini are products built around models.
- **LLM (large language model):** a model trained on large amounts of text to predict what comes next in a sequence. That simple skill turns out to be enough to draft emails, summarize reports and write code. Our guide [LLM explained](@guide:llm-explained) goes deeper.
- **Generative AI:** AI that creates new content such as text, images, audio or video, rather than only sorting or labeling existing content.
- **Multimodal:** able to work with more than one kind of input or output, for example text plus images.
- **Training:** the long process in which a model learns patterns from data. It happens before you ever type a message.
- **Parameters (weights):** the internal numbers a model adjusts during training. People talk about model "size" by counting them.

## Group 2: What you type and what comes back

This is the vocabulary of everyday chatting.

- **Prompt:** the instruction or question you give the model. A good one states the goal, the context and the format you want. See the [prompting guide](@guide:prompts) for practice.
- **Output or completion:** what the model returns.
- **Token:** the small chunk of text, often part of a word, that models read and are billed by. Our [tokens guide](@guide:tokens) shows how to estimate them.
- **Context window:** how much text the model can consider at once, including your messages and its replies. When a chat gets too long, early details can fall out of view. Read [what a context window is](@guide:context) for the full picture.
- **System prompt:** hidden or high-priority instructions that set the model's role and rules before your message arrives.
- **Temperature:** a setting that controls how predictable or varied the output is. Lower values are steadier; higher values are more creative and less consistent.
- **Few-shot prompting:** giving the model a couple of examples of the pattern you want inside the prompt.
- **Chain of thought:** getting the model to work through steps before answering. Some products now do this internally, so check how your tool behaves.

## Group 3: Getting answers you can trust

Here the jargon is about quality and honesty.

- **Hallucination:** a confident answer that is wrong or invented, such as a source that does not exist. It is a normal failure mode, not a rare glitch. Our [hallucination guide](@guide:hallucination) explains how to catch it.
- **Grounding:** tying an answer to specific, checkable material, such as a document you provide.
- **RAG (retrieval-augmented generation):** a pattern where the system first looks up relevant documents, then asks the model to answer using them. It is covered in [RAG for beginners](@guide:rag).
- **Fine-tuning:** further training a model on your own examples to change its style or behavior. It is different from simply writing a longer prompt.
- **Benchmark:** a standard test used to compare models. Scores are useful hints, but they rarely predict how a model will do on your own task.
- **Bias:** systematic skew in outputs that reflects patterns in training data or design choices.

## Group 4: Tools, agents and automation

These words appear when AI starts doing things, not only talking.

| Term | Plain meaning | Everyday example |
| --- | --- | --- |
| Tool use (function calling) | The model asks the app to run an action | Checking a calendar or running a search |
| Agent | A system that plans steps and uses tools toward a goal | Researching a topic and filing a summary |
| MCP | An open standard for connecting AI apps to tools and data | Linking a chat app to a document store |
| Workflow | A fixed sequence of steps, with or without AI inside | Summarize each new form entry into a spreadsheet |
| API | A way for software to talk to a model or service | A script that sends text and receives an answer |

An **agent** differs from a plain chatbot because it can decide on the next step. Read [AI agents explained](@guide:agents) for the details, and try [n8n for beginners](@guide:n8n-tutorial-beginners) if you want to see a simple workflow built step by step.

## Group 5: Safety, privacy and rules

- **Prompt injection:** hidden or malicious instructions inside content the model reads, designed to make it behave badly.
- **Guardrails:** rules and filters that limit what a system will do.
- **Training data:** the material a model learned from. Whether your own chats are used for future training depends on the provider and your settings.
- **Open-weight model:** a model whose trained weights can be downloaded and run by others, under the licence terms the maker sets.
- **Watermark or content credentials:** signals attached to media to show how it was made.

For practical habits, our guide to [using AI safely](@guide:safety) is the best place to continue.

## A five-step method for meeting new jargon

Next time a strange term appears in a meeting or a headline, work through this short routine:

1. **Write it down** exactly as you heard it, including any acronym.
2. **Place it in a group:** is it about the model, the prompt, trust, tools or safety?
3. **Say it in one plain sentence** without using the term itself.
4. **Check one reliable source**, such as a vendor's documentation or the Google glossary linked below.
5. **Use it once** in your own notes or in a prompt, so it moves from "heard" to "known".

Keep your notes beside you while you read this month's other guides, starting with the [best free AI tools](@guide:best-free-ai-tools) and the [prompt engineering guide](@guide:prompt-engineering-guide).

## Common mix-ups to avoid

Some pairs of words get confused constantly:

- **Model vs product:** Claude, ChatGPT and Gemini are products; the model is the engine inside, and one product may offer several models.
- **Context vs memory:** the context window is what the model sees right now. Memory features, where they exist, store notes between chats and are separate.
- **RAG vs fine-tuning:** RAG fetches documents at answer time; fine-tuning changes the model itself.
- **Agent vs automation:** a plain automation follows fixed steps; an agent chooses among steps.

## Go deeper: the jargon that changes real decisions

Most jargon is harmless. A handful of terms change what you pay, what you risk or what you build. Here is how practitioners tend to use them.

### Decision table: giving a model knowledge or behavior it lacks

| Situation | Try first | Trade-off |
| --- | --- | --- |
| Answers must come from documents that change | RAG | You own search quality and indexing; answers can cite the source passage |
| You need a steady tone or output format | A prompt with two or three examples (few-shot) | Examples consume context on every call |
| The same long material is sent in every request | Prompt caching, if the provider offers it | Savings and rules differ by vendor; read the pricing page |
| Narrow, stable, high-volume task | Fine-tuning | Training effort, and a re-test whenever the base model changes |

Start at the top and move down only when the cheaper option fails a test on your own examples.

### Jargon traps from real practice

- **Temperature 0 is not a guarantee.** Vendor documentation, including Anthropic's API reference, warns that outputs can still vary at zero. Do not build a process that needs byte-identical answers.
- **Context window is shared.** Your input and the model's reply usually count against the same limit, and a bigger window does not mean perfect recall. Researchers found that models can miss details buried in the middle of long inputs ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Open source" often means open-weight.** You may download the weights, but training data, code and permitted uses can still be restricted. Read the licence.
- **"Agent" is used loosely.** Ask one question: does the system choose its own next step, or follow a fixed list?
- **Benchmark scores** describe a test set, not your task.

### A reusable prompt for any new term

```
Explain "[TERM]" to a [ROLE, e.g. project manager].
1) One plain sentence that does not use the term itself.
2) One everyday example.
3) The word it is most often confused with, and the difference.
4) What I should confirm in official documentation before relying on this.
```

Replace the bracketed parts. Because the assistant can hallucinate, treat the answer as a first draft and check it against one of the sources listed on this page.

### When this advice does not apply

If you only use a chat app for everyday writing, you can ignore the table above. The definitions here are deliberately simplified, and in research papers or contracts the same words are often used more strictly, so follow the document's own definitions there.

## Get the one-page version

Want to carry the most useful words with you? Grab the free [tokens resource](@res:tokens), pin it near your desk, and add your own jargon notes as you go.

## Key takeaways

- Group jargon by what you are doing, and unfamiliar terms become much easier to place.
- Prompt, token, context window and hallucination cover most of what beginners need.
- RAG, fine-tuning, agents and MCP describe different ways of giving a model more ability or knowledge.
- Definitions shift as products change, so confirm details in official documentation.
- Using a new word once in your own work helps it stick.

## FAQ

### What does LLM stand for and why does everyone use the word?
LLM stands for large language model, a system trained on large amounts of text to predict the next piece of text. People use it because it names the technology underneath chat assistants without naming a specific brand.

### What is the difference between AI, machine learning and generative AI?
AI is the broadest label for software doing tasks that seem intelligent. Machine learning is one way of building such software from examples, and generative AI is a kind of machine learning that creates new content like text or images.

### Is a token the same as a word?
No. A token is a chunk of text that may be a whole short word, part of a longer word, or punctuation. Because of that, a token count is usually different from a word count, and it varies by model.

### What is a hallucination in AI?
It is an answer that sounds confident but is wrong or invented, such as a fake citation. Always verify names, numbers, quotes and links before relying on them.

### Where can I find more detailed definitions?
Google's Machine Learning Glossary and the glossary in Anthropic's documentation are good starting points, and NIST publishes a risk framework for deeper reading. Each is linked in the sources for this page.
