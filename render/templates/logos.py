"""Brand logo library: SVG path rasteriser (PIL only, no cairo), registry (aliases in several languages), brand detection, tiles/badges.
Logos are Simple Icons SVGs (CC0-1.0 files; the logos themselves remain trademarks of their owners). Products without an icon get a
neutral card with the exact product name - we never draw fake logos or letter placeholders."""
import json, math, os, re
from PIL import Image, ImageDraw, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "assets", "logos")
_reg = None
_cache = {}


def registry():
    global _reg
    if _reg is None:
        _reg = json.load(open(os.path.join(DIR, "registry.json")))
    return _reg["brands"]


# ---------------- SVG path -> polygons ----------------
_tok = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")


def _arc(x1, y1, rx, ry, phi, fa, fs, x2, y2, n=18):
    if rx == 0 or ry == 0: return [(x2, y2)]
    phi = math.radians(phi); c, s = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2; x1p, y1p = c * dx + s * dy, -s * dx + c * dy
    rx, ry = abs(rx), abs(ry); lam = x1p ** 2 / rx ** 2 + y1p ** 2 / ry ** 2
    if lam > 1: rx *= math.sqrt(lam); ry *= math.sqrt(lam)
    num = rx ** 2 * ry ** 2 - rx ** 2 * y1p ** 2 - ry ** 2 * x1p ** 2; den = rx ** 2 * y1p ** 2 + ry ** 2 * x1p ** 2
    co = math.sqrt(max(0, num / den)) * (-1 if fa == fs else 1) if den else 0
    cxp, cyp = co * rx * y1p / ry, -co * ry * x1p / rx; cx, cy = c * cxp - s * cyp + (x1 + x2) / 2, s * cxp + c * cyp + (y1 + y2) / 2
    ang = lambda ux, uy, vx, vy: math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry); dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not fs and dt > 0: dt -= 2 * math.pi
    elif fs and dt < 0: dt += 2 * math.pi
    out = []
    for i in range(1, n + 1):
        t = t1 + dt * i / n; px, py = rx * math.cos(t), ry * math.sin(t); out.append((c * px - s * py + cx, s * px + c * py + cy))
    return out


_numre = re.compile(r"[\s,]*([-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?)")
_cmdre = re.compile(r"[\s,]*([MmLlHhVvCcSsQqTtAaZz])")


def path_to_polys(d):
    pos = 0; cmd = None; cur = (0.0, 0.0); start = (0.0, 0.0); polys = []; pts = []; last_c = None; last_q = None

    def num():
        nonlocal pos
        m = _numre.match(d, pos); pos = m.end(); return float(m.group(1))

    def flag():
        nonlocal pos
        while d[pos] in " ,\n\t": pos += 1
        v = int(d[pos]); pos += 1; return v

    def more():
        nonlocal pos
        m = re.compile(r"[\s,]*").match(d, pos); pos = m.end(); return pos < len(d)
    def flat_cubic(p0, p1, p2, p3, n=14):
        return [((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0],
                 (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1]) for t in [k / n for k in range(1, n + 1)]]
    while more():
        m = _cmdre.match(d, pos)
        if m: cmd = m.group(1); pos = m.end()
        rel = cmd.islower(); C = cmd.upper(); ox, oy = cur if rel else (0.0, 0.0)
        if C == "Z":
            if pts: polys.append(pts); pts = []
            cur = start; last_c = last_q = None; continue
        if C == "M":
            if pts: polys.append(pts)
            cur = (num() + ox, num() + oy); start = cur; pts = [cur]; cmd = "l" if rel else "L"; last_c = last_q = None
        elif C == "L": cur = (num() + ox, num() + oy); pts.append(cur); last_c = last_q = None
        elif C == "H": cur = (num() + (cur[0] if rel else 0), cur[1]); pts.append(cur); last_c = last_q = None
        elif C == "V": cur = (cur[0], num() + (cur[1] if rel else 0)); pts.append(cur); last_c = last_q = None
        elif C == "C":
            p1 = (num() + ox, num() + oy); p2 = (num() + ox, num() + oy); p3 = (num() + ox, num() + oy); pts += flat_cubic(cur, p1, p2, p3); cur = p3; last_c = p2; last_q = None
        elif C == "S":
            p1 = (2 * cur[0] - last_c[0], 2 * cur[1] - last_c[1]) if last_c else cur; p2 = (num() + ox, num() + oy); p3 = (num() + ox, num() + oy)
            pts += flat_cubic(cur, p1, p2, p3); cur = p3; last_c = p2; last_q = None
        elif C == "Q":
            q = (num() + ox, num() + oy); p3 = (num() + ox, num() + oy); c1 = (cur[0] + 2 / 3 * (q[0] - cur[0]), cur[1] + 2 / 3 * (q[1] - cur[1])); c2 = (p3[0] + 2 / 3 * (q[0] - p3[0]), p3[1] + 2 / 3 * (q[1] - p3[1]))
            pts += flat_cubic(cur, c1, c2, p3); cur = p3; last_q = q; last_c = None
        elif C == "T":
            q = (2 * cur[0] - last_q[0], 2 * cur[1] - last_q[1]) if last_q else cur; p3 = (num() + ox, num() + oy); c1 = (cur[0] + 2 / 3 * (q[0] - cur[0]), cur[1] + 2 / 3 * (q[1] - cur[1])); c2 = (p3[0] + 2 / 3 * (q[0] - p3[0]), p3[1] + 2 / 3 * (q[1] - p3[1]))
            pts += flat_cubic(cur, c1, c2, p3); cur = p3; last_q = q; last_c = None
        elif C == "A":
            rx, ry, phi = num(), num(), num(); fa, fs = flag(), flag(); p = (num() + ox, num() + oy); pts += _arc(cur[0], cur[1], rx, ry, phi, fa, fs, p[0], p[1]); cur = p; last_c = last_q = None
        else: raise ValueError("bad path command " + cmd)
    if pts: polys.append(pts)
    return polys


def svg_mask(svg_path, px):
    """Rasterise an icon SVG (viewBox assumed 0 0 24 24 unless given) to an 'L' alpha mask of px x px (even-odd via XOR of subpaths)."""
    key = ("mask", svg_path, px)
    if key in _cache: return _cache[key]
    s = open(svg_path, encoding="utf-8").read(); vb = re.search(r'viewBox="([^"]+)"', s); vbx = [float(v) for v in vb.group(1).split()] if vb else [0, 0, 24, 24]
    S = 4; big = px * S; sc = big / max(vbx[2], vbx[3]); acc = Image.new("L", (big, big), 0)
    for d in re.findall(r'<path[^>]*?\sd="([^"]+)"', s):
        for poly in path_to_polys(d):
            if len(poly) < 3: continue
            m = Image.new("L", (big, big), 0); ImageDraw.Draw(m).polygon([((x - vbx[0]) * sc, (y - vbx[1]) * sc) for x, y in poly], fill=255); acc = ImageChops.difference(acc, m)
    out = acc.resize((px, px), Image.LANCZOS); _cache[key] = out; return out


# ---------------- registry helpers ----------------
def _hex(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(c): return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255


def brand_color(bid):
    b = registry()[bid]; return _hex(b["hex"]) if b.get("hex") else (70, 82, 112)


def _alias_re():
    if "re" not in _cache:
        items = []
        for bid, b in registry().items():
            for a in b.get("aliases", []): items.append((a, bid, b.get("case", False)))
        items.sort(key=lambda x: -len(x[0]))   # longest first: "claude code" wins over "claude"
        _cache["re"] = items
    return _cache["re"]


def detect(text):
    """Ordered unique brand ids mentioned in text (word-boundary, case-insensitive; `case`:true brands match exact capitalisation)."""
    found, taken = [], []
    low = text.lower()
    for alias, bid, case in _alias_re():
        needs = registry()[bid].get("needs")
        if needs and not any(re.search(r"(?<![\w])" + re.escape(n) + r"(?![\w])", low) for n in needs): continue   # ambiguous word: needs a 2nd signal
        for m in re.finditer(r"(?<![\w.])" + re.escape(alias) + r"(?![\w])", text, 0 if case else re.I):
            if any(a < m.end() and m.start() < b for a, b in taken): continue
            taken.append((m.start(), m.end()))
            if bid not in [b for _, b in found]: found.append((m.start(), bid))
    return [b for _, b in sorted(found)]


CARD = (247, 247, 249)          # neutral card: every logo keeps its official colour and all tiles look like one family on any theme
GLYPH = {"chatgpt": "000000", "openai": "000000"}   # OpenAI's mark is used in black (one of its official forms), not Simple Icons' legacy teal
GRADIENT = {}   # logos stay UNMODIFIED: one official colour, original shape and proportions, never recoloured/merged into our branding


def glyph_color(bid):
    b = registry()[bid]; return _hex(GLYPH.get(bid) or b.get("hex") or "465270")


def tile(bid, px, bg_override=None):
    """RGBA logo card: neutral off-white rounded square + soft inner border, the REAL logo (Simple Icons, CC0) in its official colour.
    Products without an icon file get the exact product name set in Inter on the same card - never a letter placeholder."""
    key = ("tile", bid, px, bg_override)
    if key in _cache: return _cache[key]
    b = registry()[bid]; bg = bg_override or CARD; S = 3; P = px * S
    im = Image.new("RGBA", (P, P), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = int(P * .24)
    d.rounded_rectangle((0, 0, P - 1, P - 1), r, fill=bg + (255,), outline=(214, 216, 224, 255), width=max(2, P // 60))
    im = im.resize((px, px), Image.LANCZOS)
    if b.get("file"):
        g = int(px * .58); mask = svg_mask(os.path.join(DIR, b["file"]), g)
        if bid in GRADIENT:
            cs = [_hex(h) for h in GRADIENT[bid]]; glyph = Image.new("RGBA", (g, g)); gd = ImageDraw.Draw(glyph)
            for k in range(2 * g):   # diagonal gradient
                u = k / (2 * g - 1); seg = min(len(cs) - 2, int(u * (len(cs) - 1))); v = u * (len(cs) - 1) - seg
                c = tuple(int(cs[seg][j] + (cs[seg + 1][j] - cs[seg][j]) * v) for j in range(3)); gd.line([(k, 0), (0, k)], fill=c + (255,), width=2)
        else: glyph = Image.new("RGBA", (g, g), glyph_color(bid) + (255,))
        glyph.putalpha(mask); im.alpha_composite(glyph, ((px - g) // 2, (px - g) // 2))
    else:
        from PIL import ImageFont
        fp = os.path.join(HERE, "..", "assets", "fonts", "Inter.ttf"); name = b["name"]; d = ImageDraw.Draw(im); sz = int(px * .3)
        while True:
            f = ImageFont.truetype(fp, sz) if os.path.exists(fp) else ImageFont.load_default()
            try: f.set_variation_by_name("Bold")
            except Exception: pass
            if f.getlength(name) <= px * .84 or sz <= 8: break
            sz -= 1
        d.text((px / 2, px / 2), name, font=f, fill=(28, 30, 36, 255), anchor="mm")
    _cache[key] = im; return im
