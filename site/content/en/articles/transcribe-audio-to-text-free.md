---
id: transcribe-audio
title: How to Transcribe a Recording to Text for Free
seo_title: How to Transcribe a Recording to Text for Free
description: Turn a recording into text free with Whisper in your browser, then take the raw draft apart: errors, names, numbers, repeats and missing paragraphs.
order: 226
category: workflows
tags: speech to text|transcription|audio
tagkeys: speech-to-text|audio
flow: Record>Transcribe>Read against audio>Fix numbers and names>Split paragraphs>Save
glance: Cost=free tool in your browser|Upload=your recording stays on your device|Must do=check the draft against the audio
anchors: transcribe audio to text free|turn a recording into text|free transcription in browser|voice memo to text
sources: OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;OpenAI Whisper repository|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Google Docs Help: type with your voice|https://support.google.com/docs/answer/4492226;;Microsoft Support: transcribe your recordings|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Beginner
value: A part-by-part teardown of a raw transcript and a tested stdlib script that lists numbers and repeated sentences to check.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

To turn a recording into text for free, open [Speech to Text](/apps/speech-to-text/), add your audio or video file, choose the spoken language, press **Transcribe**, then copy the text or download it as `.txt`. The tool runs OpenAI's Whisper model in your browser. Model files are downloaded, but your audio is not uploaded. What you get is a draft, and the useful work is checking it.

If your goal is a subtitle file, read [how to make SRT subtitles](@guide:srt-subtitles) instead. If your goal is decisions and action items from a call, see [AI meeting notes](@guide:ai-meeting-notes). This page is about one thing: readable, trustworthy text.

## Run the first pass

1. Open [Speech to Text](/apps/speech-to-text/).
2. Pick a model. Tiny is listed at about 44 MB and base at about 80 MB. Base is the more accurate of the two, and tiny is faster.
3. Check **Spoken language**. The menu may already be set to the language of the page, or to your last choice. Change it to the language actually spoken, or pick automatic detection.
4. Add an audio or video file. If a file cannot be read, the page suggests MP3, WAV, M4A or MP4. You can also press **Record with microphone**.
5. Press **Transcribe**. The first run downloads the model and a runtime file, so use a connection you are happy to spend data on.
6. When the text appears, copy or download it before you leave. Starting a new run clears the box.

The microphone button records only so the tool can transcribe it. The page offers no button to save that audio, so use a recorder first if you need to keep it. Our [screen recorder](/apps/screen-recorder/) has a microphone-only mode with a download button.

The browser must read and decode the [complete file](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) before transcription starts. A very long recording therefore needs a lot of memory. Cut it into parts if the page struggles, and test one minute before you commit to an hour.

## Teardown of a raw transcript

Here is an invented example of the kind of draft you may get. It is written for this guide, not output from a test:

```text
so the meeting moves to 14:30 on friday we need 25 chairs thank you for watching
thank you for watching the budget is now approved yet ask lan before the 12th
```

Take it apart one piece at a time.

**The block shape.** The tool shows the transcript as one piece of text. It adds no headings and no speaker names. Punctuation and capitals come from the model and may be uneven. Paragraphs are your job.

**The times and counts.** "14:30" and "25" look precise, which makes them easy to trust. Play those moments again. A wrong digit reads just as smoothly as a right one.

**The stray sentence.** "Thank you for watching" does not belong in a meeting. The [Whisper model card](https://github.com/openai/whisper/blob/main/model-card.md) says output may include text that was not actually spoken, and that repeated text can occur. Listen to that spot. If nobody said it, delete both copies.

**The flipped meaning.** "The budget is now approved yet" is odd. The speaker probably said "not". One short word reverses the decision, so check every negation by ear.

**The names.** A model can only guess how a person or product is spelled. Keep a list of the correct spellings beside you and search for each.

**The speaker.** Nothing shows who said "ask Lan". The same model card says speaker classification and diarization have not been robustly evaluated. Add names yourself, and only where you are sure.

## Compare the free routes

| Route | Takes a file? | Where the audio goes | Good to know |
| --- | --- | --- | --- |
| [Speech to Text](/apps/speech-to-text/) | Yes, audio or video | Processed on your device | Two small models; no speaker labels |
| [Google Docs voice typing](https://support.google.com/docs/answer/4492226) | The help page describes live microphone speech only | Check Google's terms | Needs Chrome, Edge or Safari |
| [Word transcribe](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Yes: WAV, MP4, M4A, MP3 | Saved to your OneDrive | Needs a Microsoft 365 subscription, so it is free only if you already have one |

Word separates speakers as "Speaker 1", "Speaker 2" and so on, and its page states a monthly limit for uploaded audio. Plans change, so read the linked page before relying on it. Playing a file through your speakers into a voice typing box is possible to try, but it adds room noise and we do not recommend it.

## Improve the audio before you rerun

When a draft is poor, editing it word by word may be slower than fixing the input.

- Remove steady hiss or hum with the method in [removing background noise](@guide:denoise-audio), then compare by ear.
- Raise a very quiet recording using the steps for [audio loudness](@guide:audio-loudness).
- Try the base model if you used tiny.
- Set the spoken language by hand if automatic detection chose wrongly.
- If one person sits far from the microphone, expect more errors on their lines and check them first.

The [Whisper repository](https://github.com/openai/whisper) notes that performance varies widely between languages. A good result on one recording tells you little about another.

## List what to check with Python

This script uses only the standard library and needs no network. It groups sentences into paragraphs, lists numbers to verify and reports sentences that occur more than once. It depends on end punctuation, so add full stops first if your draft has none.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

Save it as `review.py` and run `python3 review.py`. When we ran this block, it printed:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

For your own transcript, replace `SAMPLE` with `open("transcript.txt", encoding="utf-8").read()` and delete the `assert` lines. The script only points at places to check. It cannot know what was said, and numbers written as words are not listed.

## Finish and store it

Read the whole text once with the audio playing. Mark anything you cannot make out as "[unclear 12:40]" instead of guessing. Keep the original recording until the text has been accepted.

On a shared computer, note that this site also saves the first 80 characters of a result in your browser's local storage, to show what you last did. Clear the site data if that matters.

Think about the people in the recording. Get permission before recording or transcribing them. If you plan to paste the text into a chatbot for tidying, run through the [safe AI use checklist](@res:safety) and the [AI privacy settings guide](@guide:ai-privacy-checklist). Ask it to keep names and numbers unchanged, then compare with your draft using the [fact-check checklist](@res:hallucination). Our [privacy policy](@page:privacy) explains how this site handles data.

## Go deeper

**What happens to the audio.** The tool decodes to 16 kHz in the browser. For a file with two or more channels it averages the first two. It then transcribes in 30-second windows with a 5-second stride, in a background worker. A speaker on a third channel would be left out.

**What is in each download.** The `.txt` file takes whatever is in the transcript box, including your corrections. The `.srt` and `.vtt` buttons build from the recognised segments, so edits in the box do not reach them.

**Transcribe, not translate.** The tool is set to transcription. Choosing a different language from the one spoken is not a reliable way to translate.

## Frequently asked questions

### Is my recording uploaded?

No. The model and runtime files are downloaded, and the audio is processed on your device.

### Can it tell speakers apart?

No. The tool returns text without speaker labels. Add them while you listen.

### Can I use a video file?

Yes. The file picker accepts audio and video. Whether a particular file decodes depends on your browser.

### How accurate is it?

We give no figure. It depends on the recording, the language, the voices and the model. Test a short clip and count the errors yourself.
