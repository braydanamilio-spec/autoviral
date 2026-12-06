# "My library" local storage contract

One localStorage key, **`av_acct_v1`**, shared with `site/account/account.js`. `site/static/mine.js` reads and writes it directly (fresh read on every call, then `AV.store.refresh()` if accounts are loaded), so switching account sync on later needs **no migration and no rewrite**: the same document merges per item (last write wins) on sign-in.

```
{ "v":1,
  "d":{ "saved":{}, "fav":{}, "progress":{}, "presets":{}, "prompts":{} },
  "prefs":{"t":0}, "meta":{...} }
item = { "t": <ms epoch>, "v": <value> }      live
       { "t": <ms epoch>, "d": 1 }            tombstone (kept 30 days so deletes sync)
```

| Section | id | value | written by |
|---|---|---|---|
| `progress` | `g:<articleId>` | `"1"` = marked read (manual button, or 12 s on page + reached the end) | article page |
| `saved` | `<articleId>` | `{ti,u}` title + url (≤120 / ≤200 chars) | "Save" button |
| `fav` | `tool:<slug>` | `1` (title/url resolved from `/<lang>/search-index.json`) | star on home tool cards |
| `presets` | `last` | `{id,ti,u}` last opened guide, drives "Continue where you left off" | article page |
| `prompts` | `p<random>` | `{ti,b}` title + body (≤120 / ≤4000) | `/mine/` form |

Caps (same as account sync): saved 500, fav 100, progress 200, presets 100, prompts 100. Ids ≤120 chars.

**Export / import** (`/mine/`): `{app:"aistepguide", v:1, exported, data:{<5 sections>}, prefs}`. Import validates shape and size (≤1.5 MB, items ≤9 KB), merges per item by `t`, respects caps. Nothing is uploaded; there is no network call in `mine.js` except reading the site's own `search-index.json`.

**UI**: article pages (`.share` row buttons), home (`[data-mine-cont]` "continue" block, `[data-mine-step]` checkmarks, `[data-mine-prog]` % bar per learning path), tool-card stars, `/mine/` page (noindex, footer link, all 15 languages via `site/mine_i18n.json`).
