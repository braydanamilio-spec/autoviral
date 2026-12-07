#!/usr/bin/env python3
"""Early warning for SEO regressions on the LIVE site (docs/SEO-POLICY.md section 4). stdlib only.
Reads robots.txt, sitemaps, and a sample of pages: status 200, no noindex (header or meta), self canonical, hreflang
self + x-default, search pages noindex, /trap/ never indexable, crawler UAs not blocked, same text for Googlebot and browser UA.
Exit 1 on a deviation; never loosens a gate. Usage: check_seo_live.py [base] [sample_size]"""
import hashlib, os, re, sys, time, urllib.error, urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://aistepguide.com").rstrip("/")
N = int(sys.argv[2]) if len(sys.argv) > 2 else 45
LANGS = "en vi pt de fr es it ru ja ko hi id th tr ar".split()
BAD, WARN = [], []
GOOGLEBOT = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
BINGBOT = "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)"
BROWSER = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"


def get(path, ua="seo-watch"):
    url = path if path.startswith("http") else BASE + path
    last = (0, {}, "")
    for i in range(4):
        try:
            try:
                r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": ua}), timeout=25)
            except urllib.error.HTTPError as e:
                r = e
            last = (r.code, {k.lower(): v for k, v in r.headers.items()}, r.read().decode("utf-8", "replace"))
            if last[0] < 500:
                return last
        except Exception as e:
            last = (0, {}, str(e))
        time.sleep(3 * (i + 1))
    return last


def bad(m):
    BAD.append(m)


def meta_robots(html):
    m = re.search(r'<meta[^>]+name="robots"[^>]+content="([^"]*)"', html)
    return m.group(1) if m else ""


def text(html):
    html = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", html)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


# robots.txt
s, h, rb = get("/robots.txt")
if s != 200:
    bad("robots.txt: HTTP %s" % s)
else:
    if "Sitemap:" not in rb:
        bad("robots.txt has no Sitemap line")
    groups = re.split(r"(?m)^\s*$", rb)
    for g in groups:
        uas = re.findall(r"(?mi)^User-agent:\s*(\S+)", g)
        if any(u.lower() in ("*", "googlebot", "bingbot", "googlebot-image") for u in uas) and re.search(r"(?mi)^Disallow:\s*/\s*$", g):
            bad("robots.txt disallows the whole site for %s" % ",".join(uas))
    if "Disallow: /trap/" not in rb:
        bad("robots.txt does not disallow /trap/")
    for p in ("/search/", "/account/"):
        if "Disallow: " + p not in rb:
            bad("robots.txt does not disallow " + p)

# sitemaps
locs = []
s, h, idx = get("/sitemap_index.xml")
subs = re.findall(r"<loc>([^<]+)</loc>", idx) if s == 200 else []
if not subs:
    bad("sitemap_index.xml: HTTP %s or empty" % s)
for u in subs:
    s, h, b = get(u)
    if s != 200:
        bad("%s: HTTP %s" % (u, s))
    sub_locs = re.findall(r"<loc>([^<]+)</loc>", b)
    if s == 200 and len(sub_locs) < 20:
        bad("%s: only %d URLs (a language sitemap should not collapse below 20)" % (u, len(sub_locs)))
    locs += sub_locs
locs = [u for u in dict.fromkeys(locs) if u.startswith(BASE)]
# Floor lowered from 1000 on purpose: thin tag/apps pages and non-core-language tool pages are noindex and out of the sitemap
# (docs/SEO-POLICY.md 3.1); live had 641 URLs after that, 15 languages x >= 32. 500 still catches a collapsed sitemap.
if len(locs) < 500:
    bad("only %d sitemap URLs (expected > 500)" % len(locs))
if any("/trap/" in u or "/search/" in u for u in locs):
    bad("sitemap lists /search/ or /trap/")
homes = [BASE + ("" if l == "en" else "/" + l) + "/" for l in LANGS]
step = max(1, len(locs) // N)
sample = list(dict.fromkeys(homes + locs[::step]))

for u in sample:
    s, h, b = get(u)
    if s != 200:
        bad("%s: HTTP %s" % (u, s))
        continue
    if "noindex" in h.get("x-robots-tag", "").lower() or "noindex" in meta_robots(b).lower():
        bad("%s: noindex on a sitemap URL" % u)
    c = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', b)
    if not c or c.group(1).rstrip("/") != u.rstrip("/"):
        bad("%s: canonical is %s" % (u, c.group(1) if c else "missing"))
    hl = re.findall(r'<link[^>]+rel="alternate"[^>]+hreflang="([^"]+)"[^>]+href="([^"]+)"', b) or [(a, c2) for c2, a in re.findall(r'<link[^>]+href="([^"]+)"[^>]+hreflang="([^"]+)"', b)]
    if hl:
        d = dict(hl)
        if "x-default" not in d or u.rstrip("/") not in [v.rstrip("/") for v in d.values()]:
            bad("%s: hreflang lacks x-default or itself" % u)

# search + trap must not be indexable
for p in ("/search/", "/vi/search/"):
    s, h, b = get(p)
    if s == 200 and "noindex" not in (h.get("x-robots-tag", "") + meta_robots(b)).lower():
        bad("%s is indexable" % p)
s, h, b = get("/trap/do-not-follow/")
if s == 200 and "noindex" not in (h.get("x-robots-tag", "") + meta_robots(b)).lower():
    bad("/trap/do-not-follow/ answers 200 and is indexable")

# crawlers: not blocked, and the same text as a browser (no cloaking). Cloudflare may challenge fake crawler UAs from
# CI (it only trusts the real IPs): that is a warning, not a failure.
for u in sample[:6]:
    sb, _, bb = get(u, BROWSER)
    for name, ua in (("Googlebot", GOOGLEBOT), ("bingbot", BINGBOT)):
        sg, _, bg = get(u, ua)
        if sg != 200:
            WARN.append("%s: %s UA got HTTP %s (CDN challenge for a fake crawler from CI?)" % (u, name, sg))
        elif hashlib.md5(text(bg).encode()).hexdigest() != hashlib.md5(text(bb).encode()).hexdigest():
            bad("%s: text differs for %s and a browser (cloaking?)" % (u, name))
for m in WARN:
    print("::warning title=seo watch::" + m if os.environ.get("GITHUB_ACTIONS") else "WARN " + m)
for m in BAD:
    print(("::error title=seo watch::" if os.environ.get("GITHUB_ACTIONS") else "FAIL ") + m)
print("seo watch: %d URLs sampled of %d, %d failures, %d warnings" % (len(sample), len(locs), len(BAD), len(WARN)))
sys.exit(1 if BAD else 0)
