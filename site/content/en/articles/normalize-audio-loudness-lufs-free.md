---
id: audio-loudness
title: Video Audio Loudness (LUFS) and How to Normalize It Free
seo_title: Normalize Video Audio Loudness (LUFS) Free
description: What LUFS means, which targets are actually published, and how to measure and normalize your video's sound for free with FFmpeg or Audacity.
order: 212
category: workflows
tags: LUFS|audio loudness|video
tagkeys: loudness|audio|video
flow: Measure>Pick a target>Check peaks>Normalize>Measure again
glance: Cost=free tools|Unit=LUFS (integrated)|Watch=true peak and sample rate
anchors: normalize audio loudness|what is LUFS|ffmpeg loudnorm two pass|video too quiet
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Beginner
value: A tested stdlib loudness meter and gain planner, plus a two-pass FFmpeg run we measured, including the cases where it silently changes mode or sample rate.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Spotify says it plays tracks back at [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/); Apple recommends that podcasters keep [about -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). To normalize your own video for free: measure its integrated loudness, choose the target your destination actually publishes, run FFmpeg's `loudnorm` filter twice (or Loudness Normalization in Audacity), keep the picture untouched, and measure the result again.

## LUFS in plain words

LUFS means "loudness units relative to full scale". It is a number for how loud a whole programme **sounds**, not how tall its waveform is. All values are negative in normal files, and closer to zero is louder: -14 is louder than -23. LKFS is the same unit under another name.

The measurement is defined in [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770); the version marked in force when we checked was BS.1770-5. In short, the signal is filtered to resemble how we hear, averaged over short blocks, and very quiet blocks are ignored so that pauses do not drag the number down.

Three numbers are easy to mix up:

- **Integrated loudness (LUFS):** the whole file in one value. This is what targets refer to.
- **True peak (dBTP):** the highest level of the reconstructed waveform, including what happens between samples.
- **Sample peak (dBFS):** the highest stored sample. It can be lower than the true peak.

## Which target should you use?

Use the figure published by the place that receives the file. These are the ones we could confirm on official pages on 2026-12-05:

| Published by | Applies to | Loudness | Peak |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Broadcast programmes | -23.0 LUFS | -1 dBTP in production |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Podcast audio | around -16 LKFS, ±1 dB | not above -1 dB FS true peak |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Music masters and playback | -14 LUFS | below -1 dB true peak; -2 if louder than -14 |

**What about YouTube, TikTok or Reels?** We give no number. The [YouTube upload encoding page](https://support.google.com/youtube/answer/1722171) we checked lists audio codec, channels, sample rate and bitrate, but no loudness target. Figures repeated on blogs for these platforms are not something we can verify. If a client or platform gives you a written target, use that. If nobody does, pick one value, use it for all your videos, and listen next to videos you consider comfortable. That is a house style, not a rule.

## Measure before you change anything

The quickest route needs no installation. Our [Video Checker](/apps/video-checker/) reads a video or audio file in your browser, without uploading it, and shows integrated loudness and sample peak. Know its limits:

- it only measures; it does not change your file;
- the target box starts at -14 as a common reference, not a rule, so type your own;
- it reports **sample peak**, not true peak;
- it measures audio only up to 15 minutes and 500 MB, after the browser resamples it to 48 kHz.

With FFmpeg installed, this prints the numbers needed for the next step and writes no file:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Here -16 is only an example target. Replace it with yours. At the end of the log you get `input_i`, `input_tp`, `input_lra`, `input_thresh` and `target_offset`.

## Normalize with FFmpeg in two passes

The [loudnorm documentation](https://ffmpeg.org/ffmpeg-filters.html) describes single-pass and double-pass use. For a finished file, use two: feed the measured values back in.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Use **your** measured numbers, not these. `-c:v copy` [copies the video stream](https://ffmpeg.org/ffmpeg.html) without re-encoding, so only the sound is processed. `TP=-1.5` leaves a little more room than -1; that margin is our choice. If you type this in zsh with shell variables, write `${VAR}` inside the quotes, because `$VAR:l` has a special meaning there.

### What happened when we ran it

We built a 40-second test video with a synthetic 997 Hz tone that changes level every 10 seconds, and used FFmpeg 8.1.2. This command creates it, so you can repeat the test:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

It is a tone, not speech, so treat the results as a demonstration of behaviour. We measured each file with the measuring command above (`input_i` and `input_tp`) and ran the second pass once per target, changing only `I=`. Another FFmpeg version may give slightly different numbers.

| Run | Mode reported | Re-measured loudness | Re-measured true peak |
| --- | --- | --- | --- |
| Before | none | -21.57 LUFS | -17.88 dBTP |
| Target -16 | Linear | -15.97 LUFS | -12.31 dBTP |
| Target -5 (deliberately extreme) | Dynamic | -5.24 LUFS | -1.50 dBTP |

Two lessons. First, read the "Normalization Type" line. The documentation says linear mode needs all four measured values, a target loudness range not lower than the source's, and a gain that does not push the true peak past your limit; otherwise it reverts to **dynamic** mode, which changes the level over time. Second, dynamic mode did not land exactly on the extreme target: the output measured -5.24 LUFS for a target of -5, with its true peak at the -1.5 limit. Always measure the output file.

We also ran a single pass at -16 without `-ar 48000`: the output audio came out at **96000 Hz**. The documentation explains that dynamic mode upsamples to 192 kHz to detect true peaks and tells you to set the output rate explicitly.

## Normalize with Audacity instead

If you prefer buttons and work on an audio file, the [Audacity manual](https://manual.audacityteam.org/man/loudness_normalization.html) puts it under **Effect > Volume and Compression > Loudness Normalization**. Choose perceived loudness and type your target; the default is -23 LUFS. Note its "dual mono" option: it is on by default and changes how a mono track is measured, so another meter may disagree by about 3 LU. We did not run Audacity for this guide; this paragraph follows the manual. Put the exported audio back into your video with your editor.

## Check the arithmetic with Python

This script needs only the standard library and no FFmpeg. It implements the 48 kHz measurement, then asks: if I simply turn the volume up to the target, do the peaks still fit?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Save it as `loudness.py` and run `python3 loudness.py`. Our run printed:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

The two signals are equally loud, yet one cannot simply be turned up: a single click already sits near full scale. Gain is subtraction (target minus measured), and every peak moves by the same amount. When it does not fit, you must repair the click, limit the peaks, or accept a lower target.

To measure your own file, export a 48 kHz 16-bit WAV (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), then call `lufs(read_wav("a.wav"))`. On the test file above, this script gave -21.44 LUFS and FFmpeg's `ebur128` filter reported -21.4 for the AAC original. A silent file makes `lufs` return `None`. Pure Python is slow on long files.

## Fix problems that normalizing cannot

- **Music drowns the voice.** One gain value moves both together. Lower the music in your editor first.
- **One speaker is much quieter.** Adjust that section or track before normalizing the whole.
- **Noise rises too.** Turning up a quiet recording turns up its hiss by the same amount.
- **Clipped recording.** Distortion already in the file stays there.

## Where our other tools fit

[Script to Video Studio](/apps/script-to-video-studio/) levels the AI voice-over it generates by **RMS** (target -16 dBFS, peak kept at or below -1 dBFS). RMS is not LUFS, so measure the exported video if you have a loudness requirement. [Vertical Clipper](/apps/vertical-clipper/) has no volume control; set the level of your source first, then see [turning horizontal video into vertical](@guide:vertical-video).

For the rest of the workflow, read [free AI video tools](@guide:free-ai-video-tools), [AI for YouTube creators](@guide:ai-for-youtube-creators), [making SRT subtitles](@guide:srt-subtitles) and our [free AI workflow checklist](@res:free-workflow). If AI voices are part of your video, check [our AI content disclosure](@page:ai) for how we label our own.

## Go deeper

**Gating.** The meter uses 400 ms blocks with 75% overlap. Blocks at or below -70 LKFS are dropped, then blocks more than 10 LU below the remaining average. That is why the last check in the script, which appends silence, barely moves the result.

**Channels.** The same mono signal on two channels measures about 3 LU higher than on one. Decide which you are measuring before comparing tools.

**Loudness range.** LRA describes how much loudness varies. In our test, a constant tone with a measured LRA of 0.00 stayed in dynamic mode even at a target of -16, with all measured values supplied and `linear=true`. We made it with `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. If you see that, do not assume linear mode: read the summary.

**Playback normalization is not your normalization.** Spotify states it applies gain during playback and may limit how far it raises a quiet track because of headroom. Other services can behave differently, and we make no claim about ones we have not checked.

**Limits of the script.** It handles one or two channels, 48 kHz coefficients only, sample peak only, and has not been certified against official test signals beyond the assertions shown.

## Frequently asked questions

### Is louder always better?

No. If a service turns loud files down, extra loudness gains nothing and heavy limiting may cost you quality.

### Is peak normalization the same thing?

No. It scales to the highest peak. Two files with equal peaks can sound very different in loudness.

### Does normalizing reduce video quality?

With `-c:v copy` the video is not re-encoded. The audio is re-encoded to AAC in our command, so keep your original.

### Can I do this on a phone?

You can measure with Video Checker in a mobile browser if it can decode your file. The FFmpeg route above is for a computer.

### Why do two meters disagree?

Check which file each one read, true peak versus sample peak, resampling, and mono handling.
