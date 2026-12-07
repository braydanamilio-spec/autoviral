#!/usr/bin/env python3
"""AI Step Guide static site generator (stdlib only; Pillow optional for images).

    python3 site/build.py            # builds site/public/
    SITE_BASE_URL=https://x.web.app python3 site/build.py

Content: site/content/<lang>/{articles,resources,pages}/<slug>.md with `key: value` front matter.
Pairs across languages are matched by the `id` front-matter field.
"""
import subprocess
import functools
import collections
import art
import base64, glob, hashlib, html, urllib.parse, json, os, re, shutil, sys, unicodedata
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(REPO, "tests"))
from budget_limits import PUBLIC_MB
OUT = os.environ.get("SITE_OUT") or os.path.join(ROOT, "public")   # SITE_OUT: private output dir for parallel test builds
CFG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
STR = json.load(open(os.path.join(ROOT, "strings.json"), encoding="utf-8"))
BASE = os.environ.get("SITE_BASE_URL", CFG["base_url"]).rstrip("/")
SITE = CFG["site_name"]
ALL = ["en", "vi", "pt", "de", "fr", "es", "id", "hi", "ja", "ko", "ru", "tr", "it", "ar", "th"]
BASE5 = ["en", "vi", "pt", "de", "fr"]
# code: (native name, hreflang, og:locale, dir, region, flag)
LANGMETA = {
    "en": ("English", "en", "en_US", "ltr", "global", "\U0001F1FA\U0001F1F8"), "vi": ("Tiếng Việt", "vi", "vi_VN", "ltr", "asia", "\U0001F1FB\U0001F1F3"),
    "pt": ("Português", "pt-BR", "pt_BR", "ltr", "americas", "\U0001F1E7\U0001F1F7"), "de": ("Deutsch", "de", "de_DE", "ltr", "europe", "\U0001F1E9\U0001F1EA"),
    "fr": ("Français", "fr", "fr_FR", "ltr", "europe", "\U0001F1EB\U0001F1F7"), "es": ("Español", "es", "es_ES", "ltr", "europe", "\U0001F1EA\U0001F1F8"),
    "id": ("Bahasa Indonesia", "id", "id_ID", "ltr", "asia", "\U0001F1EE\U0001F1E9"), "hi": ("हिन्दी", "hi", "hi_IN", "ltr", "asia", "\U0001F1EE\U0001F1F3"),
    "ja": ("日本語", "ja", "ja_JP", "ltr", "asia", "\U0001F1EF\U0001F1F5"), "ko": ("한국어", "ko", "ko_KR", "ltr", "asia", "\U0001F1F0\U0001F1F7"),
    "ru": ("Русский", "ru", "ru_RU", "ltr", "europe", "\U0001F1F7\U0001F1FA"), "tr": ("Türkçe", "tr", "tr_TR", "ltr", "europe", "\U0001F1F9\U0001F1F7"),
    "it": ("Italiano", "it", "it_IT", "ltr", "europe", "\U0001F1EE\U0001F1F9"), "ar": ("العربية", "ar", "ar_AR", "rtl", "mideast", "\U0001F30D"),
    "th": ("ไทย", "th", "th_TH", "ltr", "asia", "\U0001F1F9\U0001F1ED")}
try:
    sys.path.insert(0, ROOT); import video_block as _VB
except Exception:
    _VB = None
REGIONS = ["global", "europe", "americas", "asia", "mideast"]


def _has_content(l):
    d = os.path.join(ROOT, "content", l, "articles")
    return os.path.isdir(d) and sum(1 for f in os.listdir(d) if f.endswith(".md")) >= (12 if l not in ("en", "vi") else 1)  # every language except en/vi counts as full only when all 12 core guides exist


_ONLY = [x for x in os.environ.get("SITE_LANGS", "").split(",") if x]   # e.g. SITE_LANGS=en,vi to publish only finished languages
ORDER = [l for l in ALL if (l in BASE5 or _has_content(l)) and (not _ONLY or l in _ONLY or l in ("en",))]   # languages present on the site
FULL = [l for l in ORDER if _has_content(l) and (not _ONLY or l in _ONLY)]   # fully built languages (content present)
STUB = [l for l in ORDER if l not in FULL]     # landing-only languages (only base languages can be stubs)
for _l in ALL:                                  # per-language string overrides: strings.<lang>.json
    STR.setdefault(_l, {})
    _p = os.path.join(ROOT, "strings.%s.json" % _l)
    if os.path.exists(_p):
        _d = json.load(open(_p, encoding="utf-8"))
        STR[_l].update(_d.get(_l, _d) if isinstance(_d.get(_l), dict) else _d)
    STR[_l].setdefault("label", LANGMETA[_l][0])
    STR[_l].setdefault("locale", LANGMETA[_l][2])
    STR[_l].setdefault("html_lang", LANGMETA[_l][1])
PREFIX = {l: ("" if l == "en" else "/" + l) for l in ALL}
HREFLANG = {l: LANGMETA[l][1] for l in ALL}
DIR = {l: LANGMETA[l][3] for l in ALL}
OWN_CH = {"en": "en", "vi": "vi", "pt": "pt-BR", "de": "de", "fr": "fr", "es": "es", "id": "id", "hi": "hi", "ja": "ja"}   # page language -> its channel
CH_ID = {l: OWN_CH.get(l, "en") for l in ALL}   # languages without a channel use the English one (owner rule 2026-12-04)
CH_LANGS = ALL
ACCENT = {"pt-BR": "#22d3ee", "en": "#facc15", "de": "#4ade80", "vi": "#c084fc", "fr": "#fb923c", "es": "#f87171", "id": "#34d399", "hi": "#fbbf24", "ja": "#f472b6"}

esc = html.escape
WARN = []


def warn(m):
    WARN.append(m)


# ---------------------------------------------------------------- markdown
def slugify(s):
    if any(ord(c) > 0x24F and c.isalpha() for c in s):   # non-Latin script: keep the letters (unicode ids)
        return re.sub(r"[^\w]+", "-", s.lower()).strip("-_") or "section"
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "section"


def inline(s):
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    s = re.sub(r"`([^`]+)`", keep, s)
    s = esc(s, quote=False)

    def link(m):
        u = m.group(2)
        ext = ' rel="noopener" target="_blank"' if u.startswith("http") else ""
        return '<a href="%s"%s>%s</a>' % (u, ext, m.group(1))

    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: "<code>%s</code>" % esc(codes[int(m.group(1))], quote=False), s)
    return s


def plain(s):
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return re.sub(r"[*_]", "", s)


IMG_LINE = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)$")


def img_figure(alt, src):
    """a block-level markdown image "![alt|caption](src)" -> figure with fixed width/height (no layout shift)"""
    alt, _, cap = alt.partition("|")
    size = ""
    f = os.path.join(ROOT, "static", "resources", os.path.basename(src))
    if src.startswith("/img/resources/") and os.path.exists(f):
        m = re.search(r'viewBox="[\d.]+ [\d.]+ ([\d.]+) ([\d.]+)"', open(f, encoding="utf-8").read(2000))
        if m:
            size = ' width="%d" height="%d"' % (float(m.group(1)), float(m.group(2)))
    return '<figure class="fig"><img src="%s"%s alt="%s" loading="lazy" decoding="async">%s</figure>' % (
        esc(src), size, esc(alt), "<figcaption>%s</figcaption>" % inline(cap) if cap else "")


def md(text, raw_hooks=None):
    """Return (html, headings[(level, text, id)])."""
    raw_hooks = raw_hooks or {}
    lines = text.split("\n")
    out, heads, i = [], [], 0
    used = set()
    blockstart = re.compile(r"^(#{2,4}\s|```|>|\s*[-*]\s+|\s*\d+\.\s+|\||!\[|---+\s*$|\{\{)")
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        st = ln.strip()
        if st in raw_hooks:
            out.append(raw_hooks[st]); i += 1; continue
        im = IMG_LINE.match(st)
        if im:
            out.append(img_figure(*im.groups())); i += 1; continue
        if ln.startswith("```"):
            buf, i = [], i + 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1
            out.append("<pre><code>%s</code></pre>" % esc("\n".join(buf), quote=False))
            continue
        m = re.match(r"^(#{2,4})\s+(.*)$", ln)
        if m:
            lvl, t = len(m.group(1)), m.group(2).strip()
            mid = re.search(r"\s*\{#([\w-]+)\}\s*$", t)   # explicit anchor: "## Heading {#how}"
            if mid:
                t = t[:mid.start()].strip()
            hid = mid.group(1) if mid else slugify(plain(t)); base = hid; n = 2
            while hid in used:
                hid = "%s-%d" % (base, n); n += 1
            used.add(hid)
            heads.append((lvl, plain(t), hid))
            out.append('<h%d id="%s">%s</h%d>' % (lvl, hid, inline(t), lvl))
            i += 1
            continue
        if re.match(r"^---+\s*$", ln):
            i += 1; continue
        if ln.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?\s*$", lines[i + 1]):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], rows[2:]
            t = "<table><thead><tr>%s</tr></thead><tbody>" % "".join("<th>%s</th>" % inline(c) for c in head)
            for r in body:
                t += "<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r)
            out.append(t + "</tbody></table>")
            continue
        if ln.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip()); i += 1
            paras = [p for p in "\n".join(buf).split("\n\n") if p.strip()]
            out.append("<blockquote>%s</blockquote>" % "".join("<p>%s</p>" % inline(p.replace("\n", " ")) for p in paras))
            continue
        m = re.match(r"^\s*([-*])\s+(.*)$", ln) or None
        m2 = re.match(r"^\s*\d+\.\s+(.*)$", ln)
        if m or m2:
            ordered = bool(m2)
            pat = r"^\s*\d+\.\s+(.*)$" if ordered else r"^\s*[-*]\s+(.*)$"
            items = []
            while i < len(lines):
                mm = re.match(pat, lines[i])
                if mm:
                    items.append(mm.group(1)); i += 1
                elif lines[i].startswith("  ") and lines[i].strip() and items:
                    items[-1] += " " + lines[i].strip(); i += 1
                else:
                    break
            tag = "ol" if ordered else "ul"
            li = []
            for it in items:
                if it.startswith("[ ] "):
                    li.append('<li class="task"><span class="box" aria-hidden="true"></span>%s</li>' % inline(it[4:]))
                else:
                    li.append("<li>%s</li>" % inline(it))
            out.append("<%s>%s</%s>" % (tag, "".join(li), tag))
            continue
        buf = [ln.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not blockstart.match(lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append("<p>%s</p>" % inline(" ".join(buf)))
    return "\n".join(out), heads


def front(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        raise SystemExit("missing front matter: " + path)
    meta = {}
    for ln in m.group(1).split("\n"):
        if ":" in ln:
            k, v = ln.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2).strip()


# ---------------------------------------------------------------- data
BRAND_MANIFEST = json.load(open(os.path.join(REPO, "brand", "manifest.json"), encoding="utf-8"))["channels"]
copy_raw = json.load(open(os.path.join(REPO, "brand", "channels.copy.json"), encoding="utf-8"))
CHANNELS = {}
for cid in ACCENT:  # public data only: names from brand/manifest.json, handles and Pages from site/config.json
    CHANNELS[cid] = {
        "id": cid, "name": BRAND_MANIFEST[cid]["name"], "handle": CFG.get("youtube_channels", {}).get(cid, ""),
        "bio": copy_raw.get(cid, {}).get("bio", ""),
        "fb": CFG.get("facebook_pages", {}).get(cid, ""),
    }
CH_LIST = [CHANNELS[i] for i in dict.fromkeys(OWN_CH.values())]


try:   # languages with the /apps/ dashboard = what site/apps builds (bundles that pass i18n checks); others keep the /tools/ hub
    sys.path.insert(0, os.path.join(ROOT, "apps"))
    import build_apps as _BA
    APPS_LANGS = tuple(_BA.LANGS)
except Exception as _e:
    _BA = None
    APPS_LANGS = ("en", "vi")


def tools_url(lang):
    return PREFIX[lang] + ("/apps/" if lang in APPS_LANGS else "/tools/")


def own_ch(lang):
    """(channel for this page language, True); languages without a channel get the English one"""
    return CHANNELS[CH_ID[lang]], True


def ch_bio(c, lang):
    """channel bios are in the channel's own language: never show one on a page of another language"""
    return c["bio"] if OWN_CH.get(lang) == c["id"] else ""


def ch_links(c, s, tag="li"):
    out = []
    if c["handle"]:
        out.append('<%s><a href="%s" rel="noopener" target="_blank">%s</a></%s>' % (tag, yt_url(c), esc(c["name"]) + " · " + s.get("yt", "YouTube"), tag))
    if c["fb"]:
        out.append('<%s><a href="%s" rel="noopener" target="_blank">%s</a></%s>' % (tag, c["fb"], esc(c["name"]) + " · " + s.get("fb", "Facebook"), tag))
    return "".join(out)


def other_ch_html(lang):
    """other-language channels are never listed on public pages (owner rule): kept as a no-op for old call sites"""
    return ""


def yt_url(ch):
    return "https://www.youtube.com/" + ch["handle"] if ch["handle"] else ""


def words(t):
    """Word estimate that also works for unsegmented scripts (CJK ~1.7 chars/word, Thai ~4.5 chars/word)."""
    cjk = len(re.findall(r"[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff]", t))
    thai = len(re.findall(r"[\u0e00-\u0e7f]", t))
    rest = re.sub(r"[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff\u0e00-\u0e7f]", " ", t)
    return len(re.findall(r"\w+", rest, re.U)) + int(cjk / 1.7) + int(thai / 4.5)


NOW = os.environ.get("BUILD_NOW") or os.environ.get("BUILD_DATE") or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M")   # UTC; BUILD_NOW=YYYY-MM-DDTHH:MM (or BUILD_DATE) overrides for tests/previews
if len(NOW) == 10:
    NOW += "T23:59"
TODAY = NOW[:10]
FUTURE = []
FUTURE_URLS = set()
DATA = {l: {"article": {}, "resource": {}, "page": {}} for l in FULL}
for l in FULL:
    for kind, folder in (("article", "articles"), ("resource", "resources"), ("page", "pages")):
        d = os.path.join(ROOT, "content", l, folder)
        for fn in sorted(os.listdir(d) if os.path.isdir(d) else []):
            if not fn.endswith(".md"):
                continue
            meta, body = front(os.path.join(d, fn))
            pd = meta.get("publish_at") or ((meta.get("publish_date") + "T00:00") if meta.get("publish_date") else "")
            if pd and pd > NOW:           # scheduled for the future: not built, not in sitemap/RSS/search/links
                FUTURE.append((l, kind, meta.get("id"), pd))
                FUTURE_URLS.add("%s/%s/%s/" % (PREFIX[l], {"article": "guides", "resource": "resources"}.get(kind, "").strip("/"), fn[:-3]) if kind != "page" else "%s/%s/" % (PREFIX[l], fn[:-3]))
                continue
            if pd:
                meta["date"] = pd[:10]
                meta["_pa"] = pd
            slug = fn[:-3]
            it = dict(meta, slug=slug, body=body, lang=l, kind=kind, words=words(body))
            if kind == "article":
                it["url"] = "%s/guides/%s/" % (PREFIX[l], slug)
            elif kind == "resource":
                it["url"] = "%s/resources/%s/" % (PREFIX[l], slug)
                it["mdurl"] = "%s/resources/%s.md" % (PREFIX[l], slug)
            else:
                it["url"] = "%s/%s/" % (PREFIX[l], slug)
            DATA[l][kind][meta["id"]] = it
            if kind == "article" and it["words"] < 900:
                warn("short article (%d words): %s/%s" % (it["words"], l, slug))
            for f in ("title", "description"):
                if f not in meta:
                    warn("%s missing %s" % (fn, f))
            if len(meta.get("description", "")) > 165:
                warn("description >165 chars: %s/%s" % (l, slug))


def resolve_refs(text, lang):
    def rep(m):
        kind, id_ = m.group(1), m.group(2)
        k = {"guide": "article", "res": "resource", "page": "page"}[kind]
        it = DATA[lang][k].get(id_)
        if it:
            return "](%s)" % it["url"]
        warn("unresolved ref @%s:%s in %s" % (kind, id_, lang))
        return "](%s/%s)" % (PREFIX[lang], {"guide": "guides/", "res": "resources/", "page": ""}[kind])
    held = {(k, i) for l_, k, i, _ in FUTURE if l_ == lang}   # scheduled but not yet published: show plain text, no link
    text = re.sub(r"\[([^\]]+)\]\(@(guide|res|page):([a-z0-9-]+)\)", lambda m: m.group(1) if ({"guide": "article", "res": "resource", "page": "page"}[m.group(2)], m.group(3)) in held else m.group(0), text)
    return re.sub(r"\]\(@(guide|res|page):([a-z0-9-]+)\)", rep, text)


for _l in FULL:
    for _k in ("article", "resource", "page"):
        for _it in DATA[_l][_k].values():
            _it["body"] = resolve_refs(_it["body"], _l)


def other(kind, id_, lang):
    return DATA[lang][kind].get(id_)


def page_url(lang, id_):
    p = DATA[lang]["page"].get(id_)
    return p["url"] if p else PREFIX[lang] + "/"


def home_url(l):
    return PREFIX[l] + "/"


# ---------------------------------------------------------------- layout
TAX = json.load(open(os.path.join(ROOT, "taxonomy.json"), encoding="utf-8"))
CATS = TAX["categories"]
TA = TAX["articles"]
for _l in [x for x in ALL if x != "en"]:
    _p = os.path.join(ROOT, "taxonomy.%s.json" % _l)
    if os.path.exists(_p):
        _t = json.load(open(_p, encoding="utf-8"))
        for _c, _v in _t.get("categories", {}).items():
            CATS[_c][_l] = _v["name"]
            CATS[_c]["d_" + _l] = _v["d"]
        for _id, _v in _t.get("articles", {}).items():
            if _id in TA:
                TA[_id]["tags"][_l] = _v["tags"]
                TA[_id]["flow"][_l] = _v["flow"]
                TA[_id]["glance"][_l] = _v["glance"]
                TA[_id]["anchors"][_l] = _v["anchors"]
def _meta_for(it, lang):
    if it.get("flow"):   # metadata in front matter (scheduled articles)
        tags = [x.strip() for x in it.get("tags", "").split("|") if x.strip()]
        keys = [x.strip() for x in it.get("tagkeys", "").split("|") if x.strip()] or [slugify(t) for t in tags]
        refs = []
        for r in it.get("sources", "").split(";;"):
            if "|" in r:
                t, u = r.rsplit("|", 1)
                refs.append({"title": t.strip(), "url": u.strip()})
        return {"category": it.get("category", "basics"), "tagkeys": keys, "tags": tags, "flow": it["flow"], "glance": it["glance"],
                "anchors": [x.strip() for x in it.get("anchors", "").split("|") if x.strip()], "refs": refs, "verified": it.get("verified", it["date"])}
    t = TA[it["id"]]
    return {"category": t["category"], "tagkeys": [slugify(x) for x in t["tags"]["en"]], "tags": t["tags"][lang], "flow": t["flow"][lang], "glance": t["glance"][lang],
            "anchors": t["anchors"].get(lang, []), "refs": t["refs"], "verified": t.get("verified", it["date"])}


for _l in FULL:
    for _it in DATA[_l]["article"].values():
        _it["_m"] = _meta_for(_it, _l)
CAT_COLOR = {k: v[0][0] for k, v in json.load(open(os.path.join(REPO, "design", "tokens.json"), encoding="utf-8"))["category"].items() if k[0] != "_"}   # dark-theme tokens (diagrams are dark)
css_src = open(os.path.join(ROOT, "static", "style.css"), encoding="utf-8").read()
CSS_MIN = re.sub(r"\s*([{}:;,>])\s*", r"\1", re.sub(r"/\*.*?\*/", "", css_src, flags=re.S)).replace(";}", "}").strip()
SITEMAP = []   # (url, lastmod, alt dict)
ALL_FILES = set()
FONT_PATH = next((p for p in ("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
                              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") if os.path.exists(p)), "")

MONO_PATH = next((p for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", "/System/Library/Fonts/Supplemental/Courier New.ttf") if os.path.exists(p)), "")


BUILD_H = hashlib.md5()
ICON_V = hashlib.md5(open(os.path.join(REPO, "brand", "final4", "favicon", "favicon.svg"), "rb").read()).hexdigest()[:8]


BEACON = ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{"token": "%s"}\'></script>' % CFG["cf_beacon_token"]) if CFG.get("cf_beacon_token") else ""   # cookieless Cloudflare Web Analytics (public pages only)


ACCT_DIR = os.path.join(ROOT, "account")
ACCT_ON = os.path.isdir(ACCT_DIR) and (bool(os.environ.get("ACCT_PREVIEW")) or bool(CFG.get("accounts", {}).get("enabled")))   # OFF until Firestore user rules are deployed (docs/ACCOUNTS.md)
ACCT_I18N = {}
for _f in sorted(glob.glob(os.path.join(ROOT, "account_i18n", "[a-z][a-z].json"))):
    ACCT_I18N[os.path.basename(_f)[:2]] = json.load(open(_f, encoding="utf-8"))
if "en" not in ACCT_I18N and os.path.exists(os.path.join(ROOT, "account_i18n", "_en.json")):
    ACCT_I18N["en"] = {"ui": json.load(open(os.path.join(ROOT, "account_i18n", "_en.json"), encoding="utf-8"))}
ACCT_JS = ACCT_CSS = ""
if os.path.isdir(ACCT_DIR):
    _key = (re.search(r'apiKey:"([^"]+)"', open(os.path.join(REPO, "dashboard", "config.js"), encoding="utf-8").read()) or [None, ""])[1]
    _cfg = open(os.path.join(ACCT_DIR, "config.example.js"), encoding="utf-8").read().replace("YOUR_FIREBASE_WEB_API_KEY", _key)
    _cfg = re.sub(r"enabled:\s*true", "enabled:%s" % ("true" if ACCT_ON else "false"), _cfg, count=1)
    _extra = "".join("window.AV_STRINGS.%s=%s;" % (l_, json.dumps(v_["ui"], ensure_ascii=False)) for l_, v_ in ACCT_I18N.items() if l_ not in ("en",) and "ui" in v_)
    ACCT_JS = "\n".join([_cfg, open(os.path.join(ACCT_DIR, "disposable.js"), encoding="utf-8").read(), open(os.path.join(ACCT_DIR, "i18n.js"), encoding="utf-8").read(), _extra,
                         open(os.path.join(ACCT_DIR, "account.js"), encoding="utf-8").read(), open(os.path.join(ACCT_DIR, "account-ui.js"), encoding="utf-8").read()])
    ACCT_CSS = re.sub(r"\s*([{}:;,>])\s*", r"\1", re.sub(r"/\*.*?\*/", "", open(os.path.join(ACCT_DIR, "account.css"), encoding="utf-8").read(), flags=re.S)).replace(";}", "}").strip()
ACCT_SRC = "/assets/acct-%s.js" % hashlib.md5(ACCT_JS.encode()).hexdigest()[:10]
ACCT_TAG = '<script defer src="%s"></script>' % ACCT_SRC
FX_DIR = os.path.join(ROOT, "static", "fx")
FX_FILES = sorted(os.path.relpath(os.path.join(r_, f_), FX_DIR) for r_, _d, fs_ in os.walk(FX_DIR) for f_ in fs_) if os.path.isdir(FX_DIR) else []
FX_BASE = ("/assets/fx-" + hashlib.md5("".join(open(os.path.join(FX_DIR, f_), "rb").read().hex() for f_ in FX_FILES).encode()).hexdigest()[:10]) if FX_FILES else ""
MINE_STR = json.load(open(os.path.join(ROOT, "mine_i18n.json"), encoding="utf-8"))
MINE_CODE = open(os.path.join(ROOT, "static", "mine.js"), encoding="utf-8").read()
MINE_SRC = {}   # lang -> /assets/mine-<lang>-<hash>.js (strings + code, one cached file per language, deferred)
for _l in ALL:
    _js = "window.MINE_S=%s;\n%s" % (json.dumps(dict(MINE_STR.get(_l, MINE_STR["en"]), _p=PREFIX[_l], _fx=FX_BASE), ensure_ascii=False, separators=(",", ":")), MINE_CODE)
    MINE_SRC[_l] = ("/assets/mine-%s-%s.js" % (_l, hashlib.md5(_js.encode()).hexdigest()[:10]), _js)
LISTEN_STR = json.load(open(os.path.join(ROOT, "listen_i18n.json"), encoding="utf-8"))
LISTEN_SRC = open(os.path.join(ROOT, "static", "listen.js"), encoding="utf-8").read()
LISTEN_JS = {}   # lang -> (path, js): one small file per language (player + its strings), loaded only on the first click


def listen_asset(lang):
    if lang not in LISTEN_JS:
        js = "window.ASG_LISTEN_STR=%s;\n%s" % (json.dumps({k: LISTEN_STR[k] for k in {lang, "en"} if k in LISTEN_STR}, ensure_ascii=False), LISTEN_SRC)
        LISTEN_JS[lang] = ("assets/listen-%s-%s.js" % (lang, hashlib.md5(js.encode()).hexdigest()[:8]), js)
        write(LISTEN_JS[lang][0], js)
    return "/" + LISTEN_JS[lang][0]


LISTEN_ICON = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/></svg>'
LISTEN_LOADER = ("(function(){var b=document.querySelector('[data-listen-btn]'),A=b&&b.getAttribute('data-audio');if(!b||!A||document.documentElement.classList.contains('embed'))return;"
    "var L=(document.documentElement.lang||'en').toLowerCase().split('-')[0],res=false,ld=0;"
    "b.hidden=false;"
    "try{var p=(localStorage.getItem('listen:pos:'+location.pathname)||'').split('|'),sec=parseInt(p[1],10);if(parseInt(p[0],10)>0&&sec>0){res=true;"
    "b.querySelector('.ls-dur').textContent='\u00b7 '+b.getAttribute('data-res').replace('{t}',Math.floor(sec/60)+':'+('0'+sec%60).slice(-2))}}catch(e){}"
    "b.addEventListener('click',function(){if(window.ASGListen){ASGListen.open(res);return}if(ld)return;ld=1;b.setAttribute('aria-busy','true');"
    "if(A){try{var a=window.ASG_LISTEN_AUDIO=new Audio(A);a.muted=true;var q=a.play();if(q)q.then(function(){if(!a.asgOn)a.pause();a.muted=false},function(){a.muted=false})}catch(e){}}"
    "var s=document.createElement('script');s.src=b.getAttribute('data-src');s.onload=function(){b.removeAttribute('aria-busy');ASGListen.open(res)};document.head.appendChild(s)})})();")


def listen_minutes(lang, body_html):
    m = re.search(r'<article class="post"[^>]*>(.*?)</article>', body_html, re.S)
    txt = html.unescape(re.sub(r"<pre.*?</pre>|<[^>]+>", " ", m.group(1) if m else body_html, flags=re.S))
    chars = len(re.sub(r"\s+", " ", txt).strip())   # same rate the player uses for "time left"
    return max(1, round(chars / ((6.5 if lang in ("ja", "ko", "zh", "th") else 14.5) * 60)))


LISTEN_AUDIO_DIR = os.path.join(ROOT, "listen_audio")   # CI timings (site/listen_tts.py); mp3 lives in the GitHub release "listen-audio"


def listen_audio(lang, url):
    """(mp3 url, served timing url, seconds) when the page has a pre-rendered site voice, else None."""
    m = re.search(r"/(guides|resources)/([^/]+)/$", url)
    key = m and (m.group(2) if m.group(1) == "guides" else "res-" + m.group(2))   # resources: site/listen_audio/<lang>/res-<slug>.json
    f = m and os.path.join(LISTEN_AUDIO_DIR, lang, key + ".json")
    if not f or not os.path.exists(f):
        return None
    J = json.load(open(f, encoding="utf-8"))
    # compact public timing (v2, ~1/3 the size; public/ has a hard size budget): per block [key[:12], gap0, len0, gap1, len1, ...]
    # in centiseconds, gap = from the previous sentence's end. Words stay in the repo; mp3 lives on the GitHub release.
    b, prev = [], 0
    for x in J["blocks"]:
        r = [x["k"][:12]]
        for s, e in x["t"]:
            s, e = round(s * 100), round(e * 100); r += [s - prev, e - s]; prev = e
        b.append(r)
    pub = json.dumps({"v": 2, "d": J["dur"], "b": b}, ensure_ascii=False, separators=(",", ":"))
    path = "assets/listen/%s-%s-%s.json" % (lang, key, hashlib.md5(pub.encode()).hexdigest()[:8])
    write(path, pub)
    return J["src"], "/" + path, J["dur"]


def listen_inject(lang, url, body):
    """Add the tiny 'Listen' button under the first .meta line of guide/resource pages; the player JS loads on first click."""
    if not re.search(r"/(guides|resources)/[^/]+/$", url) or '<article class="post">' not in body:
        return body, ""
    kind = "guide" if "/guides/" in url else "resource"   # Pagefind: only marked bodies are indexed (no tag/topic/home pages)
    body = body.replace('<article class="post">', '<article class="post" data-pagefind-body data-pagefind-meta="kind:%s">' % kind, 1)
    btn, js = listen_button(lang, body, listen_audio(lang, url))
    k = body.find('<p class="meta">')
    if k < 0:
        return body, ""
    e = body.find("</p>", k) + 4
    return body[:e] + btn + body[e:], js


def listen_button(lang, text_html, ag=None):
    if not ag:   # no pre-built voice for this page: no button at all (the device's own voice sounds like a robot)
        return "", ""
    st = LISTEN_STR.get(lang, LISTEN_STR["en"])
    mins = max(1, round(ag[2] / 60)) if ag else listen_minutes(lang, text_html)
    extra = ' data-audio="%s" data-timing="%s"' % (esc(ag[0]), esc(ag[1])) if ag else ""
    btn = ('<button class="btn listen" type="button" data-listen-btn hidden data-src="%s"%s data-nov="%s" data-res="%s">%s<span class="ls-lab">%s</span><span class="ls-dur">\u00b7 %s</span></button>'
           % (listen_asset(lang), extra, esc(st["no_voice"]), esc(st["resume"]), LISTEN_ICON, esc(st["listen"]), esc(st["min"].replace("{n}", str(mins)))))
    if not LISTEN_JS.get("_loader"):   # one cached file instead of ~1.6 KB inline on every guide/tool page
        LISTEN_JS["_loader"] = ("assets/listen-loader-%s.js" % hashlib.md5(LISTEN_LOADER.encode()).hexdigest()[:8], LISTEN_LOADER)
        write(*LISTEN_JS["_loader"])
    return btn, '<script defer src="/%s"></script>' % LISTEN_JS["_loader"][0]


SITE_CSS = CSS_MIN + (ACCT_CSS if ACCT_ON else "")   # one hashed, immutable stylesheet for every page (was inlined: ~45 MB across the site)
CSS_FILE = "assets/site-%s.css" % hashlib.md5(SITE_CSS.encode()).hexdigest()[:8]
CSS_LINK = '<link rel="stylesheet" href="/%s">' % CSS_FILE
ADS = CFG.get("ads", {})
ADS_ON = bool(os.environ.get("ADS_PREVIEW")) or bool(ADS.get("enabled") and ADS.get("publisher_id"))   # OFF by default; ADS_PREVIEW=1 renders placeholders for layout/CLS tests


def ad_slot(lang, kind, h=280):
    """Fixed-height, labelled ad slot (CLS=0). Emits nothing while ads are disabled."""
    if not ADS_ON:
        return ""
    pub, sid = ADS.get("publisher_id", ""), (ADS.get("slot_ids") or {}).get(kind, "")
    ins = ('<ins class="adsbygoogle" style="display:block;width:100%%;height:%dpx" data-ad-client="%s" data-ad-slot="%s" data-ad-format="auto"></ins>' % (h, esc(pub), esc(sid))) if (pub and sid) else ""
    return '<aside class="adslot ad-%s" data-ad="%s" style="min-height:%dpx" aria-label="%s"><span class="adl">%s</span>%s</aside>' % (kind, kind, h, esc(STR[lang]["ad_label"]), esc(STR[lang]["ad_label"]), ins)


def consent_html(lang):
    """Cookie/ads consent banner (only when ads are enabled): Accept and Reject are equal-weight buttons; ad script loads only after Accept."""
    if not ADS_ON:
        return ""
    s = STR[lang]
    pub = ADS.get("publisher_id", "")
    js = ("(function(){var k='consent',v=null;try{v=localStorage.getItem(k)}catch(e){}var b=document.getElementById('cb');"
          "function load(){if(!%s||window.__adl)return;window.__adl=1;var s=document.createElement('script');s.async=true;s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+%s;s.crossOrigin='anonymous';document.head.appendChild(s);"
          "document.querySelectorAll('ins.adsbygoogle').forEach(function(){(window.adsbygoogle=window.adsbygoogle||[]).push({})})}"
          "function set(x){try{localStorage.setItem(k,x)}catch(e){}b.hidden=true;if(x==='granted')load()}"
          "if(v==='granted')load();else if(v!=='denied')b.hidden=false;"
          "document.getElementById('cb-y').onclick=function(){set('granted')};document.getElementById('cb-n').onclick=function(){set('denied')}})();" % (json.dumps(bool(pub)), json.dumps(pub)))
    return ('<div id="cb" class="cbanner" role="dialog" aria-labelledby="cb-t" hidden><p id="cb-t"><b>%s</b> %s <a href="%s">%s</a></p><div class="cbtns"><button id="cb-n" type="button" class="btn">%s</button><button id="cb-y" type="button" class="btn">%s</button></div></div><script>%s</script>'
            % (esc(s["consent_title"]), esc(s["consent_text"]), page_url(lang, "privacy") if lang in FULL else "/", esc(s.get("footer_legal", "")), esc(s["consent_reject"]), esc(s["consent_accept"]), js))


def csp_meta(html_text):
    """Phase-2 CSP: pin inline scripts by sha256 via <meta> (stricter than the header's 'unsafe-inline'); skipped when inline event handlers exist."""
    if re.search(r"\son[a-z]+=\"", html_text) or "javascript:" in html_text:
        return html_text
    hs = []
    for m in re.finditer(r"<script(?P<a>[^>]*)>(?P<c>.*?)</script>", html_text, re.S):
        a = m.group("a")
        if "src=" in a or "ld+json" in a or not m.group("c").strip():
            continue
        hs.append("'sha256-%s'" % base64.b64encode(hashlib.sha256(m.group("c").encode("utf-8")).digest()).decode())
    if not hs and "<script" not in html_text:
        return html_text
    meta = '<meta http-equiv="Content-Security-Policy" content="script-src \'self\' \'wasm-unsafe-eval\' %s https://challenges.cloudflare.com https://static.cloudflareinsights.com%s">' % (" ".join(dict.fromkeys(hs)), " https://www.gstatic.com https://apis.google.com" if ACCT_ON else "")
    return html_text.replace("<head>", "<head>" + meta, 1) if "<head>" in html_text else html_text


def compact_svg(s):
    """Repeat-free SVG files: an attribute shared by every <text> moves to the root and is inherited (renders the same)."""
    tags = re.findall(r"<text\b[^>]*>", s)
    if len(tags) < 2 or "<style" in s:
        return s
    root = s[s.index("<svg"):s.index(">", s.index("<svg")) + 1]
    for name in ("font-family", "xml:space"):
        found = [re.search(r' %s="[^"]*"' % name, t) for t in tags]
        if all(found) and " %s=" % name not in root:   # every <text> sets it, so no other element's inheritance changes
            attr = collections.Counter(m.group(0) for m in found).most_common(1)[0][0]   # others keep their own override
            s = re.sub(r"<text\b[^>]*>", lambda m: m.group(0).replace(attr, ""), s)
            s = s.replace(root, root[:-1] + attr + ">", 1)
            root = root[:-1] + attr + ">"
    return s


def write(rel, content):
    if rel.endswith(".svg") and isinstance(content, str):
        content = compact_svg(content)
    if rel.endswith(".html") and not rel.startswith(("admin/", "account/")) and isinstance(content, str):
        content = csp_meta(content)
    BUILD_H.update(rel.encode()); BUILD_H.update(content.encode("utf-8") if isinstance(content, str) else content)
    path = os.path.join(OUT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    ALL_FILES.add("/" + rel.lstrip("/"))


QUIZ_STR = {   # title, check, retry, score ({n} right of {t}), pick (unanswered), good, bad
    "en": ("Check yourself", "Check answers", "Try again", "You got {n} of {t}.", "Pick an answer for every question first.", "Correct.", "Not quite."),
    "vi": ("Tự kiểm tra", "Chấm điểm", "Làm lại", "Bạn đúng {n} trên {t} câu.", "Hãy chọn đáp án cho mọi câu trước.", "Đúng.", "Chưa đúng."),
    "pt": ("Teste-se", "Verificar respostas", "Tentar de novo", "Você acertou {n} de {t}.", "Escolha uma resposta em cada pergunta primeiro.", "Correto.", "Quase."),
    "de": ("Teste dich", "Antworten prüfen", "Nochmal", "Du hast {n} von {t} richtig.", "Wähle zuerst bei jeder Frage eine Antwort.", "Richtig.", "Nicht ganz."),
    "fr": ("Testez-vous", "Vérifier les réponses", "Réessayer", "Vous avez {n} bonne(s) réponse(s) sur {t}.", "Choisissez d'abord une réponse à chaque question.", "Exact.", "Pas tout à fait."),
    "es": ("Compruébalo", "Comprobar respuestas", "Intentar de nuevo", "Acertaste {n} de {t}.", "Primero elige una respuesta en cada pregunta.", "Correcto.", "No exactamente."),
    "it": ("Mettiti alla prova", "Controlla le risposte", "Riprova", "Hai risposto bene a {n} su {t}.", "Prima scegli una risposta per ogni domanda.", "Giusto.", "Non proprio."),
    "id": ("Uji dirimu", "Periksa jawaban", "Coba lagi", "Kamu benar {n} dari {t}.", "Pilih jawaban untuk setiap pertanyaan dulu.", "Benar.", "Belum tepat."),
    "tr": ("Kendini dene", "Cevapları kontrol et", "Tekrar dene", "{t} sorudan {n} tanesini doğru yaptın.", "Önce her soru için bir cevap seç.", "Doğru.", "Tam değil."),
    "ru": ("Проверьте себя", "Проверить ответы", "Ещё раз", "Верно: {n} из {t}.", "Сначала выберите ответ на каждый вопрос.", "Верно.", "Не совсем."),
    "ja": ("理解度チェック", "答えを確認", "もう一度", "{t}問中{n}問正解です。", "まずすべての問題に答えてください。", "正解です。", "惜しい。"),
    "ko": ("스스로 확인하기", "정답 확인", "다시 하기", "{t}문제 중 {n}문제를 맞혔습니다.", "먼저 모든 문제에 답을 고르세요.", "정답입니다.", "아쉽네요."),
    "th": ("ทดสอบตัวเอง", "ตรวจคำตอบ", "ลองอีกครั้ง", "คุณตอบถูก {n} จาก {t} ข้อ", "เลือกคำตอบให้ครบทุกข้อก่อน", "ถูกต้อง", "ยังไม่ใช่"),
    "ar": ("اختبر نفسك", "تحقق من الإجابات", "حاول مرة أخرى", "أجبت صحيحًا عن {n} من {t}.", "اختر إجابة لكل سؤال أولًا.", "صحيح.", "ليس تمامًا."),
    "hi": ("खुद को परखें", "उत्तर जाँचें", "फिर कोशिश करें", "आपने {t} में से {n} सही किए।", "पहले हर प्रश्न का उत्तर चुनें।", "सही।", "बिल्कुल नहीं।"),
}
# keep in step with scripts/article_qa.py parse_quiz: front matter `quiz: question|correct (1-based)|explanation|option|option[|option[|option]];;next question...` (3-5 questions, 2-4 options)
def parse_quiz(raw):
    out = []
    for q in (raw or "").split(";;"):
        f = [x.strip() for x in q.split("|")]
        if len(f) >= 5 and f[1].isdigit():
            out.append({"q": f[0], "a": int(f[1]), "why": f[2], "opts": f[3:]})
    return out


QUIZ_JS = """(function(){document.querySelectorAll('[data-quiz]').forEach(function(box){
var fs=box.querySelectorAll('fieldset'),btn=box.querySelector('.qb'),out=box.querySelector('.qres'),key='quiz:'+location.pathname;
function save(v){try{localStorage.setItem(key,JSON.stringify(v))}catch(e){}}
function load(){try{return JSON.parse(localStorage.getItem(key)||'null')}catch(e){return null}}
function grade(){var n=0,all=true,v=[];fs.forEach(function(f){var p=f.querySelector('input:checked'),x=f.querySelector('.qx');f.classList.remove('ok','no');x.classList.remove('on');if(!p){all=false;v.push(0);return}v.push(+p.value);var g=+p.value===+f.dataset.a;if(g)n++;f.classList.add(g?'ok':'no');x.classList.add('on');x.firstChild.textContent=(g?box.dataset.good:box.dataset.bad)+' '})
if(!all){out.textContent=box.dataset.pick;fs.forEach(function(f){f.classList.remove('ok','no');f.querySelector('.qx').classList.remove('on')});return}
out.textContent=box.dataset.score.replace('{n}',n).replace('{t}',fs.length);btn.textContent=box.dataset.retry;btn.dataset.done='1';save(v)}
btn.addEventListener('click',function(){if(btn.dataset.done){fs.forEach(function(f){f.querySelectorAll('input').forEach(function(i){i.checked=false});f.classList.remove('ok','no');f.querySelector('.qx').classList.remove('on')});out.textContent='';btn.textContent=box.dataset.check;btn.dataset.done='';save(null)}else grade()});
var s=load();if(s&&s.length===fs.length){fs.forEach(function(f,i){var r=f.querySelector('input[value="'+s[i]+'"]');if(r)r.checked=true});grade()}
})})();"""


def quiz_html(lang, a):
    qs = parse_quiz(a.get("quiz"))
    if not qs: return ""
    t, chk, retry, score, pick, good, bad = QUIZ_STR.get(lang, QUIZ_STR["en"])
    items = []
    for i, q in enumerate(qs):
        opts = "".join('<label><input type="radio" name="q%d" value="%d"> <span>%s</span></label>' % (i, j + 1, inline(o)) for j, o in enumerate(q["opts"]))
        items.append('<li><fieldset data-a="%d"><legend>%s</legend>%s<p class="qx"><b></b>%s</p></fieldset></li>' % (q["a"], inline(q["q"]), opts, inline(q["why"])))
    return ('<section class="quiz" id="quiz" data-quiz data-good="%s" data-bad="%s" data-score="%s" data-pick="%s" data-check="%s" data-retry="%s"><h2>%s</h2><ol>%s</ol>'
            '<button type="button" class="btn qb">%s</button><p class="qres" role="status" aria-live="polite"></p>%s</section>'
            % (esc(good), esc(bad), esc(score), esc(pick), esc(chk), esc(retry), esc(t), "".join(items), esc(chk), shared_js("quiz", QUIZ_JS)))


def shared_js(name, js):
    """A script that is identical on many pages: one hashed file under /assets/js, loaded where the inline copy used to run."""
    rel = "assets/js/%s-%s.js" % (name, hashlib.md5(js.encode("utf-8")).hexdigest()[:12])
    if "/" + rel not in ALL_FILES:
        write(rel, js)
    return '<script src="/%s"></script>' % rel


def jsonld(objs):
    return "".join('<script type="application/ld+json">%s</script>' % json.dumps(o, ensure_ascii=False).replace("</", "<\\/") for o in objs)


def org_ld(lang=None):
    own = CHANNELS[CH_ID[lang]] if lang in CH_LANGS else None   # only the page language's own channel is exposed
    return {"@type": "Organization", "@id": BASE + "/#org", "name": SITE, "url": BASE + "/",
            "logo": {"@type": "ImageObject", "url": BASE + "/android-chrome-512x512.png"},
            "sameAs": ([yt_url(own)] if own and own["handle"] else []) + ([own["fb"]] if own and own["fb"] else [])}


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}


def crumbs_html(items):
    li = []
    for i, (n, u) in enumerate(items):
        if i == len(items) - 1:
            li.append('<li aria-current="page">%s</li>' % esc(n))
        else:
            li.append('<li><a href="%s">%s</a></li>' % (u, esc(n)))
    return '<nav class="breadcrumb" aria-label="Breadcrumb"><ol>%s</ol></nav>' % "".join(li)


FLAG = {l: LANGMETA[l][5] for l in ALL}


CUR_URL = [""]
USED_TITLES = {}


def fallback_url(l):
    path = re.sub(r"^/(vi|pt|de|fr)(?=/)", "", CUR_URL[0])
    if l not in FULL:
        return home_url(l)
    for pre, tgt in (("/guides/", "/guides/"), ("/resources/", "/resources/"), ("/topics/", "/topics/"), ("/tags/", "/topics/"), ("/tools/", "/tools/"), ("/search/", "/search/")):
        if path.startswith(pre):
            return PREFIX[l] + ("/apps/" if (tgt == "/tools/" and l in APPS_LANGS and path == "/tools/") else tgt)
    return home_url(l)



INSTALL = {"en": "Install app", "vi": "Cài đặt ứng dụng", "pt": "Instalar app", "de": "App installieren", "fr": "Installer l'app", "es": "Instalar app", "id": "Instal aplikasi",
           "hi": "ऐप इंस्टॉल करें", "ja": "アプリをインストール", "ko": "앱 설치", "ru": "Установить приложение", "tr": "Uygulamayı yükle", "it": "Installa l'app", "ar": "تثبيت التطبيق", "th": "ติดตั้งแอป"}
OFFLINE = {"en": ("You are offline", "This page is not available offline yet. Check your connection and try again."),
           "vi": ("Bạn đang ngoại tuyến", "Trang này chưa có sẵn khi ngoại tuyến. Hãy kiểm tra kết nối và thử lại."),
           "pt": ("Você está offline", "Esta página ainda não está disponível offline. Verifique sua conexão e tente novamente."),
           "de": ("Du bist offline", "Diese Seite ist offline noch nicht verfügbar. Prüfe deine Verbindung und versuche es erneut."),
           "fr": ("Tu es hors ligne", "Cette page n'est pas encore disponible hors ligne. Vérifie ta connexion et réessaie."),
           "es": ("Estás sin conexión", "Esta página aún no está disponible sin conexión. Revisa tu conexión e inténtalo de nuevo."),
           "id": ("Kamu sedang offline", "Halaman ini belum tersedia secara offline. Periksa koneksimu lalu coba lagi."),
           "hi": ("आप ऑफ़लाइन हैं", "यह पेज अभी ऑफ़लाइन उपलब्ध नहीं है। अपना कनेक्शन जाँचें और फिर कोशिश करें।"),
           "ja": ("オフラインです", "このページはまだオフラインでは利用できません。接続を確認してもう一度お試しください。"),
           "ko": ("오프라인 상태입니다", "이 페이지는 아직 오프라인에서 사용할 수 없습니다. 연결을 확인하고 다시 시도해 주세요."),
           "ru": ("Нет подключения", "Эта страница пока недоступна офлайн. Проверьте подключение и попробуйте снова."),
           "tr": ("Çevrimdışısınız", "Bu sayfa henüz çevrimdışı kullanılamıyor. Bağlantınızı kontrol edip tekrar deneyin."),
           "it": ("Sei offline", "Questa pagina non è ancora disponibile offline. Controlla la connessione e riprova."),
           "ar": ("أنت غير متصل بالإنترنت", "هذه الصفحة غير متاحة دون اتصال بعد. تحقق من اتصالك وحاول مرة أخرى."),
           "th": ("คุณออฟไลน์อยู่", "หน้านี้ยังไม่พร้อมใช้งานแบบออฟไลน์ ตรวจสอบการเชื่อมต่อแล้วลองอีกครั้ง")}
BNAV_ICONS = {"home": '<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>', "guides": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
              "tools": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-3 3-2.4-.6-.6-2.4z"/>', "res": '<path d="M12 3v12m0 0l-4-4m4 4l4-4"/><path d="M4 17v3h16v-3"/>',
              "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>'}


def bottom_nav(lang, active):
    s = STR[lang]
    items = [("home", home_url(lang), s["breadcrumb_home"]), ("guides", PREFIX[lang] + "/guides/", s["nav_guides"]), ("tools", tools_url(lang), s["nav_tools"]),
             ("res", PREFIX[lang] + "/resources/", s["nav_resources"]), ("search", PREFIX[lang] + "/search/", s["nav_search"])]
    li = "".join('<a href="%s"%s><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg><span>%s</span></a>'
                 % (u, ' aria-current="page"' if k == active or (k == "home" and active == "home") else "", BNAV_ICONS[k], esc(t)) for k, u, t in items)
    return '<nav class="bnav" aria-label="%s">%s</nav>' % (esc(s["nav_guides"]), li)


SW_JS = """const V='asg-%s',OFF=%s,SHELL=[...Object.values(OFF),'/favicon.svg','/img/logo-header-dark.svg','/img/logo-header-light.svg','/android-chrome-192x192.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
function trim(c){c.keys().then(k=>{if(k.length>80+SHELL.length)c.delete(k[SHELL.length]).then(()=>trim(c))})}
function put(r,x){if(x&&x.ok&&x.type==='basic'){const y=x.clone();caches.open(V).then(c=>{c.put(r,y);trim(c)})}return x}
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/adm'+'in')||u.pathname.startsWith('/account')||u.pathname==='/sw.js')return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(x=>put(r,x)).catch(()=>caches.match(r).then(m=>m||caches.match(OFF[u.pathname.split('/')[1]]||OFF.en))));return}
 if(/\\.(js|css|webmanifest|json)$/.test(u.pathname)){e.respondWith(caches.match(r).then(m=>{const f=fetch(r).then(x=>put(r,x)).catch(()=>m);return m||f}));return}
 if(/^\\/(img|assets|apps\\/assets)\\//.test(u.pathname)||/\\.(png|svg|ico|css)$/.test(u.pathname)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>put(r,x))))}});
"""
THEME_JS = ("(function(){var d=document.documentElement;function ap(t){d.setAttribute('data-theme',t);d.style.colorScheme=t;d.style.background=t==='light'?'#f6f8fc':'#0a0e1a';"
            "var m=document.querySelector('meta[name=theme-color]');if(m)m.setAttribute('content',t==='light'?'#f6f8fc':'#0a0e1a');var b=document.querySelector('.themebtn');if(b)b.setAttribute('aria-pressed',t==='light'?'true':'false')}"
            "ap(d.getAttribute('data-theme')==='light'?'light':'dark');document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.themebtn');if(!b)return;"
            "var t=d.getAttribute('data-theme')==='light'?'dark':'light';ap(t);try{localStorage.setItem('theme',t)}catch(x){}})})();")
PWA_JS = (THEME_JS + "if('serviceWorker' in navigator)addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})});"
          "var dp;addEventListener('beforeinstallprompt',function(e){e.preventDefault();dp=e;var b=document.querySelector('.install');if(b)b.hidden=false});"
          "document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.install');if(b&&dp){dp.prompt();dp=null;b.hidden=true}});"
          "document.addEventListener('keydown',function(e){var t=document.activeElement,n=t&&t.tagName;if(e.key!=='/'||e.ctrlKey||e.metaKey||e.altKey||/INPUT|TEXTAREA|SELECT/.test(n)||(t&&t.isContentEditable))return;var q=document.getElementById('q');if(q){e.preventDefault();q.focus();return}var a=document.querySelector('nav.main a[href$=\"/search/\"]');if(a){e.preventDefault();location.href=a.href}});")


def lang_items(cur, alt, flags=True, only=None):
    li = []
    for l in (only or ORDER):
        u = alt.get(l) or fallback_url(l)
        cur_attr = ' aria-current="true"' if l == cur else ""
        li.append('<li><a href="%s" hreflang="%s" lang="%s" data-lang="%s"%s>%s%s</a></li>' % (
            u, HREFLANG[l], HREFLANG[l], l, cur_attr, (FLAG[l] + " ") if flags else "", STR[l]["label"]))
    return "".join(li)


def lang_switch(cur, alt):
    """Dropdown (native <details>, works without JS): search box + region groups; every entry is a plain link to the matching page."""
    groups = ""
    for r in REGIONS:
        codes = [l for l in ORDER if LANGMETA[l][4] == r]
        if not codes:
            continue
        li = lang_items(cur, alt, True, codes)
        groups += '<li class="lh" role="presentation">%s</li>%s' % (esc(S(cur, "region_" + r)), li)
    return ('<details class="langsel"><summary aria-label="%s">\U0001F310 %s</summary><div class="lpanel"><input type="search" class="lsearch" placeholder="%s" aria-label="%s" autocomplete="off"><ul>%s</ul></div></details>'
            % (esc(S(cur, "lang_switch")), STR[cur]["label"], esc(S(cur, "lang_search_ph")), esc(S(cur, "lang_search_ph")), groups))


# Same text on every page (the per-language URLs are read from the hreflang links above it), so it ships as one cached file.
LANG_JS = ("(function(){var A={},S=%s,cur=document.documentElement.lang.split('-')[0];"
           "function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}"
           "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-lang]');if(a)ls('lang',a.getAttribute('data-lang'))});"
           "document.addEventListener('input',function(e){var i=e.target;if(!i.classList||!i.classList.contains('lsearch'))return;var q=i.value.trim().toLowerCase(),ul=i.parentNode.querySelector('ul');ul.querySelectorAll('li:not(.lh)').forEach(function(li){var a=li.firstChild;li.hidden=!!q&&(a.textContent+' '+a.getAttribute('hreflang')+' '+a.getAttribute('data-lang')).toLowerCase().indexOf(q)<0});ul.querySelectorAll('.lh').forEach(function(h){var n=h.nextElementSibling,v=false;while(n&&!n.classList.contains('lh')){if(!n.hidden)v=true;n=n.nextElementSibling}h.hidden=!v})});"
           "if(cur!=='en')return;var ua=navigator.userAgent||'';"
           "if(navigator.webdriver||/bot|crawl|spider|slurp|preview|facebookexternalhit|lighthouse|headless|google|yahoo|duckduck|baidu|yandex/i.test(ua))return;"
           "var L=navigator.languages&&navigator.languages.length?navigator.languages:(navigator.language?[navigator.language]:[]);"
           "if(!L.length||ls('lang'))return;"
           "try{if(document.referrer&&new URL(document.referrer).host===location.host)return}catch(e){}"
           "var t=null;for(var i=0;i<L.length;i++){var p=String(L[i]).toLowerCase().split('-')[0];if(p==='in')p='id';if(S.indexOf(p)>-1){t=p;break}}"
           "if(!t){try{var z=Intl.DateTimeFormat().resolvedOptions().timeZone||'',Z={'Asia/Ho_Chi_Minh':'vi','Asia/Saigon':'vi','America/Sao_Paulo':'pt','Europe/Lisbon':'pt','Europe/Berlin':'de','Europe/Vienna':'de','Europe/Zurich':'de','Europe/Paris':'fr','Europe/Madrid':'es','America/Mexico_City':'es','America/Bogota':'es','America/Argentina/Buenos_Aires':'es','Asia/Jakarta':'id','Asia/Kolkata':'hi','Asia/Calcutta':'hi','Asia/Tokyo':'ja','Asia/Seoul':'ko','Europe/Moscow':'ru','Europe/Istanbul':'tr','Europe/Rome':'it','Asia/Riyadh':'ar','Africa/Cairo':'ar','Asia/Dubai':'ar','Asia/Bangkok':'th'};t=Z[z]||null;if(S.indexOf(t)<0)t=null}catch(e){}}"
           "document.querySelectorAll('link[rel=alternate][hreflang]').forEach(function(l){var h=l.getAttribute('hreflang').split('-')[0];if(h!=='x')A[h]=new URL(l.href).pathname});"
           "if(t&&t!=='en'&&A[t])location.replace(A[t])})();")


def S(lang, key):
    """UI string with English fallback (stub languages only carry a few keys)."""
    return STR[lang].get(key) or STR["en"][key]


THEME_SVG = ('<svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
             '<svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>')


def theme_btn(lang):
    return '<button class="themebtn" type="button" aria-label="%s" aria-pressed="false" title="%s">%s</button>' % (esc(STR[lang]["theme_toggle"]), esc(STR[lang]["theme_toggle"]), THEME_SVG)


def header(lang, alt, active=""):
    s = STR[lang]
    nav = ""
    if lang in FULL:
        items = [("guides", PREFIX[lang] + "/guides/", s["nav_guides"]), ("res", PREFIX[lang] + "/resources/", s["nav_resources"]),
                 ("tools", tools_url(lang), s["nav_tools"]), ("about", page_url(lang, "about"), s["nav_about"]),
                 ("work", page_url(lang, "partnerships"), s["nav_work"]), ("search", PREFIX[lang] + "/search/", s["nav_search"])]
        nav = '<nav class="main" aria-label="Main">%s</nav>' % "".join(
            '<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if k == active else "", esc(t)) for k, u, t in items)
    return ('<header class="site"><div class="wrap"><a class="brand" href="%s" aria-label="AI Step Guide"><img class="lg-d" src="/img/logo-header-dark.svg" width="182" height="34" alt="AI Step Guide"><img class="lg-l" src="/img/logo-header-light.svg" width="182" height="34" alt="" aria-hidden="true" loading="lazy"></a>%s%s</div></header>'
            % (home_url(lang), nav, ('<span class="av-slot" data-av-nav></span>' if ACCT_ON and lang in FULL else "") + theme_btn(lang) + lang_switch(lang, alt) + '<button class="install" type="button" hidden>%s</button>' % esc(INSTALL.get(lang, INSTALL["en"]))))


FOOT_ALT = {}
ADMIN_LABEL = {"en": "Admin", "vi": "Quản trị", "pt": "Administração", "de": "Verwaltung", "fr": "Administration", "es": "Administración", "id": "Admin", "hi": "एडमिन", "ja": "管理", "ko": "관리자", "ru": "Админ", "tr": "Yönetim", "it": "Amministrazione", "ar": "الإدارة", "th": "ผู้ดูแล"}
LEGAL_IDS = ["privacy", "terms", "cookies", "affiliate", "ai", "disclaimer", "dmca", "imprint", "accessibility"]
PH = {
    "en": {"operator": "[Operator name: to be completed]", "country": "[Country or region: to be completed]", "governing_law": "[Governing law and courts: to be completed]",
           "contact": "our contact form (coming soon) or the channel pages listed on the Imprint page"},
    "pt": {"operator": "[Nome do responsável: a preencher]", "country": "[País ou região: a preencher]", "governing_law": "[Lei aplicável e foro: a preencher]",
           "contact": "nosso formulário de contato (em breve) ou as páginas dos canais listadas na página Informações do editor"},
    "de": {"operator": "[Name des Betreibers: wird ergänzt]", "country": "[Land oder Region: wird ergänzt]", "governing_law": "[Anwendbares Recht und Gerichtsstand: wird ergänzt]",
           "contact": "unser Kontaktformular (in Kürze) oder die auf der Impressum-Seite genannten Kanalseiten"},
    "fr": {"operator": "[Nom de l'éditeur : à compléter]", "country": "[Pays ou région : à compléter]", "governing_law": "[Droit applicable et juridiction : à compléter]",
           "contact": "notre formulaire de contact (bientôt) ou les pages des chaînes indiquées sur la page Mentions légales"},
    "vi": {"operator": "[Tên chủ sở hữu/đơn vị vận hành: sẽ bổ sung]", "country": "[Quốc gia hoặc khu vực: sẽ bổ sung]", "governing_law": "[Luật áp dụng và tòa án: sẽ bổ sung]",
           "contact": "biểu mẫu liên hệ (sắp ra mắt) hoặc các trang kênh nêu ở trang Thông tin nhà xuất bản"}}


ALIAS = {"partnerships": "partners", "affiliate": "partners", "dmca": "legal", "privacy": "legal", "terms": "legal", "cookies": "legal"}


def cfg_lang(key, lang):
    v = CFG.get(key)
    if isinstance(v, dict):
        return v.get(lang) or v.get("default") or ""
    return v or ""


def fill_placeholders(text, lang, page_id=""):
    for k in ("operator", "country", "governing_law"):
        text = text.replace("{{%s}}" % k, cfg_lang(k, lang) or PH.get(lang, PH["en"])[k])
    mail = CFG.get("contact_email", "")
    if mail:
        local, _, dom = mail.partition("@")
        contact = "%s@%s" % (ALIAS.get(page_id, local), dom)
    else:
        contact = PH.get(lang, PH["en"])["contact"]
    return text.replace("{{contact}}", contact)


FORM_T = {
    "en": {"h": "Send us a message", "name": "Name", "email": "Email", "topic": "Topic", "subject": "Subject", "message": "Message", "send": "Send", "t_general": "General", "t_partners": "Partnership / sponsorship", "t_press": "Press", "t_legal": "Legal / privacy / copyright", "ok": "Thanks! Your message was sent. We usually reply within 2–3 days.", "err": "Could not send. Please check the fields and try again, or write to the address below.", "rate": "Too many messages. Please try again later.", "captcha": "Please complete the verification.", "privacy": "We only use your name, email and message to reply to you.", "or": "Or write to"},
    "vi": {"h": "Gửi tin nhắn cho chúng tôi", "name": "Họ tên", "email": "Email", "topic": "Chủ đề", "subject": "Tiêu đề", "message": "Nội dung", "send": "Gửi", "t_general": "Chung", "t_partners": "Hợp tác / tài trợ", "t_press": "Báo chí", "t_legal": "Pháp lý / quyền riêng tư / bản quyền", "ok": "Cảm ơn bạn! Tin nhắn đã được gửi. Chúng tôi thường phản hồi trong 2–3 ngày.", "err": "Không gửi được. Vui lòng kiểm tra lại hoặc viết thư tới địa chỉ bên dưới.", "rate": "Bạn gửi quá nhiều. Vui lòng thử lại sau.", "captcha": "Vui lòng hoàn tất xác minh.", "privacy": "Chúng tôi chỉ dùng họ tên, email và nội dung để phản hồi bạn.", "or": "Hoặc viết thư tới"},
    "pt": {"h": "Envie uma mensagem", "name": "Nome", "email": "E-mail", "topic": "Assunto", "subject": "Título", "message": "Mensagem", "send": "Enviar", "t_general": "Geral", "t_partners": "Parceria / patrocínio", "t_press": "Imprensa", "t_legal": "Jurídico / privacidade / direitos autorais", "ok": "Obrigado! Sua mensagem foi enviada. Respondemos em 2–3 dias.", "err": "Não foi possível enviar. Verifique os campos ou escreva para o endereço abaixo.", "rate": "Muitas mensagens. Tente novamente mais tarde.", "captcha": "Conclua a verificação.", "privacy": "Usamos seu nome, e-mail e mensagem apenas para responder.", "or": "Ou escreva para"},
    "de": {"h": "Schreib uns", "name": "Name", "email": "E-Mail", "topic": "Thema", "subject": "Betreff", "message": "Nachricht", "send": "Senden", "t_general": "Allgemein", "t_partners": "Kooperation / Sponsoring", "t_press": "Presse", "t_legal": "Recht / Datenschutz / Urheberrecht", "ok": "Danke! Deine Nachricht wurde gesendet. Wir antworten meist in 2–3 Tagen.", "err": "Senden fehlgeschlagen. Bitte Felder prüfen oder an die Adresse unten schreiben.", "rate": "Zu viele Nachrichten. Bitte später erneut versuchen.", "captcha": "Bitte die Verifizierung abschließen.", "privacy": "Wir nutzen Name, E-Mail und Nachricht nur, um dir zu antworten.", "or": "Oder schreib an"},
    "fr": {"h": "Écris-nous", "name": "Nom", "email": "E-mail", "topic": "Sujet", "subject": "Objet", "message": "Message", "send": "Envoyer", "t_general": "Général", "t_partners": "Partenariat / sponsoring", "t_press": "Presse", "t_legal": "Juridique / confidentialité / droits d'auteur", "ok": "Merci ! Ton message a été envoyé. Nous répondons généralement sous 2–3 jours.", "err": "Envoi impossible. Vérifie les champs ou écris à l'adresse ci-dessous.", "rate": "Trop de messages. Réessaie plus tard.", "captcha": "Termine la vérification.", "privacy": "Nous utilisons ton nom, ton e-mail et ton message uniquement pour te répondre.", "or": "Ou écris à"}}


def contact_form(lang, page_id):
    t = STR[lang].get("form") or FORM_T.get(lang) or FORM_T["en"]
    mail = CFG.get("contact_email", "")
    if not mail:
        return "", ""
    local, _, dom = mail.partition("@")
    addr = "%s@%s" % (ALIAS.get(page_id, local), dom)
    sel = "partners" if page_id == "partnerships" else "general"
    opts = "".join('<option value="%s"%s>%s</option>' % (v, " selected" if v == sel else "", esc(t["t_" + v])) for v in ("general", "partners", "press", "legal"))
    form = ('<section class="cform" id="contact-form-box"><h2 id="form">%s</h2><form id="contact-form" novalidate>'
            '<label>%s<input name="name" required maxlength="100" autocomplete="name"></label>'
            '<label>%s<input name="email" type="email" required maxlength="200" autocomplete="email"></label>'
            '<label>%s<select name="topic">%s</select></label>'
            '<label>%s<input name="subject" maxlength="150"></label>'
            '<label class="wide">%s<textarea name="message" required minlength="10" maxlength="5000" rows="6"></textarea></label>'
            '<input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" class="vh">'
            '<div class="cf-turnstile" data-sitekey="%s" data-theme="dark"></div>'
            '<button class="btn primary" type="submit">%s</button><p id="contact-status" role="status" aria-live="polite"></p></form>'
            '<p class="meta">%s</p><p>%s <strong>%s</strong></p></section>'
            % (esc(t["h"]), esc(t["name"]), esc(t["email"]), esc(t["topic"]), opts, esc(t["subject"]), esc(t["message"]), CFG["turnstile_sitekey"], esc(t["send"]), esc(t["privacy"]), esc(t["or"]), esc(addr)))
    js = ("(function(){var T=%s,E=%s,f=document.getElementById('contact-form'),st=document.getElementById('contact-status');"
          "f.addEventListener('submit',function(ev){ev.preventDefault();var fd=new FormData(f),tok=fd.get('cf-turnstile-response');if(!tok){st.textContent=T.captcha;return}"
          "var b=f.querySelector('button');b.disabled=true;"
          "fetch(E,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:fd.get('name'),email:fd.get('email'),topic:fd.get('topic'),subject:fd.get('subject'),message:fd.get('message'),website:fd.get('website'),lang:%s,token:tok})})"
          ".then(function(r){return r.json().catch(function(){return{}})}).then(function(j){if(j.ok){st.textContent=T.ok;f.reset()}else st.textContent=j.error==='rate'?T.rate:j.error==='captcha'?T.captcha:T.err})"
          ".catch(function(){st.textContent=T.err}).then(function(){b.disabled=false;if(window.turnstile)window.turnstile.reset()})})})();"
          % (json.dumps({k: t[k] for k in ("ok", "err", "rate", "captcha")}, ensure_ascii=False), json.dumps(CFG["contact_endpoint"]), json.dumps(lang)))
    return form, '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script><script>%s</script>' % js


def footer(lang):
    s = STR[lang]
    lg = s if lang in FULL else STR["en"]
    L = lang if lang in FULL else "en"
    explore = [(PREFIX[L] + "/guides/", lg["nav_guides"]), (PREFIX[L] + "/topics/", lg["nav_topics"]), (PREFIX[L] + "/resources/", lg["nav_resources"]),
               (tools_url(L), lg["nav_tools"]), (page_url(L, "about"), lg["nav_about"]), (page_url(L, "about") + "#" + lg["how_anchor"], lg["how"]),
               (PREFIX[L] + "/mine/", MINE_STR.get(L, MINE_STR["en"])["mi"]), (page_url(L, "partnerships"), lg["nav_work"]), (page_url(L, "contact"), lg["contact"]), (PREFIX[L] + "/feed.xml", lg["rss"])]
    legal = []
    for pid in LEGAL_IDS:
        pg = DATA[L]["page"].get(pid)
        if pg:
            legal.append((pg["url"], (pg.get("short") or pg["title"]) + ("" if lang in FULL else " (EN)")))
    oc, has = own_ch(lang)
    chs = "".join("<li>%s</li>" % x for x in re.findall(r"<a .*?</a>", ch_links(oc, lg))).replace(esc(oc["name"]) + " · ", "") if has else ""
    ul = lambda it: "<ul>%s</ul>" % "".join('<li><a href="%s">%s</a></li>' % (u, esc(t)) for u, t in it)
    cols = '<div><h2>%s</h2><p>%s</p></div>' % (SITE, esc(lg["footer_about"]))
    cols += "<div><h2>%s</h2>%s</div>" % (esc(lg["footer_explore"]), ul(explore))
    cols += "<div><h2>%s</h2>%s</div>" % (esc(lg["footer_legal"]), ul(legal))
    if chs:   # only the page language's own channel is ever shown
        cols += "<div><h2>%s</h2><ul>%s</ul></div>" % (esc(lg["footer_channels"]), chs)
    return ('<footer class="site"><div class="wrap"><div class="cols">%s</div><ul class="langs foot" aria-label="%s">%s</ul><p class="copy">&copy; %d %s. %s</p></div></footer>'
            % (cols, esc(S(lang, "lang_switch")), lang_items(lang, FOOT_ALT, False), datetime.now().year, SITE, esc(lg["copyright"])))


def meta_title(title, seo_title=None, full_title=None):
    def cap(t):
        return t if len(t) <= 60 else t[:58].rsplit(" ", 1)[0].rstrip(" ,;:.-(|") + "…"
    if full_title:
        return cap(full_title)
    if seo_title:
        return cap(seo_title)
    t = "%s | %s" % (title, SITE)
    return t if len(t) <= 60 else cap(title)


def unfinished(p):
    """Legal page that still has placeholders: published for visitors, kept out of the index."""
    return bool(re.search(r"\[(PLATZHALTER|À COMPLÉTER)", p["body"]))


@functools.lru_cache(maxsize=None)
def unfinished_urls():
    return frozenset(p["url"] for l in FULL for p in DATA[l]["page"].values() if unfinished(p))


def render(lang, url, title, desc, body, alt=None, ld=None, og_type="website", active="", noindex=False, full_title=None, lastmod=None,
           feed=True, img=None, scripts="", seo_title=None, extra_css=""):
    alt = dict(alt or {})
    alt.setdefault(lang, url)
    if re.search(r"/resources(/|$)", url):   # resources outside the core languages: noindex until they have impressions; hreflang only between indexable pages
        if not tool_res_indexable(url):
            noindex, alt = True, {lang: url}
        else:
            alt = {l_: u_ for l_, u_ in alt.items() if tool_res_indexable(u_)}
    FOOT_ALT.clear(); FOOT_ALT.update(alt)
    CUR_URL[0] = url
    s = STR[lang]
    body, _ls = listen_inject(lang, url, body)
    scripts = scripts + _ls
    ft = meta_title(title, seo_title, full_title)
    if not noindex:
        prev = USED_TITLES.setdefault(ft, url)
        if prev != url:   # identical <title> on another URL (e.g. same word in two languages): make it unique with the language name
            ft = "%s (%s)" % (ft[:48], STR[lang]["label"])
            USED_TITLES[ft] = url
    if len(desc) > 155:
        desc = desc[:154].rsplit(" ", 1)[0].rstrip(" ,;:.-") + "…"
    canon = BASE + url
    imgu = img if (img or "").startswith("https://") else BASE + (img or "/img/og-default.png")
    full_alt = alt   # the language switcher keeps every version; hreflang/sitemap only the indexable ones
    alt = {l: u for l, u in alt.items() if u == url or u not in unfinished_urls()}
    hl = ""
    if url not in unfinished_urls() and (len(alt) > 1 or not noindex):   # single-language pages still get a self link + x-default
        for l in ORDER:
            if l in alt:
                hl += '<link rel="alternate" hreflang="%s" href="%s%s">' % (HREFLANG[l], BASE, alt[l])
        hl += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, alt.get("en", alt[lang]))
    og = "".join('<meta property="%s" content="%s">' % (k, esc(v)) for k, v in [
        ("og:title", ft), ("og:description", desc), ("og:url", canon), ("og:type", og_type), ("og:site_name", SITE),
        ("og:locale", s["locale"]), ("og:image", imgu), ("og:image:width", "1200"), ("og:image:height", "630")])
    tw = "".join('<meta name="twitter:%s" content="%s">' % (k, esc(v)) for k, v in [
        ("card", "summary_large_image"), ("title", ft), ("description", desc), ("image", (BASE + "/img/twitter-card.png") if not img else imgu)])
    feedl = ('<link rel="alternate" type="application/rss+xml" title="%s" href="%s%s/feed.xml">' % (esc(SITE), BASE, PREFIX[lang])) if feed and lang in FULL else ""
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    doc = ('<!doctype html><html lang="%s"%s><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="AI Step Guide"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'
           '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">%s%s%s%s'
           '<meta name="theme-color" content="#0a0e1a"><meta name="color-scheme" content="dark"><script>(function(){var t=\'dark\';try{if(localStorage.getItem(\'theme\')===\'light\')t=\'light\'}catch(e){}var d=document.documentElement;d.setAttribute(\'data-theme\',t);d.style.colorScheme=t;d.style.background=t===\'light\'?\'#f6f8fc\':\'#0a0e1a\';var m=document.querySelector(\'meta[name=theme-color]\');if(m)m.setAttribute(\'content\',t===\'light\'?\'#f6f8fc\':\'#0a0e1a\')})();</script><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32"><link rel="icon" href="/favicon-16.png" type="image/png" sizes="16x16">'
           '<link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="mask-icon" href="/safari-pinned-tab.svg" color="#00f3ff"><link rel="manifest" href="/site.webmanifest"><meta name="msapplication-config" content="/browserconfig.xml">%s%s%s%s%s</head>'
           '<body><a class="skip" href="#main">%s</a>%s<main id="main"><div class="wrap">%s</div></main>%s%s%s<script>%s</script>%s</body></html>'
           % (s["html_lang"], (' dir="rtl"' if DIR.get(lang) == "rtl" else "") + ((' data-av-privacy="%s" data-av-cookies="%s" data-av-account="%s/account/"' % (page_url(lang, "privacy"), page_url(lang, "cookies"), PREFIX[lang])) if ACCT_ON else ""), esc(ft), esc(desc), canon, robots, hl, og, tw, CSS_LINK, ("<style>%s</style>" % extra_css) if extra_css else "", feedl, jsonld(ld or []), shared_js("lang", LANG_JS % json.dumps(FULL)) if not noindex else '',
              esc(S(lang, "skip")), header(lang, full_alt, active), body, footer(lang), bottom_nav(lang, active or ("home" if url == home_url(lang) else "")), scripts + (ACCT_TAG if ACCT_ON else "") + '<script defer src="%s"></script>' % MINE_SRC[lang][0], PWA_JS, BEACON + (consent_html(lang) if not noindex else "")))
    doc = re.sub(r'href="(/(?:favicon\.ico|favicon\.svg|favicon-\d+\.png|apple-touch-icon\.png|safari-pinned-tab\.svg|site\.webmanifest))"', lambda m: 'href="%s?v=%s"' % (m.group(1), ICON_V), doc)   # cache-busting for icons
    write(url.rstrip("/") + "/index.html" if url.endswith("/") else url, doc)
    if not noindex:
        SITEMAP.append((url, lastmod or "", alt))   # empty = derived in build_seo, never "today"


# ---------------------------------------------------------------- figures (self-drawn SVG, no external assets)
SVGF = "system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif"


def _cjk(c):
    return ord(c) >= 0x2E80


def _glued(w, k):   # True when w must not be cut before index k: a mark / Thai following vowel, or right after a Thai leading vowel
    return 0 < k < len(w) and (unicodedata.category(w[k])[0] == "M" or w[k] in "\u0e30\u0e32\u0e33\u0e45" or "\u0e40" <= w[k - 1] <= "\u0e44" or w[k - 1] == "\u094d")


def thai_wrap(text, n):
    """Lines of <= n units cut between Thai words (ICU); a single word longer than a line is cut between letters."""
    out, cur = [], ""
    for w in art.thai_words(text):
        if cur.strip() and art._units(cur + w) > n:
            out.append(cur.strip()); cur = ""
        cur += w
        while art._units(cur) > n:
            k = len(cur) - 1
            while k > 1 and (art._units(cur[:k]) > n or _glued(cur, k)):
                k -= 1
            out.append(cur[:k].strip()); cur = cur[k:]
    if cur.strip():
        out.append(cur.strip())
    return out or [""]


def wrap(text, n, maxlines=None):
    out, cur = [], ""
    if art.is_thai(text):
        out = thai_wrap(text, n)
        if maxlines and len(out) > maxlines:
            out = out[:maxlines]; out[-1] = out[-1][:-1] + "…"
        return out
    if len(text.split()) == 1 and any(_cjk(c) for c in text):   # no spaces (ja/zh/th): wrap by character width
        wd = 0.0
        for c in text:
            w = 1.8 if _cjk(c) else 1.0
            if wd + w > n and cur:
                k = len(cur)
                while k > 1 and _glued(cur + c, k):
                    k -= 1
                out.append(cur[:k]); cur = cur[k:]; wd = _tw(cur)
            cur += c; wd += w
        if cur:
            out.append(cur)
        if maxlines and len(out) > maxlines:
            out = out[:maxlines]; out[-1] = out[-1][:-1] + "…"
        return out
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        out.append(cur)
    if maxlines and len(out) > maxlines:
        out = out[:maxlines]
        out[-1] = out[-1].rstrip(".,;:") + "…"
    return out


def tsp(lines, x, y, size, lh, fill, anchor="start", weight="400"):
    extra = ('' if anchor == "start" else ' text-anchor="%s"' % anchor) + ('' if weight == "400" else ' font-weight="%s"' % weight)
    return "".join('<text x="%d" y="%d" font-size="%d" fill="%s"%s font-family="%s">%s</text>' % (
        x, y + i * lh, size, fill, extra, SVGF, esc(t, quote=False)) for i, t in enumerate(lines))


def svg_wrap(w, h, inner, label):
    inner = inner.replace(' font-family="%s"' % SVGF, "")   # set once on the root: figures are many, bytes count
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="%s" role="img" aria-label="%s">'
            '<rect width="%d" height="%d" rx="16" fill="#0e162a"/><rect x="1" y="1" width="%d" height="%d" rx="15" fill="none" stroke="#1c2a4a" stroke-width="2"/>%s</svg>'
            % (w, h, w, h, SVGF, esc(label), w, h, w - 2, h - 2, inner)), (w, h)


def _tw(s):   # text width in "latin char" units (CJK/Hangul/Thai-wide ≈ 1.8)
    return sum(1.8 if _cjk(c) else 1.0 for c in s)


def _lh(lh, size, lines):   # Devanagari/Thai/Arabic glyph boxes are taller than Latin: wider line spacing, else lines collide
    tall = any("\u0600" <= c <= "\u097f" or "\u0e00" <= c <= "\u0e7f" for l in lines for c in l)
    return max(lh, int(size * 1.6 + .5)) if tall else lh


def flow_wrap(text, n):
    """Wrap to lines of <= n units; never lets a token overflow (long German/Russian words, Thai/CJK runs are split by character)."""
    if art.is_thai(text):
        return thai_wrap(text, n)
    out, cur = [], ""
    for w in text.split():
        while _tw(w) > n:                           # token wider than the box: hard split
            room = n - (_tw(cur) + 1 if cur else 0)
            if room < 3:
                out.append(cur); cur = ""; room = n
            k, wd = 0, 0.0
            while k < len(w) and wd + _tw(w[k]) <= room - (0 if _cjk(w[k]) else 1):
                wd += _tw(w[k]); k += 1
            k = max(k, 1)
            while k > 1 and _glued(w, k):
                k -= 1
            piece = w[:k] + ("" if _cjk(w[k - 1]) or "\u0e00" <= w[k - 1] <= "\u0e7f" else "-")
            cur = (cur + " " + piece).strip(); out.append(cur); cur = ""; w = w[k:]
        if cur and _tw(cur) + 1 + _tw(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        out.append(cur)
    return out or [""]


FLOW_FS, FLOW_LH, FLOW_CW = 14, 18, 0.6    # font px, line height, avg char width / font size (safe for Latin/Cyrillic)


def _card(x, y, w, h, stroke="#243052", fill="#121a30", r=14, sw=1.5):
    return '<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="%d" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, r, fill, stroke, sw)


def _tint(x, y, w, h, color, op=".14", r=14):
    return '<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="%d" fill="%s" fill-opacity="%s"/>' % (x, y, w, h, r, color, op)


def _node(cx, cy, num, color, last=False):
    """numbered stop on the process rail: halo + solid disc"""
    return ('<circle cx="%.0f" cy="%.0f" r="23" fill="%s" fill-opacity=".18"/><circle cx="%.0f" cy="%.0f" r="16" fill="%s"/>' % (cx, cy, color, cx, cy, color)
            + tsp([str(num)], int(cx), int(cy) + 5, 15, 16, "#04121a", "middle", "800"))


def svg_flow(steps, color, label):
    """Process rail (>600 px): numbered stops joined by a line, one card under each stop."""
    W, per = 760, 4 if len(steps) > 5 else 5
    rows = [steps[i:i + per] for i in range(0, len(steps), per)]
    gap, pad = 12, 20
    cols = min(per, len(steps))
    bw = (W - pad * 2 - gap * (cols - 1)) / cols
    n = max(6, int((bw - 20) / (15 * FLOW_CW)))
    wrapped = [[flow_wrap(t, n) for t in row] for row in rows]
    rh = [max(len(l) for l in r) * 20 + 34 for r in wrapped]
    H = pad * 2 + sum(58 + h for h in rh) + (len(rows) - 1) * 18
    parts, y = [], pad
    for r, row in enumerate(rows):
        cy = y + 24
        x0, x1 = pad + bw / 2, pad + (len(row) - 1) * (bw + gap) + bw / 2
        parts.append('<path d="M%.0f %d H%.0f" stroke="%s" stroke-opacity=".45" stroke-width="4" stroke-linecap="round"/>' % (x0, cy, x1, color))
        for i, lines in enumerate(wrapped[r]):
            x = pad + i * (bw + gap)
            k = r * per + i
            parts.append('<path d="M%.0f %d v14" stroke="%s" stroke-opacity=".45" stroke-width="3"/>' % (x + bw / 2, cy + 20, color))
            parts.append(_card(x, y + 58, bw, rh[r], color if k in (0, len(steps) - 1) else "#243052"))
            parts.append(_tint(x + bw / 2 - 18, y + 66, 36, 4, color, "1", 2))
            ty = y + 58 + rh[r] // 2 - (len(lines) - 1) * 10 + 9
            parts.append(tsp(lines, int(x + bw / 2), ty, 15, 20, "#e8edf8", "middle", "600"))
            parts.append(_node(x + bw / 2, cy, k + 1, color))
        y += 58 + rh[r] + 18
    return svg_wrap(W, H, "".join(parts), label)


def svg_flow_v(steps, color, label):
    """Timeline for narrow screens (<=600 px): rail on the left, one card per step."""
    W, pad, gap, bx = 360, 14, 12, 62
    bw = W - bx - pad
    n = max(8, int((bw - 28) / (15 * FLOW_CW)))
    wrapped = [flow_wrap(t, n) for t in steps]
    hs = [max(52, len(l) * 20 + 26) for l in wrapped]
    H = pad * 2 + sum(hs) + gap * (len(steps) - 1)
    mids, y = [], pad
    for h in hs:
        mids.append(y + h // 2)
        y += h + gap
    parts = ['<path d="M32 %d V%d" stroke="%s" stroke-opacity=".45" stroke-width="4" stroke-linecap="round"/>' % (mids[0], mids[-1], color)]
    y = pad
    for i, lines in enumerate(wrapped):
        h = hs[i]
        parts.append(_card(bx, y, bw, h, color if i in (0, len(steps) - 1) else "#243052"))
        parts.append(tsp(lines, bx + 14, mids[i] - (len(lines) - 1) * 10 + 5, 15, 20, "#e8edf8", "start", "600"))
        parts.append(_node(32, mids[i], i + 1, color))
        y += h + gap
    return svg_wrap(W, H, "".join(parts), label)


def svg_glance(items, color, label, W=760):
    """'At a glance' fact cards: key on a tinted band, value large. W=360 stacks them for phones."""
    pad, gap = 16, 12
    lh = _lh(22, 17, [v for _, v in items])
    cols = 1 if W < 600 else len(items)
    bw = (W - pad * 2 - gap * (cols - 1)) / cols
    kl = [flow_wrap(k.upper(), max(6, int((bw - 28) / (12 * 0.7)))) for k, _ in items]
    vl = [flow_wrap(v, max(6, int((bw - 28) / (17 * FLOW_CW)))) for _, v in items]
    band = [len(x) * 16 + 20 for x in kl]
    if cols > 1:
        band = [max(band)] * len(items)
    hs = [band[i] + len(vl[i]) * lh + 24 for i in range(len(items))]
    if cols > 1:
        hs = [max(hs)] * len(items)
    parts, y = [], pad
    for i in range(len(items)):
        x = pad + (i % cols) * (bw + gap)
        parts.append(_card(x, y, bw, hs[i]))
        parts.append(_tint(x + 1, y + 1, bw - 2, band[i], color, ".16", 13))
        parts.append(tsp(kl[i], int(x + 14), y + 24, 12, 16, color, "start", "700"))
        parts.append(tsp(vl[i], int(x + 14), y + band[i] + 28, 17, lh, "#e8edf8", "start", "700"))
        if cols == 1:
            y += hs[i] + gap
    H = y - gap + pad if cols == 1 else pad * 2 + hs[0]
    return svg_wrap(W, H, "".join(parts), label)


def svg_take(title, bullets, color, label, W=760):
    """Takeaways as a checklist: one row card per point with a tick badge."""
    pad, lh, tx = 16, 22, 60
    rows = [flow_wrap(b, int((W - pad * 2 - tx - 8) / (15 * FLOW_CW))) for b in bullets[:5]]
    head = flow_wrap(title, int((W - pad * 2) / (19 * FLOW_CW)))
    hs = [max(52, len(r) * lh + 24) for r in rows]
    hlh = _lh(24, 19, head)
    top = pad + len(head) * hlh + 14
    H = top + sum(hs) + 10 * (len(rows) - 1) + pad
    parts = [tsp(head, pad, pad + 20, 19, hlh, color, "start", "800")]
    y = top
    for r, h in zip(rows, hs):
        mid = y + h // 2
        parts.append(_card(pad, y, W - pad * 2, h))
        parts.append(_tint(pad + 12, mid - 16, 32, 32, color, ".18", 9))
        parts.append('<path d="M%d %d l5 5 l10 -11" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (pad + 20, mid, color))
        parts.append(tsp(r, pad + tx, mid - (len(r) - 1) * lh // 2 + 5, 15, lh, "#e8edf8"))
        y += h + 10
    return svg_wrap(W, H, "".join(parts), label)


def svg_rtl(svg):
    """mirror a figure's layout for right-to-left pages; ticks keep their shape, text runs right-to-left"""
    W = float(re.search(r'viewBox="0 0 (\d+)', svg).group(1))
    num = lambda v: "%d" % round(v)
    svg = re.sub(r'<rect x="(\d+)" y="(\d+)" width="(\d+)"', lambda m: '<rect x="%s" y="%s" width="%s"' % (num(W - int(m[1]) - int(m[3])), m[2], m[3]), svg)
    svg = re.sub(r'<circle cx="(\d+)"', lambda m: '<circle cx="%s"' % num(W - int(m[1])), svg)

    def path(m):
        d = m[1]
        if d.endswith("l5 5 l10 -11"):
            return 'd="%s"' % re.sub(r"^M(\d+)", lambda k: "M" + num(W - int(k[1]) - 15), d)
        return 'd="%s"' % re.sub(r"([MH])(\d+)", lambda k: k[1] + num(W - int(k[2])), d)

    svg = re.sub(r'd="([^"]+)"', path, svg)
    svg = re.sub(r"(<text[^>]*>)([^<]*)", lambda m: m[1] + re.sub(r"(?<![\w/])/(?=[a-z])", "\u200e/", m[2]), svg)   # keep /commands readable
    return re.sub(r'<text x="(\d+)"', lambda m: '<text direction="rtl" x="%s"' % num(W - int(m[1])), svg)


def _hv(s):   # content hash for cache busting (/img/fig is cached 7 days)
    return hashlib.md5(s.encode("utf-8")).hexdigest()[:8]


def fig_html(lang, slug, n, svg, size, alt, cap, narrow=None):
    """narrow = (svg, size): stacked variant served at <=600 px via <picture>."""
    if DIR.get(lang) == "rtl":
        svg = svg_rtl(svg)
        narrow = narrow and (svg_rtl(narrow[0]), narrow[1])
    write("img/fig/%s-%s-%d.svg" % (lang, slug, n), svg)
    src = ""
    if narrow:
        write("img/fig/%s-%s-%dv.svg" % (lang, slug, n), narrow[0])
        src = '<source media="(max-width:600px)" srcset="/img/fig/%s-%s-%dv.svg?v=%s" width="%d" height="%d">' % (lang, slug, n, _hv(narrow[0]), narrow[1][0], narrow[1][1])
    img = ('<img src="/img/fig/%s-%s-%d.svg?v=%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">' % (lang, slug, n, _hv(svg), size[0], size[1], esc(alt)))
    return '<figure class="fig">%s<figcaption>%s</figcaption></figure>' % (("<picture>%s%s</picture>" % (src, img)) if src else img, esc(cap))


# ---------------------------------------------------------------- guide images v2 (real screenshots; scripts/guide_shots.mjs on CI)
_GMEDIA = {}
MEDIA_BASE = os.environ.get("MEDIA_BASE", "https://media.aistepguide.com")   # Cloudflare Pages (media-deploy.yml); "" = copy into public/ (old pilot mode)


def guide_media(lang, slug):
    """meta.json of site/static/guides/<lang>-<slug>/ (copied once to /img/g/...), or None"""
    k = "%s-%s" % (lang, slug)
    if k not in _GMEDIA:
        src = os.path.join(ROOT, "static", "guides", k)
        mp = os.path.join(src, "meta.json")
        _GMEDIA[k] = None
        if os.path.exists(mp):
            m = json.load(open(mp, encoding="utf-8"))
            if not MEDIA_BASE:
                os.makedirs(os.path.join(OUT, "img", "g", k), exist_ok=True)
                for fn in os.listdir(src):
                    if fn.endswith((".avif", ".webp", ".jpg")):
                        shutil.copy(os.path.join(src, fn), os.path.join(OUT, "img", "g", k, fn))
                        ALL_FILES.add("/img/g/%s/%s" % (k, fn))
            m["base"] = "%s/img/g/%s/" % (MEDIA_BASE, k)
            _GMEDIA[k] = m
    return _GMEDIA[k]


def picture(base, stem, widths, w, h, alt, sizes, eager=False):
    ss = lambda ext: ", ".join("%s%s-%d.%s %dw" % (base, stem, x, ext, x) for x in widths)
    big = widths[-1]
    return ('<picture><source type="image/avif" srcset="%s" sizes="%s"><img src="%s%s-%d.webp" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" %s decoding="async"></picture>'
            % (ss("avif"), sizes, base, stem, big, ss("webp"), sizes, w, h, esc(alt), 'fetchpriority="high"' if eager else 'loading="lazy"'))


def shot_fig(gm, n, cap_word, lang):
    sh = next((x for x in gm["shots"] if x["n"] == n), None)
    if not sh:
        return ""
    w = sh["widths"][-1]
    h = round(sh["h"] * w / sh["w"])
    cap = '%s &middot; %s: <a href="%s" rel="noopener" target="_blank">%s</a>, %s' % (esc(sh["alt"]), esc(cap_word), esc(sh["url"]), esc(sh["src"]), time_tag(gm["captured"][:10], lang))
    return '<figure class="fig shot">%s<figcaption>%s</figcaption></figure>' % (
        picture(gm["base"], "shot-%d" % n, sh["widths"], w, h, sh["alt"], "(max-width:760px) 100vw, 720px"), cap)


# ---------------------------------------------------------------- contextual internal links
def inject_links(text, lang, self_id, cap=9):
    existing = set(re.findall(r"\]\((/[^)\s#]+)\)", text))
    lines = text.split("\n")
    fence = False
    have = len(existing)
    for tid, tart in list(DATA[lang]["article"].items()):
        tdata = tart["_m"]
        if have >= cap:
            break
        if tid == self_id:
            continue
        url = tart["url"]
        if url in existing:
            continue
        done = False
        for anchor in tdata["anchors"]:
            pat = re.compile(r"(?<![\w/-])(%s)(?![\w-])" % re.escape(anchor), re.I)
            fence = False
            for i, ln in enumerate(lines):
                if ln.startswith("```"):
                    fence = not fence
                    continue
                if fence or not ln.strip() or re.match(r"^(#|\||>|\{\{|---)", ln.strip()):
                    continue
                parts = re.split(r"(`[^`]*`|\[[^\]]*\]\([^)]*\)|\*\*[^*]*\*\*)", ln)
                for j, p in enumerate(parts):
                    if j % 2 == 0 and pat.search(p):
                        parts[j] = pat.sub(lambda m: "[%s](%s)" % (m.group(1), url), p, count=1)
                        lines[i] = "".join(parts)
                        done = True
                        break
                if done:
                    break
            if done:
                break
        if done:
            existing.add(url)
            have += 1
    return "\n".join(lines)



ICONS = {
    "tokens": '<rect x="3" y="4" width="7" height="7" rx="1.5"/><rect x="14" y="4" width="7" height="7" rx="1.5"/><rect x="8" y="13" width="8" height="7" rx="1.5"/>',
    "context": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 13h8M8 16h5"/>',
    "caching": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "settings": '<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>',
    "prompts": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "system-prompts": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/>',
    "hallucination": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><path d="M12 9v3.5M12 15.5v.01"/>',
    "choose-approach": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="9" r="2"/><path d="M6 7v10M18 11c0 4-6 3-12 6"/>',
    "rag": '<path d="M6 3h8l4 4v6"/><path d="M6 3v18h6"/><circle cx="16" cy="17" r="3"/><path d="M18.2 19.2L21 22"/>',
    "agents": '<path d="M20 12a8 8 0 0 1-13.6 5.7M4 12a8 8 0 0 1 13.6-5.7"/><path d="M18 3v4h-4M6 21v-4h4"/>',
    "mcp": '<path d="M9 3v5M15 3v5M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v3"/>',
    "claude-code": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 10l3 2-3 2M12 15h5"/>',
    "free-workflow": '<rect x="3" y="4" width="6" height="5" rx="1.5"/><rect x="15" y="4" width="6" height="5" rx="1.5"/><rect x="9" y="15" width="6" height="5" rx="1.5"/><path d="M9 6.5h6M6 9v3h12V9M12 12v3"/>',
    "automation": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "compare": '<path d="M12 4v16M5 20h14M5 8h14"/><path d="M5 8l-3 7a3 3 0 0 0 6 0zM19 8l-3 7a3 3 0 0 0 6 0z"/>',
    "safety": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "video-maker": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9.5v5l4.5-2.5z"/>',
}


def icon_svg(aid, size=46):
    return ('<svg viewBox="0 0 24 24" width="%d" height="%d" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'
            % (size, size, ICONS.get(aid, ICONS["tokens"])))


CAT_ICON = {"basics": "tokens", "prompting": "prompts", "agents-tools": "agents", "workflows": "free-workflow"}
INTER = ("inter", "trung", "fortgesch", "中級", "중급", "сред", "orta", "menengah", "मध्य", "متوسط", "กลาง", "avan", "advan")


def lvl_key(a):
    """b/i from the id table, or from the (localized) front-matter level word"""
    lv = (a.get("level") or "").lower()
    if lv:
        return "i" if any(x in lv for x in INTER) else "b"
    return LEVEL.get(a["id"], "b")


LEVEL = {"tokens": "b", "context": "b", "caching": "i", "settings": "i", "prompts": "b", "system-prompts": "i", "hallucination": "b", "choose-approach": "i",
         "rag": "i", "agents": "i", "mcp": "i", "claude-code": "b", "free-workflow": "b", "automation": "b", "compare": "b", "safety": "b"}


def short_date(d, lang):
    y, m, dd = d.split("-")
    mons = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
            "pt": ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"],
            "de": ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."],
            "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
            "es": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
            "it": ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"],
            "id": ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"],
            "tr": ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"],
            "ru": ["янв.", "февр.", "март", "апр.", "мая", "июня", "июля", "авг.", "сент.", "окт.", "нояб.", "дек."]}
    if lang == "en":
        return "%s %d" % (mons["en"][int(m) - 1], int(dd))
    if lang == "ja":
        return "%d月%d日" % (int(m), int(dd))
    if lang == "ko":
        return "%d월 %d일" % (int(m), int(dd))
    if lang not in mons:
        return "%d/%d" % (int(dd), int(m))
    return "%d %s" % (int(dd), mons[lang][int(m) - 1]) if lang != "de" else "%d. %s" % (int(dd), mons["de"][int(m) - 1])


def long_date(d, lang):
    """visible date in the page's own convention (machine-readable ISO stays in datetime= and JSON-LD)"""
    y, m, dd = (int(x) for x in d.split("-"))
    if lang == "en":
        return "%s, %d" % (short_date(d, lang), y)
    if lang in ("ja", "zh"):
        return "%d年%d月%d日" % (y, m, dd)
    if lang == "ko":
        return "%d년 %d월 %d일" % (y, m, dd)
    if lang == "vi":
        return "%02d/%02d/%d" % (dd, m, y)
    full = {"hi": "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्तूबर नवंबर दिसंबर",
            "ar": "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر",
            "th": "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค."}
    if lang in full:
        return "%d %s %d" % (dd, full[lang].split()[m - 1], y + 543 if lang == "th" else y)
    return "%s %d" % (short_date(d, lang), y)


def time_tag(d, lang):
    return '<time datetime="%s">%s</time>' % (d, esc(long_date(d, lang)))


_COVERS = {}


def cover_img(a, lang, cls="", eager=False):
    """<img> of the article's own cover art (site/art.py), or "" when it has no table/code/steps to draw."""
    k = (lang, a["slug"])
    if k not in _COVERS:
        tx = a["_m"]
        svg = art.cover(a["body"], a.get("format", ""), (tx.get("flow") or "").split(">"), CAT_COLOR[tx["category"]], a["title"], DIR.get(lang) == "rtl")
        _COVERS[k] = None
        if svg:
            rel = "img/cover/%s-%s.svg" % k
            write(rel, svg)
            _COVERS[k] = "/%s?v=%s" % (rel, _hv(svg))
    src = _COVERS[k]
    if not src:
        return ""
    return '<img%s src="%s" width="800" height="450" alt="%s" %s decoding="async">' % (
        ' class="%s"' % cls if cls else "", src, esc(a["title"]), 'fetchpriority="high"' if eager else 'loading="lazy"')


def card_article(a, lang, h="h3", feat=False, row=False):
    s = STR[lang]
    tx = a["_m"]
    c = CAT_COLOR[tx["category"]]
    mins = max(1, round(a["words"] / 200))
    lvl = s["level_" + lvl_key(a)]
    thumb_art = (cover_img(a, lang) if feat else "") or icon_svg(a.get("icon") or (a["id"] if a["id"] in ICONS else CAT_ICON[tx["category"]]), 46)
    if not feat and not row:   # v2 card: image on top, dot + category, title, one meta line
        gm = guide_media(lang, a["slug"])
        if gm and gm.get("thumb"):
            img = picture(gm["base"], "thumb", gm["thumb"]["widths"], 800, 450, "", "(max-width:640px) 100vw, (max-width:1000px) 50vw, 360px")
        elif cover_img(a, lang):
            img = cover_img(a, lang)
        else:   # fallback when the article has nothing to draw: category gradient + concept icon + short label
            lab = tag_label(lang, tx["tagkeys"][0]) if tx.get("tagkeys") else CATS[tx["category"]][lang]
            lab = lab[:1].upper() + lab[1:]   # sentence case; acronyms (MCP, RAG) unchanged
            img = '<div class="gc-fb">%s<span>%s</span></div>' % (icon_svg(a.get("icon") or (a["id"] if a["id"] in ICONS else CAT_ICON[tx["category"]]), 40), esc(lab))
        return ('<article class="gcard v2" data-cat="%s" style="--c:%s"><div class="gc-img">%s</div><div class="gc-b"><p class="gc-cat"><i></i>%s</p><%s><a class="stretch" href="%s">%s</a></%s>'
                '<p class="gc-m"><span>%d %s</span><span>%s</span></p></div></article>'
                % (tx["category"], c, img, esc(CATS[tx["category"]][lang]), h, a["url"], esc(a["title"]), h, mins, esc(s["read_short"]), esc(lvl)))
    tag = ('<span class="tag feat">%s</span> ' % esc(s["featured"]) if feat else "") + '<span class="tag" data-cat="%s">%s</span>' % (tx["category"], esc(CATS[tx["category"]][lang]))
    return ('<article class="gcard%s%s" data-cat="%s" style="--c:%s"><div class="gc-art">%s</div><div class="gc-b"><div>%s</div><%s><a class="stretch" href="%s">%s</a></%s><p>%s</p>'
            '<p class="gc-m"><span>%d %s</span><span>%s</span><span>%s</span></p></div></article>'
            % (" feat" if feat else "", " row" if row else "", tx["category"], c, thumb_art, tag, h, a["url"], esc(a["title"]), h, esc(a["description"]), mins, esc(s["read_short"]), esc(lvl), short_date(a["date"], lang)))


def sorted_articles(lang):
    return sorted(DATA[lang]["article"].values(), key=lambda a: (a.get("date", ""), -int(a.get("order", 99))), reverse=True)


def channel_cards(lang):
    s = STR[lang]
    c, has = own_ch(lang)
    if not has:
        return ""
    links = "".join(re.findall(r"<a .*?</a>", ch_links(c, s)))
    return ('<div class="grid"><div class="card ch" style="--c:%s"><img src="/img/avatar-%s.png" width="64" height="64" alt="" loading="lazy"><h3 translate="no">%s</h3><p>%s</p><div class="links">%s</div></div></div>'
            % (ACCENT[c["id"]], c["id"], esc(c["name"]), esc(ch_bio(c, lang)), links))


def channel_list_html(lang):
    s = STR[lang]
    c, has = own_ch(lang)
    if not has:
        return ""
    return "<ul><li>%s</li></ul>" % " · ".join(re.findall(r"<a .*?</a>", ch_links(c, s)))


# ---------------------------------------------------------------- pages
def alt_for(kind, id_):
    return {l: DATA[l][kind][id_]["url"] for l in FULL if id_ in DATA[l][kind]}


def alt_prefix(path):
    return {l: PREFIX[l] + path for l in FULL}


TAGS = {}  # tag key -> {"labels": {lang: label}, "ids": [...]}
for _l in FULL:
    for _it in DATA[_l]["article"].values():
        _m = _it["_m"]
        for _i, _k in enumerate(_m["tagkeys"]):
            _e = TAGS.setdefault(_k, {"labels": {}, "ids": []})
            _e["labels"].setdefault(_l, _m["tags"][_i] if _i < len(_m["tags"]) else _k)
            if _it["id"] not in _e["ids"]:
                _e["ids"].append(_it["id"])


def tag_ids(lang, en_tag):
    return [i for i in TAGS[en_tag]["ids"] if i in DATA[lang]["article"] and en_tag in DATA[lang]["article"][i]["_m"]["tagkeys"]]


def tag_label(lang, en_tag):
    return TAGS[en_tag]["labels"].get(lang, en_tag)


def tag_url(lang, en_tag):
    return "%s/tags/%s/" % (PREFIX[lang], slugify(en_tag))


RES_KIND = {"tokens": "sheet", "context": "meter", "caching": "calc", "prompts": "template", "rag": "flow", "agents": "tree", "claude-code": "terminal", "free-workflow": "planner",
            "hallucination": "checklist", "safety": "traffic", "choose-approach": "matrix", "automation": "steps"}


def paper_html(r, n=4):
    kind = RES_KIND.get(r.get("id"), "checklist")
    body = [x for x in r["body"].split("\n") if not IMG_LINE.match(x.strip())]
    pool = [plain(re.sub(r"^\s*([-*]|\d+\.)\s+(\[ \]\s+)?", "", x)) for x in body if re.match(r"^\s*([-*]|\d+\.)\s+", x)]
    pool = [x for x in pool if x]
    title = re.sub(r"\s*\((printable|in được)\)\s*$", "", r["title"])
    t = "<b>%s</b>" % esc(title)
    L = lambda k, m=54: [esc(x[:m]) for x in pool[:k]] + [""] * max(0, k - len(pool))
    if kind == "sheet":
        rows = []
        for x in pool[:n]:
            kv = re.split(r"\s*[:=–—-]\s+", x, 1)
            rows.append("<i class=\"kv\"><span>%s</span><em>%s</em></i>" % (esc(kv[0][:22]), esc((kv[1] if len(kv) > 1 else "")[:22])))
        inner = "".join(rows)
    elif kind == "meter":
        inner = "".join("<i class=\"bar\"><span>%s</span><u style=\"width:%d%%\"></u></i>" % (esc(x[:28]), w) for x, w in zip(pool[:n], (86, 62, 44, 28)))
    elif kind == "calc":
        inner = "".join("<i class=\"mono\">%s</i>" % esc(x[:40]) for x in pool[:n])
    elif kind == "template":
        inner = "".join("<i class=\"code\">{{ %s }}</i>" % esc(x[:30]) for x in pool[:n])
    elif kind == "flow":
        inner = '<div class="flowv">%s</div>' % "<s>→</s>".join("<span>%s</span>" % esc(x[:16]) for x in pool[:3])
    elif kind == "tree":
        inner = "".join("<i class=\"tr\" style=\"padding-inline-start:%dpx\">%s</i>" % (k * 10, esc(x[:40])) for k, x in enumerate(pool[:n]))
    elif kind == "terminal":
        inner = "".join("<i class=\"term\">$ %s</i>" % esc(x[:40]) for x in pool[:n])
    elif kind == "planner":
        inner = '<div class="grid5">%s</div>' % "".join("<span>%s</span>" % esc(x[:14]) for x in pool[:6])
    elif kind == "traffic":
        inner = "".join("<i class=\"tl tl%d\">%s</i>" % (k % 3, esc(x[:44])) for k, x in enumerate(pool[:n]))
    elif kind == "matrix":
        inner = '<div class="mx">%s</div>' % "".join("<span>%s</span>" % esc(x[:20]) for x in pool[:4])
    elif kind == "steps":
        inner = "".join("<i class=\"st\"><em>%d</em>%s</i>" % (k + 1, esc(x[:40])) for k, x in enumerate(pool[:n]))
    else:
        inner = "".join("<i>%s</i>" % x for x in L(n, 60) if x)
    return '<div class="paper k-%s" aria-hidden="true">%s%s</div>' % (kind, t, inner)


def res_visual(r, lang, cls="rthumb", eager=False):
    """the resource's own diagram (front-matter image), else cover art drawn from its text; "" if neither"""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    if r.get("image"):
        return '<img class="%s" src="%s" width="760" height="430" alt="%s" %s decoding="async">' % (cls, r["image"], esc(r.get("image_alt") or r["title"]), load)
    art_ = DATA[lang]["article"].get(r["id"])
    tx = art_["_m"] if art_ else {}
    cat = tx.get("category", "basics")
    k = (lang, "res-" + r["slug"])
    if k not in _COVERS:
        svg = art.cover(r["body"], r.get("format", "checklist"), (tx.get("flow") or "").split(">"), CAT_COLOR[cat], r["title"], DIR.get(lang) == "rtl")
        _COVERS[k] = None
        if svg:
            rel = "img/cover/%s-%s.svg" % k
            write(rel, svg)
            _COVERS[k] = "/%s?v=%s" % (rel, _hv(svg))
    if not _COVERS[k]:
        return ""
    return '<img class="%s" src="%s" width="800" height="450" alt="%s" %s decoding="async">' % (cls, _COVERS[k], esc(r["title"]), load)


def res_card(r, lang, feat=False, h="h3"):
    s = STR[lang]
    art = DATA[lang]["article"].get(r["id"])
    cat = art["_m"]["category"] if art else "basics"
    title = re.sub(r"\s*\((printable|in được)\)\s*$", "", r["title"])
    tags = ('<span class="tag feat">%s</span> ' % esc(s["featured"]) if feat else "") + '<span class="tag free">%s</span> <span class="tag" data-cat="%s">%s</span>' % (esc(s["free_tag"]), cat, esc(CATS[cat][lang]))
    foot = '<div class="rc-f"><a class="btn free sm" href="%s" download aria-label="%s: %s">%s</a><a class="btn sm" href="%s" style="position:relative;z-index:2" aria-label="%s: %s">%s</a><span class="file">MD</span></div>' % (r["mdurl"], esc(s["res_dl_short"]), esc(title), esc(s["res_dl_short"]), r["url"], esc(s["res_open_short"]), esc(title), esc(s["res_open_short"]))
    inner = '<div class="rbody"><div>%s</div><%s><a class="stretch" href="%s">%s</a></%s><p>%s</p>%s</div>' % (tags, h, r["url"], esc(title), h, esc(r["description"]), foot)
    if feat:
        return '<article class="rcard feat" data-cat="%s">%s%s</article>' % (cat, res_visual(r, lang) or paper_html(r, 6), inner)
    return '<article class="rcard" data-cat="%s">%s<div>%s</div><%s><a class="stretch" href="%s">%s</a></%s><p>%s</p>%s</article>' % (
        cat, res_visual(r, lang) or paper_html(r), tags, h, r["url"], esc(title), h, esc(r["description"]), foot)


def hero_chips(lang):
    s = STR[lang]
    c, _ = own_ch(lang)
    st = 'style="--c:%s"' % ACCENT[c["id"]]
    out = []
    if c["handle"]:
        out.append('<a class="chip" %s href="%s" rel="noopener" target="_blank" aria-label="%s, YouTube"><b>YouTube</b></a>' % (st, yt_url(c), esc(c["name"])))
    if c["fb"]:
        out.append('<a class="chip" %s href="%s" rel="noopener" target="_blank" aria-label="%s, Facebook"><b>Facebook</b></a>' % (st, c["fb"], esc(c["name"])))
    return '<div class="chips" role="group" aria-label="%s">%s</div>' % (esc(s["chips_label"]), "".join(out))


def tabs_html(lang, current="all", base="/guides/"):
    s = STR[lang]
    items = '<a href="%s%s" data-f="all"%s>%s</a>' % (PREFIX[lang], base, ' class="on"' if current == "all" else "", esc(s["tab_all"]))
    for c in CATS:
        items += '<a href="%s/topics/%s/" data-f="%s">%s</a>' % (PREFIX[lang], c, c, esc(CATS[c][lang]))
    return '<nav class="tabs" aria-label="%s">%s</nav>' % (esc(s["topics_h1"]), items)


TABS_JS = ("(function(){var t=document.querySelectorAll('.tabs a[data-f]'),c=document.querySelectorAll('#fg [data-cat]');"
           "t.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var f=a.getAttribute('data-f');"
           "t.forEach(function(x){x.classList.toggle('on',x===a)});c.forEach(function(el){el.hidden=!(f==='all'||el.getAttribute('data-cat')===f)})})})})();")


def start_here(lang):
    s = STR[lang]
    ids = [i for i in ("tokens", "context", "prompts") if i in DATA[lang]["article"]]
    main = DATA[lang]["article"][ids[0]]
    side = "".join(card_article(DATA[lang]["article"][i], lang, row=True) for i in ids[1:])
    return ('<section class="block"><div class="shead"><h2>%s</h2></div><p class="sub">%s</p><div class="featrow">%s<div class="side">%s</div></div></section>'
            % (esc(s["start_title"]), esc(s["start_sub"]), card_article(main, lang, feat=True), side))


def mock_tokens(text):
    cls = ["tk", "tk p", "tk y", "tk g"]
    return " ".join('<span class="%s">%s</span>' % (cls[i % 4], esc(w)) for i, w in enumerate(text.split()))


def hero_mock(lang):
    s = STR[lang]
    res = DATA[lang]["resource"]["tokens"]
    return ('<div class="mock" aria-hidden="true"><div class="win"><div class="bar"><i></i><i></i><i></i><span>%s</span></div><div class="body">'
            '%s<div class="res"><span>%s</span><b>1 ≈ 4</b></div></div></div>%s</div>' % (esc(s["mock_bar"]), mock_tokens(S(lang, "mock_text")), esc(s["mock_rule"]), paper_html(res, 4)))


def role_nav(lang):
    s = STR[lang]
    li = "".join('<li><a href="%s">%s</a></li>' % (DATA[lang]["article"][i]["url"], esc(t)) for t, i in s["role_items"] if i in DATA[lang]["article"])
    return '<section class="block"><h2>%s</h2><p class="sub">%s</p><ul class="roles">%s</ul></section>' % (esc(s["role_title"]), esc(s["role_sub"]), li)





def build_channels(lang):
    s = STR[lang]
    cards = []
    for l in OWN_CH:
        c = CHANNELS[CH_ID[l]]
        links = "".join(re.findall(r"<a .*?</a>", ch_links(c, s))).replace(esc(c["name"]) + " · ", "")
        cards.append('<div class="card ch" style="--c:%s"><img src="/img/avatar-%s.png" width="64" height="64" alt="" loading="lazy"><div class="lang">%s</div><h2>%s</h2><div class="links">%s</div></div>'
                     % (ACCENT[c["id"]], c["id"], esc(STR[l]["label"]), esc(c["name"]), links))
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["footer_channels"], PREFIX[lang] + "/channels/")]
    body = '%s<div class="pagebox"><article class="post"><h1>%s</h1><p class="lead">%s</p><div class="grid chgrid">%s</div></article></div>' % (crumbs_html(crumbs), esc(s["footer_channels"]), esc(s["channels_sub"]), "".join(cards))
    render(lang, PREFIX[lang] + "/channels/", s["footer_channels"], s["channels_sub"] + " " + s["footer_channels"] + ": YouTube, Facebook. " + s["footer_channels_other"] + ".", body, alt=alt_prefix("/channels/"), ld=[crumbs_ld(crumbs)], active="")


def hero3(lang):
    s = STR[lang]
    oc, _ = own_ch(lang)
    yt = ('<a class="btn lg" href="%s" rel="noopener" target="_blank">%s</a>' % (yt_url(oc), esc(s["cta_youtube"]))) if oc and oc["handle"] else ""
    sample = S(lang, "mock_text")
    covers = "".join("<li>%s</li>" % x for x in ("ChatGPT", "Claude", "Gemini", "n8n", "NotebookLM", "MCP"))
    demo = ('<div class="demo3"><div class="bar"><i></i><i></i><i></i><span>%s</span></div><div class="dbody">'
            '<label class="dl" for="tk-in">%s</label><textarea id="tk-in" rows="3" spellcheck="false">%s</textarea>'
            '<div class="tkout" id="tk-out" aria-live="polite">%s</div>'
            '<div class="dres"><span>%s</span><b id="tk-n">%d</b></div></div></div>'
            % (esc(s["mock_bar"]), esc(s["demo_hint"]), esc(sample), mock_tokens(sample), esc(s["demo_tokens"]), len(sample.split())))
    return ('<section class="hero3"><div class="h3c"><span class="kicker">%s</span><h1>%s</h1><p class="sub3">%s</p>'
            '<div class="btns"><a class="btn primary lg" href="%s/guides/">%s</a>%s</div>'
            '<div class="works"><span>%s</span><ul>%s</ul></div></div>%s</section>'
            % (esc(s["hero_kicker"]), esc(s["hero_title"]), esc(s["hero_sub2"]), PREFIX[lang], esc(s["cta_guides"]), yt, esc(s["hero_covers"]), covers, demo))


def start3(lang):
    s = STR[lang]
    ids = [i for i in ("tokens", "context", "prompts") if i in DATA[lang]["article"]]
    cards = []
    for n, i in enumerate(ids, 1):
        a = DATA[lang]["article"][i]
        color = CAT_COLOR.get(a["_m"]["category"], CAT_COLOR["basics"])
        cards.append('<article class="sc" style="--c:%s"><span class="n">%02d</span><h3><a class="stretch" href="%s">%s</a></h3><p>%s</p><span class="go" aria-hidden="true">→</span></article>'
                     % (color, n, a["url"], esc(a["title"]), esc(a["description"])))
    return '<section class="block rv"><div class="shead"><h2>%s</h2></div><p class="sub">%s</p><div class="start3">%s</div></section>' % (esc(s["start_title"]), esc(s["start_sub"]), "".join(cards))


HOME_JS = ("(function(){var i=document.getElementById('tk-in');if(i){var o=document.getElementById('tk-out'),n=document.getElementById('tk-n'),c=['tk','tk p','tk y','tk g'];"
           "function up(){var t=[];(i.value.match(/[\\p{L}\\p{N}]+|[^\\s\\p{L}\\p{N}]/gu)||[]).forEach(function(w){if(w.length<=6){t.push(w)}else{for(var p=0;p<w.length;p+=4)t.push(w.slice(p,p+4))}});n.textContent=t.length;o.innerHTML='';t.slice(0,160).forEach(function(w,k){var s=document.createElement('span');s.className=c[k%4];s.textContent=w;o.appendChild(s);o.appendChild(document.createTextNode(' '))})}"
           "i.addEventListener('input',up);up()}"
           "var r=[].slice.call(document.querySelectorAll('.rv'));if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;"
           "var h=innerHeight;r.forEach(function(e){if(e.getBoundingClientRect().top<h)e.classList.add('in')});document.documentElement.classList.add('js');"
           "var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});"
           "r.forEach(function(e){if(!e.classList.contains('in'))io.observe(e)})})();")


def potd_html(lang):
    s = STR[lang]
    a = DATA[lang]["article"].get("prompt-templates-for-work")
    if not a:
        return ""
    blocks = re.findall(r"```[^\n]*\n(.*?)```", a["body"], re.S)
    blocks = [x.strip() for x in blocks if 40 <= len(x.strip()) <= 700]
    if not blocks:
        return ""
    k = (datetime.strptime(TODAY, "%Y-%m-%d").toordinal()) % len(blocks)
    return ('<section class="block rv potd"><div class="shead"><h2>%s</h2><a href="%s">%s →</a></div><pre><code>%s</code></pre></section>'
            % (esc(s["potd_title"]), a["url"], esc(a["title"]), esc(blocks[k])))


def proof_html(lang):
    s = STR[lang]
    newest = max([x.get("updated", x["date"]) for x in DATA[lang]["article"].values()] or [TODAY])
    return ('<p class="proof rv">%d %s · %d %s · %d %s · %s %s</p>' % (len(DATA[lang]["article"]), esc(s["stat_guides"]), len(DATA[lang]["resource"]), esc(s["stat_res"]), len(FULL), esc(s["stat_langs"]), esc(s["updated_label"]), newest))


def build_home(lang):
    s = STR[lang]
    alt = {l: home_url(l) for l in ORDER}
    import home_v4   # homepage v4 (2026-12): site/home_v4.py + site/home_i18n.json + /* home v4 */ CSS
    body, hjs = home_v4.body(lang, globals())
    ld = [{"@context": "https://schema.org", "@graph": [
        org_ld(lang),
        {"@type": "WebSite", "@id": BASE + "/#website-" + lang, "url": BASE + home_url(lang), "name": SITE, "inLanguage": HREFLANG[lang], "publisher": {"@id": BASE + "/#org"},
         "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": BASE + PREFIX[lang] + "/search/?q={search_term_string}"},
                             "query-input": "required name=search_term_string"}}]}]
    render(lang, home_url(lang), SITE, s["meta_home_desc"], body, alt=alt, ld=ld, full_title=s["meta_home_title"], scripts="<script>%s</script><script>%s</script>" % (hjs, HOME_JS))


def build_stub(lang):
    s = STR[lang]
    c = CHANNELS[CH_ID[lang]]
    alt = {l: home_url(l) for l in ORDER}
    links = '<a class="btn primary" href="%s" rel="noopener" target="_blank">%s</a>' % (yt_url(c), esc(s["channel_cta"]))
    if c["fb"]:
        links += '<a class="btn" href="%s" rel="noopener" target="_blank">%s</a>' % (c["fb"], s["fb"])
    links += '<a class="btn" href="/guides/">%s</a>' % esc(s["guides_en"])
    cards = ""
    for gid, (t, d) in zip(("tokens", "context", "caching", "agents"), s["cards"]):
        cards += '<div class="card"><h3><a class="stretch" href="%s" hreflang="en" lang="en">%s</a></h3><p>%s</p><p class="meta">EN</p></div>' % (DATA["en"]["article"][gid]["url"], esc(t), esc(d))
    body = ('<section class="hero"><span class="kicker">%s</span><h1>%s</h1><p>%s</p><div class="btns">%s</div></section>'
            '<section class="block"><div class="card ch" style="--c:%s"><img src="/img/avatar-%s.png" width="64" height="64" alt="" loading="lazy"><h2>%s</h2><p>%s</p></div></section>'
            '<section class="block"><h2>%s</h2><div class="grid">%s</div><div class="notice">%s</div></section>'
            % (esc(s["hero_kicker"]), esc(s["hero_title"]), esc(s["hero_sub"]), links, ACCENT[c["id"]], c["id"], esc(c["name"]), esc(ch_bio(c, lang)), esc(s["cards_title"]), cards, esc(s["stub_note"])))
    ld = [{"@context": "https://schema.org", "@graph": [org_ld(lang), {"@type": "WebSite", "@id": BASE + "/#website-" + lang, "url": BASE + home_url(lang), "name": SITE, "inLanguage": HREFLANG[lang]}]}]
    title = "%s | %s" % (c["name"], SITE)
    render(lang, home_url(lang), title, s["hero_sub"][:150], body, alt=alt, ld=ld, full_title=title)


def shrink_png(path):
    """256-colour palette for the flat social cards (the master files in brand/ stay untouched)."""
    try:
        from PIL import Image
    except ImportError:
        return
    if os.path.isfile(path):
        Image.open(path).convert("RGB").quantize(colors=256, method=Image.MEDIANCUT, dither=Image.NONE).save(path, optimize=True)


def og_image(lang, slug, title, cat_label, color, article=None):
    if lang in ("ar", "hi", "th"):   # complex-script shaping is not available in PIL: use the default OG image
        return None
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return None
    rel = "/img/og/%s-%s.png" % (lang, slug)
    if article and os.path.exists(FONT_PATH):   # the guide's own cover art, rasterised
        art.Raster.fonts = (FONT_PATH, MONO_PATH or FONT_PATH)
        flow = (article["_m"].get("flow") or "").split(">")
        im = art.cover(article["body"], article.get("format", ""), flow, color, title, canvas=art.Raster)
        if im:
            path = os.path.join(OUT, rel.lstrip("/"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            im.quantize(colors=32, method=0).save(path, optimize=True)
            ALL_FILES.add(rel)
            return rel
    f = lambda n: ImageFont.truetype(FONT_PATH, n) if os.path.exists(FONT_PATH) else ImageFont.load_default()
    im = Image.new("RGB", (1200, 630), (10, 14, 26))
    d = ImageDraw.Draw(im)
    for x in range(0, 1200, 44):
        d.line([(x, 0), (x, 630)], fill=(16, 24, 44))
    for y in range(0, 630, 44):
        d.line([(0, y), (1200, y)], fill=(16, 24, 44))
    rgb = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
    d.rounded_rectangle((50, 50, 1150, 580), 28, outline=rgb, width=4, fill=(14, 22, 42))
    d.text((100, 95), cat_label.upper(), font=f(28), fill=rgb)
    size = 66
    while True:
        font = f(size)
        lines, cur = [], ""
        for w in title.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) > 1000 and cur:
                lines.append(cur); cur = w
            else:
                cur = t
        lines.append(cur)
        if len(lines) <= 4 or size <= 40:
            break
        size -= 6
    y = 160
    for ln in lines[:5]:
        d.text((100, y), ln, font=font, fill=(232, 237, 248))
        y += int(size * 1.25)
    d.text((100, 505), "AI Step Guide  ·  " + BASE.replace("https://", ""), font=f(30), fill=(138, 151, 184))
    im = im.quantize(colors=48, method=Image.MEDIANCUT).convert("P")
    path = os.path.join(OUT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, optimize=True)
    ALL_FILES.add(rel)
    return rel


# runs while the page is parsed (inline, right after the list): closing it later moved the whole article (CLS 0.17 on phones)
TOC_FOLD = "<script>if(innerWidth<1060)document.currentScript.previousElementSibling.open=false</script>"
ART_JS = ("(function(){"
          "var L=[].slice.call(document.querySelectorAll('details.toc a')),S=L.map(function(a){return document.getElementById(a.getAttribute('href').slice(1))});"
          "if(!('IntersectionObserver' in window))return;var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){L.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'0px 0px -70% 0px'});"
          "S.forEach(function(s){s&&o.observe(s)})})();"
          "(function(){var b=document.querySelector('.share');if(!b)return;var u=b.dataset.url,t=b.dataset.title,sh=b.querySelector('[data-share]');if(navigator.share){sh.hidden=false;sh.onclick=function(){navigator.share({title:t,url:u}).catch(function(){})}}"
          "function ok(x){var o=x.textContent;x.textContent=x.dataset.ok;setTimeout(function(){x.textContent=o},1600)}"
          "function cp(s,x){if(navigator.clipboard)navigator.clipboard.writeText(s).then(function(){ok(x)}).catch(function(){})}"
          "var d=b.querySelector('details');document.addEventListener('click',function(e){if(!d.contains(e.target))d.open=false});b.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.open){d.open=false;d.querySelector('summary').focus()}});b.querySelector('[data-copy]').onclick=function(){cp(u,this)};var m=b.querySelector('[data-md]');m.onclick=function(){var x=this;fetch(x.dataset.md).then(function(r){return r.text()}).then(function(s){cp(s,x)})}})();")


def hero_banner(lang, a, color):
    w, h = 1066, 220
    ic = ICONS.get(a.get("icon") or a["id"], ICONS[CAT_ICON[a["_m"]["category"]]])
    grid = "".join('<path d="M%d 0V%d" />' % (x, h) for x in range(0, w, 40)) + "".join('<path d="M0 %dH%d" />' % (y, w) for y in range(0, h, 40))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d"><defs><radialGradient id="g" cx="20%%" cy="30%%" r="80%%"><stop offset="0" stop-color="%s" stop-opacity=".32"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient></defs>'
           '<rect width="%d" height="%d" fill="#0b1226"/><rect width="%d" height="%d" fill="url(#g)"/><g stroke="#ffffff" stroke-opacity=".05" stroke-width="1">%s</g>'
           '<g transform="translate(%d %d) scale(6.2)" fill="none" stroke="%s" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round" opacity=".95">%s</g>'
           '<g fill="none" stroke="%s" stroke-opacity=".35" stroke-width="2"><circle cx="%d" cy="60" r="70"/><circle cx="%d" cy="170" r="120"/><path d="M%d 40h200M%d 70h140M%d 100h180" stroke-opacity=".25"/></g></svg>'
           % (w, h, w, h, color, color, w, h, w, h, grid, 90, 36, color, ic, color, w - 120, w - 40, w - 420, w - 420, w - 420))
    write("img/hero/%s-%s.svg" % (lang, a["slug"]), svg)
    return '<img class="hero-img" src="/img/hero/%s-%s.svg" width="%d" height="%d" alt="" fetchpriority="high" decoding="async">' % (lang, a["slug"], w, h)


def build_article(lang, a):
    vx = _VB.extras(lang, a, ROOT, OUT, ALL_FILES, BASE) if (_VB and a.get("video")) else None
    s = STR[lang]
    tx = a["_m"]
    color = CAT_COLOR[tx["category"]]
    main = a["body"]
    faqs = []
    heads2 = [mm for mm in re.finditer(r"^## (.+?)\s*$", main, re.M)]
    faq_m = None
    for k, mm in enumerate(heads2):          # the FAQ is the last H2 whose block holds >= 3 "### question" lines
        end = heads2[k + 1].start() if k + 1 < len(heads2) else len(main)
        if len(re.findall(r"^### ", main[mm.end():end], re.M)) >= 3:
            faq_m = mm
    if faq_m:
        faq_text, main_md, faq_head = main[faq_m.end():], main[:faq_m.start()], faq_m.group(1)
        for qa in re.split(r"^### ", faq_text, flags=re.M)[1:]:
            q, _, ans = qa.partition("\n")
            faqs.append((q.strip(), ans.strip()))
    else:
        main_md, faq_head = main, ""
    main_md = inject_links(main_md, lang, a["id"])
    gm = guide_media(lang, a["slug"]) if a.get("shots") else None   # v2 layout: real screenshots + TL;DR + numbered H2 + try-it
    main_md = re.sub(r"^\{\{shot\d+\}\}\s*$", lambda m: m.group(0) if gm else "", main_md, flags=re.M)
    # figure placement
    lines = main_md.split("\n")
    fence, h2 = False, []
    for i, ln in enumerate(lines):
        if ln.startswith("```"):
            fence = not fence
        elif not fence and ln.startswith("## "):
            h2.append(i)
    take_i, bullets, take_title = None, [], ""
    cands = []
    for k, i in enumerate(h2):
        end = h2[k + 1] if k + 1 < len(h2) else len(lines)
        bl = [re.sub(r"^(?:[-*]|\d+\.)\s+", "", x) for x in lines[i + 1:end] if re.match(r"^(?:[-*]|\d+\.)\s+", x)]
        if len(bl) >= 3:
            cands.append((i, bl, bool(re.search(r"takeaway|ghi nhớ|điểm chính|tóm lại|cần nhớ|chốt|pontos-chave|pontos chave|wichtigste|kernpunkte|à retenir|a retenir|points clés|ideas clave|ideas principales|principais pontos|punti chiave|главное|要点|まとめ|핵심|मुख्य बातें|poin penting|ประเด็นสำคัญ|สรุป|önemli|çıkarım|öne çıkan|الخلاصات|أهم النقاط", lines[i], re.I))))
    if cands:
        pick = next((c for c in cands if c[2]), cands[-1])   # known heading words first, else the last bullet section (the takeaways come last by convention)
        take_i, bullets, take_title = pick[0], pick[1], plain(lines[pick[0]][3:].strip())
    figs = {}
    steps = [x.strip() for x in tx["flow"].split(">")]
    gl = [tuple(x.split("=", 1)) for x in tx["glance"].split("|")]
    f1, sz1 = svg_flow(steps, color, "flow")
    f1v, sz1v = svg_flow_v(steps, color, "flow")
    f2, sz2 = svg_glance(gl, color, "glance")
    f2v, sz2v = svg_glance(gl, color, "glance", 360)
    figs["{{fig1}}"] = fig_html(lang, a["slug"], 1, f1.replace('aria-label="flow"', 'aria-label="%s"' % esc(a["title"])), sz1,
                                "%s %s: %s" % (s["fig1_alt"], a["title"], " → ".join(steps)), s["fig1_cap"],
                                (f1v.replace('aria-label="flow"', 'aria-label="%s"' % esc(a["title"])), sz1v))
    figs["{{fig2}}"] = fig_html(lang, a["slug"], 2, f2.replace('aria-label="glance"', 'aria-label="%s"' % esc(a["title"])), sz2,
                                "%s %s" % (s["fig2_alt"], "; ".join("%s: %s" % kv for kv in gl)), s["fig2_cap"],
                                (f2v.replace('aria-label="glance"', 'aria-label="%s"' % esc(a["title"])), sz2v))
    marks = []
    if h2:
        marks.append((h2[0], "{{fig1}}"))
        if not gm:
            marks.append((h2[min(2, len(h2) - 1)], "{{fig2}}"))
    if gm:
        for sh in gm["shots"]:
            figs["{{shot%d}}" % sh["n"]] = shot_fig(gm, sh["n"], a.get("shot_cap") or "Screenshot", lang)
    if take_i is not None and bullets and not gm:
        f3, sz3 = svg_take(take_title, [plain(b) for b in bullets], color, "take")
        f3v, sz3v = svg_take(take_title, [plain(b) for b in bullets], color, "take", 360)
        figs["{{fig3}}"] = fig_html(lang, a["slug"], 3, f3.replace('aria-label="take"', 'aria-label="%s"' % esc(a["title"])), sz3,
                                    "%s %s" % (s["fig3_alt"], "; ".join(plain(b) for b in bullets[:5])), s["fig3_cap"],
                                    (f3v.replace('aria-label="take"', 'aria-label="%s"' % esc(a["title"])), sz3v))
        marks.append((take_i, "{{fig3}}"))
    for i, mk in sorted(marks, key=lambda x: -x[0]):
        lines.insert(i, mk + "\n")
    if vx: figs.update(vx["hooks"])
    body_html, heads = md("\n".join(lines), figs)
    if ADS_ON:   # in-article slot after the 4th paragraph (only when the article has enough text)
        parts = body_html.split("</p>")
        if len(parts) > 9:
            body_html = "</p>".join(parts[:4]) + "</p>" + ad_slot(lang, "middle") + "</p>".join([""] + parts[4:])[0:0] + "</p>".join(parts[4:])
    tryit = ""
    if gm:
        body_html = body_html.replace("<h2 id=", '<h2 class="n" id=')
        if a.get("tryit"):
            tt = (a["tryit"].split("|") + ["", "", "", ""])[:4]
            tryit = '<aside class="tryit"><h2>%s</h2><p>%s</p><a class="btn primary" href="%s" rel="noopener" target="_blank">%s</a></aside>' % (esc(tt[0]), esc(tt[1]), esc(tt[3]), esc(tt[2]))
    toc_items = [(t, i) for l, t, i in heads if l == 2]
    if faqs:
        toc_items.append((faq_head, "faq"))
    toc_items.append((s["sources"], "sources"))
    faq_html = ""
    if faqs:
        faq_html = '<h2 id="faq">%s</h2>' % esc(faq_head) + "".join("<h3>%s</h3>%s" % (inline(q), md(ans)[0]) for q, ans in faqs)
    toc = '<details class="toc" open><summary>%s</summary><ol>%s</ol></details>' % (esc(s["toc"]), "".join('<li><a href="#%s">%s</a></li>' % (i, esc(t)) for t, i in toc_items)) + TOC_FOLD
    res = DATA[lang]["resource"].get(a.get("resource", ""))
    cta = ""
    if res:
        cta = ('<aside class="cta"><h2>%s: %s</h2><p>%s</p><div class="btns"><a class="btn primary" href="%s">%s</a><a class="btn" href="%s" download>%s</a></div></aside>'
               % (esc(s["res_cta"]), esc(res["title"]), esc(res["description"]), res["url"], esc(s["res_view"]), res["mdurl"], esc(s["res_dl"])))
    cta += tool_box(lang, a, s)
    method = ('<aside class="method"><h2>%s</h2><p>%s <a href="%s#%s">%s</a></p></aside>'
              % (esc(s["method_title"]), esc((s.get("method_text_auto") or s["method_text"]) if a.get("auto_published") else s["method_text"]), page_url(lang, "about"), s["how_anchor"], esc(s["how"])))
    refs = "".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (r["url"], esc(r["title"])) for r in tx["refs"])
    sources = '<h2 id="sources">%s</h2><p>%s</p><ul>%s</ul>' % (esc(s["sources"]), esc(s["sources_note"]), refs)
    rel_ids = [r.strip() for r in a.get("related", "").split(",") if r.strip()]
    rel = [DATA[lang]["article"][r] for r in rel_ids if r in DATA[lang]["article"]]
    same = [x for x in sorted_articles(lang) if x["_m"]["category"] == tx["category"] and x["id"] != a["id"] and x not in rel]
    rel = (rel + same)[:4]
    linked = set(re.findall(r'href="(/[^"#]+)', body_html))
    n_have = len([u for u in linked if "/guides/" in u])
    pool = [x for x in rel + sorted_articles(lang) if x["id"] != a["id"] and x["url"] not in linked]
    seen, pick = set(), []
    for x in pool:
        if x["url"] not in seen:
            seen.add(x["url"]); pick.append(x)
    keep = '<aside class="keep"><h2>%s</h2><ul>%s</ul></aside>' % (esc(s["keep_reading"]), "".join(
        '<li><a href="%s">%s</a>: %s</li>' % (x["url"], esc(x["title"]), esc(x["description"])) for x in pick[:max(3, 5 - n_have)]))
    rel_html = '<section class="block"><h2>%s</h2><div class="grid">%s</div></section>' % (esc(s["related"]), "".join(card_article(x, lang) for x in rel))
    mins = max(1, round(a["words"] / 200))
    cat = CATS[tx["category"]]
    cat_url = "%s/topics/%s/" % (PREFIX[lang], tx["category"])
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_guides"], PREFIX[lang] + "/guides/"), (cat[lang], cat_url), (a["title"], a["url"])]
    tags_html = '<ul class="tagrow">%s</ul>' % "".join(
        '<li><a href="%s">#%s</a></li>' % (tag_url(lang, t), esc(tag_label(lang, t))) if tag_built(lang, t) else "<li><span>#%s</span></li>" % esc(tag_label(lang, t))
        for t in tx["tagkeys"])
    ver = tx.get("verified", a.get("updated", a["date"]))
    img = og_image(lang, a["slug"], a["title"], cat[lang], color, article=a)
    if gm:
        img = gm["base"] + "og.jpg"
    if vx and vx["og"]: img = vx["og"]
    if gm and a.get("tldr"):
        bullets, take_title = [x.strip() for x in a["tldr"].split("|") if x.strip()], "TL;DR"
    take_html = ('<section class="takeaways%s"><h2>%s</h2><ul>%s</ul></section>' % (" tldr" if gm else "", esc(take_title), "".join("<li>%s</li>" % inline(x) for x in bullets[:5]))) if bullets else ""
    dl = ('<div class="dl"><h2>%s</h2><p>%s</p><a class="btn free" href="%s" download>%s</a><p style="margin:.6em 0 0"><a href="%s">%s</a></p></div>'
          % (esc(s["res_cta"]), esc(res["title"]), res["mdurl"], esc(s["res_dl"]), res["url"], esc(s["res_view"]))) if res else ""
    md_url = a["url"].rstrip("/") + ".md"
    write(md_url, "# %s\n\n> %s\n\n%s\n\n---\n%s · %s%s\n" % (a["title"], a["description"], re.sub(r"\]\((/[^)]*)\)", lambda m: "](%s%s)" % (BASE, m.group(1)), re.sub(r"\n\{\{shot\d+\}\}\n", "\n", a["body"])), SITE, BASE, a["url"]))
    canon = BASE + a["url"]
    q = urllib.parse.quote
    link = '<a class="btn sm" rel="noopener nofollow" target="_blank" href="%s">%s</a>'
    cu, tt = q(canon, safe=""), q(a["title"], safe="")
    menu = "".join(link % (h, n) for n, h in (
        ("X", "https://twitter.com/intent/tweet?url=%s&amp;text=%s" % (cu, tt)),
        ("LinkedIn", "https://www.linkedin.com/sharing/share-offsite/?url=%s" % cu),
        ("WhatsApp", "https://wa.me/?text=%s" % q(a["title"] + " " + canon, safe="")),
        ("Reddit", "https://www.reddit.com/submit?url=%s&amp;title=%s" % (cu, tt)),
        ("Facebook", "https://www.facebook.com/sharer/sharer.php?u=%s" % cu)))
    share = ('<div class="share" data-mine-art="%s" data-mine-u="%s" data-mine-ti="%s" data-url="%s" data-title="%s" role="group" aria-label="%s"><details class="smore"><summary class="btn sm">%s</summary>'
             '<div class="smenu"><button type="button" class="btn sm" data-share hidden>%s …</button>%s<button type="button" class="btn sm" data-md="%s" data-ok="%s">%s</button></div></details>'
             '<button type="button" class="btn sm" data-copy data-ok="%s">%s</button>'
             '<button type="button" class="btn sm" data-mine-read hidden></button><button type="button" class="btn sm" data-mine-save hidden></button></div>'
             % (esc(a["id"]), esc(a["url"]), esc(a["title"]), esc(canon), esc(a["title"]), esc(s["share"]), esc(s["share"]), esc(s["share"]), menu, md_url, esc(s["copied"]), esc(s["copy_md"]), esc(s["copied"]), esc(s["copy_link"])))
    hero = "" if gm else (cover_img(a, lang, "hero-img cover", eager=True) or hero_banner(lang, a, color))
    head = ('<div class="art-head">%s<span class="tag" data-cat="%s">%s</span><h1>%s</h1><p class="meta">%s <a href="%s">%s</a> · %s %s · %s %s · %d %s · %s</p>%s</div>'
            % (crumbs_html(crumbs), tx["category"], esc(cat[lang]), esc(a["title"]), esc(s["by"]), page_url(lang, "about"), esc(s["team"]), esc(s["published"]), time_tag(a["date"], lang),
               esc(s["verified"]), time_tag(ver, lang), mins, esc(s["read_min"]), esc(s["level_" + lvl_key(a)]), tags_html + share))
    body = ('%s<div class="art">%s<article class="post%s">%s%s%s%s%s%s%s%s%s</article><aside class="side" aria-label="%s">%s%s</aside></div>%s'
            % (head, '<div class="art-hero">%s</div>' % hero if hero else "", " v2" if gm else "", take_html, body_html + tryit, cta, faq_html, quiz_html(lang, a), keep, method, sources, ad_slot(lang, "end"), esc(s["toc"]), ad_slot(lang, "side", 600) + toc, dl, rel_html))
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"], "inLanguage": HREFLANG[lang],
              "datePublished": a["date"], "dateModified": max(a["date"], a.get("updated", ""), ver), "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + a["url"]},
              "image": [img if (img or "").startswith("https://") else BASE + (img or "/android-chrome-512x512.png")], "articleSection": cat[lang], "keywords": ", ".join(tag_label(lang, t) for t in tx["tagkeys"]),
              "author": {"@type": "Organization", "name": s["team"], "url": BASE + page_url(lang, "about")},
              "publisher": {"@type": "Organization", "@id": BASE + "/#org", "name": SITE, "logo": {"@type": "ImageObject", "url": BASE + "/android-chrome-512x512.png"}},
              "wordCount": a["words"], "isAccessibleForFree": True}
    ld = [art_ld, crumbs_ld(crumbs)] + (vx["ld"] if vx else [])
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(re.sub(r"\s+", " ", ans))}} for q, ans in faqs]})
    render(lang, a["url"], a["title"], a["description"], body, alt=alt_for("article", a["id"]), ld=ld, og_type="article", active="guides",
           lastmod=max(a["date"], a.get("updated", ""), ver), img=img, seo_title=a.get("seo_title"), scripts="<script>%s</script>" % (ART_JS + (vx["js"] if vx else "")), extra_css=(vx["css"] if vx else ""))


def build_resource(lang, r):
    s = STR[lang]
    body_html, heads = md(r["body"])
    art = DATA[lang]["article"].get(r["id"])
    cat = art["_m"]["category"] if art else "basics"
    # hero: art drawn from the sheet itself (any hand-made diagram stays where the text puts it)
    clean = "\n".join(x for x in r["body"].split("\n") if not IMG_LINE.match(x.strip()))
    hero = res_visual(dict(r, image="", body=clean), lang, "hero-img cover", eager=True)
    h2 = [(t_, i_) for l_, t_, i_ in heads if l_ == 2]
    toc = ('<details class="toc" open><summary>%s</summary><ol>%s</ol></details>' % (esc(s["toc"]), "".join('<li><a href="#%s">%s</a></li>' % (i_, esc(t_)) for t_, i_ in h2)) + TOC_FOLD) if len(h2) >= 2 else ""
    back = ('<p class="backlink"><a class="btn" href="%s">%s: %s</a></p>' % (art["url"], esc(s["back_guide"]), esc(art["title"]))) if art else ""
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_resources"], PREFIX[lang] + "/resources/"), (r["title"], r["url"])]
    head = ('<div class="art-head">%s<span class="tag" data-cat="%s">%s</span><h1>%s</h1><p class="meta">%s</p><div class="printbar"><button class="btn primary" type="button" onclick="window.print()">%s</button>'
            '<a class="btn" href="%s" download>%s</a></div></div>' % (crumbs_html(crumbs), cat, esc(CATS[cat][lang]), esc(r["title"]), esc(r["description"]), esc(s["res_print"]), r["mdurl"], esc(s["res_dl"])))
    side = '<aside class="side" aria-label="%s">%s</aside>' % (esc(s["toc"]), toc) if toc else ""
    body = ('%s<div class="art">%s<article class="post">%s%s<p class="meta">%s · <a href="%s">%s</a></p></article>%s</div>'
            % (head, '<div class="art-hero">%s</div>' % hero if hero else "", body_html, back, SITE, BASE + "/", BASE.replace("https://", ""), side))
    write(r["mdurl"], "# %s\n\n%s\n\n---\n%s · %s\n" % (r["title"], r["body"], SITE, BASE + "/"))
    render(lang, r["url"], r["title"], r["description"], body, alt=alt_for("resource", r["id"]), ld=[crumbs_ld(crumbs)], active="res",
           lastmod=r.get("updated", r.get("date")), seo_title=r.get("seo_title"), scripts="<script>%s</script>" % ART_JS)


def build_page(lang, p):
    s = STR[lang]
    raw = p["body"]
    if ACCT_ON and p["id"] == "privacy" and ACCT_I18N.get(lang, {}).get("privacy_md"):   # accounts section, inserted before the last H2 (contact/changes)
        sec = "## %s\n\n%s\n\n" % (ACCT_I18N[lang]["ui"]["nav_account"], ACCT_I18N[lang]["privacy_md"].strip())
        k = raw.rfind("\n## ")
        raw = raw[:k + 1] + sec + raw[k + 1:] if k >= 0 else raw + "\n\n" + sec
    text = fill_placeholders(raw, lang, p["id"])
    body_html, heads = md(text, {"{{channels}}": channel_list_html(lang)})
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (p["title"], p["url"])]
    h2 = [(t, i) for l, t, i in heads if l == 2]
    toc = ('<details class="toc" open><summary>%s</summary><ol>%s</ol></details>' % (esc(s["toc"]), "".join('<li><a href="#%s">%s</a></li>' % (i, esc(t)) for t, i in h2))) if len(h2) >= 3 else ""
    legal_meta = ""
    if p.get("effective"):
        legal_meta = '<p class="meta">%s: %s · %s: %s</p>' % (
            esc(s["effective"]), time_tag(p["effective"], lang), esc(s["last_updated"]), time_tag(p.get("updated", p["effective"]), lang))
    top = ""
    facts = ('<ul class="facts">%s</ul>' % "".join('<li><b>%d</b><span>%s</span></li>' % (n, esc(s[k])) for n, k in
             ((15, "mk_langs"), (len(DATA[lang]["article"]), "mk_guides"), (len(DATA[lang]["resource"]), "mk_res"))))
    if p["id"] == "about":   # fact tiles (counted at build) under the intro; TOC collapsed after the first section
        toc = toc.replace('<details class="toc" open>', '<details class="toc">')
        parts = body_html.split("<h2", 2)
        if len(parts) == 3:
            body_html = parts[0] + facts + "<h2" + parts[1] + toc + "<h2" + parts[2]
            toc = ""
    if p["id"] == "partnerships":   # value sentence + 2 CTAs on top; facts (true numbers only) go into the 2nd section; TOC collapsed below the intro
        ways = [i for l_, t_, i in heads if l_ == 2][3:4] or [""]
        top = ('<p class="lead">%s</p><p class="ctas"><a class="btn" href="#form">%s</a> <a class="btn ghost" href="#%s">%s</a></p>'
               % (esc(s["pt_value"]), esc(s["pt_cta_send"]), ways[0], esc(s["pt_cta_ways"])))
        toc = toc.replace('<details class="toc" open>', '<details class="toc">')
        parts = body_html.split("<h2", 2)
        if len(parts) == 3:
            body_html = parts[0] + "<h2" + parts[1] + toc + "<h2" + parts[2]
            toc = ""
        k = [m.end() for m in re.finditer(r"</h2>", body_html)]
        if len(k) >= 2:
            body_html = body_html[:k[1]] + facts + body_html[k[1]:]
    form_html, form_js = contact_form(lang, p["id"]) if p["id"] in ("contact", "partnerships") else ("", "")
    body = '%s<div class="pagebox"><article class="post"><h1>%s</h1>%s%s%s%s%s</article></div>' % (crumbs_html(crumbs), esc(p["title"]), legal_meta, top, toc, body_html, form_html)
    ld = [crumbs_ld(crumbs)]
    if p["id"] == "about":
        ld.append({"@context": "https://schema.org", "@type": "AboutPage", "name": p["title"], "url": BASE + p["url"], "about": {"@id": BASE + "/#org"}})
    else:
        w = {"@context": "https://schema.org", "@type": "WebPage", "name": p["title"], "description": p["description"], "url": BASE + p["url"], "inLanguage": HREFLANG[lang],
             "isPartOf": {"@type": "WebSite", "name": SITE, "url": BASE + home_url(lang)}, "publisher": {"@id": BASE + "/#org"}}
        if p.get("effective"):
            w["datePublished"] = p["effective"]
        if p.get("updated"):
            w["dateModified"] = p["updated"]
        ld.append(w)
    active = {"about": "about", "partnerships": "work"}.get(p["id"], "")
    render(lang, p["url"], p["title"], p["description"], body, alt=alt_for("page", p["id"]), ld=ld, active=active, lastmod=p.get("updated"), seo_title=p.get("seo_title"), scripts=form_js, noindex=unfinished(p))


CORE_LANGS = ("en", "vi")   # tools and resources are indexable here only; other languages stay available (noindex,follow) until Search Console shows impressions (config/seo_keep_indexed.txt)


def url_lang(url):
    seg = url.strip("/").split("/")[0]
    return seg if len(seg) == 2 and seg in PREFIX and seg != "en" else "en"


def tool_res_indexable(url):
    return url_lang(url) in CORE_LANGS or url in keep_indexed()


TAG_MIN_INDEX = 3   # a tag page needs this many articles to be indexable (thin-content rule, docs/SEO-POLICY.md)


def keep_indexed():
    """URLs that must stay indexable although a thin-page rule would noindex them (they have impressions: fill from Search Console, one path per line)."""
    f = os.path.join(REPO, "config", "seo_keep_indexed.txt")
    return {l.strip() for l in open(f, encoding="utf-8") if l.strip() and not l.startswith("#")} if os.path.exists(f) else set()


def keep_indexed_files():
    return {u + "index.html" for u in keep_indexed() if u.endswith("/")}


def tag_thin(lang, t):
    return len(tag_ids(lang, t)) < TAG_MIN_INDEX and tag_url(lang, t) not in keep_indexed()


def tag_built(lang, t):
    """A tag page exists for 2+ articles; outside CORE_LANGS a thin one (noindex anyway) is not generated or linked: ~700 files and ~10 MB of the size budget."""
    return len(tag_ids(lang, t)) >= 2 and not (lang not in CORE_LANGS and tag_thin(lang, t))


def listing(lang, url, h1, sub, cards_html, crumbs, alt, active, desc=None, extra="", noindex=False):
    cards_html = cards_html.replace("<h3>", "<h2>").replace("</h3>", "</h2>")
    if not desc or len(desc) < 60:
        names = [html.unescape(x) for x in re.findall(r'class="stretch"[^>]*>([^<]+)<', cards_html)]
        desc = desc or sub
        for n_ in names[:3]:   # whole titles only, never cut mid-title: a readable snippet, not a keyword list
            if len(desc) + len(n_) + 2 > 150: break
            desc += (" " if desc[-1:] in ".!?。" else "; ") + n_
    body = '%s<h1>%s</h1><p class="sub">%s</p>%s<div class="grid">%s</div>' % (crumbs_html(crumbs), esc(h1), esc(sub), extra, cards_html)
    render(lang, url, h1, desc or sub, body, alt=alt, ld=[crumbs_ld(crumbs)], active=active, noindex=noindex)


def build_indexes(lang):
    s = STR[lang]
    arts = sorted_articles(lang)
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_guides"], PREFIX[lang] + "/guides/")]
    first = DATA[lang]["article"]["tokens"]
    cards = "".join(card_article(a, lang, h="h2") for a in arts)
    body = ('%s<h1>%s</h1><p class="sub">%s</p>%s<div class="grid g3c" id="fg">%s</div>'
            % (crumbs_html(crumbs), esc(s["guides_h1"]), esc(s["guides_sub"]), tabs_html(lang), cards))
    desc = s["guides_sub"] if len(s["guides_sub"]) >= 60 else (s["guides_sub"] + " " + arts[0]["title"])[:155]
    render(lang, PREFIX[lang] + "/guides/", s["guides_h1"], desc, body, alt=alt_prefix("/guides/"), ld=[crumbs_ld(crumbs)], active="guides", scripts="<script>%s</script>" % TABS_JS)
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_resources"], PREFIX[lang] + "/resources/")]
    ress = list(DATA[lang]["resource"].values())
    tok = DATA[lang]["resource"]["tokens"]
    rest = [r for r in ress if r["id"] != "tokens"]
    tabs = tabs_html(lang, base="/resources/").replace('/guides/', '/resources/')
    body = ('%s<h1>%s</h1><p class="sub">%s</p>%s<div class="grid" id="fg">%s%s</div>'
            % (crumbs_html(crumbs), esc(s["res_h1"]), esc(s["res_page_sub"]), tabs, res_card(tok, lang, feat=True, h="h2"), "".join(res_card(r, lang, h="h2") for r in rest)))
    desc = (s["res_page_sub"] + " " + "; ".join(re.sub(r"\s*\((printable|in được)\)\s*$", "", r["title"]) for r in ress))[:152].rsplit(" ", 1)[0] + "…"
    render(lang, PREFIX[lang] + "/resources/", s["res_h1"], desc, body, alt=alt_prefix("/resources/"), ld=[crumbs_ld(crumbs)], active="res", scripts="<script>%s</script>" % TABS_JS)
    # topics (categories) + tags
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_topics"], PREFIX[lang] + "/topics/")]
    cards = "".join('<div class="card"><h3><a class="stretch" href="%s/topics/%s/">%s</a></h3><p>%s</p><p class="meta">%d %s</p></div>' % (
        PREFIX[lang], c, esc(CATS[c][lang]), esc(CATS[c]["d_" + lang]), sum(1 for x in DATA[lang]["article"].values() if x["_m"]["category"] == c), esc(s["guides_count"])) for c in CATS)
    listing(lang, PREFIX[lang] + "/topics/", s["topics_h1"], s["topics_sub"], cards, crumbs, alt_prefix("/topics/"), "guides")
    for c in CATS:
        items = [x for x in sorted_articles(lang) if x["_m"]["category"] == c]
        crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_topics"], PREFIX[lang] + "/topics/"), (CATS[c][lang], "%s/topics/%s/" % (PREFIX[lang], c))]
        listing(lang, "%s/topics/%s/" % (PREFIX[lang], c), CATS[c][lang], CATS[c]["d_" + lang], "".join(card_article(a, lang) for a in items), crumbs,
                {l: "%s/topics/%s/" % (PREFIX[l], c) for l in FULL}, "guides")
    for t, info in TAGS.items():
        if not tag_built(lang, t):
            continue
        items = [DATA[lang]["article"][i] for i in tag_ids(lang, t)]
        label = tag_label(lang, t)
        crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_topics"], PREFIX[lang] + "/topics/"), ("#" + label, tag_url(lang, t))]
        thin = tag_thin(lang, t)   # < TAG_MIN_INDEX articles: still built and linked (noindex,follow), out of the sitemap, no hreflang
        listing(lang, tag_url(lang, t), (s["tag_h1"] % label), (s["tag_desc"] % label), "".join(card_article(a, lang) for a in items), crumbs,
                {lang: tag_url(lang, t)} if thin else {l: tag_url(l, t) for l in FULL if not tag_thin(l, t) and tag_built(l, t)}, "guides", noindex=thin)


APPS = [{"id": "video-maker", "src": "tools/video-maker", "url": "/tools/video-maker/", "t": "vm_title", "d": "vm_card_desc", "cta": "vm_cta"}]


def scope_css(css, prefix=".vm "):
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        sel = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        inner = css[j + 1:k - 1]
        i = k
        if sel.startswith("@media"):
            out.append("%s{%s}" % (sel, scope_css(inner, prefix)))
            continue
        sels = [x.strip() for x in sel.split(",")]
        if any(x in (":root", "*", "body", "html") for x in sels):
            continue
        out.append("%s{%s}" % (",".join(prefix + x for x in sels), inner))
    return "".join(out)


def build_account():
    """/account/ in every language (noindex, no hreflang, not in sitemap). Bundle served from /assets/ (immutable)."""
    if not ACCT_JS:
        return
    if not ACCT_ON:
        return
    write(ACCT_SRC.lstrip("/"), ACCT_JS)
    for l in FULL:
        ui = ACCT_I18N.get(l, ACCT_I18N.get("en", {})).get("ui", {})
        t = ui.get("nav_account", "Account")
        body = '<div id="av-account-page"><noscript><h1>%s</h1><p>%s</p></noscript></div>' % (esc(ui.get("p_title", t)), esc(STR[l]["search_nojs"]))
        render(l, PREFIX[l] + "/account/", t, ui.get("m_sub", ""), body, noindex=True, active="account")


def build_app_pages():
    return  # /tools/video-maker/ is 301-redirected to /apps/script-to-video-studio/ (firebase.json); the Studio replaces it
    for app in APPS:
        src = os.path.join(ROOT, app["src"])
        idx = os.path.join(src, "index.html")
        if not os.path.exists(idx):
            continue
        h = open(idx, encoding="utf-8").read()
        frag = re.search(r'(<div class="grid">.*</div>)</div>\s*<script src="i18n.js">', h, re.S).group(1)
        css = scope_css(re.sub(r"/\*.*?\*/", "", re.search(r"<style>(.*?)</style>", h, re.S).group(1), flags=re.S)) + ".vm .stage{top:76px}.vm .grid{align-items:start}"
        os.makedirs(os.path.join(OUT, app["src"]), exist_ok=True)
        for fn in ("i18n.js", "engine.js", "app.js"):
            shutil.copy(os.path.join(src, fn), os.path.join(OUT, app["src"], fn))
            ALL_FILES.add("/%s/%s" % (app["src"], fn))
        extras = sorted(f for f in os.listdir(os.path.join(ROOT, "static")) if f.startswith("vm-i18n") and f.endswith(".js"))
        has_extra = bool(extras)
        if has_extra:
            write("%s/i18n-extra.js" % app["src"], "\n".join(open(os.path.join(ROOT, "static", f), encoding="utf-8").read() for f in extras))
        for lang in FULL:
            s = STR[lang]
            if "vm_title" not in s:
                continue
            crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_tools"], tools_url(lang)), (s[app["t"]], PREFIX[lang] + app["url"])]
            fl = frag.replace('placeholder="e.g. What is a token in AI?"', 'placeholder="%s"' % esc(s["vm_ph"])).replace('aria-label="Video preview"', 'aria-label="%s"' % esc(s["vm_preview"]))   # static shell localised (JS i18n still swaps labels at load)
            body = ('%s<div class="vm"><p><span class="tag free">%s · <span id="lang"></span></span></p><h1>%s</h1><p class="sub">%s</p>%s</div>'
                    % (crumbs_html(crumbs), esc(s["free_tag"]), esc(s["vm_title"]), esc(s["vm_lead"]), fl))
            scripts = "".join('<script src="/%s/%s"></script>' % (app["src"], f) for f in (["i18n.js"] + (["i18n-extra.js"] if has_extra else []) + ["engine.js", "app.js"]))
            ld = [crumbs_ld(crumbs), {"@context": "https://schema.org", "@type": "WebApplication", "name": s["vm_title"], "description": s["vm_meta_desc"], "url": BASE + PREFIX[lang] + app["url"],
                                      "applicationCategory": "MultimediaApplication", "operatingSystem": "Any", "inLanguage": HREFLANG[lang], "isAccessibleForFree": True,
                                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": BASE + "/#org"}}]
            render(lang, PREFIX[lang] + app["url"], s["vm_title"], s["vm_meta_desc"], body, alt=alt_prefix(app["url"]), ld=ld, active="tools", scripts=scripts,
                   extra_css=css, seo_title=s.get("vm_meta_title"))


def build_tools(lang):
    s = STR[lang]
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_tools"], PREFIX[lang] + "/tools/")]
    js = ("(function(){var t=document.getElementById('t'),c=document.getElementById('o1'),w=document.getElementById('o2'),k=document.getElementById('o3');"
          "function u(){var v=t.value,ch=v.length,wd=(v.trim().match(/\\S+/g)||[]).length;c.textContent=ch;w.textContent=wd;"
          "var a=Math.ceil(ch/4),b=Math.ceil(wd/0.75);var lo=Math.min(a,b),hi=Math.max(a,b);k.textContent=lo===hi?lo:lo+' - '+hi}"
          "t.addEventListener('input',u);u()})();")
    cards = ""
    for app in APPS:
        if app["t"] in s:
            cards += ('<article class="gcard feat" style="--c:#facc15"><div class="gc-art"><svg viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></div>'
                      '<div class="gc-b"><div><span class="tag free">%s</span></div><h2><a class="stretch" href="%s%s">%s</a></h2><p>%s</p></div></article>'
                      % (ICONS["video-maker"], esc(s["free_tag"]), PREFIX[lang], app["url"], esc(s[app["t"]]), esc(s[app["d"]])))
    if lang in APPS_LANGS:
        cards = ('<article class="gcard feat" style="--c:#22d3ee"><div class="gc-art">%s</div><div class="gc-b"><div><span class="tag free">%s</span></div><h2><a class="stretch" href="%s/apps/">%s</a></h2><p>%s</p></div></article>'
                 % (icon_svg("tokens", 56), esc(s["free_tag"]), PREFIX[lang], esc(json.load(open(os.path.join(ROOT, "apps", "i18n", lang + ".json"), encoding="utf-8"))["idx_h1"]),
                    esc(json.load(open(os.path.join(ROOT, "apps", "i18n", lang + ".json"), encoding="utf-8"))["idx_sub"]))) + cards
    cards += ('<article class="gcard" style="--c:#22d3ee"><div class="gc-art">%s</div><div class="gc-b"><div><span class="tag free">%s</span></div><h2><a class="stretch" href="#estimator">%s</a></h2><p>%s</p></div></article>'
              % (icon_svg("tokens", 46), esc(s["free_tag"]), esc(S(lang, "est_card_title")), esc(S(lang, "est_card_desc"))))
    body = ('%s<h1>%s</h1><p class="sub">%s</p><div class="grid">%s</div><section class="tool" id="estimator" style="margin-top:36px"><h2>%s</h2><label for="t">%s</label><textarea id="t" rows="8"></textarea>'
            '<dl class="out"><div><dt>%s</dt><dd id="o1">0</dd></div><div><dt>%s</dt><dd id="o2">0</dd></div><div><dt>%s</dt><dd id="o3">0</dd></div></dl>'
            '<p class="meta">%s</p><p>%s <a href="%s">%s</a> · <a href="%s">%s</a></p></section>'
            % (crumbs_html(crumbs), esc(S(lang, "tools_hub_h1")), esc(S(lang, "tools_hub_sub")), cards, esc(s["tools_est_title"]), esc(s["tools_label"]), esc(s["tools_chars"]), esc(s["tools_words"]),
               esc(s["tools_tokens"]), esc(s["tools_note"]), esc(s["tools_more"]), DATA[lang]["article"]["tokens"]["url"], esc(DATA[lang]["article"]["tokens"]["title"]),
               DATA[lang]["resource"]["tokens"]["url"], esc(DATA[lang]["resource"]["tokens"]["title"])))
    render(lang, PREFIX[lang] + "/tools/", s["tools_h1"], S(lang, "tools_hub_sub"), body, alt={l_: PREFIX[l_] + "/tools/" for l_ in FULL if l_ not in APPS_LANGS}, ld=[crumbs_ld(crumbs)], active="tools", scripts="<script>%s</script>" % js)


def build_search(lang):
    s = STR[lang]
    idx = []
    for a in DATA[lang]["article"].values():
        idx.append({"t": a["title"], "u": a["url"], "d": a["description"], "g": " ".join(tag_label(lang, t) for t in a["_m"]["tagkeys"]) + " " + CATS[a["_m"]["category"]][lang], "k": s["nav_guides"],
                    "i": (re.findall(r' src="([^"]+)"', cover_img(a, lang)) or [""])[0]})
    for r in DATA[lang]["resource"].values():
        idx.append({"t": r["title"], "u": r["url"], "d": r["description"], "g": s["nav_resources"], "k": s["nav_resources"]})
    for pg in DATA[lang]["page"].values():
        if pg["id"] in ("about", "partnerships", "contact", "ai", "accessibility", "affiliate", "disclaimer"):
            idx.append({"t": pg["title"], "u": pg["url"], "d": pg.get("description", ""), "g": s["footer_explore"]})
    if lang in APPS_LANGS:
        for t_, u_, d_ in apps_meta(lang):
            idx.append({"t": t_, "u": u_, "d": d_, "g": s["nav_tools"], "k": s["nav_tools"]})
    if lang not in APPS_LANGS:
        idx.append({"t": s["tools_h1"], "u": PREFIX[lang] + "/tools/", "d": s["tools_sub"], "g": s["nav_tools"]})
    write(PREFIX[lang] + "/search-index.json", json.dumps(idx, ensure_ascii=False, separators=(",", ":")))
    kinds = {"guide": s["nav_guides"], "resource": s["nav_resources"], "tool": s["nav_tools"]}
    # instant title/description match from search-index.json, then full-text Pagefind results (index built on CI, loaded only here)
    js = ("(function(){var i=document.getElementById('q'),o=document.getElementById('res'),n=document.getElementById('cnt'),D=[],P=null,seq=0,K=" + json.dumps(kinds, ensure_ascii=False) + ";"
          "function g(){return new URLSearchParams(location.search).get('q')||''}"
          "function pf(){if(!P)P=import('/pagefind/pagefind.js').then(function(m){return m.options({excerptLength:22}).then(function(){return m})}).catch(function(){return null});return P}"
          "function ex(p,h){var d=new DOMParser().parseFromString('<p>'+h+'</p>','text/html').body.firstChild;[].forEach.call(d.childNodes,function(c){if(c.nodeName==='MARK'){var m=document.createElement('mark');m.textContent=c.textContent;p.appendChild(m)}else p.appendChild(document.createTextNode(c.textContent))})}"
          "function add(u,t,d,k,h,c){var l=document.createElement('li'),a=document.createElement('a'),p=document.createElement('p');a.href=u;a.textContent=t;l.appendChild(a);"
          "if(k){var b=document.createElement('span');b.className='badge';b.textContent=k;l.appendChild(document.createTextNode(' '));l.appendChild(b)}if(h)ex(p,h);else p.textContent=d;l.appendChild(p);"
          "if(c){var m=new Image(128,72);m.src=c;m.alt='';m.loading='lazy';l.className='thumb';l.insertBefore(m,a)}o.appendChild(l)}"
          "function run(){var v=i.value.trim(),lv=v.toLowerCase(),my=++seq;while(o.firstChild)o.removeChild(o.firstChild);if(!v){n.textContent='';return}"
          "var ws=lv.split(/\\s+/),r=[],seen={};D.forEach(function(d){var h=(d.t+' '+d.d+' '+d.g).toLowerCase(),sc=0;for(var k=0;k<ws.length;k++){if(h.indexOf(ws[k])<0)return;if(d.t.toLowerCase().indexOf(ws[k])>=0)sc+=2;sc+=1}r.push([sc,d])});"
          "r.sort(function(a,b){return b[0]-a[0]});r.forEach(function(x){seen[x[1].u]=1;add(x[1].u,x[1].t,x[1].d,x[1].k,'',x[1].i)});n.textContent=r.length?'':" + json.dumps(s["search_none"], ensure_ascii=False) + ";"
          "if(v.length<2)return;pf().then(function(m){return m&&my===seq?m.search(v):null}).then(function(q){return q&&my===seq?Promise.all(q.results.slice(0,24).map(function(x){return x.data()})):null}).then(function(ds){if(!ds||my!==seq)return;"
          "ds.forEach(function(d){if(seen[d.url])return;seen[d.url]=1;add(d.url,(d.meta&&d.meta.title)||d.url,'',K[d.meta&&d.meta.kind],d.excerpt)});if(o.firstChild)n.textContent=''}).catch(function(){})}"
          "i.value=g();fetch(" + json.dumps(PREFIX[lang] + "/search-index.json") + ").then(function(r){return r.json()}).then(function(d){D=d;run()});var tm;i.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(run,160)});i.addEventListener('focus',pf,{once:true});i.focus()})();")
    crumbs = [(s["breadcrumb_home"], home_url(lang)), (s["nav_search"], PREFIX[lang] + "/search/")]
    body = ('%s<h1>%s</h1><form role="search" action="%s/search/" method="get" class="sform"><label for="q">%s</label><input id="q" name="q" type="search" placeholder="%s" autocomplete="off"><button class="btn primary" type="submit">%s</button></form>'
            '<p id="cnt" class="sub" aria-live="polite"></p><ul id="res" class="results"></ul><noscript><p>%s</p></noscript>'
            % (crumbs_html(crumbs), esc(s["search_h1"]), PREFIX[lang], esc(s["search_h1"]), esc(s["search_ph"]), esc(s["search_btn"]), esc(s["search_nojs"])))
    render(lang, PREFIX[lang] + "/search/", s["search_h1"], s["guides_sub"] + " " + s["search_ph"], body, alt=alt_prefix("/search/"), ld=[crumbs_ld(crumbs)], active="search", noindex=True, scripts="<script>%s</script>" % js)


def build_mine(lang):
    """/mine/ (noindex): saved guides, favorite tools, prompts, export/import. All data stays in this browser (docs/MINE-STORAGE.md)."""
    m = MINE_STR.get(lang, MINE_STR["en"])
    body = '<div id="mine-page"><h1>%s</h1><p class="sub">%s</p><noscript><p>%s</p></noscript></div>' % (esc(m["mi"]), esc(m["sub"]), esc(STR[lang]["search_nojs"]))
    render(lang, PREFIX[lang] + "/mine/", m["mi"], "%s %s · %s · %s." % (m["sub"], m["hg"], m["ht"], m["hp"]), body, noindex=True, feed=False)


def build_feed(lang):
    s = STR[lang]
    items = ""
    for a in sorted_articles(lang):
        dt = datetime.strptime(a["date"], "%Y-%m-%d").replace(tzinfo=timezone.utc)
        items += ("<item><title>%s</title><link>%s%s</link><guid isPermaLink=\"true\">%s%s</guid><pubDate>%s</pubDate><description>%s</description></item>"
                  % (esc(a["title"]), BASE, a["url"], BASE, a["url"], format_datetime(dt), esc(a["description"])))
    xml = ('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>%s</title><link>%s%s</link>'
           '<description>%s</description><language>%s</language><atom:link href="%s%s/feed.xml" rel="self" type="application/rss+xml"/>%s</channel></rss>'
           % (esc(SITE), BASE, home_url(lang), esc(s["feed_desc"]), s["html_lang"], BASE, PREFIX[lang], items))
    write(PREFIX[lang] + "/feed.xml", xml)


def build_404():
    """Firebase hosting serves only the root /404.html (no per-folder 404), so build one full localised page per language
    at /<lang>/404.html and let the root page swap itself for the one matching the URL prefix."""
    langs = [l for l in FULL if l != "en"]
    # document.open() drops the English page's listeners; on any failure the English page is shown again
    swap = ("(function(){var p=location.pathname.split('/')[1];if(%s.indexOf(p)<0)return;var d=document,h=d.documentElement;h.style.visibility='hidden';"
            "var show=function(){h.style.visibility=''};var q=fetch('/'+p+'/404.html').then(function(r){if(!r.ok)throw 0;return r.text()});q.catch(function(){});"
            "addEventListener('load',function(){q.then(function(t){d.open();d.write(t);d.close()}).catch(show)})})();" % json.dumps(langs))
    for l in ["en"] + langs:
        s = STR[l]
        home = home_url(l)
        body = ('<h1>%s</h1><p>%s</p><p><a class="btn primary" href="%s">%s</a> <a class="btn" href="%s/guides/">%s</a> <a class="btn" href="%s/search/">%s</a></p>'
                % (esc(s["not_found"]), esc(s["not_found_text"]), home, esc(s["breadcrumb_home"]), PREFIX[l], esc(s["nav_guides"]), PREFIX[l], esc(s["nav_search"])))
        render(l, PREFIX[l] + "/404.html", s["not_found"], s["not_found_text"], body, noindex=True, feed=l == "en",
               scripts="<script>%s</script>" % swap if l == "en" else "")


def build_pwa():
    mf = json.load(open(os.path.join(REPO, "brand", "final4", "favicon", "site.webmanifest"), encoding="utf-8"))
    mf.update({"id": "/", "scope": "/", "lang": "en", "dir": "auto", "categories": ["education", "productivity"], "display": "standalone", "orientation": "any",
               "shortcuts": [{"name": "Guides", "url": "/guides/", "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192"}]},
                             {"name": "Tools", "url": "/tools/", "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192"}]},
                             {"name": "Search", "url": "/search/", "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192"}]}]})
    write("site.webmanifest", json.dumps(mf, ensure_ascii=False, indent=1))
    BUILD_H.update(SW_JS.encode())   # SW logic changes always bump the cache version
    off = {l: PREFIX[l] + "/offline/" for l in FULL}
    write("sw.js", SW_JS % (BUILD_H.hexdigest()[:10], json.dumps(off)))
    alt = {l: PREFIX[l] + "/offline/" for l in FULL}
    for l in FULL:
        h, p = OFFLINE[l]
        body = '<div id="nf"><h1>%s</h1><p>%s</p><p><a class="btn primary" href="%s">%s</a></p></div>' % (esc(h), esc(p), home_url(l), esc(STR[l]["breadcrumb_home"]))
        render(l, alt[l], h, p if len(p) >= 50 else p + " · " + SITE + " · " + STR[l]["label"], body, alt=alt, noindex=True)


def header_logo(svg, ink):
    """Header lockup from the brand file: no background plate, cropped to the mark, wordmark enlarged and centred on it (the brand files stay untouched)."""
    svg, n = re.subn(r'<rect width="535\.0" height="150\.0" fill="[^"]+"/>', "", svg)
    cut = svg.index('<path d="M153 124')   # first stroke of the wordmark
    if n != 1:
        raise SystemExit("header logo: background plate not found")
    head = svg[:cut].replace('viewBox="0 0 535.0 150.0" width="535.0" height="150.0"', 'viewBox="25 25 535 100" width="535" height="100"')
    words = re.sub(r'stroke="#00(?:f3ff|a3bd)"', 'stroke="%s"' % ink, svg[cut:].replace("</svg>", ""))
    return head + '<g transform="translate(143 75) scale(1.15) translate(-149.4 -106)">' + words + "</g></svg>"


def build_assets():
    """Final brand kit (brand/final): favicons + manifest icons + OG images from brand/final/site, logo from brand/final/logo."""
    fin = os.path.join(REPO, "brand", "final4")
    fav = os.path.join(fin, "favicon")
    os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
    for fn in os.listdir(fav):
        src = os.path.join(fav, fn)
        if fn == "site.webmanifest" or not os.path.isfile(src):
            continue
        dst = os.path.join(OUT, "img", fn) if fn in ("og-default.png", "twitter-card.png") else os.path.join(OUT, fn)
        shutil.copy(src, dst)
        ALL_FILES.add(dst.replace(OUT, ""))
    for fn in ("og-default.png", "twitter-card.png"):   # final5 social cards override the final4 ones
        f5 = os.path.join(REPO, "brand", "final5", fn)
        if os.path.isfile(f5):
            shutil.copy(f5, os.path.join(OUT, "img", fn))
        shrink_png(os.path.join(OUT, "img", fn))
    shutil.copy(os.path.join(fin, "logo", "logo-horizontal-dark.svg"), os.path.join(OUT, "img", "logo-horizontal.svg"))
    ALL_FILES.add("/img/logo-horizontal.svg")
    shutil.copy(os.path.join(fin, "logo", "logo-horizontal-light.svg"), os.path.join(OUT, "img", "logo-horizontal-light.svg"))
    ALL_FILES.add("/img/logo-horizontal-light.svg")
    for theme, ink in (("dark", "#6fb6cc"), ("light", "#0e6e85")):
        name = "logo-header-%s.svg" % theme
        with open(os.path.join(fin, "logo", "logo-horizontal-%s.svg" % theme), encoding="utf-8") as f:
            svg = header_logo(f.read(), ink)
        with open(os.path.join(OUT, "img", name), "w", encoding="utf-8") as f:
            f.write(svg)
        ALL_FILES.add("/img/" + name)
    rs = os.path.join(ROOT, "static", "resources")   # resource illustrations (SVG) -> /img/resources/
    if os.path.isdir(rs):
        os.makedirs(os.path.join(OUT, "img", "resources"), exist_ok=True)
        for fn in os.listdir(rs):
            if fn.endswith((".svg", ".png", ".webp")):
                shutil.copy(os.path.join(rs, fn), os.path.join(OUT, "img", "resources", fn))
                ALL_FILES.add("/img/resources/" + fn)
    shots = os.path.join(ROOT, "static", "shots")   # real tool screenshots (tests/tool_shots.py) -> /img/shots/<lang>/
    for r, _, fs in os.walk(shots):
        for fn in fs:
            rel = os.path.relpath(os.path.join(r, fn), shots).replace(os.sep, "/")
            os.makedirs(os.path.dirname(os.path.join(OUT, "img", "shots", rel)), exist_ok=True)
            shutil.copy(os.path.join(r, fn), os.path.join(OUT, "img", "shots", rel))
            ALL_FILES.add("/img/shots/" + rel)
    logo = os.path.join(REPO, "brand", "logo")
    try:
        from PIL import Image
    except ImportError:
        warn("Pillow missing: channel avatars skipped")
        return
    for cid in ACCENT:
        for src in (os.path.join(REPO, BRAND_MANIFEST.get(cid, {}).get("yt_avatar", "missing")), os.path.join(logo, "channels", "avatar.%s.png" % cid), os.path.join(REPO, "brand", "out", "avatar.%s.png" % cid)):
            if os.path.exists(src):
                Image.open(src).convert("RGBA").resize((128, 128), Image.LANCZOS).save(os.path.join(OUT, "img", "avatar-%s.png" % cid), optimize=True)
                break


def build_admin():
    """Copy the owner-only dashboard to /admin/ (noindex). Auth + Firestore rules stay unchanged."""
    src = os.path.join(REPO, "dashboard")
    if not os.path.exists(os.path.join(src, "index.html")):
        warn("dashboard/index.html missing: /admin/ skipped")
        return
    for fn in sorted(os.listdir(src)):
        if fn.endswith(".html"):
            h = open(os.path.join(src, fn), encoding="utf-8").read()
            h = h.replace("<head>", '<head><meta name="robots" content="noindex,nofollow">', 1)
            if fn == "login.html":  # clean URLs serve it at /admin/login/, so a relative ./ would point to itself
                h = h.replace('url=./', 'url=/admin/').replace('href="./"', 'href="/admin/"')
            write("admin/" + fn, h)
    cfg = os.path.join(src, "config.js")
    if os.path.exists(cfg):
        keep = [l for l in open(cfg, encoding="utf-8").read().split("\n") if "OWNER_EMAILS" not in l]
        write("admin/config.js", "\n".join(keep))
    for sub in ("css", "js", "img", "fonts"):  # multi-file dashboard assets
        d = os.path.join(src, sub)
        if os.path.isdir(d):
            for root, _, files in os.walk(d):
                for fn in files:
                    rel = os.path.relpath(os.path.join(root, fn), src).replace(os.sep, "/")
                    p = os.path.join(root, fn)
                    if fn.endswith((".css", ".js", ".json", ".svg", ".txt")):
                        write("admin/" + rel, open(p, encoding="utf-8").read())
                    else:
                        dst = os.path.join(OUT, "admin", rel)
                        os.makedirs(os.path.dirname(dst), exist_ok=True)
                        shutil.copy(p, dst)
                        ALL_FILES.add("/admin/" + rel)


def build_llms():
    """/llms.txt for answer engines: plain summary + canonical links (no hidden text)."""
    L = ["# %s" % SITE, "", "> %s" % STR["en"]["meta_home_desc"], "", "Free, plain-language AI guides and printable resources. Each guide is also available as raw Markdown at its URL with `.md` appended instead of the trailing slash.", "", "## Guides"]
    for a in sorted_articles("en"):
        L.append("- [%s](%s%s): %s" % (a["title"], BASE, a["url"], a["description"]))
    L += ["", "## Free resources"]
    for r in DATA["en"]["resource"].values():
        L.append("- [%s](%s%s): %s" % (r["title"], BASE, r["url"], r["description"]))
    L += ["", "## About", "- [About](%s%s)" % (BASE, page_url("en", "about")), "- [AI-content policy](%s%s)" % (BASE, page_url("en", "ai")), "", "## Other languages"]
    for l in ORDER:
        if l != "en":
            L.append("- [%s](%s%s)" % (STR[l]["label"], BASE, home_url(l)))
    write("ads.txt", ("google.com, %s, DIRECT, f08c47fec0942fa0\n" % ADS["publisher_id"].replace("ca-", "")) if ADS.get("publisher_id") else "# ads.txt: no ad network account yet. Add the seller lines from your network here (see docs/ADS-READINESS.md).\n")
    write("llms.txt", "\n".join(L) + "\n")




def apps_meta(lang):
    """(title, url, desc) per free tool from site/apps (EN/VI only)"""
    out = []
    try:
        base_d = os.path.join(ROOT, "apps", "tools")
        for t in sorted(os.listdir(base_d)):
            mp = os.path.join(base_d, t, "meta.json")
            if os.path.exists(mp):
                m = json.load(open(mp, encoding="utf-8"))["lang"].get(lang)
                if not m and _BA and lang in _BA.BUNDLES:
                    m = _BA.BUNDLES[lang].get("tools", {}).get(t, {}).get("lang")
                m = m or json.load(open(mp, encoding="utf-8"))["lang"]["en"]
                out.append((m["name"], "%s/apps/%s/" % (PREFIX[lang], t), m["card"]))
    except Exception as e:
        warn("apps meta: %s" % e)
    return out


_AT = {}


def tool_box(lang, a, s):
    """'Free tool' box linking an article to its /apps tools (config/article_tools.json): retention + internal links."""
    if lang not in APPS_LANGS:
        return ""
    if not _AT:
        try:
            _AT["map"] = json.load(open(os.path.join(REPO, "config", "article_tools.json"), encoding="utf-8"))
        except Exception as e:
            warn("article_tools: %s" % e)
            _AT["map"] = {}
    ids = [t for t in _AT["map"].get(a["id"], []) if t][:2]
    if not ids:
        return ""
    if lang not in _AT:
        _AT[lang] = {u.rstrip("/").rsplit("/", 1)[-1]: (n, u, d) for n, u, d in apps_meta(lang)}
    out = []
    for t in ids:
        m = _AT[lang].get(t)
        if not m or m[1] in a["body"]:
            continue
        out.append('<a class="tool-card" href="%s"><span class="free">%s</span><strong>%s</strong><span>%s</span></a>' % (m[1], esc(s["free_tag"]), esc(m[0]), esc(m[2])))
    return ('<aside class="toolbox"><h2>%s</h2>%s</aside>' % (esc(s["nav_tools"]), "".join(out))) if out else ""


PF_PAL = []


def pf_palette_asset():
    """Small cached script: registers Pagefind article search as a source of the /apps ⌘K palette (lazy: index loads on the first 2+ char query)."""
    if not PF_PAL:
        lab = {l: {"h": STR[l]["nav_guides"], "guide": STR[l]["nav_guides"], "resource": STR[l]["nav_resources"]} for l in FULL}
        js = ("(function(){var L=%s,lg=(document.documentElement.lang||'en').toLowerCase().split('-')[0],T=L[lg]||L.en,P=null;"
              "function src(q){q=(q||'').trim();if(q.length<2)return Promise.resolve([]);"
              "if(!P)P=import('/pagefind/pagefind.js').then(function(m){return m.options({excerptLength:12}).then(function(){return m})}).catch(function(){return null});"
              "return P.then(function(m){return m?m.search(q):null}).then(function(r){return r?Promise.all(r.results.slice(0,12).map(function(x){return x.data()})):[]})"
              ".then(function(ds){return ds.filter(function(d){return d.meta&&d.meta.kind!=='tool'}).slice(0,6).map(function(d){return {n:d.meta.title||d.url,u:d.url,s:T[d.meta.kind]||''}})}).catch(function(){return []})}"
              "function go(){var K=window.AppKit;if(K&&K.palette&&K.palette.addSource){K.palette.addSource(T.h,src,6);return true}return false}"
              "if(!go())document.addEventListener('DOMContentLoaded',go,{once:true})})();") % json.dumps(lab, ensure_ascii=False)
        PF_PAL.append("assets/pf-palette-%s.js" % hashlib.md5(js.encode()).hexdigest()[:8])
        write(PF_PAL[0], js)
    return PF_PAL[0]


def build_apps_hub():
    """Merge the free-tools hub (site/apps) into the site: real header/footer, shared tokens/theme, sitemap entries."""
    ap_dir = os.path.join(ROOT, "apps")
    if not os.path.exists(os.path.join(ap_dir, "build_apps.py")):
        return
    sys.path.insert(0, ap_dir)
    import importlib
    ba = importlib.import_module("build_apps")
    css_name = CSS_FILE[len("assets/"):]
    alt = {l: PREFIX[l] + "/apps/" for l in APPS_LANGS}
    head_extra = '<link rel="stylesheet" href="/assets/%s">%s%s' % (css_name, shared_js("pwa", PWA_JS), BEACON)
    built = ba.build(out_dir=OUT, base=BASE, header_fn=lambda lang, ui: header(lang, alt, active="tools"), footer_fn=lambda lang, ui: footer(lang) + bottom_nav(lang, "tools"), head_extra=head_extra)
    for base_ in [os.path.join(OUT, (PREFIX[l_] + "/apps").lstrip("/")) for l_ in APPS_LANGS]:   # links from tools to guides that are still scheduled -> plain text until they publish
        for root, _, fs in os.walk(base_):
            for fn in fs:
                if fn.endswith(".html"):
                    fp = os.path.join(root, fn)
                    h0 = open(fp, encoding="utf-8").read()
                    h1 = re.sub(r'<a\b[^>]*\shref="(?:%s)?(/[^"#?]*)"[^>]*>(.*?)</a>' % re.escape(BASE), lambda m: m.group(2) if m.group(1) in FUTURE_URLS else m.group(0), h0, flags=re.S)
                    def _cut(m):   # same 155-char description cap as render()
                        d_ = html.unescape(m.group(2))
                        if len(d_) <= 155:
                            return m.group(0)
                        return m.group(1) + esc(d_[:154].rsplit(" ", 1)[0].rstrip(" ,;:.-") + "\u2026") + '"'
                    h1 = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")([^"]*)"', _cut, h1)
                    if re.search(r"/apps/c/[^/]+/index\.html$", fp) and 'name="robots"' not in h1 and ("/" + os.path.relpath(fp, OUT)) not in keep_indexed_files():   # thin category listings: noindex,follow, out of the sitemap
                        h1 = h1.replace("<head>", '<head><meta name="robots" content="noindex,follow">', 1)
                    _u = "/" + os.path.relpath(fp, OUT).replace("index.html", "")
                    if fn == "index.html" and ('content="noindex' in h1 or not tool_res_indexable(_u)):   # noindex page (thin category, non-core language): no hreflang at all
                        if 'name="robots"' not in h1:
                            h1 = h1.replace("<head>", '<head><meta name="robots" content="noindex,follow">', 1)
                        h1 = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">', "", h1)
                    elif fn == "index.html":   # indexable page: hreflang only to indexable alternates
                        h1 = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="%s([^"]*)">' % re.escape(BASE), lambda m: m.group(0) if (tool_res_indexable(m.group(1)) and "/apps/c/" not in m.group(1)) or "x-default" in m.group(0) else "", h1)
                    h1 = h1.replace('<a href="//">', '<a href="/">')
                    h1 = h1.replace('<html lang="pt"', '<html lang="pt-BR"', 1)   # same language code as the pt guides, so Pagefind builds one pt-BR index   # en breadcrumb "Home" was protocol-relative "//" (found by lychee)
                    if "data-pf-pal" not in h1 and "</body>" in h1:   # ⌘K palette: + Articles from Pagefind (AppKit.palette.addSource, owned by site/apps)
                        h1 = h1.replace("</body>", '<script defer data-pf-pal src="/%s"></script></body>' % pf_palette_asset(), 1)
                    if 'class="xhead" data-listen>' in h1 and "data-pagefind-body" not in h1:   # Pagefind: index the tool text only (kind = tool)
                        h1 = h1.replace('class="xhead" data-listen>', 'class="xhead" data-listen data-pagefind-body data-pagefind-meta="kind:tool">', 1).replace('class="xtra" data-listen>', 'class="xtra" data-listen data-pagefind-body>')
                    if h1 != h0:
                        open(fp, "w", encoding="utf-8").write(h1)
    for l_ in APPS_LANGS:
        for root, _, fs in os.walk(os.path.join(OUT, (PREFIX[l_] + "/apps").lstrip("/"))):
            for fn in fs:
                ALL_FILES.add(os.path.join(root, fn).replace(OUT, ""))
    sm = os.path.join(OUT, "apps", "sitemap-apps.xml")
    if os.path.exists(sm):
        x = open(sm, encoding="utf-8").read()
        for blk in re.findall(r"<url>(.*?)</url>", x, re.S):
            loc = re.search(r"<loc>%s(.*?)</loc>" % re.escape(BASE), blk).group(1)
            if re.search(r"/apps/c/[^/]+/$", loc) and loc not in keep_indexed():
                continue
            if not tool_res_indexable(loc):
                continue
            lm = (re.search(r"<lastmod>(.*?)</lastmod>", blk) or [None, ""])[1] or app_lastmod(loc)
            alts = {}
            for hl, href in re.findall(r'hreflang="([^"]+)" href="%s([^"]*)"' % re.escape(BASE), blk):
                for l_ in APPS_LANGS:
                    if HREFLANG[l_] == hl and tool_res_indexable(href):
                        alts[l_] = href
            SITEMAP.append((loc, lm, alts or {"en": loc}))
        os.remove(sm)
        ALL_FILES.discard("/apps/sitemap-apps.xml")


_GIT = {}


def git_date(*paths):
    """Day of the last commit touching these paths; "" when unknown (no git, or a shallow clone, which would report the deploy commit)."""
    if None not in _GIT:
        r = subprocess.run(["git", "-C", REPO, "rev-parse", "--is-shallow-repository"], capture_output=True, text=True)
        _GIT[None] = r.returncode == 0 and r.stdout.strip() == "false"
        if not _GIT[None]:
            warn("sitemap: git history unavailable (shallow clone?), undated pages get no lastmod")
    if not _GIT[None]:
        return ""
    if paths not in _GIT:
        _GIT[paths] = subprocess.run(["git", "-C", REPO, "log", "-1", "--format=%cs", "--"] + list(paths), capture_output=True, text=True).stdout.strip()
    return _GIT[paths]


def app_lastmod(url):
    parts = url.strip("/").split("/")
    lang = parts.pop(0) if parts[0] != "apps" else "en"
    strings = "site/apps/%s/%s.json" % ("i18n" if os.path.exists(os.path.join(ROOT, "apps", "i18n", lang + ".json")) else "lang", lang)
    tool = parts[1] if len(parts) > 1 else ""
    if tool == "compare":
        return git_date("site/apps/data/models.json", "site/apps/compare.py")
    if tool and os.path.isdir(os.path.join(ROOT, "apps", "tools", tool)):
        return git_date("site/apps/tools/" + tool, strings)
    return git_date("site/apps/registry.json", strings)


def page_file(url):
    return os.path.join(OUT, url.lstrip("/"), "index.html") if url.endswith("/") else os.path.join(OUT, url.lstrip("/"))


def main_html(h):
    m = re.search(r"<main\b.*?</main>", h, re.S)
    return m.group(0) if m else h


def fill_lastmod():
    """Home, listings, topics, tags: newest dated page they link to. Anything still unknown stays without <lastmod>."""
    known = {u: lm for u, lm, _ in SITEMAP if lm}
    for _ in range(2):   # 2nd pass: indexes of indexes (/topics/ -> topic pages)
        for url, lm, _a in SITEMAP:
            if not lm and url not in known:
                links = re.findall(r'href="(/[^"#?]*)"', main_html(open(page_file(url), encoding="utf-8").read()))
                d = max((known[h] for h in links if h in known and h != url), default="")
                if d:
                    known[url] = d
    SITEMAP[:] = [(u, min(lm or known.get(u, ""), TODAY), a) for u, lm, a in SITEMAP]


def write_page_hashes():
    """url -> hash of title, description and main text; indexnow.py compares it with the live copy to ping only changed URLs."""
    d = {}
    for url, _, _ in SITEMAP:
        h = open(page_file(url), encoding="utf-8").read()
        head = re.findall(r'<title>[^<]*</title>|<meta name="description"[^>]*>', h)
        text = re.sub(r"<(script|style)\b.*?</\1>|<[^>]+>", " ", main_html(h), flags=re.S)
        d[BASE + url] = hashlib.sha1(" ".join(head + text.split()).encode()).hexdigest()[:12]
    write("page-hashes.json", json.dumps(d, sort_keys=True, separators=(",", ":")))


def md_headers():
    """Raw .md copies: noindex (static rule) + a canonical Link header per file (Firebase cannot template it, so CI adds one rule per file)."""
    rules = []
    for r_, _, fs in os.walk(OUT):
        for fn in sorted(fs):
            if fn.endswith(".md"):
                p = os.path.join(r_, fn)[len(OUT):].replace(os.sep, "/")
                if os.path.exists(page_file(p[:-3] + "/")):
                    rules.append({"source": p, "headers": [{"key": "Link", "value": '<%s%s/>; rel="canonical"' % (BASE, p[:-3])}]})
    rules.sort(key=lambda x: x["source"])
    if os.environ.get("CI"):   # only the deploy machine rewrites the tracked config
        f = os.path.join(ROOT, "firebase.json")
        cfg = json.load(open(f, encoding="utf-8"))
        h = cfg["hosting"]["headers"]
        cfg["hosting"]["headers"] = [x for x in h if not x["source"].endswith(".md") or "*" in x["source"]] + rules
        json.dump(cfg, open(f, "w", encoding="utf-8"), indent=1)
    return rules


def build_seo():
    AI_BOTS = ["GPTBot", "CCBot", "ClaudeBot", "anthropic-ai", "Google-Extended", "Bytespider", "Amazonbot", "PetalBot", "Applebot-Extended", "meta-externalagent", "Diffbot", "ImagesiftBot", "omgili"]   # mass AI-training crawlers
    SEARCH_BOTS = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "Claude-SearchBot", "Claude-User", "Applebot"]   # search / answer-engine crawlers stay allowed
    rb = "User-agent: *\nAllow: /\nDisallow: /search/\nDisallow: /vi/search/\nDisallow: /account/\nDisallow: /trap/\n\n"
    rb += "".join("User-agent: %s\nAllow: /\nDisallow: /search/\nDisallow: /account/\nDisallow: /trap/\n\n" % bot for bot in SEARCH_BOTS)
    rb += "".join("User-agent: %s\nDisallow: /\n\n" % bot for bot in AI_BOTS) + "Sitemap: %s/sitemap_index.xml\nSitemap: %s/sitemap.xml\n" % (BASE, BASE)
    write("robots.txt", rb)
    wk = os.path.join(ROOT, ".well-known")
    if os.path.isdir(wk):   # security.txt, ai.txt (owned by the security session)
        for fn in sorted(os.listdir(wk)):
            if fn != "README.md" and os.path.isfile(os.path.join(wk, fn)):
                write(".well-known/" + fn, open(os.path.join(wk, fn), encoding="utf-8").read())
    fill_lastmod()
    write_page_hashes()
    rows = []
    for url, lm, alt in sorted(set((u, l, tuple(sorted(a.items()))) for u, l, a in SITEMAP)):
        alt = dict(alt)
        links = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (HREFLANG[l], BASE, alt[l]) for l in ORDER if l in alt)
        if links:
            links += '<xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>' % (BASE, alt.get("en", url))
        rows.append("<url><loc>%s%s</loc>%s%s</url>" % (BASE, url, "<lastmod>%s</lastmod>" % lm if lm else "", links))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">%s</urlset>' % re.sub(r"<xhtml:link [^>]*/>", "", "".join(rows)))
    # per-language sitemaps + sitemap index. hreflang lives only there: sitemap.xml stays the full URL list (security/metrics
    # monitors read it) without repeating ~2 MB of alternates (public/ size budget)
    by = {}
    for r_ in rows:
        path = re.search(r"<loc>%s([^<]*)</loc>" % re.escape(BASE), r_).group(1)
        seg = path.strip("/").split("/")[0]
        lg = seg if seg in PREFIX and PREFIX[seg] == "/" + seg else "en"
        by.setdefault(lg, []).append(r_)
    idx = ""
    for lg in ORDER:
        if lg in by:
            write("sitemaps/%s.xml" % lg, '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">%s</urlset>' % "".join(by[lg]))
            lm_ = max(re.findall(r"<lastmod>([^<]*)</lastmod>", "".join(by[lg])), default="")
            idx += "<sitemap><loc>%s/sitemaps/%s.xml</loc>%s</sitemap>" % (BASE, lg, "<lastmod>%s</lastmod>" % lm_ if lm_ else "")
    if _VB and _VB.write_sitemap(write, BASE):   # public videos only (outside /sitemaps/: those must equal sitemap.xml)
        idx += "<sitemap><loc>%s/sitemap-video.xml</loc></sitemap>" % BASE
    write("sitemap_index.xml", '<?xml version="1.0" encoding="UTF-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</sitemapindex>' % idx)


def check_links():
    bad = 0
    for root, _, files in os.walk(OUT):
        for fn in files:
            if not fn.endswith(".html"):
                continue
            h = open(os.path.join(root, fn), encoding="utf-8").read()
            for href in re.findall(r'href="(/[^"#?]*)', h):
                if href in ALL_FILES or (href.endswith("/") and href + "index.html" in ALL_FILES) or os.path.exists(os.path.join(OUT, href.lstrip("/"))):
                    continue
                bad += 1
                warn("broken link %s in %s" % (href, os.path.relpath(os.path.join(root, fn), OUT)))
    return bad


_BLOCK = re.compile(r'<script( id="([\w-]+)" type="application/json"| type="application/json" id="([\w-]+)")?>(.*?)</script>', re.S)


def share_inline_blocks(min_len=600, min_pages=3):
    """Inline scripts and JSON blobs repeated on several pages become one hashed, cacheable file each.
    A JSON blob's file re-creates the same <script type=application/json id=..> element in place, so readers are unchanged."""
    pages = []
    for r_, _, fs in os.walk(OUT):
        if os.path.relpath(r_, OUT).split(os.sep)[0] == "admin":
            continue
        pages += [os.path.join(r_, f_) for f_ in fs if f_.endswith(".html")]
    key = lambda m: (m.group(2) or m.group(3) or "", m.group(4))
    seen = {}
    for p in pages:
        for m in _BLOCK.finditer(open(p, encoding="utf-8").read().partition("</head>")[2]):   # <head> stays inline: no extra render-blocking request
            if len(m.group(4)) >= min_len:
                seen.setdefault(key(m), set()).add(p)
    urls = {}
    for (el, body), ps in seen.items():
        if len(ps) < min_pages:
            continue
        js = body if not el else ("(function(){var s=document.createElement('script');s.type='application/json';s.id=%s;s.textContent=%s;document.currentScript.after(s)})();"
                                  % (json.dumps(el), json.dumps(body, ensure_ascii=False)))
        rel = "assets/js/%s.js" % hashlib.md5(js.encode("utf-8")).hexdigest()[:12]
        write(rel, js)
        urls[(el, body)] = "/" + rel
    for p in pages:
        t = open(p, encoding="utf-8").read()
        head, sep, rest = t.partition("</head>")
        n = head + sep + _BLOCK.sub(lambda m: '<script src="%s"></script>' % urls[key(m)] if key(m) in urls else m.group(0), rest)
        if n != t:
            open(p, "w", encoding="utf-8").write(n)


_I18N = re.compile(r'<script id="i18n" type="application/json">(.*?)</script>', re.S)


def share_i18n_common(min_pages=3):
    """The #i18n JSON of the tool pages repeats most strings on every page of a language. The identical key/value pairs move to
    one hashed file per language, which merges them back into the same element before any later script reads it."""
    groups = {}
    for r_, _, fs in os.walk(OUT):
        for f_ in fs:
            if f_.endswith(".html") and os.path.relpath(r_, OUT).split(os.sep)[0] != "admin":
                p = os.path.join(r_, f_)
                t = open(p, encoding="utf-8").read()
                m = _I18N.search(t)
                lang = re.search(r'<html[^>]* lang="([^"]+)"', t)
                if m and lang:
                    groups.setdefault(lang.group(1), []).append((p, json.loads(m.group(1))))
    for lang, items in sorted(groups.items()):
        if len(items) < min_pages:
            continue
        common = {k: v for k, v in items[0][1].items() if all(k in d and d[k] == v for _, d in items[1:])}
        if not common:
            continue
        js = ("(function(){var e=document.currentScript.previousElementSibling,o=%s,d=JSON.parse(e.textContent);"
              "for(var k in d)o[k]=d[k];e.textContent=JSON.stringify(o)})();" % json.dumps(common, ensure_ascii=False, separators=(",", ":")))
        rel = "assets/js/i18n-%s.js" % hashlib.md5(js.encode("utf-8")).hexdigest()[:12]
        write(rel, js)
        for p, d in items:
            own = json.dumps({k: v for k, v in d.items() if k not in common}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            tag = '<script id="i18n" type="application/json">%s</script><script src="/%s"></script>' % (own, rel)
            t = open(p, encoding="utf-8").read()
            open(p, "w", encoding="utf-8").write(_I18N.sub(lambda m: tag, t, count=1))


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    build_assets()
    write(CSS_FILE, SITE_CSS)
    for l in FULL:
        build_home(l)
        build_indexes(l)
        for a in DATA[l]["article"].values():
            build_article(l, a)
        for r in DATA[l]["resource"].values():
            build_resource(l, r)
        for p in DATA[l]["page"].values():
            build_page(l, p)
        if l not in APPS_LANGS:   # EN/VI: /tools/ redirects to the /apps/ dashboard
            build_tools(l)
        build_search(l)
        build_mine(l)
        build_feed(l)
    build_app_pages()
    for _f in FX_FILES:   # pixelfx effects + site player, loaded lazily by mine.js (MIT, NOTICE.txt alongside)
        _t = _f.replace(os.sep, "/")
        if _t.endswith(".md"):   # licence notes ship as .txt: a .md in public/ needs a canonical Link header rule (seo_audit), and there is no page to point at
            _t = _t[:-3] + ".txt"
        write(FX_BASE.lstrip("/") + "/" + _t, open(os.path.join(FX_DIR, _f), encoding="utf-8").read())
    for _l, (_u, _j) in MINE_SRC.items():
        write(_u.lstrip("/"), _j)
    build_account()
    for l in STUB:
        build_stub(l)
    build_404()
    build_pwa()
    build_admin()
    build_apps_hub()
    share_i18n_common()
    share_inline_blocks()
    build_seo()
    build_llms()
    md_headers()
    check_links()
    since = (datetime.strptime(TODAY, "%Y-%m-%d") - timedelta(days=2)).strftime("%Y-%m-%d")   # last 3 days, so a missed cron day is still pinged
    new = [BASE + a["url"] for l in FULL for a in DATA[l]["article"].values() if a.get("_pa") and a["date"] >= since]
    t_now = datetime.strptime(NOW, "%Y-%m-%dT%H:%M")
    due_now = [BASE + a["url"] for l in FULL for a in DATA[l]["article"].values() if a.get("_pa") and timedelta(0) <= t_now - datetime.strptime(a["_pa"], "%Y-%m-%dT%H:%M") < timedelta(hours=3, minutes=30)]
    open(os.path.join(ROOT, "due-now.txt"), "w", encoding="utf-8").write("\n".join(due_now) + ("\n" if due_now else ""))   # articles that became due in the last 3.5 h (cron runs every 3 h): deploy trigger
    if CFG.get("indexnow_key"):
        write("%s.txt" % CFG["indexnow_key"], CFG["indexnow_key"])   # IndexNow ownership proof (public by design)
    open(os.path.join(ROOT, "new-urls.txt"), "w", encoding="utf-8").write("\n".join(new) + ("\n" if new else ""))   # for IndexNow pings (not deployed)
    n_html = sum(1 for f in ALL_FILES if f.endswith(".html"))
    tot = html_b = html_n = 0   # /admin/ "Upgrade advisor": hosting storage + CI size budget (owner-only page, behind Cloudflare Access)
    for r_, _, fs in os.walk(OUT):
        for f_ in fs:
            z = os.path.getsize(os.path.join(r_, f_)); tot += z
            if f_.endswith(".html"): html_b += z; html_n += 1
    write("admin/build-stats.json", json.dumps({"built_at": NOW, "public_bytes": tot, "files": sum(len(x[2]) for x in os.walk(OUT)), "html_pages": html_n, "avg_page_kb": round(html_b / max(1, html_n) / 1024, 1), "budget_mb": PUBLIC_MB}))
    # /admin/ "Pipeline" page: web article calendar, 90 days from the build day, per language (published = built; scheduled = future publish_at, not built yet). Owner-only path, behind Cloudflare Access.
    d0 = datetime.strptime(NOW[:10], "%Y-%m-%d"); wk = {}
    for l_ in FULL:
        days = collections.Counter(); later = 0
        for fl_, kind_, _id, pd_ in FUTURE:
            if fl_ != l_ or kind_ != "article": continue
            k_ = (datetime.strptime(pd_[:10], "%Y-%m-%d") - d0).days
            if k_ < 90: days[pd_[:10]] += 1
            else: later += 1
        wk[l_] = {"published": len(DATA[l_]["article"]), "days": dict(sorted(days.items())), "later": later}
    write("admin/flow.json", json.dumps({"built_at": NOW, "start": NOW[:10], "span_days": 90, "langs": wk}))
    print("built %d html pages -> %s  (base %s)" % (n_html, OUT, BASE))
    for l in FULL:
        print("  %s: %d articles, %d resources, %d pages" % (l, len(DATA[l]["article"]), len(DATA[l]["resource"]), len(DATA[l]["page"])))
    print("scheduled (not built yet): %d | published today (%s): %d" % (len(FUTURE), TODAY, len(new)))
    for w in WARN:
        print("WARN:", w)
    return 1 if any(w.startswith("broken") for w in WARN) else 0


if __name__ == "__main__":
    sys.exit(main())
