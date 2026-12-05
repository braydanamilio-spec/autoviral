#!/usr/bin/env python3
"""Diagnose a high ASR CER: same sentences, several free voices x several faster-whisper listeners.
Reads only the script file; stores nothing. Usage: asr_probe.py render/long/<slug>.<lang>.json [n_sentences]
A voice that stays bad on every listener is the problem; one listener bad on every voice is the listener."""
import json, os, re, sys, tempfile
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render"), os.path.dirname(os.path.abspath(__file__))]
import langs, tts, qc_post as q

VOICES = [("kokoro", "hm_omega"), ("kokoro", "hm_psi"), ("kokoro", "hf_alpha"), ("kokoro", "hf_beta"),
          ("piper", "hi_IN-pratham-medium"), ("piper", "hi_IN-priyamvada-medium"), ("supertonic", "M1")]
LISTENERS = [("small", 1), ("small", 5), ("large-v3-turbo", 5)]

def note(title, msg):
    print("::notice title=%s::%s" % (title, msg.replace("%", "%25").replace("\n", "%0A")[:3800]))

def main():
    S = json.load(open(sys.argv[1])); lang = S["lang"]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    sents = [x for x in re.split(langs.SENT_SPLIT, q.script_text(S)) if len(x) > 20]
    sents = sents[::max(1, len(sents) // n)][:n]
    ref = q.norm(" ".join(sents))
    tts.SUPERTONIC.setdefault(lang, "M1")
    from faster_whisper import WhisperModel
    models, wavs, rows = {}, {}, []
    td = tempfile.mkdtemp()
    for prov, voice in VOICES:
        try:
            out = []
            for i, s in enumerate(sents):
                p = os.path.join(td, "%s-%s-%d.mp3" % (prov, voice, i))
                if not (tts.PROV[prov](s, lang, p, voice) and tts.audible(p)): raise RuntimeError("no audio for sentence %d" % i)
                out.append(p)
            wavs[(prov, voice)] = out
        except Exception as e:
            rows.append("%s/%s: voice failed: %r" % (prov, voice, e))
    for name, beam in LISTENERS:
        m = models.get(name) or WhisperModel(name, device="cpu", compute_type="int8"); models[name] = m
        for key, out in wavs.items():
            hyps = [" ".join(s.text.strip() for s in m.transcribe(p, language=lang, beam_size=beam)[0]) for p in out]
            hyp = q.norm(" ".join(hyps))
            rows.append("%s beam%d | %s/%s: CER %.1f%%" % (name, beam, key[0], key[1], 100 * q.edit_distance(ref, hyp) / max(1, len(ref))))
            print(rows[-1], flush=True)
            if key[1] in ("hm_omega", "hi_IN-pratham-medium", "M1"):
                note("heard %s %s/%s" % (name + str(beam), *key), "\n".join("REF %s\nGOT %s" % p for p in list(zip(sents, hyps))[:4]))
    # as the gate hears it: one long track through qc_post.asr (small vs this language's listener)
    for key, out in list(wavs.items())[:1]:
        lst = os.path.join(td, "l.txt"); open(lst, "w").write("".join("file '%s'\n" % p for p in out))
        full = os.path.join(td, "full.wav"); q.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "16000", "-ac", "1", full])
        keep = dict(q.ASR_LISTENER)
        for label, table in (("gate before (small)", {}), ("gate now", keep)):
            q.ASR_LISTENER = table
            hyp = q.norm(" ".join(w[0] for w in q.asr(full, lang, "small")))
            rows.append("%s, long track %s/%s: CER %.1f%%" % (label, key[0], key[1], 100 * q.edit_distance(ref, hyp) / max(1, len(ref))))
        q.ASR_LISTENER = keep
    note("ASR probe " + lang, "\n".join(rows))

if __name__ == "__main__":
    main()
