---
id: screen-recording
title: How to Record Your Screen With Voice for Free
seo_title: How to Record Your Screen With Voice for Free
description: Record your screen with your voice for free, then fix the usual problems: no sound, no system audio, blocked permission, dropped frames, odd formats.
order: 227
category: workflows
tags: screen recording|video|audio
tagkeys: video|audio
flow: Choose source>Allow microphone>Short test>Record>Check sound>Download
glance: Cost=free, built into your system or browser|Needs=a browser that can capture the screen|Must do=a short test before the real take
anchors: record screen with voice free|screen recording no sound|free screen recorder with microphone|record screen and audio
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: record the screen on Mac|https://support.apple.com/en-us/102618;;Apple Support: screen and system audio permission|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: record the screen on iPhone|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Chrome Help: camera and microphone permissions|https://support.google.com/chrome/answer/2693767;;Matroska: codec IDs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: ffprobe documentation|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Beginner
value: A symptom-by-symptom fix list for silent or failed screen recordings, plus a tested stdlib script that looks for an audio track in the file.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

You have a lesson to explain or a bug to show, and you press record. Then the video plays back in silence. To record your screen with your voice for free in a browser, open [Screen Recorder](/apps/screen-recorder/), keep **Record microphone** ticked, press **Start recording**, pick the screen, window or tab, and allow the microphone. Record ten seconds, press **Stop** and play it before the real take.

## Pick a recorder

| Where you are | Free option | Voice |
| --- | --- | --- |
| Desktop browser | [Screen Recorder](/apps/screen-recorder/) | Microphone box, ticked by default |
| Mac | [Screenshot toolbar](https://support.apple.com/en-us/102618), Shift-Command-5 | Choose a microphone under Options |
| Windows | [Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), Windows key + Shift + R | The help page we read does not describe audio settings, so test it |
| iPhone | [Screen Recording in Control Center](https://support.apple.com/en-us/102653) | Press and hold Record, turn Microphone on |

Menus differ between system versions. Follow the linked page if yours looks different. The web tool cannot capture the screen on iPhone or iPad, because those browsers do not offer screen capture to web pages.

## Record with the browser tool

1. Set **What to record** to screen, window or tab.
2. Leave **Record microphone** ticked for your voice.
3. **Record screen or tab audio** is also ticked. Untick it if you want only your voice.
4. Tick **Webcam overlay** if you want your face in a corner, then choose corner, size and shape.
5. Keep the three-second countdown or choose another.
6. Press **Start recording**, choose what to share and allow the permission prompts.
7. Press **Stop**, play the result and press **Download**.

Stopping the share with the browser's own control also ends the recording. Download before closing the page, because the recording is held in memory. **Try an example** makes a short recording with a drawn animation and a tone, with no permission prompts. It tells you whether your browser can record at all.

## Fix: there is no voice

- Check that **Record microphone** was ticked before you pressed Start. The box is locked during recording.
- Check the browser's site permission. In Chrome, the [documented path](https://support.google.com/chrome/answer/2693767) is Settings, Privacy and security, Site settings, then Microphone.
- Check that your system is using the microphone you are speaking into. A headset that was plugged in or a webcam microphone may be selected instead.
- Close call apps that may be holding the device, then try again.
- If the page says access was blocked, allow it and press Start again. If it says no microphone was found, connect one.

The tool asks for the microphone with echo cancellation and noise suppression switched on. These are requests to the browser, which decides what it can apply.

## Fix: there is no computer sound

Your voice and the sound from the computer are two separate sources. The browser decides whether it can offer the second. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) explains that an audio track is included only if audio is supported and available for what you chose to share.

So look in the sharing window for a share-audio switch. Try sharing a browser tab instead of the whole screen, if the sound comes from a web page. If no shared audio arrives, the tool shows a warning saying the recording will not include it. Read that warning before you talk for twenty minutes.

If the browser cannot mix two sources, the tool records only the microphone and says so. When it can, it mixes both into one track. You cannot rebalance them afterwards, so set the volume of the other sound low enough that your voice stays clear.

## Fix: it will not start

| Symptom | Likely cause | What to try |
| --- | --- | --- |
| "Cancelled or blocked" message | You closed the share window, or the system blocks it | Press Start again; check system permission |
| Nothing to pick on a Mac | The browser lacks screen permission | Apple menu, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| Start button greyed out | The browser lacks a needed feature | Read the notice above the controls; try another current browser |
| Webcam overlay refused | Canvas recording or camera unavailable | Untick the overlay and record the screen alone |
| "No camera or microphone was found" | Device missing | Connect it or untick that option |

Screen sharing must start from a click and you must grant it each time. That is how the browser interface is designed, not a fault.

## Fix: the video is choppy or odd

With a webcam overlay, the tool draws both pictures onto a canvas about 30 times a second. A hidden or minimised tab may drop frames, so make a short test with your real windows. Without the overlay there is no canvas step. With the overlay, the combined picture is also limited to 1920 pixels on its longest side.

The file may be WebM or MP4. The tool tries formats in a fixed order, WebM first, and keeps the first one the browser reports as supported. A [support answer is not a guarantee](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) that recording will succeed. Some players cannot seek in a freshly recorded file. If an editor rejects it, converting or [compressing the video](@guide:compress-video) may help; keep the original.

## Check whether the file has an audio track

Silence has two different meanings. The file may have no audio track at all, or it may have a track that recorded nothing. This standard-library script looks for track markers in WebM and MP4 files. It uses [Matroska codec IDs](https://www.matroska.org/technical/codec_specs.html) and the [MP4 handler codes](https://mp4ra.org/registered-types/handlers) `vide` and `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Save it as `tracks.py` and run `python3 tracks.py`. When we ran this block, it printed:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

For your own file, replace everything from the sample comment downward with `print(report(open("recording.webm", "rb").read()))`. It reads the whole file into memory. It is a quick search for markers, not a full parser, so it can miss other codecs or match bytes by chance. For a thorough answer, [ffprobe with `-show_streams`](https://ffmpeg.org/ffprobe.html) lists each stream.

No audio track means the source was never captured: go back to the permission and tick boxes. A track that is silent points to the wrong microphone or a muted one.

## Before the real take

Close notifications and anything private. A whole-screen recording captures whatever appears, so prefer one window or tab. Do not show passwords or keys. Tell people if their voice or face will be recorded. Our [privacy policy](@page:privacy) covers this site, and the [safe AI use checklist](@res:safety) helps if you later send the file to an AI service.

Afterwards, you may want to [even out the loudness](@guide:audio-loudness), [reduce background noise](@guide:denoise-audio), or [turn the recording into text](@guide:transcribe-audio). For publishing, see [AI for YouTube creators](@guide:ai-for-youtube-creators) and the [free workflow checklist](@res:free-workflow).

## Go deeper

**Why the timer keeps running.** The tool drives its timer and overlay drawing from a background worker, because page timers are slowed in hidden tabs. This helps but does not promise full frame rate.

**Memory.** The recorder collects data every second and builds one file at the end. Long takes need more memory. Record in parts for anything important.

**What is remembered.** The tool saves your tick boxes and menu choices on your device. It does not save the recording there.

## Frequently asked questions

### Is my screen recording uploaded?

No. It stays in the page's memory until you download it.

### Can I record my voice only?

Yes. Set **What to record** to microphone only.

### Can I pause?

Yes, if the browser's recorder supports it. Use **Pause** and then **Resume**.

### Can I record a phone screen with this page?

Not on iPhone or iPad, and many other mobile browsers do not offer screen capture either. Use the phone's own recorder.
