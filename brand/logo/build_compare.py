#!/usr/bin/env python3
"""Compare 5 mark concepts side by side at 16/32/48/200 (dark + light) + lockup. -> ../v3/compare.png"""
import os
from PIL import Image, ImageDraw, ImageFont
import marks as M, build_logo as L
OUT = os.path.abspath(os.path.join(L.HERE, "..", "v3")); os.makedirs(OUT, exist_ok=True)
fnt = lambda s, b=True: ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", s, index=1 if b else 0)

def icon(concept, size, theme="dark", frac=0.70):
    """favicon-style icon: self-tiled concepts fill the square, others sit on a dark rounded tile"""
    if concept == "c2":
        el, _ = M.place("c2", 0, 0, size, theme); return M.raster(el, size, size, None, 6 if size < 64 else 3, theme)
    tile = [("rr", 0, 0, size, size, size*0.22, L.BG if theme == "dark" else "#ffffff")]
    h = size*frac; el, w = M.place(concept, 0, 0, h, theme)
    el = L.tf(el, (size - w)/2, (size - h)/2, 1)
    return M.raster(tile + el, size, size, None, 6 if size < 64 else 3, theme)

def lockup(concept, theme, H=64):
    el, w = M.place(concept, 0, 0, H, theme)
    cap = H*0.36; main, ai = (L.WHITE, M.GA) if theme == "dark" else (L.INK, M.GA_L)
    we, ww = L.glyph_text(L.WORD, w + H*0.28, H - cap - 1, cap, lambda i: ai if i < 2 else main)
    W = int(w + H*0.28 + ww + 4); return M.raster(el + we, W, H, None, 3, theme)

def main():
    cs = list(M.CONCEPTS); W = 2000; Hh = 130 + 300*len(cs)
    sh = Image.new("RGB", (W, Hh), (24, 28, 44)); d = ImageDraw.Draw(sh)
    d.text((30, 20), "Mark directions — 16 / 32 / 48 / 200 px on dark and light, + lockup", font=fnt(38), fill=(244, 247, 251))
    for r, c in enumerate(cs):
        y = 110 + r*300; d.text((30, y), "%s  %s" % (c.upper(), M.CONCEPTS[c][0]), font=fnt(28), fill=(244, 247, 251))
        x = 30
        for theme, bgc in (("dark", (32, 33, 36)), ("light", (241, 243, 244))):
            for sz in (16, 32, 48, 200):
                im = icon(c, sz, theme); pad = 10
                d.rectangle([x-pad, y+50-pad, x+sz+pad, y+50+sz+pad], fill=bgc); sh.paste(im, (x, y+50), im); x += sz + 2*pad + 12
            x += 30
        for theme, bgc in (("dark", (10, 14, 26)), ("light", (255, 255, 255))):
            im = lockup(c, theme); d.rectangle([x, y+50, x+im.width+40, y+50+im.height+40], fill=bgc); sh.paste(im, (x+20, y+70), im); x += 0
            y += 110
        y -= 220
    sh.save(os.path.join(OUT, "compare.png")); print("ok")
if __name__ == "__main__": main()
