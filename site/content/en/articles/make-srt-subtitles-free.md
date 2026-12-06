---
id: srt-subtitles
title: How to Make SRT Subtitles for Free and Fix Them
seo_title: How to Make SRT Subtitles for Free (and Fix Them)
description: Make SRT subtitles free with speech-to-text in your browser, then fix wrong words, long lines and timing, with a runnable Python checker.
order: 205
category: workflows
tags: SRT subtitles|speech to text|video
tagkeys: subtitles|speech-to-text|video
flow: Transcribe>Fix words>Fix line length>Fix timing>Check>Upload
glance: Cost=free, runs in your browser|File=plain UTF-8 .srt|Must do=read every line yourself
anchors: how to make SRT subtitles|free SRT generator|fix subtitle timing|speech to text subtitles
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Beginner
value: A tested stdlib script that finds overlaps and hard-to-read cues and shifts timings, plus a symptom-by-symptom repair table.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-23
publish_at: 2026-12-23T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

To make SRT subtitles for free, open [Subtitle Studio](/apps/subtitle-studio/), add your video or audio under "Auto subtitles from audio or video", choose the spoken language, press **Create subtitles**, correct the text in the input box, and download the `.srt` file. Speech recognition (Whisper) runs in your browser: the model is downloaded, your recording is not uploaded. The draft will still need a human read.

## What is inside an SRT file

An SRT file is plain text. Each subtitle (a "cue") has a number, a time range, one or more lines of text, and then a blank line:

```text
1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,600 --> 00:00:06,000
Today we make subtitles.
```

The time is hours, minutes, seconds, then a **comma** and milliseconds. [YouTube's help page](https://support.google.com/youtube/answer/2734698) lists SubRip (.srt) among its basic formats, says the file must be plain UTF-8 and says style markup is not recognised. WebVTT is a close relative, but it starts with the line `WEBVTT` and uses a [period before the milliseconds](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). Renaming `.vtt` to `.srt` therefore does not convert it.

## Make the first draft

Two of our free tools can produce an SRT. Pick by what you need to do next.

| | [Speech to Text](/apps/speech-to-text/) | [Subtitle Studio](/apps/subtitle-studio/) |
| --- | --- | --- |
| Input | Audio file, video file or microphone | Audio or video file, or an existing .srt, .vtt, .ass |
| Timing source | Whisper segment timestamps | Whisper word timestamps, grouped into cues |
| Models | tiny (about 44 MB), base (about 80 MB) | tiny (about 41 MB), base (about 77 MB) |
| Downloads | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Line length control | No | 32, 37, 42 characters or off; 1 or 2 lines |
| Best for | A transcript with a quick subtitle file | Subtitles you intend to repair |

Steps in Subtitle Studio:

1. Scroll to the auto subtitle section and add your file.
2. Choose a model. Try base first if your device can handle it, and tiny if it is too slow.
3. Choose the spoken language instead of automatic detection when you know it.
4. Press **Create subtitles** and wait. The first run downloads the model.
5. The cues appear in the input box. The output box below follows your edits.
6. Press **Download**.

One trap in Speech to Text: its `.srt` and `.vtt` buttons build the file from the recognised segments, **not** from the transcript box. Words you correct in that box reach the copied text and the `.txt` file, but not the subtitle file. To correct subtitles, download the SRT, open it in Subtitle Studio and edit there.

## Fix the words

The [Whisper model card](https://github.com/openai/whisper/blob/main/model-card.md) warns that the model can write text that was never spoken, can repeat itself, and is less accurate for some languages, accents and dialects. So play the video and read along. Look especially at:

- names, product names and technical terms;
- numbers, prices, dates and negations ("can" against "cannot");
- sentences that appear during silence or music;
- the same phrase repeated several times.

If you want a chatbot to help with punctuation, tell it to keep numbers and time ranges unchanged, then run the checker below. Do not paste private recordings into a service you have not checked.

## Fix line length and reading speed

Netflix publishes delivery rules for its own productions. They are a useful yardstick, not a law for your channel. The [general requirements](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) allow two lines at most and a cue lasting from five sixths of a second to 7 seconds. The [English style guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) sets 42 characters per line and up to 20 characters per second for adult programmes.

Subtitle Studio defaults to 42 characters and 2 lines. A cue that does not fit is cut into several cues, and the time is shared in proportion to the characters when no word timings are available. Check the new cut points by ear. The tool does not fix a cue that is too fast to read: shorten the sentence or lengthen the cue.

## Fix timing

| Symptom | Likely cause | Repair |
| --- | --- | --- |
| Every line is late by the same amount | Constant offset, for example a new intro was removed | Negative number in **Shift** |
| Every line is early by the same amount | Something was added at the start | Positive number in **Shift** |
| Fine at first, worse and worse later | Different frame rate or playback speed | Stretch all times by one factor |
| One section is off after a cut | The video was edited | Retime from the cut onwards, or transcribe again |
| Two cues on screen together | Overlapping times | End the first before the next starts |
| Strange characters | Wrong text encoding | Save as UTF-8 |

**Shift** is in seconds. Plus makes subtitles appear later, minus earlier, and times never go below zero.

The frame-rate menu multiplies every time by a fixed ratio. The entry labelled "23.976 → 25" multiplies by about 1.0427, which makes times later. "25 → 23.976" multiplies by about 0.959. Do not rely on the label alone: after choosing, test a line near the **end** of the video. If the drift doubled, use the opposite entry.

## Check the file with Python

The tools above do not report overlaps or reading speed. This script uses only the standard library, needs no network, and also shifts or stretches times.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Save it as `srtcheck.py` and run `python3 srtcheck.py`. When we ran this block, it printed:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

To use it on your own file, replace `SAMPLE` with `open("video.srt", encoding="utf-8-sig").read()`, delete the `assert` lines (they describe the sample), and save the result to a new file with `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. Without `encoding`, some systems (often Windows) fail on accented text or save it in the wrong encoding. Keep the original.

The parser is deliberately strict: it stops at a missing blank line or a dot used instead of a comma. A lenient reader may silently skip such a cue, so a loud error is more useful here. Cue numbers in its report count from the top of the file.

## Upload to YouTube

In YouTube Studio, [the documented steps](https://support.google.com/youtube/answer/2734796) are: open **Subtitles**, choose the video, add the language, press **Add**, choose **Upload file**, pick **With timing**, press **Continue**, select the file and save. Then watch the video with captions on.

If you also edit the video itself, see [free AI video tools](@guide:free-ai-video-tools), [AI for YouTube creators](@guide:ai-for-youtube-creators) and a [free AI tool workflow](@guide:free-workflow). For recordings of calls, [AI meeting notes](@guide:ai-meeting-notes) covers the summary side, and [what tokens are](@guide:tokens) explains how models cut text into pieces.

## Go deeper

**How the timestamps arise.** Both tools decode audio to 16 kHz in the browser and transcribe it in 30-second windows with overlap. Speech to Text asks Whisper for segment timestamps. Subtitle Studio asks for word timestamps, then starts a new cue at a pause, after end punctuation, past a maximum duration, or when the text no longer fits. These are model estimates, so a cue can start slightly before or after the voice.

**Word timings are not kept in SRT.** SRT stores only the cue range. After auto subtitles, the studio works from the SRT text in the input box, so a karaoke ASS made from it should be checked word by word.

**Stereo files.** The tools average the first two channels. If one speaker is on a very quiet channel, fix the audio mix before transcribing.

**Model choice.** The [Whisper repository](https://github.com/openai/whisper) lists larger models than tiny and base and says performance varies widely by language. The browser tools offer only the two small ones. If the draft is poor, a larger model run locally is an option, at the cost of setup and memory.

**Limits of the checker.** It cannot tell whether the words are right or whether a cue matches the voice. It counts characters as Python code points, so normalise decomposed accented text (NFC) first.

## Frequently asked questions

### Can I make subtitles without uploading my video?

Yes. In both tools the recording is processed on your device. Only the model and runtime files are downloaded.

### Are the subtitles burned into the picture?

No. You get a separate file. Subtitle Studio cannot burn subtitles into video; import the file in a video editor if you need that.

### SRT or VTT?

Use what the destination asks for. YouTube accepts both. Web pages using the HTML `track` element use WebVTT.

### Can it translate the subtitles?

These tools transcribe the spoken language; they are set to transcription, not translation. Translate the text separately, keep the times, and have someone who knows the language read it.

### How long does it take?

It depends on the length of the recording, the model and your device. We give no figure; test a one-minute clip first.
