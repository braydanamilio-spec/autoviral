#!/usr/bin/env python3
"""End card (outro) shared by render.py (9:16) and render_long.py (16:9): picture + soft music tail, appended AFTER the last spoken word.
No TTS and no script narration is touched, so it also applies to an already voiced mp4:
  python3 render/outro.py voiced.mp4 script.json out.mp4
Script block (silent on-screen text): "outro": {"takeaway": "...", "action": "...", "next": "..."}; missing keys use per-language defaults.
Right half (16:9) is left as two frames for the YouTube end screen (next video + subscribe). OUTRO=0 disables."""
import json, math, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
from render import C, font, mix, tw, wrap, ease

SECONDS = 7.0
LABELS = {   # headings: takeaway, action, next, next-video frame, subscribe
    "vi": ("CHỐT LẠI", "LÀM NGAY", "TẬP SAU", "XEM TIẾP", "ĐĂNG KÝ"), "en": ("TAKEAWAY", "DO THIS NOW", "NEXT", "WATCH NEXT", "SUBSCRIBE"),
    "pt-BR": ("RESUMO", "FAÇA AGORA", "PRÓXIMO", "VEJA DEPOIS", "INSCREVA-SE"), "de": ("FAZIT", "JETZT TUN", "ALS NÄCHSTES", "WEITERSEHEN", "ABONNIEREN"),
    "fr": ("À RETENIR", "À FAIRE", "ENSUITE", "À SUIVRE", "S'ABONNER"),
    "es": ("IDEA CLAVE", "HAZLO AHORA", "SIGUIENTE", "VER DESPUÉS", "SUSCRÍBETE"), "id": ("INTINYA", "LAKUKAN SEKARANG", "BERIKUTNYA", "TONTON LAGI", "SUBSCRIBE"),
    "hi": ("मुख्य बात", "अभी करें", "अगला", "आगे देखें", "सब्सक्राइब करें"), "ja": ("まとめ", "今すぐ実践", "次回", "続けて見る", "チャンネル登録")}
DEFAULTS = {"vi": ("Hiểu cách nó chạy rồi mới tối ưu.", "Thử ngay với một ví dụ thật của bạn.", "Mỗi tập một ý, học từng bước."),
            "en": ("Understand how it works, then optimise.", "Try it on one real example of yours.", "One idea per episode, step by step."),
            "pt-BR": ("Entenda como funciona antes de otimizar.", "Teste hoje com um exemplo real seu.", "Uma ideia por episódio."),
            "de": ("Erst verstehen, dann optimieren.", "Probiere es heute an einem echten Beispiel.", "Eine Idee pro Folge."),
            "fr": ("Comprendre d'abord, optimiser ensuite.", "Essayez sur un exemple réel.", "Une idée par épisode."),
            "es": ("Primero entiende cómo funciona.", "Pruébalo hoy con un ejemplo real tuyo.", "Una idea por episodio."),
            "id": ("Pahami dulu cara kerjanya.", "Coba hari ini dengan contoh nyata Anda.", "Satu ide per episode."),
            "hi": ("पहले समझें कि यह कैसे काम करता है।", "आज ही अपने एक असली उदाहरण पर आज़माएँ।", "हर एपिसोड में एक विचार।"),
            "ja": ("まず仕組みを理解しましょう。", "今日、自分の実例で試してください。", "一話につき一つの考え方。")}

def texts(S):
    lang = S.get("lang", "en"); o = S.get("outro") or {}; d = DEFAULTS.get(lang, DEFAULTS["en"])
    return [o.get(k) or d[i] for i, k in enumerate(("takeaway", "action", "next"))], LABELS.get(lang, LABELS["en"])

def _block(d, box, head, body, col, a, hot, hs, bs):
    x0, y0, x1, y1 = box; hot = float(hot)   # 0..1: the highlight fades between boxes (a hard switch read as a jerky cut + a repeated scene to QC)
    d.rounded_rectangle(box, 26, fill=mix(col, (.06 + .28 * hot) * a), outline=mix(col, a), width=3 + int(round(3 * hot)))
    d.text((x0 + 34, y0 + 22), head, font=font(hs, True), fill=mix(col, a))
    for size in range(bs, 27, -2):
        f = font(size, True); ls = wrap(d, body, f, x1 - x0 - 68)
        if len(ls) * size * 1.32 <= y1 - y0 - hs - 70: break
    y = y0 + hs + 50
    for ln in ls: d.text((x0 + 34, y), ln, font=f, fill=mix(C["white"], a)); y += int(f.size * 1.32)

def card(S, W, H, t, dur=SECONDS):
    """One frame of the end card at t seconds."""
    R.set_lang(S.get("lang"))
    (take, act, nxt), L = texts(S); wide = W > H
    im = Image.new("RGB", (W, H), R.BG); d = ImageDraw.Draw(im)
    for x in range(0, W, 64): d.line([(x, 0), (x, H)], fill=(14, 20, 38))
    for y in range(0, H, 64): d.line([(0, y), (W, y)], fill=(14, 20, 38))
    d.text((90, 34) if wide else (50, 14), str(S.get("series", "AI STEP BY STEP")), font=font(32 if wide else 28, True), fill=C["yellow"])
    k = W / 1080.0   # 9:16 geometry in 1080x1920 units: everything inside the content zone (255-1500) or the caption band (1545-1815), as QC checks
    boxes = [(90, 140 + i * 245, 990, 365 + i * 245) for i in range(3)] if wide else [(int(60 * k), int((262 + i * 275) * k), W - int(60 * k), int((512 + i * 275) * k)) for i in range(3)]
    def hotness(i):
        if t < 2.6: return (1.0 if i == min(2, int(t / 1.0)) else 0.0) if wide else (1.0 if i == 0 else 0.0)
        x = ((t - 2.6) / 2.5 + (0 if wide else 1)) % 3; dist = min(abs(x - i - .5), 3 - abs(x - i - .5))   # distance (in slots) from the middle of box i's slot
        return max(0.0, min(1.0, (0.5 - dist) / 0.12 + 0.5))   # a quick (0.3 s) smooth hand-over
    for i, (head, body, col) in enumerate(zip(L[:3], (take, act, nxt), (C["cyan"], C["green"], C["yellow"]))):
        a = ease(min(1.0, max(0.0, (t - (i * .9 if wide else i * .15)) * 2.2)))   # 9:16: the three blocks land together (one beat)
        if a <= 0: continue
        dy = int(30 * (1 - a)); x0, y0, x1, y1 = boxes[i]
        _block(d, (x0, y0 + dy, x1, y1 + dy), head, body, col, a, hotness(i), 34 if wide else 40, 46 if wide else 54)
    a = ease(min(1.0, max(0.0, (t - (1.2 if wide else .3)) * 1.6))); pulse = .75 + .25 * math.sin(t * math.pi)
    vx = (1060, 150, 1830, 583) if wide else (int(90 * k), int(1100 * k), W - int(90 * k), int(1485 * k))
    d.rounded_rectangle(vx, 28, outline=mix(C["cyan"], a * pulse), width=5)
    cx, cy = (vx[0] + vx[2]) // 2, (vx[1] + vx[3]) // 2
    d.polygon([(cx - 40, cy - 62), (cx - 40, cy + 38), (cx + 52, cy - 12)], fill=mix(C["cyan"], a))   # solid: a pulsing fill hovers at the QC ink threshold and the sliver of tip reads as sub-20 px text (only the frame pulses)
    f = font(40, True); d.text((cx - tw(d, L[3], f)[0] / 2, cy + (90 if wide else 60)), L[3], font=f, fill=mix(C["white"], a))
    if wide:
        d.ellipse((1330, 630, 1560, 860), outline=mix(C["yellow"], a * pulse), width=6)
        f = font(34, True); d.text((1445 - tw(d, L[4], f)[0] / 2, 726), L[4], font=f, fill=mix(C["yellow"], a))
    else:
        f = font(int(56 * k), True); d.text((W / 2 - tw(d, L[4], f)[0] / 2, int(1640 * k)), L[4], font=f, fill=mix(C["yellow"], a))
    d.rectangle((0, H - 6, W, H), fill=C["cyan"])
    fade = min(1.0, max(0.0, (t - (dur - 0.5)) / 0.5))
    return Image.blend(im, Image.new("RGB", (W, H), R.BG), 0.3 * fade) if fade and wide else im   # gentle: the card stays readable to the last frame

def _probe(mp4):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", mp4]))["streams"]
    v = next(s for s in j if s["codec_type"] == "video"); a = next((s for s in j if s["codec_type"] == "audio"), None)
    n, dn = v["r_frame_rate"].split("/")
    return v["width"], v["height"], int(n) / int(dn), a

def _silent_track(mp4):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"max_volume: (-?[\d.]+) dB", r.stderr)
    return not m or float(m.group(1)) < -80

def append(mp4, S, out=None, seconds=SECONDS):
    """Append the end card to mp4 (in place when out is None). Voiced input gets a soft fading pad; a silent draft stays silent."""
    out = out or mp4; W, H, fps, a = _probe(mp4); work = tempfile.mkdtemp(prefix="outro_"); n = int(round(seconds * fps))
    seg = os.path.join(work, "card.mp4"); dur = n / fps
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", f"{fps:g}", "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", seg], stdin=subprocess.PIPE)
    for k in range(n): enc.stdin.write(card(S, W, H, k / fps, dur).tobytes())
    enc.stdin.close()
    if enc.wait(): raise RuntimeError("outro: card encode failed")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", seg]
    vf = f"[0:v]setsar=1,fps={fps:g}[v0];[1:v]setsar=1,fps={fps:g}[v1];"
    if a:
        rate, layout = int(a.get("sample_rate", 44100)), "stereo" if int(a.get("channels", 1)) > 1 else "mono"
        src = f"anullsrc=r={rate}:cl=mono" if _silent_track(mp4) else \
              f"aevalsrc=0.045*(sin(2*PI*220*t)+sin(2*PI*277.18*t)+sin(2*PI*329.63*t))*(0.85+0.15*sin(PI*t)):s={rate}"
        cmd += ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", src]
        vdur = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", mp4]).decode().strip().rstrip(","))
        fmt = f"aformat=sample_rates={rate}:channel_layouts={layout}"
        fc = vf + f"[0:a]{fmt},apad=whole_dur={vdur:.3f},atrim=0:{vdur:.3f}[a0];[2:a]{fmt},afade=t=in:d=0.8,afade=t=out:st={dur - 1.2:.3f}:d=1.1[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]"
        cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    else: cmd += ["-filter_complex", vf + "[v0][v1]concat=n=2:v=1:a=0[v]", "-map", "[v]"]
    tmp = os.path.join(work, "out.mp4")
    subprocess.run(cmd + ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-g", str(int(fps * 2)), "-movflags", "+faststart", tmp], check=True)
    import shutil; shutil.move(tmp, out)
    print(f"[outro] +{dur:.1f}s end card -> {out}")
    return dur

def enabled(): return os.environ.get("OUTRO") != "0"

if __name__ == "__main__":
    if len(sys.argv) != 4: sys.exit(__doc__)
    append(sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3])
