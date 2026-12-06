#!/usr/bin/env python3
"""SEO policy gate on the BUILT site (site/public), docs/SEO-POLICY.md. stdlib only. Exit 1 on any FAIL.
Hidden text, keyword stuffing, thin / duplicate indexable pages, article trust signals, noindex on search, trap path.
Usage: seo_policy.py [public_dir]"""
import collections, glob, hashlib, json, os, re, sys
from html.parser import HTMLParser

PUB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
HIDE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden|left\s*:\s*-\d{3,}|text-indent\s*:\s*-\d{3,}|font-size\s*:\s*0(?![.\d])|opacity\s*:\s*0(?![.\d])|clip\s*:\s*rect\(0", re.I)
NOSPACE = {"ja", "ko", "th", "zh"}   # word counts are meaningless without spaces: character counts instead
STOP = set()
FAILS, NOTES = [], []


def fail(m):
    FAILS.append(m)


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta, self.title, self.canon, self.stack, self.hidden_text = {}, "", "", [], []
        self.text, self.in_title, self.in_main, self.h = [], False, 0, []
        self.skip = 0
        self.ld = []
        self.in_ld = False

    def handle_starttag(self, t, a):
        a = dict(a)
        if t == "meta" and a.get("name"): self.meta[a["name"].lower()] = a.get("content", "")
        if t == "link" and a.get("rel") == "canonical": self.canon = a.get("href", "")
        if t == "title": self.in_title = True
        if t == "script" and a.get("type") == "application/ld+json": self.in_ld = True; self.ld.append("")
        if t in ("script", "style", "noscript", "template", "svg"): self.skip += 1
        if t in ("br", "img", "meta", "link", "input", "hr", "source"): return
        hid = bool(HIDE.search(a.get("style", "") or "")) and t not in ("script", "style")
        self.stack.append((t, hid))
        if t in ("article", "main"): self.in_main += 1

    def handle_endtag(self, t):
        if t in ("script", "style", "noscript", "template", "svg"): self.skip = max(0, self.skip - 1)
        if t == "script": self.in_ld = False
        if t == "title": self.in_title = False
        while self.stack:
            x = self.stack.pop()
            if x[0] == t: break
        if t in ("article", "main"): self.in_main = max(0, self.in_main - 1)

    def handle_data(self, d):
        if self.in_title: self.title += d
        if self.in_ld and self.ld: self.ld[-1] += d
        if self.skip: return
        s = d.strip()
        if not s: return
        if any(h for _, h in self.stack): self.hidden_text.append(s[:40])
        elif self.in_main: self.text.append(s)


def norm(s):
    return re.sub(r"[\s`'\"\u201c\u201d\u2018\u2019]+", "", __import__("html").unescape(s))


def page(fp):
    p = P()
    p.feed(open(fp, encoding="utf-8", errors="replace").read())
    return p


def lang_of(rel):
    f = rel.split("/")[0]
    return f if len(f) == 2 and f.isalpha() and f != "en" else "en"


files = [f for f in glob.glob(os.path.join(PUB, "**", "index.html"), recursive=True) if "/apps/" not in f.replace(PUB, "")]
arts = [f for f in files if re.search(r"/guides/[^/]+/index\.html$", f.replace(PUB, ""))]
titles, descs, bodies = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
n_idx = 0
for fp in files:
    rel = os.path.relpath(fp, PUB)
    url = "/" + rel[: -len("index.html")]
    p = page(fp)
    noindex = "noindex" in p.meta.get("robots", "")
    if p.hidden_text:
        fail("hidden text (inline style) on %s: %r" % (url, p.hidden_text[:2]))
    if noindex:
        continue
    n_idx += 1
    lg = lang_of(rel)
    titles[(lg, p.title.strip())].append(url)
    if p.meta.get("description"): descs[(lg, p.meta["description"].strip())].append(url)
    if fp in arts:
        txt = " ".join(p.text)
        words = re.findall(r"\w{2,}", txt.lower())
        if lg in NOSPACE:
            if len(txt) < 700: fail("thin article (%d chars): %s" % (len(txt), url))
        else:
            if len(words) < 300: fail("thin article (%d words): %s" % (len(words), url))
            long = [w for w in words if len(w) >= 5]
            if len(long) > 150:
                w, c = collections.Counter(long).most_common(1)[0]
                if c / len(words) > 0.06: fail("keyword stuffing? '%s' is %.1f%% of the words: %s" % (w, 100 * c / len(words), url))
        bodies[hashlib.md5(txt.encode()).hexdigest()].append(url)
        # trust signals: dated Article JSON-LD with a publisher/author, a sources section, the method box
        ld = []
        for b in p.ld:
            try: ld.append(json.loads(b))
            except ValueError: pass
        flat = json.dumps(ld)
        art = [x for x in (ld if isinstance(ld, list) else []) if isinstance(x, dict) and "Article" in json.dumps(x.get("@type"))]
        if not art: fail("no Article JSON-LD: " + url)
        else:
            a0 = art[0]
            if not a0.get("datePublished"): fail("Article JSON-LD without datePublished: " + url)
            if not (a0.get("author") or a0.get("publisher")): fail("Article JSON-LD without author/publisher: " + url)
        html = open(fp, encoding="utf-8", errors="replace").read()
        # structured data policy: only markup that matches visible content, no review/rating spam, no HowTo (retired)
        if not a0.get("image") or not a0.get("dateModified"): fail("Article JSON-LD without image/dateModified: " + url)
        elif a0["dateModified"] < a0.get("datePublished", ""): fail("dateModified %s before datePublished %s (stale verification date): %s" % (a0["dateModified"], a0["datePublished"], url))
        if "BreadcrumbList" not in flat: fail("article without BreadcrumbList: " + url)
        if re.search(r'"@type":\s*"(HowTo|Review|AggregateRating|Rating)"', flat): fail("retired/rating structured data on " + url)
        vis = norm(re.sub(r"<[^>]+>", "", re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S | re.I)))
        for o in (x for x in ld if isinstance(x, dict) and x.get("@type") == "FAQPage"):
            qs = o.get("mainEntity", [])
            if len(qs) > 10: fail("FAQPage with %d questions: %s" % (len(qs), url))
            for q in qs:
                an = norm(re.sub(r"<[^>]+>", "", q.get("acceptedAnswer", {}).get("text", "")))
                if norm(q.get("name", ""))[:30] not in vis or an[:30] not in vis:
                    NOTES.append("FAQ item not visible on page: %s" % url)
        if 'id="sources"' not in html: fail("article without a sources section: " + url)
        if 'class="method"' not in html: fail("article without the how-we-write (AI use) box: " + url)
for k, v in titles.items():
    if len(v) > 1 and k[1]: fail("duplicate title in %s (%d pages): %s" % (k[0], len(v), v[:3]))
for k, v in descs.items():
    if len(v) > 3: fail("same description on %d pages: %s" % (len(v), v[:3]))
for v in bodies.values():
    if len(v) > 1: fail("identical article text: %s" % v[:3])
# search pages and the trap path
for s in glob.glob(os.path.join(PUB, "**", "search", "index.html"), recursive=True):
    if "noindex" not in page(s).meta.get("robots", ""): fail("search page is indexable: " + s)
rb = open(os.path.join(PUB, "robots.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(PUB, "robots.txt")) else ""
if "Disallow: /trap/" not in rb: fail("robots.txt does not disallow /trap/")
sm = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(PUB, "sitemap*.xml")) + glob.glob(os.path.join(PUB, "sitemaps", "*.xml")))
if "/trap/" in sm: fail("sitemap lists /trap/")
if os.path.isdir(os.path.join(PUB, "trap")) and not all("noindex" in page(f).meta.get("robots", "") for f in glob.glob(os.path.join(PUB, "trap", "**", "*.html"), recursive=True)):
    fail("/trap/ pages are built and indexable")
# no user-agent branching in shipped edge config
for name in ("_headers", "_redirects", "_routes.json"):
    fp = os.path.join(PUB, name)
    if os.path.exists(fp) and re.search(r"(?i)user-agent|googlebot", open(fp, encoding="utf-8").read()):
        fail("%s varies by user agent (cloaking risk)" % name)
if len(NOTES) > 0.01 * max(1, len(arts)): fail("FAQ markup not matching visible text on %d items (limit 1%% of articles)" % len(NOTES))
print("SEO POLICY  faq-not-visible=%d" % len(NOTES))
print("SEO POLICY  indexable pages %d | articles %d | FAIL=%d" % (n_idx, len(arts), len(FAILS)))
for m in FAILS[:60]:
    print("FAIL:", m)
sys.exit(1 if FAILS else 0)
