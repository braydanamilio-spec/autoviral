#!/usr/bin/env python3
"""TTS abstraction for AutoViral long-form. Providers:
  - "edge"       FREE neural voices via the `edge-tts` pip package (Microsoft Edge read-aloud service; no key, no quota).
                 Needs `pip install edge-tts` (works on GitHub Actions runners; NOT installable in the local sandbox).
  - "elevenlabs" premium; reuses render.py's eleven() (key/voices from .env or Actions secrets). Free plan ~10k chars/month,
                 so a monthly budget guard falls back to "edge" automatically.
Budget: one global monthly counter file out/el-budget/<YYYY-MM>.json (workflow caches it under key el-budget-<YYYY-MM>; fail-closed if unreadable).
Per-file cache: <cache_dir>/<provider>/<sha1(provider|voice|rate|text)[:16]>.mp3  (identical text is never synthesised twice).

API:   synth(text, lang, provider="edge", cache_dir="out/audio-long", voice=None) -> (path | None, provider_used)
CLI:   python3 tts.py --budget            show ElevenLabs usage this month
       python3 tts.py edge en "Hello world" out.mp3   (quick test)
Env:   EL_MONTHLY_BUDGET (default 9000 chars; leaves ~1k of the 10k free plan for safety), EDGE_RATE (default "+0%"),
       EDGE_VOICE_<LANG> (override voice, e.g. EDGE_VOICE_EN=en-US-AriaNeural).
"""
import asyncio, hashlib, json, os, subprocess, sys, time

# Default edge-tts voices (all exist in the public Edge voice list; list yours with `edge-tts --list-voices`).
EDGE_VOICES = {
    "en": "en-US-AndrewNeural", "pt-BR": "pt-BR-AntonioNeural", "de": "de-DE-ConradNeural",
    "fr": "fr-FR-HenriNeural", "vi": "vi-VN-NamMinhNeural",
}
HERE = os.path.dirname(os.path.abspath(__file__))

def _month(): return time.strftime("%Y-%m")

def _budget_path(cache_dir=None):
    """ONE global counter per month (not per slug/lang): out/el-budget/<YYYY-MM>.json, override with EL_BUDGET_FILE."""
    return os.environ.get("EL_BUDGET_FILE") or os.path.join(HERE, "..", "out", "el-budget", _month() + ".json")

def el_used(cache_dir=None):
    """Chars used this month. Missing file = 0; unreadable/corrupt file = FAIL CLOSED (treated as limit reached)."""
    p = _budget_path()
    if not os.path.exists(p): return 0
    try: return int(json.load(open(p))["used"])
    except Exception: return 10 ** 9

def _el_add(cache_dir, n):
    p = _budget_path(); os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump({"used": el_used() + n}, open(p + ".tmp", "w")); os.replace(p + ".tmp", p)

def el_limit(): return int(os.environ.get("EL_MONTHLY_BUDGET", "9000"))

def _key(provider, voice, rate, text):
    return hashlib.sha1(f"{provider}|{voice}|{rate}|{text}".encode()).hexdigest()[:16]

def _edge(text, voice, rate, dest):
    import edge_tts  # lazy: only needed when the free provider is used
    async def go(): await edge_tts.Communicate(text, voice, rate=rate).save(dest + ".part")
    last = None
    for a in range(4):
        try:
            asyncio.run(go())
            if os.path.getsize(dest + ".part") > 1000:
                os.replace(dest + ".part", dest); return True
        except Exception as e:
            last = e
        time.sleep(2 + 2 * a)
    print("edge-tts failed:", repr(last)[:200]); return False

def _eleven(text, lang, dest):
    sys.path.insert(0, HERE)
    import render  # read-only reuse of render.eleven(); silent no-op on failure
    render.eleven(text, lang, dest)
    return os.path.exists(dest)

def synth(text, lang, provider="edge", cache_dir="out/audio-long", voice=None):
    """Return (mp3 path or None, provider actually used). ElevenLabs over budget/failed -> edge fallback."""
    text = text.strip()
    rate = os.environ.get("EDGE_RATE", "+0%")
    evoice = voice if (voice and provider == "edge") else os.environ.get("EDGE_VOICE_" + lang.upper().replace("-", "_")) or EDGE_VOICES[lang]
    if provider == "elevenlabs":
        p = os.path.join(cache_dir, "elevenlabs", _key("el", os.environ.get("EL_MODEL", "eleven_v3"), "", lang + text) + ".mp3")
        if os.path.exists(p): return p, "elevenlabs"
        if el_used(cache_dir) + len(text) <= el_limit():
            os.makedirs(os.path.dirname(p), exist_ok=True)
            if _eleven(text, lang, p):
                _el_add(cache_dir, len(text)); return p, "elevenlabs"
        else:
            print(f"[tts] ElevenLabs budget {el_used(cache_dir)}/{el_limit()} would be exceeded -> edge fallback")
        provider = "edge"
    p = os.path.join(cache_dir, "edge", _key("edge", evoice, rate, text) + ".mp3")
    if os.path.exists(p): return p, "edge"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return (p, "edge") if _edge(text, evoice, rate, p) else (None, "edge")

def duration(path):
    try: return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).decode())
    except Exception: return 0.0

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--budget":
        print(f"ElevenLabs {_month()}: {el_used('out/audio-long')}/{el_limit()} chars"); sys.exit()
    prov, lang, text, out = sys.argv[1:5]
    p, used = synth(text, lang, prov, os.path.dirname(os.path.abspath(out)) + "/_tts")
    if p: os.replace(p, out); print(out, used)
