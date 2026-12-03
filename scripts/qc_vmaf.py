#!/usr/bin/env python3
"""VMAF check (warning only, never fails the gate): ffmpeg libvmaf (Netflix/vmaf, BSD-2-Clause-Patent) score of DIST against REF.
With only the final encode available (no lossless master), --transcode makes DIST = a platform-like re-encode of REF
(x264 4 Mbps 1080p, what Facebook/YouTube roughly serve), so the number says how well the final survives the upload transcode.
Exit 0 always; prints `::warning::` below --warn (default 85).
Usage: python3 scripts/qc_vmaf.py REF.mp4 [DIST.mp4 | --transcode] [--json out.json] [--warn 85] [--subsample 5]"""
import json, os, re, subprocess, sys, tempfile


def has_libvmaf():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True)
    return "libvmaf" in r.stdout


def vmaf(ref, dist, n_sub=5):
    with tempfile.TemporaryDirectory() as td:
        log = os.path.join(td, "v.json")
        fc = ("[0:v]scale=1920:1080:flags=bicubic,setpts=PTS-STARTPTS[d];[1:v]scale=1920:1080:flags=bicubic,setpts=PTS-STARTPTS[r];"
              "[d][r]libvmaf=log_fmt=json:log_path=%s:n_subsample=%d:n_threads=%d" % (log, n_sub, os.cpu_count() or 2))
        subprocess.run(["ffmpeg", "-v", "error", "-i", dist, "-i", ref, "-lavfi", fc, "-f", "null", "-"], check=True)
        d = json.load(open(log))
        p = d.get("pooled_metrics", {}).get("vmaf", {})
        return {"mean": round(p.get("mean", 0), 2), "min": round(p.get("min", 0), 2), "harmonic_mean": round(p.get("harmonic_mean", 0), 2)}


def main(argv):
    args = [a for a in argv if not a.startswith("--")]; opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    if "--json" in argv: args.remove(opt("--json", None))
    for k in ("--warn", "--subsample"):
        if k in argv: args.remove(opt(k, None))
    ref = args[0]; warn = float(opt("--warn", 85)); rep = {"ref": os.path.basename(ref)}
    if not has_libvmaf():
        rep["skipped"] = "ffmpeg built without libvmaf"; print(json.dumps(rep))
        if "--json" in argv: json.dump(rep, open(opt("--json", None), "w"), indent=1)
        return 0
    with tempfile.TemporaryDirectory() as td:
        dist = args[1] if len(args) > 1 else None
        if "--transcode" in argv or not dist:
            dist = os.path.join(td, "t.mp4"); rep["dist"] = "x264 4M 1080p re-encode of ref"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ref, "-an", "-c:v", "libx264", "-preset", "veryfast", "-b:v", "4M", "-maxrate", "4M", "-bufsize", "8M", dist], check=True)
        else: rep["dist"] = os.path.basename(dist)
        rep["vmaf"] = vmaf(ref, dist, int(opt("--subsample", 5)))
    rep["warn_below"] = warn
    if rep["vmaf"]["mean"] < warn: print("::warning::VMAF %.1f < %g (%s)" % (rep["vmaf"]["mean"], warn, rep["dist"]))
    if "--json" in argv: json.dump(rep, open(opt("--json", None), "w"), indent=1)
    print(json.dumps(rep)); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
