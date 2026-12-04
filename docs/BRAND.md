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

## final2 — banner/cover/avatar có chiều sâu (`brand/final2/<lang>/`)
Thay `brand/final/channels/` (quá phẳng). Tạo bằng `python3 brand/logo/build_final2.py all v1` (PIL thuần; `compare` xuất 3 phương án cho kênh vi → `brand/final2/compare-vi.png`; xem nhanh `preview-final2.png`).
- **Lớp:** nền mesh gradient (cyan góc dưới-trái, tím góc trên-phải, glow phụ theo ngôn ngữ) + lưới mảnh + vignette → **bậc thang gradient khổng lồ chạy xuyên banner** (mờ trong safe area, sáng ngoài rìa, kết bằng tia sáng) → thẻ kính mờ "công cụ AI" (chat, code, terminal, chart, checklist) hai bên ngoài safe area → logo ô gradient có bóng/highlight + tên kênh + tagline + gạch nhấn.
- **Màu nhấn phụ theo ngôn ngữ** (cùng hệ, chỉ đổi glow nền, thanh nhấn, biểu đồ/thẻ, viền mã ngôn ngữ): pt-BR `#22d3ee`, en `#facc15`, de `#4ade80`, fr `#fb923c`, vi `#c084fc`.
- **Avatar** 800/1080: nền glow, ô gradient có bóng + highlight + viền sáng, nhãn mã ngôn ngữ; đọc được ở 48px (thấy rõ ô + bậc thang).
- **3 phương án (vi):** v1 *Ascent* (bậc thang lớn + thẻ hai bên) — CHỌN, rõ ý "đi lên", nhìn tốt cả ở thumbnail nhỏ; v2 *Steps card* (logo trái + thẻ 3 bước phải) — tốt nhưng chữ nhỏ khi thu nhỏ; v3 *Constellation* (đường chấm sáng) — chấm trắng đè lên tên kênh, loại.
- Kích thước: yt-avatar-800, fb-avatar-1080, yt-banner-2560x1440 (nội dung trong 1546×423), fb-cover-1640x624 (an toàn mobile 1000×400); mỗi file PNG, 5 ngôn ngữ.
- Chưa so với ảnh thật của Fireship/ByteByteGo/Linear (không tải được trong sandbox); tự chấm theo tiêu chí chiều sâu / điểm nhấn / đọc được ở mobile.

### Nên nhờ chủ tạo nền bằng ChatGPT Plus (nếu muốn "đỉnh" hơn)
Chỉ tạo **ảnh nền không chữ, không logo**; mình ghép logo/chữ/tagline bằng code (chữ AI sinh ra thường sai dấu tiếng Việt/Đức/Pháp). Prompt gợi ý (2560×1440, đổi màu glow theo kênh):
> "Abstract wide cinematic background for a tech education YouTube banner, 16:9. Deep navy (#070b16) with soft volumetric neon gradient light: cyan (#00f3ff) glow bottom-left, periwinkle-violet (#6d7dff) glow top-right, subtle fine grid, a luminous glass-like ascending staircase of 7 steps running diagonally from bottom-left to top-right with a bright four-point sparkle at the top. Faint translucent glassmorphism UI cards with minimal line icons (chat bubble, code brackets, terminal prompt, bar chart) floating at the far left and far right edges, depth of field blur. Keep the centre 60% calm and dark with low detail for text. No text, no letters, no logos, no people. Ultra clean, premium, Linear/Vercel style."
Sau đó lưu PNG vào `brand/ai-bg/<lang>.png`; mình đặt logo + tên kênh lên (cần 5 ảnh, đổi màu phụ: pt cyan-teal, en amber, de green, fr orange, vi violet).

### final2 — bản "nhận diện rõ" (cập nhật theo góp ý chủ kênh)
`python3 brand/logo/build_final2.py final a` → `brand/final2/<lang>/` (so sánh: `brand/final2/compare-identity.png`, xem nhanh `preview-final2.png`).
- **Banner/cover:** trong safe area có đủ 4 lớp danh tính: huy hiệu ngôn ngữ (PORTUGUÊS · BR / ENGLISH / DEUTSCH / FRANÇAIS / TIẾNG VIỆT, màu nhấn của kênh) → **tên kênh to nhất** → tagline 1 dòng ("AI giải thích trong 60 giây"…) → chip chủ đề (Tokens, Agents/Agentes/Agenten, RAG, Prompts); logo bậc thang là ô gradient bên trái. Ngoài safe area: bậc thang khổng lồ, thẻ công cụ AI, hàng chip tên công cụ (Claude, ChatGPT, Gemini, NotebookLM, n8n) cho màn TV/rộng.
- **Avatar (đã thử 3):** A = ô gradient có **chữ viết tắt IA/AI/KI** + bậc thang + tia sáng + huy hiệu PT/EN/DE/FR/VI đặc màu (CHỌN: nhận ra "AI" và ngôn ngữ ngay cả ở 48px); B = logo + tên kênh 2 dòng (chữ quá nhỏ ở 48px); C = đĩa gradient phẳng + chữ (kém chiều sâu).
- Không dùng cờ (tránh sai/nhạy cảm); phân biệt ngôn ngữ bằng chữ + màu nhấn.

### final2 trên nền ChatGPT (`brand/art/banner-bg-stairs-1672x941.png`)
`python3 brand/logo/build_final3.py` → `brand/final2/<lang>/yt-banner-2560x1440.png` và `fb-cover-1640x624.png` (bản vẽ bằng code trước đó giữ làm `*-procedural.png`). Nền art upscale 16:9 (YT) hoặc cắt dải y=100..736 (FB, giữ sparkle); phủ tint màu nhấn của ngôn ngữ (~8%) + glow nhẹ + scrim elip tối phía sau chữ để đọc rõ; lockup giữ nguyên (ô gradient + huy hiệu ngôn ngữ + tên to + tagline + chip chủ đề) trong safe area. So sánh: `brand/final2/compare-art.png` (trước/sau), crop an toàn `brand/final2/safe-<lang>.png`. Avatar vẫn là bản A (chữ viết tắt).
Nếu muốn thêm nền AI: (1) avatar — "square 1:1 dark navy background, soft neon cyan-violet glow, a few glowing glass steps rising to a sparkle, center left empty, no text"; (2) cover FB riêng 1640×624 (ngang hơn, 2.6:1) cùng phong cách, bậc thang chạy chéo thấp, sparkle góc phải, giữa trống.

## final3 — avatar + favicon từ ảnh ChatGPT `brand/art/avatar-glass-tile.png`
`python3 brand/logo/build_final4.py` → `brand/final3/`:
- `<lang>/yt-avatar-800.png`, `fb-avatar-1080.png`: ảnh kính 3D trên nền navy liền mạch (không mảng tối), biểu tượng giữ nguyên ở giữa (an toàn crop tròn), huy hiệu ngôn ngữ nhỏ ở góc dưới-phải khối (PT `#22d3ee`, EN `#facc15`, DE `#4ade80`, FR `#fb923c`, VI `#c084fc`), KHÔNG chữ đè lên bậc thang. Ở 48px thấy rõ khối + bậc thang; huy hiệu thành chấm màu.
- `favicon/`: 16/32px dùng bản vector đơn giản hoá (ô gradient + 3 thanh trắng + sparkle, `marks.py` concept c6), ≥48px/apple-touch/android 192-512/maskable/mstile dùng chính ảnh kính (bo góc trong suốt hoặc nền navy); `favicon.svg` vector (prefers-color-scheme), `favicon.ico` (16/32/48), `safari-pinned-tab.svg`, `site.webmanifest`, `browserconfig.xml`, `og-default.png`, `twitter-card.png`.
- `logo/`: logo ngang/dọc + mark, nền tối/sáng (mark vector c6 để khớp biểu tượng mới).
- So sánh trước/sau: `brand/final3/compare-avatar.png`. Snippet `<head>`: như mục "Site integration snippet" (đổi nguồn file sang `brand/final3/favicon/`).

## final4 — thêm chữ AI/KI/IA (thay final3)
`python3 brand/logo/build_final5.py` → `brand/final4/`:
- Avatar `<lang>/yt-avatar-800.png`, `fb-avatar-1080.png`: ảnh kính ChatGPT + chữ **AI** (en, vi) / **KI** (de) / **IA** (pt-BR, fr) trắng đậm, bóng nhẹ, ở vùng trống trên-trái của khối (không chạm sparkle, không che bậc thang) + huy hiệu ngôn ngữ nhỏ ở góc dưới. Đọc rõ ở 48px (crop tròn).
- Favicon: **16px = "AI" lớn + sparkle** (vector, đọc rõ nhất; thử bậc thang đơn giản thì chỉ còn vạch ngang), **32px = AI + 4 bậc + sparkle**, ≥48px/apple/android/maskable/mstile = ảnh kính có chữ AI; `favicon.svg` + pinned-tab = bản "AI lớn". Logo ngang/dọc giữ `AI STEP GUIDE` với mark mới (AI + bậc thang).
- So sánh trước/sau + favicon: `brand/final4/compare-avatar.png`.

## final5 — banner/cover đồng bộ với avatar kính (bản dùng để upload)
`python3 brand/logo/build_final6.py` → `brand/final5/`:
- `<lang>/yt-banner-2560x1440.png`, `fb-cover-1640x624.png`: nền ChatGPT (bậc thang neon) + **chính khối kính avatar** (cùng chữ AI/KI/IA, bóng, viền sáng; giữ glow riêng của khối) + huy hiệu ngôn ngữ + tên kênh lớn + 1 dòng mô tả + chip từ khóa; chữ nằm trong safe area YT 1546×423 và vùng mobile FB. `<lang>/yt-avatar-800.png`, `fb-avatar-1080.png` = bản final4 (copy) → avatar + cover là một bộ.
- Kiểm tra: `mock-youtube-{vi,en}.png` (banner + avatar 150px + avatar 48px ở feed), `mock-facebook-{vi,en}.png` (cover, avatar chồng góc, crop mobile), `compare-before-after.png` (final2 phẳng vs final5).
- Web: `brand/final5/og-default.png` (1200×630) và `twitter-card.png` (1200×600) dùng cùng khối kính + nền bậc thang ("AI Step Guide — Learn AI tools, one step at a time"); thay `og-default.png`/`twitter-card.png` cũ (logo phẳng) trong `site/` (do session website). Favicon vẫn lấy từ `brand/final4/favicon/`.

## Avatar tràn viền (thay avatar final4/final5 kiểu ô kính)
Luật chủ kênh: **không** đặt ô vuông bo góc giữa nền đen/navy, không khung, không viền tối, không hào quang. `python3 brand/logo/build_avatars.py` → `brand/final5/<lang>/{yt-avatar-800,fb-avatar-1080,yt-watermark-300}.png` (9 ngôn ngữ), duyệt ở `brand/final5/avatars-circle-preview.png`. Script tự QC viền sáng và nội dung nằm trong hình tròn.
