# AI Step Guide — brand guide (1 page)

Source of truth: `brand/logo/` (regenerate everything: `python3 brand/logo/build_logo.py && python3 brand/logo/build_sheet.py`; PIL + stdlib only). Overview image: `brand/logo/contact-sheet.png`.

## Concept
A **guidance path of three rising steps** (one stroke, round joins) ending under a **4-point spark** = "learn AI one step at a time, with a guide". Original geometry, no font dependency: the wordmark is hand-built stroke paths (`GL` glyph table in `build_logo.py`).

## Colours
| Role | Hex |
|---|---|
| Background (ink) | `#0a0e1a` |
| Grid / panel | `#141b30` / `#0f1626` |
| Primary — cyan | `#00f3ff` (steps, "AI" in wordmark) |
| Spark — yellow | `#facc15` |
| Success — green | `#4ade80` |
| Text on dark | `#f4f7fb`; muted `#8a97b8` |
| Light-bg steps / "AI" | `#007f95`; spark `#d99a00`; text `#0a0e1a` |
| Language accents (spark + chip) | PT `#22d3ee` · EN `#facc15` · DE `#4ade80` · FR `#fb923c` · VI `#c084fc` |

## Type
Logo = outlined stroke wordmark `AI STEP GUIDE` (never retype it). UI/headings: Helvetica Neue / system-ui bold; code & numbers: Menlo / ui-monospace. Taglines sentence case.

## Files (`brand/logo/`)
- `svg/` logo-{horizontal,stacked}-{dark,light}, logo-*-mono-{black,white}, mark-{dark,light,mono-black,mono-white,tile}; `png/` same at 1600 px (marks 800 px).
- `favicon/` favicon.svg (prefers-color-scheme aware), favicon.ico (16/32/48), favicon-16/32/48.png, apple-touch-icon.png (180), android-chrome-192x192/512x512.png, maskable-512x512.png, safari-pinned-tab.svg, mstile-150x150/310x310.png, site.webmanifest, browserconfig.xml, og-default.png (1200×630), twitter-card.png (1200×600).
- `channels/` avatar.{pt-BR,en,de,fr,vi}.{png,svg} (800×800, circle-safe) and watermark.*.{png,svg} (300×300 transparent, use at 150). Existing `brand/out/*` is untouched.

## Usage
- **Clear space** = 25 % of the mark height on all sides. **Min size**: full logo 120 px wide (digital) / 30 mm (print); mark-only 16 px (use `favicon-16.png`, which is optically tuned); stacked 80 px wide.
- Dark bg: use `*-dark`. White/light bg: `*-light`. One-colour contexts (stamps, embroidery, fax): `*-mono-*`. Photos: `mono-white` on dark areas.
- Channel avatars/watermarks: mark stays cyan; only spark, ring and chip take the language colour.
- **Do**: keep the mark's proportions, keep the spark above the top step, use the provided SVG/PNG files.
- **Don't**: stretch, rotate, outline or add glow/shadow to the mark; recolour steps (except mono); put the cyan mark on light backgrounds (use `light`); retype the wordmark in a font; crowd within clear space; place on busy images without a dark panel.

## Site integration snippet
Copy `brand/logo/favicon/*` (except og/twitter PNGs go to `/img/`) to the site root, then in `<head>`:
```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="/favicon-16.png" type="image/png" sizes="16x16">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="mask-icon" href="/safari-pinned-tab.svg" color="#00f3ff">
<link rel="manifest" href="/site.webmanifest">
<meta name="msapplication-config" content="/browserconfig.xml">
<meta name="theme-color" content="#0a0e1a">
<meta property="og:image" content="https://aistepguide.com/img/og-default.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://aistepguide.com/img/twitter-card.png">
```
Files required at site root: `favicon.ico favicon.svg favicon-16.png favicon-32.png favicon-48.png apple-touch-icon.png android-chrome-192x192.png android-chrome-512x512.png maskable-512x512.png mstile-150x150.png mstile-310x310.png safari-pinned-tab.svg site.webmanifest browserconfig.xml`; `og-default.png` + `twitter-card.png` in `/img/`. This replaces the current `manifest.webmanifest` and placeholder `favicon.svg` in `site/build.py`; JSON-LD `logo` should point to `https://aistepguide.com/android-chrome-512x512.png`.

## Channel kit v2 (YouTube + Facebook) — `brand/v2/<lang>/`
One accent (cyan `#00f3ff`; teal `#007f95` on the light alt), white spark, flat `#0a0e1a`, hairline grid. Regenerate: `python3 brand/logo/build_channels_v2.py` (preview with 48px avatar tests + safe boxes: `brand/v2/preview.png`).
| File | Size | Notes |
|---|---|---|
| `yt-avatar-800.png` / `-alt` | 800×800 | main: mark + language code on dark; alt: dark mark on cyan; circle-safe |
| `fb-avatar-1080.png` / `-alt` | 1080×1080 | same design |
| `yt-banner-2560x1440.png` / `-alt` | 2560×1440 | all content inside the central 1546×423; alt = light theme |
| `fb-cover-1640x624.png` / `-alt` | 1640×624 | content inside the central 1000×400 (mobile crop safe) |
Langs: pt-BR, en, de, fr, vi (names/taglines match `brand/channels.copy.json`). Text is rendered in Helvetica Neue Bold (PNG only; no SVG sources for banners). Old `brand/out/*` untouched; v2 not uploaded yet — awaits owner approval.

## Mark directions v3 (owner to choose) — `brand/v3/`
Comparison at 16/32/48/200 px (dark + light + lockup): `brand/v3/compare.png`; finalists with full kits: `brand/v3/finalists.png`. Accent = gradient "Guide Glow" `#00f3ff → #6d7dff` (dark bg) / `#00a3bd → #4a55e6` (light bg), white spark (ink spark on light). Source: `brand/logo/marks.py` (concepts), `build_compare.py`, `build_v3.py <c2|c3>`.
- **C1 Stair + spark** (v1): thin line, weakest at 16 px. **C4 Stepping stones**: generic, reads as dots. **C5 A-stair**: too busy at 16 px.
- **A / C2 Stair tile (recommended):** solid gradient tile, white 3-step path + spark. Best at 16/32 px (filled shape = high contrast), works as app icon/avatar; most distinctive colour.
- **B / C3 Stepped S:** squared "S" = Step, a single path with the spark at its start. Ownable monogram, clean at 16 px, more "typographic".
Each finalist kit: `brand/v3/<c2|c3>/favicon/` (svg with prefers-color-scheme, ico, png, apple-touch, android 192/512, maskable, pinned-tab, mstile, manifest, browserconfig, og, twitter), `logo/`, `channels/<lang>/` (yt/fb avatar, banner, cover + `-alt` light). After the owner picks, copy that folder's `favicon/*` to the site and upload channels; the v1/v2 kits stay as fallback.

## Chốt (FINAL) — hướng A "Stair tile", `brand/final/`
**Chọn A (C2, ô gradient + 3 bậc + tia sáng)** vì: (1) khối đặc, gradient cyan→tím nên đọc rõ nhất ở 16/32px và hợp avatar tròn/app icon; (2) hình riêng (bậc thang = "từng bước", tia sáng = hướng dẫn AI), nhớ được, không giống logo nổi tiếng; (3) không chứa chữ nên dùng nguyên cho 5 ngôn ngữ, chỉ đổi tên kênh/mã ngôn ngữ — một màu nhấn thống nhất cho web, avatar, banner. B (chữ S) giữ làm dự phòng ở `brand/v3/c3/`.
Palette: gradient `#00f3ff → #6d7dff` (nền sáng `#00a3bd → #4a55e6`), nền `#0a0e1a`, chữ `#f4f7fb`, muted `#8a97b8`.

Files:
- `final/favicon/` favicon.svg (prefers-color-scheme), favicon.ico (16/32/48), favicon-16/32/48.png, apple-touch-icon.png, android-chrome-192x192/512x512.png, maskable-512x512.png, safari-pinned-tab.svg, mstile-150/310, site.webmanifest, browserconfig.xml, og-default.png, twitter-card.png.
- `final/site/` = bản sẵn để chép vào gốc site (og/twitter trong `img/`).
- `final/logo/` logo ngang/dọc + mark, nền tối/sáng (SVG+PNG).
- `final/channels/<pt-BR|en|de|fr|vi>/`: `yt-avatar-800.png`, `fb-avatar-1080.png`, `yt-banner-2560x1440.png` (nội dung trong vùng an toàn 1546×423), `fb-cover-1640x624.png` (an toàn mobile 1000×400); hậu tố `-alt` = bản nền sáng.
- Tái tạo: `python3 brand/logo/build_v3.py c2` rồi chép `brand/v3/c2` → `brand/final`.

Snippet `<head>` (thay `<link rel="icon">`/manifest cũ trong `site/build.py`): dùng đúng khối ở mục "Site integration snippet" phía trên, với `og:image` = `/img/og-default.png`, `twitter:image` = `/img/twitter-card.png`, `mask-icon color="#00f3ff"`; JSON-LD logo → `https://aistepguide.com/android-chrome-512x512.png`.
