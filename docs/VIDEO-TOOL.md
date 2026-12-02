# Free video-maker tool (hub site `/tools/video-maker/`) — 2026-12-02

Owner idea: "Muse is cheap/free now; build a free automatic video tool on the site to attract users."
Result: **client-side tool, $0, no servers, no keys.** Code: `site/tools/video-maker/` (index.html, i18n.js, engine.js, app.js) + optional `site/tools/ai-script-worker.js`.

## 1. What is "Muse"? (research, public pages, 2026-12-02)
| Candidate | Status | Verdict |
|---|---|---|
| **Meta "Muse" family** (Meta Superintelligence Labs): Muse Spark (LLM; free in Meta AI app/web with a Meta login), Muse Image, **Muse Video** (previewed 2026-07-07) | Muse Video: preview only, no public app, no waitlist, **no announced API** (third-party trackers: kingy.ai/news/muse-video-preview-meta-ai-native-audio, orcarouter.ai/blog/muse-video-release-date-api-leak, piclumen.com/blog/muse-ai-video-generator-review). Muse Image reportedly callable on Meta's Model API at ~$0.01/image (unverified, single source). Muse Spark = text/reasoning, does not generate video. | Not embeddable, no free API → cannot power a public tool. |
| **Third-party "Muse Video" sites** (musevideos.io, muse-video.co, musvideo.ai, muse-video.pro, museaivideo.net, muse-ai.pro …) | Unofficial resellers/trackers; "1 free video / signup credits, then paid credits". muse-video.pro states it is unaffiliated. Claims of free Muse Video access are likely what the owner saw. | Credit-gated, unofficial, possible scams/ToS issues. **Do not proxy, do not enter cards/passwords.** Optional: link only if they offer a real affiliate programme (owner must sign terms). |
| Muse (musescore, MuseHub etc.) | unrelated | – |
=> Nothing "Muse" can be embedded free for the public. Treat it as inspiration ("free short AI-style videos attract users"), not an integration. Re-check ai.meta.com when Muse Video ships.

## 2. Alternatives compared (for a public, $0 tool)
- Hosted gen-video APIs (Veo, Runway, Kling, Luma, Pika, Hailuo…): per-second cost, free tiers are per-account and ToS forbid resale/proxying to anonymous visitors → **owner would pay or be banned. Rejected.**
- Open video models (Wan, LTX, CogVideo, HunyuanVideo): need GPU; browser/GitHub-Actions CPU cannot do it in usable time, and public GPU Spaces are quota-limited. **Rejected for MVP.** (Possible later: owner-curated clips generated on his own quota, not per visitor.)
- **Client-side template renderer (chosen):** Canvas 2D scenes (same scene-JSON idea as `render/templates`) → `canvas.captureStream` + `MediaRecorder` (MP4 on Chrome 126+/Safari, WebM elsewhere) + optional WebAudio pad track; preview voice via browser `speechSynthesis`. Zero cost, works offline, privacy-friendly, original content.
- Upgrade path: WebCodecs + **Mediabunny** (MPL-2.0, successor of mp4-muxer; faster than real-time, true MP4 everywhere) and in-browser TTS (Kokoro/Piper WASM, ~80 MB model, download on demand). ffmpeg.wasm is 10–50× slower — avoid.

## 3. Architecture & limits
visitor browser only: topic → style (6 themes ported from `render/templates/themes.py`) → script lines (`Title | text`, `# 90% | label` = big number, line 1 = hook, CTA scene auto-appended) → live canvas preview (+ device voice) → real-time export → download / Web Share → watermark "Made with AI Step Guide · aistepguide.com" + final CTA scene.
Limits: ≤12 scenes, ≤220 chars/scene, ~35–70 s; export runs in real time; browser voices cannot be recorded (file = captions + optional soft music; user adds own voice). Scene types in MVP: hook, point, stat, cta (extend toward `render/templates` kinds: versus, steps, code…).
**AI script helper (optional, off by default):** button disabled until `CONFIG.aiEndpoint` in `app.js` is set. `site/tools/ai-script-worker.js` = Cloudflare Worker free plan: Origin check, Turnstile (site key already in `site/config.json`), per-IP 5/day, **global daily cap 200 (KV)**, then 429 → page keeps the offline "Draft script" helper. Key stays server-side (`GEMINI_API_KEY` secret, from the owner's existing free key; **do not create new GCP projects/keys**, projects were suspended). Because Gemini free tier has no billing attached, overrun = errors, never charges. Needs: KV namespace `RATE`, secrets, deploy (owner/Cloudflare session); add the Turnstile widget + `token` to the fetch body in app.js when enabling.

## 4. Legal / ToS
Original text by the user; our themes/code are ours. AI disclosure: tool-made videos contain no AI-generated media (only text templates + optional synthesized tone); if the AI helper is on, say "script drafted with AI" in the page. Device TTS voices are the OS's. Watermark must stay (brand + attribution); users own their text. Do not claim Meta/Muse affiliation or use Muse branding. Add to privacy policy: *"The video maker runs entirely in your browser. Your text, settings and videos are not uploaded to our servers. If you use the optional AI script helper, the topic you type is sent to our server and a third-party AI provider (Google Gemini) to generate a draft; we store only an anonymous daily counter."*

## 5. Integration request for the website session (do not edit from here)
1. `build.py`: copy `site/tools/video-maker/*` → `public/tools/video-maker/` (EN); localized: `/vi/tools/video-maker/` etc. = same files with `<html lang>` set (`app.js` reads `?lang=` or `html[lang]`; STR.pt/de/fr in `i18n.js` currently empty → falls back to EN until translated).
2. Wrap the page in the site shell (header/footer/CSS from `static/style.css`); the page's own `<style>` can be dropped; keep `<canvas id=cv>` + the ids used by app.js.
3. Nav: add **Tools** (`Công cụ`, `Ferramentas`, `Werkzeuge`, `Outils`) → `/tools/` (index listing this tool) ; sitemap + hreflang entries for the page; add a home-page card "Make your own AI explainer video – free".
4. CSP: only `'self'` scripts/styles, `media-src blob:`, `connect-src` + the Worker URL only after AI helper is enabled.
5. Privacy page: paragraph above. Per-language `<title>`/description.
6. Channel CTA: final scene currently says "Follow AI Step Guide"; map per-language channel handles into `engine/app` (`CONFIG`) once the site session confirms which `@handle` belongs to which language.

## 6. Roadmap
v1.1 pt/de/fr strings, more scene types (versus, steps, code, chat from kit), 16:9 polish, QR/handle end-card · v1.2 Mediabunny MP4 + faster-than-real-time export · v1.3 in-browser TTS (Piper/Kokoro WASM) mixed into export · v1.4 AI helper Worker live · v2 template gallery by niche (feeds SEO landing pages), "share to Shorts/Reels" instructions, anonymous usage counter via Cloudflare Analytics only.
Verification done: renderer drawn in the in-app browser (hook/point/stat/cta, neon + paper) — see look OK; end-to-end MediaRecorder export **not yet exercised** (sandbox could not serve the page; test in Chrome from the web.app preview before launch).
