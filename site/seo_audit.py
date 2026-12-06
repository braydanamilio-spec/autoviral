#!/usr/bin/env python3
"""SEO audit for site/public (stdlib only). Run after `python3 site/build.py`.

    python3 site/seo_audit.py            # prints pass/fail report, exit 1 if any FAIL
"""
import functools, glob, gzip, json, os, re, sys
from collections import Counter
from datetime import datetime, timezone
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
PUB = os.environ.get("SITE_OUT") or os.path.join(ROOT, "public")
BASE = os.environ.get("SITE_BASE_URL", json.load(open(os.path.join(ROOT, "config.json")))["base_url"]).rstrip("/")
FAILS, PASSES, NOTES = [], 0, []
MAX_PAGE_KB = 150


KEEP = set(l.strip() for l in open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "seo_keep_indexed.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")) if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "seo_keep_indexed.txt")) else set()


def _words(t):
    cjk = len(re.findall(r"[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff]", t))
    thai = len(re.findall(r"[\u0e00-\u0e7f]", t))
    rest = re.sub(r"[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff\u0e00-\u0e7f]", " ", t)
    return len(re.findall(r"\w+", rest, re.U)) + int(cjk / 1.7) + int(thai / 4.5)


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self.in_title = False; self.meta = {}; self.links = []; self.h = []; self.imgs = []; self.a = []; self.ld = []
        self.cur_h = None; self.cur_a = None; self.in_ld = False; self.main_depth = 0; self.in_article = False; self.in_script = False
        self.canon = None; self.alts = {}; self.words = 0; self.in_style = False
        self.article_depth = 0

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "title": self.in_title = True
        elif tag == "style": self.in_style = True
        elif tag == "meta":
            k = d.get("name") or d.get("property")
            if k: self.meta[k] = d.get("content", "")
        elif tag == "link":
            if d.get("rel") == "canonical": self.canon = d.get("href")
            if d.get("rel") == "alternate" and d.get("hreflang"): self.alts[d["hreflang"]] = d.get("href")
        elif re.fullmatch(r"h[1-6]", tag): self.cur_h = [int(tag[1]), ""]
        elif tag == "img": self.imgs.append(d)
        elif tag == "article" and "post" in (d.get("class") or ""): self.in_article = True
        elif tag == "a":
            self.cur_a = [d.get("href", ""), d.get("rel", "") or "", d.get("target", ""), "", self.in_article]
        elif tag == "script":
            if d.get("type") == "application/ld+json": self.in_ld = True; self.ld.append("")
            else: self.in_script = True

    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        elif tag == "style": self.in_style = False
        elif tag == "script": self.in_ld = False; self.in_script = False
        elif re.fullmatch(r"h[1-6]", tag) and self.cur_h: self.h.append(tuple(self.cur_h)); self.cur_h = None
        elif tag == "a" and self.cur_a: self.a.append(tuple(self.cur_a)); self.cur_a = None
        elif tag == "article": self.in_article = False

    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.cur_h is not None: self.cur_h[1] += data
        if self.cur_a is not None: self.cur_a[3] += data
        if self.in_ld: self.ld[-1] += data
        if self.in_article and not self.in_script and not self.in_style: self.words += _words(data)


# ---------------------------------------------------------------- mixed-language detection (UI chrome only)
BRANDS = ["Model Context Protocol", "Prompt Caching", "Context Window", "AI Step Guide", "AI Step by Step", "AI Từng Bước", "IA na Prática", "KI Schritt für Schritt", "L'IA pas à pas", "YouTube", "Facebook", "Claude Code", "Claude", "ChatGPT", "Gemini", "GitHub", "Anthropic", "OpenAI",
          "Google", "n8n", "NotebookLM", "Cloudflare", "Turnstile", "Firebase", "PWA", "RSS", "MCP", "RAG", "LLM", "SEO", "JSON", "API", "AI", "IA", "KI", "PDF", "DMCA", "Markdown", "Video Maker", "Grabcast", "WhatsApp", "Zapier", "Make", "Copilot", "Canva", "Excel", "PowerPoint", "Microsoft", "Telegram", "Gmail"]
EN_STOP = set("the and for with your you free how what why when this that from are is can using about read more download search guides resources privacy terms our their into".split())
VI_CH = re.compile("[ơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹđ]", re.I)
SCRIPT = {"ja": r"[\u3040-\u30ff\u3400-\u9fff]", "ko": r"[\uac00-\ud7af]", "ru": r"[\u0400-\u04ff]", "hi": r"[\u0900-\u097f]", "ar": r"[\u0600-\u06ff]", "th": r"[\u0e00-\u0e7f]"}
LATIN = {"en", "vi", "pt", "de", "fr", "es", "id", "tr", "it"}


def chrome_strings(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
    h = re.sub(r'<article class="post".*?</article>', " ", h, flags=re.S)
    h = re.sub(r'<a [^>]*\blang="[^"]+"[^>]*>.*?</a>', " ", h, flags=re.S)       # language names / foreign-language links
    out = re.findall(r'(?:aria-label|alt|placeholder|title)="([^"]{2,200})"', h)
    out += re.findall(r'<meta (?:name="description"|property="og:(?:title|description)") content="([^"]+)"', h)
    for blk in re.findall(r"<(?:nav|header|footer|form)\b.*?</(?:nav|header|footer|form)>", h, flags=re.S):
        out += [t.strip() for t in re.split(r"<[^>]+>", blk) if len(t.strip()) >= 3]
    return [__import__("html").unescape(x) for x in out]


def mixed(lang, t):
    if re.search(r"\$\{|\bnpm |\bnpx |Bearer |[A-Z_]{4,}=|[{}]", t): return False   # code / config samples (placeholders in tools)
    t = re.sub(r"\b(?:Claude|GPT|Gemini|Llama|Mistral|DeepSeek|Grok)(?:[-\s.]*(?!vs\b)[A-Za-z0-9.]+){0,3}", " ", t)   # model names
    t = re.sub(r"\bvs\.?\b", " ", t)
    for b in sorted(BRANDS, key=len, reverse=True):
        t = t.replace(b, " ")
    t = re.sub(r"https?://\S+|[\w.+-]+@[\w.-]+", " ", t)
    if lang in SCRIPT:
        words = re.findall(r"[A-Za-z]{3,}", re.sub(SCRIPT[lang], " ", t))
        return len(words) >= 2 and not re.search(SCRIPT[lang], t)
    toks = [w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ']+", t)]
    if lang != "vi" and VI_CH.search(t): return True
    if lang != "en" and sum(1 for w in toks if w in EN_STOP) >= 2: return True
    if lang == "en" and VI_CH.search(t): return True
    return False


@functools.lru_cache(maxsize=None)   # the hreflang check asks for every alternate of every page: parse each file once
def parse(path):
    p = P(); p.feed(open(path, encoding="utf-8").read()); return p


def check(cond, msg):
    global PASSES
    if cond: PASSES += 1
    else: FAILS.append(msg)


def url_of(path):
    rel = os.path.relpath(path, PUB).replace(os.sep, "/")
    if rel == "index.html": return "/"
    return "/" + rel[:-10] if rel.endswith("/index.html") else "/" + rel


def ctx(path):
    return os.path.relpath(path, PUB)


def load_strings():
    d = json.load(open(os.path.join(ROOT, "strings.json"), encoding="utf-8"))
    for l in list(d):
        p = os.path.join(ROOT, "strings.%s.json" % l)
        if os.path.exists(p):
            x = json.load(open(p, encoding="utf-8"))
            d[l].update(x.get(l, x) if isinstance(x.get(l), dict) else x)
    return d


SKIP_KEYS = {"label", "locale", "html_lang", "stub_note", "sample_code", "feed_desc", "yt", "fb", "role_items", "what_cards", "cards", "cards_title"}


def visible_text(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'<article class="post"[^>]*>.*?</article>', " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", h)


class Links(HTMLParser):
    """prose: guide links in the article body (not TOC/aside/nav); out: every link except the language switcher."""
    def __init__(self):
        super().__init__(); self.art = False; self.skip = []; self.prose = set(); self.out = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs); cl = d.get("class") or ""
        if tag == "article" and "post" in cl: self.art = True
        if tag in ("aside", "nav", "details") or (tag == "section" and "takeaways" in cl): self.skip.append(tag)
        if tag == "a" and "data-lang" not in d and (d.get("href") or "").startswith("/"):
            h = d["href"].split("#")[0].split("?")[0]
            self.out.add(h)
            if self.art and not self.skip and "/guides/" in h: self.prose.add(h)

    def handle_endtag(self, tag):
        if tag == "article": self.art = False
        if self.skip and self.skip[-1] == tag: self.skip.pop()


def lang_sitemaps():
    d = os.path.join(PUB, "sitemaps")
    return "".join(open(os.path.join(d, f), encoding="utf-8").read() for f in sorted(os.listdir(d))) if os.path.isdir(d) else ""


def seo_extra(pages, check):
    inbound, indexable = set(), []
    sm = lang_sitemaps()
    rows = {u: b for u, b in re.findall(r"<url><loc>([^<]+)</loc>(.*?)</url>", sm)}
    for f, p in pages.items():
        u = url_of(f); c = ctx(f)
        x = Links(); x.feed(open(f, encoding="utf-8").read())
        inbound |= x.out - {u}
        if re.search(r"/guides/[^/]+/index\.html$", f):
            n = len(x.prose - {u})
            check(n >= 3, "contextual (in-text) guide links %d < 3: %s" % (n, c))
        if "noindex" in p.meta.get("robots", ""): continue
        indexable.append(u)
        check("x-default" in p.alts and BASE + u in p.alts.values(), "hreflang self/x-default missing: %s" % c)
        row = rows.get(BASE + u, "")
        check(set(re.findall(r'hreflang="([^"]+)" href="([^"]+)"', row)) == set(p.alts.items()), "sitemap hreflang differs from page: %s" % c)
    for u in indexable:
        if u not in ("/",): check(u in inbound, "orphan (only the language switcher links it): %s" % u)
    today = (os.environ.get("BUILD_NOW") or os.environ.get("BUILD_DATE") or datetime.now(timezone.utc).strftime("%Y-%m-%d"))[:10]
    lms = {u: m.group(1) for u, b in rows.items() for m in [re.search(r"<lastmod>([^<]*)</lastmod>", b)] if m}
    check(all(re.fullmatch(r"\d{4}-\d\d-\d\d", v) and v <= today for v in lms.values()), "sitemap lastmod invalid or in the future")
    for f, p in pages.items():   # article lastmod must equal its own dateModified
        if re.search(r"/guides/[^/]+/index\.html$", f) and "noindex" not in p.meta.get("robots", ""):
            m = re.search(r'"dateModified": ?"([^"]+)"', " ".join(p.ld))
            check(bool(m) and lms.get(BASE + url_of(f)) == m.group(1)[:10], "lastmod != dateModified: %s" % ctx(f))
    NOTES.append("sitemap lastmod: %d of %d URLs dated, %d distinct days" % (len(lms), len(rows), len(set(lms.values()))))
    md = json.load(open(os.path.join(ROOT, "firebase.json"), encoding="utf-8"))["hosting"]["headers"]
    check(any(h["source"] == "**/*.md" and any(k["key"] == "X-Robots-Tag" and "noindex" in k["value"] for k in h["headers"]) for h in md), "firebase.json: **/*.md must send X-Robots-Tag: noindex")
    if os.environ.get("CI"):
        have = {h["source"] for h in md}
        miss = [p_ for p_ in glob.glob(os.path.join(PUB, "**", "*.md"), recursive=True) if p_[len(PUB):] not in have]
        check(not miss, "firebase.json: %d .md files without a canonical Link header" % len(miss))
    off = [l for l in ("", "vi/", "ja/", "ar/") if not os.path.exists(os.path.join(PUB, l, "offline", "index.html"))]
    check(not off, "localized offline page missing: %s" % off)
    thin_report(pages)


class Blocks(HTMLParser):
    TAGS = {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "dt", "dd", "summary", "div", "section", "label", "figcaption", "pre", "option", "button"}

    def __init__(self):
        super().__init__(); self.main = False; self.skip = 0; self.buf = []; self.blocks = []

    def flush(self):
        t = " ".join("".join(self.buf).split()); self.buf = []
        if t: self.blocks.append(t)

    def handle_starttag(self, tag, attrs):
        if tag == "main": self.main = True
        if tag in ("script", "style", "svg", "select"): self.skip += 1
        if tag in self.TAGS: self.flush()

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "select"): self.skip = max(0, self.skip - 1)
        if tag in self.TAGS: self.flush()
        if tag == "main": self.flush(); self.main = False

    def handle_data(self, data):
        if self.main and not self.skip: self.buf.append(data)


def thin_report(pages, limit=600):
    """Report only (never fails): indexable pages with < limit words of text that appears on no other page. Owner decides what to do."""
    blocks, seen = {}, Counter()
    for f, p in pages.items():
        if "noindex" in p.meta.get("robots", ""): continue
        b = Blocks(); b.feed(open(f, encoding="utf-8").read())
        blocks[url_of(f)] = b.blocks
        seen.update(set(b.blocks))
    thin = sorted((n, u) for u, bl in blocks.items() for n in [sum(_words(t) for t in set(bl) if seen[t] == 1)] if n < limit)
    kinds = Counter(re.sub(r"^/[a-z]{2}/", "/", u).split("/")[1] or "home" for _, u in thin)
    NOTES.append("thin content (report only): %d of %d indexable pages under %d unique words: %s" % (len(thin), len(blocks), limit, dict(kinds)))
    rep = "# Thin content (report only)\n\n| unique words | page |\n|---:|---|\n" + "".join("| %d | %s |\n" % x for x in thin)
    open(os.path.join(ROOT, "thin-content.md"), "w", encoding="utf-8").write(rep)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as s:
            s.write("<details><summary>Thin content: %d pages</summary>\n\n%s\n</details>\n" % (len(thin), rep))


def main():
    pages = {}
    for f in glob.glob(os.path.join(PUB, "**", "*.html"), recursive=True):
        if "/admin/" in f or f.endswith("404.html"): continue
        pages[f] = parse(f)
    all_urls = {url_of(f) for f in pages}
    all_urls.add("/")
    titles, descs, inbound = {}, {}, {}
    articles = [f for f in pages if "/guides/" in f and f.count("/") > 0 and re.search(r"/guides/[^/]+/index\.html$", f)]
    for f, p in pages.items():
        c = ctx(f)
        robots = p.meta.get("robots", "")
        noindex = "noindex" in robots
        t = p.title.strip(); d = p.meta.get("description", "").strip()
        check(1 <= len(t) <= 60, "title length %d (max 60): %s [%s]" % (len(t), t, c))
        _lg = re.match(r"(ja|ko|zh)/", c) is not None
        check((25 if _lg else 50) <= len(d) <= 155, "description length %d (%d-155): %s" % (len(d), 25 if _lg else 50, c))
        if not noindex:
            titles.setdefault(t, []).append(c); descs.setdefault(d, []).append(c)
        check(sum(1 for h in p.h if h[0] == 1) == 1, "need exactly one H1: %s" % c)
        last = 0
        for lvl, _ in p.h:
            check(lvl <= last + 1 or last == 0, "heading order jump h%d after h%d: %s" % (lvl, last, c)); last = lvl
        check(p.canon and p.canon.startswith(BASE), "canonical missing/wrong: %s" % c)
        if not noindex and p.canon: check(p.canon == BASE + url_of(f), "canonical != own URL (%s): %s" % (p.canon, c))
        for k in ("og:title", "og:description", "og:url", "og:image", "twitter:card", "twitter:image"):
            check(k in p.meta, "missing %s: %s" % (k, c))
        check(p.meta.get("og:image", "").startswith((BASE, "https://media.aistepguide.com/")), "og:image not absolute: %s" % c)
        for im in p.imgs:
            check(im.get("alt") is not None and im.get("width") and im.get("height"), "img missing alt/width/height %s: %s" % (im.get("src"), c))
        ldtypes = []
        for raw in p.ld:
            try:
                j = json.loads(raw)
            except Exception:
                FAILS.append("invalid JSON-LD: %s" % c); continue
            for o in (j.get("@graph", [j]) if isinstance(j, dict) else j):
                ldtypes.append(o.get("@type"))
        # thin-page policy (docs/SEO-POLICY.md): indexable tag pages list >= 3 articles; indexable tool pages carry a real FAQ; category listings are noindex
        if not noindex:
            _src = open(f, encoding="utf-8").read()
            _m = re.match(r"([a-z]{2})/", c)
            if re.search(r"(^|/)(apps|resources)/", c) and _m and _m.group(1) not in ("vi", "en") and ("/" + c.replace("index.html", "")) not in KEEP:
                FAILS.append("indexable tool/resources page outside en/vi (noindex until impressions, config/seo_keep_indexed.txt): %s" % c)
            if re.search(r"/tags/[^/]+/index\.html$", c):
                check(_src.count('class="stretch"') >= 3 or ("/" + c.replace("index.html", "")) in KEEP, "indexable tag page lists < 3 articles: %s" % c)
            if re.search(r"(^|/)apps/c/[^/]+/index\.html$", c):
                check(("/" + c.replace("index.html", "")) in KEEP, "indexable /apps/c/ category listing (thin): %s" % c)
            if re.search(r"(^|/)apps/[^/]+/index\.html$", c) and not re.search(r"(^|/)apps/(compare|c)/index\.html$", c) and not re.search(r"^([a-z]{2}/)?apps/index\.html$", c):
                check("FAQPage" in _src, "indexable tool page without a FAQ: %s" % c)
        check(os.path.getsize(f) + 0 < MAX_PAGE_KB * 1024, "HTML > %dKB: %s" % (MAX_PAGE_KB, c))
        # Cloudflare Pages answers "/vi" with a 308 to "/vi/": structured data must use the final URL
        check(not re.search(r'"%s/[a-z]{2}"' % re.escape(BASE), open(f, encoding="utf-8").read()), "URL without trailing slash (redirects): %s" % c)
        # hreflang reciprocity
        for lg, href in p.alts.items():
            if lg == "x-default": continue
            target = href.replace(BASE, "")
            tpath = os.path.join(PUB, target.strip("/"), "index.html") if target != "/" else os.path.join(PUB, "index.html")
            if not os.path.exists(tpath):
                FAILS.append("hreflang target missing %s: %s" % (href, c)); continue
            tp = parse(tpath); back = tp.alts
            check("noindex" in p.meta.get("robots", "") or "noindex" not in tp.meta.get("robots", ""), "hreflang target is noindex %s: %s" % (href, c))
            check(any(v == BASE + url_of(f) for v in back.values()), "hreflang not reciprocal %s -> %s" % (c, href))
        # internal links + inbound
        for href, rel, tgt, text, in_art in [(a[0], a[1], a[2], a[3], a[4]) for a in p.a]:
            if href.startswith("/") and not href.startswith("//"):
                h = href.split("#")[0].split("?")[0]
                inbound.setdefault(h, set()).add(c)
            if tgt == "_blank": check("noopener" in rel, "target=_blank without noopener %s: %s" % (href, c))
            check(text.strip().lower() not in ("click here", "here", "read more", "link", "bấm vào đây", "tại đây"), "non-descriptive anchor '%s': %s" % (text.strip(), c))
        if f in articles:
            lang_vi = "/vi/" in f
            _min = 1000 if re.match(r"(ja|ko|th|zh)/", c) else 1200   # word estimate for unsegmented scripts is approximate
            check(p.words >= _min, "article words %d < %d: %s" % (p.words, _min, c))
            figs = [im for im in p.imgs if re.search(r"/img/(fig|g)/", im.get("src", ""))]
            check(len(figs) >= 3, "article has %d figures (<3): %s" % (len(figs), c))
            check(all(im.get("loading") == "lazy" for im in figs), "figures not lazy: %s" % c)
            internal = {a[0].split("#")[0] for a in p.a if a[4] and a[0].startswith("/") and "/guides/" in a[0] and a[0].split("#")[0] != url_of(f)}
            check(len(internal) >= 5, "contextual internal guide links %d < 5: %s" % (len(internal), c))
            ext = [a for a in p.a if a[0].startswith("http") and a[4]]
            check(len(ext) >= 1, "no external reference link: %s" % c)
            check({"Article", "BreadcrumbList", "FAQPage"} <= set(ldtypes), "JSON-LD missing types %s: %s" % (ldtypes, c))
            raw = " ".join(p.ld)
            check(all(k in raw for k in ("datePublished", "dateModified", '"author"', '"publisher"')), "Article JSON-LD incomplete: %s" % c)
            check(any(h[0] == 2 for h in p.h), "no H2: %s" % c)
            check(re.search(r'<details class="toc"', open(f, encoding="utf-8").read()) is not None, "no TOC: %s" % c)
            if not re.match(r"(ar|hi|th)/", c):   # complex scripts use the default OG image (no shaping in PIL)
                check(re.search(r"/img/(og|g)/", p.meta.get("og:image", "")) is not None, "article lacks its own OG image: %s" % c)
            check(re.search(r'<div class="art-head">.*?<p class="meta">[^<]*<a href="[^"]+"', open(f, encoding="utf-8").read(), re.S) is not None, "no author/about link: %s" % c)
        if url_of(f) == "/" or url_of(f) == "/vi/":
            check("SearchAction" in " ".join(p.ld) and "Organization" in " ".join(p.ld) and "WebSite" in " ".join(p.ld), "home JSON-LD (Organization/WebSite/SearchAction): %s" % c)
    # language switcher links must exist; no English UI strings on translated pages
    STRS = load_strings()
    en_ui = {k: v for k, v in STRS["en"].items() if isinstance(v, str) and len(v) >= 9 and k not in SKIP_KEYS and not k.startswith("meta_")}
    for f, p in pages.items():
        c = ctx(f)
        html_src = open(f, encoding="utf-8").read()
        for href in re.findall(r'<a href="([^"]+)" hreflang="[^"]+" lang="[^"]+" data-lang', html_src):
            t = href.split("#")[0]
            if t.endswith(".html"):
                continue   # 404/offline pages are language-neutral
            check(os.path.exists(os.path.join(PUB, t.strip("/"), "index.html")) if t != "/" else True, "language switch link broken %s: %s" % (href, c))
        lang = re.search(r'<html lang="([^"]+)"', html_src).group(1).split("-")[0]
        check(('dir="rtl"' in html_src[:300]) == (lang == "ar"), "RTL attribute wrong for %s page: %s" % (lang, c))
        for st in set(chrome_strings(html_src)):
            if mixed(lang, st):
                FAILS.append("mixed-language UI text on %s page %s: '%s'" % (lang, c, st[:60]))
        if lang != "en" and lang in STRS:
            txt = visible_text(html_src)
            own = " ".join(v for v in STRS[lang].values() if isinstance(v, str))
            for k, v in en_ui.items():
                if STRS[lang].get(k) != v and v in txt and v not in own:
                    FAILS.append("English UI string leaked (%s='%s') on %s page: %s" % (k, v[:40], lang, c))
    for t, v in titles.items(): check(len(v) == 1, "duplicate title '%s': %s" % (t, v))
    for d, v in descs.items(): check(len(v) == 1, "duplicate description: %s" % v)
    # orphan pages (indexable pages with no inbound internal link)
    for u in all_urls:
        if u in ("/", "/vi/"): continue
        check(u in inbound or u.rstrip("/") in inbound or (u + "/") in inbound, "orphan page (no inbound links): %s" % u)
    # images/figures exist
    for f, p in pages.items():
        for im in p.imgs:
            s = im.get("src", "")
            if s.startswith("/"): check(os.path.exists(os.path.join(PUB, s.split("?")[0].lstrip("/"))), "image file missing %s: %s" % (s, ctx(f)))
    # ---- scheduled articles: no leak of future items; every due article valid
    now = os.environ.get("BUILD_NOW") or os.environ.get("BUILD_DATE")
    if not now:   # judge against the clock the build used: an article that became due between build and audit is not a failure
        try: now = json.load(open(os.path.join(PUB, "admin", "build-stats.json"), encoding="utf-8"))["built_at"]
        except (OSError, ValueError, KeyError): now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M")
    if len(now) == 10: now += "T23:59"
    future, due = [], []
    for fp in glob.glob(os.path.join(ROOT, "content", "*", "articles", "*.md")):
        lg = fp.split(os.sep)[-3]
        raw = open(fp, encoding="utf-8").read()
        mm = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        fm = {k.strip(): v.strip() for k, v in (ln.split(":", 1) for ln in mm.group(1).split("\n") if ":" in ln)} if mm else {}
        pa = fm.get("publish_at") or ((fm["publish_date"] + "T00:00") if fm.get("publish_date") else "")
        slug = os.path.basename(fp)[:-3]
        path = "%s/guides/%s/" % ("" if lg == "en" else "/" + lg, slug)
        if pa and pa > now: future.append((lg, slug, path, pa))
        elif pa: due.append((lg, slug, path, fm, mm.group(2) if mm else ""))
    if future:
        fpaths = {p for _, _, p, _ in future}
        seen = set()
        for r, _, fs in os.walk(PUB):
            for x in fs:
                if x.endswith((".html", ".xml", ".json", ".js", ".txt", ".webmanifest")):
                    fp2 = os.path.join(r, x)
                    if os.path.getsize(fp2) > 3_000_000: continue
                    txt = open(fp2, encoding="utf-8", errors="ignore").read()
                    for m in re.finditer(r"(/(?:[a-z]{2}/)?guides/[a-z0-9-]+/)", txt):
                        if m.group(1) in fpaths: seen.add((m.group(1), fp2.replace(PUB, "")))
        for p_, where in sorted(seen)[:20]:
            check(False, "future article leaked: %s found in %s" % (p_, where))
        check(not seen, "no future article referenced anywhere in public/")
        for lg, slug, p_, pa in future:
            check(not os.path.exists(os.path.join(PUB, p_.strip("/"), "index.html")), "future article built: %s" % p_)
    for lg, slug, p_, fm, body in due:
        cx = "%s/%s" % (lg, slug)
        check(os.path.exists(os.path.join(PUB, p_.strip("/"), "index.html")), "due article not built: " + cx)
        if fm.get("flow"):   # scheduled-style article: front-matter metadata must be complete
            for k in ("id", "title", "description", "category", "tags", "tagkeys", "glance", "anchors", "sources", "related"):
                check(bool(fm.get(k)), "due article missing front matter '%s': %s" % (k, cx))
            check(len(fm.get("glance", "").split("|")) == 3, "glance must have 3 items: " + cx)
            check(len([x for x in fm.get("sources", "").split(";;") if "|http" in x]) >= 3, "need >=3 sources with https URLs: " + cx)
            check(len([x for x in fm.get("anchors", "").split("|") if x.strip()]) >= 3, "need >=3 anchors: " + cx)
            check(fm.get("category") in ("basics", "prompting", "agents-tools", "workflows"), "bad category: " + cx)
            h2 = [ln for ln in body.split("\n") if ln.startswith("## ")]
            check(len(re.findall(r"^### ", body.split(h2[-1])[-1] if h2 else "", re.M)) >= 3, "last H2 must be an FAQ with >=3 questions: " + cx)
            check(len(re.findall(r"\]\(@(?:guide|res|page):", body)) >= 5, "need >=5 internal @refs: " + cx)
            check(len(set(re.findall(r"\]\((https?://[^)\s]+)", body)) | {x.rsplit("|", 1)[1] for x in fm.get("sources", "").split(";;") if "|http" in x}) >= 3, "need >=3 distinct external URLs (body + sources): " + cx)
    # ---- channels: a page may only link to ITS language's channel/Page (English for languages without one); no cross-language channel links
    cfg_ = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
    yt_, fb_ = cfg_.get("youtube_channels", {}), cfg_.get("facebook_pages", {})
    own_ = {}
    for lg_ in ("en", "vi", "pt", "de", "fr", "es", "id", "hi", "ja", "ko", "ru", "tr", "it", "ar", "th"):   # no channel -> English
        cid_ = "pt-BR" if lg_ == "pt" else lg_ if lg_ in yt_ else "en"
        own_[lg_] = {x for x in ("https://www.youtube.com/" + yt_.get(cid_, ""), fb_.get(cid_, "")) if x and not x.endswith("/")}
    for f, p in pages.items():
        lg_ = re.search(r'<html lang="([^"]+)"', open(f, encoding="utf-8").read()).group(1).split("-")[0]
        txt_ = open(f, encoding="utf-8").read()
        for u_ in set(re.findall(r'https://www\.youtube\.com/@[^"\s<]+|https://www\.facebook\.com/profile\.php[^"\s<]*', txt_)):
            u_ = u_.replace("&amp;", "&")
            check(u_ in own_.get(lg_, set()), "cross-language channel link on %s page: %s -> %s" % (lg_, ctx(f), u_[:60]))
    # ---- ads: slots only on guides/tools pages that are indexable (never legal/contact/404/search/offline); labelled; fixed height (CLS)
    for f, p in pages.items():
        t_ = open(f, encoding="utf-8").read()
        if 'class="adslot' in t_:
            c_ = ctx(f)
            check(bool(re.search(r"(^|/)(guides|apps|tools)/", c_)) and "noindex" not in p.meta.get("robots", ""), "ad slot on a page not eligible for ads: " + c_)
            check(all('min-height:' in m_ for m_ in re.findall(r'<aside class="adslot[^>]*>', t_)), "ad slot without fixed min-height (CLS): " + c_)
            check(t_.count('class="adl"') == t_.count('class="adslot'), "ad slot without visible Advertisement label: " + c_)
            n_ = t_.count('class="adslot')
            check(n_ <= 3, "more than 3 ad slots on a page (%d): %s" % (n_, c_))
            body_ = re.sub(r"<(script|style|aside)\b.*?</\1>|<[^>]+>", " ", t_, flags=re.S)
            check(max(len(body_.split()), len(re.sub(r"\s+", "", body_)) // 3) >= 400 * n_, "content/ad ratio too low (< 400 words per slot): " + c_)
            for m_ in re.finditer(r'<aside class="adslot', t_):   # never right beside buttons/CTAs/nav/forms (AdSense: no accidental clicks)
                near_ = t_[max(0, m_.start() - 260):m_.start()] + t_[m_.start():m_.start() + 700].split("</aside>", 1)[-1][:260]
                check(not re.search(r'<button|class="btn|class="cta|<input|<form|<nav|download=', near_), "ad slot adjacent to a button/CTA/form: " + c_)
    # ---- variety gate: every EN/VI article declares `format:`; no 3+ of the same format / opening in any window of 10 (by date); checklists <= 1 in 5
    byl = {}
    for fp in glob.glob(os.path.join(ROOT, "content", "*", "articles", "*.md")):
        lg = fp.split(os.sep)[-3]
        raw = open(fp, encoding="utf-8").read()
        mm = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not mm: continue
        fm = {k.strip(): v.strip() for k, v in (ln.split(":", 1) for ln in mm.group(1).split("\n") if ":" in ln)}
        pa = fm.get("publish_at") or ((fm.get("publish_date") or fm.get("date", "")) + "T00:00")
        if pa > now: continue
        first = re.sub(r"[^\w ]", "", mm.group(2).strip().split("\n")[0].lower()).split()[:2]
        byl.setdefault(lg, []).append((pa, fm.get("format", ""), fm.get("opening", ""), os.path.basename(fp)))
    for lg, arr in byl.items():
        arr.sort()
        if lg in ("en", "vi"):
            for pa, f_, op_, fn in arr:
                check(bool(f_), "article lacks `format:` front matter: %s/%s" % (lg, fn))
        for k in range(len(arr)):
            win = arr[max(0, k - 9):k + 1]
            for idx, label in ((1, "format"), (2, "opening")):
                vals = [w[idx] for w in win if w[idx]]
                for v in set(vals):
                    if vals.count(v) >= ((3 if idx == 1 else 4) + (0 if lg in ("en", "vi") else 1)) and win[-1][idx] == v:   # smaller libraries (13 languages): one extra repeat allowed
                        check(False, "variety: %s '%s' repeated %dx within 10 items (%s/%s)" % (label, v, vals.count(v), lg, win[-1][3]))
        fmts = [a[1] for a in arr if a[1]]
        if fmts: check(fmts.count("checklist") * 5 <= len(fmts) + 4, "variety: too many checklist-format articles in %s" % lg)
    NOTES.append("scheduled: %d future articles held back (none leaked) | %d scheduled-style articles due/published" % (len(future), len(due)))
    seo_extra(pages, check)
    # sitemap / robots / feeds
    sm = open(os.path.join(PUB, "sitemap.xml"), encoding="utf-8").read()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    check(len(locs) == len(set(locs)), "duplicate sitemap URLs")
    check("lastmod" in sm and "xhtml:link" in lang_sitemaps(), "sitemap lacks lastmod/hreflang")
    si = os.path.join(PUB, "sitemap_index.xml")
    check(os.path.exists(si), "sitemap_index.xml missing")
    if os.path.exists(si):
        parts = re.findall(r"<loc>%s(/sitemaps/[^<]+)</loc>" % re.escape(BASE), open(si, encoding="utf-8").read())
        sub = []
        for pt in parts:
            fp = os.path.join(PUB, pt.strip("/"))
            check(os.path.exists(fp), "sitemap index points to missing %s" % pt)
            if os.path.exists(fp): sub += re.findall(r"<loc>([^<]+)</loc>", open(fp, encoding="utf-8").read())
        check(sorted(sub) == sorted(locs), "per-language sitemaps do not match sitemap.xml (%d vs %d)" % (len(sub), len(locs)))
    for u in locs:
        rel = u.replace(BASE, "")
        check(os.path.exists(os.path.join(PUB, rel.strip("/"), "index.html")) or os.path.exists(os.path.join(PUB, "index.html")) and rel == "/", "sitemap URL has no page: %s" % u)
    for f, p in pages.items():
        u = BASE + url_of(f)
        if "noindex" not in p.meta.get("robots", ""): check(u in locs or u + "/" in locs, "indexable page missing from sitemap: %s" % u)
    rb = open(os.path.join(PUB, "robots.txt")).read()
    check("sitemap_index.xml" in rb, "robots.txt does not list sitemap_index.xml")
    check("Sitemap:" in rb and "/admin" not in rb, "robots.txt incomplete or lists /admin")
    for r_, _, fs_ in os.walk(PUB):
        if "%sadmin" % os.sep in r_ + os.sep: continue
        for x_ in fs_:
            if x_ != "sw.js" and x_.endswith((".html", ".xml", ".json", ".txt", ".js", ".webmanifest")) and os.path.getsize(os.path.join(r_, x_)) < 3_000_000:
                if "/admin" in open(os.path.join(r_, x_), encoding="utf-8", errors="ignore").read(): FAILS.append("public file links/mentions /admin: " + os.path.join(r_, x_).replace(PUB, ""))
    for fe in ("feed.xml", "vi/feed.xml"):
        check(os.path.exists(os.path.join(PUB, fe)), "missing " + fe)
    check(os.path.exists(os.path.join(PUB, "404.html")), "missing 404.html")
    check(os.path.exists(os.path.join(PUB, "site.webmanifest")) and os.path.exists(os.path.join(PUB, "favicon.svg")), "missing manifest/favicon")
    # weight
    sizes = sorted(((len(gzip.compress(open(f, "rb").read())), ctx(f)) for f in pages), reverse=True)
    total = sum(os.path.getsize(os.path.join(r, x)) for r, _, fs in os.walk(PUB) for x in fs)
    NOTES.append("pages audited: %d | articles: %d | sitemap URLs: %d | public/ size: %.1f MB" % (len(pages), len(articles), len(locs), total / 1e6))
    NOTES.append("largest page gzip: %.1f KB (%s) | largest raw html: %.1f KB" % (sizes[0][0] / 1024, sizes[0][1], max(os.path.getsize(f) for f in pages) / 1024))
    print("SEO AUDIT  PASS=%d  FAIL=%d" % (PASSES, len(FAILS)))
    for n in NOTES: print("  " + n)
    for m in sorted(set(FAILS)): print("FAIL:", m)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
