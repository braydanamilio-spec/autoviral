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
import argparse, html, json, os, re, subprocess, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(REPO, "render"))

LOCAL_LANG = {"en": "en", "vi": "vi", "pt": "pt-BR", "de": "de", "fr": "fr"}       # approved channel voices (tts.CHAINS)
EDGE = {"es": "es-ES-AlvaroNeural", "id": "id-ID-ArdiNeural", "hi": "hi-IN-MadhurNeural", "ja": "ja-JP-KeitaNeural", "ko": "ko-KR-InJoonNeural",
        "ru": "ru-RU-DmitryNeural", "tr": "tr-TR-AhmetNeural", "it": "it-IT-DiegoNeural", "ar": "ar-SA-HamedNeural", "th": "th-TH-NiwatNeural"}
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


def split(s, lang):
    """Same sentence split as static/listen.js."""
    s = re.sub(r"\s+", " ", s).strip()
    if not s: return []
    pat = r"[^。！？!?．.]+[。！？!?．.]*[」』）)]*\s*" if lang in CJK else r"[^.!?…]+(?:[.!?…]+[\"'”’)\]]*)?\s*"
    out = [m.group(0) for m in re.finditer(pat, s) if m.group(0).strip()] or [s]
    res = []
    for x in out:
        while len(x) > 220:
            cut = x.rfind(" ", 0, 200); cut = 200 if cut < 60 else cut
            res.append(x[:cut]); x = x[cut:]
        if x.strip(): res.append(x)
    return [r.strip() for r in res]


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


def voice_page(page, lang, slug, outdir, cache, words):
    import tts
    os.environ.setdefault("TTS_NO_ELEVENLABS", "1")
    blocks = blocks_of(open(page, encoding="utf-8").read(), lang)
    if not blocks: return None
    gap = os.path.join(cache, "gap.wav")
    if not os.path.exists(gap):
        os.makedirs(cache, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.35", gap], check=True)
    parts, meta, t, used = [], [], 0.0, set()
    for tag, txt in blocks:
        sents = split(txt, lang) if tag not in ("pre", "table") else [txt]
        b = {"k": key(txt if tag not in ("pre", "table") else txt), "s": round(t, 2), "t": []}
        for s in sents:
            if lang in LOCAL_LANG:
                mp3, u = tts.synth(s, LOCAL_LANG[lang], "auto", cache, tier="volume")
            else:
                mp3, u = tts.synth(s, lang, "edge", cache, voice=EDGE.get(lang))
            if not mp3: raise SystemExit("TTS failed for %s/%s: %r" % (lang, slug, s[:60]))
            used.add(u)
            wav = os.path.join(cache, "w%05d.wav" % len(parts))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ar", "24000", "-ac", "1", wav], check=True)
            d = ffdur(wav); parts.append(wav)
            b["t"].append([round(t, 2), round(t + d, 2)]); t += d
        parts.append(gap); t += 0.35
        b["e"] = round(t - 0.35, 2); meta.append(b)
    os.makedirs(outdir, exist_ok=True)
    lst = os.path.join(cache, "concat.txt")
    open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(p) for p in parts))
    mp3 = os.path.join(outdir, "%s-%s.mp3" % (lang, slug))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", "24000", "-ac", "1", "-b:a", "48k", mp3], check=True)
    doc = {"v": 1, "lang": lang, "dur": round(ffdur(mp3), 2), "voice": "+".join(sorted(used)), "blocks": meta}
    if words:
        try:
            full = " ".join(txt for _, txt in blocks)
            doc["words"] = [[w, round(s, 2), round(e, 2)] for w, s, e in tts.word_times(mp3, LOCAL_LANG.get(lang, lang), full)]
        except Exception as e:
            print("[listen] word timings skipped:", repr(e)[:200])
    for p in parts:
        if p != gap and os.path.exists(p): os.remove(p)
    return mp3, doc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pub", default=os.path.join(ROOT, "public"))
    ap.add_argument("--lang", required=True)
    ap.add_argument("--ids", required=True, help="comma list of article ids or slugs")
    ap.add_argument("--out", default=os.path.join(REPO, "out", "listen"))
    ap.add_argument("--words", action="store_true")
    ap.add_argument("--release-url", default="https://github.com/braydanamilio-spec/autoviral/releases/download/listen-audio")
    a = ap.parse_args()
    lang = a.lang; pre = "" if lang == "en" else "/" + lang
    adir = os.path.join(ROOT, "content", lang, "articles")
    want = [x.strip() for x in a.ids.split(",") if x.strip()]
    done = []
    for fn in sorted(os.listdir(adir)):
        slug = fn[:-3]; m = re.search(r"^id:\s*(\S+)", open(os.path.join(adir, fn), encoding="utf-8").read(), re.M)
        if want != ["all"] and slug not in want and not (m and m.group(1) in want): continue
        page = os.path.join(a.pub, pre.strip("/"), "guides", slug, "index.html")
        if not os.path.exists(page): print("skip (not built / scheduled):", lang, slug); continue
        r = voice_page(page, lang, slug, a.out, os.path.join(REPO, "out", "listen-cache", lang), a.words)
        if not r: continue
        mp3, doc = r
        doc["src"] = "%s/%s" % (a.release_url, os.path.basename(mp3))
        jd = os.path.join(ROOT, "listen_audio", lang); os.makedirs(jd, exist_ok=True)
        json.dump(doc, open(os.path.join(jd, slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        done.append("%s/%s %.0fs %s" % (lang, slug, doc["dur"], doc["voice"]))
        print("voiced", done[-1])
    if not done: sys.exit("nothing voiced")
    s = os.environ.get("GITHUB_STEP_SUMMARY")
    if s: open(s, "a").write("### Listen audio\n" + "\n".join("- " + d for d in done) + "\n")


if __name__ == "__main__":
    main()
