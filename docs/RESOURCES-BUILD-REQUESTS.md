# Build requests for the `website` session (from the resources rewrite)
Resources now carry guide-length bodies and extra front matter. `build_resource()` (build.py ~L1415) ignores most of it. Required changes, in priority order:

1. **Images in Markdown body.** `md()` has no image syntax; `![alt](/img/resources/x.svg)` currently renders as `!<a href>alt</a>`.
   Add in `md()` (before paragraph handling): a line that is exactly `![alt](src)` -> `<figure class="fig"><img src="src" width="W" height="H" alt="alt" loading="lazy" decoding="async"><figcaption>alt-caption</figcaption></figure>`. Caption = text after `|` in alt (`![alt text|caption text](src)`); width/height 760x430 (all our SVGs use viewBox 0 0 760 430).
2. **Copy `site/static/resources/*` -> `public/img/resources/*`** (in `build_assets()`; add each path to `ALL_FILES`). Pages reference `/img/resources/<slug>.svg`.
3. **Front matter on resources:** `image:` (path under /img/resources/), `image_alt:`, `tags:` (`a | b | c`, 3-6), `format:`, `value:`, `verified:` (YYYY-MM-DD), `updated:` (already read as lastmod).
   - `og:image` / twitter image = `image:` (absolute URL) if set; JSON-LD on the page: replace the breadcrumb-only `ld` with BreadcrumbList + `Article` (headline, image, dateModified=updated, keywords=tags, author/publisher like articles) + `FAQPage` when the body has an H2 holding >=3 `###` questions (reuse the article FAQ extraction, build.py ~L1285-1296).
4. **Render tags** under the H1 as `<ul class="tagrow">` (same markup as articles, plain labels, no link target needed) and a "Verified: <date>" line next to the meta line (strings key `verified`).
5. **Table of contents** (`<details class="toc">`) built from the H2 headings for resources with >= 5 H2 (same markup as articles).
6. **Print CSS (style.css, `@media print`):** hide `.toc`, `figure.fig` is fine to keep; only the final "Printable checklist" H2 needs to print: add a class hook, e.g. render `## ... {#print}` section inside `<section class="printable">` and `@media print{ .post > *:not(.printable){display:none} }`. Without it the Print button prints a 1,500-word page.
7. (Optional) resources index cards: show the `value:` line or first tag.
All internal links in bodies use the existing `@guide:<id>`, `@res:<id>`, `@page:<slug>` syntax; nothing else is needed for links.
