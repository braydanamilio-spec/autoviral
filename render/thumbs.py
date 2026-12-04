#!/usr/bin/env python3
"""Designed thumbnails (long, 1280x720) and poster frames (short, 1080x1920) from the script JSON. PIL only.
  python3 render/thumbs.py OUTDIR SCRIPT.json [...] [--sheet]
render/long/<slug>.<lang>.json -> <slug>.<lang>.thumb.png (variant a; pass to yt_upload.py --thumb) + .thumb-b.png/.thumb-c.png
render/<slug>.<lang>.json      -> <slug>.<lang>.poster.png (+ -b)
Each image gets <name>.layout.json for scripts/qc_thumb.py. All words come from the script; logos only for brands the script names."""
import collections, json, os, sys, unicodedata
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from templates import logos as LG  # noqa: E402

BG = (10, 14, 26)
C = {"cyan": (34, 211, 238), "yellow": (250, 204, 21), "green": (74, 222, 128), "white": (240, 244, 250), "ink": (10, 14, 26)}   # render.py tokens
NFC = lambda s: unicodedata.normalize("NFC", str(s))


def font(px, weight="Black"):
    return ImageFont.truetype(os.path.join(HERE, "assets", "fonts", f"BeVietnamPro-{weight}.ttf"), px)


def background(w, h, accent):
    im = Image.new("RGB", (w, h), BG); g = Image.new("RGB", (w, h), (0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((int(w * .45), int(-h * .1), int(w * 1.25), int(h * .85)), fill=tuple(v // 4 for v in accent))
    im = ImageChops.add(im, g.filter(ImageFilter.GaussianBlur(min(w, h) // 7))); d = ImageDraw.Draw(im)
    for x in range(0, w, 60): d.line([(x, 0), (x, h)], fill=(17, 24, 43))
    for y in range(0, h, 60): d.line([(0, y), (w, y)], fill=(17, 24, 43))
    return im


class Canvas:
    def __init__(self, w, h, accent, safe):
        self.im = background(w, h, accent); self.d = ImageDraw.Draw(self.im); self.w, self.h = w, h
        self.safe = safe; self.items = []

    def text(self, s, x, y, maxw, px, color, role="main", slab=None, center=False, weight="Black"):
        """Draw one line shrunk to maxw; (x, y) = top-left of the ink (or centre x). Returns ink bottom."""
        s = NFC(s); f = font(px, weight); l, t, r, b = f.getbbox(s)
        if r - l > maxw: px = int(px * maxw / (r - l)); f = font(px, weight); l, t, r, b = f.getbbox(s)
        tw, th = r - l, b - t
        if center: x = x - tw / 2
        box = (int(x), int(y), int(x + tw), int(y + th))
        if slab:
            pad = max(12, px // 8)
            self.d.rounded_rectangle((box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad), pad, fill=slab)
        under = self.im.crop(box).resize((1, 1), Image.BOX).getpixel((0, 0))   # mean background behind the ink
        self.d.text((x - l, y - t), s, font=f, fill=color)
        self.items.append({"text": s, "role": role, "px": px, "box": list(box), "fg": list(color), "bg": list(under)})
        return box[3] + (max(12, px // 8) if slab else 0)

    def logos(self, ids, cx, cy, tile, gap=28):
        total = len(ids) * tile + (len(ids) - 1) * gap; x = int(cx - total / 2)
        for bid in ids:
            t = LG.tile(bid, tile); self.im.paste(t, (x, int(cy - tile / 2)), t)
            self.items.append({"logo": bid, "box": [x, int(cy - tile / 2), x + tile, int(cy + tile / 2)]}); x += tile + gap

    def save(self, path, meta):
        self.im.save(path, optimize=True)
        json.dump(dict(meta, size=[self.w, self.h], safe=list(self.safe), items=self.items), open(path[:-4] + ".layout.json", "w"), ensure_ascii=False)
        return path


def brands(S, n=3):
    """thumb.brands, else brands named in title/tag, else the most named in the script. Only brands with a real logo file."""
    def ok(ids):
        ids = [i for i in ids if LG.registry()[i].get("file")]
        return [i for i in ids if not (i == "anthropic" and "claude" in ids) and not (i == "openai" and "chatgpt" in ids)]
    th = S.get("thumb") or {}
    if "brands" in th: return ok(th["brands"])[:n]
    head = ok(LG.detect(" ".join([S.get("title", ""), th.get("tag", "")])))
    if head: return head[:n]
    cnt = collections.Counter()
    def walk(o):
        if isinstance(o, dict): [walk(v) for k, v in o.items() if k not in ("sources", "src", "disclosure") and not k.startswith("_")]
        elif isinstance(o, list): [walk(v) for v in o]
        elif isinstance(o, str): cnt.update(ok(LG.detect(o)))
    walk(S)
    return [b for b, _ in cnt.most_common(n)]


def long_thumb(S, path, variant="a"):
    th = S["thumb"]; W, H = 1280, 720; accent = {"a": C["cyan"], "b": C["yellow"], "c": C["green"]}[variant]
    cv = Canvas(W, H, accent, (40, 40, W - 40, H - 40)); ids = brands(S); badge = th.get("badge", "")
    if variant == "c":   # centred: logos on top, two big lines, nothing else competing
        cv.logos(ids, W / 2, 130, 140)
        y = cv.text(th["line1"], W / 2, 250, 1140, 142, C["white"], center=True)
        cv.text(th["line2"], W / 2, y + 56, 1080, 142, C["ink"], slab=C["yellow"], center=True)
    else:
        y = cv.text(th["line1"], 64, 150, 836, 160, C["white"])
        y = cv.text(th["line2"], 80, y + 66, 830, 150, C["ink"], slab=accent)
        if th.get("note"): cv.text(th["note"], 64, y + 40, 836, 46, C["white"], role="note", weight="Bold")
        elif th.get("tag"): cv.text(th["tag"], 64, y + 40, 836, 46, accent, role="note", weight="Bold")
        cx = 1085
        if variant == "a":   # one focal object: the badge in a ring, logos under it
            cv.d.ellipse((cx - 155, 125, cx + 155, 435), fill=(16, 24, 46), outline=accent, width=14)
            f = font(200); l, t, r, b = f.getbbox(badge or "?"); px = min(200, int(200 * 240 / max(1, r - l)))
            f = font(px); l, t, r, b = f.getbbox(badge)
            cv.text(badge, cx, 280 - (b - t) / 2, 250, px, C["white"], role="badge", center=True)
            if ids: cv.logos(ids, cx, 570, min(120, (310 - 20 * (len(ids) - 1)) // len(ids)), 20)
        else:   # b: the real logos are the focal object
            ids2 = ids[:2]
            if ids2:
                size = 300 if len(ids2) == 1 else 250
                for k, bid in enumerate(ids2):
                    cv.logos([bid], cx, H / 2 if len(ids2) == 1 else 210 + k * 300, size)
            else:
                cv.text(badge, cx, 260, 360, 240, accent, role="badge", center=True)
    cv.text(S.get("series", ""), 64, 56, 620, 38, C["yellow"], role="series") if variant != "c" else None
    return cv.save(path, {"kind": "thumb", "variant": variant, "words": [th["line1"], th["line2"]]})


def short_poster(S, path, variant="a"):
    hook = next((s for s in S["scenes"] if s.get("v") == "hook"), S["scenes"][0])
    lines = [ln for ln in hook.get("lines", []) if ln] or [S["title"]]
    W, H = 1080, 1920; accent = C["cyan"] if variant == "a" else C["yellow"]
    cv = Canvas(W, H, accent, (64, 260, W - 124, 1440)); ids = brands(S, 3)   # Shorts UI covers the bottom ~480 px and the right edge
    cx = (cv.safe[0] + cv.safe[2]) / 2; maxw = cv.safe[2] - cv.safe[0] - 60
    words = " ".join(lines).split()
    def wrap(limit):   # re-wrap the hook into short rows so the type stays huge
        rows = []
        for w in words:
            if rows and len(rows[-1] + " " + w) <= limit: rows[-1] += " " + w
            else: rows.append(w)
        return rows
    def size(rows):   # largest type where every row fits the width and the block fits 820 px
        widest = max(font(200).getlength(NFC(r)) for r in rows)
        return int(min(220, 200 * (maxw - 20) / widest, 820 / (len(rows) * 1.5)))
    rows = max((wrap(n) for n in range(7, 15)), key=size); px = size(rows)
    cv.text(S.get("series", ""), cx, 290, maxw, 46, C["yellow"], role="series", center=True)
    tile = 190; block = len(rows) * px * 1.5 + (tile + 60 if ids else 0)
    y = int(400 + max(0, (1000 - block) / 2))
    for k, row in enumerate(rows):
        hot = k >= len(rows) / 2
        y = cv.text(row, cx, y, maxw, px, C["ink"] if hot else C["white"], slab=accent if hot else None, center=True) + int(px * .38)
    if ids: cv.logos(ids, cx, min(1340, y + 50 + tile / 2), tile)
    return cv.save(path, {"kind": "poster", "variant": variant, "words": lines})


def posters(S, mp4):
    """Short renders: <mp4 base>.poster.png (+ -b) beside the video, for the Shorts custom thumbnail. Never fails a render."""
    try:
        base = os.path.splitext(mp4)[0]
        return [short_poster(S, base + (".poster.png" if v == "a" else f".poster-{v}.png"), v) for v in "ab"]
    except Exception as e:
        print(f"[poster] skipped: {e!r}"[:200]); return []


def render(src, outdir):
    S = json.load(open(src, encoding="utf-8")); stem = os.path.basename(src)[:-5]
    os.makedirs(outdir, exist_ok=True); p = lambda s: os.path.join(outdir, stem + s)
    if "chapters" in S:
        return [long_thumb(S, p(".thumb.png" if v == "a" else f".thumb-{v}.png"), v) for v in "abc"]
    return [short_poster(S, p(".poster.png" if v == "a" else f".poster-{v}.png"), v) for v in "ab"]


def sheet(paths, out):
    """Contact sheet; the small copy at right shows how it reads at phone-list size (168 px wide)."""
    rows = []
    for p in paths:
        im = Image.open(p); tall = im.height > im.width
        big = im.resize((270, 480) if tall else (480, 270), Image.LANCZOS); small = im.resize((94, 168) if tall else (168, 94), Image.LANCZOS)
        cell = Image.new("RGB", (680, big.height + 40), (60, 60, 66)); cell.paste(big, (10, 30)); cell.paste(small, (500, 30))
        ImageDraw.Draw(cell).text((10, 6), os.path.basename(p), font=font(16, "Bold"), fill=(255, 255, 255)); rows.append(cell)
    cols = 3; hs = [max(c.height for c in rows[i:i + cols]) for i in range(0, len(rows), cols)]
    S = Image.new("RGB", (680 * cols, sum(hs)), (60, 60, 66))
    for i, c in enumerate(rows): S.paste(c, ((i % cols) * 680, sum(hs[:i // cols])))
    S.save(out, quality=88); return out


def main():
    a = [x for x in sys.argv[1:] if x != "--sheet"]
    if len(a) < 2: sys.exit(__doc__)
    made = [p for src in a[1:] for p in render(src, a[0])]
    if "--sheet" in sys.argv: made.append(sheet(made, os.path.join(a[0], "sheet.jpg")))
    print("\n".join(made))


if __name__ == "__main__": main()
