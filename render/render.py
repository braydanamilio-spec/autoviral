#!/usr/bin/env python3
"""Local renderer: scene JSON -> 720x1280 30fps MP4 (PIL frames + macOS `say` voice + ffmpeg).
Usage: python3 render.py tokens.en.json out.mp4 [--eleven]
       python3 render.py --check a.json b.json ...   (collision check, no video)
       python3 render.py --still a.json outdir 0,3,9  (PNG stills only)
     (--eleven uses ElevenLabs mp3 in ../out/audio if present)
"""
import hashlib, json, math, os, re, shutil, subprocess, sys, tempfile, time
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, features
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import langs

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templates import themes as TH

W, H, FPS = 720, 1280, 30
OUT_W, OUT_H = 1080, 1920                       # delivered size of a 9:16 render
LOUDNORM = "loudnorm=I=-16:TP=-1.5:LRA=11"      # final mix (voice + music) at -16 LUFS / -1.5 dBTP, same target as the long videos
BG = (10, 14, 26)
C = {"cyan": (34, 211, 238), "yellow": (250, 204, 21), "green": (74, 222, 128),
     "red": (248, 80, 80), "orange": (251, 146, 60), "white": (230, 237, 247), "dim": (90, 105, 135)}
PANEL, LINEC, OFFC, SUBBG, SUBTXT, SUBLINE = (12, 20, 38), (26, 38, 64), (20, 30, 52), (6, 9, 18), (230, 237, 247), (22, 32, 56)
THEME = dict(TH.THEMES["neon"]); THEME_NAME = "neon"; FACE = "sans"; MOTION = "smooth"; FORMAT = "9:16"
_fc = {}
# (path, collection index for bold or None) — macOS first, Linux CI fallbacks (fonts-dejavu / fonts-liberation)
_SUP = "/System/Library/Fonts/Supplemental/"
FACES = {
    "sans":  [("/System/Library/Fonts/HelveticaNeue.ttc", 1), ("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", None), ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", None)],
    "serif": [(_SUP + "Georgia Bold.ttf", None), ("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", None), ("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", None)],
    "round": [(_SUP + "Arial Rounded Bold.ttf", None), ("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", None), ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", None)],
    "mono":  [("/System/Library/Fonts/Menlo.ttc", 1), ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", None)],
}
SCRIPT = "latin"   # "deva" (hi) / "jpan" (ja) switch every face to a font that has the glyphs (+ Latin)
_NOTO, _FREE = "/usr/share/fonts/opentype/noto/", "/usr/share/fonts/truetype/freefont/"
SCRIPT_FONTS = {"deva": [(_FREE + "FreeSansBold.ttf", None), ("/System/Library/Fonts/Kohinoor.ttc", 0)],
                "jpan": [(_NOTO + "NotoSansCJK-Bold.ttc", 0), ("/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc", 0)]}
def set_lang(lang):
    global SCRIPT, VI_MODE
    SCRIPT = langs.script(lang); VI_MODE = lang != "en"
def script_font(size):
    """Font of the current non-Latin script. Fails loudly: a missing font would render empty boxes."""
    k = (int(size), True, SCRIPT)
    if k not in _fc:
        for path, idx in SCRIPT_FONTS[SCRIPT]:
            if os.path.exists(path): _fc[k] = ImageFont.truetype(path, int(size), index=idx or 0); break
        else: raise SystemExit("no %s font: apt install fonts-freefont-ttf (hi) / fonts-noto-cjk (ja)" % SCRIPT)
        if SCRIPT == "deva" and not features.check("raqm") and os.environ.get("CI"): raise SystemExit("Hindi needs complex shaping: apt install libraqm0 libfribidi0")
    return _fc[k]
VI_MODE = False   # Vietnamese: Menlo/DejaVu-mono lack many tone-mark glyphs -> labels use the sans face, code windows use bundled IBM Plex Mono (OFL, full Vietnamese)
def font(size, bold=True, mono=False):
    if SCRIPT != "latin": return script_font(size)
    face = "mono" if (mono and not VI_MODE) else FACE
    k = (int(size), bold, face)
    if k not in _fc:
        for path, idx in FACES[face]:
            lin = os.environ.get("AUTOVIRAL_LINUX_FONTS")   # emulate the GitHub runner: only Linux font paths, rooted at this dir (see docs: --check on Linux fonts)
            if lin:
                if path.startswith("/System/"): continue
                path = path.replace("/usr/share/fonts/truetype", lin)
            if os.path.exists(path):
                _fc[k] = ImageFont.truetype(path, int(size), index=(idx if (idx is not None and bold) else 0)); break
        else: _fc[k] = ImageFont.load_default()
    return _fc[k]
def code_font(size):
    if SCRIPT != "latin": return script_font(size)
    if VI_MODE:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fonts", "IBMPlexMono-Bold.ttf"); k = (int(size), True, "vicode")
        if k not in _fc: _fc[k] = ImageFont.truetype(p, int(size)) if os.path.exists(p) else font(size, True)
        return _fc[k]
    return font(size, True, True)

# ---- motion presets: all easing goes through ease(); overshoot values are clamped by mix()
def _back(x, k=1.9): return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def ease(t):
    t = max(0.0, min(1.0, t))
    if MOTION == "pop": return _back(t)
    if MOTION == "snap": return 1 - (1 - t) ** 5
    if MOTION == "spring": return 1 - math.exp(-6 * t) * math.cos(9 * t)
    return 1 - (1 - t) ** 3
def mix(c, a):
    a = max(0.0, min(1.0, a)); return tuple(int(BG[i] + (c[i] - BG[i]) * a) for i in range(3))

def make_bg():
    im = Image.new("RGB", (W, H), BG)
    h1, h2 = THEME["haze"]
    glow = Image.new("RGB", (W, H), (0, 0, 0)); g = ImageDraw.Draw(glow)
    g.ellipse((-W * .15, H * .12, W * 1.15, H * .70), fill=h1); g.ellipse((W * .25, H * .55, W * 1.4, H * .95), fill=h2)
    glow = glow.filter(ImageFilter.GaussianBlur(120 if W < H else 150))
    im = ImageChops.add(im, glow)
    if THEME.get("light"):   # light themes: gentle blend toward haze colours instead of additive glow
        im = Image.blend(Image.new("RGB", (W, H), BG), glow, .5)
    global HAZEIM
    HAZEIM = im.copy(); draw_pattern(ImageDraw.Draw(im), 0.0)
    return im

HAZEIM = None
def draw_pattern(d, T):
    """Background pattern, drifting slowly with absolute time T (seconds) so the frame is never perfectly still. Absolute line indices keep it flicker-free."""
    gc = LINEC; pat = THEME["pattern"]; G = 40
    if pat in ("grid", "blueprint"):
        sx, sy = T * 7.0, T * 5.0
        for k in range(int(sx // G) - 1, int(sx // G) + W // G + 2):
            x = k * G - sx; d.line([(x, 0), (x, H)], fill=gc, width=2 if (pat == "blueprint" and k % 5 == 0) else 1)
        for k in range(int(sy // G) - 1, int(sy // G) + H // G + 2):
            y = k * G - sy; d.line([(0, y), (W, y)], fill=gc, width=2 if (pat == "blueprint" and k % 5 == 0) else 1)
    elif pat == "scan":
        s = T * 12.0
        for k in range(int(s // 4) - 1, int(s // 4) + H // 4 + 2): d.line([(0, k * 4 - s), (W, k * 4 - s)], fill=gc)
    elif pat == "ruled":
        s = T * 4.0
        for k in range(int(s // 44) - 3, int(s // 44) + H // 44 + 2): y = 120 + k * 44 - s; d.line([(0, y), (W, y)], fill=gc)
        d.line([(86, 0), (86, H)], fill=(230, 150, 150), width=2)
    elif pat == "dots":
        s = T * 5.0
        for kx in range(-1, W // 36 + 2):
            for ky in range(int(s // 36) - 1, int(s // 36) + H // 36 + 2): x, y = 20 + kx * 36, 20 + ky * 36 - s; d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=gc)
    elif pat == "diag":
        s = T * 8.0
        for k in range(-H // 56 - 2, W // 56 + 2): x = k * 56 + s % 56; d.line([(x, 0), (x + H, H)], fill=gc)
    elif pat == "pixel":
        s = T * 8.0
        for kx in range(-1, W // 32 + 2):
            for ky in range(int(s // 32) - 1, int(s // 32) + H // 32 + 2):
                if (kx + ky) % 2 == 0: x, y = kx * 32, ky * 32 - s; d.rectangle((x, y, x + 31, y + 31), fill=gc)

BGIM = make_bg()

def set_theme(name):
    """Switch theme in place (C is mutated, never rebound, so other modules keep working)."""
    global THEME, THEME_NAME, BG, FACE, PANEL, LINEC, OFFC, SUBBG, SUBTXT, SUBLINE, BGIM
    THEME = dict(TH.THEMES[name]); THEME_NAME = name; BG = THEME["bg"]; FACE = THEME["face"]
    for k in ("cyan", "yellow", "green", "red", "orange", "white", "dim"): C[k] = THEME[k]
    luma = lambda c: .299 * c[0] + .587 * c[1] + .114 * c[2]
    if luma(BG) < 80:   # dark themes: accent colours carry text (labels, %, big words); below luma ~150 they read as dim decoration (QC counts ink >= 140)
        for k in ("cyan", "yellow", "green", "red", "orange"):
            c = C[k]; m = 0.0
            while luma(c) < 150 and m < .6: m += .05; c = tuple(int(v + (255 - v) * m) for v in THEME[k])
            C[k] = c
    up = lambda c, n: tuple(min(255, v + n) for v in c)
    PANEL = THEME.get("panel", up(BG, 10)); LINEC = THEME.get("line", up(BG, 10)); OFFC = THEME.get("off", up(BG, 22))
    SUBBG = THEME.get("subbg", tuple(int(v * .55) for v in BG)); SUBTXT = THEME.get("subtxt", C["white"]); SUBLINE = THEME.get("subline", up(BG, 14))
    BGIM = make_bg()

def set_motion(name):
    global MOTION; MOTION = name

# ---------- layout grid: zones + safe margins ----------
MX = 40                                   # side safe margin
Z_HUD = (0, 0, W, 150)                    # series, progress, step title
Z_CONTENT = (MX, 170, W - MX, 1000)       # all illustrations live here
Z_SUB = (MX, 1030, W - MX, 1210)          # reserved subtitle zone (nothing else may enter)
ZONES = {"hud": Z_HUD, "content": Z_CONTENT, "sub": Z_SUB}
def LAND(): return W > H

def set_format(fmt):
    """'9:16' (720x1280, Shorts/Reels) or '16:9' (1280x720, longform). Zones are recomputed; content scenes use Z_CONTENT."""
    global W, H, MX, Z_HUD, Z_CONTENT, Z_SUB, ZONES, FORMAT, BGIM
    FORMAT = fmt
    if fmt == "16:9": W, H, MX = 1280, 720, 60; Z_HUD = (0, 0, W, 92); Z_CONTENT = (MX, 108, W - MX, 596); Z_SUB = (MX, 612, W - MX, 702)
    else: W, H, MX = 720, 1280, 40; Z_HUD = (0, 0, W, 150); Z_CONTENT = (MX, 170, W - MX, 1000); Z_SUB = (MX, 1030, W - MX, 1210)
    ZL.update(content=Z_CONTENT, sub=Z_SUB)
    ZK.update(content=Z_CONTENT, sub=Z_SUB)   # karaoke uses the standard caption band (QC: subtitles 1545-1815 of 1920, OCR-checked there); the old raised band (790-952) sat inside the content zone, so QC read the big caption words as card edges and the scene as lopsided
    ZONES = {"hud": Z_HUD, "content": Z_CONTENT, "sub": Z_SUB}; _OFFS.clear(); BGIM = make_bg()

ZL, ZK = {}, {}
KARA = False   # the scene being painted uses word-timed karaoke captions
def use_zones(karaoke):
    """Switch content/subtitle zones for the scene about to be painted (karaoke captions sit higher; legacy scene types keep the old layout)."""
    global Z_CONTENT, Z_SUB, ZONES, KARA
    KARA = bool(karaoke); z = ZK if karaoke else ZL; Z_CONTENT, Z_SUB = z["content"], z["sub"]; ZONES = {"hud": Z_HUD, "content": Z_CONTENT, "sub": Z_SUB}

# ---------- bbox registry (collision checker) ----------
LAY = []   # (name, (x0,y0,x1,y1), parent, zone)
YOFF = 0   # per-scene vertical centring offset applied to content-zone drawing + registry
def reg(name, bb, parent=None, zone="content"):
    bb = tuple(float(v) for v in bb)
    if zone == "content": bb = (bb[0], bb[1] + YOFF, bb[2], bb[3] + YOFF)
    LAY.append((name, bb, parent, zone)); return bb

def _ov(a, b, pad=0):  # strict overlap with optional padding
    return a[0] < b[2] + pad and b[0] < a[2] + pad and a[1] < b[3] + pad and b[1] < a[3] + pad

def check_layout(tag, lay=None, pad=2):
    """Return list of human-readable problems: out-of-zone, sibling overlap, child outside parent."""
    lay = LAY if lay is None else lay; errs = []; by = {n: b for n, b, _, _ in lay}
    for n, b, p, z in lay:
        zb = ZONES[z]
        if p is None and (b[0] < zb[0] - 0.5 or b[1] < zb[1] - 0.5 or b[2] > zb[2] + 0.5 or b[3] > zb[3] + 0.5):
            errs.append(f"{tag}: '{n}' {tuple(int(v) for v in b)} outside {z} zone {zb}")
        if p is not None and p in by:
            pb = by[p]
            if b[0] < pb[0] - 0.5 or b[1] < pb[1] - 0.5 or b[2] > pb[2] + 0.5 or b[3] > pb[3] + 0.5:
                errs.append(f"{tag}: '{n}' {tuple(int(v) for v in b)} overflows parent '{p}' {tuple(int(v) for v in pb)}")
    for i in range(len(lay)):
        for j in range(i + 1, len(lay)):
            (n1, b1, p1, z1), (n2, b2, p2, z2) = lay[i], lay[j]
            if p1 == p2 and _ov(b1, b2):
                errs.append(f"{tag}: '{n1}' overlaps '{n2}' {tuple(int(v) for v in b1)} x {tuple(int(v) for v in b2)}")
    return errs

def tw(d, s, f): b = d.textbbox((0, 0), s, font=f); return b[2] - b[0], b[3] - b[1]
def text_c(d, s, y, f, col, a=1.0, glow=True, cx=W // 2, name=None, parent=None, zone="content", x=None, fit=None):
    """Draw text centred on cx (or left at x). Registers the real ink bbox. fit=maxwidth shrinks nothing: only asserts via registry."""
    b0 = d.textbbox((0, 0), s, font=f); w = b0[2] - b0[0]
    px = (cx - w / 2 - b0[0]) if x is None else x - b0[0]
    if glow and THEME["glow"] and a > 0.3:
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
            d.text((px + dx, y + dy), s, font=f, fill=mix(col, 0.28 * a))
    d.text((px, y), s, font=f, fill=mix(col, a))
    bb = (px + b0[0], y + b0[1], px + b0[2], y + b0[3])
    if name: reg(name, bb, parent, zone)
    return bb

def fit_font(d, s, size, maxw, bold=True, mono=False, minsize=18):
    while size > minsize and tw(d, s, font(size, bold, mono))[0] > maxw: size -= 2
    return font(size, bold, mono)

PHASE = 0.0   # absolute time, drives the gentle glow 'breathing' of cards
def box(d, x0, y0, x1, y1, col, a=1.0, fill=None, r=18, wd=3, name=None, parent=None, ticks=False):
    r = min(r, THEME["r"] + 4) if r != 999 else r
    if fill: d.rounded_rectangle((x0, y0, x1, y1), r, fill=mix(fill, a * (0.92 if fill == PANEL else 0.30)))
    if THEME["glow"]: d.rounded_rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), r + 2, outline=mix(col, 0.25 * a * (0.8 + 0.2 * math.sin(PHASE * 2.6))), width=wd + 3)
    d.rounded_rectangle((x0, y0, x1, y1), r, outline=mix(col, a), width=wd)
    if ticks and THEME["ticks"]: corner_ticks(d, x0, y0, x1, y1, col, a)
    if name: reg(name, (x0, y0, x1, y1), parent)
    return (x0, y0, x1, y1)

def corner_ticks(d, x0, y0, x1, y1, col, a=1.0, L=22, o=10):
    """HUD framing corners (Stitch 'Cybernetic Telemetry' video-preview ticks), drawn just outside the box."""
    c = mix(col, a * .5)   # framing decor at half strength: at full strength each 15 px arm outside the border reads as a sub-20 px text line to QC
    for (cx, cy, sx, sy) in ((x0 - o, y0 - o, 1, 1), (x1 + o, y0 - o, -1, 1), (x0 - o, y1 + o, 1, -1), (x1 + o, y1 + o, -1, -1)):
        d.line([(cx, cy), (cx + sx * L, cy)], fill=c, width=3); d.line([(cx, cy), (cx, cy + sy * L)], fill=c, width=3)

def wrap(d, s, f, maxw):
    out, cur = [], ""
    for w in langs.split(s):
        t = langs.join([cur, w])
        if tw(d, t, f)[0] <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out

def pill(d, x0, y0, x1, y1, col, a=1.0):
    d.rounded_rectangle((x0, y0, x1, y1), (y1 - y0) // 2, fill=mix(col, a * .9))

# ---------- chrome (HUD) + reserved subtitle zone ----------
def chrome(d, sc, S, t, total):
    f = font(18, True, True); land = LAND()
    reg("hud:series", text_c(d, S["series"] + " · " + S["ep"], 22 if land else 30, f, C["yellow"], .85, glow=False, x=MX), None, "hud")
    n = len(S["steps"]); st = sc["step"]
    bx = W - MX - n * 44 + 8; py = 28 if land else 34
    beat = 0.5 + 0.5 * math.sin(t * BPM / 60 * 2 * math.pi) if BPM else 0
    for i in range(n):
        pill(d, bx + i * 44, py, bx + i * 44 + 36, py + 6, C["green"], 1 if i < st else (.9 if i == st - 1 else .18))
    reg("hud:progress", (bx, py, bx + n * 44 - 8, py + 6), None, "hud")
    if st > 0:
        lab = f"{st}/{n}"
        reg("hud:count", text_c(d, lab, 40 if land else 50, f, C["dim"], 1, glow=False, x=W - MX - tw(d, lab, f)[0]), None, "hud")
        title = f"{st}  " + S["steps"][st - 1]
        if land:
            ft = fit_font(d, title, 22, W - 2 * MX, True, True)
            reg("hud:step", text_c(d, title, 52, ft, C["cyan"], min(1, t * 4), glow=False, x=MX), None, "hud")
            d.line([(MX, 84), (W - MX, 84)], fill=LINEC, width=2)
        else:
            ft = fit_font(d, title, 26, W - 2 * MX, True, True)
            reg("hud:step", text_c(d, title, 92, ft, C["cyan"], min(1, t * 4), glow=False), None, "hud")
            d.line([(MX, 134), (W - MX, 134)], fill=LINEC, width=2)
    d.rectangle((0, H - 6, int(W * total), H), fill=mix(C["cyan"], .75 + .25 * beat))

BPM = 0   # music tempo (set per video); drives a subtle HUD beat pulse

SUBCFG = {"karaoke": False, "mode": "chunk", "burn_in": True, "word_highlight": False}
def sub_cfg(lang=None, fmt=None):
    """Caption style from render/voice.json -> subtitles[format] (+ subtitles_lang_override[lang]); karaoke on for Shorts, sentence captions for longform."""
    try: cfg = json.load(open(os.path.join(os.path.dirname(__file__), "voice.json")))
    except Exception: cfg = {}
    out = dict({"karaoke": False, "mode": "chunk", "burn_in": True, "word_highlight": False}, **((cfg.get("subtitles") or {}).get(fmt or FORMAT) or {}))
    out.update(((cfg.get("subtitles_lang_override") or {}).get(lang) or {}).get(fmt or FORMAT, {}) if isinstance((cfg.get("subtitles_lang_override") or {}).get(lang), dict) else {})
    return out

def attach_timing(S, durs, aligns=None):
    """Give every scene `_kt` = displayed words with start/end seconds (after atempo). Source: ElevenLabs character alignment when cached
    (<mp3>.align.json), else syllable-weighted estimate inside the scene's audio length."""
    tempo = voice_tempo(S.get("lang"))
    for i, sc in enumerate(S["scenes"]):
        sw = sub_words(sc.get("sub") or sc["say"]); say = sc["say"]; D = max(0.8, durs[i] - 0.45)
        st = SUBS.align_times(say, (aligns or {}).get(i), tempo) if (aligns or {}).get(i) else None
        wt = (S.get("_words") or {}).get(i)   # free voice: aligned on the final audio
        if st is None and wt and len(wt) == len(say.split()): st = wt
        if st is None: st = SUBS.est_times(say.split(), D)
        sc["_st"] = [tuple(x) for x in st]   # spoken-word times (the .srt cue carries `say`, so it is timed by these, not by the sub label's mapped words)
        mapped = SUBS.map_to_sub(say, st, [w for w, _, _ in sw])
        sc["_kt"] = [dict(w=w, hl=hl, glue=g, t0=a, t1=b) for (w, hl, g), (a, b) in zip(sw, mapped)]

def sub_issues(S, tag=""):
    """Karaoke caption rules: <= 2 lines, <= 5 words per chunk, inside the caption zone (right margin kept free)."""
    use_zones(True); out = []; z = ZONES["sub"]
    for i, sc in enumerate(S["scenes"]):
        if sc["v"] != "vis" or not sc.get("_kt"): continue
        for ci, ch in enumerate(kara_chunks(sc)):
            sz, lines, y0, lh, boxes = kara_layout(ch); n = sum(len(u["items"]) for u in ch)
            if len(lines) > 2: out.append(f"{tag}#{i} chunk {ci}: {len(lines)} lines (max 2)")
            if len(ch) > 5: out.append(f"{tag}#{i} chunk {ci}: {len(ch)} words (max 5)")
            if sum(len(u["w"]) for u in ch) + len(ch) - 1 > 22: out.append(f"{tag}#{i} chunk {ci}: {sum(len(u['w']) for u in ch) + len(ch) - 1} characters (target <= 18-20)")
            for b in boxes:
                if b[0] < z[0] or b[2] > z[2] - 40 or b[1] < z[1] or b[3] > z[3]: out.append(f"{tag}#{i} chunk {ci}: caption box {tuple(int(v) for v in b)} outside safe caption zone {z}")
    return out

def lerpc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

_KFONTS = {}
def kfont(sz):
    """Caption font: bundled Anton (OFL, heavy condensed, covers Latin + Vietnamese) so Mac previews and Actions look the same; falls back to the bold system face."""
    if SCRIPT != "latin": return script_font(sz)
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fonts", "Anton-Regular.ttf"); k = int(sz)
    if k not in _KFONTS: _KFONTS[k] = ImageFont.truetype(p, k) if os.path.exists(p) else font(k, True)
    return _KFONTS[k]

def kupper(w): return w.upper() if SUBCFG.get("upper", True) else w

def kara_chunks(sc):
    """Viral-style chunks: 1-3 words, <= 18 characters, ~0.3-0.6 s each (break after sentence punctuation). Unit = word with its glued punctuation."""
    units = []
    for it in sc["_kt"]:
        if it["glue"] and units: units[-1]["items"].append(it)
        else: units.append({"items": [it]})
    for u in units:   # a word and the punctuation glued to it are ONE item (drawn/popped together)
        its = u["items"]; u["w"] = "".join(i["w"] for i in its); u["t0"] = its[0]["t0"]; u["t1"] = its[-1]["t1"]
        u["items"] = [dict(w=u["w"], hl=any(i["hl"] for i in its), glue=False, t0=u["t0"], t1=u["t1"])]
    if SCRIPT == "jpan": units = [p for u in units for p in _cjk_units(u)]
    chunks, cur = [], []
    def n_chars(us): return sum(len(u["w"]) for u in us) + max(0, len(us) - 1)
    for i, u in enumerate(units):
        if cur and (len(cur) >= 3 or n_chars(cur + [u]) > 18 or (u["t1"] - cur[0]["t0"] > 0.6 and cur[-1]["t1"] - cur[0]["t0"] >= 0.3)): chunks.append(cur); cur = []
        cur.append(u)
        if u["w"][-1:] in SUBS.END_PUNCT or (u["w"][-1:] in SUBS.SOFT_PUNCT and len(cur) >= 2): chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) == 1 and len(chunks[-1]) < 3 and n_chars(chunks[-1] + cur) <= 18 and chunks[-1][-1]["w"][-1:] not in SUBS.END_PUNCT: chunks[-1] += cur
        else: chunks.append(cur)
    return chunks

CJK_UNIT = 8   # Japanese has no spaces: longest run kept as one caption unit (full-width glyphs, <= 580 px at 68 px)
def _cjk_units(u):
    """Split a spaceless Japanese unit into phrase-sized units (langs.split, long runs halved); its time is shared by character count."""
    if not langs.has_cjk(u["w"]): return [u]
    parts = []
    for p in langs.split(u["w"]):
        n = -(-len(p) // CJK_UNIT); k = -(-len(p) // n); parts += [p[i:i + k] for i in range(0, len(p), k)]
    t, per, out = u["t0"], (u["t1"] - u["t0"]) / max(1, sum(map(len, parts))), []
    for p in parts:
        t1 = t + per * len(p); out.append({"w": p, "t0": t, "t1": t1, "items": [dict(u["items"][0], w=p, t0=t, t1=t1)]}); t = t1
    return out

def _usp(a, b, sp):
    """Gap between caption units: none between Japanese neighbours."""
    return sp if SCRIPT != "jpan" or langs.space(a["w"], b["w"]) else 0.0

def kara_layout(chunk, scale=1.0):
    """Lay a chunk out (<= 2 lines, centred slightly left of the platform buttons). Returns (size, lines=[[(item, x, w)]], y0, line_h, boxes)."""
    maxw = W - 2 * MX - 60; cx = W / 2 - 18
    for sz in (84, 76, 68, 60, 52):
        f = kfont(sz); sp = f.getlength(" ") + 12; lines = [[]]; lw = 0.0
        for u in chunk:
            uw = sum(f.getlength(kupper(i["w"])) for i in u["items"])
            gap = _usp(lines[-1][-1], u, sp) if lines[-1] else 0.0
            if lines[-1] and lw + gap + uw > maxw: lines.append([]); lw = gap = 0.0
            lines[-1].append(u); lw += uw + gap
        zh = ZONES["sub"][3] - ZONES["sub"][1]
        lk = 1.08 if SCRIPT == "latin" else 1.3   # tall scripts: more leading so the two line boxes never touch
        fits = SCRIPT == "latin" or all(sum(f.getlength(kupper(i["w"])) for i in u["items"]) <= maxw for u in chunk)
        if len(lines) <= 2 and lw <= maxw and fits and len(lines) * sz * lk <= zh - 6: break
    sz = int(sz * scale); f = kfont(sz); sp = f.getlength(" ") + 12; lh = int(sz * (1.08 if SCRIPT == "latin" else 1.3)); zone = ZONES["sub"]; y0 = (zone[1] + zone[3]) / 2 - (lh * len(lines)) / 2; out = []; boxes = []
    for li, ln in enumerate(lines):
        gaps = [_usp(a, b, sp) for a, b in zip(ln, ln[1:])] + [0.0]
        w = sum(sum(f.getlength(kupper(i["w"])) for i in u["items"]) for u in ln) + sum(gaps); x = cx - w / 2; row = []
        for u, gap in zip(ln, gaps):
            for it in u["items"]: iw = f.getlength(kupper(it["w"])); row.append((it, x, iw)); x += iw
            x += gap
        out.append(row); pad = 4 if SCRIPT == "latin" else -2; boxes.append((cx - w / 2 - 8, y0 + li * lh - (pad if li == 0 else 0), cx + w / 2 + 8, y0 + li * lh + lh + (pad if li == len(lines) - 1 else 0)))   # outer edges padded; the two lines meet at their shared pitch line instead of overlapping by 2*pad
    return sz, out, y0, lh, boxes

def _outback(x, k=1.70158): x = max(0.0, min(1.0, x)); return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2

def karaoke_sub(d, sc, t):
    """Viral karaoke: 1-3 words at a time, heavy Anton caps, 7 px black outline + drop shadow, current word yellow + 1.12 pop (ease-out-back 120 ms) exactly on its start time,
    other words white, numbers/keywords in the accent colour, instant chunk swap with an 80 ms scale-in (no fade/flash)."""
    chunks = kara_chunks(sc)
    if not chunks: return
    st = [0.0] + [max(0.0, c[0]["t0"] - 0.02) for c in chunks[1:]]; ci = max([i for i in range(len(chunks)) if st[i] <= t] or [0])
    s_in = 0.88 + 0.12 * _outback((t - st[ci]) / 0.08) if t - st[ci] < 0.08 else 1.0
    sz, lines, y0, lh, boxes = kara_layout(chunks[ci], s_in)
    eff = {}; prev_t0 = 0.0
    for ln in lines:
        for it, _, _ in ln: eff[id(it)] = prev_t0 if it["glue"] else it["t0"]; prev_t0 = eff[id(it)]   # punctuation shares the previous word's state
    cur = max([eff[id(it)] for ln in lines for it, _, _ in ln if eff[id(it)] <= t] or [-1]); f = kfont(sz); white = (255, 255, 255)
    for li, row in enumerate(lines):
        y = y0 + li * lh
        for it, x, w in row:
            key = it["hl"] or bool(re.search(r"\d", it["w"])); is_cur = eff[id(it)] == cur
            col = C["yellow"] if (is_cur or False) else (C["cyan"] if key else white)
            ff, xx, yy = f, x, y
            if is_cur: s = 1 + 0.12 * _outback((t - eff[id(it)]) / 0.12); ff = kfont(int(sz * s)); wd = ff.getlength(kupper(it["w"])); xx = x - (wd - w) / 2; yy = y - (ff.size - sz) / 2
            txt = kupper(it["w"]); ox = d.textbbox((0, 0), txt, font=ff)[0]
            d.text((xx - ox, yy + 6), txt, font=ff, fill=(0, 0, 0), stroke_width=9, stroke_fill=(0, 0, 0))   # soft drop shadow
            d.text((xx - ox, yy), txt, font=ff, fill=col, stroke_width=7, stroke_fill=(0, 0, 0))
        reg(f"sub:k{li}", boxes[li], None, "sub")

def sub_words(s):
    """'plain *highlighted* plain' -> [(word, highlighted, glued_to_previous)]  (asterisks only in `sub`, never in `say`)"""
    out = []; prev_end_nonspace = False
    for part in re.split(r"(\*[^*]+\*)", s):
        hl = len(part) > 2 and part.startswith("*") and part.endswith("*"); txt = part[1:-1] if hl else part
        for tok in re.findall(r"\S+|\s+", txt):
            if tok.isspace(): prev_end_nonspace = False
            else: out.append((tok, hl, prev_end_nonspace and bool(out))); prev_end_nonspace = True
    return out

def subtitle(d, s, t, sc=None):
    if SUBCFG["karaoke"] and SUBCFG["mode"] == "chunk" and sc is not None and sc.get("_kt") and KARA and FORMAT == "9:16": return karaoke_sub(d, sc, t)
    land = LAND(); f = font(28 if land else 34, True); words = sub_words(s); sp = f.getlength(" ")
    maxw = W - 2 * MX - 48; groups = []
    for w, hl, glue in words:   # glued words (punctuation / highlight edges) must stay with the previous word
        item = (w, hl, f.getlength(w), False)
        if glue and groups: groups[-1].append((w, hl, item[2], True))
        else: groups.append([item])
    lines, cur, cw_ = [], [], 0.0
    for g in groups:
        gw = sum(x[2] for x in g)
        if cur and cw_ + sp + gw > maxw: lines.append(cur); cur, cw_ = [], 0.0
        cw_ += gw + (sp if cur else 0); cur += g
    if cur: lines.append(cur)
    lines = lines[:(2 if land else 3)]
    pitch, hh = (44, 38) if land else (56, 52)
    blockh = pitch * len(lines) - (pitch - hh)
    y = Z_SUB[1] + (Z_SUB[3] - Z_SUB[1] - blockh) / 2 + (4 if land else 6)
    a = ease(t * 5); widx = 0
    for k, ln in enumerate(lines):
        w = sum(x[2] + (0 if (x[3] or i == 0) else sp) for i, x in enumerate(ln)); x0 = W / 2 - w / 2 - 16
        d.rounded_rectangle((x0, y - 6, W / 2 + w / 2 + 16, y - 6 + hh), 12, fill=SUBBG, outline=SUBLINE)
        x = W / 2 - w / 2
        for i, (word, hl, ww, glued) in enumerate(ln):
            if i and not glued: x += sp
            gi = widx; widx += 1; curw = (SUBCFG["word_highlight"] and sc is not None and sc.get("_kt") and gi < len(sc["_kt"]) and sc["_kt"][gi]["t0"] <= t < sc["_kt"][gi]["t1"] + 0.15)
            d.text((x - d.textbbox((0, 0), word, font=f)[0], y), word, font=f, fill=mix(C["cyan"] if curw else (C["yellow"] if hl else SUBTXT), a)); x += ww
        reg(f"sub:line{k}", (x0, y - 6, W / 2 + w / 2 + 16, y - 6 + hh), None, "sub")
        y += pitch

def tokid(w):  # stable pseudo token id for chips
    return "#" + str(1000 + sum(ord(c) * (i + 3) for i, c in enumerate(w)) * 7 % 9000)

# ---------- scene painters: (draw, scene, t seconds, dur) ----------
def p_hook(d, sc, t, dur):
    for size, pitch in ((60, 80), (50, 66), (42, 56)):   # shrink headline until it fits <= 4 lines
        f = font(size, True)
        wl = [wrap(d, ln, f, W - 2 * MX - 20) for ln in sc["lines"]]
        if sum(len(w) for w in wl) <= 4: break
    y = 190
    for i, ws_ in enumerate(wl):
        a = ease((t - i * .35) * 3)
        for k, wr in enumerate(ws_):
            text_c(d, wr, y, f, C["white"] if i == 0 else C["yellow"], a, name=f"hook:{i}.{k}"); y += pitch
    # illustration: chat window running out of context
    cy0 = max(y + 30, 520); cx0, cx1 = 70, W - 70; cy1 = cy0 + 430
    a = ease((t - .6) * 2)
    box(d, cx0, cy0, cx1, cy1, C["cyan"], a, fill=PANEL, name="hook:chat", ticks=True)
    for i, c in enumerate((C["red"], C["yellow"], C["green"])):
        d.ellipse((cx0 + 22 + i * 26, cy0 + 20, cx0 + 38 + i * 26, cy0 + 36), fill=mix(c, a))
    reg("hook:dots", (cx0 + 22, cy0 + 20, cx0 + 90, cy0 + 36), "hook:chat")
    # bubbles: user (right, cyan) / ai (left, faded -> '?')
    rows = [("user", 200, C["cyan"]), ("ai", 280, C["green"]), ("user", 160, C["cyan"]), ("ai", 0, C["red"])]
    by = cy0 + 62
    for k, (who, wd, col) in enumerate(rows):
        ba = ease((t - .45 - k * .06) * 3) * a   # the chat fills in early: half a card of empty bubbles read as a lopsided, mostly-empty frame (QC)
        h = 52
        if wd:
            x0 = cx1 - 30 - wd if who == "user" else cx0 + 30
            box(d, x0, by, x0 + wd, by + h, col, ba, fill=col, r=16, wd=2, name=f"hook:b{k}", parent="hook:chat")
            for yy_, ww_ in ((by + h * .34, wd - 36), (by + h * .68, (wd - 36) * .6)):   # two 'text' strokes per bubble
                d.line([(x0 + 18, yy_), (x0 + 18 + ww_, yy_)], fill=mix(C["white"], ba * .9), width=7)
        else:
            x0 = cx0 + 30; ww = 150
            box(d, x0, by, x0 + ww, by + h, col, ba, fill=col, r=16, wd=2, name=f"hook:b{k}", parent="hook:chat")
            text_c(d, "...?", by + 6, font(32, True, True), C["red"], ba * (0.55 + 0.45 * math.sin(t * 6)), glow=False, cx=x0 + ww / 2)
        by += h + 10
    # context meter
    my = cy1 - 60
    d.text((cx0 + 30, my - 34), "context", font=font(20, False, True), fill=mix(C["dim"], a))
    reg("hook:ctxlabel", (cx0 + 30, my - 34, cx0 + 110, my - 12), "hook:chat")
    d.rounded_rectangle((cx0 + 30, my, cx1 - 30, my + 26), 10, outline=mix(C["red"], a), width=3)
    d.rounded_rectangle((cx0 + 34, my + 4, cx1 - 34, my + 22), 8, fill=mix(C["red"], .8 * a))
    reg("hook:ctxbar", (cx0 + 30, my, cx1 - 30, my + 26), "hook:chat")

def p_stamp(d, sc, t, dur):
    a = ease(t * 6); k = 1.25 - 0.25 * ease(t * 5)
    # hazard stripes band (decor) above and below the stamp
    for yy in (290, 830):   # hazard bands frame the stamp (bright enough to read as the card's top/bottom edge)
        for x in range(MX + 24, W - MX - 78, 48):   # inset from the margins so the scene's push-in/punch-in never carries a stripe into the side gutters
            d.polygon([(x, yy + 24), (x + 30, yy + 24), (x + 54, yy), (x + 24, yy)], fill=mix(C["yellow"], .85 * a))
        reg(f"stamp:band{yy}", (MX + 24, yy, W - MX - 24, yy + 24))
    cx, cy = W // 2, 572
    d.ellipse((cx - 250, cy - 250, cx + 250, cy + 250), outline=mix(C["red"], .22 * a), width=3)
    d.ellipse((cx - 215, cy - 215, cx + 215, cy + 215), outline=mix(C["red"], .12 * a), width=2)
    f = font(int(116 * k), True); w, h = tw(d, sc["word"], f)
    while w > 500 and k > .3: k -= .05; f = font(int(116 * k), True); w, h = tw(d, sc["word"], f)
    layer = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    sred = lerpc(C["red"], (255, 255, 255), .3)   # a lighter red: the stamp is the scene's text and must read as text (luma >= 140), not as a dark decoration
    ld.rounded_rectangle((4, 4, w + 76, h + 76), 14, outline=sred + (255,), width=8)
    ld.text((40 - 0, 24 - 0), sc["word"], font=f, fill=sred + (255,))
    layer = layer.rotate(-8, expand=True, resample=Image.BICUBIC)
    px, py = int(cx - layer.width / 2), int(cy - layer.height / 2)
    d._image.paste(layer, (px, py + YOFF), layer)
    reg("stamp:word", (px, py, px + layer.width, py + layer.height))   # reg() adds YOFF
    sf = fit_font(d, sc["sub"], 36, W - 2 * MX, True)
    text_c(d, sc["sub"], 890, sf, C["yellow"], ease((t - .5) * 3), name="stamp:sub")

def p_tokens(d, sc, t, dur):
    words = sc["words"]; idf = font(18, False, True); maxw, gap = W - 2 * MX - 24, 16
    for fs in (38, 34, 30, 26, 22):   # shrink until every chip fits the zone (long words: de/fr/vi/pt-BR), 12 px spread animation included
        f = font(fs, True, True); ws = [tw(d, w, f)[0] + 40 for w in words]
        if max(ws) <= maxw: break
    # flow-wrap chips into rows, centred (row width includes the +12 px/gap spread animation so chips never leave the margins)
    rows, cur, curw = [], [], 0
    for i, wd_ in enumerate(ws):
        if cur and curw + gap + 12 + wd_ > maxw: rows.append(cur); cur, curw = [], 0
        cur.append(i); curw += wd_ + (gap + 12 if len(cur) > 1 else 0)
    if cur: rows.append(cur)
    cols = [C["cyan"], C["yellow"], C["green"], C["orange"], C["cyan"], C["yellow"]]
    # header illustration: scissors line "text -> pieces"
    split = ease(t * 1.6)
    y = 240
    d.line([(MX + 20, y), (W - MX - 20, y)], fill=mix(C["dim"], .6), width=2)
    for xx in range(MX + 20, W - MX - 20, 26): d.line([(xx, y - 5), (xx + 12, y - 5)], fill=mix(C["cyan"], .5 * split), width=2)
    reg("tok:cutline", (MX + 20, y - 6, W - MX - 20, y + 2))
    y = 300
    for r in rows:
        tot = sum(ws[i] for i in r) + gap * (len(r) - 1) + split * 12 * (len(r) - 1)
        x = W / 2 - tot / 2
        for i in r:
            a = ease(t * 3 - i * 0.12); c = cols[i % 6]
            box(d, x, y, x + ws[i], y + 78, c, a, fill=c, r=14, name=f"tok:chip{i}")
            text_c(d, words[i], y + 20, f, C["white"], a, glow=False, x=x + 20, name=f"tok:w{i}", parent=f"tok:chip{i}")
            text_c(d, tokid(words[i]), y + 90, idf, c, a * .9, glow=False, cx=x + ws[i] / 2, name=f"tok:id{i}")
            x += ws[i] + gap + split * 12
        y += 78 + 14 + 26 + 30
    ry = max(y + 20, 700)
    lab = sc["label"] or "text → ?"
    col = C["green"] if sc["label"] else C["dim"]
    lf = fit_font(d, lab, 60, W - 2 * MX - 80, True, True)
    lw, lh = tw(d, lab, lf)
    box(d, W / 2 - lw / 2 - 30, ry, W / 2 + lw / 2 + 30, ry + lh + 50, col, ease((t - .3) * 3) if sc["label"] else .6, fill=col, r=20, name="tok:result", ticks=bool(sc["label"]))
    text_c(d, lab, ry + 20, lf, col, ease((t - .3) * 3) if sc["label"] else 1, glow=bool(sc["label"]), name="tok:resulttxt", parent="tok:result")

def p_big(d, sc, t, dur):
    s = ease(t * 3); cx0, cx1, cy0, cy1 = 70, W - 70, 300, 640
    lab = sc["label"]; ff = font(44, True)   # the label carries the meaning of the number: big enough to balance it
    ln = wrap(d, lab, ff, W - 2 * MX - 100); h = 40 + 58 * len(ln); ly = 680
    box(d, cx0, cy0, cx1, cy1, C["cyan"], s, fill=PANEL, r=24, name="big:card", ticks=True)
    # micro-ticks decoration (gauge), under the LIVE tag
    for i in range(21):
        x = cx0 + 40 + i * ((cx1 - cx0 - 80) / 20)
        d.line([(x, cy0 + 70), (x, cy0 + 70 + (26 if i % 5 == 0 else 16))], fill=mix(C["cyan"], .5 * s), width=2)   # >= 16 px tall at 720p (24 px delivered): QC reads shorter ink as sub-20 px text
    reg("big:gauge", (cx0 + 40, cy0 + 70, cx1 - 40, cy0 + 96), "big:card")
    tag = "● LIVE"
    text_c(d, tag, cy0 + 24, font(24, True, True), C["green"], s, glow=False, x=cx0 + 30, name="big:tag", parent="big:card")
    size = int(60 + 80 * s)
    f = fit_font(d, sc["value"], size, cx1 - cx0 - 60, True, True)
    vh = max(tw(d, sc["value"], f)[1], d.textbbox((0, 0), sc["value"], font=f)[3])   # true ink bottom (Devanagari/serif descend below the tw box)
    vy = min(cy1 - 30 - vh, max(cy0 + 110, (cy0 + ly + h) / 2 - vh / 2))   # the number sits on the middle of card + label (QC: ink in the lower half >= 35% of the upper)
    text_c(d, sc["value"], vy, f, C["cyan"], min(1, s * 1.5), name="big:value", parent="big:card")
    a = ease((t - .1) * 3.5)   # the label lands right after the card: an empty label slab on screen reads as a blank card (QC)
    box(d, 70, ly, W - 70, ly + h, C["yellow"], a, fill=C["yellow"], r=16, name="big:labelbox")
    yy = ly + 20
    for i, l in enumerate(ln): text_c(d, l, yy, ff, C["yellow"], a, glow=False, name=f"big:l{i}", parent="big:labelbox"); yy += 58

def p_bar(d, sc, t, dur):
    col = C[sc["color"]]; pct = sc["pct"] * ease(t * 1.2)
    lf = fit_font(d, sc["label"], 46, W - 2 * MX - 20, True, True)
    text_c(d, sc["label"], 300, lf, col, ease(t * 4), name="bar:label")
    # desk-like panel with segmented meter
    px0, px1, py0, py1 = 70, W - 70, 400, 700
    box(d, px0, py0, px1, py1, col, 1, fill=PANEL, r=22, name="bar:panel", ticks=True)
    nseg = 20; sx0, sx1, sy0, sy1 = px0 + 30, px1 - 30, py0 + 140, py0 + 240   # reading on top, meter below: the meter's heavy ink balances the number (QC top/bottom mass)
    sw = (sx1 - sx0 - (nseg - 1) * 6) / nseg
    for i in range(nseg):
        on = (i + 1) * 100 / nseg <= pct + 2.5
        c = C["green"] if i < 12 else (C["yellow"] if i < 17 else C["red"])
        x = sx0 + i * (sw + 6)
        fl = max(0.0, 1 - abs(t - max(1.6, dur * .55)) / .3) if dur > 3.2 else 0.0   # one emphasis beat once the meter has settled: a held meter > 3.5 s is a frozen frame (QC pacing)
        d.rounded_rectangle((x, sy0, x + sw, sy1), 6, fill=(lerpc(mix(c, .9), (255, 255, 255), .55 * fl) if on else lerpc(OFFC, c, .5 * fl)), outline=None if on else mix(c, .75), width=2)   # unlit segments keep a coloured rim: a low reading still shows the whole scale
    reg("bar:meter", (sx0, sy0, sx1, sy1), "bar:panel")
    for v, xx in ((0, sx0), (50, (sx0 + sx1) / 2), (100, sx1)):
        text_c(d, f"{v}", sy1 + 14, font(20, False, True), C["dim"], 1, glow=False, cx=xx, name=f"bar:t{v}", parent="bar:panel")
    text_c(d, f"{int(pct)}%", py0 + 22, font(92, True, True), col, 1, name="bar:pct", parent="bar:panel")   # the reading is the point: big

def p_blocks(d, sc, t, dur):
    n, cols_ = 40, 8; drop = sc["drop"]
    lf = fit_font(d, sc["label"], 40, W - 2 * MX - 20, True, True)
    text_c(d, sc["label"], 250, lf, C["red"], ease(t * 4), name="blk:label")
    bw, gap = 58, 10; x0 = (W - (cols_ * bw + (cols_ - 1) * gap)) / 2; gy = 380
    for i in range(n):
        r, c = divmod(i, cols_); x = x0 + c * (bw + gap); y = gy + r * (bw + gap)
        if i < drop:
            k = max(0, min(1, (t - .8 - i * .05) * 2))
            if k < 1: box(d, x, y, x + bw, y + bw, C["red"], 1 - k * .75, fill=C["red"], r=10, wd=2)
            else: d.rounded_rectangle((x, y, x + bw, y + bw), 10, outline=LINEC, width=2)
        else:
            box(d, x, y, x + bw, y + bw, C["cyan"], .9, fill=C["cyan"], r=10, wd=2)
    gw = cols_ * bw + (cols_ - 1) * gap; gh = 5 * bw + 4 * gap
    reg("blk:grid", (x0, gy, x0 + gw, gy + gh))
    text_c(d, "OLD ←", gy + gh + 30, font(24, True, True), C["red"], ease((t - 1) * 3), glow=False, x=x0, name="blk:old")
    text_c(d, "→ NEW", gy + gh + 30, font(24, True, True), C["cyan"], 1, glow=False, x=x0 + gw - tw(d, "→ NEW", font(24, True, True))[0], name="blk:new")

def p_question(d, sc, t, dur):
    cx, cy = W // 2, 400; pul = .5 + .5 * math.sin(t * 5)
    d.ellipse((cx - 190, cy - 190, cx + 190, cy + 190), outline=mix(C["yellow"], .15 + .15 * pul), width=3)   # outer halo breathes
    d.ellipse((cx - 160, cy - 160, cx + 160, cy + 160), outline=mix(C["yellow"], .8 * ease(t * 3)), width=6)   # inner ring steady and bright: a ring pulsing around the ink threshold flickered the card between 'framed' and 'mostly empty' (QC)
    reg("q:ring", (cx - 190, cy - 190, cx + 190, cy + 190))
    f = font(260, True); b = d.textbbox((0, 0), "?", font=f)
    text_c(d, "?", cy - (b[1] + b[3]) / 2, f, C["yellow"], 1, name="q:mark", parent="q:ring")
    f = fit_font(d, sc["text"], 58, W - 2 * MX - 20, True); y = 660
    for i, ln in enumerate(wrap(d, sc["text"], f, W - 2 * MX - 20)):
        text_c(d, ln, y, f, C["cyan"], ease((t - .2) * 3), name=f"q:t{i}"); y += 74

def p_check(d, sc, t, dur):
    tf = fit_font(d, sc["title"], 56, W - 2 * MX - 20, True, True)
    text_c(d, sc["title"], 220, tf, C["yellow"], 1, name="chk:title")
    f = font(36, True); y = 340
    for i, it in enumerate(sc["items"]):
        on = i < sc["show"]; cur = i == sc["show"] - 1
        a = ease(t * 4) if cur else (1 if on else .25)
        col = C["green"] if on else C["dim"]
        lines = wrap(d, it, f, W - 280)
        h = 44 + 42 * len(lines)
        box(d, 70, y, W - 70, y + h, col, a, fill=col, r=16, name=f"chk:row{i}", ticks=cur)
        cx, cy = 114, y + h / 2
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), outline=mix(col, a), width=3)
        reg(f"chk:ico{i}", (cx - 22, cy - 22, cx + 22, cy + 22), f"chk:row{i}")
        if on: d.line([(cx - 9, cy), (cx - 3, cy + 7), (cx + 10, cy - 8)], fill=mix(col, a), width=4)
        for j, l in enumerate(lines): text_c(d, l, y + 22 + 42 * j, f, C["white"], a, glow=False, x=160, name=f"chk:t{i}.{j}", parent=f"chk:row{i}")
        y += h + 30

def p_recap(d, sc, t, dur):
    tf = fit_font(d, sc["title"], 74, W - 2 * MX - 20, True)
    text_c(d, sc["title"], 215, tf, C["yellow"], 1, name="rec:title")
    f = font(36, True, True); y = 350
    cols = [C["orange"], C["cyan"], C["green"], C["yellow"]]
    for i, it in enumerate(sc["items"]):
        a = ease((t - i * .25) * 3); c = cols[i % 4]   # items land as one quick cascade = one beat (0.7 s apart counted as 3 beats: too busy)
        box(d, 70, y, W - 70, y + 96, c, a, fill=c, r=16, name=f"rec:row{i}")
        d.ellipse((92, y + 24, 140, y + 72), outline=mix(c, a), width=3)
        reg(f"rec:ico{i}", (92, y + 24, 140, y + 72), f"rec:row{i}")
        text_c(d, str(i + 1), y + 30, font(34, True, True), c, a, glow=False, cx=116, name=f"rec:n{i}", parent=f"rec:ico{i}")
        ft = fit_font(d, it, 36, W - 70 - 170 - 24, True, True)
        lh = tw(d, it, ft)[1]
        text_c(d, it, y + 48 - lh / 2 - 4, ft, C["white"], a, glow=False, x=170, name=f"rec:t{i}", parent=f"rec:row{i}")
        y += 96 + 22

def p_next(d, sc, t, dur):
    sf = fit_font(d, sc["title"], 70, W - 2 * MX - 20, True)
    text_c(d, sc["title"], 250, sf, C["yellow"], 1, name="next:title")
    ff = font(38, True)
    ls = wrap(d, sc["hint"], ff, W - 70 - 24 - 170)
    nl = 48 if SCRIPT == "latin" else 56
    h = 60 + nl * len(ls); y0 = 380
    a = ease(t * 3)
    box(d, 70, y0, W - 70, y0 + h, C["cyan"], a, fill=C["cyan"], r=20, name="next:card", ticks=True)
    # play-arrow icon
    ix, iy = 110, y0 + h / 2
    d.polygon([(ix - 14, iy - 22), (ix - 14, iy + 22), (ix + 24, iy)], fill=mix(C["cyan"], a))
    reg("next:icon", (ix - 14, iy - 22, ix + 24, iy + 22), "next:card")
    yy = y0 + 30
    for i, l in enumerate(ls): text_c(d, l, yy, ff, C["white"], a, glow=False, x=170, name=f"next:h{i}", parent="next:card"); yy += nl
    ty = y0 + h + 70
    for i in range(4):
        aa = ease((t - .15 - i * .1) * 3); x0 = 105 + i * 125   # the teaser boxes arrive with the card: one beat, not four
        box(d, x0, ty, x0 + 95, ty + 105, C["yellow"], aa, fill=C["yellow"], r=14, name=f"next:q{i}")
        text_c(d, "?", ty + 12, font(64, True, True), C["yellow"], aa, cx=x0 + 47.5, name=f"next:qm{i}", parent=f"next:q{i}")

P = {"hook": p_hook, "stamp": p_stamp, "tokens": p_tokens, "big": p_big, "bar": p_bar,
     "blocks": p_blocks, "question": p_question, "checklist": p_check, "recap": p_recap, "next": p_next}
from templates import scenes as TS, variety as VAR, kit as KIT, logos as LG, subs as SUBS
P.update(TS.install(sys.modules[__name__]))
_vp, KIT_KINDS = KIT.install(sys.modules[__name__]); P.update(_vp)
ALIAS169 = {   # legacy 9:16 scene types -> compatible new templates when rendering 16:9
    "hook": lambda sc: dict(sc, v="hookq"), "stamp": lambda sc: dict(sc, v="shock"), "tokens": lambda sc: dict(sc, v="chips"),
    "big": lambda sc: dict(sc, v="counter"), "bar": lambda sc: dict(sc, v="gauge"),
    "blocks": lambda sc: dict(sc, v="gauge", pct=max(1, (40 - sc["drop"]) * 100 // 40), color="red"),
    "question": lambda sc: dict(sc, v="hookq"), "checklist": lambda sc: dict(sc, v="steps", check=True),
    "recap": lambda sc: dict(sc, v="steps"), "next": lambda sc: dict(sc, v="cta")}
def resolve(sc):
    return ALIAS169[sc["v"]](sc) if FORMAT == "16:9" and sc["v"] in ALIAS169 else sc

class OD:
    """ImageDraw proxy that shifts y by YOFF (content centring)."""
    def __init__(s, d): s._d = d; s._image = d._image
    def _p(s, xy):
        if isinstance(xy[0], (tuple, list)): return [(x, y + YOFF) for x, y in xy]
        return [v + (YOFF if i % 2 else 0) for i, v in enumerate(xy)]
    def __getattr__(s, n): return getattr(s._d, n)
    def text(s, xy, *a, **k): return s._d.text(s._p(xy), *a, **k)
    def line(s, xy, *a, **k): return s._d.line(s._p(xy), *a, **k)
    def polygon(s, xy, *a, **k): return s._d.polygon(s._p(xy), *a, **k)
    def rectangle(s, xy, *a, **k): return s._d.rectangle(s._p(xy), *a, **k)
    def ellipse(s, xy, *a, **k): return s._d.ellipse(s._p(xy), *a, **k)
    def rounded_rectangle(s, xy, *a, **k): return s._d.rounded_rectangle(s._p(xy), *a, **k)
    def arc(s, xy, *a, **k): return s._d.arc(s._p(xy), *a, **k)
    def pieslice(s, xy, *a, **k): return s._d.pieslice(s._p(xy), *a, **k)
    def chord(s, xy, *a, **k): return s._d.chord(s._p(xy), *a, **k)

_OFFS = {}
def content_offset(sc, S):
    """Centre the settled content block vertically in the content zone (cached per scene)."""
    global YOFF
    sc = resolve(sc)
    if sc["v"] == "vis": return 0   # vis scenes position themselves (caption stays bottom-anchored)
    key = (FORMAT, FACE, Z_CONTENT, json.dumps(sc, sort_keys=True))
    if key not in _OFFS:
        YOFF = 0; del LAY[:]
        im = BGIM.copy(); P[sc["v"]](OD(ImageDraw.Draw(im)), sc, 3.0, 3.5)
        ys = [b for n, b, p, z in LAY if p is None and z == "content"]
        y0, y1 = min(b[1] for b in ys), max(b[3] for b in ys)
        off = max(0, (Z_CONTENT[1] + Z_CONTENT[3]) / 2 - 15 - (y0 + y1) / 2)   # truly centred: the old 200 px cap left the lower third of a 9:16 frame empty (QC: lopsided)
        _OFFS[key] = int(max(Z_CONTENT[1] - y0, min(off, Z_CONTENT[3] - y1)))
    return _OFFS[key]

PANEL_V = ("hook", "hookq", "question")
def frame_panel(d, sc, t):
    """9:16 text-only cards (hook / question / lines-only shock) sit in a framed panel like every other scene: a few big words floating
    on the background left most of the zone empty (QC: mostly-empty scene)."""
    if FORMAT != "9:16" or not (sc["v"] in PANEL_V or (sc["v"] == "shock" and not (sc.get("word") or sc.get("value")))): return
    bs = [b for n, b, p, z in LAY if p is None and z == "content"]
    if not bs: return
    x0 = max(MX + 6, min(b[0] for b in bs) - 40); x1 = min(W - MX - 6, max(b[2] for b in bs) + 40)
    y0 = max(Z_CONTENT[1] + 22, min(b[1] for b in bs) - 44); y1 = min(Z_CONTENT[3] - 26, max(b[3] for b in bs) + 44)   # inset so the scene push-in has room before the frame meets the HUD / caption gaps
    a = ease(t * 3)
    if a > .03: d.rounded_rectangle((x0, y0, x1, y1), THEME["r"] + 4, fill=None, outline=mix(C["yellow"], a), width=3)
    return (x0, y0, x1, y1)

def kb_zoom(im, t, dur, T, punch=True, xspan=None):
    """Slow whole-frame push-in (1.00 -> 1.035 over the scene, easeInOut) around the content centre + a tiny float, so nothing is ever static."""
    x = max(0.0, min(1.0, t / max(dur, 0.5))); s = 1 + 0.035 * (3 * x * x - 2 * x ** 3)
    n = int(dur / 3.2) if punch else 0   # owner rule "a beat every 2-3 s": a scene held longer than ~3.2 s gets evenly spaced soft punch-ins (0.5 s, +5%) so no stretch stands still > 3.5 s
    pw = 0.0
    for k in range(1, n + 1):
        u = (t - dur * k / (n + 1)) / 0.25
        if -1 < u < 1: w = 0.5 + 0.5 * math.cos(u * math.pi); s *= 1 + 0.05 * w; pw = max(pw, w)
    px, py = (Z_CONTENT[0] + Z_CONTENT[2]) / 2, (Z_CONTENT[1] + Z_CONTENT[3]) / 2
    if xspan and FORMAT == "9:16":   # never zoom content into the 40 px (1080p) side gutters, the HUD/content gap or the content/subtitle gap (QC safe-area)
        x0, y0, x1, y1 = xspan
        for lim, e in ((px - 30, px - x0), (W - 30 - px, x1 - px), (py - Z_CONTENT[1] + 3, py - y0), (Z_CONTENT[3] + 1 - py, y1 - py)):
            if e > 1: s = min(s, lim / e)
        s = max(1.0, s)
    dy = 2.0 * math.sin(T * 2.1); dx = 1.5 * math.sin(T * 1.3)
    out = im.transform((W, H), Image.EXTENT, (px - px / s + dx, py - py / s + dy, px + (W - px) / s + dx, py + (H - py) / s + dy), Image.BICUBIC)
    if pw > 0 and THEME.get("light"):
        # light themes (paper, candy): pale cards on a pale ground barely change under a 5% push-in, so the beat did not register and a
        # held scene stood still (rag.hi.v3 candy: 6.4 s static at t=68.6, QC critical > 5 s). A soft 0.5 s dip toward the theme ink
        # (max 12%) carries the same beat; dark themes already read the push-in and are left as they were.
        out = Image.blend(out, Image.new("RGB", (W, H), C["white"]), 0.12 * pw)
    return out

def paint(im, sc, S, t, dur, total=0.5, T=None, subs=True):
    """One full frame; returns registered boxes. T = absolute video time (animated background, Ken-Burns, glow breathing); None for check/still."""
    global YOFF, PHASE
    sc = resolve(sc); use_zones(bool(SUBCFG["karaoke"] and SUBCFG["mode"] == "chunk" and FORMAT == "9:16" and sc["v"] == "vis" and sc.get("_kt"))); YOFF = content_offset(sc, S); del LAY[:]
    PHASE = T if T is not None else t
    if T is not None: im.paste(HAZEIM); draw_pattern(ImageDraw.Draw(im), T)
    P[sc["v"]](OD(ImageDraw.Draw(im)), sc, t, dur)
    pb = frame_panel(ImageDraw.Draw(im), sc, t)
    bb = [b for n, b, p, z in LAY if z == "content"] + ([pb] if pb else [])
    if T is not None: im.paste(kb_zoom(im, t, dur, T, sc["v"] != "vis", (min(b[0] for b in bb), min(b[1] for b in bb), max(b[2] for b in bb), max(b[3] for b in bb)) if bb else None))   # vis scenes animate themselves (typing, reveals) and fill the zone to its edge
    d = ImageDraw.Draw(im)
    chrome(d, sc, S, t, total)
    if SUBCFG["burn_in"] and subs: subtitle(d, sc.get("sub") or sc["say"], t, sc)
    return list(LAY)

def dur_of(p):
    try:
        return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], stderr=subprocess.DEVNULL).decode())
    except Exception:
        return 0.0

_el_warned = False
# eleven_v3 audio tags: natural intonation per scene type (understood in every language)
TAGS = {"shock": "[excited]", "hookq": "[curious]", "mythfact": "[firm]", "hook": "[concerned]", "stamp": "[firm]", "big": "[confident]", "question": "[curious]", "recap": "[calm]", "next": "[excited]"}
def load_env():
    p = os.path.join(os.path.dirname(__file__), "..", ".env")
    if os.path.exists(p):
        for ln in open(p):
            if "=" in ln and not ln.startswith("#"):
                k, v = ln.strip().split("=", 1); os.environ.setdefault(k, v)

EL_ERROR = {}   # last ElevenLabs failure {code, body}: reported by the audio guard (e.g. 401 quota_exceeded)

def eleven(text, lang, dest):
    """ElevenLabs TTS -> dest mp3 (+ dest.align.json with per-character timings). Tries /with-timestamps first (same character cost; used for karaoke
    captions) and falls back to the plain endpoint if the model/plan does not support it. Silent no-op (one warning) if key/voice missing or API refuses."""
    global _el_warned
    import urllib.request, urllib.error, base64, time
    load_env()
    key = os.environ.get("ELEVENLABS_API_KEY"); voice = os.environ.get("EL_VOICE_" + lang.upper().replace("-", "_"))
    if not (key and voice): return
    body = json.dumps({"text": text, "model_id": os.environ.get("EL_MODEL", "eleven_v3"), "voice_settings": {"stability": 0.5}}).encode()
    base = f"https://api.elevenlabs.io/v1/text-to-speech/{voice}"
    for url, ts in ((base + "/with-timestamps?output_format=mp3_44100_128", True), (base + "?output_format=mp3_44100_128", False)):
        req = urllib.request.Request(url, data=body, headers={"xi-api-key": key, "content-type": "application/json"})
        for attempt in range(4):   # free plan: max 2 concurrent requests -> retry with backoff
            try:
                raw = urllib.request.urlopen(req, timeout=90).read(); align = None
                if ts:
                    j = json.loads(raw); data = base64.b64decode(j["audio_base64"]); al = j.get("alignment") or {}
                    if al.get("characters"): align = {"text": text, "chars": al["characters"], "start": al["character_start_times_seconds"], "end": al["character_end_times_seconds"]}
                else: data = raw
                if len(data) > 1000:
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    open(dest, "wb").write(data)   # written only after a complete read (no empty/partial cache files)
                    if align: json.dump(align, open(dest[:-4] + ".align.json", "w"))
                    return
            except urllib.error.HTTPError as e:
                if e.code == 429: time.sleep(2 + attempt * 2); continue
                if ts: print(f"[tts] /with-timestamps unavailable ({e.code}); using plain endpoint (captions fall back to estimated word timing)"); break
                body_ = e.read()[:400].decode("utf-8", "replace"); EL_ERROR.update(code=e.code, body=body_)
                if not _el_warned: print("ElevenLabs refused:", e.code, body_[:200]); _el_warned = True
                return
            except Exception as e:
                if attempt == 3 and not _el_warned: print("ElevenLabs error:", e); _el_warned = True
                if ts and attempt == 3: break
            time.sleep(2 + attempt * 2)

def voice_tempo(lang=None, fmt=None):
    """atempo factor from render/voice.json (per format, optional per-language override). Applied after TTS, never costs characters."""
    try: cfg = json.load(open(os.path.join(os.path.dirname(__file__), "voice.json")))
    except Exception: cfg = {}
    t = (cfg.get("lang_override") or {}).get(lang) or (cfg.get("tempo") or {}).get(fmt or FORMAT) or 1.0
    return max(0.5, min(2.0, float(t)))

def scene_text(sc): return ((sc.get("tag") or TAGS.get(sc.get("tagv", sc["v"]), "")) + " " + sc["say"]).strip()

GEN_CHARS = 0   # characters actually sent to ElevenLabs in this run (for the summary)

def audio_key(sc, S):
    """Cache key = sentence text (+audio tag) + voice id + model: fixing one sentence re-synthesises only that sentence; moving/inserting scenes costs nothing."""
    load_env(); voice = os.environ.get("EL_VOICE_" + S["lang"].upper().replace("-", "_"), ""); model = os.environ.get("EL_MODEL", "eleven_v3")
    return hashlib.sha1(f"{scene_text(sc)}|{voice}|{model}".encode()).hexdigest()[:16]

def audio_store_path(sc, S): return os.path.join(os.path.dirname(__file__), "..", "out", "audio", "_by_text", audio_key(sc, S) + ".mp3")

def legacy_valid(i, sc, S):
    """Old per-script index cache (out/audio/<script>/NNN.mp3): reusable when its stamp (if any) matches the sentence, so earlier paid audio is never wasted."""
    el = audio_cache_path(i, S); stamp = el[:-4] + ".txt"
    return os.path.exists(el) and (not os.path.exists(stamp) or open(stamp).read().strip() == hashlib.sha1(scene_text(sc).encode()).hexdigest()[:12])

def adopt_legacy(i, sc, S):
    st = audio_store_path(sc, S)
    if not os.path.exists(st) and legacy_valid(i, sc, S):
        el = audio_cache_path(i, S); os.makedirs(os.path.dirname(st), exist_ok=True); shutil.copy2(el, st)
        if os.path.exists(el[:-4] + ".align.json"): shutil.copy2(el[:-4] + ".align.json", st[:-4] + ".align.json")
    return st

def audio_cache_path(i, S):
    return os.path.join(os.path.dirname(__file__), "..", "out", "audio", (S.get("_name") or f"tokens.{S['lang']}") + (f".v-{os.environ['VOICE_TAG'][:10]}" if os.environ.get("VOICE_TAG") else ""), f"{i:03d}.mp3")

def audio_plan(S):
    """(characters to synthesise now, cached scene count)."""
    need = hits = 0
    for i, sc in enumerate(S["scenes"]):
        if os.path.exists(audio_store_path(sc, S)) or legacy_valid(i, sc, S): hits += 1
        else: need += len(scene_text(sc))
    return need, hits

def budget_left():
    try:
        import tts; return tts.el_limit() - tts.el_used(), tts.el_limit(), tts.el_used()
    except Exception: return None, None, None

def get_audio(i, sc, S, work):
    """Priority: ElevenLabs mp3 (out/audio/tokens.<lang>/NNN.mp3) > macOS say > None (silent, estimated timing)."""
    w = f"{work}/{i:03d}.wav"
    text = scene_text(sc)
    if S.get("_mode") == "edge":   # --fallback-free: free neural voice (render/tts.py), never ElevenLabs
        import tts
        p, _ = tts.synth(sc["say"], S["lang"], "edge", cache_dir=os.path.join(os.path.dirname(__file__), "..", "out", "audio-edge"))
        if p and os.path.exists(p):
            try: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", f"atempo={voice_tempo(S.get('lang')):.3f}", "-ar", "44100", "-ac", "1", w], check=True, capture_output=True)
            except (subprocess.CalledProcessError, OSError): return None
        return w if dur_of(w) > 0.2 else None
    if S.get("_mode") == "free":   # --free-voice: the same commercially usable local chain as longform (render/tts.py), first provider only, never ElevenLabs/edge
        import tts
        os.environ["TTS_ORDER"] = "local"
        p, used = tts.synth(sc["say"], S["lang"], "auto", cache_dir=os.path.join(os.path.dirname(__file__), "..", "out", "audio-free"), fmt="9:16", strict=True)
        if not p: return None
        try: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ar", "44100", "-ac", "1", w], check=True, capture_output=True)   # tempo + loudness already applied
        except (subprocess.CalledProcessError, OSError): return None
        try: S.setdefault("_words", {})[i] = [(a, b) for _, a, b in tts.word_times(w, S["lang"], sc["say"])]   # word-timed karaoke
        except Exception as e: print(f"[audio] scene {i}: word timing estimated ({e!r})"[:200])
        return w if dur_of(w) > 0.2 else None
    el = adopt_legacy(i, sc, S)   # content-addressed store out/audio/_by_text/<hash(text|voice|model)>.mp3
    def budget_ok():   # Shorts share the monthly ElevenLabs character counter with longform (render/tts.py)
        try:
            import tts
            if tts.el_used() + len(text) > tts.el_limit(): print(f"[tts] ElevenLabs budget {tts.el_used()}/{tts.el_limit()} would be exceeded -> no new synthesis for scene {i}"); return False
        except ImportError: pass
        return True
    def fetch():
        if budget_ok():
            eleven(text, S["lang"], el)
            if os.path.exists(el):
                global GEN_CHARS; GEN_CHARS += len(text)
                try:
                    import tts; tts._el_add(None, len(text))
                except ImportError: pass
    ap = el[:-4] + ".align.json"
    if not os.path.exists(el): fetch()
    if os.path.exists(ap) and os.path.exists(el):
        try: S.setdefault("_align", {})[i] = json.load(open(ap))
        except Exception: pass
    tempo = voice_tempo(S.get("lang")); ok = False
    for attempt in (0, 1):
        if not os.path.exists(el): break
        try:   # original eleven_v3 mp3 stays in the cache; the sped-up copy lives in the work dir
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", el, "-af", f"atempo={tempo:.3f}", "-ar", "44100", "-ac", "1", w], check=True, capture_output=True); ok = True
            print(f"[audio] scene {i}: {dur_of(el):.2f}s x atempo {tempo:.3f} -> {dur_of(w):.2f}s")
            break
        except (subprocess.CalledProcessError, OSError) as ex:   # corrupt/partial cached mp3: quarantine it, refetch once, else fall back
            print(f"[audio] bad cached mp3 {os.path.basename(el)} ({type(ex).__name__}); renamed .bad"); os.replace(el, el[:-4] + ".bad.mp3")
            if os.path.exists(ap): os.remove(ap)
            if attempt == 0: fetch()
    if not ok and shutil.which("say") and not os.environ.get("AUTOVIRAL_NO_SAY"):   # macOS voice fallback; absent on Linux CI -> silent video with estimated timing
        aiff = f"{work}/{i:03d}.aiff"
        try:
            subprocess.run(["say", "-v", S["voice"], "-r", "175", "-o", aiff, sc["say"]], capture_output=True)
            if dur_of(aiff) > 0.2: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", aiff, "-af", f"atempo={tempo:.3f}", "-ar", "44100", "-ac", "1", w], check=True, capture_output=True)
        except (subprocess.CalledProcessError, OSError): pass
    return w if dur_of(w) > 0.2 else None

# ---------- script loading + variety plan ----------
def deep_merge(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        out = dict(a); out.update({k: deep_merge(a[k], v) if k in a else v for k, v in b.items()}); return out
    return b

def load_script(path, over=None):
    S = json.load(open(path)); name = os.path.basename(path)[:-5]; S["_name"] = name
    if S.get("base"):   # translation file: reuse the base script's scenes/visuals, override only the fields present here (say, sub, caption, headline, visual texts...)
        B = json.load(open(os.path.join(os.path.dirname(path), S["base"])))
        scenes = [deep_merge(bs, S["scenes"][i] if i < len(S.get("scenes", [])) else {}) for i, bs in enumerate(B["scenes"])]
        S = dict(B, **{k: v for k, v in S.items() if k not in ("scenes", "base")}); S["scenes"] = scenes; S["_name"] = name
    st = VAR.plan(S, name.split(".")[0]); st.update({k: v for k, v in (over or {}).items() if v}); st["lang"] = S.get("lang"); S["_style"] = st
    if st["hook"] in ("hookq", "shock") and S["scenes"] and S["scenes"][0]["v"] == "hook":   # (vis scenes pick their own hook visual)
        S["scenes"][0] = dict(S["scenes"][0], v=st["hook"], tagv="hook")
    attach_timing(S, [est_dur(sc, S.get("lang")) for sc in S["scenes"]])
    return S

def apply_style(st):
    global BPM
    global SUBCFG, VI_MODE
    VI_MODE = (st.get("lang") == "vi")
    if langs.script(st.get("lang")) != "latin": set_lang(st.get("lang"))
    else: globals()["SCRIPT"] = "latin"
    set_format(st.get("format", "9:16")); set_theme(st["theme"]); set_motion(st["motion"]); BPM = TH.MUSIC.get(st.get("music"), 0)
    SUBCFG = sub_cfg(st.get("lang"), st.get("format", "9:16")); SUBCFG.update(st.get("subtitles") or {})
    if opt("--karaoke"): SUBCFG["karaoke"] = opt("--karaoke") == "on"
    if opt("--sub-mode"): SUBCFG["mode"] = opt("--sub-mode")

def opt(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

# ---------- collision checker (no video) ----------
FACE_THEMES = {"sans": "neon", "serif": "paper", "round": "sunrise", "mono": "matrix"}   # widest metrics per font face

def check_scenes(tag, S, scenes, errs):
    if any("_kt" not in sc for sc in scenes): attach_timing({"lang": S.get("lang", "en"), "scenes": scenes}, [est_dur(sc, S.get("lang", "en")) for sc in scenes])
    for i, sc in enumerate(scenes):
        for tt in (0.25, 3.0):   # early (animation) + settled state
            im = BGIM.copy(); errs += check_layout(f"{tag}#{i}({sc['v']})@{tt}", paint(im, sc, S, tt, 3.5))
    return len(scenes)

def cli_check(paths):
    """Paint every scene of every script (+ every template fixture) on dummy images and assert no bbox collisions.
    Matrix: all 4 font faces x 9:16, 2 faces x 16:9 (legacy types are aliased), all 3 hook variants for scene 0."""
    from templates.samples import SAMPLES, sample_script
    errs, n = [], 0
    scripts = [(p, json.load(open(p))) for p in paths if os.path.basename(p) != 'voice.json']; paths = [p for p, _ in scripts]
    for fmt, faces in (("9:16", ["sans", "serif", "round", "mono"]), ("16:9", ["sans", "mono"])):
        for face in faces:
            apply_style(dict(theme=FACE_THEMES[face], motion="pop", format=fmt, music=None))
            for p, raw in scripts:
                apply_style(dict(theme=FACE_THEMES[face], motion="pop", format=fmt, music=None, lang=raw.get("lang") if langs.script(raw.get("lang")) != "latin" else None))   # hi/ja: measure with the script font the render uses
                S = load_script(p, dict(hook="hook")); tag = f"{os.path.basename(p)}|{fmt}|{face}"; n += check_scenes(tag, S, S["scenes"], errs)
                if fmt == "9:16" and SUBCFG["karaoke"]: errs += sub_issues(S, tag)
                for hk in (("hookq", "shock") if S["scenes"][0]["v"] == "hook" else ()):
                    h = dict(S["scenes"][0], v=hk); n += check_scenes(tag + f"|{hk}", S, [h], errs)
            apply_style(dict(theme=FACE_THEMES[face], motion="pop", format=fmt, music=None))
            for typ, lst in SAMPLES.items():
                S = sample_script(lst); n += check_scenes(f"sample:{typ}|{fmt}|{face}", S, lst, errs)
    apply_style(dict(theme="neon", motion="smooth", format="9:16", music=None))
    errs = sorted(set(errs))
    if errs:
        print(f"LAYOUT COLLISIONS: {len(errs)} (checked {n} scene-variants)"); [print("  -", e) for e in errs[:80]]; sys.exit(1)
    print(f"layout OK: {n} scene-variants ({len(paths)} scripts + {sum(len(v) for v in SAMPLES.values())} template fixtures; 4 font faces, 9:16 + 16:9), 0 collisions")

def cli_still(src, outdir, idxs):
    S = load_script(src, dict(theme=opt("--theme"), format=opt("--format"), hook=opt("--hook"))); apply_style(S["_style"]); os.makedirs(outdir, exist_ok=True)
    for i in idxs:
        im = BGIM.copy(); lay = paint(im, S["scenes"][i], S, 3.0, 3.5)
        p = os.path.join(outdir, f"{S['_name']}.{i:02d}.{S['scenes'][i]['v']}.png"); im.save(p); print(p, check_layout("still", lay) or "ok")

def _cell(S, sc, w, h):
    im = BGIM.copy(); paint(im, sc, S, 3.0, 3.5); return im.resize((w, h), Image.LANCZOS)

def cli_sheet(kind, out):
    """Contact sheets (stills only): 'themes' = theme x scene-type, 'templates' = all 9:16 types in neon, '16x9' = landscape types."""
    from templates.samples import SAMPLES, sample_script
    legacy = {}
    for sc in json.load(open(os.path.join(os.path.dirname(__file__), "tokens.en.json")))["scenes"]: legacy.setdefault(sc["v"], sc)
    pick = lambda typ: SAMPLES[typ][0]
    if kind == "themes":
        cols = ["hookq", "shock", "versus", "steps", "code", "race"]; cw, chh = 200, 356
        im = Image.new("RGB", (cw * len(cols) + 110, chh * len(TH.ORDER)), (0, 0, 0)); dd = ImageDraw.Draw(im)
        for r, th in enumerate(TH.ORDER):
            apply_style(dict(theme=th, motion="smooth", format="9:16", music=None)); S = sample_script([])
            dd.text((6, r * chh + chh // 2), th, font=font(18, True, True), fill=(255, 255, 255))
            for c, typ in enumerate(cols): im.paste(_cell(S, pick(typ), cw, chh), (110 + c * cw, r * chh))
    elif kind.endswith(".json"):   # every scene of one script, 9 columns
        S = load_script(kind); apply_style(S["_style"]); items = S["scenes"]; cols_n, cw, chh = 9, 200, 356; rows_n = math.ceil(len(items) / cols_n)
        im = Image.new("RGB", (cw * cols_n, chh * rows_n))
        for i, sc in enumerate(items): im.paste(_cell(S, sc, cw, chh), ((i % cols_n) * cw, (i // cols_n) * chh))
    elif kind == "logos":   # logo library contact sheet (registry order)
        ids = list(LG.registry()); cols_n, cw, chh = 9, 150, 175; rows_n = math.ceil(len(ids) / cols_n); im = Image.new("RGB", (cw * cols_n, chh * rows_n), (10, 14, 26)); dd = ImageDraw.Draw(im)
        for i, b in enumerate(ids):
            x, y = (i % cols_n) * cw, (i // cols_n) * chh; t_ = LG.tile(b, 110); im.paste(t_, (x + 20, y + 12), t_); n = LG.registry()[b]["name"]
            dd.text((x + cw / 2 - dd.textlength(n, font=font(16, True)) / 2, y + 132), n, font=font(16, True), fill=(230, 237, 247))
            if LG.registry()[b]["kind"] == "badge": dd.text((x + 34, y + 154), "(neutral badge)", font=font(12, False), fill=(150, 160, 180))
    elif kind in ("kit", "kit16"):
        items = [(k, pick(k)) for k in SAMPLES if k.startswith("vis_")]; land = kind == "kit16"; cols_n, cw, chh = (3, 480, 270) if land else (5, 288, 512)
        rows_n = math.ceil(len(items) / cols_n); im = Image.new("RGB", (cw * cols_n, chh * rows_n)); apply_style(dict(theme="neon", motion="smooth", format="16:9" if land else "9:16", music=None)); S = sample_script([])
        for i, (k, sc) in enumerate(items): im.paste(_cell(S, sc, cw, chh), ((i % cols_n) * cw, (i // cols_n) * chh))
    elif kind == "templates":
        items = [(k, v) for k, v in legacy.items()] + [(k, pick(k)) for k in SAMPLES]; cols_n = 8; cw, chh = 216, 384
        rows_n = math.ceil(len(items) / cols_n); im = Image.new("RGB", (cw * cols_n, chh * rows_n)); apply_style(dict(theme="neon", motion="smooth", format="9:16", music=None)); S = sample_script([])
        S["steps"] = ["ONE", "TWO", "THREE", "FOUR"]
        for i, (k, sc) in enumerate(items): im.paste(_cell(S, sc, cw, chh), ((i % cols_n) * cw, (i // cols_n) * chh))
    else:
        items = [(k, pick(k)) for k in SAMPLES]; cols_n = 4; cw, chh = 400, 225; rows_n = math.ceil(len(items) / cols_n)
        im = Image.new("RGB", (cw * cols_n, chh * rows_n)); apply_style(dict(theme="neon", motion="smooth", format="16:9", music=None)); S = sample_script([])
        for i, (k, sc) in enumerate(items): im.paste(_cell(S, sc, cw, chh), ((i % cols_n) * cw, (i // cols_n) * chh))
    apply_style(dict(theme="neon", motion="smooth", format="9:16", music=None)); os.makedirs(os.path.dirname(out) or ".", exist_ok=True); im.save(out); print(out, im.size)

# ---------- visual-director lint ----------
JARGON = ['context window', 'tokenization', 'tokenizer', 'parameters', 'inference', 'embedding', 'latency', 'throughput', 'quantization', 'architecture', 'transformer', 'attention', 'vector', 'hallucinat', 'api', 'kv cache', 'fine-tun']

SPEECH_WPS = {"en": 2.5, "pt-BR": 2.5, "de": 2.3, "fr": 2.6, "vi": 3.1, "es": 2.6, "id": 2.4, "hi": 2.4, "ja": 2.4}   # spoken words/second at tempo 1.0 (draft timing estimate; vi words are mostly one syllable)
def est_dur(sc, lang=None):  # estimate used by the draft stage / lint / captions when there is no audio (includes the voice.json tempo)
    return max(2.6 / voice_tempo(lang), len(langs.split(sc["say"])) / SPEECH_WPS.get(lang, 2.5) / voice_tempo(lang)) + 0.45

def scene_brands(sc):
    """(mentioned in say/sub/caption/headline, shown on screen) as registry ids. Non-`vis` scenes can never show logos."""
    txt = " ".join(str(sc.get(k, "")) for k in ("say", "sub", "caption")) + " " + " ".join(sc.get("headline", []) if isinstance(sc.get("headline"), list) else [])
    mention = LG.detect(txt)
    if sc["v"] != "vis": return mention, []
    in_visual = re.findall(r'"(?:brand|id)": "([a-z0-9-]+)"', json.dumps(sc.get("visual", {})))
    vis = sc.get("visual", {})
    if vis.get("kind") == "brands": shown = [(it["id"] if isinstance(it, dict) else it) for it in vis.get("items", [])]   # the logos on screen = the listed items
    else: shown = list(sc["brand"]) if "brand" in sc else list(mention)
    return mention, list(dict.fromkeys(shown + [b for b in in_visual if b in LG.registry()]))

def brand_report(S, name):
    """ERROR list + table 'product mentioned <-> logo shown'. Wrong logo = shown but not mentioned (whitelist per scene with `brand_ok`)."""
    errs, rows = [], []
    for i, sc in enumerate(S["scenes"]):
        mention, shown = scene_brands(sc); ok = set(sc.get("brand_ok", []))
        miss = [b for b in mention if b not in shown]; wrong = [b for b in shown if b not in mention and b not in ok]
        if mention or shown: rows.append((i, mention, shown, "OK" if not (miss or wrong) else "ERROR"))
        if miss: errs.append(f"{name}#{i}: says {miss} but no logo/icon shown ({'legacy scene type, use v:vis' if sc['v'] != 'vis' else 'add brand or fix brand list'})")
        if wrong: errs.append(f"{name}#{i}: shows logo {wrong} that the voice-over does not mention (wrong logo? add brand_ok to allow)")
    return errs, rows

DATA_KINDS = {"bars", "equation", "table", "cache", "statgrid", "membar", "race", "timeline", "donut", "gauge", "counter", "ctxgrid", "cpugpu", "network", "versus", "beforeafter"}
CODE_KINDS = {"editor", "cli_agent", "code", "chatui"}
STRUCTURAL = {"hookq", "cta", "steps"}   # hooks/questions/recap/cliffhanger legitimately carry no new fact

def info_score(sc, idx, n):
    """Heuristic 'does this scene carry NEW information?' 0 = generic. +1 each: a number in say/caption, a named product/logo/real screenshot/source,
    real code/command on screen, a data visual (bars, table, comparison...) whose labels carry values, a concrete example (capitalised name or code-like token)."""
    txt = " ".join(str(sc.get(k, "")) for k in ("say", "caption")); vis = sc.get("visual", {}) or {}; kind = "shot" if sc.get("shot") else vis.get("kind", sc["v"]); sc_ = 0
    if re.search(r"\d", txt): sc_ += 1
    if sc.get("shot") or kind in ("brands", "sources") or LG.detect(txt) or sc.get("brand"): sc_ += 1
    if kind in CODE_KINDS or (kind == "laptop" and any(str(l)[:1] in "$>" for l in vis.get("lines", []))): sc_ += 1
    if kind in DATA_KINDS and re.search(r"\d", json.dumps(vis)): sc_ += 1
    if re.search(r"[A-Za-z_]+\.[a-z]{2,4}\b|\w+\(\)|--\w+|/\w+", txt) or re.search(r"(?<!^)(?<![.!?] )\b[A-Z][a-zA-Z]{3,}\b", " ".join(str(sc.get("say", "")).split()[1:])): sc_ += 1
    return sc_

def KIT_shot_check(sid):
    m = {e["id"]: e for e in json.load(open(os.path.join(os.path.dirname(__file__), "assets", "shots", "manifest.json")))["shots"]}
    e = m[sid]
    if not os.path.exists(os.path.join(os.path.dirname(__file__), "assets", "shots", e["file"])): raise FileNotFoundError(e["file"])

def cli_attrib(paths):
    """Description text for every screenshot used by the given scripts (Screenshots: ... + capture dates)."""
    m = {e["id"]: e for e in json.load(open(os.path.join(os.path.dirname(__file__), "assets", "shots", "manifest.json")))["shots"]}; seen = []
    for p in paths:
        for sc in load_script(p)["scenes"]:
            sid = (sc.get("shot") or {}).get("id")
            if sid in m and sid not in seen: seen.append(sid)
    if seen: print("Screenshots: " + " | ".join(f"{m[i]['attribution']} (captured {m[i].get('captured_at', '?')})" for i in seen))

def cli_direct(paths):
    """Checklist for a script (warnings only): 28-45 scenes, 70-150 s, each scene 3-6 s, every scene has a `visual`, a concrete number/figure,
    a different visual kind than the previous scene, <=14 words and no jargon per `say`, hook <= 5 s, stamp/pattern-interrupt in scenes 1-3, mid question, recap, cliffhanger."""
    bad = 0; brand_errs = []
    for p in paths:
        S = load_script(p); sc = S["scenes"]; w = []; durs = [est_dur(x, S.get('lang')) for x in sc]; total = sum(durs)
        kinds = ["shot" if x.get("shot") else (x.get("visual") or {}).get("kind", x["v"]) for x in sc]
        if not 28 <= len(sc) <= 45: w.append(f"{len(sc)} scenes (target 28-45)")
        if not 70 <= total <= 150: w.append(f"{total:.0f}s total (target 70-150)")
        longs = [i for i, x in enumerate(sc) if len(x["say"].split()) > 14]
        if longs: w.append(f"sentences >14 words (storytelling voice = short): scenes {longs}")
        jar = [i for i, x in enumerate(sc) if any(j in x["say"].lower() for j in JARGON)]
        if jar: w.append(f"jargon in `say` (explain with an everyday example instead): scenes {jar}")
        long_ = [i for i, x in enumerate(durs) if x > 6.3]; short = [i for i, x in enumerate(durs) if x < 2.2]
        if long_: w.append(f"scenes >6 s: {long_}")
        if short: w.append(f"scenes <2.2 s: {short}")
        if durs[0] > 5.5: w.append(f"hook {durs[0]:.1f}s (>5 s)")
        novis = [i for i, x in enumerate(sc) if x["v"] == "vis" and not x.get("visual") and not x.get("shot")] + [i for i, x in enumerate(sc) if x["v"] != "vis"]
        try:
            for i, x in enumerate(sc):
                if x.get("shot"): KIT_shot_check(x["shot"]["id"])
        except Exception as ex: w.append(f"shot problem: {ex!r}")
        if novis: w.append(f"{len(novis)} scenes without `visual` (legacy types): {novis[:12]}")
        rep_ = [i for i in range(1, len(kinds)) if kinds[i] == kinds[i - 1]]
        if rep_: w.append(f"same visual kind twice in a row at scenes {rep_}")
        withnum = [i for i, x in enumerate(sc) if re.search(r"\d", x["say"] + str(x.get("caption", "")))]
        if len(withnum) > len(sc) * .35: w.append(f"{len(withnum)} scenes put numbers in say/caption (too dense: keep ONE memorable number per video)")
        if not withnum and not any(re.search(r"\d", json.dumps(x.get("visual", {}))) for x in sc): w.append("no concrete number/figure anywhere")
        if not any(k in ("shock",) or (x.get("visual") or {}).get("kind") == "shock" for k, x in zip(kinds, sc[:4])): w.append("no pattern-interrupt (shock/stamp) in scenes 1-4")
        if not any("?" in (x.get("caption", "") + x["say"]) for x in sc[len(sc) // 2 - 6: len(sc) // 2 + 6]): w.append("no mid-video question")
        if not any((x.get("visual") or {}).get("kind") == "steps" for x in sc[-6:]): w.append("no recap scene (a `steps` list in the last 6 scenes)")
        if kinds[-1] not in ("cta",) : w.append("last scene is not a cliffhanger/cta")
        print(f"{os.path.basename(p)}: {len(sc)} scenes, {total:.0f}s, {len(set(kinds))} distinct visual kinds -> " + ("OK" if not w else "; ".join(w))); bad += bool(w)
        apply_style(S["_style"])
        if SUBCFG["karaoke"]:
            si_ = sub_issues(S, "karaoke")
            if si_: w.append("caption rules: " + "; ".join(si_[:4]))
        generic = [i for i, x in enumerate(sc) if i not in (0,) and (x.get("visual") or {}).get("kind", x["v"]) not in STRUCTURAL and info_score(x, i, len(sc)) == 0]
        if len(generic) > len(sc) * .35: print(f"   WARNING: {len(generic)}/{len(sc)} scenes carry no new information (generic sentence, no number/name/command/comparison/source): {generic} -> replace with a concrete example (number, command, real screenshot, comparison)")
        errs, rows = brand_report(S, os.path.basename(p))
        if rows:
            print("   product mentioned <-> logo shown:")
            for i, m, sh, st in rows: print(f"     scene {i:02d}: {', '.join(m) or '-':28s} <-> {', '.join(sh) or '-':28s} {st}")
        for e in errs: print("   ERROR:", e); brand_errs.append(e)
    return bad, brand_errs

# ---------- transitions ----------
TRANS_T = {"fade": 0.35, "slide": 0.35, "wipe": 0.35, "cut": 0.15, "hard": 0.0}   # seconds; "cut" is a short crossfade (no jarring hard cut unless style says "hard")
def transition(prev, cur, k, kind):
    k = max(0.0, min(1.0, k))
    if kind in ("fade", "cut"):   # crossfade + a small slide-in of the new scene
        s = int((1 - k) * 28); sh = cur.copy()
        if s: sh.paste(cur.crop((0, 0, W - s, H)), (s, 0))
        return Image.blend(prev, sh, k)
    if kind == "slide" and FORMAT == "9:16":   # a full-width push drags every text line through the 40 px side gutters (QC safe-area): portrait keeps the soft crossfade with a wider drift instead
        s = int((1 - k) * 36); sh = cur.copy()
        if s: sh.paste(cur.crop((0, 0, W - s, H)), (s, 0))
        return Image.blend(prev, sh, k)
    if kind == "slide":
        im = Image.new("RGB", (W, H)); x = int(k * W); im.paste(prev, (-x, 0)); im.paste(cur, (W - x, 0)); return im
    if kind == "wipe":
        im = prev.copy(); x = int(k * W)
        if x > 0: im.paste(cur.crop((0, 0, x, H)), (0, 0))
        return im
    return cur

def scene_timeline(durs):
    starts = [sum(durs[:i]) for i in range(len(durs))]; return starts, sum(durs)

def frame_at(S, st, durs, starts, total, T, cache):
    """One composed video frame at absolute time T (scene paint + transition). Shared by the encoder, --strip and --freeze."""
    si = max(i for i in range(len(starts)) if starts[i] <= T) if T >= 0 else 0
    sc = S["scenes"][si]; t = T - starts[si]; im = BGIM.copy(); paint(im, sc, S, t, durs[si], T / total, T, subs=False); TR = TRANS_T.get(st["transition"], .35)
    if si > 0 and TR > 0 and t < TR:
        if cache.get("si") != si:
            pim = BGIM.copy(); paint(pim, S["scenes"][si - 1], S, durs[si - 1], durs[si - 1], T / total, T, subs=False); cache["si"] = si; cache["im"] = pim
        im = transition(cache["im"], im, ease(t / TR) if MOTION != "pop" else min(1.0, t / TR), st["transition"])
    sc_r = resolve(sc); use_zones(bool(SUBCFG["karaoke"] and SUBCFG["mode"] == "chunk" and FORMAT == "9:16" and sc_r["v"] == "vis" and sc_r.get("_kt")))
    if SUBCFG["burn_in"]: subtitle(ImageDraw.Draw(im), sc.get("sub") or sc["say"], t, sc_r)   # captions on top of the finished frame: never cross-faded
    return im

def est_durs(S): return [est_dur(sc, S.get("lang")) for sc in S["scenes"]]

def caption_cues(S, durs, starts):
    """One cue per scene: from the first spoken word to just after the last one (word timing already includes atempo)."""
    cues = []
    for i, sc in enumerate(S["scenes"]):
        kt = [dict(t0=x[0], t1=x[1]) for x in sc.get("_st") or []] or sc.get("_kt") or []   # first/last SPOKEN word: a `sub` label whose first word is said mid-sentence opened the cue late (QC sync)
        a = starts[i] + (max(0.0, kt[0]["t0"] - 0.05) if kt else 0.05); b = min(starts[i] + durs[i] - 0.05, starts[i] + (kt[-1]["t1"] + 0.4 if kt else durs[i] - 0.2))
        cues.append((a, max(b, a + 0.8), SUBS.plain(sc.get("say") or sc.get("sub") or "")))   # closed captions carry the spoken words (the short on-screen `sub` label is a headline, not a transcript: QC sync and CC viewers need the speech)
    return cues

def write_captions(S, durs, starts, out_base):
    cues = caption_cues(S, durs, starts); SUBS.write_srt(cues, out_base + ".srt"); SUBS.write_vtt(cues, out_base + ".vtt"); return out_base + ".srt"

def write_audio_stats(S, out, need, hits, wavs, durs):
    """<video>.audio-stats.json for the workflow summary: voice mode, cache hit rate, characters generated/needed, monthly budget, tempo."""
    left, limit, used = budget_left(); tempo = voice_tempo(S.get("lang"))
    st = dict(script=S.get("_name"), mode=S.get("_mode"), scenes=len(S["scenes"]), cache_hits=hits, cache_hit_rate=round(hits / max(1, len(S["scenes"])), 3), chars_needed=need, chars_generated=GEN_CHARS,
              chars_total=sum(len(scene_text(sc)) for sc in S["scenes"]), el_used=used, el_limit=limit, el_left=left, api_error=EL_ERROR or None, tempo=tempo,
              scenes_with_audio=sum(1 for w in wavs if w), audio_seconds=round(sum(durs), 1), voice_tag=os.environ.get("VOICE_TAG") or None)
    try: json.dump(st, open(os.path.splitext(out)[0] + ".audio-stats.json", "w"), indent=1)
    except OSError: pass
    print("[audio] " + json.dumps({k: v for k, v in st.items() if v is not None}))

def cli_srt(path, outdir):
    S = load_script(path); apply_style(S["_style"]); durs = est_durs(S); starts, _ = scene_timeline(durs); os.makedirs(outdir, exist_ok=True)
    print(write_captions(S, durs, starts, os.path.join(outdir, S["_name"])), "(estimated timing; the render writes exact .srt/.vtt next to the mp4)")

def cli_strip(path, start, out):
    """Contact strip: 10 frames/second for 5 seconds (50 frames) of the estimated timeline, to eyeball motion/transition smoothness."""
    S = load_script(path); apply_style(S["_style"]); durs = est_durs(S); starts, total = scene_timeline(durs); cache = {}; cols_n, cw, chh = 10, 144, 256
    im = Image.new("RGB", (cw * cols_n, chh * 5))
    for k in range(50): fr = frame_at(S, S["_style"], durs, starts, total, min(start + k / 10, total - .01), cache); im.paste(fr.resize((cw, chh), Image.LANCZOS), ((k % cols_n) * cw, (k // cols_n) * chh))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True); im.save(out); print(out, im.size)

def cli_freeze(path, start, seconds):
    """Freeze detector on the real frame pipeline (30 fps, in memory, no video file): longest run of byte-identical consecutive frames must be <= 0.4 s."""
    S = load_script(path); apply_style(S["_style"]); durs = est_durs(S); starts, total = scene_timeline(durs); cache = {}; prev = None; run = 0; longest = 0; at = 0
    for k in range(int(seconds * FPS)):
        T = min(start + k / FPS, total - .01); fr = frame_at(S, S["_style"], durs, starts, total, T, cache)
        if prev is not None and ImageChops.difference(prev, fr).getbbox() is None: run += 1
        else: run = 0
        if run > longest: longest, at = run, T
        prev = fr
    sec = longest / FPS; print(f"freeze check {os.path.basename(path)} @{start:.1f}s+{seconds:.1f}s: longest identical run {sec:.2f}s (at {at:.1f}s) -> " + ("OK" if sec <= 0.4 else "FAIL"))
    if sec > 0.4: sys.exit(1)

def audio_streams(path):
    try: return len([l for l in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_type", "-of", "csv=p=0", path], stderr=subprocess.DEVNULL).decode().split() if l])
    except Exception: return -1

def mean_volume(path):
    try:
        out = subprocess.run(["ffmpeg", "-i", path, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
        m = re.search(r"mean_volume:\s*(-?[\d.]+) dB", out); return float(m.group(1)) if m else None
    except Exception: return None

def final_checks(out, silent_ok=False):
    """Final stage lint: the video MUST carry audible voice (mean volume > -50 dB), otherwise exit non-zero (workflow red)."""
    mv = mean_volume(out)
    if (mv is None or mv < -50.0) and not silent_ok:
        print(f"ERROR: final video has no audible audio (mean volume {mv} dB, need > -50 dB): {out}"); sys.exit(1)
    print(f"[final] audio mean volume {mv} dB OK")

def update_state(name, state, **info):
    """Review-queue state file out/state/<script>.json: draft_silent -> visual_approved -> voiced -> final_review -> approved (format documented in docs/TEMPLATES.md)."""
    p = os.path.join(os.path.dirname(__file__), "..", "out", "state", name + ".json"); os.makedirs(os.path.dirname(p), exist_ok=True)
    try: cur = json.load(open(p))
    except Exception: cur = {"script": name, "history": []}
    cur["state"] = state; cur.update(info); cur["history"].append({"state": state, "at": time.strftime("%Y-%m-%dT%H:%M:%S")})
    json.dump(cur, open(p, "w"), indent=1)

def draft_overlay(im, T, total):
    """DRAFT chip + clock, bottom-left in the platform-UI-free band; never part of the layout/collision registry."""
    d = ImageDraw.Draw(im); f = font(24, True, True); txt = f"DRAFT \u00b7 NO VOICE   {int(T // 60):02d}:{T % 60:04.1f} / {int(total // 60):02d}:{total % 60:04.1f}"
    w = tw(d, txt, f)[0]; x, y = MX, H - (70 if W < H else 44)
    d.rounded_rectangle((x - 12, y - 8, x + w + 12, y + 34), 10, fill=(120, 20, 40), outline=(255, 90, 110), width=2); d.text((x, y), txt, font=f, fill=(255, 235, 235))

def encode_video(S, st, durs, voice, out, work, draft=False):
    total = sum(durs); nframes = int(total * FPS)
    attach_timing(S, durs, S.get("_align") if not draft else None)   # word timing from alignment (or estimate) for karaoke captions + SRT/VTT
    music = os.path.join(os.path.dirname(__file__), "..", "assets", "music", f"{st.get('music')}.mp3")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if draft and "--draft-music" in sys.argv and os.path.exists(music):
        cmd += ["-stream_loop", "-1", "-i", music, "-af", "volume=0.18", "-c:a", "aac", "-b:a", "128k", "-t", f"{total:.3f}"]
    if voice:
        cmd += ["-i", voice]
        if os.path.exists(music): cmd += ["-stream_loop", "-1", "-i", music, "-filter_complex", f"[2:a]volume=0.10[m];[1:a][m]amix=inputs=2:duration=first:normalize=0[a0];[a0]{LOUDNORM}[a]", "-map", "0:v", "-map", "[a]"]
        else: cmd += ["-af", LOUDNORM]
        cmd += ["-c:a", "aac", "-b:a", "160k", "-shortest"]
    if W < H: cmd += ["-vf", f"scale={OUT_W}:{OUT_H}:flags=lanczos"]   # Shorts are delivered at 1080x1920 (POST QC resolution), drawn at 720x1280
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    starts, _ = scene_timeline(durs); cache = {}
    for fr in range(nframes):
        im = frame_at(S, st, durs, starts, total, fr / FPS, cache)
        if draft: draft_overlay(im, fr / FPS, total)
        try: enc.stdin.write(im.tobytes())
        except BrokenPipeError: break   # ffmpeg died: report below
    try: enc.stdin.close()
    except BrokenPipeError: pass
    rc = enc.wait()
    if rc != 0 or not os.path.exists(out) or os.path.getsize(out) < 1000:
        print(f"ERROR: ffmpeg encode failed (exit {rc}); {out} is missing or truncated"); sys.exit(1)
    starts_, _ = scene_timeline(durs); cap = write_captions(S, durs, starts_, os.path.splitext(out)[0])
    print(f"{out}: {total:.1f}s, {nframes} frames, style={st}, captions={cap}, karaoke={'on' if SUBCFG['karaoke'] else 'off'} ({'alignment' if S.get('_align') else 'estimated'} word timing)")


def render_draft(S, st, out):
    """Stage 1 (silent draft): 0 TTS characters. Timing from the text (speech rate per language x tempo), karaoke/captions follow it, DRAFT chip + clock,
    outputs <base>.draft.mp4 + .draft.timing.json + .draft.sheet.png + srt/vtt. The final stage re-times scenes from the real voice; visuals stay."""
    root, ext = os.path.splitext(out); dout = root + ".draft" + ext; durs = est_durs(S); starts, total = scene_timeline(durs); attach_timing(S, durs)
    timing = dict(script=S["_name"], lang=S.get("lang"), stage="draft", tempo=voice_tempo(S.get("lang")), speech_wps=SPEECH_WPS.get(S.get("lang"), 2.5), total=round(total, 2), style=S["_style"],
                  created=time.strftime("%Y-%m-%dT%H:%M:%S"), scenes=[dict(i=i, start=round(starts[i], 2), dur=round(durs[i], 2), say=sc["say"], words=[dict(w=w["w"], t0=round(w["t0"], 2), t1=round(w["t1"], 2)) for w in sc.get("_kt", [])]) for i, sc in enumerate(S["scenes"])])
    json.dump(timing, open(root + ".draft.timing.json", "w"), ensure_ascii=False, indent=1)
    cache = {}; cols_n, cw, chh = 8, 180, 320; rows_n = math.ceil(len(durs) / cols_n); sheet = Image.new("RGB", (cw * cols_n, chh * rows_n))   # one frame per scene (just after the entrance animation)
    for i in range(len(durs)): sheet.paste(frame_at(S, st, durs, starts, total, starts[i] + min(1.4, durs[i] * .6), cache).resize((cw, chh), Image.LANCZOS), ((i % cols_n) * cw, (i // cols_n) * chh))
    sheet.save(root + ".draft.sheet.png")
    cues = write_captions(S, durs, starts, root + ".draft")
    if "--no-video" not in sys.argv:
        encode_video(S, st, durs, None, dout, tempfile.mkdtemp(prefix="vid_"), draft=True)
        import outro
        if outro.enabled(): outro.append(dout, S)
        import thumbs; thumbs.posters(S, out)
        n = audio_streams(dout)
        if n > 0 and "--draft-music" not in sys.argv: print(f"ERROR: draft must not contain audio ({n} stream(s))"); sys.exit(1)
    update_state(S["_name"], "draft_silent", draft=dict(mp4=None if "--no-video" in sys.argv else dout, timing=root + ".draft.timing.json", sheet=root + ".draft.sheet.png", seconds=round(total, 1), chars_spent=0, at=time.strftime("%Y-%m-%dT%H:%M:%S")))
    print(f"[draft] {S['_name']}: {total:.1f}s estimated, 0 TTS characters; sheet={root}.draft.sheet.png timing={root}.draft.timing.json" + ("" if "--no-video" in sys.argv else f" video={dout}"))

def main():
    a1 = sys.argv[1]
    if a1 == "--check": return cli_check([x for x in sys.argv[2:] if x.endswith(".json")])
    if a1 == "--still": return cli_still(sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(",")])
    if a1 == "--sheet": return cli_sheet(sys.argv[2], sys.argv[3])
    if a1 == "--voice-sample":   # credit-saving: a new voice may be tried with ONE sentence of < 150 characters
        lang, text = sys.argv[2], sys.argv[3]
        if len(text) >= 150: print("ERROR: voice sample must be < 150 characters (credit-saving protocol)"); sys.exit(2)
        if len(sys.argv) > 4: os.environ["EL_VOICE_" + lang.upper().replace("-", "_")] = sys.argv[4]
        left, limit, used = budget_left()
        if left is not None and len(text) > left: print(f"ERROR: ELEVENLABS BUDGET: {len(text)} needed, {left} left"); sys.exit(3)
        dest = os.path.join(os.path.dirname(__file__), "..", "out", "voice-samples", hashlib.sha1((text + str(sys.argv[4:5])).encode()).hexdigest()[:10] + ".mp3"); eleven(text, lang, dest)
        if not os.path.exists(dest): print("ERROR: sample failed", EL_ERROR); sys.exit(2)
        try:
            import tts; tts._el_add(None, len(text))
        except ImportError: pass
        print("sample:", dest, f"({len(text)} characters)"); return
    if a1 == "--srt": return cli_srt(sys.argv[2], sys.argv[3])
    if a1 == "--strip": return cli_strip(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    if a1 == "--freeze": return cli_freeze(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 10.0, float(sys.argv[4]) if len(sys.argv) > 4 else 6.0)
    if a1 == "--attrib": return cli_attrib([x for x in sys.argv[2:] if x.endswith(".json")])
    if a1 == "--i18n":   # skeleton of a translation file that reuses the base script's visuals: render.py --i18n render/tokens.en.json pt-BR
        base, lang = sys.argv[2], sys.argv[3]; B = json.load(open(base)); keep = ("say", "sub", "caption", "headline", "tone", "tag", "step", "visual")
        out = dict(base=os.path.basename(base), lang=lang, series=B["series"], ep=B["ep"], title=B["title"], steps=B["steps"], voice="TODO",
                   scenes=[{k: sc[k] for k in keep if k in sc} for sc in B["scenes"]])
        dest = os.path.join(os.path.dirname(base), f"{os.path.basename(base).split('.')[0]}.{lang}.v2.json"); json.dump(out, open(dest, "w"), ensure_ascii=False, indent=1); print(dest, "-> translate say/sub/caption/headline and the text values inside visual (keep numbers, kind, icon, color)"); return
    if a1 == "--direct":
        bad, be = cli_direct([x for x in sys.argv[2:] if x.endswith(".json") and not x.endswith("voice.json") and not os.path.basename(x).startswith("_")])
        if be: print(f"{len(be)} BRAND LOGO ERRORS"); sys.exit(1)
        return
    if a1 == "--plan":   # print the variety plan for scripts (no render)
        for p in sys.argv[2:]: S = load_script(p); print(os.path.basename(p), S["_style"])
        return
    src, out = sys.argv[1], sys.argv[2]
    S = load_script(src, dict(theme=opt("--theme"), format=opt("--format"), hook=opt("--hook"), motion=opt("--motion"), transition=opt("--transition"), music=opt("--music")))
    apply_style(S["_style"]); st = S["_style"]; work = tempfile.mkdtemp(prefix="vid_")
    stage = opt("--stage", "final")
    if stage == "draft": return render_draft(S, st, out)   # no TTS at all
    if stage != "final": print("ERROR: --stage must be draft or final"); sys.exit(2)
    if "--estimate-only" not in sys.argv and "--approved" not in sys.argv and os.environ.get("APPROVED_VISUAL") != "true":
        print("ERROR: the final (voiced) stage runs only after the silent draft is approved: pass --approved (or APPROVED_VISUAL=true); use --stage draft first"); sys.exit(2)
    fallback_free, silent_ok = "--fallback-free" in sys.argv, "--silent-ok" in sys.argv
    def die(msg, code=2):
        print("ERROR: " + msg); sys.exit(code)
    need, hits = audio_plan(S); left, limit, used = budget_left(); S["_mode"] = "elevenlabs"
    if "--free-voice" in sys.argv: S["_mode"] = "free"; need = 0   # no ElevenLabs characters are spent
    if need and left is not None and need > left:   # stop BEFORE burning leftover credits on a partial set
        msg = f"ELEVENLABS BUDGET: {need} characters needed for {len(S['scenes']) - hits} uncached scenes, only {left} left this month (used {used} of {limit})"
        if fallback_free: print(f"[audio] {msg} -> free edge-tts voice for the whole video (temporary voice)"); S["_mode"] = "edge"
        else: die(msg + ". Use --fallback-free for a temporary free voice, or wait/raise the budget.", 3)
    if "--estimate-only" in sys.argv:   # no TTS, no render: how many characters would this run spend?
        print(f"[estimate] {S['_name']}: {need} characters to synthesise ({len(S['scenes']) - hits}/{len(S['scenes'])} uncached scenes), cache hits {hits}; ElevenLabs budget left {left} of {limit} (used {used}); tempo x{voice_tempo(S.get('lang')):.2f}")
        S["_mode"] = "estimate"; write_audio_stats(S, out, need, hits, [None] * len(S["scenes"]), [0.0] * len(S["scenes"])); return
    def gen():
        d, wv = [], []
        for i, sc in enumerate(S["scenes"]):
            w = get_audio(i, sc, S, work); wv.append(w); d.append((dur_of(w) if w else est_dur(sc, S.get("lang")) - 0.45) + 0.45)
        return d, wv
    durs, wavs = gen()
    if not all(wavs) and S["_mode"] == "elevenlabs" and fallback_free:   # TTS failed mid-way (quota_exceeded...): redo the whole video with the free voice (one consistent voice)
        print(f"[audio] ElevenLabs failed ({EL_ERROR or 'no audio'}) -> free edge-tts voice for the whole video (temporary voice)"); S["_mode"] = "edge"; S.pop("_align", None); durs, wavs = gen()
    miss = [i for i, w in enumerate(wavs) if not w]
    if miss and not silent_ok:
        why = ("ELEVENLABS QUOTA: " + str(EL_ERROR.get("body", ""))[:300]) if "quota" in json.dumps(EL_ERROR).lower() else (f"ELEVENLABS ERROR {EL_ERROR}" if EL_ERROR else "no voice available (missing key/voice id or empty cache)")
        write_audio_stats(S, out, need, hits, wavs, durs); die(f"AUDIO MISSING for {len(miss)}/{len(wavs)} scenes (first: {miss[:6]}). {why}. Refusing to write a silent video; pass --silent-ok to allow one.", 2)
    if S["_mode"] == "edge":   # label temporary-voice artifacts
        root, ext = os.path.splitext(out); out = root + ".tempvoice" + ext
    write_audio_stats(S, out, need, hits, wavs, durs)
    if "--audio-only" in sys.argv: print("audio ready:", sum(1 for w in wavs if w), "/", len(wavs), f"(mode={S['_mode']})"); return
    have_audio = all(wavs)
    if not have_audio: print("WARNING: no voice available -> silent video with estimated timing (add ElevenLabs mp3s to out/audio/ and re-run)")
    voice = None
    if have_audio:
        lst = open(f"{work}/l.txt", "w")
        for i, w in enumerate(wavs):
            p = f"{work}/p{i:03d}.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", f"apad=whole_dur={durs[i]:.3f}", p], check=True)
            lst.write(f"file '{p}'\n")
        lst.close()
        voice = f"{work}/voice.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/l.txt", "-c", "copy", voice], check=True)
    encode_video(S, st, durs, voice, out, work)
    if have_audio and ("--sound" in sys.argv or os.environ.get("SOUND") == "1"):   # OPT-IN (default off): original music bed + SFX under the voice, docs/SOUND-DESIGN.md
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sound")); import mix as _mix, synth as _syn
        rep = _mix.apply_to_video(out, _mix.events_from_scenes(S["scenes"], scene_timeline(durs)[0]), S.get("lang", "en"), variant=S.get("sound_variant", "a"), seed=_syn.seed_of(S["_name"]) % 1000)
        print(f"[sound] mixed: {rep['final']['lufs']} LUFS, TP {rep['final']['tp']} dBTP, duck {rep['duck_depth_db']} dB, sfx {rep['sfx_count']} (dropped {rep['sfx_dropped']}), min margin {rep['min_margin_db']} dB")
    if S["_mode"] != "estimate": final_checks(out, silent_ok)
    import outro
    if outro.enabled(): outro.append(out, S)   # end card after the last word (picture + soft tail, no TTS)
    import thumbs; thumbs.posters(S, out)
    update_state(S["_name"], "voiced", final=dict(mp4=out, mode=S["_mode"], chars_generated=GEN_CHARS, at=time.strftime("%Y-%m-%dT%H:%M:%S")))



if __name__ == "__main__": main()
