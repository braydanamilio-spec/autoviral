#!/usr/bin/env python3
"""Turn a built site into a Cloudflare Pages upload: _headers, _redirects, without /admin.
site/firebase.json stays the single source of headers and redirects. Usage: cf_pages.py <public> <staging dir> [pages project]"""
import json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))


def patterns(src):
    """Firebase glob -> Pages URL patterns (one splat per pattern)."""
    m = re.search(r"@\(([^)]*)\)", src)
    if m:
        return [p for alt in m.group(1).split("|") for p in patterns(src[:m.start()] + alt + src[m.end():])]
    p = src.replace("**/*", "*").replace("**", "*")
    p = p.replace("/*/", "/:lang/")
    if not p.startswith("/"):
        p = "/" + p
    if p.count("*") > 1:
        raise SystemExit("unsupported header source: " + src)
    return [p]


def headers(cfg, project):
    out, seen = [], set()
    for rule in cfg.get("headers", []):
        for pat in patterns(rule["source"]):
            out.append(pat)
            for h in rule["headers"]:
                # Pages joins a header set by two matching rules; Firebase lets the later one win. Detach first.
                if h["key"] in seen:
                    out.append("  ! " + h["key"])
                out.append("  %s: %s" % (h["key"], h["value"]))
            if pat == "/*":
                out.append("  ! Access-Control-Allow-Origin")   # Pages adds it by default; Firebase does not
            seen.update(h["key"] for h in rule["headers"])
    for host in ("https://%s.pages.dev/*" % project, "https://:version.%s.pages.dev/*" % project):
        out += [host, "  X-Robots-Tag: noindex"]
    if sum(not l.startswith(" ") for l in out) > 100 or max(map(len, out)) > 2000:
        raise SystemExit("_headers over the Pages limits (100 rules, 2000 chars a line)")
    return "\n".join(out) + "\n"


def redirects(cfg):
    out, dyn = [], 0
    for r in cfg.get("redirects", []):
        src = r["source"].replace("**", "*")
        dyn += "*" in src
        out.append("%s %s %s" % (src, r["destination"], r.get("type", 301)))
    if dyn > 100 or len(out) - dyn > 2000:
        raise SystemExit("_redirects over the Pages limits")
    return "\n".join(out) + "\n"


def main(pub, stage, project="aistepguide"):
    cfg = json.load(open(os.path.join(HERE, "firebase.json"), encoding="utf-8"))["hosting"]
    shutil.rmtree(stage, ignore_errors=True)
    shutil.copytree(pub, os.path.join(stage, "dist"))
    # The owner dashboard is NOT uploaded by default: Cloudflare Access covers the custom domain only, and a path check in a
    # Pages Function is bypassed with encoded paths. CF_ADMIN=1 only after Access also covers every *.pages.dev host.
    if os.environ.get("CF_ADMIN") != "1":
        shutil.rmtree(os.path.join(stage, "dist", "admin"), ignore_errors=True)
    for name, text in (("_headers", headers(cfg, project)), ("_redirects", redirects(cfg))):
        open(os.path.join(stage, "dist", name), "w", encoding="utf-8").write(text)
    print("cf_pages: staged %s" % stage)


if __name__ == "__main__":
    main(*sys.argv[1:])
