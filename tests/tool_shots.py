#!/usr/bin/env python3
"""Real screenshots of the featured /apps/ tools, one per language, for the homepage (site/static/shots/<lang>/<tool>.webp).
Runs on CI (ui-sheets.yml, job toolshots) against a local build; the result is pushed to branch tool-shots and committed by hand.
  python3 tests/tool_shots.py --dir site/public --out out/tool-shots"""
import argparse, functools, http.server, io, os, sys, threading
from PIL import Image
from playwright.sync_api import sync_playwright

TOOLS = ("ai-token-counter", "prompt-builder", "mcp-config-generator", "ai-model-price-compare", "agent-cost-estimator", "qr-code")
LANGS = ("en", "vi", "pt", "de", "fr", "es", "it", "ru", "ja", "ko", "id", "tr", "hi", "ar", "th")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", default="site/public"); ap.add_argument("--out", default="out/tool-shots")
    a = ap.parse_args()
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.abspath(a.dir)); H.log_message = lambda *x: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % srv.server_address[1]
    n, missing = 0, []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={"width": 960, "height": 900}, color_scheme="dark", reduced_motion="reduce")
        ctx.add_init_script("try{localStorage.setItem('theme','dark')}catch(e){}")
        ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) or "media.aistepguide.com" in r.request.url else r.abort())
        for lang in LANGS:
            for tool in TOOLS:
                path = "%s/apps/%s/" % ("" if lang == "en" else "/" + lang, tool)
                if not os.path.exists(os.path.join(a.dir, path.strip("/"), "index.html")):
                    missing.append(path); continue
                p = ctx.new_page()
                try:
                    p.goto(base + path, wait_until="load", timeout=45000)
                    p.evaluate("async () => { await document.fonts.ready; await new Promise(r => setTimeout(r, 300)) }")
                    ex = p.query_selector("main .tool .chips .chip, main .tool button[data-preset], main .tool [data-sample]")
                    if ex and ex.is_visible():
                        ex.click(); p.wait_for_timeout(500)
                    p.add_style_tag(content="header.site,.langbar,.crumbs{display:none!important}")
                    el = p.query_selector("main .tool") or p.query_selector("main")
                    el.scroll_into_view_if_needed(); p.evaluate("e => scrollTo(0, e.getBoundingClientRect().top + scrollY - 16)", el)
                    p.wait_for_timeout(200)
                    box = el.bounding_box()
                    x, w = max(0, box["x"] - 16), min(960, box["width"] + 32)
                    im = Image.open(io.BytesIO(p.screenshot(clip={"x": x, "y": 0, "width": min(w, 960 - x), "height": round(min(w, 960 - x) * .625)}))).convert("RGB")
                    d = os.path.join(a.out, lang); os.makedirs(d, exist_ok=True)
                    im.resize((720, 450), Image.LANCZOS).save(os.path.join(d, tool + ".webp"), quality=70, method=6)
                    n += 1
                except Exception as e:
                    missing.append(path + " " + repr(e)[:100])
                p.close()
        br.close()
    print("::notice title=tool-shots::%d shots; missing: %s" % (n, ", ".join(missing)[:1500] or "none"))
    return 0 if n else 1


if __name__ == "__main__":
    sys.exit(main())
