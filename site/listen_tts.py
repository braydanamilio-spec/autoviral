#!/usr/bin/env python3
"""Pre-render the "Listen" natural voice for site pages (runs on CI only: heavy TTS models).

Voices = the channels' approved voices via render/tts.py: en Kokoro am_puck, vi VieNeu, pt/de/fr Qwen3 clone,
other languages edge-tts neural voices.

For every page: read the BUILT html (same blocks the browser player reads), voice it sentence by sentence,
measure each sentence's exact duration while joining, write
  out/listen/<lang>-<slug>.mp3          (uploaded to the GitHub release "listen-audio"; never committed, never on Firebase)
  site/listen_audio/<lang>/<slug>.json  (committed; the build adds data-audio/data-timing to the page's Listen button)
JSON: {"v":1,"lang","src","dur","voice","blocks":[{"k":key,"s":start,"e":end,"t":[[s,e],...per sentence]}],"words"?:[[w,s,e],...]}

Usage: python3 site/listen_tts.py --pub site/public --lang vi --ids agents,tokens [--words] [--release-url URL]
"""
import argparse, asyncio, hashlib, html, json, os, re, subprocess, sys, time
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(REPO, "render"))
import loud       # two-pass loudness (render/loud.py)
import textnorm   # spoken form of numbers, prices, dates, units, URLs, versions (render/textnorm.py); the page text itself is not changed

# site lang -> tts.CHAINS key. en vi pt de fr = owner-approved; es id hi ja it ko ru tr ar = proposed, render only after approval; th has no free commercial voice
LOCAL_LANG = {"en": "en", "vi": "vi", "pt": "pt-BR", "de": "de", "fr": "fr", "es": "es", "id": "id", "hi": "hi", "ja": "ja", "it": "it", "ko": "ko", "ru": "ru", "tr": "tr", "ar": "ar"}
EDGE = {"es": "es-ES-AlvaroNeural", "id": "id-ID-ArdiNeural", "hi": "hi-IN-MadhurNeural", "ja": "ja-JP-KeitaNeural", "ko": "ko-KR-InJoonNeural",
        "ru": "ru-RU-DmitryNeural", "tr": "tr-TR-AhmetNeural", "it": "it-IT-DiegoNeural", "ar": "ar-SA-HamedNeural", "th": "th-TH-NiwatNeural"}
# Microsoft neural voices (edge-tts, free): ONE request per article -> one continuous stream (no sentence joins) + word boundaries
EDGE_ALL = {"vi": "vi-VN-HoaiMyNeural", "en": "en-US-AndrewNeural", "pt": "pt-BR-AntonioNeural", "de": "de-DE-ConradNeural", "fr": "fr-FR-HenriNeural",
            "es": "es-ES-AlvaroNeural", "id": "id-ID-ArdiNeural", "hi": "hi-IN-MadhurNeural", "ja": "ja-JP-KeitaNeural", "ko": "ko-KR-InJoonNeural",
            "ru": "ru-RU-SvetlanaNeural", "tr": "tr-TR-AhmetNeural", "it": "it-IT-DiegoNeural", "ar": "ar-SA-HamedNeural", "th": "th-TH-NiwatNeural"}
STR = json.load(open(os.path.join(ROOT, "listen_i18n.json"), encoding="utf-8"))
CJK = ("ja", "ko", "zh", "th")
BLOCK = {"h1", "h2", "h3", "h4", "p", "li", "blockquote", "pre", "table", "dt", "dd", "summary"}
SKIPCLS = {"crumbs", "badge", "kbbtn", "nx", "share", "printbar", "btns", "dl", "toc", "listen", "adslot", "consent"}
SKIPTAG = {"nav", "script", "style", "noscript", "figure", "img", "svg", "button", "aside", "form"}
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "col", "area", "base", "embed", "param", "track"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    def text(self):
        return "".join(k if isinstance(k, str) else k.text() for k in self.kids)

    def cls(self):
        return set((self.attrs.get("class") or "").split())

    def walk(self):
        for k in self.kids:
            if not isinstance(k, str):
                yield k
                yield from k.walk()


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [], None); self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur); self.cur.kids.append(n)
        if tag not in VOID: self.cur = n

    def handle_endtag(self, tag):
        c = self.cur
        while c is not self.root and c.tag != tag: c = c.parent
        if c is not self.root: self.cur = c.parent

    def handle_data(self, d):
        self.cur.kids.append(d)


def anc(n):
    p = n.parent
    while p is not None:
        yield p; p = p.parent


def skipped(n):
    for a in [n] + list(anc(n)):
        if a.tag in SKIPTAG or (a.cls() & SKIPCLS): return True
    return False


ABBR = r"(?:mr|mrs|ms|dr|prof|sr|sra|srta|dra|jr|vs|fig|inc|ltd|approx|dept|sgt)"
SOFT = 180   # a sentence longer than this is cut at the last comma / semicolon (60..SOFT); the player does the same (listen.js split)


def split(s, lang):
    """Same sentence split as static/listen.js (keep the two identical: the player maps clips to sentences by index)."""
    s = re.sub(r"\s+", " ", s).strip()
    if not s: return []
    pat = r"[^。！？!?．.]+[。！？!?．.]*[」』）)]*\s*" if lang in CJK else r"[^.!?…]+(?:[.!?…]+[\"'”’)\]]*)?\s*"
    out = [m.group(0) for m in re.finditer(pat, s) if m.group(0).strip()] or [s]
    if lang not in CJK:      # no cut after "U.S." / "e.g." (when a lowercase word or digit follows) or "Dr." / "Mr." / "vs."
        merged = []
        i = 0
        while i < len(out):
            x = out[i]
            while i + 1 < len(out) and (
                    (re.search(r"(?:^|[\s(])[^\W\d_]\.\s*$", x) and re.match(r"[^\W\d_]\.", out[i + 1]))
                    or (re.search(r"(?:[^\W\d_]\.){2,}\s*$", x) and (out[i + 1][:1].islower() or out[i + 1][:1].isdigit()))
                    or re.search(r"(?:^|[\s(])" + ABBR + r"\.\s*$", x, re.I)):
                i += 1; x += out[i]
            merged.append(x); i += 1
        out = merged
    res = []
    for x in out:
        while len(x) > SOFT:
            cut = max(x.rfind(", ", 60, SOFT), x.rfind("; ", 60, SOFT))
            if cut >= 0: cut += 1
            elif len(x) > 220:
                cut = x.rfind(" ", 0, 200); cut = 200 if cut < 60 else cut
            else: break
            res.append(x[:cut]); x = x[cut:]
        if x.strip(): res.append(x)
    return [r.strip() for r in res]


def spoken_units(sents, txt):
    """[(text to voice, [original sentences])]: split() also cuts inside "2.00" / "v1.5", so glue back pieces that touch in the
    source text, and pieces with nothing to pronounce. The player's sentence count stays the same."""
    flat = re.sub(r"\s+", " ", txt)
    out = []
    for s in sents:
        if out and (not re.search(r"[^\W\d_]", s) and len(s) < 6 or re.search(r"\d\.$", out[-1][0]) and s[:1].isdigit() and out[-1][0] + s[:12] in flat):
            glue = "" if out[-1][0] + s[:12] in flat else " "
            out[-1] = (out[-1][0] + glue + s, out[-1][1] + [s])
        else:
            out.append((s, [s]))
    return out


def key(s):
    return re.sub(r"[\W_]+", "", s.lower())[:40]


def blocks_of(page_html, lang):
    t = Tree(); t.feed(page_html)
    allnodes = list(t.root.walk())
    roots = [n for n in allnodes if "data-listen" in n.attrs and n.tag != "button"]
    if not roots: roots = [n for n in allnodes if n.tag == "article" and "post" in n.cls()][:1]
    main = [n for n in allnodes if n.tag == "main"][:1]
    out = []
    h1 = next((n for n in (main[0].walk() if main else []) if n.tag == "h1"), None)
    inroot = lambda n: any(r is n or r in anc(n) for r in roots)
    if h1 is not None and not inroot(h1) and h1.text().strip():
        out.append(("h1", h1.text().strip()))
    st = STR.get(lang, STR["en"])
    for r in roots:
        for n in r.walk():
            if n.tag not in BLOCK or skipped(n): continue
            A = list(anc(n)); tags = {a.tag for a in A}
            if n.tag == "li" and any(k.tag in ("p", "li") for k in n.walk()): continue
            if n.tag == "p" and (tags & {"li", "blockquote", "td", "th", "dd"}): continue
            if n.tag in ("li", "dd", "dt", "blockquote") and "table" in tags: continue
            if "pre" in tags: continue
            if n.tag == "pre": out.append(("pre", st["code"])); continue
            if n.tag == "table":
                cap = next((k for k in n.walk() if k.tag == "caption"), None)
                out.append(("table", (cap.text().strip() if cap else "") or st["table"])); continue
            txt = n.text()
            if txt.strip(): out.append((n.tag, txt))
    return out


def ffdur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", p], capture_output=True, text=True, check=True).stdout.strip())


def norm_mp3(src, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", loud.filter_chain(["-i", src]), "-ar", "24000", "-ac", "1", "-b:a", "48k", dst], check=True)


def speakable(blocks, lang):
    """[(block_index, sentence)] in reading order; headings/list items get a full stop so the voice pauses."""
    out = []
    for bi, (tag, txt) in enumerate(blocks):
        sents = split(txt, lang) if tag not in ("pre", "table") else [txt.strip()]
        for k, x in enumerate(sents):
            x = textnorm.normalize(x, lang) if tag not in ("pre", "table") else x
            if k == len(sents) - 1 and not re.search(r"[.!?…。！？:;]$", x): x += "。" if lang in ("ja",) else "."
            out.append((bi, x))
    return out


# ru: Dmitry is refused by the service from CI (ConnectionClosedBeforeAudio on every request, 2026-12-03) -> Svetlana primary
EDGE_FALLBACK = {"hi": "hi-IN-SwaraNeural", "ru": "ru-RU-DmitryNeural", "vi": "vi-VN-NamMinhNeural", "en": "en-US-AriaNeural",
                 "pt": "pt-BR-FranciscaNeural", "de": "de-DE-KatjaNeural", "fr": "fr-FR-DeniseNeural", "es": "es-ES-ElviraNeural",
                 "id": "id-ID-GadisNeural", "ja": "ja-JP-NanamiNeural", "ko": "ko-KR-SunHiNeural", "tr": "tr-TR-EmelNeural",
                 "it": "it-IT-ElsaNeural", "ar": "ar-SA-ZariyahNeural", "th": "th-TH-PremwadeeNeural"}
CHUNK_CHARS = 1500     # one edge-tts request per <= 1500 chars (block-aligned): long single requests get dropped (ConnectionClosedBeforeAudio)
BACKOFF = (2, 5, 10, 20, 30)


def edge_one(text, voice, dest, tries=len(BACKOFF) + 1):
    """One edge-tts request -> mp3 + [(word, start_s, end_s)]; retried with exponential backoff (2 -> 30 s)."""
    import edge_tts
    async def go():
        try: c = edge_tts.Communicate(text, voice, boundary="WordBoundary")
        except TypeError: c = edge_tts.Communicate(text, voice)
        ws = []
        with open(dest, "wb") as f:
            async for ch in c.stream():
                if ch["type"] == "audio": f.write(ch["data"])
                elif ch["type"] == "WordBoundary": ws.append((ch["text"], ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7))
        return ws
    last = None
    for a in range(tries):
        try:
            ws = asyncio.run(go())
            if os.path.getsize(dest) > 1000 and ws: return ws
            last = "empty audio"
        except Exception as e: last = e
        if a < tries - 1:
            print("[edge] retry %d (%s): %r" % (a + 1, voice, last)[:200]); time.sleep(BACKOFF[min(a, len(BACKOFF) - 1)])
    raise SystemExit("edge-tts failed (%s): %r" % (voice, last))


def chunks_of(sp, limit=CHUNK_CHARS):
    """[[(block, sentence), ...], ...]: consecutive sentences up to `limit` chars, cut at block boundaries when possible."""
    out, cur, n = [], [], 0
    for i, (bi, x) in enumerate(sp):
        cur.append((bi, x)); n += len(x) + 1
        nxt = sp[i + 1][0] if i + 1 < len(sp) else None
        if n >= limit or (n >= limit * 0.6 and nxt != bi):
            out.append(cur); cur, n = [], 0
    if cur: out.append(cur)
    return out


def align(sp, ws, total):
    """sentence (start, end) from word boundaries: walk the joined text, match each spoken word in order."""
    text, starts, pos = "", [], []
    for _, x in sp:
        starts.append(len(text)); text += x + " "
    p = 0
    for w, a, b in ws:
        w2 = w.strip()
        k = text.find(w2, p) if w2 else -1
        if k < 0 or k - p > 400: continue
        pos.append((k, a, b)); p = k + len(w2)
    res = []
    for i, st in enumerate(starts):
        en = starts[i + 1] if i + 1 < len(starts) else len(text) + 1
        inn = [(a, b) for k, a, b in pos if st <= k < en]
        res.append([inn[0][0], inn[-1][1]] if inn else None)
    for i in range(len(res)):   # sentences with no matched word: squeeze between neighbours
        if res[i] is None:
            prv = next((res[j][1] for j in range(i - 1, -1, -1) if res[j]), 0.0)
            nxt = next((res[j][0] for j in range(i + 1, len(res)) if res[j]), total)
            res[i] = [prv, max(prv, nxt)]
    return res, [[w, round(a, 2), round(b, 2)] for w, a, b in ws]


CHUNK_GAP = 0.3


def edge_article(sp, voice, cache, tag):
    """all chunks with ONE voice -> (wav path, words with absolute times); raises SystemExit if a chunk keeps failing."""
    parts, ws, t = [], [], 0.0
    gap = os.path.join(cache, "cgap.wav")
    if not os.path.exists(gap):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(CHUNK_GAP), gap], check=True)
    for ci, ch in enumerate(chunks_of(sp)):
        raw = os.path.join(cache, "%s-c%03d.mp3" % (tag, ci)); wav = raw[:-4] + ".wav"
        cw = edge_one(" ".join(x for _, x in ch), voice, raw)
        # 6 ms fade in/out at the chunk edges -> no clicks at the joins
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "afade=t=in:d=0.006,areverse,afade=t=in:d=0.006,areverse",
                        "-ar", "24000", "-ac", "1", wav], check=True); os.remove(raw)
        if ci: parts.append(gap); t += CHUNK_GAP
        ws += [(w, a + t, b + t) for w, a, b in cw]; parts.append(wav); t += ffdur(wav)
    lst = os.path.join(cache, tag + ".txt"); out = os.path.join(cache, tag + ".wav")
    open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(p) for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, out], check=True)
    for p in parts:
        if p != gap and os.path.exists(p): os.remove(p)
    return out, ws


def voice_page_edge(page, lang, slug, outdir, cache, voice):
    """block-aligned <= 1500-char requests (retried), joined gapless; if the voice keeps failing, the whole article is redone
    with the same language's fallback voice (one voice per article)."""
    blocks = blocks_of(open(page, encoding="utf-8").read(), lang)
    if not blocks: return None
    sp = speakable(blocks, lang)
    os.makedirs(cache, exist_ok=True); os.makedirs(outdir, exist_ok=True)
    tag = "%s-%s" % (lang, slug); used = voice
    try:
        wav, ws = edge_article(sp, voice, cache, tag)
    except SystemExit as e:
        fb = EDGE_FALLBACK.get(lang)
        if not fb or fb == voice: raise
        print("[edge] %s: primary voice failed (%s) -> fallback %s" % (tag, e, fb))
        used = fb; wav, ws = edge_article(sp, fb, cache, tag)
    mp3 = os.path.join(outdir, "%s-%s.mp3" % (lang, slug)); norm_mp3(wav, mp3); os.remove(wav)
    dur = ffdur(mp3); times, words = align(sp, ws, dur)
    meta = []
    for bi, (tag_, txt) in enumerate(blocks):
        tt = [[round(times[i][0], 2), round(times[i][1], 2)] for i, (b, _) in enumerate(sp) if b == bi]
        if tt: meta.append({"k": key(txt), "s": tt[0][0], "e": tt[-1][1], "t": tt})
    return mp3, {"v": 1, "lang": lang, "dur": round(dur, 2), "voice": "edge:" + used, "blocks": meta, "words": words}


def render_params():
    """everything besides the text that changes how the audio sounds: a change here must re-voice every page (hash cache)."""
    g = globals()
    return json.dumps({k: g.get(k) for k in ("CHUNK_CHARS", "CHUNK_GAP", "SENT_GAP", "Q_GAP", "BLOCK_GAP", "HEAD_GAP", "SOFT", "ABBR", "TRIM", "EDGE_FALLBACK")}
    | {"textnorm": textnorm.VERSION}, sort_keys=True, default=str)


def text_hash(page, lang, voice):
    blocks = blocks_of(open(page, encoding="utf-8").read(), lang)
    return hashlib.sha1((voice + "\n" + render_params() + "\n" + "\n".join(t for _, t in blocks)).encode()).hexdigest()[:16]


SENT_GAP, Q_GAP, BLOCK_GAP, HEAD_GAP = 0.25, 0.45, 0.6, 0.8   # pauses (s): after a sentence / after "?" or ":" / between paragraphs / after a heading
# per sentence: trim the model's leading/trailing silence, 8 ms fade-in / 12 ms fade-out (no clicks at the joins), 24 kHz mono
TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,afade=t=in:d=0.008,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,afade=t=in:d=0.012,areverse")


def voice_page(page, lang, slug, outdir, cache, words):
    """channel voice (vi VieNeu, en Kokoro, ...) sentence by sentence, joined into ONE continuous file: trimmed silences,
    short natural pauses, faded edges, two-pass loudnorm at the end. Sentence timings are exact (measured while joining)."""
    import tts
    os.environ.setdefault("TTS_NO_ELEVENLABS", "1")
    blocks = blocks_of(open(page, encoding="utf-8").read(), lang)
    if not blocks: return None
    os.makedirs(cache, exist_ok=True)
    gaps = {}
    for g in (SENT_GAP, Q_GAP, BLOCK_GAP, HEAD_GAP):
        gaps[g] = os.path.join(cache, "gap%03d.wav" % round(g * 100))
        if not os.path.exists(gaps[g]):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(g), gaps[g]], check=True)
    parts, meta, t, used, tmp = [], [], 0.0, set(), []
    for bi, (tag, txt) in enumerate(blocks):
        sents = split(txt, lang) if tag not in ("pre", "table") else [txt]
        if bi:
            g = HEAD_GAP if blocks[bi - 1][0] in ("h1", "h2", "h3", "h4") else BLOCK_GAP
            parts.append(gaps[g]); t += g
        b = {"k": key(txt), "t": []}; prev_s = ""
        for si, (s, orig) in enumerate(spoken_units(sents, txt)):
            if lang in LOCAL_LANG:
                mp3, u = tts.synth(textnorm.normalize(s, lang), LOCAL_LANG[lang], "auto", cache, tier="volume", strict=True)   # strict: never a silent switch to another voice
            else:
                raise SystemExit("no licensed local voice for %s (edge-tts is not a default)" % lang)
            if not mp3: raise SystemExit("TTS failed for %s/%s: %r" % (lang, slug, s[:60]))
            used.add(u)
            if si:
                g = Q_GAP if prev_s.rstrip()[-1:] in "?:？：" else SENT_GAP
                parts.append(gaps[g]); t += g
            prev_s = s
            wav = os.path.join(cache, "w%05d.wav" % len(tmp))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", TRIM, "-ar", "24000", "-ac", "1", wav], check=True)
            if ffdur(wav) < 0.15:     # trim ate a very short/quiet sentence: keep it untrimmed
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ar", "24000", "-ac", "1", wav], check=True)
            d = ffdur(wav); parts.append(wav); tmp.append(wav)
            total = sum(len(o) for o in orig) or 1
            for o in orig:   # one clip may carry several of the player's sentences: share its time by length
                part = d * len(o) / total
                b["t"].append([round(t, 2), round(t + part, 2)]); t += part
        b["s"], b["e"] = b["t"][0][0], b["t"][-1][1]; meta.append(b)
    os.makedirs(outdir, exist_ok=True)
    lst = os.path.join(cache, "concat.txt")
    open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(p) for p in parts))
    mp3 = os.path.join(outdir, "%s-%s.mp3" % (lang, slug))
    # all parts are 24 kHz mono PCM -> sample-exact concat; loudnorm in linear mode keeps the measured timings valid
    cat = ["-f", "concat", "-safe", "0", "-i", lst]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *cat, "-af", loud.filter_chain(cat),
                    "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
    doc = {"v": 1, "lang": lang, "dur": round(ffdur(mp3), 2), "voice": "+".join(sorted(used)), "blocks": meta}
    if words:     # optional, repo only (the site highlights by sentence, whose timings above are exact)
        try:
            full = " ".join(txt for _, txt in blocks)
            doc["words"] = [[w, round(s, 2), round(e, 2)] for w, s, e in tts.word_times(mp3, LOCAL_LANG.get(lang, lang), full)]
        except Exception as e:
            print("[listen] word timings skipped:", repr(e)[:200])
    for p in tmp:
        if os.path.exists(p): os.remove(p)
    return mp3, doc


AB_LOCAL = {"vieneu": ("vi",), "kokoro": ("en", "pt", "fr", "es", "hi", "ja", "it"), "supertonic": ("id", "ko", "ru", "tr", "ar"), "qwen3clone": ("pt", "de", "fr"), "piper": ("vi", "en", "pt", "de", "fr")}


def ab_expand(lang, voices):
    """drop voices of other languages (one --ab list serves every matrix job); "vieneu:all" = every preset voice."""
    import tts
    out = []
    for v in voices:
        eng, _, sub_voice = v.partition(":")
        if eng in AB_LOCAL:
            if lang not in AB_LOCAL[eng]: continue
            if eng == "kokoro" and sub_voice and sub_voice[0] not in {"en": "ab", "es": "e", "fr": "f", "hi": "h", "it": "i", "ja": "j", "pt": "p"}[lang]: continue   # voice prefix = language
        elif not v.startswith(lang + "-"): continue      # an edge voice name
        if eng == "vieneu" and sub_voice == "all":
            from vieneu import Vieneu
            names = [x[0] if isinstance(x, (list, tuple)) else str(x) for x in Vieneu().list_preset_voices()]
            out += ["vieneu:" + n for n in names if tts._ascii(n.split("(")[0]) not in {tts._ascii(b) for b in tts.BANNED_VOICES} and not any(tts._ascii(b) in tts._ascii(n) for b in tts.BANNED_VOICES)]
        else: out.append(v)
    return out


def ab_samples(page, lang, slug, voices, secs=30):
    """same opening (~30 s) of one article in several voices, loudness-normalised, for the owner to pick."""
    import tts
    blocks = blocks_of(open(page, encoding="utf-8").read(), lang); sp = speakable(blocks, lang)
    cps = 6.5 if lang in CJK else 14.5; text = ""
    for _, x in sp:
        if len(text) > secs * cps: break
        text += x + " "
    od = os.path.join(REPO, "out", "listen-ab"); os.makedirs(od, exist_ok=True); cache = os.path.join(REPO, "out", "listen-cache", "ab")
    os.makedirs(cache, exist_ok=True); open(os.path.join(od, "%s-text.txt" % lang), "w", encoding="utf-8").write(text)
    for v in ab_expand(lang, voices):
        eng, _, sub_voice = v.partition(":")
        name = re.sub(r"[\W_]+", "-", re.sub(r"^[a-z]{2}-[A-Z]{2}-|Neural$", "", v)).strip("-").lower(); raw = os.path.join(cache, name + ".raw.mp3")
        if eng in AB_LOCAL:
            parts = []
            for _, x in sp:
                if sum(len(y) for y in parts) > secs * cps: break
                parts.append(x)
            wavs = []
            for i, x in enumerate(parts):
                m, _ = tts.synth(x, LOCAL_LANG[lang], eng, cache, tier="volume", strict=True, voice=sub_voice or None)
                if not m: raise SystemExit("%s failed" % v)
                w = os.path.join(cache, "%s%03d.wav" % (name, i)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", m, "-ar", "24000", "-ac", "1", w], check=True); wavs.append(w)
            lst = os.path.join(cache, name + ".txt"); open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(w) for w in wavs))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, raw], check=True)
        else:
            edge_one(text, v, raw)
        dst = os.path.join(od, "%s-%s-%s.mp3" % (lang, slug, name)); norm_mp3(raw, dst); print("ab sample:", dst, "%.1fs" % ffdur(dst))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pub", default=os.path.join(ROOT, "public"))
    ap.add_argument("--lang", required=True)
    ap.add_argument("--kind", default="guides", choices=["guides", "resources"], help="guides = content/<lang>/articles; resources = content/<lang>/resources (cheat sheets, checklists). Resource files are named res-<slug>.")
    ap.add_argument("--ids", required=True, help="comma list of article ids or slugs")
    ap.add_argument("--out", default=os.path.join(REPO, "out", "listen"))
    ap.add_argument("--words", action="store_true")
    ap.add_argument("--shard", default="0/1", help="i/n: this job voices every n-th matching article, starting at i")
    ap.add_argument("--engine", default="auto", help="auto = local voices (render/tts.py) | edge = unofficial Microsoft endpoint (no licence grant), opt-in only")
    ap.add_argument("--voice", default="", help="edge voice override, e.g. vi-VN-NamMinhNeural")
    ap.add_argument("--ab", default="", help="A/B: write ~30 s samples of the first article for these comma voices (edge names or 'vieneu') to out/listen-ab")
    ap.add_argument("--release-url", default="https://github.com/braydanamilio-spec/autoviral/releases/download/listen-audio")
    a = ap.parse_args()
    lang = a.lang; pre = "" if lang == "en" else "/" + lang
    adir = os.path.join(ROOT, "content", lang, "articles" if a.kind == "guides" else "resources")
    want = [x.strip() for x in a.ids.split(",") if x.strip()]
    done, seen, failed = [], 0, []
    si, sn = (int(x) for x in a.shard.split("/"))
    for fn in sorted(os.listdir(adir)):
        if not fn.endswith(".md"): continue
        raw_slug = fn[:-3]; slug = raw_slug if a.kind == "guides" else "res-" + raw_slug   # slug = file key for mp3/timing/cache (resources get a prefix: a guide and a resource can share a name)
        m = re.search(r"^id:\s*(\S+)", open(os.path.join(adir, fn), encoding="utf-8").read(), re.M)
        if want != ["all"] and raw_slug not in want and slug not in want and not (m and m.group(1) in want): continue
        seen += 1
        if (seen - 1) % sn != si: continue
        page = os.path.join(a.pub, pre.strip("/"), a.kind, raw_slug, "index.html")
        if not os.path.exists(page): print("skip (not built / scheduled):", lang, slug); continue
        if a.ab:
            ab_samples(page, lang, slug, a.ab.split(",")); done.append("ab " + slug); break
        cache = os.path.join(REPO, "out", "listen-cache", lang)
        jf = os.path.join(ROOT, "listen_audio", lang, slug + ".json")
        if a.engine == "edge":
            v = a.voice or EDGE_ALL[lang]; h = text_hash(page, lang, v)
            try: old = json.load(open(jf, encoding="utf-8"))
            except Exception: old = {}
            if old.get("h") == h: print("unchanged (hash):", lang, slug); continue
            try: r = voice_page_edge(page, lang, slug, a.out, cache, v)
            except SystemExit as e:     # one article's TTS outage must not drop the whole language: report it, keep going
                failed.append("%s/%s: %s" % (lang, slug, str(e)[:160])); print("FAILED", failed[-1]); continue
            if r: r[1]["h"] = h
        else:
            h = text_hash(page, lang, "auto-v2:" + LOCAL_LANG.get(lang, lang))
            try: old = json.load(open(jf, encoding="utf-8"))
            except Exception: old = {}
            if old.get("h") == h: print("unchanged (hash):", lang, slug); continue
            r = voice_page(page, lang, slug, a.out, cache, a.words)
            if r: r[1]["h"] = h
        if not r: continue
        mp3, doc = r
        doc["src"] = "%s/%s" % (a.release_url, os.path.basename(mp3))
        jd = os.path.join(ROOT, "listen_audio", lang); os.makedirs(jd, exist_ok=True)
        json.dump(doc, open(os.path.join(jd, slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        done.append("%s/%s %.0fs %s" % (lang, slug, doc["dur"], doc["voice"]))
        print("voiced", done[-1])
    s = os.environ.get("GITHUB_STEP_SUMMARY")
    if s and failed: open(s, "a").write("### Listen audio FAILED (re-run: hash cache skips the rest)\n" + "\n".join("- " + d for d in failed) + "\n")
    if failed and not done: sys.exit("all failed")
    if not done and sn == 1: sys.exit("nothing voiced")
    s = os.environ.get("GITHUB_STEP_SUMMARY")
    if s: open(s, "a").write("### Listen audio\n" + "\n".join("- " + d for d in done) + "\n")


if __name__ == "__main__":
    main()
