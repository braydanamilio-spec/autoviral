#!/usr/bin/env python3
"""Finalist kits for the v3 mark directions (c2 = Stair tile, c3 = Stepped S).
Output: brand/v3/<concept>/{favicon,logo,channels/<lang>}. Run: python3 brand/logo/build_v3.py [c2 c3]"""
import os, sys, json, struct
from PIL import Image, ImageDraw, ImageFont
import marks as M, build_logo as L
from build_channels_v2 import NAMES, TAGS, CODES
ROOT = os.path.abspath(os.path.join(L.HERE, "..", "v3"))
fnt = lambda s, b=True: ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", int(s), index=1 if b else 0)
rgb = L.hexrgb

def mark_elems(c, size, frac, cx=None, cy=None, theme="dark", spark=None, cut_tile=False):
    h = size*frac; el, w = M.place(c, 0, 0, h, theme, spark)
    if cut_tile: el = el[1:]            # c2 without its tile
    return L.tf(el, (size if cx is None else cx*2)/2 - w/2, (size if cy is None else cy*2)/2 - h/2, 1)

def icon(c, size, frac, radius=0.0, theme="dark", ss=None):
    """square icon. c2: gradient tile fills canvas; others: ink tile + mark."""
    ss = ss or (6 if size < 64 else 3); R = size*radius
    if c in ("c2", "c6", "c7", "c8"):
        el, _ = M.place(c, 0, 0, size*frac, theme); parts = el[1:]
        h = size*frac; w = h
        base = [("rr", 0, 0, size, size, R if radius else size*0.0, "G")]
        if frac >= 0.999: base = [("rr", 0, 0, size, size, size*0.24 if radius else 0, "G")]
        # stair+spark scaled to ~64% of the tile
        inner = size*(0.64 if frac >= 0.999 else frac*0.64)
        e2 = M.place(c, 0, 0, inner/0.64, theme)[0][1:]      # stair + spark, tile-relative geometry
        sc = (inner/0.64)/100.0
        e2 = L.tf(e2, (size - inner/0.64)/2, (size - inner/0.64)/2, 1)
        return M.raster(base + e2, size, size, None, ss, theme)
    bg = L.BG if theme == "dark" else "#ffffff"
    return M.raster([("rr", 0, 0, size, size, R, bg)] + mark_elems(c, size, frac, theme=theme), size, size, None, ss, theme)

def write_ico(path, pngs):
    blobs = [open(p, "rb").read() for p in pngs]; sizes = [Image.open(p).size[0] for p in pngs]
    hdr = struct.pack("<HHH", 0, 1, len(blobs)); off = 6 + 16*len(blobs); ent = b""; body = b""
    for n, d in zip(sizes, blobs): ent += struct.pack("<BBBBHHII", n, n, 0, 0, 1, 32, len(d), off + len(body)); body += d
    open(path, "wb").write(hdr + ent + body)

def favicon_svg(c):
    el, _ = M.place(c, 0, 0, 64*(0.86 if c in ("c2", "c6", "c7", "c8") else 0.66), "dark")
    if c in ("c2", "c6", "c7", "c8"):
        el, _ = M.place(c, 0, 0, 64, "dark")
    else:
        el = [("rr", 0, 0, 64, 64, 14, L.BG)] + L.tf(el, (64 - M.place(c, 0, 0, 64*0.66)[1])/2, 64*0.17, 1)
    body = L.svg_elems(el).replace('fill="G"', 'fill="url(#g)"').replace('stroke="G"', 'stroke="url(#g)"').replace('fill="#ffffff"', 'class="w"').replace('fill="%s"' % L.BG, 'class="t"')
    css = ("<style>.g1{stop-color:%s}.g2{stop-color:%s}.t{fill:%s}.w{fill:#fff}@media (prefers-color-scheme:light){.g1{stop-color:%s}.g2{stop-color:%s}%s}</style>"
           % (M.GA, M.GB, L.BG, M.GA_L, M.GB_L, ".t{fill:#ffffff}.w{fill:%s}" % L.INK if c != "c2" else ""))
    bb = M._bbox([e for e in el if (e[0] in ("rr", "poly") and e[-1] == "G") or (e[0] == "line" and e[3] == "G")])
    defs = '<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s"><stop class="g1" offset="0"/><stop class="g2" offset="1"/></linearGradient></defs>' % (L.f(bb[0]), L.f(bb[3]), L.f(bb[2]), L.f(bb[1]))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><title>AI Step Guide</title>%s%s%s</svg>\n' % (css, defs, body)

def lockup(c, theme, mode="h", H=100.0):
    el, w = M.place(c, 0, 0, H, theme); cap = H*0.36
    main, ai = (L.WHITE, M.GA) if theme == "dark" else (L.INK, M.GA_L)
    if mode == "h":
        we, ww = L.glyph_text(L.WORD, w + H*0.28, H - cap - 1, cap, lambda i: ai if i < 2 else main); W = w + H*0.28 + ww + 2; Hh = H
        out = el + we
    else:
        cap = H*0.2; _, ww = L.glyph_text(L.WORD, 0, 0, cap, lambda i: main); W = max(ww, w)
        we, _ = L.glyph_text(L.WORD, (W - ww)/2, H + 22, cap, lambda i: ai if i < 2 else main); out = L.tf(el, (W - w)/2, 0, 1) + we; Hh = H + 22 + cap
    P = H*0.25; return L.tf(out, P, P, 1), W + 2*P, Hh + 2*P

def grid_bg(W, H, step, th):
    im = Image.new("RGBA", (W, H), rgb(L.BG if th == "dark" else "#f4f7fb") + (255,)); d = ImageDraw.Draw(im); gc = rgb("#0d1324" if th == "dark" else "#e8edf5")
    for x in range(0, W, step): d.line([(x, 0), (x, H)], fill=gc)
    for y in range(0, H, step): d.line([(0, y), (W, y)], fill=gc)
    return im

def kit(c, channels=True):
    base = os.path.join(ROOT, c); fav = os.path.join(base, "favicon"); lg = os.path.join(base, "logo")
    for p in (fav, lg): os.makedirs(p, exist_ok=True)
    # logos
    for th in ("dark", "light"):
        for m, nm in (("h", "horizontal"), ("s", "stacked")):
            el, W, H = lockup(c, th, m); bg = L.BG if th == "dark" else "#ffffff"
            open(os.path.join(lg, "logo-%s-%s.svg" % (nm, th)), "w").write(M.svg(el, round(W, 1), round(H, 1), bg, th))
            M.raster(L.tf(el, 0, 0, 1600/W), 1600, round(H*1600/W), bg, 2, th).save(os.path.join(lg, "logo-%s-%s.png" % (nm, th)))
        el, w = M.place(c, 0, 0, 100, th); open(os.path.join(lg, "mark-%s.svg" % th), "w").write(M.svg(L.tf(el, 10, 10, 1), w+20, 120, None, th))
    # favicon files
    open(os.path.join(fav, "favicon.svg"), "w").write(favicon_svg(c))
    pe = M.place(c, 0, 0, 14, "dark")[0]; 
    el, w = M.place(c, 0, 0, 14, "dark"); 
    mono = [e for e in el if not (c in ("c2", "c6", "c7", "c8") and e is el[0])]
    pin = []
    for e in mono:
        k = e[0]; e = list(e); e[-1] = "#000000"; pin.append(tuple(e))
    open(os.path.join(fav, "safari-pinned-tab.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><title>AI Step Guide</title>%s</svg>\n' % L.svg_elems(L.tf(pin, (16 - w)/2, 1, 1)))
    for n in (16, 32, 48):
        im = icon(c, n, 1.0 if c in ("c2", "c6", "c7", "c8") else 0.74, 0.22); im.save(os.path.join(fav, "favicon-%d.png" % n))
    write_ico(os.path.join(fav, "favicon.ico"), [os.path.join(fav, "favicon-%d.png" % n) for n in (16, 32, 48)])
    icon(c, 180, 1.0 if c in ("c2", "c6", "c7", "c8") else 0.66, 0).convert("RGB").save(os.path.join(fav, "apple-touch-icon.png"))
    icon(c, 192, 1.0 if c in ("c2", "c6", "c7", "c8") else 0.66, 0.2).save(os.path.join(fav, "android-chrome-192x192.png"))
    icon(c, 512, 1.0 if c in ("c2", "c6", "c7", "c8") else 0.66, 0.2).save(os.path.join(fav, "android-chrome-512x512.png"))
    icon(c, 512, 0.62 if c in ("c2", "c6", "c7", "c8") else 0.46, 0).convert("RGB").save(os.path.join(fav, "maskable-512x512.png"))
    icon(c, 150, 1.0 if c in ("c2", "c6", "c7", "c8") else 0.66, 0).convert("RGB").save(os.path.join(fav, "mstile-150x150.png"))
    icon(c, 310, 1.0 if c in ("c2", "c6", "c7", "c8") else 0.66, 0).convert("RGB").save(os.path.join(fav, "mstile-310x310.png"))
    open(os.path.join(fav, "site.webmanifest"), "w").write(json.dumps({"name": "AI Step Guide", "short_name": "AI Step", "description": "Learn AI tools one step at a time.", "start_url": "/", "display": "standalone", "background_color": L.BG, "theme_color": L.BG,
        "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, {"src": "/android-chrome-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}, {"src": "/maskable-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=2) + "\n")
    open(os.path.join(fav, "browserconfig.xml"), "w").write('<?xml version="1.0" encoding="utf-8"?>\n<browserconfig><msapplication><tile><square150x150logo src="/mstile-150x150.png"/><square310x310logo src="/mstile-310x310.png"/><TileColor>#0a0e1a</TileColor></tile></msapplication></browserconfig>\n')
    for nm, W, H in (("og-default.png", 1200, 630), ("twitter-card.png", 1200, 600)):
        im = grid_bg(W, H, 40, "dark"); el, lw, lh = lockup(c, "dark", "h"); s = 640/lw
        im.alpha_composite(M.raster(L.tf(el, 60, 140 if H == 630 else 130, s), W, H, None, 2, "dark")); d = ImageDraw.Draw(im)
        ty = (140 if H == 630 else 130) + lh*s + 50
        d.text((70, ty), "Learn AI tools, one step at a time.", font=fnt(46), fill=rgb(L.WHITE)); d.text((70, ty+68), "Tutorials  •  News  •  Tool guides", font=fnt(30, False), fill=rgb(L.MUTED)); d.text((70, H-70), "aistepguide.com", font=fnt(30), fill=rgb(M.GA))
        im.convert("RGB").save(os.path.join(fav, nm))
    # channels
    for lang in (NAMES if channels else []):
        cd = os.path.join(base, "channels", lang); os.makedirs(cd, exist_ok=True)
        for v, th in (("", "dark"), ("-alt", "light")):
            for S, nm in ((800, "yt-avatar-800"), (1080, "fb-avatar-1080")):
                im = Image.new("RGBA", (S, S), rgb(L.BG if th == "dark" else "#f4f7fb") + (255,))
                h = S*0.46; el, w = M.place(c, 0, 0, h, th); el = L.tf(el, (S - w)/2, S*0.2, 1)
                if c in ("c2", "c6", "c7", "c8") and True: pass
                im.alpha_composite(M.raster(el, S, S, None, 2 if S > 900 else 3, th))
                d = ImageDraw.Draw(im); t = CODES[lang]; f = fnt(S*0.095); tw = d.textlength(t, font=f); d.text(((S - tw)/2, S*0.74), t, font=f, fill=rgb(M.GA if th == "dark" else M.GA_L))
                im.convert("RGB").save(os.path.join(cd, nm + v + ".png"))
            for W, H, sw, sh, nm in ((2560, 1440, 1546, 423, "yt-banner-2560x1440"), (1640, 624, 1000, 400, "fb-cover-1640x624")):
                im = grid_bg(W, H, int(H/18), th); d = ImageDraw.Draw(im)
                name, tag = NAMES[lang], TAGS[lang]; mh = sh*0.62; el, mw = M.place(c, 0, 0, mh, th); gap = sh*0.16; nsz = sh*0.40
                while True:
                    fn = fnt(nsz); fg = fnt(nsz*0.36, False); tw = max(d.textlength(name, font=fn), d.textlength(tag, font=fg))
                    if mw + gap + tw <= sw*0.96: break
                    nsz *= 0.96
                x0 = (W - (mw + gap + tw))/2; cy = H/2
                layer = M.raster(L.tf(el, x0, cy - mh/2, 1), W, H, None, 2, th); im.alpha_composite(layer); d = ImageDraw.Draw(im)
                nb = fn.getbbox(name); gb = fg.getbbox(tag); blk = (nb[3]-nb[1]) + nsz*0.28 + (gb[3]-gb[1]); ty = cy - blk/2; tx = x0 + mw + gap
                nc = L.WHITE if th == "dark" else L.INK; tc = L.MUTED if th == "dark" else "#5b6788"
                d.text((tx, ty - nb[1]), name, font=fn, fill=rgb(nc)); d.text((tx, ty + (nb[3]-nb[1]) + nsz*0.28 - gb[1]), tag, font=fg, fill=rgb(tc))
                im.convert("RGB").save(os.path.join(cd, nm + v + ".png"))

if __name__ == "__main__":
    for c in (sys.argv[1:] or ["c2", "c3"]): kit(c)
    print("ok")
