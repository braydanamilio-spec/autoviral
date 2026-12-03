#!/usr/bin/env python3
"""Karaoke timing eval: how far each word-timing source puts a word's start from the real voice onset.

Ground truth = speech onsets after a pause: the voice track's 10 ms RMS envelope, threshold = quietest-decile level + 10 dB,
pauses >= 150 ms; the first word after each pause should start at the pause end. For every source (current words.json from
faster-whisper+difflib, and the CTC forced alignment of the same script words), error = |word start - onset| for the word
whose start is nearest the onset (within 0.6 s; farther = miss). That lenient match can pick a neighbouring word, so with --ctc
the decisive `same_word` block compares both sources on the SAME word index per third of the video (exposes cumulative drift). Reports median / p90 / share > 0.08 s, plus the CTC words
with low acoustic confidence (likely not spoken as written: the real CER suspects).

Usage: python3 scripts/eval_align.py VIDEO_OR_AUDIO WORDS.json [--lang vi] [--ctc] [--json out.json]"""
import json, os, statistics, subprocess, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 16000


def pcm(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def onsets(wav, min_pause=0.15, hop=0.01):
    n = int(hop * SR); k = len(wav) // n
    db = 10 * np.log10(np.mean(wav[:k * n].reshape(k, n) ** 2, axis=1) + 1e-10)
    thr = float(np.percentile(db, 10)) + 10.0
    quiet = db < thr; out = []; run = 0
    for i, q in enumerate(quiet):
        if q: run += 1; continue
        if run * hop >= min_pause and i * hop > 0.3: out.append(round(i * hop, 3))
        run = 0
    return out, round(thr, 1)


def errors(starts, ons, win=0.6):
    st = np.array(sorted(starts)); errs = []; miss = 0
    for o in ons:
        j = int(np.searchsorted(st, o)); c = [abs(st[x] - o) for x in (j - 1, j) if 0 <= x < len(st)]
        e = min(c) if c else 9.0
        if e <= win: errs.append(e)
        else: miss += 1
    if not errs: return {"n": 0, "miss": miss}
    g = sorted(errs)
    return {"n": len(g), "miss": miss, "median": round(statistics.median(g), 3), "p90": round(g[min(len(g) - 1, int(0.9 * len(g)))], 3),
            "share_gt_0_08": round(sum(1 for x in g if x > 0.08) / len(g), 3), "mean": round(sum(g) / len(g), 3)}


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("media"); ap.add_argument("words"); ap.add_argument("--lang", default="vi")
    ap.add_argument("--ctc", action="store_true"); ap.add_argument("--json"); ap.add_argument("--low-conf", type=float, default=-4.0)
    a = ap.parse_args(argv)
    W = json.load(open(a.words, encoding="utf-8"))
    ons, thr = onsets(pcm(a.media))
    rep = {"onsets": len(ons), "silence_thr_db": thr, "words": len(W), "whisper": errors([w[1] for w in W], ons)}
    if a.ctc:
        sys.path.insert(0, os.path.join(ROOT, "render")); import align_ctc, time
        t0 = time.time(); C = align_ctc.align(a.media, a.lang, " ".join(w[0] for w in W)); rep["ctc_seconds"] = round(time.time() - t0, 1)
        rep["ctc_model"] = align_ctc.model_id(a.lang)
        rep["ctc"] = errors([c[1] for c in C], ons)
        # same-word metric (decisive): the word at each onset is picked once (nearest start in either source), then BOTH sources'
        # start for that same word index are compared with the onset, per third of the video (a growing offset = drift)
        third = max(1e-6, len(pcm(a.media)) / SR / 3); sw = {}
        for o in ons:
            i = min(range(len(C)), key=lambda k: min(abs(C[k][1] - o), abs(W[k][1] - o)))
            sw.setdefault(min(2, int(o // third)), []).append((C[i][1] - o, W[i][1] - o))
        rep["same_word"] = {("first", "middle", "last")[k]: {"n": len(v), "ctc_signed_med": round(statistics.median(x for x, _y in v), 3), "whisper_signed_med": round(statistics.median(y for _x, y in v), 3),
                            "ctc_abs_med": round(statistics.median(abs(x) for x, _y in v), 3), "whisper_abs_med": round(statistics.median(abs(y) for _x, y in v), 3)} for k, v in sorted(sw.items())}
        d = [abs(c[1] - w[1]) for c, w in zip(C, W)]
        rep["ctc_vs_whisper_start_diff"] = {"median": round(statistics.median(d), 3), "share_gt_0_08": round(sum(1 for x in d if x > 0.08) / len(d), 3)}
        low = [(c[0], c[1], c[3]) for c in C if c[3] is not None and c[3] < a.low_conf]
        rep["ctc_low_conf"] = {"n": len(low), "oov_interpolated": sum(1 for c in C if c[3] is None), "examples": low[:25]}
        if a.json: json.dump(C, open(os.path.splitext(a.json)[0] + ".ctc-words.json", "w"), ensure_ascii=False)
    if a.json: json.dump(rep, open(a.json, "w"), ensure_ascii=False, indent=1)
    print(json.dumps(rep, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
