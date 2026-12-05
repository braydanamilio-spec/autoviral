# Publishing videos without human review (owner choice 2026-12-04). OFF until the owner turns it on

Code: `scripts/auto_gate.py`. Config: `config/auto_publish.json` (only the owner edits it).

## An item skips review only if ALL are proven (otherwise it waits, reason in the publish-approved run summary)
- long video, voiced by `voice-approved`, script unchanged since;
- language listed in `heard_languages` (add one only after listening to its voice);
- QC PRE clean pass now; QC POST >= 92, 0 critical, complete, and on the rendered file: technical, loudness, silence, voice (ASR), karaoke sync, layout, frames, thumbnail >= 90 % and visual >= 85 % of their points;
- every source https and verified within 90 days; disclosure text present (uploads always send the synthetic media flag);
- no uploaded video with the same title or the same slug + language;
- no `hold` on the item, no fix request or rejection in /admin. If /admin decisions cannot be read, nothing happens.

Limits, spacing and published-post reconciliation are unchanged. `config/upload.json` / `publish_schedule.json` switches are still required to really send.

Owner bar 2026-12-04: PRE and POST above 90/100; the gate keeps the stricter 92. Hard fails regardless of score include unsourced figures, mixed languages, missing audio and stray glyphs.

**The score is not a quality verdict:** QC PRE counts structure (scripts score 97-99.9 even with weak points) and cannot judge whether the hook grips, the ending feels complete or a picture matches the content; a clipped terminal panel passed both the score and the layout check.

**What the checks cannot prove:** that a claim is true (only that a recent source is recorded), pronunciation or how pleasant the voice is, or whether the picture is good to a human.

A video that passed only the automatic gate is described as "AI-generated narration" without "reviewed by a person".

Facebook: the direct Graph API path (`config/upload.json` facebook switch) accepts the automatic gate too. Through GrabCast: `config/publish_schedule.json` `grabcast.facebook` (default false) plus `GRABCAST_ACC_FB_<LANG>`; the Pages must first be connected in GrabCast. The response shape is not verified.

## Not covered
Shorts. The GrabCast workflow reads approval through the same gate.

**Conflict to decide:** the project CLAUDE.md still says a human reviews before anything goes public. It was not edited; the owner decides whether to change it before turning this on.

## Turning it on
1. Private test: upload one voiced video as private, check it in Studio (sound, captions, thumbnail, disclosure), delete or keep private.
2. Set `private_test_ok` (date + video id), `owner_ok`, `heard_languages`, `enabled: true`.

## Emergency stop
Set `"stop": true` on main (GitHub web editor is enough). Every later upload and Facebook post by `publish-approved` and the GrabCast calendar is refused, approved ones too (hand-run publish scripts and other workflows are not covered: do not run them). A run already in progress: cancel it in Actions.
Stop does NOT unschedule what was already sent.

## Taking a video down
1. YouTube Studio: set the video to Private (this also cancels a scheduled publish); delete only if needed. Facebook: remove the post on the Page. GrabCast: cancel the scheduled post in its dashboard.
2. In `pipeline/data/review/videos.json` add `"hold": "<reason>"` to the item. Keep its `upload` entry so it is never uploaded again.
