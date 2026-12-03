#!/usr/bin/env python3
"""Scene segmentation for qc_post: PySceneDetect (BSD-3, >= 0.7.3, Python >= 3.10) AdaptiveDetector, merged with the
ffmpeg scene-score splitter (its crossfade window sum catches slow dissolves that a per-frame detector can miss).

  cuts(path, dur)            -> (segments [(a, b)], info dict)   detector "adaptive+ffmpeg" or "ffmpeg" (fallback)
  dhash(img)                 -> 64-bit perceptual hash of a PIL image (difference hash, 9x8 grey)
  duplicates(path, segs, w)  -> [(i, j, distance)] non-adjacent segments whose middle frames look the same
  frozen(segs, beats)        -> [(a, b)] segments >= 3.5 s with no visual beat inside (picture stands still)
  export(path, segs, ...)    -> writes the cut list JSON (start/end/len/hash/beats) for a later Shorts cutter

CLI: python3 scripts/qc_scenes.py VIDEO.mp4 [--json cuts.json] [--compare]   (--compare prints old vs new splitter stats)
Pure Pillow + ffmpeg except the optional scenedetect import; without it everything falls back to the ffmpeg splitter."""
import json, os, statistics, subprocess, sys, tempfile

MIN_SCENE = 0.8          # s: shorter segments are merged (same rule as qc_post.segs_from_scores)
ADAPTIVE_T = 3.0         # PySceneDetect default adaptive_threshold
DUP_DIST = 5             # dHash Hamming distance <= this = same picture
FROZEN_S = 3.5           # a segment this long without a single beat is a frozen picture


def _ffprobe_dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def adaptive_cuts(path):
    """Cut times (s) from PySceneDetect's AdaptiveDetector, or None when scenedetect is not installed/usable (or QC_SCENEDETECT=0, for A/B)."""
    if os.environ.get("QC_SCENEDETECT", "1") == "0": return None
    try:
        from scenedetect import open_video, SceneManager, AdaptiveDetector
    except Exception:
        return None
    try:
        video = open_video(path)
        fps = float(getattr(video, "frame_rate", 24.0) or 24.0)
        sm = SceneManager(); sm.auto_downscale = True
        sm.add_detector(AdaptiveDetector(adaptive_threshold=ADAPTIVE_T, min_scene_len=max(2, int(round(MIN_SCENE * fps)))))
        sm.detect_scenes(video, show_progress=False)
        out = []
        for a, _b in sm.get_scene_list():
            s = a.get_seconds() if hasattr(a, "get_seconds") else float(getattr(a, "seconds", 0.0))
            if s > 0: out.append(round(s, 3))
        return out
    except Exception as e:
        print("qc_scenes: scenedetect failed (%r); using the ffmpeg splitter" % e, file=sys.stderr)
        return None


def merge_cuts(lists, dur, gap=MIN_SCENE):
    """Union of several cut lists; cuts closer than `gap` s collapse to the first; -> segments [(a, b)] >= gap s."""
    allc = sorted(t for L in lists if L for t in L if 0 < t < dur)
    cuts = [0.0]
    for t in allc:
        if t - cuts[-1] >= gap: cuts.append(t)
    if dur - cuts[-1] < gap and len(cuts) > 1: cuts.pop()
    cuts.append(dur)
    return [(round(a, 3), round(b, 3)) for a, b in zip(cuts, cuts[1:]) if b - a >= gap]


def cuts(path, dur=None, ffmpeg_segs=None):
    """-> (segments, info). ffmpeg_segs: segments from qc_post.scene_times (passed in to avoid a second decode)."""
    dur = dur or _ffprobe_dur(path)
    old = [a for a, _b in (ffmpeg_segs or [])][1:]
    ad = adaptive_cuts(path)
    if ad is None:
        segs = merge_cuts([old], dur); det = "ffmpeg"
    else:
        segs = merge_cuts([ad, old], dur); det = "adaptive+ffmpeg"
    lens = [b - a for a, b in segs]
    info = {"detector": det, "n": len(segs), "adaptive_cuts": None if ad is None else len(ad), "ffmpeg_cuts": len(old),
            "median_len": round(statistics.median(lens), 2) if lens else 0.0, "max_len": round(max(lens), 2) if lens else 0.0}
    return segs, info


def dhash(img, size=8):
    g = img.convert("L").resize((size + 1, size))
    px = list(g.getdata()) if not hasattr(g, "get_flattened_data") else list(g.get_flattened_data())
    v = 0
    for r in range(size):
        for c in range(size):
            v = (v << 1) | (1 if px[r * (size + 1) + c] > px[r * (size + 1) + c + 1] else 0)
    return v


def hamming(a, b): return bin(a ^ b).count("1")


def _grab(path, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t, "-i", path, "-frames:v", "1", out], capture_output=True)
    return out if os.path.exists(out) and os.path.getsize(out) > 0 else None


def hashes(path, segs, w=1920):
    """dHash of each segment's middle frame, content zone only (HUD, subtitles and progress bar excluded)."""
    from PIL import Image
    sx = w / 1920.0; out = []
    with tempfile.TemporaryDirectory() as td:
        for i, (a, b) in enumerate(segs):
            p = _grab(path, (a + b) / 2, os.path.join(td, "h%d.png" % i))
            if not p: out.append(None); continue
            im = Image.open(p); out.append(dhash(im.crop(tuple(int(v * sx) for v in (90, 130, 1830, 880)))))
    return out


def duplicates(hs, min_gap=2):
    """Pairs (i, j, dist) of segments at least `min_gap` apart whose middle frames hash the same (a repeated scene)."""
    out = []
    for i in range(len(hs)):
        for j in range(i + min_gap, len(hs)):
            if hs[i] is not None and hs[j] is not None and hamming(hs[i], hs[j]) <= DUP_DIST: out.append((i, j, hamming(hs[i], hs[j])))
    return out


def frozen(segs, beats, min_len=FROZEN_S):
    bs = sorted(beats or [])
    return [(a, b) for a, b in segs if b - a >= min_len and not any(a + 0.3 < t < b - 0.3 for t in bs)]


def beat_stats(beats, dur):
    """Seconds between visual beats (target 2-3 s): median, p90, share of gaps > 3.5 s."""
    edges = [0.0] + sorted(beats or []) + [dur]; gaps = [b - a for a, b in zip(edges, edges[1:]) if b - a > 0.05]
    if not gaps: return {"median_gap": None, "p90_gap": None, "share_gt_3_5": None, "per_min": 0.0}
    g = sorted(gaps)
    return {"median_gap": round(statistics.median(g), 2), "p90_gap": round(g[min(len(g) - 1, int(0.9 * len(g)))], 2),
            "share_gt_3_5": round(sum(1 for x in g if x > 3.5) / len(g), 3), "per_min": round(len(beats or []) / max(1e-6, dur) * 60, 1)}


def export(out, path, segs, info, hs=None, beats=None):
    """Cut list for a Shorts cutter: every segment with its start/end, length, picture hash and beats inside."""
    bs = sorted(beats or [])
    rows = [{"i": i, "start": a, "end": b, "len": round(b - a, 3), "hash": ("%016x" % hs[i]) if hs and hs[i] is not None else None,
             "beats": sum(1 for t in bs if a <= t < b)} for i, (a, b) in enumerate(segs)]
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump({"video": os.path.basename(path), "detector": info, "segments": rows}, open(out, "w"), indent=1)
    return out


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--json"); ap.add_argument("--compare", action="store_true")
    a = ap.parse_args(argv)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import qc_post
    dur = _ffprobe_dur(a.video); old = qc_post.scene_times(a.video, dur)
    segs, info = cuts(a.video, dur, old)
    w = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width", "-of", "csv=p=0", a.video], capture_output=True, text=True).stdout.strip() or 1920)
    hs = hashes(a.video, segs, w); P = None
    try:
        h = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=height", "-of", "csv=p=0", a.video], capture_output=True, text=True).stdout.strip() or 1080)
        P = qc_post.pacing(a.video, w, h)
    except Exception as e: print("pacing failed: %r" % e, file=sys.stderr)
    beats = (P or {}).get("beats", [])
    rep = {"info": info, "duplicates": duplicates(hs), "frozen": frozen(segs, beats), "beats": beat_stats(beats, dur)}
    if a.compare:
        ol = [b - x for x, b in old]
        rep["old_ffmpeg"] = {"n": len(old), "median_len": round(statistics.median(ol), 2) if ol else 0.0, "max_len": round(max(ol), 2) if ol else 0.0,
                             "samples": sum(len(qc_post.sample_times(x, b)) for x, b in old)}
        rep["new"] = {"n": len(segs), "median_len": info["median_len"], "max_len": info["max_len"], "samples": sum(len(qc_post.sample_times(x, b)) for x, b in segs)}
    if a.json: export(a.json, a.video, segs, info, hs, beats)
    print(json.dumps(rep, indent=1, default=str))


if __name__ == "__main__":
    main(sys.argv[1:])
