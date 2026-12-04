#!/usr/bin/env python3
"""Designed thumbnails (long, 1280x720) and poster frames (short, 1080x1920) from the script JSON. PIL only.
  python3 render/thumbs.py OUTDIR SCRIPT.json [...] [--sheet]
render/long/<slug>.<lang>.json -> <slug>.<lang>.thumb.png (variant a; pass to yt_upload.py --thumb) + .thumb-b.png/.thumb-c.png
render/<slug>.<lang>.json      -> <slug>.<lang>.poster.png (+ -b)
Each image gets <name>.layout.json for scripts/qc_thumb.py. All words come from the script; logos only for brands the script names."""
import re
import collections, itertools, json, os, sys, unicodedata
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from templates import logos as LG  # noqa: E402
import thumb_art as ART  # noqa: E402

BG = (10, 14, 26)
C = {"cyan": (34, 211, 238), "yellow": (250, 204, 21), "green": (74, 222, 128), "white": (240, 244, 250), "ink": (10, 14, 26)}   # render.py tokens
NFC = lambda s: unicodedata.normalize("NFC", str(s))


def font(px, weight="Black"):
    import render as R
    if R.SCRIPT != "latin": return R.script_font(px)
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

    def label(self, s, x, y, maxw, px, color, center=False, right=False, slab_bg=None):
        """Small text that belongs to the illustration (role "label")."""
        s = NFC(s)
        if right: x = x - min(maxw, font(px, "Bold").getlength(s))
        return self.text(s, x, y, maxw, px, color, role="label", center=center, weight="Bold")

    def glyph(self, s, cx, cy, px, color):   # a letter drawn as picture, not as copy
        f = font(int(px)); l, t, r, b = f.getbbox(s)
        self.d.text((cx - (r - l) / 2 - l, cy - (b - t) / 2 - t), s, font=f, fill=color)

    def art(self, fn, box, lang, generic=False):
        box = [int(v) for v in box]
        self.items.append({"art": fn.__name__, "box": box})
        fn(self, box, lang, generic)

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


# words that stay on one line together, and words a line must not end on
KEEP = {("2000", "trang"), ("tài", "liệu"), ("tiếng", "việt"), ("mỗi", "bước"), ("vì", "sao"), ("cuộc", "chat"), ("đoạn", "đầu"), ("bao", "nhiêu"), ("ngữ", "cảnh"),
        ("giải", "thích"), ("mọi", "thứ"), ("trả", "tiền"), ("chỉ", "biết"), ("trang", "tài"), ("mấy", "trang"), ("rẻ", "hơn"), ("von", "vorn"),
        ("start", "of"), ("go", "back")}
NO_END = set("a an the to of for your our de da do o os as um uma le la les un une ton ta tes den die der das dem deine dein your cho của các một mỗi sao".split())


def phrase_rows(line, n):
    """Split one script line into n rows at the best places (sense first, then even length)."""
    words = []
    for w in line.split():
        if words and w in "?!:;»": words[-1] += " " + w   # French spacing: punctuation never starts a row
        else: words.append(w)
    n = min(n, len(words)); best = None
    def cost(cut):
        rows = [words[i:j] for i, j in zip((0,) + cut, cut + (len(words),))]
        c = max(len(" ".join(r)) for r in rows)
        for a, b in zip(rows, rows[1:]):
            x, y = a[-1].lower().strip('"\''), b[0].lower().strip('"\'?!,')
            c += 30 * ((x, y) in KEEP) + 20 * (x in NO_END)
        return c, rows
    for cut in itertools.combinations(range(1, len(words)), n - 1):
        got = cost(cut)
        if best is None or got[0] < best[0]: best = got
    return [" ".join(r) for r in best[1]]


LEAD = 1.34   # row advance as a multiple of the type size


def fit_rows(lines, maxw, maxh, cap):
    """Each script line becomes 1-3 rows; pick the split with the largest type. Returns [(row, line index)], px."""
    best = None
    for counts in itertools.product(range(1, 7 if len(lines) == 1 else 5), repeat=len(lines)):
        rows = [(r, k) for k, (line, n) in enumerate(zip(lines, counts)) for r in phrase_rows(line, n)]
        widest = max(font(200).getlength(NFC(r)) for r, _ in rows)
        px = int(min(cap, 200 * (maxw - 20) / widest, maxh / (len(rows) * LEAD)))
        score = px - 6 * len(rows)
        if best is None or score > best[0]: best = (score, rows, px)
    return best[1], best[2]


def headline(cv, lines, x, y, maxw, maxh, accent, cap=220, center=False):
    rows, px = fit_rows(lines, maxw, maxh, cap)
    y = int(y + max(0, (maxh - len(rows) * px * LEAD) / 2))
    for row, k in rows:
        hot = k == len(lines) - 1
        y = cv.text(row, x if center else x + (px // 8 if hot else 0), y, maxw - 20, px, C["ink"] if hot else C["white"], slab=accent if hot else None, center=center) + int(px * .22)
    return y


def slug_of(S, path, table):
    s = S.get("slug") or os.path.basename(path).split(".")[0]
    for k in sorted(table, key=len, reverse=True):
        if s.startswith(k) or os.path.basename(path).startswith(k): return k
    head = (S.get("title", "") + " " + json.dumps(S.get("thumb") or {}, ensure_ascii=False)).lower()
    for k, word in (("context-windows", "context"), ("context-windows", "ngữ cảnh"), ("caching", "cach"), ("rag", "rag"), ("tokens", "token"), ("agents", "agent")):
        if k in table and re.search(r"\brag\b" if word == "rag" else re.escape(word), head): return k   # "rag" is also inside ordinary words (French "ouvrage")
    return next(iter(table))


def lang_of(S, path):
    if S.get("lang"): return S["lang"]
    parts = os.path.basename(path).split(".")
    for p in parts[1:]:
        if p in ("vi", "en", "de", "fr", "pt-BR"): return p
    return "vi" if any(ch in S.get("title", "") for ch in "ơưđạảấầ") else "en"


def long_thumb(S, path, variant="a"):
    import render as R; R.set_lang(S.get("lang"))
    th = S["thumb"]; W, H = 1280, 720; accent = {"a": C["cyan"], "b": C["yellow"], "c": C["green"]}[variant]
    cv = Canvas(W, H, accent, (40, 40, W - 40, H - 40)); ids = brands(S, 2); lang = lang_of(S, path)
    art = ART.LONG[slug_of(S, path, ART.LONG)]["abc".index(variant)]
    lines = [th["line1"], th["line2"]]; series = S.get("series", "")
    if variant == "b":   # headline across the top, picture as a wide band below
        headline(cv, lines, 56, 44, 960 if ids else 1168, 340, accent, cap=150)
        for k, bid in enumerate(ids): cv.logos([bid], 1170, 110 + k * 140 + (70 if len(ids) == 1 else 0), 112)
        cv.art(art, (60, 420, 1220, 672), lang)
    else:                # a: words left, picture right; c: mirrored
        tx, art_box = (44, (822, 52, 1234, 668)) if variant == "a" else (482, (46, 52, 450, 668))
        note = th.get("note") or th.get("tag")
        cv.text(series, tx, 56, 660, 38, C["yellow"], role="series")
        headline(cv, lines, tx, 102, 754, 478, C["yellow"] if variant == "a" else accent)
        lw = len(ids) * 80 + (len(ids) - 1) * 16 if ids else 0
        if ids: cv.logos(ids, tx + lw / 2, 624, 80, 16)
        if note: cv.text(note, tx + (lw + 24 if ids else 0), 608, 754 - (lw + 24 if ids else 0), 40, accent, role="note", weight="Bold")
        cv.art(art, art_box, lang)
    return cv.save(path, {"kind": "thumb", "variant": variant, "words": lines})


def short_poster(S, path, variant="a"):
    hook = next((s for s in S["scenes"] if s.get("v") == "hook"), S["scenes"][0])
    lines = [ln for ln in (hook.get("lines") or hook.get("headline") or []) if ln] or [S["title"].split(" (")[0] if S["title"].endswith(")") else S["title"]]
    W, H = 1080, 1920; accent = C["cyan"] if variant == "a" else C["yellow"]
    cv = Canvas(W, H, accent, (64, 260, W - 124, 1440)); ids = brands(S, 3)   # Shorts UI covers the bottom ~480 px and the right edge
    cx = (cv.safe[0] + cv.safe[2]) / 2; maxw = cv.safe[2] - cv.safe[0] - 40
    art = ART.SHORT[slug_of(S, path, ART.SHORT)]["ab".index(variant)]
    cv.text(S.get("series", ""), cx, 272, maxw, 46, C["yellow"], role="series", center=True)
    bottom = 1325 if ids else 1430
    for art_h in (440, 390, 355):   # shrink the picture (never below the QC minimum) until the words are large enough
        text_h = bottom - 350 - art_h - 24
        if fit_rows(lines, maxw - 20, text_h, 200)[1] >= 104: break
    rows, px = fit_rows(lines, maxw - 20, text_h, 200)
    block = int(len(rows) * px * LEAD)
    art_h = max(art_h, min(640, bottom - 374 - block))   # short hooks: a bigger picture instead of an empty lower half
    text_h = bottom - 374 - art_h
    art_box, text_y = ((66, 350, 954, 350 + art_h), 374 + art_h) if variant == "a" else ((66, bottom - art_h, 954, bottom), 350)
    headline(cv, lines, cx, text_y, maxw - 20, text_h, accent, cap=200, center=True)
    cv.art(art, art_box, lang_of(S, path), generic=True)
    if ids: cv.logos(ids, cx, 1390, 96)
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
