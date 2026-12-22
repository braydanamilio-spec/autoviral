---
id: video-local-llm-intro
title: Running an AI model on your own computer
description: Running an AI model on your own computer. Chapter-by-chapter summary, sourced numbers and tips you can apply today.
date: 2026-12-22
order: 900
category: basics
flow: What local means>What privacy covers>The trade-offs>A beginner path>Go deeper
glance: Video=4:53, 7 chapters|Sources=4 primary documents|Verified=2026-12-22
sources: Quickstart - Ollama|https://docs.ollama.com/quickstart;;Ollama documentation - Ollama|https://docs.ollama.com/;;ollama/LICENSE at main · ollama/ollama · GitHub|https://github.com/ollama/ollama/blob/main/LICENSE;;GitHub - ollama/ollama: Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other mo|https://github.com/ollama/ollama
level: Beginner
verified: 2026-12-22
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: running-an-ai-model-on-your-own-computer
status: draft_post
---

Can an AI chat with zero internet? Yes, but only three jobs need a network, and chatting is not one.

This page goes with the video. On top of the video you get chapter timestamps, a table of the numbers with their sources, a deeper section for technical readers and an FAQ.

{{video}}

Normally the model runs on the provider's machines. Locally, the file sits on your disk and your computer does the work.

LM Studio's offline page names three jobs that need a network: searching, downloading, and checking for updates.

Here is the plan in five stops: what local means, privacy, the trade-offs, a beginner path, then licence and limits.

One idea carries this whole video. The model is a file, and your own computer runs it.

## Part 1: What local means

*In the video: 0:28–1:06*

Step one. LM Studio's docs say running locally needs the weights, often shipped as one or more files.

> You need the weights.

Then the file must load. Loading sets aside memory in your RAM for the weights and other parameters.

1. Download the file
2. Load it into RAM
3. Chat with it

*Loading uses your memory*

No memory, no model. That is why a small laptop and a big desktop behave so differently.

> **RAM**: where a loaded model lives

Here is a harmless illustration with a made-up model name. Nothing is real output, and nothing downloads.

The run command does three things: it names a model, fetches it once, then opens a chat on your computer.

- Names a model
- Fetches it once
- Opens a chat

Ollama's quick start adds a detail: for local models, no API key is needed at all.

> **NO KEY**: needed for local models, per the docs ([source](https://docs.ollama.com/quickstart))

A key belongs to the cloud route. Keep the two apart: cloud needs sign-in and a key, local needs no key.

| Cloud models | Local models |
| --- | --- |
| Sign-in needed | No API key |
| API key needed | Runs on your computer |

{{still:1}}

## Part 2: What privacy covers

*In the video: 1:06–1:44*

Step two, the privacy claim. LM Studio says nothing you type to downloaded models leaves your device.

> Stays on your device.

That is the vendor's statement. We quote it, we did not prove it, and we did not test network traffic.

- Quoted the vendor
- Did not prove it
- Did not test traffic

Offline, you can chat, use your documents, and run a local server. Searching, downloading and updates need internet.

| Works offline | Needs internet |
| --- | --- |
| Chat with a downloaded model | Search for models |
| Chat with your documents | Download models, runtimes |
| Run a local server | Check for app updates |

{{still:2}}

So the order matters: download while you are online, then switch the wifi off, then chat offline.

1. Download online
2. Switch wifi off
3. Chat offline

*Network only for the downloads*

Watch one trap. Ollama also offers cloud models that run without a local GPU. That is not your computer.

- Cloud: no local GPU
- Local: your computer
- Choose local on purpose

We found no privacy statement on Ollama's docs pages, so we make no privacy claim for it.

> **NO CLAIM**: where the docs are silent ([source](https://docs.ollama.com/))

Check each tool's own documents. One tool's promise never covers a different tool.

> Each tool, its own docs.

## Part 3: The trade-offs

*In the video: 1:44–2:44*

There are five trade-offs to weigh: size, memory, quality, disk and time, and finally upkeep.

- Size
- Memory
- Quality
- Disk and time
- Upkeep

Trade-off one, size. On a low-memory machine, stick to smaller models and modest context sizes, says LM Studio.

> Smaller models, smaller contexts.

Context size is how much text the model can hold at once. A larger context needs more memory.

> **CONTEXT**: text the model holds at once ([source](https://docs.ollama.com/quickstart))

Trade-off two, memory. Weights and context both use it. With less video memory, system RAM helps, but slower.

1. The model weights
2. The context window
3. Your RAM and VRAM

*Less memory means slower answers*

Trade-off three, quality. Download options are the same model at different levels of quantization.

> Same model, different compression.

Quantization compresses the model file. It gets smaller, but quality drops to some degree.

1. Full model
2. Compress it
3. Smaller, a bit weaker

*Quantization trades quality for size*

Trade-off four, disk and time. Ollama shows the download size right next to the run command.

> **SIZE**: shown next to the run command ([source](https://docs.ollama.com/quickstart))

Before you start, check four things: the file size, your free disk, your memory, and the licence.

- Check the file size
- Check your free disk
- Check your memory
- Check the licence

Trade-off five, upkeep. Runtimes are separate downloads, the app checks for updates, and you keep it running.

> You keep it running.

Side by side: hosted is easy and always online. Local gives control and offline use, in exchange for upkeep.

| Hosted wins on | Local wins on |
| --- | --- |
| No hardware needed | Offline use |
| Nothing to maintain | Files on your disk |
| Works anywhere | You control upkeep |

{{still:3}}

Our view, not a docs rule: local fits when offline work matters, files should stay home, or you enjoy tinkering.

- Offline work matters
- Files stay home
- You enjoy tinkering

## Part 4: A beginner path

*In the video: 2:44–3:40*

The beginner path has four steps before any install: read the docs, check requirements, then both licences.

1. Read the docs
2. Check requirements
3. Software licence
4. Model licence

*Read first, install later*

Licences are two separate things. Ollama's code on GitHub carries the MIT licence. That covers the runner only.

> **MIT**: licence of Ollama's software ([source](https://github.com/ollama/ollama/blob/main/LICENSE))

The model has its own licence. LM Studio notes models come under different licences, with varying degrees of openness.

| The runner | The model |
| --- | --- |
| Software, its own licence | Weights, a separate licence |
| Ollama: MIT | Differs per model |

{{still:4}}

So read both licences, every single time, before you download anything at all.

> Both licences, every time.

With Ollama, download the app for macOS, Windows or Linux, run one model, then type slash bye to leave.

1. Download the app
2. Run one model
3. Type /bye to leave

*From the official quick start*

Inside the chat, you type a question, read the reply, and leave with slash bye. Again, example only.

With LM Studio, it is three moves: the Discover tab downloads, the Chat tab loads, then you chat.

- Discover tab: download
- Chat tab: load
- Then chat

Check LM Studio's system requirements page first, because it lists what each operating system needs.

> **PER OS**: requirements to check first

Your first test: once the model is downloaded, switch the wifi off and ask a question you already know.

> Test it with wifi off.

If it replies, the model truly runs on your machine. If not, recheck which model you picked.

1. Wifi off
2. It replies
3. Runs on your machine

*Our own check*

## Part 5: Go deeper

*In the video: 3:40–4:18*

Now the expert layer: what we can claim, what we cannot, and which mistakes catch beginners.

Documented: chats stay on your device, downloaded models run offline, and local Ollama models need no key.

| Documented | Not documented here |
| --- | --- |
| LM Studio: chats stay on device | Speed on your computer |
| Downloaded models run offline | Quality versus hosted |
| Ollama local: no API key | Ollama privacy claim |

{{still:5}}

Not documented here: speed, quality versus hosted, or any Ollama privacy claim. So we give none.

> **NONE**: speed or quality figures we can claim

Four common mistakes: cloud picked by accident, a model too big, the licence unread, answers never checked.

- Cloud picked by accident
- Model too big for memory
- Licence never read
- Answers never checked

That last one is our view: a local model can still be wrong, so check its answers.

> Local can still be wrong.

Our own practice: know your limits, test a small model on your real task, then go bigger if needed.

1. Know your limits
2. Test a small model
3. Go bigger if needed

*Our opinion, not a docs rule*

Model names change fast, so we named none. Your hardware decides, so your own test is the number.

> Your test is the number.

## Part 6: From today, you can chat with zero internet

*In the video: 4:18–4:54*

Next episode: choosing a model for your own computer.

> Next: choosing a model

To recap: a model is a file, it loads into memory, check both licences, and expect upkeep.

- A model is a file
- It loads into memory
- Check both licences
- Expect upkeep

The trade: you gain control and offline chat, you pay in memory and upkeep, so choose local on purpose.

1. Gain control
2. Pay in memory
3. Choose on purpose

*Gain control, pay in upkeep*

{{still:6}}

Try this today: read one runner's docs and licence, download one small model, then test with the wifi off.

- Read docs and licence
- Download one small model
- Test with wifi off

Only three jobs need the internet; once the model file is on your disk, your next chat needs zero.

> 3 jobs online, 0 for chat.

## Go deeper

### How we verified this

Every link on this page was checked automatically on 2026-12-22: we keep only links that return HTTP 200 on an official domain (primary docs, GitHub repositories, papers). Numbers without a verifiable source are left out of the table. This video uses an AI-generated (synthetic) voice and code-built visuals; facts were checked against the linked sources. Examples marked made-up or illustration are not real output.

## Key takeaways

- You need the weights.
- Stays on your device.
- Smaller models, smaller contexts.
- Read first, install later
- Local can still be wrong.
- Next: choosing a model

## Frequently asked questions

### What is the difference between Hosted and Local?

Normally the model runs on the provider's machines. Locally, the file sits on your disk and your computer does the work.

### What is the difference between Cloud models and Local models?

A key belongs to the cloud route. Keep the two apart: cloud needs sign-in and a key, local needs no key.

### What is the difference between Works offline and Needs internet?

Offline, you can chat, use your documents, and run a local server. Searching, downloading and updates need internet.

### What is the difference between Hosted wins on and Local wins on?

Side by side: hosted is easy and always online. Local gives control and offline use, in exchange for upkeep.

### What is the difference between The runner and The model?

The model has its own licence. LM Studio notes models come under different licences, with varying degrees of openness.
