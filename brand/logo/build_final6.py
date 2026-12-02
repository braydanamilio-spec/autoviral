#!/usr/bin/env python3
"""final5: banner/cover on ChatGPT art with the SAME glass tile (+AI/KI/IA) as the avatar; mock channel pages; web og image.
Run: python3 brand/logo/build_final6.py -> brand/final5/<lang>/{yt-banner-2560x1440,fb-cover-1640x624}.png, mocks, compare, og"""
import os
from PIL import Image, ImageDraw, ImageFilter
import build_final2 as F, build_final3 as T, build_final4 as B, build_final5 as A
ROOT = os.path.abspath(os.path.join(F.ROOT, "..", "final5")); os.makedirs(ROOT, exist_ok=True)

def glass_tile(code, margin=0.10):
    """tile from the avatar art (with its monogram), soft-edged so its own rim glow survives on any background"""
    art = A.art_text(code); x0, y0, x1, y1 = B.TB; side = max(x1 - x0, y1 - y0); cx, cy = (x0 + x1)/2, (y0 + y1)/2
    half = side*(1 + 2*margin)/2; box = tuple(int(v) for v in (cx - half, cy - half, cx + half, cy + half))
    t = art.crop(box).convert("RGBA"); n = t.width; k = side/n
    m = Image.new("L", (n, n), 0); inset = n*margin*0.8/(1 + 2*margin)
    ImageDraw.Draw(m).rounded_rectangle([inset, inset, n - inset, n - inset], radius=side*0.30, fill=255); m = m.filter(ImageFilter.GaussianBlur(n*0.035))
    t.putalpha(m); return t, margin

def banner(lang, W, H, sw, sh, crop_y=None, texts=None):
    acc = F.ACC[lang]; im = T.art_bg(W, H, crop_y)
    im.alpha_composite(Image.new("RGBA", (W, H), F.rgb(acc) + (20,))); F.glow(im, W*0.5, H*0.5, sh*1.8, acc, 0.09)
    T.scrim(im, W, H, sw, sh, 0.55)
    F.lockup2(im, W, H, sw, sh, lang, acc, tile=glass_tile(A.MONO[lang]), texts=texts)
    return im

def font(n, b=True): return F.fnt(n, b)
def yt_mock(lang):
    W, H = 1100, 640; im = Image.new("RGB", (W, H), (15, 15, 15)); d = ImageDraw.Draw(im)
    ban = Image.open(os.path.join(ROOT, lang, "yt-banner-2560x1440.png")).convert("RGB").crop((0, 508, 2560, 931)).resize((W, int(423*W/2560))); im.paste(ban, (0, 0))
    av = Image.open(os.path.join(ROOT, lang, "yt-avatar-800.png")).convert("RGB").resize((150, 150), Image.LANCZOS); m = Image.new("L", (600, 600), 0); ImageDraw.Draw(m).ellipse([0, 0, 599, 599], fill=255); m = m.resize((150, 150), Image.LANCZOS)
    y = ban.height + 24; im.paste(av, (40, y), m)
    d.text((220, y + 10), F.NAMES[lang], font=font(40), fill=(255, 255, 255)); d.text((220, y + 62), "@" + {"pt-BR": "iapratica-tech", "en": "aistep-tech", "de": "ki-schritt-tech", "fr": "ia-pasapas-tech", "vi": "aitungbuoc-tech"}[lang] + "  ·  5 videos", font=font(22, False), fill=(170, 170, 170))
    d.rounded_rectangle([220, y + 105, 340, y + 145], radius=20, fill=(255, 255, 255)); d.text((245, y + 113), "Subscribe", font=font(20), fill=(15, 15, 15))
    for i, t in enumerate(("Home", "Videos", "Shorts", "About")): d.text((40 + i*120, y + 175), t, font=font(22), fill=(255, 255, 255) if i == 0 else (170, 170, 170))
    # small avatar in feed (48px)
    av2 = Image.open(os.path.join(ROOT, lang, "yt-avatar-800.png")).convert("RGB").resize((48, 48), Image.LANCZOS); m2 = m.resize((48, 48)); im.paste(av2, (40, H - 80), m2); d.text((100, H - 74), F.NAMES[lang] + " · feed / comment size (48px)", font=font(20, False), fill=(200, 200, 200))
    return im

def fb_mock(lang):
    W, H = 1000, 780; im = Image.new("RGB", (W, H), (24, 25, 26)); d = ImageDraw.Draw(im)
    cov = Image.open(os.path.join(ROOT, lang, "fb-cover-1640x624.png")).convert("RGB").resize((940, int(624*940/1640))); im.paste(cov, (30, 20))
    av = Image.open(os.path.join(ROOT, lang, "fb-avatar-1080.png")).convert("RGB").resize((190, 190), Image.LANCZOS); m = Image.new("L", (760, 760), 0); ImageDraw.Draw(m).ellipse([0, 0, 759, 759], fill=255); m = m.resize((190, 190), Image.LANCZOS)
    ring = Image.new("RGB", (206, 206), (24, 25, 26)); rm = Image.new("L", (824, 824), 0); ImageDraw.Draw(rm).ellipse([0, 0, 823, 823], fill=255); rm = rm.resize((206, 206), Image.LANCZOS)
    ay = 20 + cov.height - 95; im.paste(ring, (62, ay - 8), rm); im.paste(av, (70, ay), m)
    d.text((290, ay + 110), F.NAMES[lang], font=font(38), fill=(228, 230, 235)); d.text((290, ay + 158), "Education website · " + F.LANGNAME[lang].title(), font=font(22, False), fill=(176, 179, 184))
    # mobile crop strip (centre 1109x624 of cover -> 360px wide)
    mob = Image.open(os.path.join(ROOT, lang, "fb-cover-1640x624.png")).convert("RGB").crop((265, 0, 1374, 624)).resize((360, 203)); im.paste(mob, (30, 540)); d.text((410, 550), "mobile crop (centre 1109 px)", font=font(20, False), fill=(176, 179, 184))
    return im

def main():
    for lang in F.NAMES:
        d = os.path.join(ROOT, lang); os.makedirs(d, exist_ok=True)
        banner(lang, 2560, 1440, 1546, 423).convert("RGB").save(os.path.join(d, "yt-banner-2560x1440.png"), optimize=True)
        banner(lang, 1640, 624, 1000, 400, crop_y=100).convert("RGB").save(os.path.join(d, "fb-cover-1640x624.png"), optimize=True)
        for nm in ("yt-avatar-800.png", "fb-avatar-1080.png"): Image.open(os.path.join(ROOT, "..", "final4", lang, nm)).save(os.path.join(d, nm))
    # og image for the web hub (replaces the flat-logo version)
    og = banner("en", 1200, 630, 1100, 420, crop_y=60, texts=("AI Step Guide", "Learn AI tools, one step at a time", "AISTEPGUIDE.COM", ["Tokens", "Agents", "RAG", "Prompts"]))
    og.convert("RGB").save(os.path.join(ROOT, "og-default.png"), optimize=True); og.crop((0, 15, 1200, 615)).convert("RGB").resize((1200, 600)).save(os.path.join(ROOT, "twitter-card.png"), optimize=True)
    # mocks + before/after
    for lang in ("vi", "en"):
        yt_mock(lang).save(os.path.join(ROOT, "mock-youtube-%s.png" % lang)); fb_mock(lang).save(os.path.join(ROOT, "mock-facebook-%s.png" % lang))
    sh = Image.new("RGB", (2000, 1700), (24, 28, 44)); dd = ImageDraw.Draw(sh)
    dd.text((20, 8), "BEFORE (final2: flat logo)", font=font(28), fill=(244, 247, 251)); dd.text((1010, 8), "AFTER (final5: glass tile)", font=font(28), fill=(244, 247, 251))
    for i, l in enumerate(("vi", "de")):
        sh.paste(Image.open(os.path.join(F.ROOT, l, "yt-banner-2560x1440.png")).convert("RGB").resize((980, 551), Image.LANCZOS), (10, 45 + i*580)); sh.paste(Image.open(os.path.join(ROOT, l, "yt-banner-2560x1440.png")).convert("RGB").resize((980, 551), Image.LANCZOS), (1010, 45 + i*580))
    for i, l in enumerate(("fr", "pt-BR")):
        sh.paste(Image.open(os.path.join(F.ROOT, l, "fb-cover-1640x624.png")).convert("RGB").resize((980, 373), Image.LANCZOS), (10, 1205 + (i//2)*0)) if i == 0 else None
    sh.paste(Image.open(os.path.join(ROOT, "fr", "fb-cover-1640x624.png")).convert("RGB").resize((980, 373), Image.LANCZOS), (1010, 1205))
    sh.paste(Image.open(os.path.join(ROOT, "og-default.png")).convert("RGB").resize((600, 315)), (10, 1590 - 0)) if False else None
    sh.save(os.path.join(ROOT, "compare-before-after.png")); print("ok")
if __name__ == "__main__": main()
