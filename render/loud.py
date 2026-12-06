"""Two-pass EBU R128 loudness (ffmpeg loudnorm): pass 1 measures, pass 2 applies a LINEAR gain, so the result lands on the target
(-16 LUFS, true peak <= -1.5 dBTP) and timings of what is inside do not move. One-pass loudnorm drifts (-17.7 LUFS measured)."""
import json, subprocess

I, TP, LRA = -16, -1.5, 11


def _stats(stderr):
    return json.loads(stderr[stderr.rindex("{"):stderr.rindex("}") + 1])


def _run_measure(src_args, pre, ln):
    af = (pre + "," if pre else "") + ln + ":print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *src_args, "-af", af, "-f", "null", "-"], capture_output=True, text=True, check=True)
    return _stats(r.stderr)


def filter_chain(src_args, pre="", i=I, tp=TP, lra=LRA):
    """-af string for the second pass. src_args: ffmpeg input args (["-i", f] or ["-f","concat","-safe","0","-i",list]); pre: filters before loudnorm (e.g. atempo)."""
    ln = "loudnorm=I=%s:TP=%s:LRA=%s" % (i, tp, lra)
    m = _run_measure(src_args, pre, ln)
    if m["input_i"] in ("-inf", "inf"):      # silence: nothing to normalise
        return pre or "anull"
    two = "%s:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true" % (
        ln, m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"], m["target_offset"])
    return (pre + "," if pre else "") + two


def measure(path):
    """(integrated LUFS, true peak dBTP) of a finished file."""
    m = _run_measure(["-i", path], "", "loudnorm=I=%s:TP=%s:LRA=%s" % (I, TP, LRA))
    return float(m["input_i"]), float(m["input_tp"])
