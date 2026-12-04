#!/usr/bin/env python3
"""Banner/cover/avatar v2.1 with depth: mesh glow, giant gradient staircase, glass tool cards, vignette.
Usage: python3 brand/logo/build_final2.py compare   -> brand/final2/compare-vi.png (3 variants for vi)
       python3 brand/logo/build_final2.py all [v1|v2|v3] -> brand/final2/<lang>/*.png"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import marks as M, build_logo as L
from build_channels_v2 import NAMES, TAGS, CODES
ROOT = os.path.abspath(os.path.join(L.HERE, "..", "final2")); os.makedirs(ROOT, exist_ok=True)
fnt = lambda s, b=True: ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", max(8, int(s)), index=1 if b else 0)
rgb = L.hexrgb
ACC = {"pt-BR": "#22d3ee", "en": "#facc15", "de": "#4ade80", "fr": "#fb923c", "vi": "#c084fc"}

def glow(im, cx, cy, r, color, a):
    """soft radial glow (alpha a 0..1) composited onto RGBA im"""
    rad = Image.radial_gradient("L").resize((int(2*r), int(2*r)), Image.BICUBIC)
    m = rad.point(lambda v: int(max(0, 255 - min(255, v*1.45))**1.6/255**0.6 * a))   # 1 at centre -> 0 at edge
    lay = Image.new("RGBA", m.size, rgb(color) + (0,)); lay.putalpha(m)
    tmp = Image.new("RGBA", im.size, (0, 0, 0, 0)); tmp.paste(lay, (int(cx - r), int(cy - r)))
    im.alpha_composite(tmp)

def background(W, H, lang, accent):
    s = 0.5; w, h = int(W*s), int(H*s)
    im = Image.new("RGBA", (w, h), rgb("#070b16") + (255,))
    glow(im, w*0.10, h*1.0, h*1.05, "#00f3ff", 0.34)
    glow(im, w*0.95, h*0.0, h*1.15, "#6d7dff", 0.46)
    glow(im, w*0.62, h*0.55, h*0.75, accent, 0.11); glow(im, w*0.85, h*0.95, h*0.7, accent, 0.13)
    glow(im, w*0.30, h*0.35, h*0.6, "#12305a", 0.55)
    d = ImageDraw.Draw(im); step = int(H/18*s)
    for x in range(0, w, step): d.line([(x, 0), (x, h)], fill=(255, 255, 255, 9))
    for y in range(0, h, step): d.line([(0, y), (w, y)], fill=(255, 255, 255, 9))
    im = im.resize((W, H), Image.BICUBIC)
    vg = Image.radial_gradient("L").resize((W, H), Image.BICUBIC).point(lambda v: int(max(0, v - 160) * 1.0))   # darken edges
    dark = Image.new("RGBA", (W, H), (4, 6, 12, 255)); dark.putalpha(vg); im.alpha_composite(dark)
    return im

def stair_path(W, H, n=8, x0=-0.03, dx=0.135, y0=1.0, dy=0.125):
    pts = [(x0*W, y0*H)]
    x, y = x0*W, y0*H
    for i in range(n):
        y -= dy*H; pts.append((x, y)); x += dx*W; pts.append((x, y))
    return pts

def soft_rect_mask(W, H, box, inside, feather):
    m = Image.new("L", (W, H), 255); d = ImageDraw.Draw(m); d.rectangle(box, fill=int(255*inside))
    return m.filter(ImageFilter.GaussianBlur(feather))

def stair_layer(W, H, sw, sh, style, accent, inside_alpha):
    sk = 4 if H > 1000 else 3
    pts = stair_path(W, H, n=7, dx=0.13 if style == "v1" else 0.15, y0=0.99, dy=0.126 if style == "v1" else 0.135) if style != "v3" else stair_path(W, H, n=8, dx=0.135, dy=0.125)
    wd = H*(0.046 if style == "v1" else 0.04 if style == "v2" else 0.012)
    if style == "v3":
        # constellation: thin path + glowing nodes at the corners
        el = [("line", pts, wd, "G")]
    else:
        el = [("line", pts, wd, "G")]
    lay = M.raster(el, W, H, None, 1)    # gradient across the path bbox (cyan bottom-left -> violet top-right)
    a = lay.getchannel("A"); a = ImageChops.multiply(a, soft_rect_mask(W, H, ((W-sw)//2 - 30, (H-sh)//2 - 40, (W+sw)//2 + 30, (H+sh)//2 + 40), inside_alpha, H*0.04))
    lay.putalpha(a)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = lay.filter(ImageFilter.GaussianBlur(H*0.025)); ga = g.getchannel("A").point(lambda v: int(v*0.75)); g.putalpha(ga); out.alpha_composite(g)
    out.alpha_composite(lay)
    # nodes / sparks along the path
    d = ImageDraw.Draw(out)
    top = pts[-1]
    out2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    r = H*0.075; sp = M.star(top[0] + W*0.0, top[1] - H*0.02, r, 0.22)
    sl = M.raster([("poly", sp, "#ffffff")], W, H, None, 3); gl = sl.filter(ImageFilter.GaussianBlur(H*0.03)); out2.alpha_composite(gl); out2.alpha_composite(gl); out2.alpha_composite(sl)
    out.alpha_composite(out2)
    if style == "v3":
        random.seed(7); nl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(nl)
        corners = pts[::2]
        for i, (x, y) in enumerate(corners[1:], 1):
            rr = H*(0.018 + 0.004*(i % 3)); dd.ellipse([x-rr, y-rr, x+rr, y+rr], fill=rgb("#ffffff") + (230,))
        bl = nl.filter(ImageFilter.GaussianBlur(H*0.012)); out.alpha_composite(bl); out.alpha_composite(nl)
    return out

def card(w, h, kind, col, blur=0, alpha=1.0, rot=0):
    s = 2; W, H = int(w*s), int(h*s); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = int(min(W, H)*0.12); d.rounded_rectangle([0, 0, W-1, H-1], radius=R, fill=(255, 255, 255, 16), outline=(255, 255, 255, 60), width=max(2, int(W*0.006)))
    c = rgb(col) + (190,); wd = max(3, int(min(W, H)*0.045)); mx, my = W*0.12, H*0.2
    def ln(pts, color=c, w=wd): d.line(pts, fill=color, width=w, joint="curve"); [d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=color) for x, y in pts]
    if kind == "chat":
        d.rounded_rectangle([mx, my, W*0.78, H*0.62], radius=int(H*0.12), outline=c, width=wd)
        ln([(W*0.25, H*0.38), (W*0.55, H*0.38)]); ln([(W*0.25, H*0.5), (W*0.42, H*0.5)]); d.polygon([(W*0.3, H*0.62), (W*0.4, H*0.62), (W*0.3, H*0.78)], fill=c)
    elif kind == "code":
        ln([(W*0.34, H*0.3), (W*0.2, H*0.5), (W*0.34, H*0.7)]); ln([(W*0.66, H*0.3), (W*0.8, H*0.5), (W*0.66, H*0.7)]); ln([(W*0.56, H*0.25), (W*0.44, H*0.75)], rgb("#ffffff") + (200,))
    elif kind == "terminal":
        ln([(W*0.16, H*0.3), (W*0.28, H*0.42), (W*0.16, H*0.54)]); ln([(W*0.36, H*0.56), (W*0.52, H*0.56)], rgb("#ffffff") + (200,)); ln([(W*0.16, H*0.72), (W*0.72, H*0.72)], rgb("#ffffff") + (70,)); ln([(W*0.4, H*0.36), (W*0.84, H*0.36)], rgb("#ffffff") + (70,))
    elif kind == "chart":
        for i, hh in enumerate((0.25, 0.42, 0.62)):
            x = W*(0.2 + i*0.22); d.rounded_rectangle([x, H*(0.8 - hh), x + W*0.15, H*0.8], radius=int(W*0.03), fill=c if i == 2 else rgb(col) + (120,))
    elif kind == "check":
        for i in range(3):
            y = H*(0.28 + i*0.22); ln([(W*0.14, y), (W*0.18, y + H*0.05), (W*0.25, y - H*0.05)], c, wd); ln([(W*0.36, y), (W*(0.78 - i*0.1), y)], rgb("#ffffff") + (90,))
    elif kind == "token":
        for i, (x, y, ww) in enumerate(((0.12, 0.3, 0.34), (0.5, 0.3, 0.3), (0.12, 0.58, 0.26), (0.42, 0.58, 0.4))):
            d.rounded_rectangle([W*x, H*y, W*(x + ww), H*(y + 0.17)], radius=int(H*0.08), outline=c if i % 2 == 0 else rgb("#ffffff") + (110,), width=max(2, wd//2))
    im = im.resize((int(w), int(h)), Image.LANCZOS)
    if alpha < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v*alpha)))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return im

def put_cards(im, W, H, sw, accent, mode):
    k = H/1440.0; side = (W - sw)/2
    L_ = [("chat", 360, 220, 60, 170, -5, 0, 0.95), ("chart", 270, 180, 200, 640, 4, 0, 0.9), ("code", 320, 200, 40, 1010, -3, 3.5, 0.7), ("token", 230, 150, 250, 420, 6, 4, 0.55)]
    R_ = [("terminal", 380, 230, W - 440, 130, 4, 0, 0.95), ("check", 300, 200, W - 360, 600, -4, 0, 0.9), ("chat", 330, 200, W - 500, 990, 5, 3.5, 0.7), ("code", 220, 140, W - 560, 440, -6, 4, 0.55)]
    cols = ["#00f3ff", accent, "#6d7dff", "#ffffff"]
    cs = (L_ + R_) if mode == "both" else (L_[:2] + R_[:2])
    for i, (kind, w, h, x, y, rot, bl, a) in enumerate(cs):
        w, h = w*k, h*k
        # keep cards within side zones
        if x*1.0 < side - 0 or True:
            c = card(w, h, kind, cols[i % 3], blur=bl*k, alpha=a, rot=rot)
            xx = x*(k if x < W/2 else 1) if False else (x if x > W/2 else x*k*1.0)
            if x > W/2: xx = W - (W - x)*k
            im.alpha_composite(c, (int(xx), int(y*k))) if 0 <= int(xx) < W and 0 <= int(y*k) < H else None

def lockup(im, W, H, sw, sh, lang, accent, layout):
    d = ImageDraw.Draw(im); name, tag = NAMES[lang], TAGS[lang]
    mh = sh*(0.66 if sw/sh > 3 else 0.52); tile = M.place("c2", 0, 0, mh, "dark")[0]
    nsz = sh*(0.43 if sw/sh > 3 else 0.36); gap = sh*0.16
    avail = sw*0.96 - mh - gap if layout == "center" else sw*0.58 - mh - gap
    while True:
        fn = fnt(nsz); fg = fnt(nsz*0.36, False); tw = max(d.textlength(name, font=fn), d.textlength(tag, font=fg))
        if tw <= avail: break
        nsz *= 0.96
    total = mh + gap + tw; x0 = (W - total)/2 if layout == "center" else (W - sw)/2 + sw*0.02; cy = H/2
    # tile with accent glow + drop shadow
    tl = L.tf(tile, x0, cy - mh/2, 1)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); glow(g, x0 + mh/2, cy, mh*0.95, accent, 0.45); glow(g, x0 + mh/2, cy, mh*0.8, "#00f3ff", 0.35); im.alpha_composite(g)
    sh_ = M.raster([("rr", x0 + mh*0.02, cy - mh/2 + mh*0.05, mh, mh, mh*0.24, "#000000")], W, H, None, 1); sh_ = sh_.filter(ImageFilter.GaussianBlur(mh*0.06)); sh_.putalpha(sh_.getchannel("A").point(lambda v: int(v*0.55))); im.alpha_composite(sh_)
    tile_im = M.raster(tl, W, H, None, 2); im.alpha_composite(tile_im)
    # inner highlight on tile
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(hl); bx = (x0, cy - mh/2, x0 + mh, cy - mh/2 + mh*0.5)
    hd.rounded_rectangle(bx, radius=mh*0.24, fill=(255, 255, 255, 38)); mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).rounded_rectangle([x0, cy - mh/2, x0 + mh, cy + mh/2], radius=mh*0.24, fill=255)
    hl.putalpha(ImageChops.multiply(hl.getchannel("A"), mask)); im.alpha_composite(hl)
    ImageDraw.Draw(im).rounded_rectangle([x0, cy - mh/2, x0 + mh, cy + mh/2], radius=mh*0.24, outline=(255, 255, 255, 70), width=max(2, int(mh*0.012)))
    d = ImageDraw.Draw(im); tx = x0 + mh + gap
    nb = fn.getbbox(name); gb = fg.getbbox(tag); blk = (nb[3]-nb[1]) + nsz*0.3 + (gb[3]-gb[1]); ty = cy - blk/2
    d.text((tx, ty - nb[1]), name, font=fn, fill=rgb(L.WHITE)); d.text((tx, ty + (nb[3]-nb[1]) + nsz*0.3 - gb[1]), tag, font=fg, fill=rgb("#b6c2e0"))
    # accent bar under the tagline
    d.rounded_rectangle([tx, ty + blk + nsz*0.22, tx + nsz*1.1, ty + blk + nsz*0.22 + max(4, nsz*0.07)], radius=nsz*0.04, fill=rgb(accent))
    return tx, ty, blk, nsz

def steps_card(im, W, H, sw, sh, accent):
    """V2: three numbered step rows (rising lengths) on the right inside safe area"""
    cw, ch = sw*0.30, sh*0.80; x = (W + sw)/2 - cw - sw*0.02; y = H/2 - ch/2
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=ch*0.07, fill=(255, 255, 255, 18), outline=(255, 255, 255, 70), width=max(2, int(ch*0.008)))
    rh = ch*0.2; cols = ["#00f3ff", "#6d7dff", accent]
    for i in range(3):
        yy = y + ch*0.1 + i*ch*0.29; ww = cw*(0.55 + 0.17*i)
        d.ellipse([x + cw*0.08, yy, x + cw*0.08 + rh, yy + rh], fill=rgb(cols[i]) + (255,))
        d.text((x + cw*0.08 + rh*0.28, yy + rh*0.1), str(i + 1), font=fnt(rh*0.62), fill=rgb("#0a0e1a"))
        d.rounded_rectangle([x + cw*0.08 + rh*1.4, yy + rh*0.15, x + cw*0.08 + rh*1.4 + ww*0.6, yy + rh*0.4], radius=rh*0.12, fill=(255, 255, 255, 200))
        d.rounded_rectangle([x + cw*0.08 + rh*1.4, yy + rh*0.58, x + cw*0.08 + rh*1.4 + ww*0.42, yy + rh*0.76], radius=rh*0.1, fill=(255, 255, 255, 90))
    im.alpha_composite(lay)

def banner(lang, W, H, sw, sh, variant, mode="both"):
    accent = ACC[lang]; im = background(W, H, lang, accent)
    im.alpha_composite(stair_layer(W, H, sw, sh, variant, accent, 0.16 if variant != "v3" else 0.3))
    put_cards(im, W, H, sw, accent, "both" if variant != "v2" else "few")
    lockup(im, W, H, sw, sh, lang, accent, "center" if variant != "v2" else "left")
    if variant == "v2": steps_card(im, W, H, sw, sh, accent)
    return im

def avatar(lang, S):
    accent = ACC[lang]; im = Image.new("RGBA", (S, S), rgb("#070b16") + (255,))
    glow(im, S*0.2, S*0.95, S*0.8, "#00f3ff", 0.35); glow(im, S*0.9, S*0.05, S*0.85, "#6d7dff", 0.5); glow(im, S*0.5, S*0.55, S*0.55, accent, 0.22)
    mh = S*0.56; x = (S - mh)/2; y = S*0.13
    g = Image.new("RGBA", (S, S), (0, 0, 0, 0)); glow(g, S/2, y + mh/2, mh*0.95, "#00f3ff", 0.4); im.alpha_composite(g)
    sh_ = M.raster([("rr", x, y + mh*0.05, mh, mh, mh*0.24, "#000000")], S, S, None, 1).filter(ImageFilter.GaussianBlur(mh*0.06)); sh_.putalpha(sh_.getchannel("A").point(lambda v: int(v*0.6))); im.alpha_composite(sh_)
    tile = L.tf(M.place("c2", 0, 0, mh, "dark")[0], x, y, 1); im.alpha_composite(M.raster(tile, S, S, None, 3))
    hl = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(hl).rounded_rectangle([x, y, x + mh, y + mh*0.5], radius=mh*0.24, fill=(255, 255, 255, 40))
    mask = Image.new("L", (S, S), 0); ImageDraw.Draw(mask).rounded_rectangle([x, y, x + mh, y + mh], radius=mh*0.24, fill=255); hl.putalpha(ImageChops.multiply(hl.getchannel("A"), mask)); im.alpha_composite(hl)
    d = ImageDraw.Draw(im); d.rounded_rectangle([x, y, x + mh, y + mh], radius=mh*0.24, outline=(255, 255, 255, 80), width=max(2, int(S*0.004)))
    t = CODES[lang]; f = fnt(S*0.1); tw = d.textlength(t, font=f); px = S/2 - (tw + S*0.1)/2; py = S*0.78
    pl = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(pl).rounded_rectangle([px, py, px + tw + S*0.1, py + S*0.15], radius=S*0.075, outline=rgb(accent), width=max(3, int(S*0.007)), fill=rgb(accent) + (45,)); im.alpha_composite(pl); d = ImageDraw.Draw(im)
    d.text((px + S*0.05, py + S*0.015), t, font=f, fill=rgb(accent))
    return im


LANGNAME = {"pt-BR": "PORTUGUÊS · BR", "en": "ENGLISH", "de": "DEUTSCH", "fr": "FRANÇAIS", "vi": "TIẾNG VIỆT"}
TOPICS = {"pt-BR": ["Tokens", "Agentes", "RAG", "Prompts"], "en": ["Tokens", "Agents", "RAG", "Prompts"], "de": ["Tokens", "Agenten", "RAG", "Prompts"],
          "fr": ["Tokens", "Agents", "RAG", "Prompts"], "vi": ["Token", "Agent", "RAG", "Prompt"]}
MONO = {"pt-BR": "IA", "en": "AI", "de": "KI", "fr": "IA", "vi": "AI"}
TOOLS = ["Claude", "ChatGPT", "Gemini", "NotebookLM", "n8n"]

def pill(d, x, y, text, f, fg, border=None, fill=None, padx=None, pady=None):
    tb = f.getbbox(text); tw = tb[2] - tb[0]; th = f.size
    padx = padx if padx is not None else f.size*0.55; pady = pady if pady is not None else f.size*0.28
    w = tw + 2*padx; h = th + 2*pady
    d.rounded_rectangle([x, y, x + w, y + h], radius=h/2, fill=fill, outline=border, width=max(2, int(f.size*0.07)))
    d.text((x + padx - tb[0], y + pady - f.getbbox("A")[1] + f.size*0.0), text, font=f, fill=fg)
    return w, h

SUB = {}  # per-language boost of badge/tagline/chips, for long channel names
def lockup2(im, W, H, sw, sh, lang, accent, tile=None, texts=None):
    name, tag = (texts[0], texts[1]) if texts else (NAMES[lang], TAGS[lang]); LN = texts[2] if texts else LANGNAME[lang]; wide = sw/sh > 3
    mh = sh*(0.74 if wide else 0.56); gap = sh*0.14
    avail = sw*0.93 - mh*1.1 - gap*1.2; nsz = sh*(0.40 if wide else 0.30)
    d = ImageDraw.Draw(im)
    while True:
        k = SUB.get(lang, 1); fn = fnt(nsz); fp = fnt(nsz*0.22*k); fg = fnt(nsz*0.34*k, False); fc = fnt(nsz*0.22*k)
        chips = texts[3] if texts else TOPICS[lang]; cw = sum(fc.getbbox(c)[2] + fc.size*1.1 + fc.size*0.5 for c in chips)
        tw = max(d.textlength(name, font=fn), d.textlength(tag, font=fg), cw, d.textlength(LN, font=fp) + fp.size*1.1)
        g = nsz*0.17; hp = fp.size*1.56; hc = fc.size*1.56
        nb = fn.getbbox(name); nh = nb[3] - nb[1]; gb = fg.getbbox(tag); gh = gb[3] - gb[1]
        blk = hp + g + nh + g + gh + g*1.2 + hc
        if tw <= avail and blk <= sh*0.86: break
        nsz *= 0.97
    mh = min(sh*0.8, blk*1.1); gap = mh*0.2
    total = mh + gap + tw; x0 = (W - total)/2; cy = H/2
    tl = L.tf(M.place("c2", 0, 0, mh, "dark")[0], x0, cy - mh/2, 1)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); glow(gl, x0 + mh/2, cy, mh*0.95, accent, 0.45); glow(gl, x0 + mh/2, cy, mh*0.8, "#00f3ff", 0.35); im.alpha_composite(gl)
    sh_ = M.raster([("rr", x0 + mh*0.02, cy - mh/2 + mh*0.05, mh, mh, mh*0.24, "#000000")], W, H, None, 1).filter(ImageFilter.GaussianBlur(mh*0.06)); sh_.putalpha(sh_.getchannel("A").point(lambda v: int(v*0.55))); im.alpha_composite(sh_)
    if tile is not None:
        ti, r = tile; sz = int(mh*(1 + 2*r)); im.alpha_composite(ti.resize((sz, sz), Image.LANCZOS), (int(x0 - mh*r), int(cy - mh/2 - mh*r)))
    else:
        im.alpha_composite(M.raster(tl, W, H, None, 2))
        hl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(hl).rounded_rectangle([x0, cy - mh/2, x0 + mh, cy - mh/2 + mh*0.5], radius=mh*0.24, fill=(255, 255, 255, 38))
        mk = Image.new("L", (W, H), 0); ImageDraw.Draw(mk).rounded_rectangle([x0, cy - mh/2, x0 + mh, cy + mh/2], radius=mh*0.24, fill=255); hl.putalpha(ImageChops.multiply(hl.getchannel("A"), mk)); im.alpha_composite(hl)
        ImageDraw.Draw(im).rounded_rectangle([x0, cy - mh/2, x0 + mh, cy + mh/2], radius=mh*0.24, outline=(255, 255, 255, 70), width=max(2, int(mh*0.012)))
    d = ImageDraw.Draw(im)
    tx = x0 + mh + gap; ty = cy - blk/2
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    pw, ph = pill(dl, tx, ty, LN, fp, "#0a0e1a", fill=rgb(accent)); y = ty + hp + g
    d.text((tx, y - nb[1]), name, font=fn, fill=rgb(L.WHITE)); y += nh + g
    d.text((tx, y - gb[1]), tag, font=fg, fill=rgb("#c4cfe8")); y += gh + g*1.2
    x = tx
    for c in chips:
        w, h = pill(dl, x, y, c, fc, "#dfe7f7", border=(255, 255, 255, 140), fill=(255, 255, 255, 26)); x += w + fc.size*0.5
    im.alpha_composite(lay); return nsz

def tools_row(im, W, H, y, accent):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = fnt(H*0.022); x = 0; items = []
    wtot = sum(f.getbbox(t)[2] + f.size*1.6 + f.size*0.6 for t in TOOLS) - f.size*0.6; x = (W - wtot)/2
    for t in TOOLS:
        w, h = pill(d, x, y, t, f, (255, 255, 255, 120), border=(255, 255, 255, 50), fill=(255, 255, 255, 10)); x += w + f.size*0.6
    im.alpha_composite(lay)

def banner2(lang, W, H, sw, sh, extra=True):
    accent = ACC[lang]; im = background(W, H, lang, accent)
    im.alpha_composite(stair_layer(W, H, sw, sh, "v1", accent, 0.14))
    put_cards(im, W, H, sw, accent, "both")
    if extra and H > 1000:
        tools_row(im, W, H, H*0.86, accent); tools_row(im, W, H, H*0.09, accent)
    lockup2(im, W, H, sw, sh, lang, accent)
    return im

def disc_bg(S, accent):
    im = Image.new("RGBA", (S, S), rgb("#070b16") + (255,))
    glow(im, S*0.2, S*0.95, S*0.8, "#00f3ff", 0.35); glow(im, S*0.9, S*0.05, S*0.85, "#6d7dff", 0.5); glow(im, S*0.5, S*0.55, S*0.55, accent, 0.22)
    return im

def chip_badge(im, S, lang, accent, y, size=0.1, wide=True, tc="#0a0e1a"):
    d = ImageDraw.Draw(im); t = CODES[lang]; f = fnt(S*size); tw = d.textlength(t, font=f); px = S/2 - (tw + S*0.1)/2
    pl = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(pl).rounded_rectangle([px, y, px + tw + S*0.1, y + S*(size*1.5)], radius=S*size*0.75, fill=rgb(accent) + (255,)); im.alpha_composite(pl)
    ImageDraw.Draw(im).text((px + S*0.05, y + S*size*0.2), t, font=f, fill=rgb(tc))

def avatar_a(lang, S):
    """monogram on gradient tile + stair underline + solid language badge"""
    accent = ACC[lang]; im = disc_bg(S, accent); mh = S*0.62; x = (S - mh)/2; y = S*0.1
    g = Image.new("RGBA", (S, S), (0, 0, 0, 0)); glow(g, S/2, y + mh/2, mh*0.95, "#00f3ff", 0.4); im.alpha_composite(g)
    sh_ = M.raster([("rr", x, y + mh*0.05, mh, mh, mh*0.24, "#000000")], S, S, None, 1).filter(ImageFilter.GaussianBlur(mh*0.06)); sh_.putalpha(sh_.getchannel("A").point(lambda v: int(v*0.6))); im.alpha_composite(sh_)
    el = [("rr", x, y, mh, mh, mh*0.24, "G"), ("line", [(x + mh*0.2, y + mh*0.86), (x + mh*0.2, y + mh*0.78), (x + mh*0.38, y + mh*0.78), (x + mh*0.38, y + mh*0.7), (x + mh*0.56, y + mh*0.7), (x + mh*0.56, y + mh*0.62), (x + mh*0.8, y + mh*0.62)], mh*0.05, "#ffffff"), ("poly", M.star(x + mh*0.78, y + mh*0.2, mh*0.1), "#ffffff")]
    im.alpha_composite(M.raster(el, S, S, None, 3))
    d = ImageDraw.Draw(im); f = fnt(mh*0.46); t = MONO[lang]; tw = d.textlength(t, font=f); bb = f.getbbox(t)
    d.text((x + (mh - tw)/2 - bb[0] - mh*0.02, y + mh*0.1 - bb[1]), t, font=f, fill=rgb("#ffffff"))
    hl = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(hl).rounded_rectangle([x, y, x + mh, y + mh*0.5], radius=mh*0.24, fill=(255, 255, 255, 30))
    mk = Image.new("L", (S, S), 0); ImageDraw.Draw(mk).rounded_rectangle([x, y, x + mh, y + mh], radius=mh*0.24, fill=255); hl.putalpha(ImageChops.multiply(hl.getchannel("A"), mk)); im.alpha_composite(hl)
    chip_badge(im, S, lang, accent, S*0.78, 0.095)
    return im

def avatar_b(lang, S):
    """mark tile + short channel name (2 lines) + badge"""
    accent = ACC[lang]; im = disc_bg(S, accent); mh = S*0.38; x = (S - mh)/2; y = S*0.12
    g = Image.new("RGBA", (S, S), (0, 0, 0, 0)); glow(g, S/2, y + mh/2, mh*0.95, "#00f3ff", 0.4); im.alpha_composite(g)
    im.alpha_composite(M.raster(L.tf(M.place("c2", 0, 0, mh, "dark")[0], x, y, 1), S, S, None, 3))
    d = ImageDraw.Draw(im); words = NAMES[lang].split(" "); half = (len(words) + 1)//2; lines = [" ".join(words[:half]), " ".join(words[half:])]
    f = fnt(S*0.098)
    while max(d.textlength(t, font=f) for t in lines) > S*0.62: f = fnt(f.size*0.95)
    yy = S*0.54
    for t in lines:
        tw = d.textlength(t, font=f); d.text(((S - tw)/2, yy), t, font=f, fill=rgb("#ffffff")); yy += f.size*1.12
    chip_badge(im, S, lang, accent, S*0.79, 0.085)
    return im

def avatar_c(lang, S):
    """full gradient disc with monogram + stair + badge"""
    accent = ACC[lang]; im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bg = M.raster([("rr", 0, 0, S, S, 0, "G")], S, S, None, 1); im.alpha_composite(bg)
    d = ImageDraw.Draw(im); f = fnt(S*0.40); t = MONO[lang]; tw = d.textlength(t, font=f); bb = f.getbbox(t)
    d.text(((S - tw)/2 - bb[0], S*0.20 - bb[1]), t, font=f, fill=rgb("#ffffff"))
    st = [(S*0.24, S*0.66), (S*0.24, S*0.60), (S*0.40, S*0.60), (S*0.40, S*0.53), (S*0.56, S*0.53), (S*0.56, S*0.46), (S*0.76, S*0.46)]
    im.alpha_composite(M.raster([("line", [(x, y + S*0.05) for x, y in st], S*0.03, "#0a0e1a")], S, S, None, 2))
    chip_badge(im, S, lang, "#0a0e1a", S*0.76, 0.095, tc="#ffffff")
    ImageDraw.Draw(im).text((0, 0), "", fill=0)
    return im

def save(im, lang, nm):
    p = os.path.join(ROOT, lang); os.makedirs(p, exist_ok=True); im.convert("RGB").save(os.path.join(p, nm + ".png"), optimize=True)

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "compare"
    if mode == "compare":
        sheet = Image.new("RGB", (1920, 3*560 + 60), (24, 28, 44)); d = ImageDraw.Draw(sheet)
        for i, v in enumerate(("v1", "v2", "v3")):
            b = banner("vi", 2560, 1440, 1546, 423, v); b.convert("RGB").save(os.path.join(ROOT, "vi-%s-banner.png" % v))
            sheet.paste(b.convert("RGB").resize((960, 540), Image.LANCZOS), (0, 20 + i*560)); d.text((980, 40 + i*560), "variant " + v, font=fnt(36), fill=(244, 247, 251))
            # mobile 'safe' strip + 1/3 scale view
            c = b.convert("RGB").crop((507, 508, 2053, 931)).resize((773, 211), Image.LANCZOS); sheet.paste(c, (980, 100 + i*560))
            sm = b.convert("RGB").resize(int(2560/6.5) and (394, 222), Image.LANCZOS); sheet.paste(sm, (980, 330 + i*560))
        sheet.save(os.path.join(ROOT, "compare-vi.png")); print("compare ok"); return
    if mode == "cmp2":
        sh = Image.new("RGB", (1920, 1300), (24, 28, 44)); d = ImageDraw.Draw(sh); x = 20
        for k, fn_ in (("A monogram tile", avatar_a), ("B tile+name", avatar_b), ("C gradient disc", avatar_c)):
            a = fn_("vi", 800).convert("RGBA"); m = Image.new("L", (800, 800), 0); ImageDraw.Draw(m).ellipse([0, 0, 799, 799], fill=255)
            bgc = Image.new("RGBA", (800, 800), (24, 28, 44, 255)); bgc.paste(a, (0, 0), m)
            sh.paste(bgc.resize((300, 300), Image.LANCZOS).convert("RGB"), (x, 50)); d.text((x, 10), k, font=fnt(28), fill=(244, 247, 251))
            for j, sz in enumerate((96, 48)): sh.paste(bgc.resize((sz, sz), Image.LANCZOS).convert("RGB"), (x + 20 + j*120, 370 + (96 - sz)//2))
            x += 640
        for i, l in enumerate(("vi", "de")): sh.paste(banner2(l, 2560, 1440, 1546, 423).convert("RGB").resize((960, 540), Image.LANCZOS), (i*960, 500))
        sh.paste(banner2("en", 2560, 1440, 1546, 423).convert("RGB").crop((507, 508, 2053, 931)).resize((960, 263)), (0, 1060)); sh.paste(banner2("fr", 1640, 624, 1000, 400).convert("RGB").resize((960, 365)), (960, 940))
        sh.save(os.path.join(ROOT, "compare-identity.png")); print("cmp2 ok"); return
    if mode == "final":
        av = {"a": avatar_a, "b": avatar_b, "c": avatar_c}[sys.argv[2]]
        for lang in NAMES:
            save(av(lang, 800), lang, "yt-avatar-800"); save(av(lang, 1080), lang, "fb-avatar-1080")
            save(banner2(lang, 2560, 1440, 1546, 423), lang, "yt-banner-2560x1440"); save(banner2(lang, 1640, 624, 1000, 400), lang, "fb-cover-1640x624")
        print("final ok"); return
    v = sys.argv[2] if len(sys.argv) > 2 else "v1"
    for lang in NAMES:
        save(avatar(lang, 800), lang, "yt-avatar-800"); save(avatar(lang, 1080), lang, "fb-avatar-1080")
        save(banner(lang, 2560, 1440, 1546, 423, v), lang, "yt-banner-2560x1440")
        save(banner(lang, 1640, 624, 1000, 400, v), lang, "fb-cover-1640x624")
    print("all ok")
if __name__ == "__main__": main()
