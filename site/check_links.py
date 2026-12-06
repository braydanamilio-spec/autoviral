#!/usr/bin/env python3
"""External link checker for article/resource front matter + body (stdlib only; needs network -> run in CI).
Usage: python3 site/check_links.py [--lang xx] [--strict]   Exit 1 only if --strict and hard failures (404/410/DNS);
timeouts, TLS chain problems and dropped connections are reported as soft. URLs with placeholders ($X, [..], {..}) are skipped."""
import os, re, sys, json, urllib.request, urllib.error, concurrent.futures as cf, time
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content")
UA = "Mozilla/5.0 (compatible; AIStepGuideLinkCheck/1.0; +https://aistepguide.com)"
SKIP = ("aistepguide.com", "localhost", "example.com", "youtube.com/@", "facebook.com")
DNS_ERRORS = ("Name or service not known", "nodename nor servname", "No address associated", "Temporary failure in name resolution")
# example URLs inside prompts / code blocks, not real links
PLACEHOLDER = re.compile(r"[$\[{<]")
# 401/403/429/999 = bot-blocked, not broken
SOFT = {401, 403, 405, 406, 429, 451, 999, 503}
# RFC 2606 / 6761 reserved names: used as examples in articles, they can never resolve
RESERVED = re.compile(r"^https?://(?:[^/?#:]*\.)?(?:example|test|invalid|localhost)(?::\d+)?(?:[/?#]|$)", re.I)
def urls():
    seen = {}
    for lang in sorted(os.listdir(ROOT)):
        if "--lang" in sys.argv and lang != sys.argv[sys.argv.index("--lang") + 1]:
            continue
        for dp, _, fs in os.walk(os.path.join(ROOT, lang)):
            for fn in fs:
                if not fn.endswith(".md"):
                    continue
                p = os.path.join(dp, fn)
                for u in re.findall(r'https?://[^\s)\]>"|;]+', open(p, encoding="utf-8").read()):
                    u = u.rstrip(".,'")
                    if not any(s in u for s in SKIP) and not PLACEHOLDER.search(u) and not RESERVED.match(u):
                        seen.setdefault(u, []).append(os.path.relpath(p, ROOT))
    return seen
def check(u):
    for method in ("HEAD", "GET"):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, method=method, headers={"User-Agent": UA, "Accept": "*/*"}), timeout=20)
            return u, r.status, ""
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in SOFT | {404}:
                continue
            return u, e.code, ""
        except Exception as e:
            if method == "HEAD":
                continue
            return u, 0, str(e)[:80]
    return u, 0, "?"
def main():
    seen = urls(); print("checking %d unique external URLs" % len(seen))
    res = []
    with cf.ThreadPoolExecutor(8) as ex:
        for r in ex.map(check, sorted(seen)):
            res.append(r); time.sleep(0.05)
    hard = [r for r in res if r[1] in (404, 410) or (r[1] == 0 and any(d in r[2] for d in DNS_ERRORS))]
    soft = [r for r in res if r[1] in SOFT or (r[1] == 0 and r not in hard)]
    for u, c, e in hard:
        print("BROKEN %s %s %s  <- %s" % (c, u, e, ", ".join(seen[u][:3])))
        if os.environ.get("GITHUB_ACTIONS"):
            print("::error title=broken link::%s %s <- %s" % (c, u, ", ".join(seen[u][:3])))
    for u, c, _ in soft:
        print("soft   %s %s" % (c, u))
    json.dump({"broken": [[u, c, e, seen[u]] for u, c, e in hard], "soft": [[u, c] for u, c, _ in soft]}, open("link-report.json", "w"), indent=1)
    print("ok=%d soft=%d broken=%d" % (len(res) - len(hard) - len(soft), len(soft), len(hard)))
    sys.exit(1 if hard and "--strict" in sys.argv else 0)
main()
