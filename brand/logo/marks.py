"""Mark concepts + gradient-capable renderer (colour 'G' = brand gradient). Shared by build_v3.py."""
import math
from PIL import Image, ImageDraw, ImageChops
import build_logo as L

GA, GB = "#00f3ff", "#6d7dff"          # gradient (dark bg): neon cyan -> electric periwinkle
GA_L, GB_L = "#00a3bd", "#4a55e6"      # on light backgrounds
def star(cx, cy, r, inner=0.3): return L.star(cx, cy, r, inner)
def line(pts, w, c): return ("line", pts, w, c)

# each concept: fn(spark, ink) -> (elems in a 100-unit space, (x0,y0,w,h) visible box)
def c1(spark="#ffffff", ink=None):
    return [line([(7,93),(7,74),(34,74),(34,53),(61,53),(61,32),(88,32)], 11, "G"), ("poly", star(80, 11, 12.5), spark)], (1.5, -1.5, 92, 100)
def c2(spark="#ffffff", ink=None):
    return [("rr", 0, 0, 100, 100, 24, "G"), line([(20,78),(20,64),(40,64),(40,50),(60,50),(60,38),(76,38)], 9, spark), ("poly", star(76, 19, 11), spark)], (0, 0, 100, 100)
def c3(spark="#ffffff", ink=None):
    return [line([(74,22),(26,22),(26,50),(74,50),(74,78),(22,78)], 11, "G"), ("poly", star(80, 22, 14), spark)], (16.5, 8, 77, 76)
def c4(spark="#ffffff", ink=None):
    return [("rr", 6, 68, 26, 26, 7, "G"), ("rr", 37, 42, 26, 26, 7, "G"), ("poly", star(80, 22, 19), spark)], (6, 3, 88, 91)
def c5(spark="#ffffff", ink=None):
    return [line([(12,92),(50,22),(88,92)], 11, "G"), line([(31,74),(44,74),(44,62),(57,62)], 8, "G"), ("poly", star(50, 12, 13), spark)], (6.5, -1, 87, 99)
def c6(spark="#ffffff", ink=None):
    bars = [("rr", 10, 68, 34, 13, 4, "#ffffff"), ("rr", 28, 53, 34, 13, 4, "#ffffff"), ("rr", 46, 38, 34, 13, 4, "#ffffff")]
    return [("rr", 0, 0, 100, 100, 26, "G")] + bars + [("poly", star(80, 20, 11, 0.28), "#ffffff")], (0, 0, 100, 100)
def _ai(x, y, cap, w):
    e, _ = L.glyph_text("AI", x, y, cap, lambda i: "#ffffff", w); return e
def c7(spark="#ffffff", ink=None):   # AI top-left + 4 small steps + sparkle
    bars = [("rr", 8 + i*17, 82 - i*13, 28, 10, 3.5, "#ffffff") for i in range(4)]
    return [("rr", 0, 0, 100, 100, 26, "G")] + _ai(12, 13, 25, 1.75) + bars + [("poly", star(82, 21, 11, 0.28), "#ffffff")], (0, 0, 100, 100)
def c8(spark="#ffffff", ink=None):   # big AI + sparkle (16px)
    return [("rr", 0, 0, 100, 100, 26, "G")] + _ai(24, 28, 46, 1.4) + [("poly", star(80, 20, 12, 0.28), "#ffffff")], (0, 0, 100, 100)
CONCEPTS = {"c7": ("AI+steps", c7), "c8": ("AI big", c8), "c6": ("Glass steps", c6), "c1": ("Stair + spark", c1), "c2": ("Stair tile", c2), "c3": ("Stepped S", c3), "c4": ("Stepping stones", c4), "c5": ("A-stair", c5)}

def _bbox(elems):
    xs, ys = [], []
    for e in elems:
        if e[0] == "rr": xs += [e[1], e[1]+e[3]]; ys += [e[2], e[2]+e[4]]
        elif e[0] == "poly": xs += [p[0] for p in e[1]]; ys += [p[1] for p in e[1]]
        elif e[0] == "line":
            r = e[2]/2; xs += [p[0]-r for p in e[1]] + [p[0]+r for p in e[1]]; ys += [p[1]-r for p in e[1]] + [p[1]+r for p in e[1]]
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None

def place(concept, x, y, h, theme="dark", spark=None):
    """visible mark box top-left (x,y), visible height h -> (elems, width). elems may contain 'G'."""
    fn = CONCEPTS[concept][1]; el, (x0, y0, w, hh) = fn(spark or ("#ffffff" if theme == "dark" else L.INK))
    s = h / hh
    return L.tf(el, x - x0*s, y - y0*s, s), w*s

def raster(elems, W, H, bg=None, ss=4, theme="dark"):
    ga, gb = (GA, GB) if theme == "dark" else (GA_L, GB_L)
    G = [e for e in elems if (e[0] in ("rr", "poly") and e[-1] == "G") or (e[0] == "line" and e[3] == "G")]
    bb = _bbox(G)
    im = Image.new("RGBA", (W*ss, H*ss), L.hexrgb(bg) + (255,) if bg else (0, 0, 0, 0))
    for e in elems:
        isg = e in G
        if not isg:
            im.alpha_composite(Image.merge("RGBA", L.raster([e], W, H, bg=None, ss=1).split()).resize((W*ss, H*ss)) if False else _one(e, W, H, ss)); continue
        m = _one(e, W, H, ss, mask=True)
        x0, y0, x1, y1 = [int(v*ss) for v in bb]; x0 = max(x0, 0); y0 = max(y0, 0); x1 = min(max(x1, x0+1), W*ss); y1 = min(max(y1, y0+1), H*ss)
        bw, bh = x1-x0, y1-y0
        hr = Image.linear_gradient("L").rotate(90, expand=True).resize((bw, bh))   # left->right 0..255
        vr = Image.linear_gradient("L").resize((bw, bh)).transpose(Image.FLIP_TOP_BOTTOM)                           # bottom->top 0..255
        t = ImageChops.add(hr, vr, scale=2.0)
        col = Image.composite(Image.new("RGB", (bw, bh), L.hexrgb(gb)), Image.new("RGB", (bw, bh), L.hexrgb(ga)), t)
        full = Image.new("RGB", (W*ss, H*ss), L.hexrgb(ga)); full.paste(col, (x0, y0))
        im.paste(full, (0, 0), m)
    return im.resize((W, H), Image.LANCZOS)

def _one(e, W, H, ss, mask=False):
    """render a single element at ss scale as RGBA (or L mask)"""
    if mask:
        m = Image.new("L", (W*ss, H*ss), 0); d = ImageDraw.Draw(m); S = lambda v: v*ss
        if e[0] == "rr": d.rounded_rectangle([S(e[1]), S(e[2]), S(e[1]+e[3])-1, S(e[2]+e[4])-1], radius=S(e[5]), fill=255)
        elif e[0] == "poly": d.polygon([(S(x), S(y)) for x, y in e[1]], fill=255)
        elif e[0] == "line":
            r = S(e[2])/2; pts = [(S(x), S(y)) for x, y in e[1]]; d.line(pts, fill=255, width=int(round(S(e[2]))), joint="curve")
            for x, y in pts: d.ellipse([x-r, y-r, x+r, y+r], fill=255)
        return m
    m = _one(e, W, H, ss, mask=True); col = e[2] if e[0] == "poly" else (e[3] if e[0] == "line" else e[6])
    return Image.composite(Image.new("RGBA", m.size, L.hexrgb(col) + (255,)), Image.new("RGBA", m.size, (0, 0, 0, 0)), m)

def svg(elems, W, H, bg=None, theme="dark", title="AI Step Guide"):
    ga, gb = (GA, GB) if theme == "dark" else (GA_L, GB_L)
    G = [e for e in elems if (e[0] in ("rr", "poly") and e[-1] == "G") or (e[0] == "line" and e[3] == "G")]
    bb = _bbox(G); defs = ""
    if bb: defs = '<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (L.f(bb[0]), L.f(bb[3]), L.f(bb[2]), L.f(bb[1]), ga, gb)
    body = L.svg_elems(elems).replace('"G"', '"url(#g)"')
    b = '<rect width="%s" height="%s" fill="%s"/>' % (W, H, bg) if bg else ""
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" width="%s" height="%s" role="img" aria-label="%s"><title>%s</title>%s%s%s</svg>\n' % (W, H, W, H, title, title, defs, b, body)
