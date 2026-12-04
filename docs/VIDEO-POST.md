# VIDEO → BLOG POST → LINK COMMENT (one SEO post per video)

Every final video gets one companion article on aistepguide.com in the channel's language (pt-BR→/pt/, en, de, fr, vi), and after
both are live, one comment under the video (YouTube + Facebook) plus a description line link back to the article.

## States (same review item as the video, `pipeline/data/review/videos.json` → `items[].post`)
```
render-long (QC POST >= 92) ──video-post.yml──> draft_post ──owner approves the VIDEO──> post_approved ──publish --send──> published
   (pipeline/data/posts/<slug>.<lang>/, not in site/)        (av.sh post approve)          (site/content + site/static/video, publish_at = video public time)
published + video public + post URL 200 ──av.sh describe/comment --send──> social links (logged in social.jsonl)
```
A post is never in `site/content/` before `publish`, so it cannot go public before the owner approved the video.
`--example` drafts (QC < 92) exist only for demos: they cannot be approved, published or commented.

## Files
| file | what |
|---|---|
| `scripts/video_to_post.py` | build / approve / publish / preview / status (stdlib; Pillow + ffmpeg only for stills) |
| `scripts/social_link.py` | comment / describe / log; dry-run unless `--send` + config gate |
| `site/video_block.py` | build-time: lazy youtube-nocookie facade, chapter list, stills, VideoObject (+Clip) JSON-LD, video thumbnail as OG image |
| `config/video_post.json` | link allowlist (official domains), social gate (`real_runs_enabled`, `owner_ok`), quota numbers |
| `.github/workflows/video-post.yml` | runs after every `render-long`; frame grabs happen there, not on the Mac |
| `pipeline/data/posts/<id>/` | `brief.json` (editor input), `article.md`, `video.json`, `media/*.webp|jpg`, `post.json` (state, links, notes), `social.jsonl` |

## What the article contains
Intro (hook from the video) → lazy video embed with chapter timestamps → one H2 per chapter ("Phần n: …") with the narration as prose,
compare scenes as tables, flow scenes as numbered steps, stat scenes as sourced callouts, 3–6 stills (WebP, alt text from what is really
on screen, including the HyperFrames overlay when the render used `hf=true`) → **Go deeper** (from `brief.json` `expert_md`: our own
calculations, decision table, limits) → numbers table (only numbers with a verified link, or our own tiktoken measurements) → how we
verified → further reading (internal guides) → key takeaways (shown as the box on top by build.py) → FAQ (FAQPage JSON-LD).
Front matter uses the site's scheduled-article format (`flow`, `glance`, `sources`, …) + `video: <url_slug>`; `id: video-<slug>` is the
same in every language, so hreflang appears automatically only when sibling posts exist.

**Links**: from script `sources[]`, scene `src`, brief `links[]`/`expert_md`, URLs shown in scenes. Each must answer HTTP 200 after
redirects on a host in `allow_domains`; anything else is dropped (and unlinked in the brief text). Never invent a URL.

**Brief** (`pipeline/data/posts/<slug>.<lang>/brief.json`, written by the scriptwriter/editor in the channel language, ideally with the
script): url_slug, title (≠ existing guide titles, pick a distinct query to avoid cannibalising), description ≤ 155, tags/tagkeys,
anchors, related guide ids, intro, `expert_md` (every number linked), takeaways, ≥ 3 FAQ, comment_hook. Without a brief the post is built
from the video alone and `post.json notes` say what the editor must add (expert layer, FAQ).

## Commands (`zsh scripts/av.sh …`)
| command | does |
|---|---|
| `post <runId>` | dispatch `video-post.yml` for a render-long run (Actions) |
| `post local <runId> [--example]` | same from `voice-samples/review/<runId>/` (3–6 frame grabs, light) |
| `post preview <slug.lang> [--yt ID]` | build the site in a temp `git archive HEAD` copy with the draft + run `seo_audit.py` (prints this post's FAIL lines) |
| `post approve <slug.lang> --owner-approved "<note>"` | after the owner approved the VIDEO in /admin (Firestore is not readable by the pipeline) |
| `post publish <slug.lang> --yt <id> [--fb <id>] [--publish-at ISO] --send` | write into site; then `av.sh push "post: …" <printed files>`; `site-deploy` publishes at `publish_at` |
| `describe <slug.lang\|videoId> [--send]` | add the post link to the YouTube (videos.update, 50 u) and Facebook descriptions |
| `comment <slug.lang\|videoId> [--send]` | one comment: value hook + URL with `utm_source=youtube\|facebook&utm_medium=comment&utm_campaign=<slug>` |

**Quota**: comment 50 + description update 50 + 2 status lists = 102 units per video, on the shared guard `out/yt-quota.json`;
refused when the project would keep < 1600 units (one upload) for the day.
**Owner actions**: (1) first real comment run only after the owner's OK in chat → set `social.real_runs_enabled=true`, `owner_ok`;
(2) pin the YouTube comment in Studio (no API; listed in `post.json owner_todo`).

## Embed rules (2026-12-04)
- Player, chapters, VideoObject, OG thumbnail and `/sitemap-video.xml` appear only when `video.json` has an 11-char `youtube_id` AND `upload_date` (UTC public time) <= build time; otherwise nothing is shown. A video that turns public after its article appears at the next `site-deploy`.
- Poster is self-hosted; YouTube (nocookie) loads only on click.
- Video uploaded for an EXISTING article: `python3 scripts/attach_video.py <lang>/<slug> --yt <id> --public-at 2026-12-10T21:00 --duration <sec> --poster <16:9 .webp/.jpg> --send`, then commit the printed files.
- Not built: a video list page (add once several videos are public).
- Test: `python3 tests/check_video_embed.py` (workflow `seo-gate`).

## Status 2026-12-03
- Example: `context-windows.vi` (run 47012391478, POST 87.1 → EXAMPLE draft, not publishable). Preview build: seo_audit FAIL=0 site-wide,
  0 lines for the post; VideoObject (7 clips), FAQPage, Article, Breadcrumb; 6 stills; 7/7 links verified.
- `website` merged the build hook + youtube-nocookie frame-src (57cfcab1): `publish` is unblocked. Optional later: move `video_block.CSS` into `static/style.css`.
- Not yet exercised on Actions: `video-post.yml` (next render-long). No vi render has passed QC 92 yet.
- `admin-ui`: queue items may now carry `post{state,url,words,links_ok,example}`; show it in the video review card.
