---
id: denoise-audio
title: How to Remove Background Noise From a Recording, Free
seo_title: Remove Background Noise From a Recording Free
description: Remove hiss, hum and room noise for free with Audacity or FFmpeg, measure what changed, and learn which noises cannot be removed cleanly.
order: 217
category: workflows
tags: noise reduction|audio cleanup|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Keep the original>Name the noise>Sample it>Reduce gently>Listen>Export
glance: Cost=free|Tools=Audacity or FFmpeg|Watch=watery, hollow voice
anchors: remove background noise from audio|free noise reduction|ffmpeg afftdn|audacity noise profile
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Beginner
value: A symptom table, a measured afftdn run showing why the noise floor setting matters, and a stdlib noise-floor meter.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Noise reduction lowers a sound you do not want that sits **behind** the one you do; it is not the same as repairing a voice that is distorted, clipped or far from the microphone. To remove steady noise for free: in Audacity, select a stretch containing only noise, take its profile, then apply Noise Reduction to the whole track; or run FFmpeg's `afftdn` filter. Start gently, listen, and keep the original.

## Name the noise first

| What you hear | Kind | What to try | Realistic outcome |
| --- | --- | --- | --- |
| Constant hiss or fan | Steady, broadband | Audacity Noise Reduction or `afftdn` | Often clearly better |
| Low rumble, desk bumps through a stand | Low frequency | High-pass filter | Helps rumble below the voice |
| Mains hum or a whistle | Narrow tones | Notch filter first | Depends on the harmonics |
| Traffic, crowd, keyboard, clicks | Changing | Edit by hand, or record again | Poor with profile methods |
| Echoing room | Reverberation | Move closer, soften the room | Noise reduction is not the tool |
| Crackling distortion | Clipping | Lower input level and re-record | Not a noise problem |

The [Audacity manual](https://manual.audacityteam.org/man/noise_reduction.html) says its effect is not suitable for clicks, pops or irregular noise such as traffic or audiences. It also warns that results may disappoint when noise is loud or variable, or when speech is not much louder than the noise.

## Route 1: Audacity

Following the manual (we did not run Audacity for this guide):

1. Open a copy of your recording.
2. Select a part with **only noise**, such as a pause before you spoke. The manual asks for at least 2048 samples; longer is better.
3. Open **Effect > Noise Removal and Repair > Noise Reduction** and press **Get Noise Profile**.
4. Select the audio to clean and open the effect again.
5. Adjust, **Preview**, then apply.
6. Export as a new file.

The manual lists three controls: noise reduction in dB, sensitivity, and frequency smoothing. It advises the lowest values that give an acceptable result. The **Residue** option plays what would be removed. If you hear words in it, you are cutting into the voice.

## Route 2: FFmpeg

For a recording or a video file:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` leaves the picture untouched, since [stream copy](https://ffmpeg.org/ffmpeg.html) does not decode or encode it. For an audio file, use `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

The [filter documentation](https://ffmpeg.org/ffmpeg-filters.html) gives these for `afftdn`:

- `nr`: amount of reduction in dB, default 12, from 0.01 to 97.
- `nf`: estimated noise floor, default -50, from -80 to -20.
- `tn`: track a changing noise floor, off by default.
- `om`: output mode; `om=n` outputs only the removed noise, useful as a listening check.

The `highpass` filter removes content below a cutoff. Its documented default is 3000 Hz, which would ruin speech, so always set `f` yourself. The 80 Hz used here is our cautious starting value; listen to deep voices.

FFmpeg also has `anlmdn`, for broadband noise using non-local means, and `arnndn`, a neural-network speech denoiser. `arnndn` requires a model file that you must supply; only use one from a source you trust. We did not test either.

## What happened when we ran it

We built a synthetic file with FFmpeg 8.1.2: two seconds of white noise alone, then a 300 Hz tone with the same noise. The tone stands in for a voice; it is not speech. Save this as `n.sh` in an empty folder and run `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

Our run printed:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

The values are RMS levels in dBFS; more negative is quieter.

| Setting | Noise-only part got quieter by | Tone part changed by |
| --- | --- | --- |
| High-pass at 80 Hz | almost nothing | almost nothing |
| `afftdn`, default floor | about 1 dB | almost nothing |
| `nf=-40`, `nr=12` | about 9 dB | under 0.1 dB |
| `nf=-40`, `nr=24` | about 12 dB | under 0.1 dB |

The lesson: with the default floor of -50 the filter did very little, because our noise was near -39. Telling it where the floor is mattered more than anything else. Also, doubling `nr` did not double the benefit. A pure tone is far easier to preserve than a voice, so this says nothing about how natural speech will sound.

## Measure your own noise floor

This standard-library script finds the quietest and loudest half-second of a 16-bit WAV file and suggests a starting `nf`.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

Run `python3 floor.py`. It builds its own test signal and printed:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

For your recording, convert it with `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`, then run:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

It assumes your file has at least half a second without speech. If it does not, the "floor" is really quiet speech and the suggestion is too high. A file with digital silence will report an unrealistically low floor. Treat the number as a first guess.

## Listen like a critic

Use headphones and compare the same ten seconds before and after. Signs you went too far:

- the voice sounds watery or metallic;
- the ends of words or soft consonants vanish;
- the background pumps up and down between words;
- silence is so dead that cuts become obvious.

If you hear these, lower the reduction. A little steady hiss is usually easier to listen to than a damaged voice. That is our editorial preference.

## Prevent it next time

Move the microphone closer to the mouth, switch off fans where safe, close windows, add soft furnishings, and record a few seconds of room tone at the start. When recording with a microphone in our [Screen Recorder](/apps/screen-recorder/), it asks the browser for echo cancellation and noise suppression. These are requests: [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) says a plain `true` is a preference, and support is limited. It does not clean files you already have, and none of our browser tools does.

## Where noise reduction fits in the order of work

Clean noise first, then set the level, because turning up a recording turns up its noise too. See [normalizing loudness](@guide:audio-loudness). Then [make subtitles](@guide:srt-subtitles), and only at the end [compress the video](@guide:compress-video). For calls, see [AI meeting notes](@guide:ai-meeting-notes); for the wider toolkit, [free AI video tools](@guide:free-ai-video-tools) and the [free workflow checklist](@res:free-workflow). [Video Checker](/apps/video-checker/) can measure the loudness of the result, though it does not measure noise.

## Go deeper

**Why a noise sample helps.** Profile methods estimate what the noise looks like across frequencies, then turn down parts that resemble it. When voice and noise share frequencies, turning one down affects the other.

**Sampling inside FFmpeg.** `afftdn` has a `sample_noise` command to start and stop learning a profile from the input; the documentation shows it with `asendcmd`. We did not use it here.

**Stereo.** If each channel has different noise, check both. The script reads only the first.

## Frequently asked questions

### Can noise be removed completely?

Usually not without harming the sound you keep. Aim for unobtrusive.

### Should I denoise before transcribing?

Try both and compare the text. We have not measured whether it helps.

### Can I remove music behind a voice?

That is source separation, a different task from the methods here.

### Does this reduce video quality?

Not with `-c:v copy`. The audio is re-encoded, so keep your original.

### Is it safe to upload recordings to an online cleaner?

Check who processes them and what they keep, and get consent from people recorded. The two routes above run on your computer.
