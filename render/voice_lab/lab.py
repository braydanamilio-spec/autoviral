#!/usr/bin/env python3
"""AutoViral voice lab: blind TTS shootout (runs on GitHub Actions only; see docs/VOICE-LAB.md).

  python3 lab.py synth <engine>   engine = edge | piper | kokoro | vieneu | vixtts -> raw/<lang>/<cand>/s{1,2,3}.wav + meta.json
  python3 lab.py merge            post-process all candidates identically (atempo + loudnorm), blind-label, score -> out/
  python3 lab.py karaoke          20 s karaoke subtitle test on free voices (estimate / whisper words / ctc-forced-aligner)

Same 3 sentences per language (texts.json), same ffmpeg chain for every candidate. No secrets, no ElevenLabs calls
(the ElevenLabs "Adam" reference clips are cached files in ref/).
"""
import json, os, random, re, subprocess, sys, time, unicodedata, traceback, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.environ.get("LAB_RAW", "raw")
OUT = os.environ.get("LAB_OUT", "out")
TEMPO = float(os.environ.get("LAB_TEMPO", "1.22"))
TEXTS = json.load(open(os.path.join(HERE, "texts.json"), encoding="utf-8"))
SR = 44100

# (candidate id, engine, params). Order is irrelevant: letters are shuffled per language at merge time.
CANDS = {
    "vi": [("adam_v3", "ref", {}),
           ("edge_hoaimy", "edge", {"voice": "vi-VN-HoaiMyNeural"}),
           ("edge_namminh", "edge", {"voice": "vi-VN-NamMinhNeural"}),
           ("piper_vais1000", "piper", {"voice": "vi_VN-vais1000-medium"}),
           ("piper_25hours", "piper", {"voice": "vi_VN-25hours_single-low"}),
           ("vieneu", "vieneu", {}),
           ("vixtts", "vixtts", {}),
           ("kokoro", "kokoro", {"unsupported": "Kokoro-82M has no Vietnamese voices"})],
    "en": [("adam_v3", "ref", {}),
           ("edge_andrew", "edge", {"voice": "en-US-AndrewNeural"}),
           ("edge_guy", "edge", {"voice": "en-US-GuyNeural"}),
           ("edge_ava", "edge", {"voice": "en-US-AvaNeural"}),
           ("edge_ryan_gb", "edge", {"voice": "en-GB-RyanNeural"}),
           ("kokoro_am_adam", "kokoro", {"voice": "am_adam", "lang_code": "a"}),
           ("kokoro_bm_george", "kokoro", {"voice": "bm_george", "lang_code": "b"}),
           ("piper_ryan", "piper", {"voice": "en_US-ryan-high"})],
    "pt-BR": [("adam_v3", "ref", {}),
              ("edge_antonio", "edge", {"voice": "pt-BR-AntonioNeural"}),
              ("edge_francisca", "edge", {"voice": "pt-BR-FranciscaNeural"}),
              ("kokoro_pm_alex", "kokoro", {"voice": "pm_alex", "lang_code": "p"}),
              ("kokoro_pf_dora", "kokoro", {"voice": "pf_dora", "lang_code": "p"}),
              ("piper_faber", "piper", {"voice": "pt_BR-faber-medium"})],
    "de": [("adam_v3", "ref", {}),
           ("edge_conrad", "edge", {"voice": "de-DE-ConradNeural"}),
           ("edge_killian", "edge", {"voice": "de-DE-KillianNeural"}),
           ("piper_thorsten", "piper", {"voice": "de_DE-thorsten-high"}),
           ("kokoro", "kokoro", {"unsupported": "Kokoro-82M has no German voices"})],
    "fr": [("adam_v3", "ref", {}),
           ("edge_henri", "edge", {"voice": "fr-FR-HenriNeural"}),
           ("edge_remy", "edge", {"voice": "fr-FR-RemyMultilingualNeural"}),
           ("kokoro_ff_siwis", "kokoro", {"voice": "ff_siwis", "lang_code": "f"}),
           ("piper_siwis", "piper", {"voice": "fr_FR-siwis-medium"})],
}


def sh(*a, **k):
    return subprocess.run(a, check=True, capture_output=True, text=True, **k)


def dur(p):
    try:
        return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p).stdout)
    except Exception:
        return 0.0


def to_wav(src, dst):
    sh("ffmpeg", "-v", "error", "-y", "-i", src, "-ar", str(SR), "-ac", "1", dst)


def cand_dir(lang, cid):
    d = os.path.join(RAW, lang, cid); os.makedirs(d, exist_ok=True); return d


def write_meta(d, **m):
    json.dump(m, open(os.path.join(d, "meta.json"), "w"), ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- engines
def run_edge(lang, cid, p):
    import asyncio, edge_tts
    d = cand_dir(lang, cid); t0 = time.time(); total = 0.0
    for i, t in enumerate(TEXTS[lang], 1):
        mp3 = os.path.join(d, f"s{i}.mp3")
        for a in range(4):
            try:
                asyncio.run(edge_tts.Communicate(t, p["voice"]).save(mp3)); break
            except Exception:
                if a == 3: raise
                time.sleep(2 + 2 * a)
        to_wav(mp3, os.path.join(d, f"s{i}.wav")); total += dur(os.path.join(d, f"s{i}.wav"))
    write_meta(d, engine="edge-tts", voice=p["voice"], status="ok", wall_s=round(time.time() - t0, 1), audio_s=round(total, 1), rtf=None,
               note="cloud service (Microsoft Edge read-aloud, unofficial endpoint); RTF not meaningful")


def piper_model(voice):
    code, name, q = voice.split("-"); fam = code.split("_")[0]
    base = f"https://huggingface.co/rhasspy/piper-voices/resolve/main/{fam}/{code}/{name}/{q}/{voice}"
    os.makedirs("piper_models", exist_ok=True); m = f"piper_models/{voice}.onnx"
    for ext, dst in ((".onnx", m), (".onnx.json", m + ".json")):
        if not os.path.exists(dst):
            urllib.request.urlretrieve(base + ext, dst)
    return m


def run_piper(lang, cid, p):
    d = cand_dir(lang, cid); m = piper_model(p["voice"]); t0 = time.time(); total = 0.0
    for i, t in enumerate(TEXTS[lang], 1):
        w = os.path.join(d, f"raw{i}.wav")
        r = subprocess.run([sys.executable, "-m", "piper", "-m", m, "-f", w], input=t, text=True, capture_output=True)
        if r.returncode != 0 or not os.path.exists(w):
            r = subprocess.run(["piper", "--model", m, "--output_file", w], input=t, text=True, capture_output=True)
        if not os.path.exists(w): raise RuntimeError("piper failed: " + (r.stderr or "")[-300:])
        to_wav(w, os.path.join(d, f"s{i}.wav")); total += dur(os.path.join(d, f"s{i}.wav"))
    wall = time.time() - t0
    write_meta(d, engine="piper", voice=p["voice"], model_mb=round(os.path.getsize(m) / 1e6, 1), status="ok", wall_s=round(wall, 1),
               audio_s=round(total, 1), rtf=round(wall / total, 3), note="RTF includes model load per sentence (CLI)")


_KP = {}


def run_kokoro(lang, cid, p):
    d = cand_dir(lang, cid)
    if p.get("unsupported"):
        write_meta(d, engine="kokoro", status="unsupported", note=p["unsupported"]); return
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    t0 = time.time(); pipe = _KP.get(p["lang_code"]) or KPipeline(lang_code=p["lang_code"]); _KP[p["lang_code"]] = pipe
    load = time.time() - t0; t1 = time.time(); total = 0.0
    for i, t in enumerate(TEXTS[lang], 1):
        chunks = [np.asarray(a) for _, _, a in pipe(t, voice=p["voice"]) if a is not None]
        audio = np.concatenate(chunks); w = os.path.join(d, f"raw{i}.wav"); sf.write(w, audio, 24000)
        to_wav(w, os.path.join(d, f"s{i}.wav")); total += len(audio) / 24000
    wall = time.time() - t1
    write_meta(d, engine="kokoro-82m", voice=p["voice"], status="ok", load_s=round(load, 1), wall_s=round(wall, 1), audio_s=round(total, 1),
               rtf=round(wall / total, 3), note="CPU, torch")


def run_vieneu(lang, cid, p):
    d = cand_dir(lang, cid); t0 = time.time()
    from vieneu import Vieneu
    kw = json.loads(os.environ.get("LAB_VIENEU_KW", "{}"))   # e.g. {"backbone_repo": "pnnbao-ump/VieNeu-TTS"} to pin an Apache-2.0 checkpoint
    tts = Vieneu(**kw); load = time.time() - t0; t1 = time.time(); total = 0.0
    hub = os.path.expanduser("~/.cache/huggingface/hub")
    repos = sorted(x for x in os.listdir(hub) if x.startswith("models--")) if os.path.isdir(hub) else []
    print("VieNeu kwargs", kw, "HF repos in cache:", repos, "pip:", sh(sys.executable, "-m", "pip", "show", "vieneu").stdout.split("\n")[1:3], flush=True)
    for i, t in enumerate(TEXTS[lang], 1):
        audio = tts.infer(text=t); w = os.path.join(d, f"raw{i}.wav"); tts.save(audio, w)
        to_wav(w, os.path.join(d, f"s{i}.wav")); total += dur(os.path.join(d, f"s{i}.wav"))
    wall = time.time() - t1
    write_meta(d, engine="vieneu", status="ok", load_s=round(load, 1), wall_s=round(wall, 1), audio_s=round(total, 1), rtf=round(wall / total, 3),
               hf_repos=repos, kwargs=kw, note="HF repos downloaded are listed in hf_repos: check each licence in hf_metadata.json")


def run_vixtts(lang, cid, p):
    d = cand_dir(lang, cid)
    import torch, soundfile as sf
    from huggingface_hub import snapshot_download
    from TTS.tts.configs.xtts_config import XttsConfig
    from TTS.tts.models.xtts import Xtts
    t0 = time.time(); ck = snapshot_download("capleaf/viXTTS")
    cfg = XttsConfig(); cfg.load_json(os.path.join(ck, "config.json")); m = Xtts.init_from_config(cfg)
    m.load_checkpoint(cfg, checkpoint_dir=ck, use_deepspeed=False); load = time.time() - t0
    # cloning reference = a synthetic (edge-tts) voice clip; NEVER a real person without consent
    ref = os.path.join(RAW, "vi", "edge_namminh", "s1.wav")
    if not os.path.exists(ref): raise RuntimeError("no reference clip (edge_namminh) in this job")
    lat, emb = m.get_conditioning_latents(audio_path=[ref]); t1 = time.time(); total = 0.0
    for i, t in enumerate(TEXTS[lang], 1):
        out = m.inference(t, "vi", lat, emb); w = os.path.join(d, f"raw{i}.wav"); sf.write(w, out["wav"], 24000)
        to_wav(w, os.path.join(d, f"s{i}.wav")); total += dur(os.path.join(d, f"s{i}.wav"))
    wall = time.time() - t1
    write_meta(d, engine="vixtts", status="ok", load_s=round(load, 1), wall_s=round(wall, 1), audio_s=round(total, 1), rtf=round(wall / total, 3),
               note="XTTS-v2 fine-tune, voice cloned from an edge-tts clip; Coqui CPML = non-commercial")


RUNNERS = {"edge": run_edge, "piper": run_piper, "kokoro": run_kokoro, "vieneu": run_vieneu, "vixtts": run_vixtts}


def cmd_synth(engine):
    for lang, lst in CANDS.items():
        for cid, eng, p in lst:
            if eng != engine: continue
            if engine in ("vieneu", "vixtts") and lang != "vi": continue
            if os.environ.get("LAB_ONLY") and f"{lang}/{cid}" != os.environ["LAB_ONLY"]: continue
            try:
                print(f"== {lang}/{cid}", flush=True); RUNNERS[engine](lang, cid, p)
            except Exception as e:
                traceback.print_exc(); write_meta(cand_dir(lang, cid), engine=engine, status="failed", error=repr(e)[:400])


# ---------------------------------------------------------------- merge / score
def norm_text(s):
    s = unicodedata.normalize("NFC", s).lower()
    return re.sub(r"[^\w]", "", s)


def cer(ref, hyp):
    a, b = norm_text(ref), norm_text(hyp)
    if not a: return None
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return round(prev[-1] / len(a), 4)


def build_track(lang, cid, wavs, out_mp3):
    sil = os.path.join(RAW, "_sil.wav")
    if not os.path.exists(sil):
        sh("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", "0.35", sil)
    lst = os.path.join(RAW, f"_{lang}_{cid}.txt")
    with open(lst, "w") as f:
        for i, w in enumerate(wavs):
            if i: f.write(f"file '{os.path.abspath(sil)}'\n")
            f.write(f"file '{os.path.abspath(w)}'\n")
    # identical chain for every candidate: concat -> atempo -> loudnorm -> mono 44.1k mp3
    sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-af",
       f"atempo={TEMPO},loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "1", "-b:a", "128k", out_mp3)


def cmd_merge():
    os.makedirs(OUT + "/blind", exist_ok=True); os.makedirs(OUT + "/key", exist_ok=True)
    # reference clips (cached ElevenLabs Adam v3): mp3 -> wav, same pipeline afterwards
    for lang in TEXTS:
        d = cand_dir(lang, "adam_v3")
        for i in (1, 2, 3): to_wav(os.path.join(HERE, "ref", f"{lang}_s{i}.mp3"), os.path.join(d, f"s{i}.wav"))
        write_meta(d, engine="elevenlabs", voice="Adam pNInz6obpgDQGcFmaJgB eleven_v3", status="ok", rtf=None, note="cached reference clips, 0 new characters in CI")
    from faster_whisper import WhisperModel
    asr = WhisperModel(os.environ.get("LAB_ASR", "small"), device="cpu", compute_type="int8")
    try:
        import torch
        mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
    except Exception as e:
        print("UTMOS unavailable:", repr(e)[:200]); mos = None
    answers, scores, blind_files = {}, {}, []
    rng = random.Random(int(os.environ.get("LAB_SEED", "20261202")))
    for lang, lst in CANDS.items():
        ok = []
        for cid, eng, p in lst:
            mp = os.path.join(RAW, lang, cid, "meta.json")
            meta = json.load(open(mp)) if os.path.exists(mp) else {"status": "missing"}
            scores.setdefault(lang, {})[cid] = dict(meta)
            if meta.get("status") == "ok": ok.append(cid)
        rng.shuffle(ok); letters = "ABCDEFGHIJ"
        answers[lang] = {}
        for k, cid in enumerate(ok):
            L = letters[k]; fn = f"{lang}_{L}.mp3"; out = os.path.join(OUT, "blind", fn)
            wavs = [os.path.join(RAW, lang, cid, f"s{i}.wav") for i in (1, 2, 3)]
            build_track(lang, cid, wavs, out); answers[lang][fn] = cid; blind_files.append(fn)
            s = scores[lang][cid]; s["file"] = fn; s["final_s"] = round(dur(out), 2)
            wl = "vi" if lang == "vi" else lang.split("-")[0]
            segs, _ = asr.transcribe(out, language=wl, beam_size=1, vad_filter=False)
            hyp = " ".join(x.text.strip() for x in segs); s["asr"] = hyp
            s["cer"] = cer(" ".join(TEXTS[lang]), hyp)
            if mos is not None:
                try:
                    import torchaudio
                    wav, sr = torchaudio.load(out); wav = torchaudio.functional.resample(wav, sr, 16000)
                    s["utmos"] = round(float(mos(wav, 16000).mean()), 2)
                except Exception as e:
                    s["utmos"] = None; s["utmos_err"] = repr(e)[:120]
            print(lang, fn, cid, "cer", s["cer"], "utmos", s.get("utmos"), "dur", s["final_s"], flush=True)
    json.dump(answers, open(OUT + "/key/answers.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"tempo": TEMPO, "loudnorm": "I=-16 TP=-1.5 LRA=11", "asr": os.environ.get("LAB_ASR", "small"), "texts": TEXTS, "scores": scores},
              open(OUT + "/key/scores.json", "w"), ensure_ascii=False, indent=1)
    lines = ["| lang | file | candidate | engine | CER | UTMOS* | dur s | RTF | status |", "|---|---|---|---|---|---|---|---|---|"]
    for lang, lst in CANDS.items():
        for cid, eng, p in lst:
            s = scores[lang][cid]
            lines.append(f"| {lang} | {s.get('file','-')} | {cid} | {s.get('engine', eng)} | {s.get('cer','-')} | {s.get('utmos','-')} | {s.get('final_s','-')} | {s.get('rtf','-')} | {s.get('status')} {s.get('note','') if s.get('status')!='ok' else ''} |")
    open(OUT + "/key/results.md", "w").write("\n".join(lines) + "\n\n*UTMOS is trained on English: a rough proxy for other languages.\n")
    open(OUT + "/blind/README.txt", "w").write(
        "Blind test: for each language listen to <lang>_A.mp3 .. and rank them (naturalness, clarity, story-telling energy).\n"
        "Every file has the same 3 sentences, atempo %.2f and loudnorm -16 LUFS. Do NOT open the other artifact (voice-lab-key) until you have ranked them.\n" % TEMPO)
    print("\n".join(lines))


# ---------------------------------------------------------------- hf metadata (licences) - free API, no token
def cmd_meta():
    os.makedirs(OUT + "/key", exist_ok=True); res = {}
    for mid in ["hexgrad/Kokoro-82M", "capleaf/viXTTS", "pnnbao-ump/VieNeu-TTS", "pnnbao-ump/VieNeu-TTS-0.3B-q4-gguf", "hynt/F5-TTS-Vietnamese-ViVoice",
                "rhasspy/piper-voices", "coqui/XTTS-v2", "speechbrain/tts-tacotron2-ljspeech"]:
        try:
            j = json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{mid}", timeout=30))
            res[mid] = {"license": (j.get("cardData") or {}).get("license"), "language": (j.get("cardData") or {}).get("language"),
                        "downloads": j.get("downloads"), "size_files": [(s["rfilename"]) for s in j.get("siblings", [])][:12]}
            if mid == "hexgrad/Kokoro-82M":
                pre = {}
                for s in j.get("siblings", []):
                    f = s["rfilename"]
                    if f.startswith("voices/"): pre.setdefault(os.path.basename(f)[:2], []).append(os.path.basename(f)[:-3])
                res[mid]["voice_prefixes"] = pre   # a=en-US b=en-GB e=es f=fr h=hi i=it j=ja p=pt-BR z=zh
        except Exception as e:
            res[mid] = {"error": repr(e)[:120]}
    json.dump(res, open(OUT + "/key/hf_metadata.json", "w"), indent=1); print(json.dumps(res, indent=1)[:3000])


# ---------------------------------------------------------------- karaoke test
def words_of(lang): return " ".join(TEXTS[lang]).split()


def est_times(words, total):
    w = [len(x) + 1 for x in words]; s = sum(w); t = 0.0; out = []
    for x, ww in zip(words, w):
        out.append((t, t + total * ww / s)); t += total * ww / s
    return out


def fill_gaps(ts, total):
    n = len(ts)
    for i in range(n):
        if ts[i] is None:
            a = max([j for j in range(i) if ts[j] is not None], default=None); b = min([j for j in range(i + 1, n) if ts[j] is not None], default=None)
            lo = ts[a][1] if a is not None else 0.0; hi = ts[b][0] if b is not None else total
            gap = [j for j in range(n) if ts[j] is None and (a is None or j > a) and (b is None or j < b)]
            step = (hi - lo) / len(gap); k = gap.index(i); ts[i] = (lo + k * step, lo + (k + 1) * step)
    return ts


def whisper_times(wav, lang, words, asr):
    import difflib
    segs, _ = asr.transcribe(wav, language=("vi" if lang == "vi" else lang.split("-")[0]), word_timestamps=True, beam_size=1)
    hw = [(norm_text(w.word), w.start, w.end) for s in segs for w in s.words]
    a = [norm_text(x) for x in words]; b = [h[0] for h in hw]; ts = [None] * len(words)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1): ts[i1 + k] = (hw[j1 + k][1], hw[j1 + k][2])
    return fill_gaps(ts, dur(wav)), sum(t is not None for t in ts)


def ctc_times(wav, lang, words):
    import torch
    from ctc_forced_aligner import load_audio, load_alignment_model, generate_emissions, preprocess_text, get_alignments, get_spans, postprocess_results
    model, tok = load_alignment_model("cpu", dtype=torch.float32)
    audio = load_audio(wav, model.dtype, "cpu"); em, stride = generate_emissions(model, audio, batch_size=4)
    text = " ".join(words); ts_, tx = preprocess_text(text, romanize=True, language={"vi": "vie", "en": "eng"}[lang])
    seg, sc, blank = get_alignments(em, ts_, tok); spans = get_spans(ts_, seg, blank); res = postprocess_results(tx, spans, stride, sc)
    return [(r["start"], r["end"]) for r in res]


def ass_file(words, ts, lang, path):
    def cs(x): return int(round(x * 100))
    def hms(x): h = int(x // 3600); m = int(x % 3600 // 60); return f"{h}:{m:02d}:{x % 60:05.2f}"
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 540\nPlayResY: 960\n\n[V4+ Styles]\n"
            "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
            "Style: K,DejaVu Sans,34,&H0000E5FF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,3,0,2,30,30,330,1\n\n"
            "[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n")
    n = [len(s.split()) for s in TEXTS[lang]]; i = 0; ev = []
    for c in n:
        seg = list(range(i, i + c)); i += c; s0 = ts[seg[0]][0]; s1 = ts[seg[-1]][1]; cur = s0; txt = ""
        for k in seg:
            if ts[k][0] > cur: txt += "{\\k%d}" % cs(ts[k][0] - cur)
            txt += "{\\k%d}%s " % (cs(ts[k][1] - ts[k][0]), words[k]); cur = ts[k][1]
        ev.append(f"Dialogue: 0,{hms(s0)},{hms(s1 + 0.3)},K,,0,0,0,,{txt.strip()}")
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


def cmd_karaoke():
    from faster_whisper import WhisperModel
    asr = WhisperModel(os.environ.get("LAB_ASR", "small"), device="cpu", compute_type="int8")
    os.makedirs(OUT + "/key/karaoke", exist_ok=True); report = {}
    for lang, cid in (("vi", "edge_namminh"), ("en", "edge_andrew")):
        wavs = [os.path.join(RAW, lang, cid, f"s{i}.wav") for i in (1, 2, 3)]
        sil = os.path.join(RAW, "_sil.wav")
        if not os.path.exists(sil):
            sh("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", "0.35", sil)
        lst = os.path.join(RAW, f"_k_{lang}.txt")
        open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" + (f"file '{os.path.abspath(sil)}'\n" if i < 2 else "") for i, x in enumerate(wavs)))
        wav = os.path.join(OUT, "key/karaoke", f"{lang}_{cid}.wav"); sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, wav)
        total = dur(wav); words = words_of(lang); methods = {}
        methods["estimate"] = est_times(words, total)
        try: methods["whisper_words"], matched = whisper_times(wav, lang, words, asr); report[f"{lang}_whisper_matched"] = f"{matched}/{len(words)}"
        except Exception as e: report[f"{lang}_whisper_err"] = repr(e)[:200]
        try: methods["ctc_forced_aligner"] = ctc_times(wav, lang, words)
        except Exception as e: report[f"{lang}_ctc_err"] = repr(e)[:200]
        ref = methods.get("ctc_forced_aligner") or methods.get("whisper_words")
        for name, ts in methods.items():
            if len(ts) != len(words): report[f"{lang}_{name}_err"] = f"{len(ts)} spans for {len(words)} words"; continue
            if ref is not None and ref is not ts and len(ref) == len(ts):
                report[f"{lang}_{name}_mean_abs_start_diff_vs_{'ctc' if methods.get('ctc_forced_aligner') else 'whisper'}_s"] = round(sum(abs(a[0] - b[0]) for a, b in zip(ts, ref)) / len(ts), 3)
            ass = os.path.join(OUT, "key/karaoke", f"{lang}_{name}.ass"); ass_file(words, ts, lang, ass)
            mp4 = os.path.join(OUT, "key/karaoke", f"{lang}_{name}.mp4")
            sh("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x101820:s=540x960:d={total + 0.5}", "-i", wav, "-vf", f"ass={ass}",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-shortest", mp4)
            json.dump([[round(a, 3), round(b, 3)] for a, b in ts], open(os.path.join(OUT, "key/karaoke", f"{lang}_{name}.json"), "w"))
        report[f"{lang}_audio_s"] = round(total, 1)
    json.dump(report, open(OUT + "/key/karaoke/report.json", "w"), indent=1); print(json.dumps(report, indent=1))


def cmd_vieneu():
    """vi-only VieNeu run (+ edge NamMinh reference) to see which checkpoint is used; blind-free, named files."""
    os.makedirs(OUT + "/vieneu", exist_ok=True)
    run_vieneu("vi", "vieneu", {}); d = os.path.join(RAW, "vi", "vieneu")
    build_track("vi", "vieneu", [os.path.join(d, f"s{i}.wav") for i in (1, 2, 3)], os.path.join(OUT, "vieneu", "vieneu_vi.mp3"))
    shutil_copy = __import__("shutil").copy; shutil_copy(os.path.join(d, "meta.json"), os.path.join(OUT, "vieneu", "meta.json"))


def cmd_expr(engine):
    """Expressive open models on CPU: chatterbox (MIT, multilingual) / qwen3 (Apache-2.0). Same 3 sentences, same ffmpeg chain, named files."""
    import numpy as np, soundfile as sf, torch
    od = os.path.join(OUT, engine); os.makedirs(od, exist_ok=True); rep = {}
    langs = ["en", "pt-BR", "de", "fr"]
    t0 = time.time()
    if engine == "chatterbox":
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        model = ChatterboxMultilingualTTS.from_pretrained(device="cpu"); sr = model.sr
        gen = lambda t, l: model.generate(t, language_id={"pt-BR": "pt"}.get(l, l.split("-")[0])).squeeze().cpu().numpy()
    else:
        from qwen_tts import Qwen3TTSModel
        model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice", device_map="cpu", dtype=torch.float32)
        names = {"en": "English", "pt-BR": "Portuguese", "de": "German", "fr": "French"}
        def gen(t, l):
            w, r = model.generate_custom_voice(text=t, language=names[l], speaker="Ryan"); globals()["_QSR"] = r; return np.asarray(w[0] if isinstance(w, (list, tuple)) else w).squeeze()
    rep["load_s"] = round(time.time() - t0, 1)
    for l in langs:
        try:
            d = cand_dir(l, engine); t1 = time.time(); total = 0.0
            for i, t in enumerate(TEXTS[l], 1):
                a = gen(t, l); r = sr if engine == "chatterbox" else globals()["_QSR"]
                w = os.path.join(d, f"raw{i}.wav"); sf.write(w, a, r); to_wav(w, os.path.join(d, f"s{i}.wav")); total += len(a) / r
            wall = time.time() - t1
            fn = f"{engine}_{ {'pt-BR': 'pt'}.get(l, l) }.mp3"
            build_track(l, engine, [os.path.join(d, f"s{i}.wav") for i in (1, 2, 3)], os.path.join(od, fn))
            rep[l] = {"status": "ok", "audio_s": round(total, 1), "wall_s": round(wall, 1), "rtf": round(wall / total, 2)}
        except Exception as e:
            traceback.print_exc(); rep[l] = {"status": "failed", "error": repr(e)[:300]}
    json.dump(rep, open(od + "/report.json", "w"), indent=1); print(rep)


VT = {  # VieNeu English-term test: raw vs Vietnamese phonetic respelling
    "orig_raw": TEXTS["vi"],
    "orig_phon": [t.replace("prompt caching", "prom ké-sinh").replace("token", "tô-ken") for t in TEXTS["vi"]],
    "terms_raw": ["Mở Chrome, vào ChatGPT rồi dán prompt vào ô chat.", "Mỗi token là một mảnh nhỏ, và caching giúp trả ít tiền hơn."],
    "terms_phon": ["Mở crôm, vào chát-gi-pi-ti rồi dán prom vào ô chát.", "Mỗi tô-ken là một mảnh nhỏ, và ké-sinh giúp trả ít tiền hơn."],
}


def cmd_vtune():
    """VieNeu v3 Turbo: licence of repos, phonetic respelling of English terms (CER raw vs phon), voice/parameter options, tempo 1.22."""
    import inspect
    from vieneu import Vieneu
    from faster_whisper import WhisperModel
    od = os.path.join(OUT, "vtune"); os.makedirs(od, exist_ok=True); rep = {"api": {}, "runs": {}}
    tts = Vieneu(); rep["api"]["infer_sig"] = str(inspect.signature(tts.infer)); rep["api"]["methods"] = [m for m in dir(tts) if not m.startswith("_")]
    voices = []
    for m in ("list_preset_voices", "list_voices", "get_preset_voices"):
        if hasattr(tts, m):
            try: voices = list(getattr(tts, m)()); rep["api"]["voices"] = [str(v) for v in voices][:20]; break
            except Exception as e: rep["api"][m + "_err"] = repr(e)[:150]
    asr = WhisperModel(os.environ.get("LAB_ASR", "small"), device="cpu", compute_type="int8")
    sig = rep["api"]["infer_sig"]
    configs = [("default", {})]
    if "temperature" in sig: configs += [("temp0.5", {"temperature": 0.5}), ("temp1.0", {"temperature": 1.0})]
    for v in voices[:3]:
        vid = v[1] if isinstance(v, (list, tuple)) else v
        if "voice" in sig: configs.append((f"voice_{str(vid)[:20]}", {"voice": vid}))
    for cname, kw in configs:
        for vname, texts in VT.items():
            if cname != "default" and vname != "orig_phon": continue
            try:
                d = cand_dir("vi", f"vt_{cname}_{vname}"); wavs = []
                for i, t in enumerate(texts, 1):
                    a = tts.infer(text=t, **kw); w = os.path.join(d, f"raw{i}.wav"); tts.save(a, w); to_wav(w, os.path.join(d, f"s{i}.wav")); wavs.append(os.path.join(d, f"s{i}.wav"))
                fn = f"vieneu_{cname}_{vname}.mp3"; build_track("vi", f"vt_{cname}_{vname}", wavs, os.path.join(od, fn))
                segs, _ = asr.transcribe(os.path.join(od, fn), language="vi", beam_size=1); hyp = " ".join(x.text.strip() for x in segs)
                rep["runs"][fn] = {"asr": hyp, "cer_vs_raw": cer(" ".join(VT[vname.split("_")[0] + "_raw"]), hyp), "cer_vs_phon": cer(" ".join(VT[vname.split("_")[0] + "_phon"]), hyp), "dur_s": round(dur(os.path.join(od, fn)), 2)}
            except Exception as e:
                rep["runs"][f"{cname}_{vname}"] = {"error": repr(e)[:200]}
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(rep, ensure_ascii=False, indent=1)[:4000])


def cmd_vlic():
    os.makedirs(OUT + "/vtune", exist_ok=True); res = {}
    for mid in ["pnnbao-ump/VieNeu-TTS-v3-Turbo", "OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX", "OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano"]:
        try:
            j = json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{mid}", timeout=30)); cd = j.get("cardData") or {}
            res[mid] = {"license": cd.get("license"), "license_name": cd.get("license_name"), "license_link": cd.get("license_link"), "base_model": cd.get("base_model"), "files": [x["rfilename"] for x in j.get("siblings", [])][:25]}
            for fn in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
                try: res[mid]["license_text_head"] = urllib.request.urlopen(f"https://huggingface.co/{mid}/raw/main/{fn}", timeout=30).read(700).decode("utf8", "replace"); break
                except Exception: pass
            try: res[mid]["readme_license_lines"] = [l for l in urllib.request.urlopen(f"https://huggingface.co/{mid}/raw/main/README.md", timeout=30).read().decode("utf8", "replace").splitlines() if "licen" in l.lower()][:12]
            except Exception: pass
        except Exception as e:
            res[mid] = {"error": repr(e)[:150]}
    json.dump(res, open(OUT + "/vtune/licences.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(res, indent=1, ensure_ascii=False)[:4000])


_ASR = {}


def asr_text(path, lang):
    from faster_whisper import WhisperModel
    m = _ASR.get("m") or WhisperModel(os.environ.get("LAB_ASR", "small"), device="cpu", compute_type="int8"); _ASR["m"] = m
    segs, _ = m.transcribe(path, language=lang, beam_size=1)
    return " ".join(x.text.strip() for x in segs)


def ascii_name(x):
    return re.sub(r"[^A-Za-z0-9]+", "_", unicodedata.normalize("NFKD", x.replace("đ", "d").replace("Đ", "D")).encode("ascii", "ignore").decode()).strip("_")


def cmd_r2vieneu():
    """Round 2 (VieNeu v3 Turbo): every preset voice x 3 vi sentences (raw text, temp 0.5, x1.22); English + code-switch test; 'prompt' pronunciation variants."""
    from vieneu import Vieneu
    od = os.path.join(OUT, "r2vieneu"); os.makedirs(od, exist_ok=True); rep = {"voices": {}, "en": {}, "prompt": {}}
    tts = Vieneu(); voices = [tuple(v) if isinstance(v, (list, tuple)) else (str(v), v) for v in tts.list_preset_voices()]
    # model card lines about language support
    for mid in ("pnnbao-ump/VieNeu-TTS-v3-Turbo",):
        try: rep["card_language_lines"] = [l for l in urllib.request.urlopen(f"https://huggingface.co/{mid}/raw/main/README.md", timeout=30).read().decode("utf8", "replace").splitlines() if re.search(r"english|tiếng anh|code.?switch|bilingual|multilingual|song ngữ", l, re.I)][:15]
        except Exception as e: rep["card_language_lines"] = [repr(e)[:100]]

    def say(texts, vid, name, lang, **kw):
        d = cand_dir("vi", "r2_" + name); wavs = []
        for i, t in enumerate(texts, 1):
            a = tts.infer(text=t, voice=vid, **kw); w = os.path.join(d, f"raw{i}.wav"); tts.save(a, w); to_wav(w, os.path.join(d, f"s{i}.wav")); wavs.append(os.path.join(d, f"s{i}.wav"))
        out = os.path.join(od, name + ".mp3"); build_track("vi", "r2_" + name, wavs, out)
        return out, asr_text(out, lang)

    for label, vid in voices:
        try:
            nm = "vieneu_" + ascii_name(str(vid)); out, hyp = say(TEXTS["vi"], vid, nm, "vi", temperature=0.5)
            rep["voices"][nm] = {"label": label, "cer": cer(" ".join(TEXTS["vi"]), hyp), "dur_s": round(dur(out), 2), "asr": hyp}
        except Exception as e: rep["voices"][str(vid)] = {"error": repr(e)[:200]}
    mix = "Mở Chrome, dán prompt vào ChatGPT rồi bật prompt caching để tiết kiệm token."
    for vid in ("Thiện Minh", "Trúc Ly"):
        for tag, texts, lang in (("en", TEXTS["en"], "en"), ("mix", [mix], "vi")):
            try:
                nm = f"vieneu_{ascii_name(vid)}_{tag}"; out, hyp = say(texts, vid, nm, lang, temperature=0.5)
                rep["en"][nm] = {"cer": cer(" ".join(texts), hyp), "asr": hyp, "dur_s": round(dur(out), 2)}
            except Exception as e: rep["en"][f"{vid}_{tag}"] = {"error": repr(e)[:200]}
    base = "Hãy dán prompt này vào ô chat rồi gửi."
    variants = {"raw": (base, {}), "prom_po": (base.replace("prompt", "prom-pờ"), {}), "prom": (base.replace("prompt", "prôm"), {}), "pd_ipa": (base, {"phoneme_dict": {"prompt": "prɒmpt"}}), "pd_vi": (base, {"phoneme_dict": {"prompt": "prôm pờ"}})}
    for k, (t, kw) in variants.items():
        try:
            out, hyp = say([t], "Thiện Minh", f"vieneu_prompt_{k}", "vi", temperature=0.5, **kw)
            rep["prompt"][k] = {"asr": hyp, "has_prompt_word": "prompt" in hyp.lower()}
        except Exception as e: rep["prompt"][k] = {"error": repr(e)[:200]}
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(rep, ensure_ascii=False, indent=1)[:5000])


def cmd_r2qwenvi():
    """Qwen3-TTS 0.6B reading Vietnamese (not an officially supported language): language=Auto/Vietnamese, speaker Ryan + another; ASR CER."""
    import numpy as np, soundfile as sf, torch
    from qwen_tts import Qwen3TTSModel
    od = os.path.join(OUT, "r2qwenvi"); os.makedirs(od, exist_ok=True); rep = {}
    model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice", device_map="cpu", dtype=torch.float32)
    spk = []
    for m in ("get_supported_speakers", "list_speakers", "supported_speakers"):
        if hasattr(model, m):
            try: x = getattr(model, m); spk = list(x() if callable(x) else x); break
            except Exception as e: rep["speakers_err"] = repr(e)[:120]
    rep["speakers"] = [str(x) for x in spk][:30]
    other = next((x for x in spk if str(x).lower() != "ryan"), "Aiden")
    for sp, lg in (("Ryan", "Auto"), ("Ryan", "Vietnamese"), (other, "Auto")):
        key = f"qwen3vi_{sp}_{lg}"
        try:
            d = cand_dir("vi", key); t1 = time.time(); total = 0.0
            for i, t in enumerate(TEXTS["vi"], 1):
                w, r = model.generate_custom_voice(text=t, language=lg, speaker=sp); a = np.asarray(w[0] if isinstance(w, (list, tuple)) else w).squeeze()
                wp = os.path.join(d, f"raw{i}.wav"); sf.write(wp, a, r); to_wav(wp, os.path.join(d, f"s{i}.wav")); total += len(a) / r
            out = os.path.join(od, key + ".mp3"); build_track("vi", key, [os.path.join(d, f"s{i}.wav") for i in (1, 2, 3)], out)
            hyp = asr_text(out, "vi"); rep[key] = {"cer": cer(" ".join(TEXTS["vi"]), hyp), "asr": hyp, "rtf": round((time.time() - t1) / total, 2)}
        except Exception as e:
            traceback.print_exc(); rep[key] = {"error": repr(e)[:300]}
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(rep, ensure_ascii=False, indent=1)[:4000])


def cmd_r2kokoro():
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    od = os.path.join(OUT, "r2kokoro"); os.makedirs(od, exist_ok=True); rep = {}
    plan = [("en", "a", v) for v in ("am_liam", "am_michael", "am_eric", "am_echo", "am_puck", "am_onyx", "af_heart", "af_nicole", "af_sky", "af_bella")] + \
           [("en", "b", v) for v in ("bm_lewis", "bm_daniel")] + [("pt-BR", "p", v) for v in ("pm_alex", "pm_santa", "pf_dora")] + [("fr", "f", "ff_siwis")]
    pipes = {}
    for lang, code, v in plan:
        key = f"kokoro_{lang.split('-')[0] if lang != 'pt-BR' else 'pt'}_{v}"
        try:
            pipe = pipes.get(code) or KPipeline(lang_code=code); pipes[code] = pipe
            d = cand_dir(lang, key); t1 = time.time(); total = 0.0
            for i, t in enumerate(TEXTS[lang], 1):
                a = np.concatenate([np.asarray(x) for _, _, x in pipe(t, voice=v, speed=1.0) if x is not None]); w = os.path.join(d, f"raw{i}.wav"); sf.write(w, a, 24000)
                to_wav(w, os.path.join(d, f"s{i}.wav")); total += len(a) / 24000
            build_track(lang, key, [os.path.join(d, f"s{i}.wav") for i in (1, 2, 3)], os.path.join(od, key + ".mp3")); rep[key] = {"rtf": round((time.time() - t1) / total, 2), "audio_s": round(total, 1)}
        except Exception as e:
            traceback.print_exc(); rep[key] = {"error": repr(e)[:200]}
    json.dump(rep, open(od + "/report.json", "w"), indent=1); print(rep)


EMO_VI = [
    ("Bạn từng dặn AI một điều, rồi nó quên mất? Khoan đã... không phải lỗi của bạn đâu. Lý do nằm ở một thứ rất nhỏ: token.",
     "Bạn từng dặn AI một điều, rồi nó quên mất? [thở dài] Khoan đã... không phải lỗi của bạn đâu! Lý do nằm ở một thứ rất nhỏ: [hắng giọng] token."),
    ("Mỗi cuộc trò chuyện giống như một chiếc bàn. Chiếc bàn có khoảng hai trăm nghìn token; đầy rồi thì phần đầu bị đẩy ra ngoài. Nghe vô lý, nhưng đúng là vậy!",
     "Mỗi cuộc trò chuyện giống như một chiếc bàn. Chiếc bàn có khoảng hai trăm nghìn token; đầy rồi thì phần đầu bị đẩy ra ngoài. [cười] Nghe vô lý, nhưng đúng là vậy!"),
    ("Cách xử lý thì đơn giản: mở chat mới cho mỗi việc, và nhờ AI tóm tắt trước khi đi tiếp. Thử đi, bạn sẽ thấy khác ngay!",
     "Cách xử lý thì đơn giản: mở chat mới cho mỗi việc, và nhờ AI tóm tắt trước khi đi tiếp. [cười] Thử đi, bạn sẽ thấy khác ngay!"),
]
EMO_EN = [
    "Ever told your AI something, and it forgot? Hold on. It's not your fault. The reason is something tiny: a token.",
    "Think of every chat as a desk. That desk holds about two hundred thousand tokens. When it's full, the oldest part falls off. Sounds unfair, but that's how it works!",
    "The fix is simple. Open a fresh chat for each task, and ask the AI for a summary before you continue. Try it, and you'll feel the difference!",
]
EMO_EN_PUNCT = [
    "Ever told your AI something... and it forgot? Hold on \u2014 it's not your fault! The reason is something tiny: a token.",
    "Think of every chat as a desk. That desk holds about two hundred thousand tokens. And when it's full... the oldest part falls off. Sounds unfair, right? But that's how it works!",
    "The fix is simple: open a fresh chat for each task, and ask the AI for a summary \u2014 before you continue. Try it! You'll feel the difference.",
]


def build_gap_track(wavs, gaps, out):
    parts = []
    for i, (w, g) in enumerate(zip(wavs, gaps)):
        parts.append(w)
        if i < len(wavs) - 1:
            sf_ = os.path.join(RAW, f"_gap_{int(g * 1000)}.wav")
            if not os.path.exists(sf_): sh("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", str(g), sf_)
            parts.append(sf_)
    lst = out + ".txt"
    open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-af", f"atempo={TEMPO},loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "1", "-b:a", "128k", out)
    os.remove(lst)


def cmd_emotion_vieneu():
    """VieNeu v3 Turbo emotion cues ([cười] [thở dài] [hắng giọng], experimental per the model card): 3 storytelling paragraphs with and without cues, x1.22."""
    from vieneu import Vieneu
    od = os.path.join(OUT, "emotion_vieneu"); os.makedirs(od, exist_ok=True); rep = {}
    tts = Vieneu()
    try: rep["default_voice_resolved"] = str(tts.resolve_voice_name(None))
    except Exception as e: rep["default_voice_resolved"] = "n/a " + repr(e)[:80]
    rep["default_voice_param"] = "voice=None -> README says default voice = Minh Quân"
    cfgs = [("default_t0.8", None, 0.8), ("default_t0.5", None, 0.5)] + [(ascii_name(v) + "_t0.8", v, 0.8) for v in ("Trúc Ly", "Thiện Minh", "Mỹ Duyên", "Mai Anh")]
    for cname, vid, temp in cfgs:
        for var, idx in (("plain", 0), ("tags", 1)):
            key = f"vieneu_emo_{cname}_{var}"
            try:
                d = cand_dir("vi", key); wavs = []
                for i, pair in enumerate(EMO_VI, 1):
                    a = tts.infer(text=pair[idx], **({"voice": vid} if vid else {}), temperature=temp); w = os.path.join(d, f"raw{i}.wav"); tts.save(a, w); to_wav(w, os.path.join(d, f"s{i}.wav")); wavs.append(os.path.join(d, f"s{i}.wav"))
                out = os.path.join(od, key + ".mp3"); build_track("vi", key, wavs, out); hyp = asr_text(out, "vi")
                rep[key] = {"dur_s": round(dur(out), 1), "asr": hyp, "tag_words_read_aloud": [t for t in ("cười", "thở dài", "hắng giọng") if t in hyp.lower()] if var == "tags" else []}
            except Exception as e:
                traceback.print_exc(); rep[key] = {"error": repr(e)[:200]}
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(rep, ensure_ascii=False, indent=1)[:4000])


def cmd_emotion_kokoro():
    """Kokoro am_puck expressiveness without other models: plain / punctuation / per-sentence speed 0.95-1.05 / variable pauses."""
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="a"); od = os.path.join(OUT, "emotion_kokoro"); os.makedirs(od, exist_ok=True); rep = {}

    def synth(t, speed, path):
        a = np.concatenate([np.asarray(x) for _, _, x in pipe(t, voice="am_puck", speed=speed) if x is not None]); sf.write(path, a, 24000); return path

    def sents(txt): return [x.strip() for x in re.findall(r"[^.?!]+[.?!]+|[^.?!]+$", txt) if x.strip()]
    variants = {"A_plain": (EMO_EN, lambda i, j, s: 1.0, lambda s: 0.35),
                "B_punct": (EMO_EN_PUNCT, lambda i, j, s: 1.0, lambda s: 0.35),
                "C_speed": (EMO_EN, lambda i, j, s: [0.95, 0.95, 1.0, 1.05][min(j, 3)] if not s.endswith("!") else 1.05, lambda s: 0.35),
                "D_pauses": (EMO_EN_PUNCT, lambda i, j, s: 0.97 if s.endswith("?") else 1.0, lambda s: 0.7 if s.endswith(("?", ":")) else (0.5 if s.endswith("!") else 0.25))}
    for name, (paras, spd, gap) in variants.items():
        key = f"kokoro_puck_{name}"
        try:
            d = cand_dir("en", key); wavs = []; gaps = []; n = 0
            for i, para in enumerate(paras):
                ss = sents(para)
                for j, sn in enumerate(ss):
                    n += 1; wavs.append(synth(sn, spd(i, j, sn), os.path.join(d, f"r{n}.wav"))); w2 = os.path.join(d, f"s{n}.wav"); to_wav(wavs[-1], w2); wavs[-1] = w2
                    gaps.append(gap(sn) + (0.35 if j == len(ss) - 1 and i < len(paras) - 1 else 0))
            out = os.path.join(od, key + ".mp3"); build_gap_track(wavs, gaps, out); rep[key] = {"sentences": n, "dur_s": round(dur(out), 1)}
        except Exception as e:
            traceback.print_exc(); rep[key] = {"error": repr(e)[:200]}
    json.dump(rep, open(od + "/report.json", "w"), indent=1); print(rep)


def audio_metrics(path, lang, ref_text, tags_expected=()):
    import numpy as np, librosa
    y, sr = librosa.load(path, sr=16000, mono=True); d = len(y) / sr
    f0, vf, _ = librosa.pyin(y, fmin=65, fmax=450, sr=sr, frame_length=1024)
    v = f0[~np.isnan(f0)]; st = 12 * np.log2(v / np.median(v)) if len(v) > 20 else np.array([0.0])
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0]; db = 20 * np.log10(rms + 1e-6); act = db[db > db.max() - 35]
    iv = librosa.effects.split(y, top_db=35, frame_length=1024, hop_length=256); gaps = [(iv[i + 1][0] - iv[i][1]) / sr for i in range(len(iv) - 1)]; gaps = [g for g in gaps if g > 0.08]
    hyp = asr_text(path, lang); ws = re.findall(r"\w+", hyp.lower()); tri = [tuple(ws[i:i + 3]) for i in range(len(ws) - 2)]
    rep3 = len(tri) - len(set(tri)); rw = re.findall(r"\w+", ref_text.lower())
    return {"dur_s": round(d, 1), "chars_per_s": round(len(ref_text) / d, 1), "f0_std_st": round(float(np.std(st)), 2), "f0_p10_p90_st": round(float(np.percentile(st, 90) - np.percentile(st, 10)), 2),
            "voiced_ratio": round(float(len(v) / max(1, len(f0))), 2), "energy_std_db": round(float(np.std(act)), 2), "pauses_n": len(gaps), "pause_mean_s": round(float(np.mean(gaps)) if gaps else 0, 2),
            "pause_p90_s": round(float(np.percentile(gaps, 90)) if gaps else 0, 2), "pauses_gt_0.6": int(sum(g > 0.6 for g in gaps)), "pause_ratio": round(float(sum(gaps) / d), 2),
            "cer": cer(ref_text, hyp), "tags_read_aloud": [t for t in tags_expected if t in hyp.lower()], "repeat_3grams": rep3, "len_ratio_asr_ref": round(len(ws) / max(1, len(rw)), 2),
            "peak": round(float(np.max(np.abs(y))), 3), "asr": hyp[:400]}


def cmd_analyze():
    od = os.path.join(OUT, "analysis"); os.makedirs(od, exist_ok=True); res = {}
    en_ref = " ".join(EMO_EN); vi_ref = " ".join(p[0] for p in EMO_VI)
    for f in sorted(os.listdir("in/emotion_kokoro")) if os.path.isdir("in/emotion_kokoro") else []:
        if f.endswith(".mp3"):
            try: res[f] = audio_metrics(os.path.join("in/emotion_kokoro", f), "en", en_ref)
            except Exception as e: res[f] = {"error": repr(e)[:200]}
    for f in sorted(os.listdir("in/emotion_vieneu")) if os.path.isdir("in/emotion_vieneu") else []:
        if f.endswith(".mp3"):
            try: res[f] = audio_metrics(os.path.join("in/emotion_vieneu", f), "vi", vi_ref, ("cười", "thở dài", "hắng giọng") if "_tags" in f else ())
            except Exception as e: res[f] = {"error": repr(e)[:200]}
    json.dump(res, open(od + "/metrics.json", "w"), ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    cols = ["dur_s", "chars_per_s", "f0_std_st", "f0_p10_p90_st", "energy_std_db", "pauses_n", "pause_mean_s", "pause_p90_s", "pauses_gt_0.6", "pause_ratio", "cer", "repeat_3grams", "len_ratio_asr_ref", "peak"]
    lines = ["| file | " + " | ".join(cols) + " | tags_read |", "|" + "---|" * (len(cols) + 2)]
    for f, m in res.items(): lines.append(f"| {f} | " + " | ".join(str(m.get(c, "")) for c in cols) + f" | {m.get('tags_read_aloud', '')} |" if "error" not in m else f"| {f} | ERR {m['error']}")
    open(od + "/metrics.md", "w").write("\n".join(lines) + "\n"); print("\n".join(lines))


def cmd_andrew():
    """Same 3 sentences in 5 languages with en-US-AndrewMultilingualNeural (+ plain AndrewNeural for en), clearly named, tempo + loudnorm."""
    os.makedirs(OUT + "/andrew", exist_ok=True); rep = {}
    jobs = [(l, "en-US-AndrewMultilingualNeural", f"andrew_{ {'pt-BR':'pt'}.get(l, l) }") for l in TEXTS] + [("en", "en-US-AndrewNeural", "andrew_plain_en")]
    for lang, voice, name in jobs:
        try:
            cid = name; run_edge(lang, cid, {"voice": voice})
            build_track(lang, cid, [os.path.join(RAW, lang, cid, f"s{i}.wav") for i in (1, 2, 3)], os.path.join(OUT, "andrew", name + ".mp3")); rep[name] = "ok"
        except Exception as e:
            rep[name] = "failed: " + repr(e)[:200]
    json.dump(rep, open(OUT + "/andrew/report.json", "w"), indent=1); print(rep)


def cmd_quick():
    """vi-only quick test: edge-tts HoaiMy + NamMinh (+ existing cached Adam reference), blind names, same tempo/loudnorm."""
    ids = []
    for cid, eng, p in CANDS["vi"]:
        if cid in ("edge_hoaimy", "edge_namminh"): run_edge("vi", cid, p); ids.append(cid)
    d = cand_dir("vi", "adam_v3")
    for i in (1, 2, 3): to_wav(os.path.join(HERE, "ref", f"vi_s{i}.mp3"), os.path.join(d, f"s{i}.wav"))
    ids.append("adam_v3"); random.Random(int(os.environ.get("LAB_SEED", "7"))).shuffle(ids)
    os.makedirs(OUT + "/blind", exist_ok=True); os.makedirs(OUT + "/key", exist_ok=True); key = {}
    for L, cid in zip("ABC", ids):
        fn = f"vi_{L}.mp3"; build_track("vi", cid, [os.path.join(RAW, "vi", cid, f"s{i}.wav") for i in (1, 2, 3)], os.path.join(OUT, "blind", fn)); key[fn] = cid
    json.dump(key, open(OUT + "/key/answers.json", "w"), indent=1); json.dump(TEXTS["vi"], open(OUT + "/key/texts.json", "w"), ensure_ascii=False, indent=1)
    print(key)


DESIGN = {
    "en": "Young male tech reviewer, enthusiastic, confident, clear, professional. High energy but never shouting, friendly, natural American English, fast-paced.",
    "de": "Young male tech reviewer with a native German accent, enthusiastic, confident, clear, professional. High energy but never shouting, friendly, fast-paced.",
    "pt-BR": "Young male tech reviewer with a native Brazilian Portuguese accent, enthusiastic, confident, clear, professional. High energy but never shouting, friendly, fast-paced.",
    "fr": "Young male tech reviewer with a native French accent from France, enthusiastic, confident, clear, professional. High energy but never shouting, friendly, fast-paced.",
}
Q3NAMES = {"en": "English", "pt-BR": "Portuguese", "de": "German", "fr": "French"}


def cmd_voices2(part):
    """voices2: qwen = Qwen3 0.6B CustomVoice Aiden en/pt/de/fr (+speaker list); design = Qwen3 1.7B VoiceDesign en/pt/de/fr; vieneu = vi Mai Anh / Hai Dang / Thien Minh. Same 3 sentences, x1.22 chain, ASR CER."""
    import numpy as np, soundfile as sf, torch
    od = os.path.join(OUT, "voices2_" + part); os.makedirs(od, exist_ok=True); rep = {}

    def finish(lang, key, wavs, wall, total, extra=None):
        out = os.path.join(od, key + ".mp3"); build_track(lang, key, wavs, out)
        hyp = asr_text(out, lang.split("-")[0])
        rep[key] = {"cer": cer(" ".join(TEXTS[lang]), hyp), "dur_s": round(dur(out), 2), "rtf": round(wall / total, 2), "asr": hyp, **(extra or {})}

    if part == "vieneu":
        from vieneu import Vieneu
        tts = Vieneu(); voices = [tuple(v) if isinstance(v, (list, tuple)) else (str(v), v) for v in tts.list_preset_voices()]
        rep["all_voices"] = [[str(a), str(b)] for a, b in voices]
        for want in ("Mai Anh", "Hải Đăng", "Thiện Minh"):
            try:
                vid = next((b for a, b in voices if ascii_name(str(a)).lower() == ascii_name(want).lower() or ascii_name(str(b)).lower() == ascii_name(want).lower()), want)
                key = "voices2_vi_vieneu_" + ascii_name(want); d = cand_dir("vi", key); t1 = time.time(); wavs = []
                for i, t in enumerate(TEXTS["vi"], 1):
                    a = tts.infer(text=t, voice=vid, temperature=0.8); w = os.path.join(d, f"raw{i}.wav"); tts.save(a, w); to_wav(w, os.path.join(d, f"s{i}.wav")); wavs.append(os.path.join(d, f"s{i}.wav"))
                wall = time.time() - t1; finish("vi", key, wavs, wall, sum(dur(w) for w in wavs), {"voice": str(vid)})
            except Exception as e:
                traceback.print_exc(); rep[want] = {"error": repr(e)[:200]}
    else:
        from qwen_tts import Qwen3TTSModel
        mid = "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice" if part == "qwen" else "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"
        t0 = time.time(); model = Qwen3TTSModel.from_pretrained(mid, device_map="cpu", dtype=torch.float32); rep["load_s"] = round(time.time() - t0, 1)
        for fn in ("get_supported_speakers", "get_supported_languages"):
            try: rep[fn] = getattr(model, fn)()
            except Exception as e: rep[fn] = repr(e)[:100]
        for lang in ("en", "pt-BR", "de", "fr"):
            tag = {"pt-BR": "pt"}.get(lang, lang)
            key = f"voices2_{tag}_" + ("qwen3_aiden" if part == "qwen" else "qwen3design")
            try:
                d = cand_dir(lang, key); t1 = time.time(); wavs = []
                for i, t in enumerate(TEXTS[lang], 1):
                    if part == "qwen": w_, r = model.generate_custom_voice(text=t, language=Q3NAMES[lang], speaker="Aiden")
                    else: w_, r = model.generate_voice_design(text=t, language=Q3NAMES[lang], instruct=DESIGN[lang])
                    a = np.asarray(w_[0] if isinstance(w_, (list, tuple)) else w_).squeeze(); w = os.path.join(d, f"raw{i}.wav"); sf.write(w, a, r); to_wav(w, os.path.join(d, f"s{i}.wav")); wavs.append(os.path.join(d, f"s{i}.wav"))
                wall = time.time() - t1; finish(lang, key, wavs, wall, sum(dur(w) for w in wavs), {"instruct": DESIGN[lang]} if part == "design" else None)
            except Exception as e:
                traceback.print_exc(); rep[key] = {"error": repr(e)[:300]}
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1, default=str); print(json.dumps(rep, ensure_ascii=False, indent=1, default=str)[:4000])


CV_REF = "Chào bạn, hôm nay mình sẽ chỉ cho bạn một mẹo nhỏ để dùng trợ lý AI hiệu quả hơn. Chỉ cần vài phút thôi, bạn sẽ thấy rất khác."
CV_MIX = "Mở Chrome, dán prompt vào ChatGPT rồi bật prompt caching để tiết kiệm token."
CV_TERMS = ("chrome", "chatgpt", "prompt", "caching", "token")
CV_DESIGN_VI = "Young Vietnamese male tech reviewer with a native Northern Vietnamese accent, enthusiastic, confident, clear, professional. High energy but never shouting, friendly, fast-paced."


def strip_dia(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.replace("\u0111", "d").replace("\u0110", "D")) if unicodedata.category(c) != "Mn")


def cv_metrics(mp3, texts, wall=None):
    hyp = asr_text(mp3, "vi"); ref = " ".join(texts); c = cer(ref, hyp); cn = cer(strip_dia(ref), strip_dia(hyp))
    flat = strip_dia(norm_text(hyp))
    m = {"cer": c, "cer_no_tone": cn, "tone_gap": round((c or 0) - (cn or 0), 4), "dur_s": round(dur(mp3), 2), "asr": hyp}
    m["terms_heard"] = [t for t in CV_TERMS if t in flat and t in strip_dia(norm_text(ref))]
    m["terms_expected"] = [t for t in CV_TERMS if t in strip_dia(norm_text(ref))]
    if wall is not None: m["wall_s"] = round(wall, 1)
    return m


def spk_sim(a, b):
    """cosine of ECAPA speaker embeddings (speechbrain); None if unavailable."""
    try:
        import torch, soundfile as sf
        from speechbrain.inference.speaker import EncoderClassifier
        if "enc" not in _ASR: _ASR["enc"] = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="pretrained_ecapa", run_opts={"device": "cpu"})
        embs = []
        for p in (a, b):
            w16 = p + ".16k.wav"; sh("ffmpeg", "-v", "error", "-y", "-i", p, "-ar", "16000", "-ac", "1", w16)
            x, _ = sf.read(w16, dtype="float32"); embs.append(_ASR["enc"].encode_batch(torch.from_numpy(x).unsqueeze(0)).squeeze())
        return round(float(torch.nn.functional.cosine_similarity(embs[0], embs[1], dim=0)), 4)
    except Exception as e:
        return "n/a: " + repr(e)[:80]


def vieneu_lookup(tts, want):
    voices = [tuple(v) if isinstance(v, (list, tuple)) else (str(v), v) for v in tts.list_preset_voices()]
    return next((b for a, b in voices if ascii_name(str(a)).lower() == ascii_name(want).lower() or ascii_name(str(b)).lower() == ascii_name(want).lower()), want)


def cmd_clonevi(part):
    """clonevi ref: VieNeu reference clips (default + Hai Dang) + baseline vi; clone: Qwen3-TTS-Base 0.6B voice clone from those refs, metrics vs VieNeu; design: Qwen3 CustomVoice 0.6B (Aiden/Ryan) + VoiceDesign 1.7B reading Vietnamese."""
    import numpy as np, soundfile as sf
    T = TEXTS["vi"] + [CV_MIX]; rep = {}; os.makedirs(RAW, exist_ok=True)
    if part == "ref":
        from vieneu import Vieneu
        od = os.path.join(OUT, "clonevi_ref"); os.makedirs(od, exist_ok=True)
        tts = Vieneu()
        for name, want in (("default", None), ("haidang", "H\u1ea3i \u0110\u0103ng")):
            try:
                kw = {} if want is None else {"voice": vieneu_lookup(tts, want)}
                a = tts.infer(text=CV_REF, temperature=0.8, **kw); raw = os.path.join(od, f"{name}_ref_raw.wav"); tts.save(a, raw); to_wav(raw, os.path.join(od, f"{name}_ref.wav")); os.remove(raw)
                rep[name] = {"ref_s": round(dur(os.path.join(od, f"{name}_ref.wav")), 2), "base_wall_s": [], "base_audio_s": []}
                for i, t in enumerate(T, 1):
                    t1 = time.time(); a = tts.infer(text=t, temperature=0.8, **kw); raw = os.path.join(od, f"{name}_base{i}_raw.wav"); tts.save(a, raw)
                    w = os.path.join(od, f"{name}_base{i}.wav"); to_wav(raw, w); os.remove(raw); rep[name]["base_wall_s"].append(round(time.time() - t1, 2)); rep[name]["base_audio_s"].append(round(dur(w), 2))
            except Exception as e:
                traceback.print_exc(); rep[name] = {"error": repr(e)[:300]}
        json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1); print(rep); return
    import torch
    from qwen_tts import Qwen3TTSModel
    od = os.path.join(OUT, "clonevi_" + part); os.makedirs(od, exist_ok=True)

    def gen_track(key, fn):
        wavs = []; t1 = time.time(); total = 0.0; d = cand_dir("vi", key)
        for i, t in enumerate(T, 1):
            w_, r = fn(t); a = np.asarray(w_[0] if isinstance(w_, (list, tuple)) else w_).squeeze(); raw = os.path.join(d, f"raw{i}.wav"); sf.write(raw, a, r)
            w = os.path.join(d, f"s{i}.wav"); to_wav(raw, w); wavs.append(w); total += len(a) / r
        wall = time.time() - t1
        m3 = os.path.join(od, key + ".mp3"); build_track("vi", key, wavs[:3], m3)
        mm = os.path.join(od, key + "_mix.mp3"); build_track("vi", key + "_mix", wavs[3:], mm)
        r_ = {"main": cv_metrics(m3, TEXTS["vi"]), "mix": cv_metrics(mm, [CV_MIX]), "rtf": round(wall / total, 2)}
        return r_, m3

    if part == "clone":
        ind = os.path.join("in", "clonevi_ref")
        model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.float32)
        for name in ("default", "haidang"):
            ref = os.path.join(ind, f"{name}_ref.wav")
            if not os.path.exists(ref): rep[name] = {"error": "no ref"}; continue
            try:
                # baseline: VieNeu original through the identical chain
                bw = [os.path.join(ind, f"{name}_base{i}.wav") for i in (1, 2, 3, 4)]
                bm = os.path.join(od, f"vieneu_{name}.mp3"); build_track("vi", f"b_{name}", bw[:3], bm)
                bmx = os.path.join(od, f"vieneu_{name}_mix.mp3"); build_track("vi", f"b_{name}_mix", bw[3:], bmx)
                rep[name] = {"vieneu": {"main": cv_metrics(bm, TEXTS["vi"]), "mix": cv_metrics(bmx, [CV_MIX]), "sim_to_ref": spk_sim(ref, bm)}}
                r_, m3 = gen_track(f"qwen3clone_{name}", lambda t: model.generate_voice_clone(text=t, language="Auto", ref_audio=ref, ref_text=CV_REF))
                r_["sim_to_ref"] = spk_sim(ref, m3); rep[name]["qwen3_clone"] = r_
            except Exception as e:
                traceback.print_exc(); rep[name] = {**rep.get(name, {}), "error": repr(e)[:300]}
    else:
        model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice", device_map="cpu", dtype=torch.float32)
        for sp in ("Aiden", "Ryan"):
            try:
                r_, _ = gen_track(f"qwen3cv_{sp}_vi", lambda t, sp=sp: model.generate_custom_voice(text=t, language="Auto", speaker=sp)); rep[f"customvoice_{sp}"] = r_
            except Exception as e:
                traceback.print_exc(); rep[f"customvoice_{sp}"] = {"error": repr(e)[:300]}
        del model
        try:
            model = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
            r_, _ = gen_track("qwen3design_vi", lambda t: model.generate_voice_design(text=t, language="Auto", instruct=CV_DESIGN_VI)); rep["voicedesign"] = r_
        except Exception as e:
            traceback.print_exc(); rep["voicedesign"] = {"error": repr(e)[:300]}
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1, default=str); print(json.dumps(rep, ensure_ascii=False, indent=1, default=str)[:5000])


D2_REF = {
    "en": "Hey everyone, welcome back! Today I'm showing you a simple trick that makes your AI assistant much more useful.",
    "pt-BR": "Fala, pessoal, bem-vindos de volta! Hoje eu vou mostrar um truque simples que deixa o seu assistente de IA muito mais \u00fatil.",
    "de": "Hallo zusammen, willkommen zur\u00fcck! Heute zeige ich euch einen einfachen Trick, der euren KI-Assistenten viel n\u00fctzlicher macht.",
    "fr": "Salut tout le monde, bienvenue ! Aujourd'hui, je vous montre une astuce simple qui rend votre assistant IA bien plus utile.",
}


def pair_sims(wavs):
    v = []
    for i in range(len(wavs)):
        for j in range(i + 1, len(wavs)):
            x = spk_sim(wavs[i], wavs[j])
            if isinstance(x, float): v.append(x)
    return {"min": min(v), "mean": round(sum(v) / len(v), 4), "n": len(v)} if v else "n/a"


def thirds(wav, out_dir):
    d = dur(wav); ps = []
    for k in range(3):
        p = os.path.join(out_dir, f"{os.path.basename(wav)}.t{k}.wav"); sh("ffmpeg", "-v", "error", "-y", "-ss", str(d * k / 3), "-t", str(d / 3), "-i", wav, p); ps.append(p)
    return ps


def cmd_design2(part):
    """design2: ONE designed voice per language, fixed seed -> reference clip -> Qwen3-Base voice-clone prompt reused for every sentence (and one-shot joined text). ECAPA cosine between sentences proves consistency; per-sentence VoiceDesign (old way), Aiden/Ryan, Kokoro, VieNeu measured the same way."""
    import numpy as np, soundfile as sf
    os.makedirs(RAW, exist_ok=True); od = os.path.join(OUT, "design2_" + part); os.makedirs(od, exist_ok=True); rep = {}
    if part == "cons-kokoro":
        from kokoro import KPipeline
        for lang, code, v in (("en", "a", "am_puck"), ("pt-BR", "p", "pm_alex"), ("fr", "f", "ff_siwis")):
            try:
                pipe = KPipeline(lang_code=code); d = cand_dir(lang, "d2k_" + v); ws = []
                for i, t in enumerate(TEXTS[lang], 1):
                    a = np.concatenate([np.asarray(x) for _, _, x in pipe(t, voice=v, speed=1.0) if x is not None]); w = os.path.join(d, f"s{i}.wav"); sf.write(w, a, 24000); ws.append(w)
                rep[f"{lang}_{v}"] = {"sentence_sims": pair_sims(ws)}
            except Exception as e: traceback.print_exc(); rep[f"{lang}_{v}"] = {"error": repr(e)[:200]}
    elif part == "cons-vieneu":
        from vieneu import Vieneu
        tts = Vieneu()
        for name, want in (("default", None), ("Hai_Dang", "H\u1ea3i \u0110\u0103ng"), ("Thien_Minh", "Thi\u1ec7n Minh")):
            try:
                kw = {} if want is None else {"voice": vieneu_lookup(tts, want)}; d = cand_dir("vi", "d2v_" + name); ws = []
                for i, t in enumerate(TEXTS["vi"], 1):
                    a = tts.infer(text=t, temperature=0.8, **kw); raw = os.path.join(d, f"raw{i}.wav"); tts.save(a, raw); w = os.path.join(d, f"s{i}.wav"); to_wav(raw, w); ws.append(w)
                rep[name] = {"sentence_sims": pair_sims(ws)}
            except Exception as e: traceback.print_exc(); rep[name] = {"error": repr(e)[:200]}
    else:
        import torch, gc, shutil
        from qwen_tts import Qwen3TTSModel
        LANGS = ("en", "pt-BR", "de", "fr"); W = {}; clips = {}
        def save(key, lang, w_, r):
            a = np.asarray(w_[0] if isinstance(w_, (list, tuple)) else w_).squeeze(); d = cand_dir(lang, key); raw = os.path.join(d, "raw.wav"); sf.write(raw, a, r)
            p = os.path.join(d, "x.wav"); to_wav(raw, p); return p
        dm = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32)
        for lang in LANGS:
            tag = {"pt-BR": "pt"}.get(lang, lang)
            try:
                torch.manual_seed(1234); w_, r = dm.generate_voice_design(text=D2_REF[lang], language=Q3NAMES[lang], instruct=DESIGN[lang]); W[lang, "ref"] = save(f"d2_{tag}_ref", lang, w_, r); shutil.copy(W[lang, "ref"], os.path.join(od, f"design2_{tag}_ref.wav"))
                torch.manual_seed(1234); w_, r = dm.generate_voice_design(text=" ".join(TEXTS[lang]), language=Q3NAMES[lang], instruct=DESIGN[lang]); W[lang, "oneshot"] = save(f"d2_{tag}_oneshot", lang, w_, r)
                if lang == "en":
                    ws = []
                    for i, t in enumerate(TEXTS[lang], 1):
                        w_, r = dm.generate_voice_design(text=t, language=Q3NAMES[lang], instruct=DESIGN[lang]); ws.append(save(f"d2_{tag}_old{i}", lang, w_, r))
                    W[lang, "old"] = ws
            except Exception as e: traceback.print_exc(); rep[f"design_{lang}"] = {"error": repr(e)[:300]}
        del dm; gc.collect()
        bm = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.float32)
        for lang in LANGS:
            tag = {"pt-BR": "pt"}.get(lang, lang)
            if (lang, "ref") not in W: continue
            try:
                prompt = bm.create_voice_clone_prompt(ref_audio=W[lang, "ref"], ref_text=D2_REF[lang]); ws = []; t1 = time.time(); tot = 0.0
                for i, t in enumerate(TEXTS[lang], 1):
                    torch.manual_seed(1234 + i); w_, r = bm.generate_voice_clone(text=t, language=Q3NAMES[lang], voice_clone_prompt=prompt); p = save(f"d2_{tag}_clone{i}", lang, w_, r); ws.append(p); tot += dur(p)
                W[lang, "clone"] = ws; rep[f"{lang}_clone_rtf"] = round((time.time() - t1) / tot, 2)
            except Exception as e: traceback.print_exc(); rep[f"clone_{lang}"] = {"error": repr(e)[:300]}
        del bm; gc.collect()
        for lang in LANGS:
            tag = {"pt-BR": "pt"}.get(lang, lang)
            for var in ("clone", "oneshot", "old"):
                if (lang, var) not in W: continue
                try:
                    key = f"design2_{tag}_{var}"; v = W[lang, var]; out = os.path.join(od, key + ".mp3")
                    build_track(lang, key, v if isinstance(v, list) else [v], out)
                    hyp = asr_text(out, lang.split("-")[0]); ws = v if isinstance(v, list) else thirds(v, cand_dir(lang, key))
                    rep[key] = {"cer": cer(" ".join(TEXTS[lang]), hyp), "dur_s": round(dur(out), 2), "sims_between_parts": pair_sims(ws), "sim_to_ref": spk_sim(W[lang, "ref"], out), "asr": hyp}
                except Exception as e: traceback.print_exc(); rep[f"{lang}_{var}"] = {"error": repr(e)[:300]}
        try:
            cm = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice", device_map="cpu", dtype=torch.float32)
            for sp in ("Aiden", "Ryan"):
                ws = []
                for i, t in enumerate(TEXTS["en"], 1):
                    w_, r = cm.generate_custom_voice(text=t, language="English", speaker=sp); ws.append(save(f"d2_cv_{sp}{i}", "en", w_, r))
                rep[f"customvoice_{sp}_en"] = {"sentence_sims": pair_sims(ws)}
        except Exception as e: traceback.print_exc(); rep["customvoice"] = {"error": repr(e)[:300]}
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1, default=str); print(json.dumps(rep, ensure_ascii=False, indent=1, default=str)[:5000])


HD_SENT = [
    "Mở Chrome, vào ChatGPT rồi dán prompt vào ô chat.",
    "Claude và Gemini đều có context window rất lớn, nhưng token vẫn tính tiền.",
    "Bật prompt caching qua API để giảm pricing khi gọi lặp lại.",
    "Code nằm trên GitHub, mỗi lần push là workflow tự chạy và deploy.",
    "Một agent biết đọc tài liệu bằng RAG sẽ trả lời chính xác hơn.",
    "Bản open source này có plugin cho n8n, chạy khá nhẹ.",
    "Dùng NotebookLM để tóm tắt tài liệu, rồi hỏi tiếp trong ChatGPT.",
    "GitHub Copilot gợi ý code ngay trong editor, bạn chỉ cần nhấn Tab.",
    "Gemini đọc được cả video, còn Claude mạnh ở phần viết code và agent.",
    "Nhớ kiểm tra pricing trước khi gọi API, vì mỗi token đều có giá.",
]
HD_TERMS = ["Chrome", "ChatGPT", "Claude", "Gemini", "prompt", "token", "context window", "caching", "API", "GitHub", "workflow", "agent", "RAG", "open source", "plugin", "n8n", "NotebookLM", "Copilot", "deploy", "pricing"]
HD_RESPELL = {
    "Chrome": ["cr\u00f4m", "c\u1edd-r\u00f4m", "Krom"], "ChatGPT": ["ch\u00e1t gi pi ti", "chat-gi-pi-ti", "Chat G P T"], "Claude": ["cl\u1ed1t", "c\u1edd-l\u00f3t", "Cloud"],
    "Gemini": ["Jemini", "Gi\u00ea-mi-nai", "gi\u00eam-ni"], "prompt": ["prom-p\u1edd", "pr\u00f4m", "prom"], "token": ["t\u00f4-ken", "t\u00e2u-k\u1edbn"],
    "context window": ["con-text win-\u0111\u00e2u", "c\u00f4ng-t\u1ebfch quin-\u0111\u00e2u"], "caching": ["k\u00e9-sinh", "c\u00e1t-sinh"], "API": ["\u00e2y pi ai", "A P I"],
    "GitHub": ["Gh\u00edt-h\u1ea5p", "Git-hap"], "workflow": ["qu\u1edbc-phl\u00e2u", "w\u1edbc-fl\u00e2u"], "agent": ["\u00e2y-gi\u1ea7n", "\u00eai-j\u1ea7n"], "RAG": ["r\u1eafc", "R A G", "r\u0103g"],
    "open source": ["\u00e2u-ph\u1ea7n xo", "open-s\u00f3c"], "plugin": ["pl\u1eafc-in", "p\u1edd-l\u1eafc ghin"], "n8n": ["en t\u00e1m en", "n t\u00e1m n", "en-eight-en"],
    "NotebookLM": ["n\u1ed1t-b\u00fac en-l\u1edd-em", "Notebook L M"], "Copilot": ["c\u00f4-pai-l\u1ee3t", "c\u1edd-pai-l\u1edbt"], "deploy": ["\u0111i-ploi", "\u0111\u00ec-pl\u00f4i"], "pricing": ["prai-sinh", "prai-xinh"],
}
HD_HYPHEN = {"ChatGPT": "Chat-GPT", "GitHub": "Git-Hub", "NotebookLM": "Notebook-LM", "n8n": "n-8-n", "RAG": "R-A-G", "API": "A-P-I", "context window": "context-window", "open source": "open-source"}
HD_IPA = {"prompt": "pr\u0252mpt", "token": "t\u0259\u028ak\u0259n", "caching": "k\u00e6\u0283\u026a\u014b", "API": "e\u026a pi\u02d0 a\u026a", "GitHub": "\u0261\u026ath\u028cb", "Chrome": "kro\u028am"}


def hd_sub(sent, fn, only=None):
    out = sent
    for t in sorted(HD_TERMS, key=len, reverse=True):
        if only is not None and t not in only: continue
        out = re.sub(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])", lambda m, t=t: fn(t), out)
    return out


def hd_terms_in(sent):
    return [t for t in HD_TERMS if re.search(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])", sent)]


def hd_flat(x): return strip_dia(norm_text(x))


def cmd_hdeng():
    """Hai Dang (VieNeu v3 Turbo) reading Vietnamese with real English product terms: raw vs quoting/commas, hyphen/caps, selective respelling dict (auto-picked per ASR hit), infer params. Score = share of English terms ASR hears + CER."""
    import inspect
    from vieneu import Vieneu
    os.makedirs(RAW, exist_ok=True); od = os.path.join(OUT, "hdeng"); os.makedirs(od, exist_ok=True)
    tts = Vieneu(); vid = vieneu_lookup(tts, "H\u1ea3i \u0110\u0103ng"); params = set(inspect.signature(tts.infer).parameters); rep = {"infer_params": sorted(params), "variants": {}}

    def synth(text, name, idx, **kw):
        d = cand_dir("vi", "hd_" + name); a = tts.infer(text=text, voice=vid, **kw); raw = os.path.join(d, f"raw{idx}.wav"); tts.save(a, raw)
        w = os.path.join(d, f"s{idx}.wav"); to_wav(raw, w); return w

    def fast(w):
        p = w + ".t.wav"; sh("ffmpeg", "-v", "error", "-y", "-i", w, "-af", f"atempo={TEMPO}", p); return p

    def run(name, texts, **kw):
        kw = {k: v for k, v in kw.items() if k in params}
        wavs = []; hits = tot = 0; cs = []; miss = {}; t1 = time.time()
        for i, (t, ref) in enumerate(zip(texts, HD_SENT), 1):
            w = synth(t, name, i, **kw); wavs.append(w); hyp = asr_text(fast(w), "vi"); fl = hd_flat(hyp); cs.append(cer(ref, hyp))
            for term in hd_terms_in(ref):
                tot += 1
                if hd_flat(term) in fl: hits += 1
                else: miss.setdefault(term, []).append(i)
        out = os.path.join(od, f"hdeng_{name}.mp3"); build_track("vi", "hd_" + name, wavs, out)
        r = {"term_hit": round(hits / tot, 3), "hits": f"{hits}/{tot}", "cer_mean": round(sum(c for c in cs if c is not None) / len(cs), 4), "missed": miss, "kw": {k: str(v)[:40] for k, v in kw.items()}, "wall_s": round(time.time() - t1, 1)}
        rep["variants"][name] = r; print(name, r); return r

    run("a_raw", HD_SENT, temperature=0.8)
    run("b_quote", [hd_sub(s, lambda t: f'"{t}"') for s in HD_SENT], temperature=0.8)
    run("b_comma", [hd_sub(s, lambda t: f", {t},").replace(" ,", ",").replace(",,", ",").replace(", .", ".") for s in HD_SENT], temperature=0.8)
    run("d_hyphen", [hd_sub(s, lambda t: HD_HYPHEN.get(t, t)) for s in HD_SENT], temperature=0.8)
    run("d_caps", [hd_sub(s, lambda t: t.upper()) for s in HD_SENT], temperature=0.8)
    run("e_t06", HD_SENT, temperature=0.6)
    run("e_t07", HD_SENT, temperature=0.7)
    run("e_reppen", HD_SENT, temperature=0.8, repetition_penalty=1.1)
    run("e_topk", HD_SENT, temperature=0.8, top_k=30)
    run("e_ipa", HD_SENT, temperature=0.8, phoneme_dict=HD_IPA)
    # c: selective respelling, only terms missed in a_raw, each candidate tested in the failing sentence
    chosen = {}
    for term, idxs in rep["variants"]["a_raw"]["missed"].items():
        i = idxs[0]; sent = HD_SENT[i - 1]; best = None
        for cand in HD_RESPELL.get(term, []):
            try:
                w = synth(hd_sub(sent, lambda t: cand, only=[term]), "probe", 90 + i, temperature=0.8); fl = hd_flat(asr_text(fast(w), "vi"))
                if hd_flat(term) in fl: best = cand; break
            except Exception as e: print("probe fail", term, cand, repr(e)[:80])
        if best: chosen[term] = best
    rep["respell_dict"] = chosen
    run("c_dict", [hd_sub(s, lambda t: chosen.get(t, t)) for s in HD_SENT], temperature=0.8)
    ranked = sorted(rep["variants"].items(), key=lambda kv: (-kv[1]["term_hit"], kv[1]["cer_mean"]))
    base = next(n for n, _ in ranked if n not in ("c_dict", "a_raw")) if any(n not in ("c_dict", "a_raw") for n, _ in ranked) else "a_raw"
    rep["best_non_dict"] = base
    tfn = {"b_quote": lambda t: f'"{t}"', "d_hyphen": lambda t: HD_HYPHEN.get(t, t), "d_caps": lambda t: t.upper()}.get(base, lambda t: t)
    kwb = {"e_t06": {"temperature": 0.6}, "e_t07": {"temperature": 0.7}, "e_reppen": {"temperature": 0.8, "repetition_penalty": 1.1}, "e_topk": {"temperature": 0.8, "top_k": 30}}.get(base, {"temperature": 0.8})
    run("combo", [hd_sub(s, lambda t: tfn(chosen[t]) if t in chosen and base == "b_quote" else chosen.get(t, tfn(t))) for s in HD_SENT], **kwb)
    ranked = sorted(rep["variants"].items(), key=lambda kv: (-kv[1]["term_hit"], kv[1]["cer_mean"])); rep["ranking"] = [(n, v["term_hit"], v["cer_mean"]) for n, v in ranked]
    import shutil
    shutil.copy(os.path.join(od, "hdeng_a_raw.mp3"), os.path.join(od, "hdeng_raw.mp3")); shutil.copy(os.path.join(od, f"hdeng_{ranked[0][0]}.mp3"), os.path.join(od, "hdeng_best.mp3")); rep["best"] = ranked[0][0]
    json.dump(rep, open(od + "/report.json", "w"), ensure_ascii=False, indent=1, default=str); print(json.dumps(rep, ensure_ascii=False, indent=1, default=str)[:4000])


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "clonevi": cmd_clonevi(sys.argv[2]); sys.exit()
    if c == "design2": cmd_design2(sys.argv[2]); sys.exit()
    if c == "hdeng": cmd_hdeng(); sys.exit()
    if c == "voices2": cmd_voices2(sys.argv[2]); sys.exit()
    if c == "quick": cmd_quick(); sys.exit()
    if c == "andrew": cmd_andrew(); sys.exit()
    if c == "analyze": cmd_analyze(); sys.exit()
    if c == "emotion": {"vieneu": cmd_emotion_vieneu, "kokoro": cmd_emotion_kokoro}[sys.argv[2]](); sys.exit()
    if c == "r2": {"vieneu": cmd_r2vieneu, "qwenvi": cmd_r2qwenvi, "kokoro": cmd_r2kokoro}[sys.argv[2]](); sys.exit()
    if c == "vtune": cmd_vlic(); cmd_vtune(); sys.exit()
    if c == "expr": cmd_expr(sys.argv[2]); sys.exit()
    if c == "vieneu": cmd_vieneu(); sys.exit()
    if c == "synth": cmd_synth(sys.argv[2])
    elif c == "merge": cmd_merge()
    elif c == "meta": cmd_meta()
    elif c == "karaoke": cmd_karaoke()
    else: sys.exit(__doc__)
