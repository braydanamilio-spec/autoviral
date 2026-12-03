#!/usr/bin/env python3
"""Weekly external dead-link check on the BUILT site (stdlib only, run by site-checks.yml).

Collects every outbound http(s) link from site/public/**/*.html (admin + pagefind skipped), dedupes per URL,
checks each one (HEAD, falling back to GET; 10 s timeout; 4 workers; normal browser User-Agent):
  dead    = 404 / 410 / DNS or connection failure  -> job fails
  warning = 403 / 429 / 5xx / timeout              -> reported only (many sites block bots)
Also lints article bodies: an external <a target="_blank"> must carry rel="noopener" (editorial citations stay followed:
rel="nofollow" on an article body link is reported as a warning).
Writes a markdown table (dead links + the pages that contain them) to $GITHUB_STEP_SUMMARY and out/ext-links.md.

  python3 tests/ext_links.py [--root site/public] [--max 0]
"""
import argparse, collections, concurrent.futures as cf, html.parser, os, re, socket, ssl, sys, urllib.error, urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
SKIP_DIRS = ("admin", "pagefind")
SKIP_HOST = re.compile(r"(^|\.)(aistepguide\.com|localhost|example\.(com|org))$")
DEAD = {404, 410}
# share intents (reddit submit, x/twitter intent, facebook sharer, ...) are not citations and always bot-block
SHARE = re.compile(r"reddit\.com/submit|(twitter|x)\.com/intent/|facebook\.com/sharer|linkedin\.com/sharing|wa\.me/\?|t\.me/share|telegram\.me/share|pinterest\.com/pin/create|news\.ycombinator\.com/submitlink")


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out = []; self.depth = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article" and "post" in (a.get("class") or ""): self.depth += 1
        elif tag == "article" and self.depth: self.depth += 1
        if tag == "a" and (a.get("href") or "").startswith(("http://", "https://")):
            self.out.append((a["href"].split("#")[0], a.get("target"), (a.get("rel") or "").lower().split(), self.depth > 0))
    def handle_endtag(self, tag):
        if tag == "article" and self.depth: self.depth -= 1


def collect(root):
    where, lint = collections.defaultdict(set), []
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root)
        if rel.split(os.sep)[0] in SKIP_DIRS: dn[:] = []; continue
        for f in fn:
            if not f.endswith(".html"): continue
            page = "/" + os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/").replace("index.html", "")
            p = Links()
            try: p.feed(open(os.path.join(dp, f), encoding="utf-8", errors="replace").read())
            except Exception: continue
            for u, tgt, rel_, inbody in p.out:
                host = urllib.request.urlparse(u).hostname or ""
                if not host or SKIP_HOST.search(host) or SHARE.search(u): continue
                where[u].add(page)
                if inbody and tgt == "_blank" and "noopener" not in rel_: lint.append((page, u, "target=_blank without rel=noopener"))
                if inbody and "nofollow" in rel_: lint.append((page, u, "rel=nofollow on an editorial citation"))
    return where, lint


def check(u):
    ctx = ssl.create_default_context()
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(u, method=method, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.8", "Accept-Language": "en,vi;q=0.8"})
        try:
            with urllib.request.urlopen(req, timeout=10, context=ctx) as r:
                return u, r.status, ""
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code not in DEAD | {401}: continue     # many servers refuse HEAD (405/403/...) -> retry GET
            if method == "HEAD" and e.code in DEAD: continue                  # confirm a 404/410 with GET before calling it dead
            return u, e.code, ""
        except urllib.error.URLError as e:
            r = e.reason
            if isinstance(r, socket.gaierror): return u, -1, "DNS: %s" % r
            if isinstance(r, (socket.timeout, TimeoutError)) or "timed out" in str(r): return u, -2, "timeout"
            if isinstance(r, ConnectionRefusedError): return u, -1, "connection refused"
            if method == "HEAD": continue
            return u, -2, str(r)[:80]
        except (socket.timeout, TimeoutError):
            if method == "HEAD": continue
            return u, -2, "timeout"
        except Exception as e:
            if method == "HEAD": continue
            return u, -2, repr(e)[:80]
    return u, -2, "no response"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default="site/public"); ap.add_argument("--max", type=int, default=0)
    a = ap.parse_args()
    where, lint = collect(a.root)
    urls = sorted(where)[: a.max or None]
    res = {}
    with cf.ThreadPoolExecutor(4) as ex:
        for u, code, note in ex.map(check, urls): res[u] = (code, note)
    dead = [u for u, (c, _) in res.items() if c in DEAD or c == -1]
    # a 404 from a host whose HOME page also 404s = the site blocks bots (e.g. ftc.gov), not a dead link -> warning
    homes = {}
    for u in [u for u in dead if res[u][0] in DEAD]:
        p = urllib.request.urlparse(u); h = "%s://%s/" % (p.scheme, p.netloc)
        if h not in homes: homes[h] = check(h)[1]
        if homes[h] in DEAD: res[u] = (res[u][0], "%d (host home also %d: bot-blocked, verify by hand)" % (res[u][0], homes[h])); dead.remove(u)
    warn = [u for u, (c, _) in res.items() if u not in dead and (c in DEAD or c in (403, 429) or c >= 500 or c == -2)]
    L = ["### External links (weekly)", "", "%d unique outbound links on %d pages · **%d dead** · %d warnings (bot-blocked / timeout / 5xx) · %d rel lint" %
         (len(urls), len({p for s in where.values() for p in s}), len(dead), len(warn), len(lint)), ""]
    if dead:
        L += ["#### Dead (404 / 410 / DNS)", "| link | status | pages |", "|---|---|---|"]
        for u in dead:
            c, n = res[u]; pg = sorted(where[u])
            L.append("| %s | %s | %s |" % (u, n or c, ", ".join(pg[:6]) + (" +%d" % (len(pg) - 6) if len(pg) > 6 else "")))
    if warn:
        L += ["", "<details><summary>Warnings (%d, not failing)</summary>" % len(warn), "", "| link | status | first page |", "|---|---|---|"]
        L += ["| %s | %s | %s |" % (u, res[u][1] or res[u][0], sorted(where[u])[0]) for u in warn[:150]] + ["", "</details>"]
    if lint:
        L += ["", "#### rel lint (article bodies)", "| page | link | issue |", "|---|---|---|"] + ["| %s | %s | %s |" % x for x in lint[:100]]
    md = "\n".join(L) + "\n"
    os.makedirs("out", exist_ok=True); open("out/ext-links.md", "w").write(md)
    if os.environ.get("GITHUB_STEP_SUMMARY"): open(os.environ["GITHUB_STEP_SUMMARY"], "a").write(md)
    print(L[2])
    for u in dead[:10]:   # annotation = readable through the public check-run API
        print("::error title=dead link::%s %s on %s" % (u, res[u][1] or res[u][0], sorted(where[u])[0]))
    sys.exit(1 if dead else 0)


if __name__ == "__main__":
    main()
