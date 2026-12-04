#!/usr/bin/env python3
"""Contact sheets of every page type (desktop + mobile, dark + light) plus automatic checks: broken images, raw markdown,
horizontal overflow, script errors. Text/overlap collisions are tests/ui_overlap.py's job (not repeated here).
  python3 tests/ui_sheets.py --dir site/public --lang vi --out out/ui-sheets"""
import argparse, functools, glob, http.server, io, json, os, re, sys, threading
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

VIEWS = (("desktop", 1280, 900, 3, 420), ("mobile", 375, 812, 4, 300))   # name, width, height, screens kept, tile width
CHECK = r"""() => { const bad = [...document.images].filter(i => i.getAttribute('src') && i.complete && !i.naturalWidth && i.getClientRects().length).map(i => i.getAttribute('src').slice(0, 90));
  const c = (document.querySelector('main') || document.body).cloneNode(true); c.querySelectorAll('pre,code,textarea,script,style').forEach(e => e.remove());
  const m = c.textContent.match(/!\[[^\]]*\]\(|\]\((?:https?:|\/)|\*\*[^*\n]{1,60}\*\*|(?:^|\n)#{2,4} |\{\{\w+\}\}/);
  return { broken: bad.slice(0, 5), raw: m ? m[0].slice(0, 60) : null, overflow: Math.max(0, document.documentElement.scrollWidth - innerWidth) }; }"""


def pages(root, lang):
    pre = "" if lang == "en" else "/" + lang
    def kids(rel, n=1):
        d = os.path.join(root, rel.strip("/"))
        k = sorted(x for x in os.listdir(d) if os.path.isfile(os.path.join(d, x, "index.html"))) if os.path.isdir(d) else []
        return ["%s/%s/" % (rel.rstrip("/"), x) for x in k[:n]]
    def slug(pid, fallback):   # page slugs are localized (vi: /gioi-thieu/): read them from the content front matter
        for f in glob.glob("site/content/%s/pages/*.md" % lang):
            m = re.search(r"\A---\n(.*?)\n---", open(f, encoding="utf-8").read(), re.S)
            if m and re.search(r"^id: %s$" % pid, m.group(1), re.M):
                s = re.search(r"^slug: (\S+)$", m.group(1), re.M)
                return s.group(1) if s else os.path.basename(f)[:-3]
        return fallback
    p = [("home", pre + "/"), ("guides", pre + "/guides/")] + [("guide", u) for u in kids(pre + "/guides/")]
    p += [("resources", pre + "/resources/")] + [("resource", u) for u in kids(pre + "/resources/", 2)] + [("topic", u) for u in kids(pre + "/topics/")]
    p += [("apps", pre + "/apps/"), ("tool", pre + "/apps/ai-token-counter/"), ("about", pre + "/%s/" % slug("about", "about")), ("partner", pre + "/%s/" % slug("partnerships", "partnerships")), ("search", pre + "/search/"), ("404", pre + "/404.html")]
    return [(k, u) for k, u in p if os.path.exists(os.path.join(root, u.strip("/")))]


def sheet(tiles, tw, path):
    h = max(t.height for _, t in tiles)
    per = 7
    rows = [tiles[i:i + per] for i in range(0, len(tiles), per)]
    im = Image.new("RGB", (per * (tw + 12) + 12, len(rows) * (h + 40) + 12), (255, 0, 255))
    d = ImageDraw.Draw(im)
    for r, row in enumerate(rows):
        for i, (label, t) in enumerate(row):
            x, y = 12 + i * (tw + 12), 12 + r * (h + 40)
            d.rectangle([x, y, x + tw, y + 22], fill=(0, 0, 0)); d.text((x + 6, y + 6), label, fill=(255, 255, 255))
            im.paste(t, (x, y + 26))
    im.save(path, quality=62, optimize=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", default="site/public"); ap.add_argument("--lang", default="en"); ap.add_argument("--out", default="out/ui-sheets")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.abspath(a.dir)); H.log_message = lambda *x: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % srv.server_address[1]
    found, report = [], []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for view, w, h, screens, tw in VIEWS:
            for theme in ("dark", "light"):
                ctx = br.new_context(viewport={"width": w, "height": h}, color_scheme=theme, reduced_motion="reduce")
                ctx.add_init_script("try{localStorage.setItem('theme','%s')}catch(e){}" % theme)
                ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) or "media.aistepguide.com" in r.request.url else r.abort())
                tiles = []
                for kind, path in pages(a.dir, a.lang):
                    p = ctx.new_page(); errs = []
                    p.on("pageerror", lambda e: errs.append(str(e)[:120]))
                    r = {"lang": a.lang, "view": view, "theme": theme, "kind": kind, "url": path}
                    try:
                        p.goto(base + path, wait_until="load", timeout=45000)
                        p.evaluate("async () => { await document.fonts.ready; for (let y = 0; y < Math.min(document.documentElement.scrollHeight, 12000); y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); await new Promise(r => setTimeout(r, 400)); }")
                        r.update(p.evaluate(CHECK))
                        total = p.evaluate("document.documentElement.scrollHeight")
                        png = p.screenshot(full_page=True, clip={"x": 0, "y": 0, "width": w, "height": min(total, h * screens)})
                        t = Image.open(io.BytesIO(png)).convert("RGB")
                        tiles.append(("%s %s %s %s" % (a.lang, kind, view, theme), t.resize((tw, max(1, round(t.height * tw / t.width))))))
                    except Exception as e:
                        r["error"] = repr(e)[:200]
                    r["errors"] = errs[:3]; report.append(r); p.close()
                    if r.get("broken") or r.get("raw") or r.get("overflow", 0) > 1 or r.get("error") or r["errors"]:
                        found.append("%s %s %s %s: %s" % (view, theme, kind, path, {k: r[k] for k in ("broken", "raw", "overflow", "error", "errors") if r.get(k)}))
                if tiles:
                    sheet(tiles, tw, os.path.join(a.out, "%s-%s-%s.jpg" % (a.lang, view, theme)))
                ctx.close()
        br.close()
    json.dump(report, open(os.path.join(a.out, "%s.json" % a.lang), "w"), ensure_ascii=False, indent=1)
    print("::notice title=ui-sheets %s (%d findings)::%s" % (a.lang, len(found), "%0A".join(x.replace("%", "%25") for x in found[:40]) or "clean"))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
