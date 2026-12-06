# LONGFORM — 16:9 explainers (5–8 min) + daily cadence

Files: `render/tts.py` (voice), `render/render_long.py` (renderer), `render/long/<slug>.<lang>.json` (scripts), `.github/workflows/render-long.yml` (Actions). `render/render.py` (Shorts) is untouched.

## Cadence → production
Per channel per day: 1 long + 1 Short = 10 videos/day across 5 channels (YouTube API: max 5 uploads/day in our quota guard → 5 channels × 2 videos needs a quota increase request, or stagger: long today, Shorts tomorrow on alternate channels, until approved).
- **1 script topic = 1 long + 1 Short** (the Short is a 45–60 s cut of one chapter, e.g. the "hook + tip 1"), so Opus writes one master outline per topic and the 5 languages are adaptations (not word-for-word translation).
- Weekly: 7 long scripts × 5 langs = 35 long JSONs + 35 Short JSONs. Write in batches (a week per session) and render in batches on Actions (workflow input `langs`, one parallel job per language).
- Hard limits: each job ≤ 30 min; free public-repo minutes are fine. Estimated 6-min render ≈ 6–10 min on a runner (only the first 1.6 s of each scene is animated, the rest are cached frames).

## Voice budget
| Item | Chars |
|---|---|
| 6-min long (≈ 930 words EN) | ≈ 5,300 |
| 1 Short (≈ 60 s) | ≈ 900 |
| 10 videos/day | ≈ 60k chars/day ⇒ impossible on ElevenLabs free (10k/month) |
Therefore **default `tts: "edge"` (edge-tts, free, no quota)** for everything; ElevenLabs only for premium cases (e.g. a flagship Short): set `"tts": "elevenlabs"` in the script JSON. `tts.py` keeps ONE global counter `out/el-budget/<YYYY-MM>.json` (Actions cache key `el-budget-<month>`, jobs run one at a time; fail-closed if unreadable) and falls back to edge when `EL_MONTHLY_BUDGET` (default 9000 chars) would be exceeded. Cache is per text hash, so re-renders cost 0. NOTE: render.py's `eleven()` bypasses this counter (QA: route Shorts through `tts.synth`, or call `tts.el_used()/_el_add()` around it) → keep Shorts on ElevenLabs under ~1k chars/month or move them to `tts.synth` too (see hook request).
edge-tts voices (override with env `EDGE_VOICE_<LANG>` or script `"voice"`): en `en-US-AndrewNeural`, pt-BR `pt-BR-AntonioNeural`, de `de-DE-ConradNeural`, fr `fr-FR-HenriNeural`, vi `vi-VN-NamMinhNeural`. **Not verifiable in the sandbox** (pip unavailable, Edge service not reachable here): first Actions run must be listened to by the owner; if a voice name is rejected, run `edge-tts --list-voices` on the runner. Caveats: edge-tts uses an unofficial Microsoft endpoint (no SLA, could change); fallback plan = Piper (`pip install piper-tts`, local ONNX voices vi/pt_BR/de/fr/en, CPU-fine) → add a `_piper()` provider in `tts.py` if edge breaks. Disclose AI voice as in CLAUDE.md.

## Script JSON
```json
{"lang":"en","tts":"edge","voice":null,"series":"AI STEP BY STEP","ep":"LONG 1","title":"...",
 "thumb":{"line1":"AI FORGETS","line2":"HERE'S WHY","badge":"?","tag":"CONTEXT WINDOWS"},
 "chapters":[{"title":"Intro","intro":true,"scenes":[...]}, {"title":"...","scenes":[...]}]}
```
Each scene: `{"v":<template>,"say":"<voice text>", ...fields}`. `intro:true` chapters get no chapter card/HUD title. Every non-intro chapter gets an auto 2.4 s chapter card; the progress bar (bottom) has a tick per chapter; subtitles are burned in (≤2 lines, split per sentence, timed by characters) and also written as `.srt`.
Templates (all take optional `title`): `title{lines[2],tag}`, `stat{value,label}`, `flow{nodes[2-5],caption}`, `points{items[≤5]}`, `compare{left{title,items},right{title,items},bad_left}`, `meter{label,pct,color,caption}`, `quote{text,tag}`.
Grid 1920×1080: margin 90, HUD y<110, content y130–880, subtitle zone y900–1040 (reserved), progress bar y1072+. `python3 render/render_long.py --check render/long/*.json` fails on any overlap / out-of-zone / overflow (needs only Pillow). Target ≈ 28–45 scenes, 150 wpm.

## Commands
```
python3 render/render_long.py --check render/long/*.json
python3 render/render_long.py --still render/long/context-windows.en.json out/preview-long 0,4,10
python3 render/render_long.py --thumb render/long/context-windows.en.json out/thumb.png
gh workflow run render-long.yml -f slug=context-windows -f langs="en"     # artifacts: mp4 + srt + thumb.png
```
Output per video: `<slug>.<lang>.mp4` (H.264 veryfast CRF23, AAC), `.srt` (upload as captions), `.thumb.png` (1280×720, upload with `thumbnails.set`).

## Sample
`render/long/context-windows.en.json` — "How AI context windows really work": 6 chapters, 28 scenes + 5 chapter cards, 5.3k chars ≈ 5.8–6 min. `--check` = 0 collisions; stills in `out/preview-long/`. Not rendered end-to-end with real voice yet (only a 41 s mock run with a sine-wave stand-in for TTS to test the pipeline).

## Request for render.py (not done, file not mine)
Optional: make `render.get_audio()` call `tts.synth(sc["say"], S["lang"], S.get("tts","elevenlabs"), "out/audio-long")` so Shorts can also use the free voice / budget guard (`"tts":"edge"` in Short JSON), and read `W/H` from env if Shorts ever need 16:9. Also uploader: `yt_upload.py` needs a `--thumb` and `--srt` option for long videos.


## Request from render/ (graphics+voice): shared tempo
`render/render.py` now reads `render/voice.json` (tempo per format: 9:16 = 1.22, 16:9 = 1.15, per-language override) and applies ffmpeg `atempo` to the cached eleven_v3 audio at render time (`voice_tempo(lang, fmt)` + get_audio). Please use the same helper/config in render_long.py / tts.py: keep the original mp3 in the cache, apply `-af atempo=<voice_tempo(lang,"16:9")>` only when making the track, and time scenes/subtitles from the tempo'd duration. Cache stamping: `NNN.txt` = sha1(tag + say)[:12]; if it differs the mp3 is regenerated (old one renamed `.stale.mp3`).

## Voices v2 (owner-approved table; opt-in via `"tts": "auto"`, default stays `"edge"`)
| lang | free chain (tts "auto", `voice.json "providers"` overrides) | notes |
|---|---|---|
| vi | **VieNeu v3 Turbo** (voice **Hải Đăng** (owner's pick; env `VIENEU_VOICE`), `infer(text=<chunk ≤256 chars>, voice=..., temperature=0.7)`, plain text, no respelling, `[cười]`-style cues always stripped (they drop words), chunks joined with 0.35 s) → piper vais1000 → edge | pip `vieneu` |
| en | **Kokoro am_puck** → Qwen3-TTS 0.6B (Ryan) → piper → edge | |
| pt-BR | **qwen3clone** (Qwen3-TTS 0.6B-Base cloned from the fixed AI-designed ref clip `assets/voice-refs/design2_pt_ref.wav`; per sentence, seed 1234+i, model+prompt loaded once) → piper faber → edge | RTF ≈ 4.5 |
| fr | **qwen3clone** (`design2_fr_ref.wav`) → piper siwis → edge | same recipe |
| de | **qwen3clone** (`design2_de_ref.wav`) → piper thorsten-high → edge | same recipe |
| hero videos | `"tts_tier":"hero"` (or `"tts":"elevenlabs"`): ElevenLabs Adam within the monthly budget, then the free chain | counter shared with render.py |
`TTS_ORDER` env (comma groups `elevenlabs,local,edge`): volume default `local,edge`, hero default `elevenlabs,local,edge`. A provider that errors, is not installed, or returns silent/too-short audio (volumedetect) falls through to the next; if all fail `synth` returns None and `render_long.py` exits non-zero (no silent videos).
- **Cache**: raw audio per sentence+provider+voice (`out/audio-long/<provider>/`), post-processed copy in `final/`. Post-processing for every provider: ffmpeg `atempo` from `voice.json` (9:16 = 1.22, 16:9 = 1.15, `lang_override`) + `loudnorm I=-16 TP=-1.5 LRA=11`. Changing tempo never re-voices. `synth(..., fmt=None)` returns raw audio (render.py applies its own tempo; not doubled).
- **Summary**: `render_long.py` prints/appends to the Actions step summary: providers used (sentences), ElevenLabs chars this job and month total.
- **Pipeline (render-long.yml)**: `plan` → `tts` (one job per slug×lang×shard, max 20 parallel, voice only, 90 min) → `render` (one job per slug×lang: cached audio → frames → mp4; `TTS_CACHE_ONLY=1` so missing audio fails loudly). Several videos at once: `-f slug="a b c"`. Hero scripts skip `tts` jobs and synthesise inside `render` (jobs then run one at a time, shared ElevenLabs budget). Sentence-level audio cache (hash of text+voice+params) via actions/cache + artifacts; model weights cached; `-f words=true` adds faster-whisper word timestamps (`<slug>.<lang>.words.json` next to the mp4). Per-step timings go to the step summary.
- **Slow models**: `gh workflow run render-long.yml -f slug=X -f langs="de" -f shards=4` → 4 parallel TTS-only jobs (`render_long.py --audio-only --shard i/4`), then the render job merges their audio artifacts. Shards never use ElevenLabs. HuggingFace + `piper_models` are cached with actions/cache. Estimated Qwen3: 6-min video ≈ 38 min of CPU → 4 shards ≈ 10 min each.
- **Karaoke without ElevenLabs alignment**: `tts.word_times(audio, lang, text)` (faster-whisper `word_timestamps` + difflib to the script, gaps interpolated; same method as voice_lab `whisper_times`, 43/43 vi, 42/42 en) — `pip install faster-whisper` needed; CLI `python3 render/tts.py --words audio.mp3 vi "script text"`. render.py would call it when no `.align.json` exists (not wired; render.py is not mine).
- **Voice sample**: workflow `tts-sample.yml` (inputs `lang` all|vi|en|pt-BR|fr|de, optional `text`, `fmt`) → artifact `tts-sample` with one mp3 per language using only the approved primary provider (strict: no fallback, never ElevenLabs). Local equivalent: `python3 render/tts.py --sample vi --out out/s --fmt 9:16`.
- Not verified here (no pip/models in sandbox): kokoro/piper/qwen3/vieneu runners are written from lab.py's working calls; tested only with fake providers (fall-through, silent rejection, cache, tempo/loudnorm, shard).
- **Final voice rules (owner, 2026-12-02)**: Kokoro (en am_puck, pt-BR pm_alex, fr ff_siwis) at speed 1.0, never per-sentence speed; each sentence is synthesised separately, `silenceremove` -45 dB at both ends (keeps 0.05 s), then deliberate pauses: 0.25 s between sentences, 0.45 s after `?` `:` `...` `…`, 0.6 s between paragraphs (newline in `say`); then atempo + loudnorm. Write scripts with real punctuation (`...` hesitation, `—` aside, `!` stress, `?`). Trim/gap helpers verified locally with ffmpeg only (models not available in the sandbox).
- **Banned voice**: VieNeu "Thiện Minh" is rejected by the owner — never used anywhere (not as a fallback); `tts.BANNED_VOICES` enforces it. vi voice = Hải Đăng.
- **Qwen3 clone refs (owner, 2026-12-02)**: ref clips are AI-designed (VoiceDesign, seed 1234; never a real person) and live in `assets/voice-refs/` (to be added by the orchestrator; a missing clip raises and the chain falls to piper — fail loud in `tts-sample`/render). Ref transcripts = `tts.D2_REF`. Kokoro rules above now apply to en only. Changing a ref = changing the channel voice.

## Lưu Google Drive (job `store-drive`) — dùng chung kho Drive của Lexkite
Chủ chốt dùng chung kho Drive Lexkite (project GCP `lexkite-app`, OAuth client + các tài khoản Drive đã nối ở `lexkite.com/admin.html#drive`, scope `drive.file`): AutoViral **không có client/token Drive riêng**. Sau `render` (không chạy với `draft=true`), `scripts/drive_upload.py` gọi `https://lexkite.com/api/drive` bằng HMAC (`LEXKITE_DRIVE_CLI_KEY`, đúng cách CI Lexkite đang dùng: `upload_session` → PUT byte vào phiên resumable của Google → `complete`) và đưa mp4 + srt + thumb.png vào `Lexkite Library/AutoViral/<lang>/<slug>/` (1 bản sao, cls `render`; máy chủ tự chọn Drive còn chỗ, cùng sha256 thì không tải lại). Thiếu secret → bỏ qua êm, ghi rõ trong summary. Cài một lần: `zsh scripts/drive-setup.sh` (chép khoá CLI Lexkite vào secret GitHub, không in). Tên file mới ≠ sha cũ sẽ thành bản mới: dọn bản nháp/cũ bằng Quản trị Lexkite → Kho Drive → Duyệt file / Dọn dẹp.

## Voice licences (2026-12-06, supersedes the fallback column above)
- Removed from fallbacks: piper en_US-ryan-high (data CC BY-NC-SA 4.0), de_DE-thorsten-high (finetuned from lessac, research licence), vi vais1000 and fr siwis (CC BY 4.0, no automatic credit yet). Remaining chains: vi VieNeu; en Kokoro -> Qwen3; pt-BR Qwen3 clone -> piper faber (CC0); fr/de Qwen3 clone. A failed voice now fails the job.
- edge-tts is never a default (render, listen-audio); only when named explicitly (render.py --fallback-free, engine=edge).
- Listen audio: es id hi ja it ko ru tr ar local voices are not owner-approved; th has none. Already published edge audio is unchanged.
