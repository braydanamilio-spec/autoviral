#!/usr/bin/env python3
"""Smoke test of the LIVE site (docs/HOSTING.md), stdlib only: every language answers, redirects, 404, headers,
sw.js/PWA, sitemap/robots, and the owner dashboard is never served without Cloudflare Access. Usage: check_live.py [base]"""
import json, os, re, sys, time, urllib.error, urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://aistepguide.com").rstrip("/")
LANGS = "en vi pt de fr es it ru ja ko hi id th tr ar".split()
BAD = []


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


OPEN = urllib.request.build_opener(NoRedirect).open


def get(path):
    """(status, lower-case headers, body); no redirects followed; network errors and 5xx are retried."""
    url = path if path.startswith("http") else BASE + path
    last = (0, {}, "")
    for i in range(4):
        try:
            try:
                r = OPEN(urllib.request.Request(url, headers={"User-Agent": "site-monitor"}), timeout=25)
            except urllib.error.HTTPError as e:
                r = e
            last = (r.code, {k.lower(): v for k, v in r.headers.items()}, r.read().decode("utf-8", "replace"))
            if last[0] < 500:
                return last
        except Exception as e:
            last = (0, {}, str(e))
        time.sleep(3 * (i + 1))
    return last


def check(ok, msg):
    if not ok:
        BAD.append(msg)
    return ok


def status(path, want):
    s, h, b = get(path)
    check(s == want, "%s: HTTP %s, want %s" % (path, s, want))
    return h, b


for lang in LANGS:
    pre = "" if lang == "en" else "/" + lang
    h, b = status(pre + "/", 200)
    check(re.search(r'<html[^>]*\blang="%s' % lang, b), "%s/: wrong html lang" % pre)
    for k in ("content-security-policy", "x-content-type-options", "x-frame-options", "strict-transport-security"):
        check(k in h, "%s/: header %s missing" % (pre, k))
    check("noindex" not in h.get("x-robots-tag", ""), "%s/: x-robots-tag noindex on the live domain" % pre)
    status(pre + "/apps/", 200)
    status(pre + "/offline/", 200)
    s, h, b = get(pre + "/no-such-page-check/")
    check(s == 404 and re.search(r'<html[^>]*\blang="%s' % lang, b), "%s 404 page: HTTP %s or wrong language" % (pre or "/", s))
    s, h, b = get(pre + "/tools")
    check(s in (301, 308) and h.get("location", "").endswith(pre + "/apps/"), "%s/tools: %s -> %s" % (pre, s, h.get("location")))

h, b = status("/robots.txt", 200)
check("Sitemap:" in b and not re.search(r"(?m)^Disallow: /\s*$", b.split("User-agent: *")[-1].split("User-agent:")[0]), "robots.txt: no Sitemap line or the whole site is disallowed")
maps = []
for p in ("/sitemap.xml", "/sitemap_index.xml"):
    h, b = status(p, 200)
    check("<loc>" in b, p + ": no <loc>")
    maps += re.findall(r"<loc>([^<]+)</loc>", b)
for u in [u for u in maps if u.endswith(".xml")] + [u for u in maps if not u.endswith(".xml")][::60]:
    status(u.replace("https://aistepguide.com", ""), 200)
h, sw = status("/sw.js", 200)
check("javascript" in h.get("content-type", "") and "addEventListener('fetch'" in sw, "/sw.js: not the service worker")
for u in re.findall(r"'(/[^']+\.(?:svg|png))'", sw):
    status(u, 200)   # one missing shell file makes the worker install fail
for p in ("/site.webmanifest", "/apps/manifest.webmanifest", "/vi/apps/manifest.webmanifest"):
    h, b = status(p, 200)
    try:
        for icon in json.loads(b).get("icons", []):
            status(icon["src"] if icon["src"].startswith(("/", "http")) else p.rsplit("/", 1)[0] + "/" + icon["src"], 200)
    except (ValueError, KeyError):
        BAD.append(p + ": invalid manifest")
status("/deploy-sha.txt", 200)

# Owner dashboard: Access login (302) or the WAF block (403); anything else, above all 200, is a leak.
for p in ("/admin", "/admin/", "/admin/index.html", "/%61dmin/", "/ADMIN/", "//admin/"):
    s, h, b = get(p)
    check(s == 302 and "cloudflareaccess.com" in h.get("location", ""), "ADMIN %s: HTTP %s, want 302 to Access" % (p, s))
for p in ("/admin%2F", "/admin%2Fconfig.js", "/admin%2Fjs/app/main.js", "/admin%2fconfig.js", "/admin%5Cconfig.js", "/x/..%2Fadmin/"):
    s, h, b = get(p)
    check(s == 403, "ADMIN %s: HTTP %s, want 403 (WAF rule block-encoded-slash)" % (p, s))
if BASE == "https://aistepguide.com":
    s, h, b = get("https://aistepguide.pages.dev/admin/")
    check(s == 302 and "cloudflareaccess.com" in h.get("location", ""), "ADMIN pages.dev: HTTP %s, want 302 to Access" % s)
    s, h, b = get("https://www.aistepguide.com/")
    check(s == 301 and h.get("location") == BASE + "/", "www: %s -> %s" % (s, h.get("location")))

for m in BAD:
    print(("::error title=live check::" if os.environ.get("GITHUB_ACTIONS") else "FAIL ") + m)
print("check_live: %d languages, %d problems" % (len(LANGS), len(BAD)))
sys.exit(1 if BAD else 0)
