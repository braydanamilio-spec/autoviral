---
id: text-to-speech
title: Free Text to Speech: Your Options and the Licence Checks
seo_title: Free Text to Speech: Options and Licence Checks
description: Free text to speech from your device, an open-source engine or a cloud service, and what to check in the licence before you publish the audio.
order: 236
category: workflows
tags: text to speech|AI voice|licensing
tagkeys: text-to-speech|ai-voice|licensing
flow: Decide the use>Pick a route>Read the terms>Test a paragraph>Keep a record
glance: Listening only=device voice|Publishing=read the licence first|Free does not mean=free to reuse
anchors: free text to speech|text to speech licence|free AI voice for videos|convert text to audio
sources: Apple: macOS Tahoe software license agreement|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: can I publish the content I generate|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: Gemini API Additional Terms of Service|https://aistudio.google.com/docs/terms;;Piper: open-source speech engine|https://github.com/OHF-Voice/piper1-gpl;;Piper: voices and model cards|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: command-line guide|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Beginner
value: Separates listening from publishing, compares four free routes by whether you get a file, and quotes what official terms say about reusing the voice.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T14:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Which **free text to speech** option should you use? It depends on one question: will anyone other than you hear the result? If you only want text read aloud to you, the voice already on your phone or computer is usually enough. If you want an audio file for a video, a course, a shop or a podcast, choose the tool by its licence first and by its sound second.

"Free to use" and "free to publish" are different promises. A button that reads aloud at no cost can still limit what you may do with a recording of it. This guide walks through the choice, then shows what to check. It reports what official pages said on the date above. It is not legal advice.

## Start here: what is the audio for?

Answer these in order and stop at the first match.

1. **I just want to hear my own text**, for proofreading, study or accessibility. Use your device's read-aloud feature or your browser's voices. You do not need a file.
2. **I need a file for a private project.** An engine that runs on your computer, or a cloud free tier, can work. Check the terms anyway, because plans may change.
3. **I will publish it, with no money involved.** Check whether sharing is allowed and whether you must credit the provider.
4. **I will publish it for business or monetised content.** You need terms that clearly permit commercial use. If you cannot find that sentence, do not assume it.
5. **I want it to sound like a particular real person.** Stop. That needs the person's permission, and imitation voices are also used in fraud. See [how AI voice clone scams work](@guide:voice-clone-scams).

## Four free routes compared

| Route | Do you get a file? | Does text leave your device? | Licence to read |
| --- | --- | --- | --- |
| Operating system voice | Depends on the system | Depends on the system and voice | The system's licence agreement |
| Browser speech feature | Not through the web API | Depends on the voice | Browser and system terms |
| Piper on your computer | Yes, a WAV file | No, once installed and downloaded | Engine licence and each voice's model card |
| Cloud service free tier | Usually | Yes | The service's terms and plan rules |

### Operating system voices

They are the quickest way to listen. Reuse is where people get caught. Apple's macOS Tahoe licence is a clear example. Its section on voices allows the system voices for your own content for "personal, non-commercial use". It also says no other use is permitted, and names recording, publishing and redistribution in profit, non-profit, public sharing or commercial contexts.

So a screen recording of a Mac voice reading your product description is not something to publish on that basis. Other systems have their own agreements. Read the one for your device rather than carrying Apple's rule over.

### Browser voices

Web pages can ask the browser to speak through the SpeechSynthesis interface. The [MDN reference](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) documents speaking, pausing, resuming, cancelling and listing voices. It documents no method that returns an audio file. The list of voices also varies between devices, so the same page can sound different for two visitors.

### Piper, running locally

[Piper](https://github.com/OHF-Voice/piper1-gpl) describes itself as a fast, local neural text to speech engine, and its repository shows a GPL-3.0 licence. Its voice list includes many languages, Vietnamese among them. The important line is in the [voices page](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): each voice has a MODEL_CARD file with licensing information, and some voices may have restrictive licences. The engine being open source does not settle what a particular voice allows.

If you are comfortable with a terminal, the install command is `pip install piper-tts`. The [command-line guide](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) shows these two steps, which may change over time:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

The voice named here is only the documentation's example. Read its model card before you use the result anywhere public. A [Python virtual environment](@guide:python-venv) keeps the install separate from other projects.

### Cloud services

They often sound more natural, and the terms deserve the closest reading. Two examples show how different the answers can be.

ElevenLabs states in its [help article](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) that the free plan does not permit commercial use. If you publish free-plan content, you must credit the company by putting "elevenlabs.io" or "11.ai" in the title. It also says content created outside a paid subscription cannot be used commercially, even if you subscribe later. Paid plans include a commercial licence, but not for content made with beta services, and other terms still apply.

Google's [Gemini API terms](https://aistudio.google.com/docs/terms) say Google will not claim ownership of generated content. For unpaid services, they also say Google uses submitted content and responses to provide and improve its products, and tell you not to submit sensitive, confidential or personal information. Not claiming ownership is not the same as promising that your use is lawful.

## What our own tool does, and does not do

We do not have a standalone text to speech converter. The nearest thing is the [Script to Video Studio](/apps/script-to-video-studio/), a video maker that has voice features:

- You can preview a script with a voice built into your browser. That preview voice is **not** recorded into the video or saved as a file.
- With your own Gemini or ElevenLabs API key, it can generate an AI voice, record it into the video and let you download it as a WAV file.
- The script text then goes from your browser to that provider, under the provider's terms and your plan.
- You can also upload a voice recording of your own instead.

The tool does not give you any extra rights to the voice. The provider's terms still decide that. Treat the API key like a password, as described in [how to store API keys safely](@guide:api-key-safety).

## The licence check, in five questions

Before publishing, find a written answer to each one on the provider's own pages.

- **Commercial use:** is it allowed on the plan you are actually using?
- **Attribution:** must you credit the provider, and where exactly?
- **Timing:** does upgrading later cover audio you made earlier?
- **Voice source:** is it a stock voice, a community voice or a cloned one, and does it carry its own terms?
- **Your text:** do you have the right to read it out? A voice licence gives you no rights over someone else's article or book.

Then keep a small record. Copy this block into a text file next to the audio:

```text
Audio file:
Tool and plan:
Voice name:
Terms page (URL):
Date I read it:
Commercial use allowed? (quote the sentence)
Credit required? (exact wording)
Who wrote the text:
```

If the terms change later, you at least know what you relied on and when. If a point is unclear and money is at stake, ask the provider in writing or ask a qualified professional. For how this site handles copyright reports, see [copyright and takedown](@page:dmca).

## Make the voice sound right

Test one difficult paragraph before converting everything. Include a name, a number, a date, an abbreviation and a foreign word. Those are the places to listen closely.

When something is read wrongly, change the input text instead of fighting the settings. Write "for example" in place of an abbreviation. Spell out a symbol. Break a long sentence in two. Add a full stop where you want a pause. Keep the original script separately so your spelling tricks do not end up in captions or on the page.

Listen to the whole file once from start to end. A skipped line or a mispronounced brand is easy to miss when you only check the opening. If the level is much quieter or louder than your other clips, follow the [loudness normalisation guide](@guide:audio-loudness).

## Tell listeners when it matters

A synthetic voice can be mistaken for a human one. If listeners could be misled, say that the narration is computer-generated. Platforms may have their own disclosure rules, so read the current ones where you upload. Creators can find related habits in [AI for YouTube creators](@guide:ai-for-youtube-creators). Going the other way, from audio to words, is covered in [transcribing a recording for free](@guide:transcribe-audio).

## Go deeper

**Three layers can each carry terms.** The software that runs the model, the voice model itself and the service that hosts it are separate things. With Piper you can see this directly: one licence on the repository, and separate information on each voice.

**Local is not automatically unrestricted.** Running on your own machine keeps the text private, which matters for contracts or personal letters. It does not change the licence attached to a voice. For wider habits, see the [AI privacy checklist](@guide:ai-privacy-checklist).

**Recording the speaker output changes nothing.** If terms limit how a voice may be used, capturing it with a screen recorder does not remove the limit.

**Archive the evidence.** Save a copy of the terms page as you read it. A link alone shows only the current version.

## Frequently asked questions

### Can I use free text to speech on a monetised video?

Only if the terms for that voice and plan allow commercial use. ElevenLabs says its free plan does not. Apple's macOS licence limits system voices to personal, non-commercial use. Check your specific tool.

### How do I turn text into an audio file for free?

Piper writes WAV files on your own computer. Some cloud services let you download audio on a free tier. The browser's speech interface as documented by MDN plays speech but does not hand back a file.

### Does giving credit allow commercial use?

Not by itself. Attribution and commercial permission are separate conditions. Under the ElevenLabs article, free-plan content needs credit and still cannot be used commercially.

### Is my text private?

It depends on the route. A local engine can work without sending text away. A cloud service receives what you paste, so leave out anything sensitive.
