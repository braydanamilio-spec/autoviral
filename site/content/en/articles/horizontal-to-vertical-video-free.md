---
id: vertical-video
title: Turn a Horizontal Video into Vertical 9:16 for Free
seo_title: Horizontal to Vertical 9:16 Video, Free
description: Turn 16:9 video into 9:16 for Shorts, Reels or TikTok for free: choose crop, blurred background or bars, using your browser or FFmpeg.
order: 213
category: workflows
tags: vertical video|9:16|Shorts
tagkeys: vertical-video|shorts|video
flow: Pick the framing>Cut the clip>Reframe>Add captions>Watch it on a phone
glance: Cost=free|Common output=1080 x 1920|Trade-off=crop keeps about a third of the width
anchors: horizontal to vertical video|16:9 to 9:16|make Shorts from long video|ffmpeg crop 9:16
sources: YouTube Help: three-minute Shorts|https://support.google.com/youtube/answer/15424877;;YouTube Help: get started with Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: auction in-feed ad specifications|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels specifications)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg filters: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Beginner
value: A decision table for crop, blur or layout, tested FFmpeg commands, and a stdlib script that computes the crop window and how much picture you lose.
format: decision-tree
opening: generic-you-situation
date: 2027-02-05
publish_at: 2027-02-05T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

You have a good widescreen video and want it on a phone, upright. Free ways to do it: **crop** to a 9:16 window if the subject stays in one area, or **fit** the whole picture over a blurred background if the edges matter. [Vertical Clipper](/apps/vertical-clipper/) does both in your browser without uploading the file; FFmpeg does both from the command line. A common output size is 1080 x 1920.

## Choose the framing first

Turning the phone shape on its side is not a resize. Keeping the full height of a 16:9 frame and cutting it to 9:16 keeps only about 31.6% of the width. Decide what you can afford to lose.

| Your footage | Use | Why |
| --- | --- | --- |
| One person, fairly still | Crop | The face fills the screen |
| Speaker who moves between two spots | Crop, split into several clips | Each clip gets its own position |
| Screen recording, slides, chart | Fit with blurred background | Cutting would remove words |
| Two people far apart | Fit, or separate clips per speaker | One narrow window cannot hold both |
| Small text that must be read | Re-record or rebuild vertically | Shrunk text may be unreadable on a phone |

A quick decision path:

1. Pause at several moments. Draw (or imagine) a narrow window one third of the width.
2. Does everything that matters stay inside one window position? Crop.
3. Does it fit only if the window jumps at certain times? Split the video at those times.
4. Otherwise fit the whole picture, and use the empty space for a title or captions.

## What the platforms say

Checked on 2026-12-05, and platform pages change:

- **YouTube:** its [Shorts help page](https://support.google.com/youtube/answer/15424877) says videos uploaded after the stated dates with a **square or vertical** aspect ratio, up to **three minutes**, are categorized as Shorts. Another [help page](https://support.google.com/youtube/answer/10059070) gives a maximum Shorts resolution of 1080p.
- **TikTok ads:** the [in-feed auction ad specification](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) recommends vertical 9:16, at least 540 x 960 for non-Spark ads. This is an advertising spec, not a rule for ordinary posts.
- **Instagram Reels via the API:** the [publishing reference](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) recommends 9:16 to avoid cropping or blank space, with 23 to 60 FPS. Uploading in the app may follow other limits.

We do not publish "safe zone" pixel numbers. Buttons and captions cover parts of the screen differently across apps and formats, so preview on a real phone.

## Option 1: in the browser with Vertical Clipper

1. Open [Vertical Clipper](/apps/vertical-clipper/) and choose a video file from your device. Links to YouTube or social posts are not accepted.
2. Set **Start** and **End** for the clip. It begins with the first 30 seconds; you can have up to 20 clips.
3. Under **Framing** pick **Crop to fill** and move horizontal position, vertical position and zoom (up to 4 times), or pick **Fit with blurred background**.
4. Optionally attach an SRT or WebVTT file. Cue times count from the clip start, so use the offset if your file is timed to the full video.
5. Pick the output size, 720 x 1280 (default) or 1080 x 1920, and press **Export this clip** or **Export all clips**.
6. Download and watch each file.

Know before you start:

- export is **real time**: a one-minute clip takes about a minute, and the tab must stay visible;
- the crop position is fixed for each clip; it does not follow faces;
- the video is re-encoded, so some quality is lost;
- the result is MP4 or WebM depending on your browser; check that your destination accepts it;
- the dashed safe-area box is the tool's rough guide, not a platform specification, and is not exported.

## Option 2: with FFmpeg

These three commands ran on FFmpeg 8.1.2 with a 1920 x 1080 synthetic test video, and each produced a 1080 x 1920 file. The [filter documentation](https://ffmpeg.org/ffmpeg-filters.html) explains every filter used.

**Centre crop:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Whole picture with black bars:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Whole picture over a blurred copy:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

The picture must be re-encoded; `-c:a copy` keeps the [audio stream as it is](https://ffmpeg.org/ffmpeg.html). If your audio format cannot go into MP4, replace it with `-c:a aac`. Add `-ss 60 -t 30` before the output name to export 30 seconds from the one-minute mark.

## Compute the crop for an off-centre subject

If the speaker stands left of centre, give their position as a number from 0 (left edge) to 1 (right edge). This standard-library script calculates the window and prints the command. It does not need FFmpeg to run and does not open any video.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Save it as `vertical.py` and run `python3 vertical.py`. Our run printed:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Read the numbers as a quality warning. A crop from 720p is enlarged 2.67 times, from 1080p 1.78 times, while 4K is scaled down. Enlarging adds no detail. With fit, the whole picture occupies only 31.6% of the vertical frame, so its text becomes small.

## Pitfalls to check

- **Burned-in subtitles** in the source may be cut by a crop. Start from a clean master and add captions after reframing. See [how to make SRT subtitles](@guide:srt-subtitles).
- **Logos and lower thirds** at the edges disappear or get halved.
- **Fast movement** can leave the frame. Watch the entire clip, not only the thumbnail.
- **Sound** is not improved by reframing. Check it with [our loudness guide](@guide:audio-loudness).
- **Rights.** Only reuse footage and music you own or are allowed to use.

A good clip also needs a beginning that makes sense alone. For planning, read [AI for YouTube creators](@guide:ai-for-youtube-creators), [free AI video tools](@guide:free-ai-video-tools) and the [free AI workflow checklist](@res:free-workflow). Before publishing anything with synthetic voices or images, see how we handle [AI content disclosure](@page:ai).

## Go deeper

**Why even numbers.** The script rounds sizes and offsets down to even values, a safe choice for the common 4:2:0 pixel format. That makes the window 606 pixels rather than the exact 607.5, a very slight stretch when scaled to 1080 x 1920.

**Sample aspect ratio.** `setsar=1` marks pixels as square, so players do not stretch the result. In our crop test the probe reported a 9:16 display ratio.

**How the browser tool records.** It plays your file, draws each frame on a canvas and records that canvas with the audio using MediaRecorder, at 8 Mbps for 1080p and 5 Mbps for 720p as requested values. The browser decides the actual encoding.

**Moving subjects.** Neither method here tracks a face. Splitting into clips is the manual substitute. For continuous movement use a video editor with keyframes.

**Limits of our test.** We checked output dimensions on synthetic footage. We did not compare picture quality, test rotated phone files or HDR sources, or upload the results to any platform.

## Frequently asked questions

### Is 1:1 square enough for Shorts?

YouTube's page counts square or vertical videos up to three minutes. Square does not fill a tall phone screen.

### Should I export 720 x 1280 or 1080 x 1920?

Use 1080 x 1920 when your source has enough detail and your device can record it smoothly; otherwise try 720 x 1280.

### Is my video uploaded by Vertical Clipper?

No. It is read, played and recorded inside the browser tab.

### Can I rotate the video by 90 degrees instead?

That makes viewers see everything sideways. Rotate only if the footage was shot upright and stored sideways.

### Can I get captions without typing them?

[Subtitle Studio](/apps/subtitle-studio/) can create a draft from speech in your browser. Read it before burning it in.
