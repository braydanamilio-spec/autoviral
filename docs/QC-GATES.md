# QC GATES — score >= 92/100 before AND after rendering (owner rule 2026-12-02)

Publish is allowed only if **PRE >= 92 and POST >= 92 and no critical fail** (and the POST run is complete). Otherwise state = `qc_failed` + fix list. Free, CPU only, no secrets, runs in GitHub Actions.

| gate | tool | input | blocks |
|---|---|---|---|
| PRE | `python3 scripts/qc_pre.py render/long/<slug>.<lang>.json [--judge judge.json] [--json out.json]` | script/scene JSON (long or short) | `draft_silent` (needs PRE >= 92) and the whole `render-long` run (job `plan`, input `qc=enforce`, default) |
| POST | `python3 scripts/qc_post.py out/long/<slug>.<lang>.mp4 --script render/long/<slug>.<lang>.json` | final mp4 + srt + thumb.png (+ script for ASR/CER) | `final_review` (needs POST >= 92) and job `store-drive` (job `qc-post` runs before it) |

Exit code 0 = pass, 1 = `qc_failed`. Both write a JSON (`--json`) and a GitHub step summary with the fix list. `qc=report` input = print only (debug), never for publishing. Review queue (`docs/TEMPLATES.md`): `draft_silent` needs PRE >= 92; `final_review` needs POST >= 92.

## PRE rubric (100) — mapping of CONTENT-STANDARD /14
| key | pts | CONTENT-STANDARD item | deterministic checks (code) | LLM judge (`prompts/qc-judge.md`) |
|---|---|---|---|---|
| new_value | 13 | 1 New value / 5 Actionable | `value_types` >= 2 declared and visible in scene templates (compare/meter/stat/code/pitfall words); own evidence | is it really new, not a rewrite |
| depth | 10 | 2 Depth layers | plain intro first; marked expert layer (chapter "Go deeper"/`layer:"expert"`) after the first 35% | does a veteran learn something |
| sources | 14 | 3 Verifiable | `sources[]` >= 3 with https + `verified` date, >= 2 primary hosts, every number-bearing scene has `src` | claims actually match the sources |
| hook | 10 | story hook | first sentence <= ~1.5x the words of 3 s, hook device (question/number/contradiction), first scene has real text and shows what the hook says (>=2 shared content words), no greeting | does it create tension |
| structure | 9 | formats §2 | duration 5-8 min (long), 28-45 scenes, 4-8 chapters, no scene > 24 s or < 2.5 s, ends with recap + action | pacing, payoff |
| variety | 8 | Variety rule | `format` in `pipeline/gates.py FORMATS`, not in last 3; scene-template sequence not >85% equal to >= 2 of last 10 scripts; opening not repeated; no template x3 in a row (reuses gates.py constants) | rhythm differs |
| language | 7 | tone/locale | stopword ratio proves the locale (gates.py), vi diacritics, avg sentence <= 18 / max 32 words, final punctuation, no placeholder, no AI filler | native, natural |
| scene_purpose | 9 | Top-1 bar for video | no stock keys (`stock`, `bg_video`, `broll`, `pexels`...) = critical; every scene has on-screen content; known templates; visual diversity; stat numbers spoken | each visual adds something |
| compliance | 6 | 6 Honest, CLAUDE.md | AI disclosure (`disclosure` or spoken/meta), banned/financial phrases (critical), clickbait, series/ep/title/thumb | honest limits |
| spelling | 8 | owner: correct spelling & grammar | every on-screen string (title, series, chapter titles, all card fields) and every narration line (= subtitles). vi: each syllable must be well-formed (onset + rhyme, one tone, -c/-ch/-p/-t only with sắc/nặng); ASCII words not in `scripts/qc_data/vi_allow.txt` are soft fixes. All langs: letter'letter stray glyphs (except normal en/fr/pt elisions) = **critical**; doubled words, spacing, brackets = soft. Real-word errors (wrong but valid syllable, grammar) are the LLM judge's job: any judge spelling error is critical | |
| visual_facts | 6 | owner: text-only brands (assets/brand-logos/SOURCES.md), correct charts | third-party logo image files anywhere under `assets/` or `render/` (name contains a brand key; `shots/` screenshots excluded) = **critical**; a scene `logo`/`icon_brand` key = **critical**; product names must match `OFFICIAL_NAMES` exactly or in ALL CAPS (e.g. ChatGPT, GPT-4o, Claude Sonnet 4, Gemini 2.5 Pro, GitHub; lowercase is tolerated only for names that are also ordinary words) = **critical**; chart scenes (`bars`/`data`/`series` of {label,value}) need scene.src or per-value src (**critical**), axis `y_min`/`axis.min` must be 0 (**critical**), meter pct 0-100 | |

Optional script fields read by PRE: `format`, `value_types[]`, `sources[{url,verified,claim}]`, `disclosure`, scene `src`, scene `layer:"expert"`. They are metadata only: `render_long.py` ignores them.
**Critical fails** (block regardless of score): no verifiable sources, banned/partnership phrases, stock scenes, placeholder text, wrong language, no opening narration, greeting hook, duration < 3 or > 12 min, picture not matching narration (< 60% of scenes share a content word / number with what is said). Also scored: ending calls back the hook, on-screen content matches narration. These are word-overlap checks: they catch mismatches, they do not judge how compelling a hook or ending is.
**Judge step**: Opus/human fills the JSON in `prompts/qc-judge.md`; `--judge` takes the LOWER of code and judge per criterion and adds its fixes/criticals. Without a judge file the score is labelled "deterministic only" (the queue should then ask the reviewer).

## POST rubric (100)
| key | pts | checks |
|---|---|---|
| technical | 6 | 1920x1080 (1080x1920 with `--short`), fps 24-30, h264+aac, yuv420p, duration vs script estimate +-25%, within 270-520 s (long) |
| loudness | 10 | integrated -16 LUFS +-1.5 (loudnorm pass 1), true peak <= -1 dBTP, LRA <= 14; > 3 LU off = critical |
| silence | 6 | no silence (-42 dB) longer than 1.2 s |
| voice_asr | 16 | voice present >= 70% of runtime (5); faster-whisper CER vs script `say` text (13): full marks <= vi 10% / pt-BR 7% / en 6% / de,fr 8%, 0 at +15 pts; CER > 25% = critical. Listener: Whisper small, except hi = large-v3-turbo beam 5 (small misread correct Hindi: asr-probe 2026-12-05). Before comparing, both sides write thousands (50,000 = 50000) and split names (Chat GPT = ChatGPT) one way |
| sync | 8 | SRT cue start vs ASR word time (SequenceMatcher on tokens): median <= 0.25 s, p90 <= 0.6 s, >= 90% cues matched |
| layout | 4 | 40 sampled frames: no bright text in side gutters (<52 px), in the content/subtitle gap (y884-897) or below subtitles (y1046-1062), or between HUD rule and content; > 25% bad frames = critical |
| frames | 4 | no black >= 0.4 s (total > 2 s = critical); no frozen picture >= 14 s |
| brand | 6 | series label in HUD at t=1 s and last second, not black, progress bar complete at the end |
| visual | 28 | **per-scene frame analysis** (scene cuts via ffmpeg, one frame per scene at +3 s, 1080p-normalised): (10) no mostly-empty scene: text rows fill < 36% of their card AND < 45% of the 24x12 grid; full marks <= 5% sparse scenes, 0 at 30% (>30% = critical); (4) balance: bottom half of a tall card holds < 35% of the top half's ink, or left/right ink ratio < 0.3; (3) smallest text line >= 20 px; (1) text/background contrast; (3) no 3 consecutive scenes with the same 8x4 ink layout; (4) each chapter has a wow element (type >= 150 px or >= 4.5% saturated diagram/meter colour); (2) OCR (tesseract) of the HUD chapter title and subtitle band vs script/srt, CER <= 20% (catches stray marks / broken diacritics; skipped = incomplete when tesseract is missing) |
| thumbnail | 4 | thumb.png exists (missing = critical), 1280x720, WCAG-style contrast (95th vs 5th luminance percentile) >= 7, bright-text area 4-40%, < 2 MB |

**Incomplete runs never pass**: a check that cannot run (e.g. faster-whisper not installed, no script, no srt) is listed as `skipped`, earns 0 points and marks the result `incomplete`. The `words.json` produced by the TTS job is script-aligned, so it is NOT used as independent ASR (shown as a note only).

**Sound design (opt-in, `docs/SOUND-DESIGN.md`)**: when `<video>.sound.json` exists next to the mp4, POST adds audio-mix checks (music/voice ratio, ducking, SFX never over speech, clipping, TP <= -1.5) as a multiplier on the `loudness` criterion; voice-only videos are scored exactly as before.

**Why `visual` exists (2026-12-02)**: the first POST version scored two videos 98+ while a human saw near-empty cards and broken Vietnamese diacritics in the HUD; layout-only checks (safe area) cannot see emptiness. `visual` is 28 of 100, so a video with many empty cards cannot reach 92 even if audio is perfect. Thresholds are heuristics measured on the context-windows.vi A/B renders; recalibrate against human judgement per the log.

## Thresholds and how to calibrate
- Threshold 92 is the owner's bar and is not tuned per video. `--threshold` exists only for experiments.
- Calibrate **constants**, not the bar: after each batch, read `out/qc/post-*.json` (`measurements`) and compare with a human listen/watch. If the gate says fail but a human says fine (or vice versa), change one constant (CER_OK, silence limits, gutter px) in the code, add a regression case in `tests/check_qc.py`, and note the change + why in this file's log below. Never lower a limit just to get a particular video through.
- Known design tension: the auto **chapter card** (2.4 s) is silent, so every chapter start is a silence gap > 1.2 s. The spec says no gaps > 1.2 s, so the gate reports them as failures; the fix is in the renderer (voice a one-line chapter intro over the card, or shorten the card to <= 1.2 s) — owned by `longform`.
- Tests: `python3 -W ignore tests/check_qc.py` (CI job `qc`).

## Calibration log
- 2026-12-02 first run on `context-windows.vi` (run 46898573971): see HANDOFF for scores. Local run had no faster-whisper (CER/sync skipped -> incomplete); CI installs it.
- 2026-12-02 weights rebalanced (visual 28). context-windows.vi A/B: before 98.3/98.1, after the visual criterion both fail with 7-8 of ~26 scenes flagged empty (see HANDOFF). Font floor 20 px, sparse limit 36%/45% chosen from those frames, not from the pass mark.
- 2026-12-03 sound mixer v2 (run 46999731173: CER 10.6% with sound vs pass without): bed ducks -16 dB (was -10), so audio-mix ranges widened to match the design, not to pass a video: music/voice during speech 16-32 -> 16-36 dB, bed-in-pauses delta 8-26 -> 8-36 dB. CER gate unchanged.

### POST `pacing` (8 pts, added 2026-12-03, owner rule: something visibly changes every 2-3 s)
Content zone only (x 90-1830, y 90-880 at 1080p: HUD, subtitle band and progress bar ignored), 8 fps proxy at 96x44 grey.
A beat = >= 6% of pixels differ by > 24 grey levels from the last beat's frame (slow drifts add up, jitter does not). Hard cut = >= 40% changed frame-to-frame.
| check | pts | full marks | zero |
|---|---|---|---|
| longest still stretch | 3 | <= 3.5 s | 5 s (> 5 s is CRITICAL) |
| count of stretches > 3.5 s | 2 | 0 | 6 |
| beats per minute | 2 | 20-30 | <= 10 or >= 45 |
| back-to-back hard cuts < 1 s (jerky) | 1 | 0 | 5 |
Weights moved to fund it: technical 8->6, layout 6->4, frames 6->4, thumbnail 6->4.
Calibration (context-windows.vi A/B, local): A 3.0/8 (max still 10.6 s at t=71.4, 22.4 beats/min, 0 jerky), B 3.0/8 (10.4 s at t=70.9, 23.8/min). Max still is ~10.5 s at beat thresholds 1%, 2% and 6%, so the stills are real, not threshold artefacts.

### POST card-text OCR (in `visual`, 3 pts, added 2026-12-03)
24 evenly spaced frames, content zone x 90-1830 / y 90-880 at 2x, tesseract `--psm 11` in the video language. Each OCR word of >= 3 letters is compared with the script's own words: exact = ok, same letters with other diacritics = glyph error, letter'letter join of two script words = stray glyph. Words the script never uses are OCR noise and ignored. Stray glyph, or fidelity < 85% over >= 15 words = **critical**. Full marks at >= 95% fidelity. Not calibrated yet: needs tesseract (CI only); check the first CI run's `card_ocr` measurement against what the eye sees.

Pacing fix 2026-12-03 (run 47006729744 showed 57 beats/min yet 11 stills > 3.5 s): the beat bounding boxes were all inside the content zone (HUD, karaoke subtitles and progress bar are correctly masked), but one animated reveal moves pixels over several proxy frames and was counted 2-4 times. Beats/min now merges change points < 0.6 s apart (PACE_MERGE): 57 -> 33.7/min. The still-stretch measure was right and is unchanged (e.g. t=187.1-191.9 "VÍ DỤ: 40 LƯỢT CHAT" shows one box and only a slow zoom); this run: max still 4.9 s, 10 stretches > 3.5 s.

### QC tooling 2026-12-03: scenes, forced alignment, VMAF (report only, no score change)
- **Scenes** (`scripts/qc_scenes.py`): PySceneDetect 0.7.3 (BSD-3) `AdaptiveDetector` merged with the ffmpeg scene-score splitter (whose 0.6 s window sum still catches slow crossfades); falls back to ffmpeg alone when scenedetect is missing or `QC_SCENEDETECT=0` (A/B). qc_post adds `measurements.scenes` (beat gaps median/p90/share > 3.5 s, repeated scenes by dHash of the content zone, frozen scenes >= 3.5 s with no beat) and writes `cuts-<slug>.<lang>.json` next to `--json` (segment start/end/len/hash/beats) for the Shorts cutter. Tests: `tests/check_qc_scenes.py`.
- **Forced alignment** (`render/align_ctc.py`, opt-in `ALIGN=ctc`, owner of `tts.word_times` decides the switch): known script words aligned to the voice with a CTC Viterbi (numpy) on `anuragshas/wav2vec2-large-xlsr-53-vietnamese` (Apache-2.0; base xlsr-53 Apache-2.0; Common Voice CC0). Not used: nguyenvulebinh/*, khanhld/*, dragonSwing 270h, Meta MMS (all CC-BY-NC-4.0). Out-of-vocab words (digits, f/j/w/z) get interpolated times; per-word confidence flags likely mispronunciations. Eval: `scripts/eval_align.py` (error of word start vs voice onset after >= 150 ms pauses). Tests: `tests/check_align_ctc.py`.
- **VMAF** (`scripts/qc_vmaf.py`, warning only): libvmaf score of a platform-like x264 4 Mbps re-encode vs the final mp4 (no lossless master is kept), warn < 85.
- Numbers: workflow `qc-tools-eval` (manual; reads a render-long run's mp4 artifact) writes them to its step summary and artifact.
