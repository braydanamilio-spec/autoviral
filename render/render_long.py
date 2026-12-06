#!/usr/bin/env python3
"""Long-form (16:9, 1920x1080, 24fps) explainer renderer. Neon style of render.py, own 16:9 grid + collision checker.
Usage:
  python3 render_long.py --check long/*.json                    layout collision check (no audio, no video)
  python3 render_long.py --still long/x.json outdir 0,5,12      PNG stills (scene indexes, flattened; chapter cards are not indexed)
  python3 render_long.py --thumb long/x.json out.png            1280x720 thumbnail
  python3 render_long.py long/x.json outdir [--audio-only] [--sound]  full render -> outdir/<slug>.mp4 + .srt + .thumb.png (--sound = opt-in music bed + SFX, render/sound/)
Script JSON: see docs/LONGFORM.md. Memory: one frame at a time; CPU: only the first ANIM seconds of a scene are animated,
later frames are cached bytes; each chapter is encoded as its own segment then concatenated with -c copy.
"""
import json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import beats, karaoke, langs
import render as R                      # read-only reuse: palette, fonts, easing, text measuring
from render import C, font, ease, mix, tw, wrap, fit_font

W, H, FPS, ANIM, PAD = 1920, 1080, 24, 1.6, 0.5
MX = 90
ZONES = {"hud": (0, 0, W, 110), "content": (MX, 130, W - MX, 880), "sub": (MX, 900, W - MX, 1040)}
CH_COL = [C["cyan"], C["yellow"], C["green"], C["orange"], C["cyan"], C["yellow"], C["green"], C["orange"]]

def make_bg():
    im = Image.new("RGB", (W, H), R.BG)
    g = Image.new("RGB", (W, H), (0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse((200, 60, W - 200, 760), fill=(14, 40, 62)); gd.ellipse((1100, 500, W + 300, H + 200), fill=(34, 20, 56))
    im = ImageChops.add(im, g.filter(ImageFilter.GaussianBlur(160)))
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(18, 26, 46))
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(18, 26, 46))
    return im
BGIM = make_bg()

# ---------- canvas with bbox registry ----------
class Cv:
    def __init__(s, im): s.im = im; s.d = ImageDraw.Draw(im); s.lay = []
    def reg(s, name, bb, parent=None, zone="content"): s.lay.append((name, tuple(float(v) for v in bb), parent, zone)); return bb
    def text(s, t, x, y, f, col, a=1.0, align="l", glow=True, name=None, parent=None, zone="content"):
        b0 = s.d.textbbox((0, 0), t, font=f); w = b0[2] - b0[0]
        px = x - b0[0] - (w / 2 if align == "c" else (w if align == "r" else 0))
        if a < .03:   # not revealed yet: nothing drawn (mix() fades to black, which shows as dark ghost text on the grid)
            bb = (px + b0[0], y + b0[1], px + b0[2], y + b0[3])
            if name: s.reg(name, bb, parent, zone)
            return bb
        if glow and a > .3:
            for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)): s.d.text((px + dx, y + dy), t, font=f, fill=mix(col, .28 * a))
        s.d.text((px, y), t, font=f, fill=mix(col, a))
        bb = (px + b0[0], y + b0[1], px + b0[2], y + b0[3])
        if name: s.reg(name, bb, parent, zone)
        return bb
    def box(s, x0, y0, x1, y1, col, a=1.0, fill=None, r=22, wd=3, name=None, parent=None, ticks=False):
        ticks = ticks and R.SCRIPT == "latin"   # CJK / Devanagari: the corner brackets read as a line of tiny text
        d = s.d
        if a < .03:
            if name: s.reg(name, (x0, y0, x1, y1), parent)
            return
        if fill: d.rounded_rectangle((x0, y0, x1, y1), r, fill=mix(fill, a * .30))
        d.rounded_rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), r + 2, outline=mix(col, .25 * a), width=wd + 3)
        d.rounded_rectangle((x0, y0, x1, y1), r, outline=mix(col, a), width=wd)
        if ticks:
            c = mix(col, a)
            for (cx, cy, sx, sy) in ((x0 - 10, y0 - 10, 1, 1), (x1 + 10, y0 - 10, -1, 1), (x0 - 10, y1 + 10, 1, -1), (x1 + 10, y1 + 10, -1, -1)):
                d.line([(cx, cy), (cx + sx * 28, cy)], fill=c, width=3); d.line([(cx, cy), (cx, cy + sy * 28)], fill=c, width=3)
        if name: s.reg(name, (x0, y0, x1, y1), parent)

def _ov(a, b): return a[0] < b[2] + 2 and b[0] < a[2] + 2 and a[1] < b[3] + 2 and b[1] < a[3] + 2
def check_layout(tag, lay):
    errs = []; by = {n: b for n, b, _, _ in lay}
    for n, b, p, z in lay:
        zb = ZONES[z]
        if p is None and (b[0] < zb[0] - .5 or b[1] < zb[1] - .5 or b[2] > zb[2] + .5 or b[3] > zb[3] + .5):
            errs.append(f"{tag}: '{n}' {tuple(int(v) for v in b)} outside {z} zone {zb}")
        if p in by:
            pb = by[p]
            if b[0] < pb[0] - .5 or b[1] < pb[1] - .5 or b[2] > pb[2] + .5 or b[3] > pb[3] + .5:
                errs.append(f"{tag}: '{n}' {tuple(int(v) for v in b)} overflows parent '{p}' {tuple(int(v) for v in pb)}")
    for i in range(len(lay)):
        for j in range(i + 1, len(lay)):
            (n1, b1, p1, _), (n2, b2, p2, _) = lay[i], lay[j]
            if p1 == p2 and _ov(b1, b2): errs.append(f"{tag}: '{n1}' overlaps '{n2}' {tuple(int(v) for v in b1)} x {tuple(int(v) for v in b2)}")
    return errs

def A(sc, u, i, d):
    """Alpha of revealable element i: timed by the beat planner when sc['_ue'] is set (render), else the legacy stagger d (stills/check)."""
    ue = sc.get("_ue")
    if ue is None or i >= len(ue): return ease(u * 3 - d)
    return ease(ue[i] * 3)

def title_of(c, sc, u, y=150):
    if sc.get("title"):
        f = fit_font(c.d, sc["title"], 60, W - 2 * MX - 20, True)
        c.text(sc["title"], W / 2, y, f, C["yellow"], ease(u * 4), "c", name="title")

def fit_wrap(c, s, sizes, maxw, maxlines, bold=True, mono=False):
    for sz in sizes:
        f = font(sz, bold, mono); ls = wrap(c.d, s, f, maxw)
        if len(ls) <= maxlines: return f, ls, sz
    return f, ls, sz

def balance(c, s, f, ls):
    """Two-line titles: break where the longer line is shortest (no orphan word under a full line)."""
    toks = langs.split(s)
    if len(ls) != 2 or len(toks) < 3: return ls
    return min(([langs.join(toks[:i]), langs.join(toks[i:])] for i in range(1, len(toks))), key=lambda p: max(tw(c.d, x, f)[0] for x in p))

# ---------- scene templates (u = 0..1 animation progress; 1 = settled) ----------
def s_title(c, sc, u):
    nl = len(sc["lines"]); k = 1.35 if R.SCRIPT != "latin" else 1.45   # CJK / Devanagari titles are short: bigger type, or the opening card reads as mostly empty
    step = int(150 * k); y = 505 - (step * nl + (90 if sc.get("tag") else 0)) / 2 + 20
    for i, ln in enumerate(sc["lines"]):
        f = fit_font(c.d, ln, int((120 if i == 0 else 104) * k), W - 2 * MX - 40, True)
        c.text(ln, W / 2, y, f, C["white"] if i == 0 else C["yellow"], A(sc, u, i, i * .4), "c", name=f"t{i}"); y += step
    if sc.get("tag"):
        f = font(40, True, True)
        c.text(sc["tag"], W / 2, y + 40, f, C["cyan"], A(sc, u, nl, 1.2), "c", glow=False, name="tag")

def s_stat(c, sc, u):
    title_of(c, sc, u)
    a = A(sc, u, 0, 0); x0, x1, y0, y1 = 360, W - 360, 230, 620
    c.box(x0, y0, x1, y1, C["cyan"], a, fill=(12, 20, 38), r=30, name="card", ticks=True)
    c.text("● LIVE", x0 + 36, y0 + 28, font(34, True, True), C["green"], a, glow=False, name="live", parent="card")
    top = y0 + 28 + 44                                   # below the LIVE chip: tall Devanagari ink (CI fonts) used to be pushed up into it
    size = int(120 + 120 * a)
    while True:
        f = fit_font(c.d, sc["value"], size, x1 - x0 - 80, True, True); bb = c.d.textbbox((0, 0), sc["value"], font=f)
        if bb[3] - bb[1] <= y1 - 12 - top or size <= 48: break
        size -= 8
    h = tw(c.d, sc["value"], f)[1]
    vy = max(top - bb[1], min(y0 + (y1 - y0) / 2 - h / 2 + 6, y1 - 12 - bb[3]))   # tall script faces (CJK) sit low: keep the ink inside the card
    c.text(sc["value"], W / 2, vy, f, C["cyan"], min(1, a * 1.5), "c", name="value", parent="card")
    f, ls, _ = fit_wrap(c, sc["label"], (48, 42, 36), W - 2 * MX - 300, 2)
    h = 36 + 58 * len(ls); a2 = A(sc, u, 1, 1)
    c.box(240, 670, W - 240, 670 + h, C["yellow"], a2, fill=C["yellow"], r=20, name="labelbox")
    for i, l in enumerate(ls): c.text(l, W / 2, 686 + 58 * i, f, C["yellow"], a2, "c", glow=False, name=f"l{i}", parent="labelbox")

def s_flow(c, sc, u):
    title_of(c, sc, u)
    n = len(sc["nodes"]); gap = 120; bw = (W - 2 * MX - gap * (n - 1)) / n; y0, y1 = (360, 610) if sc.get("caption") else (390, 670)   # centre the row in the content zone, else QC reads it as top-heavy
    for i, t in enumerate(sc["nodes"]):
        a = A(sc, u, i, i * .35); x0 = MX + i * (bw + gap); col = CH_COL[i % 4]
        c.box(x0, y0, x0 + bw, y1, col, a, fill=col, r=22, name=f"n{i}", ticks=(i == n - 1))
        f, ls, _ = fit_wrap(c, t, (48, 44, 40, 36, 34), bw - 40, 3)
        by = (y0 + y1) / 2 - 28 * len(ls)
        for j, l in enumerate(ls): c.text(l, x0 + bw / 2, by + 56 * j, f, C["white"], a, "c", glow=False, name=f"n{i}.{j}", parent=f"n{i}")
        if i < n - 1:
            ax = x0 + bw + 22; ay = (y0 + y1) / 2; aa = A(sc, u, i + 1, i * .35 + .3)
            if aa > .03: c.d.line([(ax, ay), (ax + gap - 66, ay)], fill=mix(C["dim"], aa), width=5)
            if aa > .03: c.d.polygon([(ax + gap - 66, ay - 16), (ax + gap - 66, ay + 16), (ax + gap - 40, ay)], fill=mix(C["dim"], aa))
            c.reg(f"arr{i}", (ax, ay - 16, ax + gap - 40, ay + 16))
    if sc.get("caption"):
        f, ls, _ = fit_wrap(c, sc["caption"], (46, 40, 36), W - 2 * MX - 100, 3)
        for j, l in enumerate(ls): c.text(l, W / 2, 710 + 60 * j, f, C["yellow"], A(sc, u, n, 1.2), "c", name=f"cap{j}")

def s_points(c, sc, u):
    title_of(c, sc, u)
    y = 270; f = font(44, True); lw = 1400
    for i, it in enumerate(sc["items"]):
        a = A(sc, u, i, i * .45); col = CH_COL[i % 4]
        ls = wrap(c.d, it, f, lw); h = 40 + 54 * len(ls)
        c.box(MX + 60, y, W - MX - 60, y + h, col, a, fill=col, r=18, name=f"row{i}", ticks=(i == len(sc["items"]) - 1))
        if a > .03: c.d.ellipse((MX + 100, y + h / 2 - 24, MX + 148, y + h / 2 + 24), outline=mix(col, a), width=3)
        c.reg(f"ico{i}", (MX + 100, y + h / 2 - 24, MX + 148, y + h / 2 + 24), f"row{i}")
        c.text(str(i + 1), MX + 124, y + h / 2 - 20, font(36, True, True), col, a, "c", glow=False, name=f"num{i}", parent=f"ico{i}")
        for j, l in enumerate(ls): c.text(l, MX + 190, y + 20 + 54 * j, f, C["white"], a, glow=False, name=f"t{i}.{j}", parent=f"row{i}")
        y += h + 24

def s_compare(c, sc, u):
    title_of(c, sc, u)
    for k, side in enumerate(("left", "right")):
        S = sc[side]; col = C["red"] if k == 0 and sc.get("bad_left") else (C["cyan"] if k == 0 else C["green"])
        x0 = MX + k * (W - 2 * MX) / 2 + (0 if k == 0 else 30); x1 = x0 + (W - 2 * MX) / 2 - 30
        base = 0 if k == 0 else 1 + len(sc["left"]["items"]); a = A(sc, u, base, k * .5)
        c.box(x0, 260, x1, 840, col, a, fill=(12, 20, 38), r=26, name=f"p{k}", ticks=True)
        f = fit_font(c.d, S["title"], 66, x1 - x0 - 60, True)
        c.text(S["title"], (x0 + x1) / 2, 290, f, col, a, "c", name=f"p{k}.title", parent=f"p{k}")
        sizes = (52, 48, 44, 40, 36, 32, 28) if R.SCRIPT == "latin" else (66, 60, 52, 46, 40, 36, 32)
        for si in range(len(sizes)):   # largest size whose wrapped items still fit inside the card (y 410-830): wide faces on CI wrapped to an extra line and ran out the bottom
            fi, _, _ = fit_wrap(c, " ".join(S["items"]), sizes[si:], x1 - x0 - 120, 99 if R.SCRIPT == "latin" else len(S["items"]))
            lh = int(fi.size * 1.3); tot = sum(lh * len(wrap(c.d, it, fi, x1 - x0 - 110)) + 30 for it in S["items"]) - 30
            if tot <= 400: break
        y = 410 + max(0, (410 - tot) // 2)
        for i, it in enumerate(S["items"]):
            ls = wrap(c.d, it, fi, x1 - x0 - 110)
            ai = A(sc, u, base + 1 + i, k * .5 + .4 + i * .3)
            dy = fi.size // 2 - 6
            if ai > .03: c.d.ellipse((x0 + 32, y + dy, x0 + 56, y + dy + 24), fill=mix(col, ai))
            c.reg(f"p{k}.dot{i}", (x0 + 32, y + dy, x0 + 56, y + dy + 24), f"p{k}")
            for j, l in enumerate(ls): c.text(l, x0 + 76, y + lh * j, fi, C["white"], ai, glow=False, name=f"p{k}.i{i}.{j}", parent=f"p{k}")
            y += lh * len(ls) + 30

def s_meter(c, sc, u):
    col = C[sc.get("color", "cyan")]; pct = sc["pct"] * (ease(sc["_mp"]) if "_mp" in sc else ease(u * 1.2))
    f = fit_font(c.d, sc["label"], 70, W - 2 * MX - 20, True, True)
    c.text(sc["label"], W / 2, 210, f, col, ease(u * 4), "c", name="label")
    px0, px1, py0, py1 = 160, W - 160, 340, 700
    c.box(px0, py0, px1, py1, col, 1, fill=(12, 20, 38), r=28, name="panel", ticks=True)
    n = 40; sx0, sx1, sy0, sy1 = px0 + 40, px1 - 40, py0 + 60, py0 + 190
    sw = (sx1 - sx0 - (n - 1) * 8) / n
    for i in range(n):
        on = (i + 1) * 100 / n <= pct + 1.3; cc = C["green"] if i < 24 else (C["yellow"] if i < 34 else C["red"])
        x = sx0 + i * (sw + 8); c.d.rounded_rectangle((x, sy0, x + sw, sy1), 6, fill=mix(cc, .9) if on else (20, 30, 52))
    c.reg("meter", (sx0, sy0, sx1, sy1), "panel")
    for v, xx in ((0, sx0), (50, (sx0 + sx1) / 2), (100, sx1)):
        c.text(str(v), xx, sy1 + 16, font(32, True, True), C["dim"], 1, "c", glow=False, name=f"tick{v}", parent="panel")
    c.text(f"{int(pct)}%", W / 2, py0 + 235, font(96, True, True), col, 1, "c", name="pct", parent="panel")
    if sc.get("caption"):
        f, ls, _ = fit_wrap(c, sc["caption"], (46, 40, 36), W - 2 * MX - 100, 2)
        for j, l in enumerate(ls): c.text(l, W / 2, 740 + 58 * j, f, C["yellow"], A(sc, u, 1, 1), "c", name=f"cap{j}")

QUOTE_SIZES = (116, 104, 92, 84, 76, 68, 60, 52)
def s_quote(c, sc, u):
    a = A(sc, u, 0, 0)
    f, ls, _ = fit_wrap(c, sc["text"], QUOTE_SIZES, W - 2 * 200 - 120, 4)
    lh = int(f.size * 1.3); ch = max(330, 150 + lh * len(ls) + 50); top = int(505 - ch / 2)   # card hugs its text: never a big empty card
    c.box(200, top, W - 200, top + ch, C["yellow"], a, fill=(12, 20, 38), r=30, name="card", ticks=True)
    c.text(sc.get("tag", "KEY IDEA"), 250, top + 45, font(40, True, True), C["green"], a, glow=False, name="tag", parent="card")
    y = top + 130 + (ch - 180 - lh * len(ls)) / 2
    for j, l in enumerate(ls): c.text(l, W / 2, y + lh * j, f, C["white"], A(sc, u, 1 + j, .3 + j * .25), "c", name=f"q{j}", parent="card")

def s_chapter(c, sc, u):    # auto-generated chapter card: kicker, title, and the whole agenda (current chapter lit) so the card is never mostly empty
    col = CH_COL[sc["idx"] % 8]; a = ease(u * 3)
    c.text(f"{sc.get('kicker', 'CHAPTER')} {sc['idx'] + 1} / {sc['n']}", W / 2, 170, font(44, True, True), col, a, "c", glow=False, name="kicker")
    f, ls, _ = fit_wrap(c, sc["title"], (110, 96, 84, 72), W - 2 * MX - 80, 2)
    ls = balance(c, sc["title"], f, ls)
    lh = max(120, int(c.d.textbbox((0, 0), "Ağ|ेंQy", font=f)[3] * 1.12))   # line pitch from the real ink height: tall scripts (vi stacked marks, hi) used to touch
    for j, l in enumerate(ls): c.text(l, W / 2, 245 + lh * j, f, C["white"], ease(u * 3 - .3), "c", name=f"ct{j}")
    ag = sc.get("agenda") or []
    if ag:
        y0 = 245 + lh * len(ls) + 40; LIM = int(os.environ.get("AGENDA_LIM", 865))
        def fits(fs, cols, wmax):
            per = -(-len(ag) // cols)
            ink = max(c.d.textbbox((0, 0), t, font=fit_font(c.d, t, fs, wmax, b, False))[3] for t in ag for b in (True, False))   # bold = current row, regular = the rest (CJK fallback faces differ in height)
            return (ink, per) if y0 + (per - 1) * (ink + 10) + ink <= LIM else None
        pick = None
        for cols, wmax, top, low in ((1, 1100, 44, 28), (2, 560, 38, 24)):   # one column; when the title leaves too little height (tall CJK faces), two columns
            for fs in range(top, low - 1, -2):
                r = fits(fs, cols, wmax)
                if r: pick = (cols, wmax, fs, r); break
            if pick: break
        if not pick: pick = (2, 560, 24, (max(c.d.textbbox((0, 0), t, font=font(24, True))[3] for t in ag), -(-len(ag) // 2)))
        cols, wmax, fs, (ink, per) = pick; step = ink + 10
        for i, t in enumerate(ag):
            on = i == sc["idx"]; ci = CH_COL[i % 8]; cx = 0 if cols == 1 else (i // per) * 760; y = y0 + (i % per) * step
            nx, tx = (560, 600) if cols == 1 else (250 + cx, 290 + cx)
            af = fit_font(c.d, t, fs, wmax, on, False)
            c.text(f"{i + 1}", nx, y, font(fs, True, True), mix(ci, 1 if on else .55), min(1, a * 1.5), "r", glow=False, name=f"agn{i}")
            c.text(t, tx, y, af, C["white"], min(1, a * 1.5) * (1 if on else .62), glow=False, name=f"ag{i}")
    else:
        for i in range(sc["n"]):
            x = W / 2 - (sc["n"] * 70) / 2 + i * 70
            c.d.rounded_rectangle((x, 740, x + 52, 752), 6, fill=mix(CH_COL[i % 8], a if i <= sc["idx"] else .15))
        c.reg("dots", (W / 2 - sc["n"] * 35, 740, W / 2 + sc["n"] * 35 - 18, 752))

P = {"title": s_title, "stat": s_stat, "flow": s_flow, "points": s_points, "compare": s_compare, "meter": s_meter, "quote": s_quote, "chapter": s_chapter}
try: from templates import uikit as _UK; _UK.install_long(sys.modules[__name__])   # terminal / claudecode / shot / logos scenes (real UI + real logos, render/templates/uikit.py)
except ImportError as e: print("[uikit] not available:", e, file=sys.stderr)

# ---------- chrome, progress, subtitles ----------
def chrome(c, S, chap, nchap, ctitle):
    f = font(26, True, True)
    c.text(f"{S['series']} · {S['ep']}", MX, 36, f, C["yellow"], .85, glow=False, name="hud:series", zone="hud")
    if chap is not None:
        t = f"{chap + 1}/{nchap}  {ctitle}"; ft = fit_font(c.d, t, 30, 1000, True, True)
        c.text(t, W - MX, 34, ft, C["cyan"], 1, "r", glow=False, name="hud:chapter", zone="hud")
    c.d.line([(MX, 90), (W - MX, 90)], fill=(26, 38, 64), width=2)

def progress(c, frac, ticks):
    c.d.rectangle((0, H - 8, W, H), fill=(18, 26, 46))
    for tk in ticks: c.d.rectangle((int(W * tk) - 1, H - 14, int(W * tk) + 1, H), fill=mix(C["yellow"], .8))
    c.d.rectangle((0, H - 8, int(W * frac), H), fill=mix(C["cyan"], .9))

def sub_chunks(d, text, f=None, maxw=W - 2 * MX - 80, maxlines=2):
    f = f or font(44, True)
    sents = re.split(langs.SENT_SPLIT, text.strip()); out = []
    for s in sents:
        cur = []
        for w in langs.split(s):
            if len(wrap(d, langs.join(cur + [w]), f, maxw)) > maxlines and cur: out.append(langs.join(cur)); cur = [w]
            else: cur.append(w)
        if cur: out.append(langs.join(cur))
    return out

def subtitle(c, s):
    f = font(44, True); ls = wrap(c.d, s, f, W - 2 * MX - 80)[:2]
    y = ZONES["sub"][1] + (140 - (64 * len(ls) - 10)) / 2
    for k, ln in enumerate(ls):
        w = tw(c.d, ln, f)[0]; x0, x1 = W / 2 - w / 2 - 24, W / 2 + w / 2 + 24
        c.d.rounded_rectangle((x0, y - 6, x1, y + 54), 14, fill=(6, 9, 18), outline=(22, 32, 56))
        c.text(ln, W / 2, y, f, C["white"], 1, "c", glow=False)
        c.reg(f"sub:{k}", (x0, y - 6, x1, y + 54), None, "sub"); y += 64

# ---------- script model ----------
def flatten(S):
    """-> list of scene dicts with chapter index; chapter cards are inserted as {'v':'chapter'} items."""
    items = []; n = sum(1 for ch in S["chapters"] if not ch.get("intro")); k = 0
    kicker, key = langs.ui(S.get("lang", "en"))
    for ci, ch in enumerate(S["chapters"]):
        cn = None
        if not ch.get("intro"):
            cn = k; k += 1
            items.append({"v": "chapter", "idx": cn, "n": n, "title": ch["title"], "ch": ci, "cn": cn, "nch": n, "say": "", "vsay": ch["title"], "kicker": kicker, "agenda": [x["title"] for x in S["chapters"] if not x.get("intro")]})
        for sc in ch["scenes"]:
            items.append(dict(sc, ch=ci, cn=cn, nch=n, **({"tag": sc.get("tag") or key} if sc.get("v") == "quote" else {})))
            if sc.get("v") in ("terminal", "claudecode"): items[-1]["title"] = langs.example_title(sc.get("title"), S.get("lang", "en"))
    return items

def _hf_subfont():   # opt-in HF path only: subtitles in the same bundled Be Vietnam Pro as the HyperFrames layer (Liberation on the runner misreads tone marks)
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fonts", "BeVietnamPro-Bold.ttf")
    return ImageFont.truetype(p, 44) if os.path.exists(p) else font(44, True)

HF_VIDEO = os.environ.get("HF_VIDEO")     # opt-in A/B: full-length HyperFrames mp4 built with the same durations (hf_scenes/build.py --durs)
_hf = {"p": None, "last": None}
def hf_base(frac, ticks):
    if _hf["p"] is None:
        _hf["p"] = subprocess.Popen(["ffmpeg", "-v", "error", "-i", HF_VIDEO, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    raw = _hf["p"].stdout.read(W * H * 3)
    if len(raw) == W * H * 3: _hf["last"] = raw
    elif _hf["last"] is None: raise SystemExit("HF_VIDEO produced no frames")
    c = Cv(Image.frombytes("RGB", (W, H), _hf["last"])); progress(c, frac, ticks)
    return c.im

HF_FRAMES = os.environ.get("HF_FRAMES")   # opt-in A/B: dir from hf_scenes/extract.py; unset = unchanged PIL path
def _hf_base(sc, idx, u):
    d = os.path.join(HF_FRAMES, str(idx)); f = os.path.join(d, "last.png" if u >= 1 else f"{min(int(u * ANIM * FPS), int(ANIM * FPS) - 1):03d}.png")
    return Image.open(f).convert("RGB") if os.path.exists(f) else None

def paint(S, sc, u, sub=None, frac=0.0, ticks=(), cam=None, cache=None, key=None):
    R.set_lang(S.get("lang"))   # non-English: HUD/labels use the sans face (Menlo/DejaVu-mono lack tone-mark glyphs)
    hf = _hf_base(sc, sc.get("_i"), u) if HF_FRAMES and sc.get("_i") is not None and sc["v"] in P else None
    c = Cv(hf if hf is not None else BGIM.copy())
    if hf is None:
        if cache is not None and key is not None and key in cache: c.im.paste(cache[key]); c.d = ImageDraw.Draw(c.im)
        else:
            P[sc["v"]](c, sc, u)
            if sc.get("_hl") and sc["_hl"][0]: beats.highlight(c, sc["_hl"][0], sc["_hl"][1], C["yellow"], BGIM, 0.35 if R.SCRIPT == "latin" else 0.12)
            if cache is not None and key is not None: cache.clear(); cache[key] = c.im.copy()
        if cam: beats.apply(c.im, *cam, BGIM); c.d = ImageDraw.Draw(c.im)
        chrome(c, S, sc["cn"], sc["nch"], S["chapters"][sc["ch"]]["title"])   # HUD drawn after the camera: never moves (HF frames already contain it)
    if sub: subtitle(c, sub)
    progress(c, frac, ticks)
    return c

def check_script(path):
    S = json.load(open(path)); errs = []; k = 0
    R.set_lang(S.get("lang"))
    for i, sc in enumerate(flatten(S)):
        for u in (.35, 1.0):
            c = paint(S, sc, u, sub=("Test subtitle line one that is fairly long to wrap " * 2)[:150] if sc["v"] != "chapter" else None)
            errs += check_layout(f"{os.path.basename(path)}#{i}({sc['v']})@{u}", c.lay)
        k += 1
    return errs, k

# ---------- thumbnail 1280x720 ----------
def thumbnail(S, out):
    """Designed thumbnail (render/thumbs.py): variant a -> `out`, b and c beside it as <name>-b.png / <name>-c.png."""
    import thumbs
    for v in "abc": thumbs.long_thumb(S, out if v == "a" else f"{out[:-4]}-{v}.png", v)
    return out

# ---------- audio ----------
WORDFILES = {}
def scene_audio(i, sc, S, work, cache):
    text = sc.get("vsay") or sc.get("say")   # chapter cards voice their title (no subtitle) so the card is never a silent gap > 1.2 s
    if not text: return None, 0.0
    import tts
    mp3, used = tts.synth(text, S["lang"], S.get("tts", "auto"), cache, S.get("voice"), fmt="16:9", tier=S.get("tts_tier", "volume"))
    if not mp3: return None, 0.0
    w = f"{work}/a{i:03d}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ar", "44100", "-ac", "1", w], check=True)
    wf = mp3 + (".ctc" if os.environ.get("ALIGN") == "ctc" else "") + ".words.json"   # per-aligner cache name: cached whisper times never mask ALIGN=ctc
    if os.environ.get("TTS_WORDS") == "1" and used != "elevenlabs" and not os.path.exists(wf):   # word timestamps for karaoke (whisper or CTC), cached beside the mp3
        try: json.dump(tts.word_times(mp3, S["lang"], text), open(wf, "w"), ensure_ascii=False)
        except Exception as e: print("[tts] word timestamps failed:", repr(e)[:160])
    WORDFILES[i] = wf
    return w, tts.duration(w)

def _words_for(i, say):
    """Script-aligned [(word, start, end)] for scene i if the TTS job produced them and they match the subtitle words, else None."""
    f = WORDFILES.get(i)
    try: w = json.load(open(f)) if f and os.path.exists(f) else None
    except (OSError, ValueError): return None
    return w if w and len(w) == len(langs.split(say)) else None

def fmt_t(s): return f"{int(s // 3600):02d}:{int(s // 60 % 60):02d}:{int(s % 60):02d},{int(s % 1 * 1000):03d}"

def master(src, dst):
    """Whole voice track to -16 LUFS / -1.5 dBTP (two passes). Per-sentence loudnorm drifts once pauses are joined in (-17.7 measured)."""
    ln = "loudnorm=I=-16:TP=-1.5:LRA=11"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af", ln + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True, check=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    two = f"{ln}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", two, "-ar", "44100", "-ac", "1", dst], check=True)

def render_full(src, outdir, audio_only=False):
    S = json.load(open(src)); slug = os.path.basename(src).split(".")[0] + "." + S["lang"]
    os.makedirs(outdir, exist_ok=True); work = tempfile.mkdtemp(prefix="long_")
    cache = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "audio-long")
    R.set_lang(S.get("lang"))
    import time as _t; T0 = _t.time(); TM = {}
    items = flatten(S); durs, wavs = [], []
    for _i, _s in enumerate(items): _s["_i"] = _i
    shard = next((sys.argv[k + 1] for k, x in enumerate(sys.argv) if x == "--shard"), None)   # "i/N": synthesise only scenes with idx % N == i (parallel TTS jobs)
    for i, sc in enumerate(items):
        if shard and i % int(shard.split("/")[1]) != int(shard.split("/")[0]): wavs.append(None); durs.append(0); continue
        w, d = scene_audio(i, sc, S, work, cache); wavs.append(w)
        durs.append(2.4 if (sc["v"] == "chapter" and not w) else (d + PAD if w else max(3.0, len(langs.split(sc["say"])) / 2.6) + PAD))
    total = sum(durs); ok = all(w for w, s in zip(wavs, items) if s.get("vsay") or s.get("say")) or bool(shard)
    print(f"{slug}: {len(items)} scenes, {total:.0f}s, voice={'ok' if ok else 'MISSING'}")
    if not ok and "--allow-silent" not in sys.argv: sys.exit("ERROR: voice missing for some scenes (refusing to publish a silent video; use --allow-silent to override)")
    TM["voice (synth/cache)"] = _t.time() - T0
    if os.environ.get("HF_DURS_OUT"): json.dump({"durs": durs, "fps": FPS}, open(os.environ["HF_DURS_OUT"], "w"))   # opt-in: scene timing for hf_scenes/build.py
    import tts; tts.write_summary()
    def timings():
        f = os.environ.get("GITHUB_STEP_SUMMARY"); line = " | ".join(f"{k}: {v:.0f}s" for k, v in TM.items()); print("[time]", line)
        if f: open(f, "a").write(f"### {slug} timings\n{line}\n")
    if audio_only: timings(); return
    T1 = _t.time()
    starts = [sum(durs[:i]) for i in range(len(durs))]
    ticks = [starts[i] / total for i, s in enumerate(items) if s["v"] == "chapter"]
    # per-chapter segments
    segs = []; srt = []; probe = Cv(BGIM.copy()); beatlog = []; guard = beats.PaceGuard()
    for ci in range(len(S["chapters"])):
        idxs = [i for i, s in enumerate(items) if s["ch"] == ci]; seg = f"{work}/seg{ci}.mp4"; segs.append(seg)
        lst = open(f"{work}/l{ci}.txt", "w")
        for i in idxs:
            p = f"{work}/p{i:03d}.wav"
            af = f"apad=whole_dur={durs[i]:.3f}" if wavs[i] else None
            if wavs[i]: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wavs[i], "-af", af, p], check=True)
            else: subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{durs[i]:.3f}", p], check=True)
            lst.write(f"file '{p}'\n")
        lst.close(); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/l{ci}.txt", "-c", "copy", f"{work}/v{ci}.wav"], check=True)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                                "-pix_fmt", "yuv420p", "-g", str(FPS * 2), seg], stdin=subprocess.PIPE)
        for i in idxs:
            sc = items[i]; dur = durs[i]; f0 = int(round(starts[i] * FPS)); nfr = int(round((starts[i] + dur) * FPS)) - f0   # global frame grid: no per-scene rounding drift
            kf = _hf_subfont() if HF_VIDEO else font(44, True); kz = (ZONES["sub"][0], ZONES["sub"][1] - 6, ZONES["sub"][2], ZONES["sub"][3] + 6)
            wt = _words_for(i, sc["say"]) if sc["say"] else None
            if sc["say"] and not wt: wt = karaoke.even_words(sc["say"], 0.15, max(0.5, dur - PAD))   # silent draft only
            cs = karaoke.cues(wt, kf, W - 2 * MX - 140, dur) if wt else []
            for cu in cs: srt.append((starts[i] + cu["s"], starts[i] + cu["e"], karaoke.srt_text(cu)))
            tm = HF_FRAMES is None and not HF_VIDEO and sc["v"] in P and sc["v"] != "chapter"
            if tm:   # visual beats: reveal on spoken keywords, a move every <= 2.7 s, a hard cut every 5-8 s
                pl = beats.plan(sc, wt or [], dur, probe); ccache = {}
                for t_, k_, _ in pl["ev"]: beatlog.append((round(starts[i] + t_, 2), k_))
            ng = len(guard.events)
            guarded = bool(HF_VIDEO) or (tm and langs.script(S.get("lang", "en")) != "latin")   # PIL path in CJK / Devanagari: the focus plate alone moves too few pixels
            for fr in range(nfr):
                T = (f0 + fr) / FPS; t = max(0.0, T - starts[i])
                if HF_VIDEO: bim = guard.frame(hf_base(T / total, ticks), T, dur - t)   # HyperFrames frame + camera step when it holds still > 2.6 s
                elif tm:
                    sc["_ue"] = [max(0.0, (t - r) / ANIM) if r is not None else 1.0 for r in pl["rt"]]
                    sc["_mp"] = min(1.0, t / max(1.0, 0.8 * dur)); foc, fs, zs = beats.state(pl, t); sc["_hl"] = (foc, fs)
                    ck = None if t < ANIM or fs < 1 or any(0 < x < 0.34 for x in sc["_ue"]) else (tuple(x > 0 for x in sc["_ue"]), int(sc["_mp"] * 40), foc)
                    bim = paint(S, sc, min(1.0, t / ANIM), None, T / total, ticks, (zs, 960.0, 500.0) if zs > 1.001 else None, ccache, ck).im
                    if guarded: bim = guard.frame(bim, T, dur - t)
                elif t < ANIM: bim = paint(S, sc, t / ANIM, None, T / total, ticks).im
                else: bim = paint(S, sc, 1.0, None, T / total, ticks).im
                cu = next((x for x in cs if x["s"] <= t < x["e"]), None)
                enc.stdin.write((karaoke.draw(bim.copy(), cu, t, kf, kz) if cu else bim).tobytes())
            if guarded: beatlog += [(round(x, 2), "cam") for x in guard.events[ng:]]
        enc.stdin.close(); enc.wait(); print(f"  chapter {ci + 1} encoded")
    open(f"{work}/segs.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
    open(f"{work}/wavs.txt", "w").write("".join(f"file '{work}/v{ci}.wav'\n" for ci in range(len(segs))))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/wavs.txt", "-c", "copy", f"{work}/full.wav"], check=True)
    if any(wavs): master(f"{work}/full.wav", f"{work}/master.wav"); os.replace(f"{work}/master.wav", f"{work}/full.wav")
    mp4 = os.path.join(outdir, slug + ".mp4")   # video-only segments + ONE aac encode of the whole voice track: per-segment aac priming no longer stacks up (~33 ms/chapter drift)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/segs.txt", "-i", f"{work}/full.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", mp4], check=True)
    if ("--allow-silent" in sys.argv or not any(wavs)) and ("--sound" in sys.argv or os.environ.get("SOUND") == "1"): print("[sound] skipped: silent draft (no voice track to mix under; TP gate stays strict for voiced renders)")
    elif "--sound" in sys.argv or os.environ.get("SOUND") == "1":   # OPT-IN (default off): original music bed + transition SFX under the voice, docs/SOUND-DESIGN.md
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sound")); import mix as _mix, synth as _syn
        rep = _mix.apply_to_video(mp4, _mix.events_from_scenes(items, starts), S["lang"], variant=S.get("sound_variant", "a"), seed=_syn.seed_of(slug) % 1000)
        print(f"[sound] mixed: {rep['final']['lufs']} LUFS, TP {rep['final']['tp']} dBTP, duck {rep['duck_depth_db']} dB, sfx {rep['sfx_count']} (dropped {rep['sfx_dropped']}), min margin {rep['min_margin_db']} dB")
    import outro
    if outro.enabled(): outro.append(mp4, S)   # end card after the last word (picture + soft tail, no TTS)
    if beatlog:   # pacing report: longest stretch without a visual beat/cut (scene starts count as cuts)
        cuts = sorted({round(x, 2) for x in starts}); allb = sorted({round(x, 2) for x in starts} | {t for t, _ in beatlog} | {round(total, 2)})
        gaps = [b - a for a, b in zip(allb, allb[1:])]; cg = [b - a for a, b in zip(cuts + [total], (cuts + [total])[1:])]
        json.dump({"beats": beatlog, "max_static_s": round(max(gaps), 2), "max_between_cuts_s": round(max(cg), 2)}, open(os.path.join(outdir, slug + ".beats.json"), "w"))
        print(f"  pacing: max static {max(gaps):.1f}s, max between cuts {max(cg):.1f}s, beats {len(beatlog)}")
    with open(os.path.join(outdir, slug + ".srt"), "w") as f:
        for n, (a, b, t) in enumerate(srt, 1): f.write(f"{n}\n{fmt_t(a)} --> {fmt_t(b)}\n{t}\n\n")
    thumbnail(S, os.path.join(outdir, slug + ".thumb.png")); TM["frames + encode"] = _t.time() - T1
    words = []
    for i, f in WORDFILES.items():
        if os.path.exists(f): words += [[w, round(a + starts[i], 3), round(b + starts[i], 3)] for w, a, b in json.load(open(f))]
    if words: json.dump(words, open(os.path.join(outdir, slug + ".words.json"), "w"), ensure_ascii=False)
    timings(); print("done", mp4)

def main():
    a = sys.argv[1:]
    if a[0] == "--check":
        errs, n = [], 0
        for p in a[1:]: e, k = check_script(p); errs += e; n += k
        if errs: print(f"LAYOUT COLLISIONS: {len(errs)}"); [print("  -", e) for e in errs]; sys.exit(1)
        print(f"layout OK: {n} scenes in {len(a) - 1} scripts, 0 collisions"); return
    if a[0] == "--still":
        S = json.load(open(a[1])); os.makedirs(a[2], exist_ok=True); items = flatten(S)
        for i in [int(x) for x in a[3].split(",")]:
            c = paint(S, items[i], 1.0, (items[i]["say"] or "")[:90] or None, .4, [.2, .4, .6])
            p = os.path.join(a[2], f"{os.path.basename(a[1])[:-5]}.{i:02d}.{items[i]['v']}.png"); c.im.save(p); print(p, check_layout("still", c.lay) or "ok")
        return
    if a[0] == "--thumb": print(thumbnail(json.load(open(a[1])), a[2])); return
    render_full(a[0], a[1], "--audio-only" in a)

if __name__ == "__main__": main()
