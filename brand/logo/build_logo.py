#!/usr/bin/env python3
"""AI Step Guide logo system generator. Stdlib + PIL (rasters only).
One geometry -> SVG text + PIL raster (4x supersample). Wordmark = geometric stroke
glyphs baked as paths (no font dependency). Run: python3 brand/logo/build_logo.py"""
import math, json, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
def out(*p):
    path = os.path.join(HERE, *p); os.makedirs(os.path.dirname(path), exist_ok=True); return path

# ---------- palette ----------
BG = "#0a0e1a"; PANEL = "#0f1626"; GRID = "#141b30"
CYAN = "#00f3ff"; YELLOW = "#facc15"; GREEN = "#4ade80"
WHITE = "#f4f7fb"; MUTED = "#8a97b8"
INK = "#0a0e1a"; TEAL = "#007f95"; AMBER = "#d99a00"   # light-bg variants
LANG = {  # language accent = spark colour + chip (matches existing channel kit)
  "pt-BR": ("PT", "#22d3ee", "IA na Prática"),
  "en":    ("EN", "#facc15", "AI Step by Step"),
  "de":    ("DE", "#4ade80", "KI Schritt für Schritt"),
  "fr":    ("FR", "#fb923c", "L'IA pas à pas"),
  "vi":    ("VI", "#c084fc", "AI Từng Bước"),
}

# ---------- tiny scene graph ----------
# elems: ("rr",x,y,w,h,r,fill) ("poly",pts,fill) ("line",pts,w,color) ("circ",cx,cy,r,fill) ("ring",cx,cy,r,w,color)
def tf(elems, ox, oy, s):
    o = []
    P = lambda pts: [(ox + x * s, oy + y * s) for x, y in pts]
    for e in elems:
        k = e[0]
        if k == "rr": o.append(("rr", ox+e[1]*s, oy+e[2]*s, e[3]*s, e[4]*s, e[5]*s, e[6]))
        elif k == "poly": o.append(("poly", P(e[1]), e[2]))
        elif k == "line": o.append(("line", P(e[1]), e[2]*s, e[3]))
        elif k == "circ": o.append(("circ", ox+e[1]*s, oy+e[2]*s, e[3]*s, e[4]))
        elif k == "ring": o.append(("ring", ox+e[1]*s, oy+e[2]*s, e[3]*s, e[4]*s, e[5]))
    return o

def f(v): return ("%.2f" % v).rstrip("0").rstrip(".")
def svg_elems(elems, cls=None):
    o = []
    for e in elems:
        k = e[0]
        if k == "rr": o.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"/>' % (f(e[1]), f(e[2]), f(e[3]), f(e[4]), f(e[5]), e[6]))
        elif k == "poly": o.append('<path d="M%sZ" fill="%s"/>' % ("L".join("%s %s" % (f(x), f(y)) for x, y in e[1]), e[2]))
        elif k == "line": o.append('<path d="M%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>' % ("L".join("%s %s" % (f(x), f(y)) for x, y in e[1]), e[3], f(e[2])))
        elif k == "circ": o.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(e[1]), f(e[2]), f(e[3]), e[4]))
        elif k == "ring": o.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (f(e[1]), f(e[2]), f(e[3]), e[5], f(e[4])))
    return "".join(o)

def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def raster(elems, w, h, bg=None, ss=4):
    im = Image.new("RGBA", (w*ss, h*ss), hexrgb(bg) + (255,) if bg else (0, 0, 0, 0))
    d = ImageDraw.Draw(im); S = lambda v: v * ss
    for e in elems:
        k = e[0]
        if k == "rr": d.rounded_rectangle([S(e[1]), S(e[2]), S(e[1]+e[3])-1, S(e[2]+e[4])-1], radius=S(e[5]), fill=hexrgb(e[6]))
        elif k == "poly": d.polygon([(S(x), S(y)) for x, y in e[1]], fill=hexrgb(e[2]))
        elif k == "line":
            c = hexrgb(e[3]); r = S(e[2]) / 2; pts = [(S(x), S(y)) for x, y in e[1]]
            d.line(pts, fill=c, width=int(round(S(e[2]))), joint="curve")
            for x, y in pts: d.ellipse([x-r, y-r, x+r, y+r], fill=c)
        elif k == "circ": d.ellipse([S(e[1]-e[3]), S(e[2]-e[3]), S(e[1]+e[3]), S(e[2]+e[3])], fill=hexrgb(e[4]))
        elif k == "ring": d.ellipse([S(e[1]-e[3]), S(e[2]-e[3]), S(e[1]+e[3]), S(e[2]+e[3])], outline=hexrgb(e[5]), width=int(S(e[4])))
    return im.resize((w, h), Image.LANCZOS)

def svg_doc(elems, w, h, bg=None, title="AI Step Guide", extra=""):
    b = '<rect width="%s" height="%s" fill="%s"/>' % (w, h, bg) if bg else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s" role="img" aria-label="%s"><title>%s</title>%s%s%s</svg>\n'
            % (w, h, w, h, title, title, extra, b, svg_elems(elems)))

# ---------- the mark (100-unit box; content x6..94, y1..96) ----------
def star(cx, cy, r, inner=0.3):
    pts = []
    for i in range(8):
        a = -math.pi/2 + i*math.pi/4; rr = r if i % 2 == 0 else r*inner
        pts.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
    return pts
STAIR = [(7,93),(7,74),(34,74),(34,53),(61,53),(61,32),(88,32)]   # guidance path: three rising steps
STAIR_W = 11
SPARK = (80, 11, 12.5)
X0, Y0, MW, MH = 1.5, -1.0, 92.0, 99.5      # visible box of the mark (units)
def mark(bar=CYAN, spark=YELLOW, bar_cols=None):
    return [("line", STAIR, STAIR_W, bar), ("poly", star(*SPARK), spark)]
def mark_at(x, y, h, **kw):
    """place mark so its visible box has height h with top-left at (x,y); returns elems, width"""
    s = h / MH
    return tf(mark(**kw), x - X0*s, y - Y0*s, s), MW*s

# ---------- wordmark glyphs (stroke centre-lines, cap height 10) ----------
def arc(cx, cy, rx, ry, a0, a1, n=24):
    return [(cx + rx*math.cos(math.radians(a0 + (a1-a0)*i/n)), cy + ry*math.sin(math.radians(a0 + (a1-a0)*i/n))) for i in range(n+1)]
GL = {}
GL["A"] = (6, [[(0,10),(3,0),(6,10)], [(1.3,6.8),(4.7,6.8)]])
GL["I"] = (0, [[(0,0),(0,10)]])
GL["S"] = (5.6, [arc(2.8,2.5,2.8,2.5,-30,-270) + arc(2.8,7.5,2.8,2.5,-90,150)[1:]])
GL["T"] = (6, [[(0,0),(6,0)], [(3,0),(3,10)]])
GL["E"] = (5, [[(5,0),(0,0),(0,10),(5,10)], [(0,5),(4.2,5)]])
GL["P"] = (5.6, [[(0,10),(0,0),(2.8,0)] + arc(2.8,2.8,2.8,2.8,-90,90)[1:] + [(0,5.6)]])
GL["G"] = (6, [arc(3,5,3,5,-38,-330) + [(6,5.2),(3.3,5.2)]])
GL["U"] = (5.6, [[(0,0),(0,7.4)] + arc(2.8,7.4,2.8,2.6,180,0)[1:] + [(5.6,0)]])
GL["D"] = (5.8, [[(0,10),(0,0),(2.3,0)] + arc(2.3,5,3.5,5,-90,90)[1:] + [(0,10)]])
GL["N"] = (5.6, [[(0,10),(0,0),(5.6,10),(5.6,0)]])
GL["F"] = (5, [[(5,0),(0,0),(0,10)], [(0,5),(4,5)]])
GL["R"] = (5.6, [[(0,10),(0,0),(2.8,0)] + arc(2.8,2.8,2.8,2.8,-90,90)[1:] + [(0,5.6)], [(2.4,5.6),(5.6,10)]])
GL["V"] = (6, [[(0,0),(3,10),(6,0)]])
STROKE = 2.0; TRACK = 3.6; SPACE = 6.0
def text_units(txt):
    return sum(GL[c][0] for c in txt if c != " ") + TRACK*(len(txt)-1) + 0  # approx; spaces counted via TRACK+SPACE below
def glyph_text(txt, x, y, cap, colors, weight=1.0):
    """returns elems, width. colors: callable(index_in_text)->hex. cap = cap height in output units"""
    s = cap/10.0; cx = 0; e = []
    for i, c in enumerate(txt):
        if c == " ": cx += SPACE; continue
        w, strokes = GL[c]
        for st in strokes:
            e.append(("line", [(x + (cx + px)*s, y + py*s) for px, py in st], STROKE*s*weight, colors(i)))
        cx += w + TRACK
    return e, (cx - TRACK)*s
WORD = "AI STEP GUIDE"
def wordmark(x, y, cap, mode="dark"):
    main, ai = (WHITE, CYAN) if mode == "dark" else (INK, TEAL)
    if mode in ("black", "white"): main = ai = "#000000" if mode == "black" else "#ffffff"
    return glyph_text(WORD, x, y, cap, lambda i: ai if i < 2 else main)

# ---------- lockups ----------
def theme(mode):
    return {"dark": dict(bar=CYAN, spark=YELLOW, bg=BG), "light": dict(bar=TEAL, spark=AMBER, bg="#ffffff"),
            "black": dict(bar="#000000", spark="#000000", bg=None), "white": dict(bar="#ffffff", spark="#ffffff", bg=None)}[mode]
def lockup_h(mode, pad=0.25):
    t = theme(mode); H = 100.0; cap = 36.0; gap = 28.0
    m, mw = mark_at(0, 0, H, bar=t["bar"], spark=t["spark"])
    wx = mw + gap; we, ww = wordmark(wx, H - cap - STROKE*cap/20, cap, mode)
    inner_w = wx + ww + STROKE*cap/10/2; P = H*pad
    return tf(m + we, P, P, 1), inner_w + 2*P, H + 2*P, t["bg"]
def lockup_s(mode, pad=0.25):
    t = theme(mode); H = 100.0; cap = 21.0
    m, mw = mark_at(0, 0, H, bar=t["bar"], spark=t["spark"])
    _, ww = wordmark(0, 0, cap, mode); W = max(ww, mw); we, _ = wordmark((W-ww)/2, H + 24, cap, mode)
    m = tf(m, (W-mw)/2, 0, 1); P = H*pad
    return tf(m + we, P, P, 1), W + 2*P, H + 24 + cap + 2*P, t["bg"]
def mark_only(mode, pad=0.12):
    t = theme(mode); H = 100.0; m, mw = mark_at(0, 0, H, bar=t["bar"], spark=t["spark"]); P = H*pad
    return tf(m, P, P, 1), mw + 2*P, H + 2*P, t["bg"]

def save_svg(name, built, transparent=False):
    el, w, h, bg = built; w, h = round(w, 1), round(h, 1)
    open(out("svg", name + ".svg"), "w").write(svg_doc(el, w, h, None if transparent else bg, "AI Step Guide"))
    return el, w, h, bg
def save_png(name, built, width, transparent=False, sub="png"):
    el, w, h, bg = built; s = width / w; H = round(h*s)
    im = raster(tf(el, 0, 0, s), width, H, None if transparent else bg)
    im.save(out(sub, name + ".png")); return im

# ---------- tile icons ----------
def tile(size, bg=BG, spark=YELLOW, bar=CYAN, mark_frac=0.62, radius=0.0, ring=False, bar_cols=None, shift=(0,0)):
    """mark centred in square canvas; returns elems and bg. radius=corner fraction (0=full-bleed)"""
    h = size*mark_frac; s = h/MH
    ox = (size - MW*s)/2 + shift[0]*size; oy = (size - MH*s)/2 + shift[1]*size
    e = []
    if radius: e.append(("rr", 0, 0, size, size, size*radius, bg))
    return e + tf(mark(bar=bar, spark=spark, bar_cols=bar_cols), ox - X0*s, oy - Y0*s, s)
def png_tile(name, size, sub="favicon", frac=0.62, radius=0.0, transparent_corners=False, **kw):
    e = tile(size, mark_frac=frac, radius=radius if transparent_corners else 0, **kw)
    im = raster(e, size, size, None if transparent_corners else kw.get("bg", BG), ss=4 if size >= 64 else 8)
    im.save(out(sub, name)); return im

def main():
    # ===== 1. primary SVG logos + PNG previews =====
    for mode in ("dark", "light"):
        for nm, fn in (("horizontal", lockup_h), ("stacked", lockup_s)):
            b = fn(mode); save_svg("logo-%s-%s" % (nm, mode), b); save_png("logo-%s-%s" % (nm, mode), b, 1600)
        b = mark_only(mode); save_svg("mark-%s" % mode, b, transparent=True); save_png("mark-%s" % mode, b, 800, transparent=True)
    for mode in ("black", "white"):
        for nm, fn in (("horizontal", lockup_h), ("stacked", lockup_s)):
            b = fn(mode); save_svg("logo-%s-mono-%s" % (nm, mode), b, True); save_png("logo-%s-mono-%s" % (nm, mode), b, 1600, True)
        b = mark_only(mode); save_svg("mark-mono-%s" % mode, b, True); save_png("mark-mono-%s" % mode, b, 800, True)
    # app-tile mark (dark rounded square) svg
    S = 512; save_svg("mark-tile", (tile(S, radius=0.22), S, S, None), True)

    # ===== 2. favicon set =====
    fav = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><title>AI Step Guide</title>
<style>.t{fill:#0a0e1a}.b{fill:#00f3ff}.s{fill:#facc15}@media (prefers-color-scheme:light){.t{fill:#0a0e1a}.b{fill:#00f3ff}.s{fill:#facc15}}</style>
%s</svg>\n'''
    # scheme aware: dark tab -> dark tile w/ cyan; light tab -> same tile (always readable) but with deeper accents on a pale tile
    s = 64*0.74/MH; ox = (64 - MW*s)/2 - X0*s; oy = (64 - MH*s)/2 - Y0*s
    css = ("<style>.t{fill:%s}.b{stroke:%s}.s{fill:%s}@media (prefers-color-scheme:light){.t{fill:%s}.b{stroke:%s}.s{fill:%s}}</style>"
           % (BG, CYAN, YELLOW, "#e6fbff", TEAL, "#e0a000"))
    body = '<rect class="t" width="64" height="64" rx="14"/>'
    body += '<path class="b" d="M%s" fill="none" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"/>' % ("L".join("%s %s" % (f(ox+px*s), f(oy+py*s)) for px, py in STAIR), f(STAIR_W*s))
    body += '<path class="s" d="M%sZ"/>' % "L".join("%s %s" % (f(ox+px*s), f(oy+py*s)) for px, py in star(*SPARK))
    open(out("favicon", "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><title>AI Step Guide</title>%s%s</svg>\n' % (css, body))
    sp = 16/MH
    pe = tf(mark(bar="#000000", spark="#000000"), (16 - MW*sp)/2 - X0*sp, (16 - MH*sp)/2 - Y0*sp, sp)
    open(out("favicon", "safari-pinned-tab.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><title>AI Step Guide</title>%s</svg>\n' % svg_elems(pe))
    # PNG icons
    for n in (16, 32, 48):
        png_tile("favicon-%d.png" % n, n, frac=0.78 if n <= 32 else 0.74, radius=0.22, transparent_corners=True)
    write_ico(out("favicon", "favicon.ico"), [(16, "favicon-16.png"), (32, "favicon-32.png"), (48, "favicon-48.png")])
    png_tile("apple-touch-icon.png", 180, frac=0.62)
    png_tile("android-chrome-192x192.png", 192, frac=0.62, radius=0.2, transparent_corners=True)
    png_tile("android-chrome-512x512.png", 512, frac=0.62, radius=0.2, transparent_corners=True)
    png_tile("maskable-512x512.png", 512, frac=0.46)          # full bleed, mark inside 80% safe circle
    png_tile("mstile-150x150.png", 150, frac=0.60, bg=BG)
    png_tile("mstile-310x310.png", 310, frac=0.60, bg=BG)
    open(out("favicon", "site.webmanifest"), "w").write(json.dumps({
        "name": "AI Step Guide", "short_name": "AI Step", "description": "Learn AI tools one step at a time.",
        "start_url": "/", "display": "standalone", "background_color": BG, "theme_color": BG,
        "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
                  {"src": "/android-chrome-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                  {"src": "/maskable-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=2) + "\n")
    open(out("favicon", "browserconfig.xml"), "w").write('<?xml version="1.0" encoding="utf-8"?>\n<browserconfig><msapplication><tile><square150x150logo src="/mstile-150x150.png"/><square310x310logo src="/mstile-310x310.png"/><TileColor>#0a0e1a</TileColor></tile></msapplication></browserconfig>\n')

    # ===== social cards =====
    social("og-default.png", 1200, 630)
    social("twitter-card.png", 1200, 600)

    # ===== 3. channel variants =====
    for lang, (code, acc, name) in LANG.items():
        channel(lang, code, acc, name)

def write_ico(path, items):
    import struct
    blobs = []
    for n, fn in items:
        data = open(out("favicon", fn), "rb").read(); blobs.append((n, data))
    hdr = struct.pack("<HHH", 0, 1, len(blobs)); off = 6 + 16*len(blobs); ent = b""; body = b""
    for n, d in blobs:
        ent += struct.pack("<BBBBHHII", n, n, 0, 0, 1, 32, len(d), off + len(body)); body += d
    open(path, "wb").write(hdr + ent + body)

def grid_bg(w, h, step=40):
    im = Image.new("RGB", (w, h), hexrgb(BG)); d = ImageDraw.Draw(im)
    for x in range(0, w, step): d.line([(x, 0), (x, h)], fill=hexrgb(GRID))
    for y in range(0, h, step): d.line([(0, y), (w, y)], fill=hexrgb(GRID))
    return im
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
def fnt(sz, bold=True): return ImageFont.truetype(FONT, sz, index=1 if bold else 0)

def social(name, W, H):
    base = grid_bg(W, H).convert("RGBA")
    # steps motif bottom-right, ghosted
    ghost = [("rr", W-420+i*130, H-70-(60+i*90), 110, 60+i*90+70, 14, c) for i, c in enumerate(["#0f2a3a", "#0f3a4a", "#115061"])]
    base.alpha_composite(raster(ghost, W, H, None, 2))
    el, lw, lh, _ = lockup_h("dark", pad=0); s = 640 / lw
    e = tf(el, 70, 150 if H == 630 else 140, s)
    base.alpha_composite(raster(e, W, H, None, 2))
    d = ImageDraw.Draw(base)
    d.text((70, 150 + lh*s + 56), "Learn AI tools, one step at a time.", font=fnt(46), fill=hexrgb(WHITE))
    d.text((70, 150 + lh*s + 122), "Tutorials  •  News  •  Tool guides", font=fnt(30, False), fill=hexrgb(MUTED))
    d.text((70, H - 70), "aistepguide.com", font=fnt(30), fill=hexrgb(CYAN))
    base.convert("RGB").save(out("favicon", name))

def chip(cx, cy, code, acc, cap, color_text=BG):
    """pill with 2-letter glyph code, centred on (cx,cy)"""
    s = cap/10; tw = GL[code[0]][0] + TRACK + GL[code[1]][0]
    w = (tw + 9)*s; h = cap*1.9
    e = [("rr", cx - w/2, cy - h/2, w, h, h/2, acc)]
    ge, gw = glyph_text(code, cx - tw*s/2, cy - cap/2, cap, lambda i: color_text, 1.25)
    return e + ge

def channel(lang, code, acc, name):
    # avatar 800: dark bg+grid, accent ring (YouTube circle-crop safe), mark centred, chip below
    S = 800; base = grid_bg(S, S).convert("RGBA")
    e = [("ring", 400, 400, 372, 10, acc)]
    h = 340; s = h/MH
    e = [("ring", 400, 400, 372, 10, acc)] + tf(mark(spark=acc), 400 - (X0+MW/2)*s, 118 - Y0*s, s)
    e += chip(400, 598, code, acc, 52)
    base.alpha_composite(raster(e, S, S, None, 3))
    base.convert("RGB").save(out("channels", "avatar.%s.png" % lang))
    open(out("channels", "avatar.%s.svg" % lang), "w").write(svg_doc(e, S, S, BG, name))
    # watermark: transparent 300x300 (use at 150), no grid
    W = 300; s2 = 160/MH
    we = tf(mark(spark=acc), 150 - (X0+MW/2)*s2, 28 - Y0*s2, s2) + chip(150, 248, code, acc, 26)
    raster(we, W, W, None, 4).save(out("channels", "watermark.%s.png" % lang))
    open(out("channels", "watermark.%s.svg" % lang), "w").write(svg_doc(we, W, W, None, name))

if __name__ == "__main__":
    main(); print("ok")
