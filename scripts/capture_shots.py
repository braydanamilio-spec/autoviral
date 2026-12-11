#!/usr/bin/env python3
"""Real-screenshot capture for AutoViral videos (manifest driven).

Manifest: render/assets/shots/manifest.json (format in docs/SHOTS.md).

Commands
  capture_shots.py [--manifest M] [--only id,id] [--expired] [--dry-run]
        Re-capture shots with Playwright (page/element/region) or re-render terminal frames.
        --expired : only shots whose captured_at + expires_days is in the past (or missing file).
  capture_shots.py --import ID=/path/image.(jpg|png)
        Register an image captured by hand (Claude in Chrome etc.): converts to PNG, applies
        the entry's mask_rects (blanked, normalised boxes), sets captured_at + image_size.
  capture_shots.py --export-article ID|ALL [--out-dir D] [--width 1400]
        Website article image (crop + highlights/arrows, WebP q90, 1280-1600 px).
  capture_shots.py --for-scripts render/x.vi.v3.json [render/long/y.vi.json ...] [--dpr 2]
        Re-capture (always, not only expired) every shot a video script references (scene "shot", visual kind "shot",
        sources items; also the script's "base" file), at device scale --dpr (default 2 = crisp Ken-Burns zoom). CI runs this
        right before rendering; a failed capture keeps the committed PNG.
  capture_shots.py --terminal ID
        Render the terminal frame for ID from its stored raw output (no network).

Rules baked in: public pages only (no cookies / no login), cookie banners hidden, fonts awaited,
animations frozen, 'blur'/'hide' selectors and 'mask_rects' applied before saving.
Playwright is only imported when needed:  pip install playwright && playwright install --with-deps chromium
"""
import argparse, datetime as dt, json, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "render" / "assets" / "shots"
DEFAULT_MANIFEST = SHOTS / "manifest.json"
TODAY = dt.date.today().isoformat()

COOKIE_SELECTORS = [
    "#onetrust-banner-sdk", "#onetrust-consent-sdk", "[id*=cookie i]", "[class*=cookie i]",
    "[class*=consent i]", "[aria-label*=cookie i]", "[data-testid*=cookie i]",
    "#CybotCookiebotDialog", ".fc-consent-root", "[id*=gdpr i]", "[class*=gdpr i]",
]
FIND_JS = ("const __find=(sel,text)=>{const c=[...document.querySelectorAll(sel)].filter(x=>x.offsetParent!==null&&x.textContent.includes(text));"
           "c.sort((a,b)=>a.textContent.length-b.textContent.length);return c[0]||null};")
FREEZE_CSS = "*{animation:none!important;transition:none!important;caret-color:transparent!important}html{scroll-behavior:auto!important}"


def load(path):
    return json.loads(Path(path).read_text())


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def is_expired(s):
    f = SHOTS / s["file"]
    if not f.exists() or not s.get("captured_at"):
        return True
    age = (dt.date.today() - dt.date.fromisoformat(s["captured_at"])).days
    return age >= int(s.get("expires_days", 30))


def apply_masks(img, rects):
    """rects: normalised [x,y,w,h]; blanked with flat colour (used for personal UI, e.g. avatar bars)."""
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    W, H = img.size
    for r in rects or []:
        x, y, w, h = r[:4]
        col = tuple(r[4]) if len(r) > 4 else (245, 245, 245)
        d.rectangle([x * W, y * H, (x + w) * W, (y + h) * H], fill=col)
    return img


def finish(s, img):
    from PIL import Image
    img = img.convert("RGB")
    img = apply_masks(img, s.get("mask_rects"))
    out = SHOTS / s["file"]
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    s["image_size"] = {"w": img.size[0], "h": img.size[1]}
    s["captured_at"] = TODAY


# ---------------------------------------------------------------- terminal frames
def _font(size):
    from PIL import ImageFont
    for p in ["/System/Library/Fonts/Menlo.ttc", "/Library/Fonts/Menlo.ttc",
              "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_terminal(s):
    """Dark terminal window PNG from the REAL command + REAL stored output (never invented)."""
    from PIL import Image, ImageDraw
    t = s["terminal"]
    raw = (SHOTS / t["output_file"]).read_text()
    lines = raw.splitlines()
    a, b = t.get("lines", [1, len(lines)])
    lines = lines[a - 1:b]
    size = int(t.get("font_px", 22))
    f = _font(size)
    cw = f.getlength("M")
    lh = int(size * 1.5)
    maxc = int(t.get("max_cols", 64))
    import textwrap
    def wrap(ln, indent=""):
        if len(ln) <= maxc:
            return [ln]
        lead = len(ln) - len(ln.lstrip())
        return textwrap.wrap(ln, maxc, subsequent_indent=" " * (lead + 2), break_long_words=True, replace_whitespace=False, drop_whitespace=False) or [ln]
    wrapped = []
    for ln in lines:
        wrapped += wrap(ln)
    cmd_lines = wrap(f"$ {t['command']}")
    pad = 28
    W = int(cw * maxc + pad * 2)
    top = 56
    H = top + pad + lh * (len(cmd_lines) + len(wrapped) + 1) + pad
    img = Image.new("RGB", (W, H), (22, 27, 34))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, top - 8], fill=(40, 46, 56))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([18 + i * 26, 16, 34 + i * 26, 32], fill=c)
    title = t.get("title", "bash")
    d.text((W // 2 - f.getlength(title) / 2, 12), title, font=f, fill=(150, 160, 175))
    y = top + pad // 2
    for ln in cmd_lines:
        d.text((pad, y), ln, font=f, fill=(126, 231, 135)); y += lh
    for ln in wrapped:
        col = (139, 148, 158) if ln.lstrip().startswith("#") else (230, 237, 243)
        d.text((pad, y), ln, font=f, fill=col); y += lh
    finish(s, img)
    s.setdefault("capture_tool", "terminal-render")


def run_terminal_capture(s):
    """Re-run the (read-only, public, whitelisted) command and store its output."""
    t = s["terminal"]
    allowed = ("curl -s", "curl -fsS", "gh api", "git ls-remote", "python3 -c")
    if not t["command"].startswith(allowed):
        raise SystemExit(f"terminal command not whitelisted: {t['command']}")
    out = subprocess.run(t["command"], shell=True, capture_output=True, text=True, timeout=60).stdout
    (SHOTS / t["output_file"]).write_text(out)


# ---------------------------------------------------------------- article export (website)
def export_article(s, out_dir, width=1400):
    """Article image: optional crop, highlights/arrows drawn, WebP q90, 1280-1600 px wide.
    Uses s['article'] = {article_id, paragraph_hint, alt, crop?[x,y,w,h] normalised, out_name?, arrows?[{from:[x,y],to:[x,y]}]}."""
    from PIL import Image, ImageDraw, ImageFont
    import math
    a = s["article"]
    img = Image.open(SHOTS / s["file"]).convert("RGB")
    W, H = img.size
    cx, cy, cw, ch = a.get("crop", [0, 0, 1, 1])
    S = max(1, round(width / (cw * W)))  # upscale factor for crisp lines
    img = img.crop((int(cx * W), int(cy * H), int((cx + cw) * W), int((cy + ch) * H)))
    w0, h0 = img.size
    tw = max(1280, min(1600, width))
    img = img.resize((tw, round(h0 * tw / w0)), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    X = lambda nx: (nx - cx) / cw * tw
    Y = lambda ny: (ny - cy) / ch * img.size[1]
    for h in s.get("highlights", []):
        if h.get("type", "box") != "box":
            continue
        x, y, w, hh = h["box"]
        d.rounded_rectangle([X(x) - 6, Y(y) - 4, X(x + w) + 6, Y(y + hh) + 4], radius=8, outline=(255, 196, 0), width=4)
        if h.get("label"):
            f = _font(22)
            tx, ty = X(x), max(2, Y(y) - 34)
            tw_ = f.getlength(h["label"]) + 16
            d.rounded_rectangle([tx, ty, tx + tw_, ty + 30], radius=8, fill=(255, 196, 0))
            d.text((tx + 8, ty + 3), h["label"], font=f, fill=(20, 20, 20))
    for ar in a.get("arrows", []):
        (x1, y1), (x2, y2) = ar["from"], ar["to"]
        p1, p2 = (X(x1), Y(y1)), (X(x2), Y(y2))
        d.line([p1, p2], fill=(255, 64, 64), width=5)
        ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
        for da in (2.6, -2.6):
            d.line([p2, (p2[0] + 24 * math.cos(ang + da), p2[1] + 24 * math.sin(ang + da))], fill=(255, 64, 64), width=5)
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    name = a.get("out_name") or f"{a['article_id']}-{s['id']}.webp"
    img.save(out_dir / name, "WEBP", quality=90, method=6)
    a["exported"] = {"file": name, "w": img.size[0], "h": img.size[1], "at": TODAY}
    print("exported", out_dir / name, img.size)


# ---------------------------------------------------------------- playwright
def capture_web(shots, dry):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import io
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for s in shots:
            vp = s.get("viewport", {"w": 1280, "h": 720, "dpr": 2})
            print(f"capture {s['id']}  {s['source_url']}  {vp['w']}x{vp['h']}")
            if dry:
                continue
            ctx = browser.new_context(
                viewport={"width": vp["w"], "height": vp["h"]}, device_scale_factor=vp.get("dpr", 2),
                is_mobile=vp["w"] < 600, has_touch=vp["w"] < 600, locale="en-US",
                color_scheme=s.get("color_scheme", "light"),
                user_agent=s.get("user_agent"),
            )  # fresh context: no cookies, never logged in
            page = ctx.new_page()
            try:
                page.goto(s["source_url"], wait_until="domcontentloaded", timeout=45000)
                try:
                    page.wait_for_load_state("networkidle", timeout=15000)
                except Exception:
                    pass
                page.add_style_tag(content=FREEZE_CSS)
                page.evaluate("document.fonts && document.fonts.ready")
                hide = COOKIE_SELECTORS + s.get("hide", [])
                page.add_style_tag(content=",".join(hide) + "{display:none!important}")
                for sel in s.get("blur", []):
                    page.add_style_tag(content=f"{sel}{{filter:blur(12px)!important}}")
                sc = s.get("scroll_to"); anc = s.get("anchor")
                if anc:   # scroll the element holding anchor.text to anchor.at (fraction of the viewport height)
                    page.evaluate(FIND_JS + "([sel,text,at])=>{const e=__find(sel,text);if(e){e.scrollIntoView();window.scrollBy(0,-window.innerHeight*at)}}",
                                  [anc.get("selector", "p,h1,h2,h3,li,th,td"), anc["text"], anc.get("at", .3)])
                elif sc:
                    page.evaluate(
                        "([sel,off,text])=>{let e=text?[...document.querySelectorAll(sel)].find(x=>x.textContent.trim().startsWith(text)):document.querySelector(sel);"
                        "if(e){e.scrollIntoView();window.scrollBy(0,off||0)}}",
                        [sc["selector"], sc.get("offset", -60), sc.get("text")])
                elif s.get("scroll_y"):
                    page.evaluate("y=>window.scrollTo(0,y)", s["scroll_y"])
                if s.get("wait_for"):
                    page.wait_for_selector(s["wait_for"], timeout=15000)
                page.wait_for_timeout(800)
                boxes = []
                for hl in s.get("highlights", []):   # text-anchored highlights: box measured on THIS capture (normalised to the viewport)
                    if hl.get("text") and s["method"] == "page":
                        b = page.evaluate(FIND_JS + "([sel,text])=>{const e=__find(sel,text);if(!e)return null;const r=e.getBoundingClientRect();"
                                          "return [r.left/innerWidth,r.top/innerHeight,r.width/innerWidth,r.height/innerHeight]}",
                                          [hl.get("selector", "p,h1,h2,h3,li,th,td"), hl["text"]])
                        if b and 0 <= b[1] < 1: hl["box"] = [round(v, 4) for v in b]; boxes.append(hl["box"])
                        else: print(f"  highlight text not found/visible: {hl['text']!r} (kept old box)")
                if boxes and s.get("focus_from_highlights", True):
                    x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes); x1 = max(b[0] + b[2] for b in boxes); y1 = max(b[1] + b[3] for b in boxes)
                    s["focus_box"] = [round(max(0, x0 - .03), 4), round(max(0, y0 - .06), 4), round(min(1, x1 + .03) - max(0, x0 - .03), 4), round(min(1, y1 + .06) - max(0, y0 - .06), 4)]
                if s["method"] == "element":
                    png = page.locator(s["element"]).first.screenshot()
                elif s["method"] == "region":
                    x, y, w, h = s["region"]
                    png = page.screenshot(clip={"x": x, "y": y, "width": w, "height": h})
                else:
                    png = page.screenshot()
                finish(s, Image.open(io.BytesIO(png)))
                s["capture_tool"] = "playwright"
                s["check"] = {"status": "needs-review", "checked_at": None,
                              "notes": "auto re-captured: run docs/SHOTS.md checklist"}
            except Exception as e:  # keep old image, flag
                print(f"  FAILED {s['id']}: {e}", file=sys.stderr)
                s.setdefault("check", {})["status"] = "capture-failed"
            finally:
                ctx.close()
        browser.close()


def script_shot_ids(paths):
    """Shot ids referenced anywhere in these script JSONs (and their `base` files)."""
    ids, seen = [], set()

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "shot" and isinstance(v, str): ids.append(v)
                elif k == "shot" and isinstance(v, dict) and isinstance(v.get("id"), str): ids.append(v["id"])
                elif k == "kind" and v == "shot" and isinstance(o.get("id"), str): ids.append(o["id"])
                else: walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)

    todo = [Path(p) for p in paths]
    while todo:
        p = todo.pop()
        if p in seen or not p.exists(): continue
        seen.add(p); j = load(p); walk(j)
        if isinstance(j, dict) and j.get("base"): todo.append(p.parent / j["base"])
    return list(dict.fromkeys(ids))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    ap.add_argument("--only", default="")
    ap.add_argument("--expired", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--import", dest="imp", default="")
    ap.add_argument("--terminal", default="")
    ap.add_argument("--export-article", default="", help="shot id, or ALL (entries with an `article` block)")
    ap.add_argument("--out-dir", default=str(SHOTS / "articles"))
    ap.add_argument("--width", type=int, default=1400)
    ap.add_argument("--for-scripts", nargs="*", default=None)
    ap.add_argument("--dpr", type=float, default=0)
    a = ap.parse_args()
    m = load(a.manifest)
    by = {s["id"]: s for s in m["shots"]}

    if a.imp:
        sid, path = a.imp.split("=", 1)
        from PIL import Image
        finish(by[sid], Image.open(path))
        save(a.manifest, m); print("imported", sid); return
    if a.terminal:
        render_terminal(by[a.terminal]); save(a.manifest, m); print("rendered", a.terminal); return

    if a.export_article:
        for x in m["shots"]:
            if x.get("article") and a.export_article in ("ALL", x["id"]):
                export_article(x, a.out_dir, a.width)
        save(a.manifest, m); return
    if a.for_scripts is not None:
        ids = script_shot_ids(a.for_scripts); a.only = ",".join(i for i in ids if i in by); a.expired = False
        print("shots used by", " ".join(a.for_scripts), "->", a.only or "(none)")
        if not a.only: return
    only = set(filter(None, a.only.split(",")))
    sel = [s for s in m["shots"] if (not only or s["id"] in only) and (not a.expired or is_expired(s))]
    term = [s for s in sel if s["method"] == "terminal"]
    web = [s for s in sel if s["method"] in ("page", "element", "region")]
    for s in term:
        print("terminal", s["id"])
        if not a.dry_run:
            if s["terminal"].get("rerun", True):
                run_terminal_capture(s)
            render_terminal(s)
    if a.dpr:
        for s_ in web: s_["viewport"] = dict(s_.get("viewport") or {"w": 1280, "h": 720}, dpr=a.dpr)
    if web and a.dry_run:
        for s_ in web: print(f"capture {s_['id']}  {s_['source_url']}  (dry run)")
    elif web:
        capture_web(web, a.dry_run)   # dry runs never import playwright (render.yml runs them with the bare system python)
    if not a.dry_run:
        save(a.manifest, m)
    print(f"done: {len(sel)} shot(s)")


if __name__ == "__main__":
    main()
