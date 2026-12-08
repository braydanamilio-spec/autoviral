"""Subtitle logic (pure functions): word timing (ElevenLabs alignment or syllable-weighted estimate), mapping spoken words -> displayed words,
karaoke chunking (2-4 words), SRT/VTT writers. All times are seconds relative to the scene start, AFTER the atempo factor."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import langs

_VOW = re.compile(r"[aeiouyàáâãäåæèéêëìíîïòóôõöøùúûüýÿăơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]+", re.I)
END_PUNCT = ".!?…;।。！？"
SOFT_PUNCT = ",:;—"


def plain(s): return s.replace("*", "")


def weight(word):
    """Relative speaking time of a word: syllable groups (+ digits count more) + small constant."""
    w = re.sub(r"[^\w]", "", word)
    syl = max(1, len(_VOW.findall(w))) if w else 1
    if re.search(r"\d", w): syl += 1.5
    return syl + 0.45


def est_times(words, dur, lead=0.06, tail=0.10):
    """Distribute [lead, dur-tail] over words by syllable weight; pauses after sentence/comma punctuation get extra weight."""
    if not words: return []
    ws = [weight(w) for w in words]; gaps = [(0.9 if w[-1:] in END_PUNCT else 0.4 if w[-1:] in SOFT_PUNCT else 0.0) for w in words]
    total = sum(ws) + sum(gaps[:-1]); span = max(0.3, dur - lead - tail); k = span / total; t = lead; out = []
    for i, w in enumerate(ws):
        out.append((t, t + w * k * 0.92)); t += w * k + (gaps[i] * k if i < len(words) - 1 else 0)
    return out


def align_times(say, align, tempo):
    """Per-word (t0,t1) from an ElevenLabs character alignment saved as {"text","chars","start","end"}; None if it cannot be mapped."""
    try:
        text = align["text"]; off = text.rfind(say)
        if off < 0 or len(align["start"]) < off + len(say): return None
        out = []
        for m in re.finditer(r"\S+", say):
            a, b = off + m.start(), off + m.end() - 1
            out.append((align["start"][a] / tempo, align["end"][b] / tempo))
        return out
    except Exception:
        return None


def map_to_sub(say, say_times, sub_words):
    """Displayed words (sub, may differ slightly from the spoken text) -> times, by position in the sentence (index when counts match, else character fraction)."""
    sw = [m for m in re.finditer(r"\S+", say)]
    if not say_times or not sub_words: return []
    if len(sw) == len(sub_words): return list(say_times)
    # a displayed word that is also spoken takes the time it is spoken (by word match, in order): positional mapping gave "Input" in
    # "Input tokens, assumed example" the time of "That" in "That is 800 thousand input tokens ...", ~1 s early (QC sync drift)
    import difflib
    key = lambda w: re.sub(r"[^\w]", "", w.lower())
    a_ = [key(m.group()) for m in sw]; b_ = [key(w) for w in sub_words]; out = [None] * len(sub_words)
    for blk in difflib.SequenceMatcher(None, a_, b_, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            if b_[blk.b + k]: out[blk.b + k] = say_times[blk.a + k]
    sc = [(m.start() + m.end()) / 2 / max(1, len(say)) for m in sw]; plain_txt = " ".join(sub_words); pos = 0
    for i, w in enumerate(sub_words):   # the rest: by position in the sentence, kept between the matched neighbours
        c = (pos + len(w) / 2) / max(1, len(plain_txt)); pos += len(w) + 1
        if out[i] is not None: continue
        t = say_times[min(range(len(sc)), key=lambda j: abs(sc[j] - c))]
        lo = max([out[j][0] for j in range(i) if out[j] is not None], default=None); hi = min([out[j][0] for j in range(i + 1, len(out)) if out[j] is not None], default=None)
        if lo is not None and t[0] < lo: t = (lo, max(lo, t[1]))
        if hi is not None and t[0] > hi: t = (hi, hi)
        out[i] = t
    return out


def chunk_units(units, max_words=4):
    """units = [{"w": text, "words": n}] -> list of index lists. 2-4 words per chunk, break after sentence punctuation, avoid a lonely last word."""
    chunks, cur, n = [], [], 0
    for i, u in enumerate(units):
        cur.append(i); n += u["words"]
        end = u["w"][-1:] in END_PUNCT
        soft = u["w"][-1:] in SOFT_PUNCT and n >= 2
        if n >= max_words or end or soft: chunks.append(cur); cur, n = [], 0
    if cur:
        if chunks and sum(units[i]["words"] for i in cur) == 1 and sum(units[i]["words"] for i in chunks[-1]) < max_words and units[chunks[-1][-1]]["w"][-1:] not in END_PUNCT: chunks[-1] += cur
        else: chunks.append(cur)
    return chunks


def _ts(t, vtt=False):
    t = max(0.0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", "." if vtt else ",")


def wrap_caption(text, width=42):
    words, lines, cur = langs.split(text), [], ""
    if langs.has_cjk(text): width = width * 3 // 5   # full-width characters
    for w in words:
        if cur and len(langs.join([cur, w])) > width: lines.append(cur); cur = w
        else: cur = langs.join([cur, w])
    if cur: lines.append(cur)
    return lines[:3]


def write_srt(cues, path):
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(cues, 1): f.write(f"{i}\n{_ts(a)} --> {_ts(b)}\n" + "\n".join(wrap_caption(txt)) + "\n\n")


def write_vtt(cues, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for a, b, txt in cues: f.write(f"{_ts(a, True)} --> {_ts(b, True)}\n" + "\n".join(wrap_caption(txt)) + "\n\n")
