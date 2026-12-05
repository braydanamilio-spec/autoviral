---
id: compress-video
title: How to Compress a Video Without Visible Quality Loss, Free
seo_title: Compress a Video Without Visible Quality Loss
description: Shrink a video for free with FFmpeg: choose a quality setting, test a short sample, compare by eye and by SSIM, and keep the original file.
order: 216
category: workflows
tags: video compression|FFmpeg|CRF
tagkeys: compression|ffmpeg|video
flow: Keep the original>Test a sample>Choose quality>Encode>Compare>Share
glance: Cost=free|Tool=FFmpeg with libx264|Rule=judge with your own eyes
anchors: compress video without losing quality|reduce video file size free|ffmpeg crf|make video smaller
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Beginner
value: A reproducible test showing how grain changes file size and SSIM at the same CRF, plus a stdlib script for fitting a size limit.
format: head-to-head
opening: command-or-code
date: 2027-02-04
publish_at: 2027-02-04T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

This is the short answer: keep your original, re-encode the picture with a constant quality setting (CRF), copy the sound, then watch the result. A higher CRF number gives a smaller file and lower quality. No lossy re-encode is mathematically lossless, so the honest goal is a loss you cannot see at the size you will actually watch. The value 20 here is our starting point for a test, not a universal answer.

## Before you compress: do you need to?

Compression always trades something. Check these first:

- **Trim what you do not need.** Removing a long silent start saves space without touching the rest.
- **Check the resolution.** [Video Checker](/apps/video-checker/) shows resolution and duration in your browser, without uploading the file.
- **Ask what the destination accepts.** A platform may re-encode your upload anyway, so sending it a very small file can mean two rounds of loss.
- **Only changing the container?** Use stream copy. The [FFmpeg documentation](https://ffmpeg.org/ffmpeg.html) says it copies packets without decoding or encoding them, so there is no quality loss and also little or no size saving.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

This fails if the target container cannot hold the codec in your file. We have no compressor among our own browser tools: [Image Compressor](/apps/image-compressor/) is for pictures only. For video, this guide uses FFmpeg on a computer.

## Three ways to make a file smaller

| Approach | You control | Good when | Weakness |
| --- | --- | --- | --- |
| Constant quality (CRF) | The quality level | You want it to look right | Final size is not known in advance |
| Target bitrate | The approximate size | There is a hard upload limit | Hard scenes may look worse |
| Lower resolution | The pixel count | Viewers use small screens | Fine detail and small text suffer |

The [FFmpeg codecs documentation](https://ffmpeg.org/ffmpeg-codecs.html) describes `crf` as setting the quality for constant quality mode, and `preset` and `tune` as setting the encoding preset and tuning. A slower preset spends more computing time to compress. Do not assume how much it saves on your footage: try two presets on the same sample.

## The command, option by option

- `-c:v libx264` encodes H.264, a widely supported choice. [YouTube's upload page](https://support.google.com/youtube/answer/1722171) recommends H.264 in MP4 with 4:2:0 chroma, and the same frame rate as the recording.
- `-crf 20` is the quality knob.
- `-preset slow` trades time for efficiency.
- `-pix_fmt yuv420p` produces 4:2:0 video.
- `-c:a copy` leaves the audio exactly as it was. If MP4 cannot hold your audio codec, use `-c:a aac -b:a 192k`.
- `-movflags +faststart` moves the index to the start of the file after encoding, as the [formats documentation](https://ffmpeg.org/ffmpeg-formats.html) describes. YouTube's page asks for this too.

Do not add `-r` to change the frame rate unless you mean to.

## Test on a short sample first

Encoding a long video to find out it looks bad wastes time. Cut a 20-second piece with the hardest material: fast motion, dark areas, grain, foliage, confetti or small text.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Repeat with a few numbers, for example 18, 23 and 28. Then watch full screen, at normal speed, on the screen your audience uses. Pause on the same frame in each. Take the highest number whose result you cannot tell apart from the original.

## What happened when we ran it

We made two synthetic 4-second 720p videos with FFmpeg 8.1.2: a clean test pattern, and the same pattern with random grain added. Save this as `c.sh` in an empty folder and run `bash c.sh`. It overwrites `clean.mp4`, `grainy.mp4` and `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

Our run printed:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Sizes are in bytes. SSIM compares the output with its source; 1 means identical by that measure. Your numbers may differ with another build or machine.

Three things to take from it. First, the same CRF gave very different sizes: at 18 the grainy file was about ten times the clean one. Second, the grainy file shrank sharply between 18 and 23, and its SSIM fell a lot at the same step: much of what was thrown away was grain. Third, this is artificial footage with artificial noise. It shows behaviour, not the numbers you will get.

SSIM is a screening number, not a verdict. It does not know what your viewers care about. FFmpeg also has a [libvmaf filter](https://ffmpeg.org/ffmpeg-filters.html) for the VMAF measure, if your build includes it; we did not use it here.

## When there is a hard size limit

If a form or chat refuses anything over a given size, work backwards: size divided by duration gives the total bitrate. Subtract audio, and what is left is for video. This script uses only the standard library.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Run `python3 budget.py`. Our output:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

The 100 MB is only an example; use the real limit, and check whether it counts a megabyte as 1,000,000 or 1,048,576 bytes. The script keeps a 3% margin for container overhead, which is our assumption. As bits per pixel fall, expect visible damage and consider a lower resolution.

Then encode in two passes, replacing 2458 with your figure (macOS and Linux syntax; on Windows write `NUL` instead of `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Check the actual size afterwards; the encoder aims at an average and does not promise it.

To reduce the resolution as well, add `-vf "scale=-2:720"` to both passes. The `-2` keeps the aspect ratio with an even width.

## Common mistakes

- Re-compressing an already compressed export again and again. Go back to the original.
- Overwriting the source file.
- Running these commands on HDR footage without checking. They write 8-bit video and do no HDR to SDR tone mapping, so colours may look wrong. Test a sample first.
- Judging on a phone-sized preview when viewers use a TV.
- Raising the bitrate of a poor source and expecting detail to return.
- Compressing before editing. Edit first, compress last.

If the sound is the problem, compressing will not fix it. See [removing background noise](@guide:denoise-audio) and [normalizing loudness](@guide:audio-loudness). For framing, see [horizontal to vertical video](@guide:vertical-video), and for captions, [making SRT subtitles](@guide:srt-subtitles). Our [free AI video tools](@guide:free-ai-video-tools) guide, [AI for YouTube creators](@guide:ai-for-youtube-creators) and [free workflow checklist](@res:free-workflow) cover the rest of the pipeline.

## Go deeper

**Why grain is expensive.** A video encoder saves space by reusing what is similar between and within frames. Random grain differs on every frame, so there is little to reuse. Denoising before encoding makes smaller files but changes the picture, and that is a creative decision.

**Comparing fairly.** Run SSIM only on files with the same resolution and frame alignment. If you scaled the output down, scale it back up before comparing, and say that you did.

**Newer codecs.** Your FFmpeg may include H.265 or AV1 encoders. Their CRF numbers are not interchangeable with H.264 numbers, and you should confirm playback on the target devices. We did not test them here.

**Limits of the test.** Four seconds, synthetic content, one preset and one machine. We did no formal viewing test.

## Frequently asked questions

### Can a video be compressed with no loss at all?

Rarely with a useful saving. Stream copy loses nothing but barely changes size. Lossy re-encoding saves space and loses something.

### Which CRF should I use?

The highest number that still looks the same to you on your own sample. Footage differs too much for one answer.

### Why did my file get bigger?

The source was probably already more compressed than your setting asks for. Keep the source, or try a higher CRF.

### Does `-c:a copy` affect quality?

No. The audio packets are passed through unchanged.

### Is a free online compressor fine?

It may be, but you upload your file to someone else. Read their privacy terms first. FFmpeg works on your own computer.
