#!/usr/bin/env python3
"""Script forced alignment (opt-in, ALIGN=ctc): align the KNOWN script words to the voice with a CTC acoustic model, instead of
transcribing with Whisper and diff-matching. Output format = tts.word_times: [(word, start_s, end_s)].

Model (Vietnamese): anuragshas/wav2vec2-large-xlsr-53-vietnamese, Apache-2.0, fine-tuned from facebook/wav2vec2-large-xlsr-53
(Apache-2.0) on Common Voice (CC0). The popular vi checkpoints (nguyenvulebinh/*, khanhld/*, dragonSwing/wav2vec2-base-vn-270h)
and Meta MMS weights are CC-BY-NC-4.0, so they are NOT used. Override per language with ALIGN_MODEL_<LANG>=hf/id (check licence).

Alignment = plain CTC Viterbi over the character tokens (blank / repeat states) in numpy, so no extra aligner package is needed
(ctc-forced-aligner's defaults are built around the MMS weights). Characters outside the model vocabulary (digits, f/j/w/z in
English loanwords) are dropped; words left with no token get times interpolated between their aligned neighbours, so the
spoken form of '30000' or 'Claude' still sits in the right gap.  Per-word confidence = mean log-prob of its tokens (low =
likely mispronounced or not spoken), returned by align() for QC.

CLI:  python3 render/align_ctc.py AUDIO TEXT_FILE [--lang vi] [--json out.json]
Deps: torch (CPU), transformers, numpy, ffmpeg."""
import json, os, subprocess, sys, unicodedata
import numpy as np

MODELS = {"vi": "anuragshas/wav2vec2-large-xlsr-53-vietnamese"}
SR = 16000
CHUNK_S, OVERLAP_S = 30.0, 1.0     # emissions are computed in 30 s windows (CPU memory), 1 s overlap trimmed at the joins
_M = {}


def model_id(lang):
    l = (lang or "vi").split("-")[0].lower()
    return os.environ.get("ALIGN_MODEL_" + l.upper()) or MODELS.get(l)


def load_audio(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def _load(mid):
    if mid not in _M:
        import torch
        from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
        proc = Wav2Vec2Processor.from_pretrained(mid); mdl = Wav2Vec2ForCTC.from_pretrained(mid).eval()
        torch.set_num_threads(max(1, os.cpu_count() or 1))
        _M[mid] = (proc, mdl)
    return _M[mid]


def emissions(wav, mid):
    """-> (log_probs [T, V] float32, seconds per frame)."""
    import torch
    proc, mdl = _load(mid)
    hop, ov = int(CHUNK_S * SR), int(OVERLAP_S * SR); out = []
    stride = 1
    for k in (getattr(mdl.config, "conv_stride", None) or [5, 2, 2, 2, 2, 2, 2]): stride *= k
    spf = stride / SR                     # exact frame hop (320 samples = 20 ms); deriving it from len/T drifts ~0.07%, i.e. 0.2 s over 5 min
    for s in range(0, max(1, len(wav)), hop):
        a, b = max(0, s - ov), min(len(wav), s + hop + ov)
        x = proc(wav[a:b], sampling_rate=SR, return_tensors="pt").input_values
        with torch.inference_mode(): lp = torch.log_softmax(mdl(x).logits[0], dim=-1).numpy()
        cut0 = int(round((s - a) / SR / spf)); cut1 = cut0 + int(round((min(len(wav), s + hop) - s) / SR / spf))
        out.append(lp[cut0:cut1])
        if b >= len(wav): break
    return np.concatenate(out, 0).astype(np.float32), spf


def tokenize(words, vocab, sep="|"):
    """-> flat token id list, per-word (first, last) token index or None when the word has no in-vocab character."""
    ids, spans = [], []
    for k, w in enumerate(words):
        cs = [vocab[c] for c in unicodedata.normalize("NFC", w.lower()) if c in vocab and c not in (sep,)]
        if not cs: spans.append(None); continue
        if ids and sep in vocab: ids.append(vocab[sep])
        spans.append((len(ids), len(ids) + len(cs) - 1)); ids += cs
    return ids, spans


def viterbi(lp, ids, blank):
    """CTC forced alignment. lp [T, V] log-probs, ids target tokens. -> frame index range (first, last) per target token."""
    T, L = lp.shape[0], len(ids)
    if L == 0: return []
    S = 2 * L + 1; lab = np.full(S, blank, dtype=np.int64); lab[1::2] = ids
    can_skip = np.zeros(S, dtype=bool); can_skip[3::2] = np.array(ids[1:]) != np.array(ids[:-1])   # s-2 jump allowed between different labels
    NEG = -1e30; a = np.full(S, NEG, dtype=np.float64); a[0] = lp[0, blank]; a[1] = lp[0, lab[1]]
    bp = np.zeros((T, S), dtype=np.int8)
    for t in range(1, T):
        stay = a; m1 = np.concatenate(([NEG], a[:-1])); m2 = np.where(can_skip, np.concatenate(([NEG, NEG], a[:-2])), NEG)
        best = np.maximum(stay, np.maximum(m1, m2)); ch = np.where(best == stay, 0, np.where(best == m1, 1, 2)).astype(np.int8)
        a = best + lp[t, lab]; bp[t] = ch
    s = S - 1 if a[S - 1] >= a[S - 2] else S - 2
    first = [None] * L; last = [None] * L
    for t in range(T - 1, -1, -1):
        if s % 2 == 1:
            k = s // 2; first[k] = t
            if last[k] is None: last[k] = t
        s -= int(bp[t, s]) if t > 0 else 0
    return list(zip(first, last))


def align(audio, lang, text, model=None):
    """-> [(word, start, end, confidence)] for every whitespace word of `text` (script order)."""
    mid = model or model_id(lang)
    if not mid: raise RuntimeError("no commercial-OK CTC model configured for lang %r" % lang)
    wav = load_audio(audio); total = len(wav) / SR
    lp, spf = emissions(wav, mid)
    proc, _m = _load(mid); vocab = proc.tokenizer.get_vocab()
    blank = proc.tokenizer.pad_token_id if proc.tokenizer.pad_token_id is not None else vocab.get("[PAD]", vocab.get("<pad>", 0))
    words = text.split(); ids, spans = tokenize(words, vocab)
    fr = viterbi(lp, ids, blank)
    ts = []
    for sp in spans:
        if sp is None or fr[sp[0]][0] is None: ts.append(None); continue
        f0, f1 = fr[sp[0]][0], fr[sp[1]][1]
        conf = float(np.mean([lp[fr[k][0], ids[k]] for k in range(sp[0], sp[1] + 1) if fr[k][0] is not None]))
        ts.append((f0 * spf, (f1 + 1) * spf, conf))
    for i in range(len(ts)):          # words with no in-vocab character: share the gap between aligned neighbours
        if ts[i] is None:
            pa = max([j for j in range(i) if ts[j]], default=None); nb = min([j for j in range(i + 1, len(ts)) if ts[j]], default=None)
            lo = ts[pa][1] if pa is not None else 0.0; hi = ts[nb][0] if nb is not None else total
            gap = [j for j in range(len(ts)) if ts[j] is None and (pa is None or j > pa) and (nb is None or j < nb)]
            st = max(0.0, hi - lo) / len(gap); k = gap.index(i); ts[i] = (lo + k * st, lo + (k + 1) * st, None)
    return [(w, round(t[0], 3), round(t[1], 3), None if t[2] is None else round(t[2], 3)) for w, t in zip(words, ts)]


def word_times(audio, lang, text, model=None):
    """Drop-in for tts.word_times (ALIGN=ctc): [(word, start, end)]."""
    return [(w, a, b) for w, a, b, _c in align(audio, lang, text, model)]


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("audio"); ap.add_argument("text"); ap.add_argument("--lang", default="vi"); ap.add_argument("--json")
    a = ap.parse_args()
    txt = open(a.text, encoding="utf-8").read() if os.path.exists(a.text) else a.text
    res = align(a.audio, a.lang, txt)
    if a.json: json.dump(res, open(a.json, "w"), ensure_ascii=False)
    print(json.dumps(res[:20], ensure_ascii=False))
