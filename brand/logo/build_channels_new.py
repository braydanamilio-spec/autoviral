#!/usr/bin/env python3
"""Kit for the NEW channels (es, id, hi, ja), same design as the live final5 set.
Run (macOS): python3 brand/logo/build_channels_new.py -> brand/final5/<lang>/ + brand/final5/preview-new.png
hi/ja text is shaped by CoreText (shape_text.swift, compiled into $TMPDIR)."""
import os, subprocess, tempfile
from PIL import Image, ImageDraw
import build_final2 as F, build_final4 as B, build_final5 as A
import build_final6 as K

NEW = ["es", "id", "hi", "ja"]
F.NAMES.update({"es": "Aprende IA Paso a Paso", "id": "AI Bertahap", "hi": "AI क़दम-दर-क़दम", "ja": "一歩ずつAI"})
F.TAGS.update({"es": "La IA explicada en 60 segundos", "id": "AI dijelaskan dalam 60 detik", "hi": "60 सेकंड में AI को समझें", "ja": "60秒でわかるAI解説"})
F.LANGNAME.update({"es": "ESPAÑOL", "id": "BAHASA INDONESIA", "hi": "हिन्दी", "ja": "日本語"})
F.TOPICS.update({"es": ["Tokens", "Agentes", "RAG", "Prompts"], "id": ["Token", "Agen", "RAG", "Prompt"],
                 "hi": ["टोकन", "एजेंट", "RAG", "प्रॉम्प्ट"], "ja": ["トークン", "エージェント", "RAG", "プロンプト"]})
F.CODES.update({"es": "ES", "id": "ID", "hi": "HI", "ja": "JA"})
F.ACC.update({"es": "#f87171", "id": "#2dd4bf", "hi": "#f472b6", "ja": "#a3e635"})
F.SUB["es"] = 1.4
A.MONO.update({"es": "IA", "id": "AI", "hi": "AI", "ja": "AI"})

# ---------- shaped fonts for non-Latin scripts ----------
SYS_FNT, SYS_TEXT, SYS_LEN = F.fnt, ImageDraw.ImageDraw.text, ImageDraw.ImageDraw.textlength
FACES = {"hi": ("KohinoorDevanagari-Semibold", "KohinoorDevanagari-Regular"), "ja": ("HiraginoSans-W7", "HiraginoSans-W4")}
TMP = tempfile.mkdtemp()
BIN = os.path.join(TMP, "shape")
PROC = None
CACHE = {}

class Shaped:
    def __init__(self, size, face): self.size, self.face = max(8, int(size)), face
    def run(self, text):
        key = (self.size, self.face, text)
        if key not in CACHE:
            png = os.path.join(TMP, "%d.png" % len(CACHE))
            PROC.stdin.write("%d\t%s\t%s\t%s\n" % (self.size, self.face, png, text)); PROC.stdin.flush()
            v = PROC.stdout.readline().split()
            CACHE[key] = (tuple(int(x) for x in v[:4]), float(v[4]), Image.open(png).getchannel("A").copy())
        return CACHE[key]
    def getbbox(self, text, *a, **k): return self.run(text)[0]

def _text(self, xy, text, fill=None, font=None, *a, **k):
    if not isinstance(font, Shaped): return SYS_TEXT(self, xy, text, fill, font, *a, **k)
    box, _, mask = font.run(text)
    self.bitmap((int(round(xy[0])) + box[0], int(round(xy[1])) + box[1]), mask, fill=fill)

def _len(self, text, font=None, *a, **k):
    return font.run(text)[1] if isinstance(font, Shaped) else SYS_LEN(self, text, font, *a, **k)

ImageDraw.ImageDraw.text, ImageDraw.ImageDraw.textlength = _text, _len

def use_font(lang):
    F.fnt = (lambda s, b=True: Shaped(s, FACES[lang][0 if b else 1])) if lang in FACES else SYS_FNT

def watermark(lang, S=300):
    """glass tile with monogram, transparent corners (YouTube video watermark)"""
    B.ART = A.art_text(A.MONO[lang])
    return B.tile_icon(S)

def main():
    global PROC
    subprocess.run(["swiftc", "-O", "-module-cache-path", os.path.join(TMP, "mc"), os.path.join(os.path.dirname(os.path.abspath(__file__)), "shape_text.swift"), "-o", BIN], check=True)
    PROC = subprocess.Popen([BIN], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8")
    out = os.path.join(K.ROOT)
    for lang in NEW:
        d = os.path.join(out, lang); os.makedirs(d, exist_ok=True)
        use_font("en")  # avatar badge and watermark are Latin
        B.ART = A.art_text(A.MONO[lang])
        for S, nm in ((800, "yt-avatar-800"), (1080, "fb-avatar-1080")):
            B.avatar(lang, S).convert("RGB").save(os.path.join(d, nm + ".png"), optimize=True)
        watermark(lang).save(os.path.join(d, "yt-watermark-300.png"), optimize=True)
        use_font(lang)
        K.banner(lang, 2560, 1440, 1546, 423).convert("RGB").save(os.path.join(d, "yt-banner-2560x1440.png"), optimize=True)
        K.banner(lang, 1640, 624, 1000, 400, crop_y=100).convert("RGB").save(os.path.join(d, "fb-cover-1640x624.png"), optimize=True)
    PROC.stdin.close()
    # review sheet: full banner (red = safe area), FB cover (red = mobile crop), avatar circle, watermark
    sheet = Image.new("RGB", (1900, 4 * 400), (24, 28, 44))
    for i, lang in enumerate(NEW):
        d = os.path.join(out, lang); y = i * 400 + 20
        b = Image.open(os.path.join(d, "yt-banner-2560x1440.png")).resize((640, 360), Image.LANCZOS)
        ImageDraw.Draw(b).rectangle([507 / 4, 508 / 4, 2053 / 4, 931 / 4], outline=(255, 60, 60)); sheet.paste(b, (20, y))
        c = Image.open(os.path.join(d, "fb-cover-1640x624.png")).resize((820, 312), Image.LANCZOS)
        ImageDraw.Draw(c).rectangle([265 / 2, 0, 1374 / 2, 311], outline=(255, 60, 60)); sheet.paste(c, (680, y))
        av = Image.open(os.path.join(d, "yt-avatar-800.png")).resize((220, 220), Image.LANCZOS)
        m = Image.new("L", (220, 220), 0); ImageDraw.Draw(m).ellipse([0, 0, 219, 219], fill=255); sheet.paste(av, (1520, y), m)
        w = Image.open(os.path.join(d, "yt-watermark-300.png")).resize((100, 100), Image.LANCZOS); sheet.paste(w, (1770, y + 60), w)
    sheet.save(os.path.join(out, "preview-new.png"), optimize=True); print("ok")

if __name__ == "__main__": main()
