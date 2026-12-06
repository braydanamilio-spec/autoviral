---
id: youtube-subtitles-fix
title: Subtitles Not Showing on YouTube: Fixes That Make Sense
seo_title: Subtitles Not Showing on YouTube? How to Fix It
description: Subtitles not showing on YouTube? Check the CC button, language and default settings, or fix missing, unpublished captions on your own videos.
order: 245
category: workflows
tags: YouTube|subtitles|captions
tagkeys: youtube|subtitles|captions
flow: Find CC button>Pick language>Test another video>Check Studio>Publish
glance: No CC button=usually no captions on that video|Viewer fix=language and settings|Uploader fix=Subtitles page in Studio
anchors: subtitles not showing on YouTube|YouTube captions not working|YouTube CC button missing|automatic captions not appearing
sources: YouTube Help: use automatic captioning|https://support.google.com/youtube/answer/6373554;;YouTube Help: manage caption settings|https://support.google.com/youtube/answer/100078;;YouTube Help: captions on TV and game consoles|https://support.google.com/youtube/answer/15921047;;YouTube Help: add subtitles and captions|https://support.google.com/youtube/answer/2734796;;YouTube Help: edit or remove captions|https://support.google.com/youtube/answer/2734705;;YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698
related: srt-subtitles, ai-for-youtube-creators, schedule-scripts, transcribe-audio, denoise-audio
level: Beginner
value: A split diagnosis for viewers and uploaders that starts from what the CC button does, with separate checks for phone, computer, TV and YouTube Studio.
format: decision-tree
opening: answer-first
date: 2027-03-12
publish_at: 2027-03-12T14:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

If you see **subtitles not showing on YouTube**, first look for the CC (closed captions) button in the player. If it is there, switch it on and choose a language. If it is missing, that video usually has no captions available, and no viewer setting will create them. If the video is yours, open the Subtitles page in YouTube Studio and check whether a track exists and is published.

## Which problem do you have?

| What you see | Most likely meaning | Go to |
| --- | --- | --- |
| No CC button or captions icon | No captions are available | "No button at all" |
| Button there, nothing appears | Off, wrong language, or a playback fault | Viewer fixes |
| Captions on one device only | Settings differ per device or app | Viewer fixes |
| Your upload has no automatic captions | Not ready, or not generated | Uploader fixes |
| Captions exist but are wrong or late | Text or timing error | Uploader fixes |

## No button at all

YouTube's [caption settings help](https://support.google.com/youtube/answer/100078) says the button appears when captions are available. Its [TV and game console page](https://support.google.com/youtube/answer/15921047) adds that the uploader may not have provided captions and YouTube may not have made them automatically.

Try one other video that you know has captions. If the button appears there, your player is fine and the first video is the issue. You can ask the uploader to add subtitles. Waiting may help only for a very new upload.

## Viewer fixes on a computer

1. Click the CC button. Click it again to turn captions off and on.
2. Open the player settings, choose the subtitles menu and pick a language track.
3. Check the caption style options. A tiny font, transparent text or colour that matches the picture can make captions look absent. Use the reset option.
4. Reload the page.
5. Try a private window, which often runs without extensions. If captions appear there, disable extensions one at a time.
6. Try another browser or update the current one.

Steps 4 to 6 are general troubleshooting, not an official YouTube fix.

## Viewer fixes on a phone or tablet

On Android, YouTube's help says to tap the player to show the controls and then tap the captions icon. To pick a language, open the player settings, then Captions. If your language is not listed, tap **Auto-translate** and choose it there.

To keep captions on, tap your profile picture, open Settings, then Captions, and turn on **Show captions**. The same help page describes a **Show when muted** switch, which explains why captions may appear only while the sound is off. The "Size and style" entry opens your device's own caption settings, so check those too.

iPhone and iPad menus can differ from Android. Select your device on the help page. If the app misbehaves, update it, restart the device and test again.

## Viewer fixes on a TV or console

Pause the video, open the captions menu with the captions icon, and pick a language. Then check **Caption style**. If the icon is visible but cannot be selected, YouTube says the video does not offer captions.

TV apps and consoles vary. If a video shows captions on your phone but not on the TV, update the TV app and check again.

## Uploader fixes: automatic captions are missing

[YouTube's automatic captioning page](https://support.google.com/youtube/answer/6373554) says captions may not be ready right after upload. It also lists reasons they may not appear:

- The language is not supported.
- The video is very long.
- The sound quality is poor or speech is not recognised.
- There is a long silence at the start.
- Several people talk over each other, or several languages are spoken at once.

Live streams have their own limits. The same page says live automatic captions are English only, are switched on per stream and need normal latency.

What you can do: wait for processing first. Then check that the video language is set correctly in the video details. If the audio is the problem, clean it before your next upload with our guides to [removing background noise](@guide:denoise-audio) and [setting loudness](@guide:audio-loudness). Or stop depending on automatic captions and add your own.

## Uploader fixes: add your own track

According to [the help page for adding subtitles](https://support.google.com/youtube/answer/2734796):

1. In YouTube Studio, open **Subtitles** and choose the video.
2. Add the language spoken or the language you are providing.
3. Under subtitles, choose **Add** and a method: upload a file, auto-sync a transcript, or type manually.
4. Publish the track.

Choose "with timing" only if your file has timestamps. Auto-sync needs a transcript in the same language as the speech, and YouTube advises against it for videos over an hour or with poor audio.

For file uploads, [supported formats](https://support.google.com/youtube/answer/2734698) include SubRip (.srt), which must be plain UTF-8 and without style markup. If accented letters turn into odd symbols, check the encoding. We do not repeat file building here: see [how to make SRT subtitles](@guide:srt-subtitles). To get a first transcript, see [transcribing audio for free](@guide:transcribe-audio).

## Uploader fixes: captions are wrong or late

[The editing help page](https://support.google.com/youtube/answer/2734705) describes opening **Subtitles**, picking the video and editing the language track. For automatic captions, choose **Duplicate and edit**, then continue. This overwrites the existing draft, so be sure you do not need it. Change text or timestamps, then select **Publish**. Edits that are not published are the first thing to check when viewers still see the old version.

Automatic captions also replace some potentially inappropriate words with a blank marker by default. YouTube's automatic captioning page describes the channel setting that controls this.

If words go missing or timing drifts across the whole video, the file may belong to an earlier cut. Rebuild it from the final video.

## Go deeper: isolate the fault

Change one thing at a time and write down the result. Use two videos and two devices:

| Test | Result | Conclusion |
| --- | --- | --- |
| Same video, second device | Works there | Problem is on the first device or app |
| Same video, second device | Fails there too | Problem is likely the video's track |
| Second video, first device | Works | The player can show captions |
| Second video, first device | Fails | Check settings, app and browser |
| Signed out or private window | Works | Suspect an account setting or extension |

If many videos fail on several devices, look for a known issue in the YouTube Help Community and report it through the app's feedback option. Community posts are user reports, so do not treat a suggested workaround as confirmed.

## What to tell a viewer or an uploader

Viewers should send the video link, device, app or browser, and whether the CC button appears. Uploaders should reply with the languages published. This saves several rounds of guessing.

Creators who want captions in their routine can read [AI for YouTube creators](@guide:ai-for-youtube-creators) and keep our [free AI workflow checklist](@res:free-workflow) beside the upload steps. If you use an AI tool to correct captions, check names and numbers yourself, because of the risk of [made-up text](@guide:hallucination).

## Key takeaways

- The CC button tells you whether captions are available.
- Check language, style and the default setting before reinstalling anything.
- Automatic captions can be delayed or never appear.
- Uploaders should publish a reviewed track.

## FAQ

### Why is the CC button missing on a YouTube video?

Usually because no captions are available for that video. The uploader did not add any and YouTube did not generate them automatically.

### How long do automatic captions take?

YouTube does not give a fixed time on the page we checked. It depends on how complex the audio is, and captions may not be ready right after upload.

### Can I get subtitles in my own language?

Sometimes. On Android, YouTube's help describes an Auto-translate option when your language is not listed. Machine translation can be wrong, so be careful with important details.

### Why do captions show only when the sound is muted?

On mobile there is a setting called Show when muted. Check the Captions settings and turn captions on fully if you want them with sound.
