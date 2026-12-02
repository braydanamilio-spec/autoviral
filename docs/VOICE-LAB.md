# VOICE-LAB — blind TTS shootout (ElevenLabs Adam vs free voices)

Owner: `render/voice_lab/` · `.github/workflows/voice-lab.yml` · this file. Run #2 (mode=full): https://github.com/braydanamilio-spec/autoviral/actions/runs/46819770927 (commit b492ede, success, 6m09s). Run #1 (mode=quick-vi): run 46819177546.

## 1. Method
- 3 sentences per language from the ep1 "tokens" script (hook, explanatory with the number "200 000 tokens", CTA with "prompt caching"). Same meaning in vi/en/pt-BR/de/fr (`render/voice_lab/texts.json`). pt-BR/de/fr use the cached Adam clips (0 new characters). vi/en Adam clips cost **416 ElevenLabs characters** once (en 223 + vi 193); no more calls were made (owner stopped further spend).
- Every candidate goes through the **same chain**: per-sentence wav → concat (0.35 s gaps) → `atempo=1.22` → `loudnorm I=-16 TP=-1.5 LRA=11` → mono 44.1 kHz mp3 128k.
- Files are named blindly per language (`vi_A.mp3` …, order shuffled with a fixed seed); the key is a separate artifact.
- Scoring: CER from faster-whisper `small` (int8, CPU) on the final mp3 vs the script text; duration; RTF (CPU runner, 4 vCPU). **UTMOS did not load** (torch.hub fetch failed) → no MOS proxy; naturalness is only measurable by listening.
- Artifacts of run #2: `voice-lab` (blind mp3, id 15574338104) and `voice-lab-key` (answers.json, scores.json, results.md, karaoke test, hf_metadata.json; id 15575955443). Raw: raw-light 15574612676, raw-vieneu 15575472034, raw-vixtts 15574702340.

## 2. Results (measured)
CER caveat: whisper writes "200,000" / "200.000" while the script says "two hundred thousand" → every voice carries the same ~0.10 floor in en/vi. In **en all 8 voices tie at 0.1017 = all fully intelligible; CER cannot separate them** — rank by ear.

| lang | candidate | file | CER | RTF (CPU) | note |
|---|---|---|---|---|---|
| vi | ElevenLabs Adam v3 | vi_C | 0.102 | – | reference |
| vi | edge NamMinh | vi_D | 0.150 | cloud | best free by CER |
| vi | edge HoaiMy | vi_F | 0.177 | cloud | |
| vi | VieNeu-TTS (default ckpt) | vi_A | 0.170 | 0.61 | ASR heard "tô cần"/"Chrome caching" → mispronounces English terms |
| vi | Piper vais1000 | vi_B | 0.211 | 0.19 | |
| vi | Piper 25hours | vi_E | 0.361 | 0.12 | poor |
| vi | viXTTS | – | failed | – | `torchcodec` missing (`pip install coqui-tts[codec]`); not retried, licence blocks it anyway |
| vi | Kokoro | – | n/a | – | no Vietnamese voices |
| en | Adam / edge Andrew, Guy, Ava, Ryan-GB / Kokoro am_adam, bm_george / Piper ryan | en_E,F,D,H,G,C,B,A | 0.1017 all | Kokoro 0.29–0.30, Piper 0.40 | tie; listen |
| pt-BR | Adam | pt-BR_C | 0.061 | – | |
| pt-BR | Kokoro pm_alex | pt-BR_A | 0.061 | 0.26 | ties Adam |
| pt-BR | Kokoro pf_dora | pt-BR_D | 0.067 | 0.27 | |
| pt-BR | Piper faber | pt-BR_B | 0.085 | 0.14 | |
| pt-BR | edge Francisca / Antonio | _F / _E | 0.182 / 0.200 | cloud | worse than Kokoro in ASR |
| de | Adam | de_A | 0.098 | – | |
| de | Piper thorsten-high | de_B | 0.103 | 0.34 | |
| de | edge Conrad / Killian | de_C / de_D | 0.108 both | cloud | identical duration (15.65 s), different audio: listen to confirm they are really different voices |
| de | Kokoro | – | n/a | – | no German |
| fr | Adam | fr_C | 0.077 | – | |
| fr | edge Henri / Remy-multilingual | fr_B / fr_A | 0.110 both | cloud | identical duration, different audio: same caveat |
| fr | Piper siwis | fr_D | 0.110 | 0.13 | |
| fr | Kokoro ff_siwis | fr_E | 0.121 | 0.26 | |

**Kokoro-82M languages (verified from the voice files in the HF repo):** en-US, en-GB, es, fr, hi, it, ja, pt-BR, zh. **No Vietnamese, no German.** Licence Apache-2.0 (weights; espeak-ng dependency is GPL, runs as a separate tool).

**Karaoke without ElevenLabs timestamps** (20 s test, edge NamMinh vi 16.2 s, edge Andrew en 13.7 s; files `karaoke/*.mp4|ass|json` in the key artifact):
- faster-whisper word timestamps matched **43/43 (vi) and 42/42 (en)** words to the script → usable karaoke timing for any free voice at ~13 s of CPU per language.
- Character-proportional estimate differs from whisper starts by **0.38 s (vi) / 0.22 s (en)** on average → good enough for the silent *draft*, too loose for the final.
- `ctc-forced-aligner`: not evaluated (API import error with the pip version; fixable by pinning). `aeneas` not tried. Whisper timestamps are not ground truth; true accuracy is unmeasured.

## 3. Licences and risks (commercial use)
| Option | Licence | Commercial? | Risk |
|---|---|---|---|
| ElevenLabs Adam v3 | paid plan terms | yes on a paid plan (free-plan output needs attribution, no commercial) | cost; voice ID must stay a premade/own voice |
| edge-tts (Edge read-aloud) | **no licence**: unofficial endpoint of a Microsoft consumer feature | grey: ToS does not grant API/commercial use; no SLA | can break or block runner IPs. Legit same-voice alternative: Azure AI Speech free tier (F0, ≈0.5 M neural chars/month, needs a key = a secret; check current limits) |
| Kokoro-82M | Apache-2.0 | yes | only en/es/fr/hi/it/ja/pt-BR/zh; ~330 MB torch stack on runner |
| Piper (voices) | repo metadata MIT; each voice has its own dataset licence (not verified per voice); piper-tts 1.x code is GPL-3 | check per voice | vi voices weak; run as a subprocess |
| VieNeu-TTS | 0.5B `apache-2.0`; 0.3B-q4-gguf **`cc-by-nc-4.0`** (HF metadata) | 0.5B yes, 0.3B no | the default `Vieneu()` checkpoint was not recorded → pin the Apache model before any use; English terms mispronounced |
| viXTTS (Coqui) | CPML ("other") = non-commercial | **no** | failed to run too |
| F5-TTS-Vietnamese-ViVoice | cc-by-nc-sa-4.0 | **no** | not run |
| VietTTS | not checked | ? | not run (heavy, CosyVoice-based) |

## 4. Self-build / clone (honest view; from general knowledge, not tested here)
- **Clone from a consented sample** (XTTS-class, F5-TTS, Fish-Speech, etc.): 10–30 s of clean audio gives similar timbre but worse prosody/stability than ElevenLabs v3; the strong open cloners are mostly non-commercial licences (see table). Needs the speaker's written consent; AI-voice disclosure stays mandatory.
- **Fine-tune a Vietnamese voice** (1–10 h clean data): needs a GPU (hours on a rented GPU; impossible on free 2-core runners within 30 min and the Mac must not heat). Quality gain over NamMinh is uncertain; maintenance, quality drift and licence work are ours. Not worth it before the free voices are exhausted.
- Verdict: do not self-build now. Revisit only if (a) ElevenLabs cost is the blocker after Shorts are at volume and (b) the owner supplies a consented voice and GPU budget.

## 5. Cost at 10 videos/day (≈ 900 chars/Short ⇒ 9 k chars/day ≈ 270 k/month; long-form 5.3 k chars)
Prices below are what I remember of ElevenLabs list plans (≈ $5 = 30 k, $22 = 100 k, $99 = 500 k chars/month) — **verify on the pricing page; the owner's real plan decides**.
| Scenario | chars/month | ElevenLabs cost (approx.) | Free option |
|---|---|---|---|
| 10 Shorts/day all Adam | ~270 k | $99 plan (500 k) | $0 |
| 2 hero Shorts/day Adam, 8 free | ~54 k | $22 plan (100 k) | $0 |
| + 1 long/day Adam | +160 k | over 100 k → $99 plan | $0 (edge/Piper/Kokoro) |
Per minute of audio ≈ 900 chars ≈ $0.20 at the $22 rate. Free voices: $0, but runner minutes (public repo: free): Kokoro/Piper RTF 0.13–0.4 ⇒ a 60 s Short ≈ 10–25 s of CPU.

## 6. Provisional recommendation (confirm by the owner's blind ranking)
- **Hero Shorts (top of channel, ≤2/day, same Adam in all 5 languages)**: ElevenLabs Adam v3 x1.22. Adam is also the only option with true per-character timestamps and one consistent brand voice.
- **Volume Shorts and long-form**: free, per language: vi = edge NamMinh (then HoaiMy); en = edge Andrew/Guy (rank by ear, CER ties; Kokoro am_adam as the self-hosted option); pt-BR = **Kokoro pm_alex** (CER ties Adam) with edge Francisca as fallback; de = Piper thorsten-high or edge Conrad; fr = edge Henri, Piper siwis fallback.
- **Fallback chain**: elevenlabs (budget guard) → edge → local engine (Kokoro for en/pt-BR/fr, Piper for vi/de/fr/en). Never silent.
- **Decision rule** (apply per language after the owner ranks the blind files): a free voice replaces Adam for volume content if the owner rates it "acceptable, would not skip" **and** its CER is within +0.05 of Adam on the same text **and** it is not licence-blocked. Otherwise stay on Adam and cap ElevenLabs at the plan that fits the hero count. Re-run `voice-lab` with new texts before changing a language; a quality drift check = re-run monthly and compare CER.
- Listen first: **`vi_C`(Adam) vs `vi_D`(NamMinh) vs `vi_F`(HoaiMy) vs `vi_A`(VieNeu)**, then `en_*`, then `pt-BR_A` vs `pt-BR_C`.

## 7. Change request for `render/tts.py` (owner: session `longform`; not edited here)
1. Add providers `_kokoro(text, lang, voice, dest)` (`from kokoro import KPipeline`; lang codes en-US `a`, en-GB `b`, fr `f`, pt-BR `p`; voices `am_adam`, `pm_alex`, `ff_siwis`; 24 kHz → ffmpeg to mp3) and `_piper(text, voice, dest)` (subprocess `python -m piper -m <model.onnx> -f out.wav`, models from `huggingface.co/rhasspy/piper-voices`: `vi_VN-vais1000-medium`, `de_DE-thorsten-high`, `fr_FR-siwis-medium`, `en_US-ryan-high`, `pt_BR-faber-medium`).
2. `synth(..., provider)` accepts `"auto"`: order from env `TTS_ORDER` (default `elevenlabs,edge,local`), per-use override `hero` / `volume` from the script JSON (`"tts_tier"`). Existing budget guard stays on ElevenLabs only; on any failure go to the next provider; return `(None, ...)` only after all failed (caller must fail the job).
3. Update `EDGE_VOICES`/new `LOCAL_VOICES` map per the table above; keep cache key `sha1(provider|voice|rate|text)`.
4. Apply `atempo` + `loudnorm` after synthesis for **all** providers with the same helper (`voice.json` 9:16 = 1.22, 16:9 = 1.15) so levels match across providers.
5. Workflows (`render.yml`, `render-long.yml`): `sudo apt-get install espeak-ng`, `pip install edge-tts piper-tts kokoro soundfile` (+ CPU torch from `download.pytorch.org/whl/cpu`) and cache `~/.cache/huggingface` + `piper_models`.
6. Karaoke for non-ElevenLabs audio: run faster-whisper (`tiny`/`small`, word_timestamps) on the final mp3 and align words to the script with difflib (see `render/voice_lab/lab.py: whisper_times`).

## 8. Known gaps / next
UTMOS not loaded; viXTTS failed; VietTTS/F5-vi not run; ctc-forced-aligner not working; Piper/Kokoro RTF measured on a 4-vCPU shared runner. Quick vi-only rerun: Actions → voice-lab → `mode=quick-vi` (~1 min).

## 9. Vietnamese providers and community voices (desk research 2026-12-02, web search only; nothing was signed up for or tested)
Quota/price figures come from vendor blog/doc snippets and may be outdated: re-check before relying on them. "Actions" = can run from a GitHub Actions job.

| Option | Free for real? | Limits | Commercial licence | Actions | Quality | Languages |
|---|---|---|---|---|---|---|
| **Viettel AI TTS** (viettelai.vn) | trial only: web demo ≤300 chars; marketing posts say 50 000 chars free for 1 month after registration | API per-char price not published; contact viettelai@viettel.com.vn | not stated in the terms I found (product-specific terms "may apply") → ask in writing | yes via HTTPS, **needs account + API token (a secret)** | owner heard it as "fairly good"; not tested here | Vietnamese (other languages not found) |
| **FPT.AI TTS / Voice Maker** | Voice Maker doc: first 100 000 chars/month free; docs also say the Vietnamese voice API is "open for free evaluation" | TTS pricing page gave no numbers in my fetch; contact support@fpt.ai | not found | yes, needs account + API key | known as decent northern/southern voices; not tested | Vietnamese |
| **Zalo AI TTS** | consumer web tool free, but downloading audio needs a paid package; no official API quota found | unknown | unknown | unknown | not tested | Vietnamese |
| **Vbee** | "free trial"; a third-party listing shows a $5.99/month Studio plan (125 k chars); API quota not confirmed | check vbee.vn/pricing | paid plans normally include commercial rights, verify the contract | yes with key | popular for Vietnamese voice-overs; not tested | Vietnamese (other languages not verified) |
| **VietTTS** (dangvansam) | yes, open source | CosyVoice-based, heavy (GPU preferred) | code Apache-2.0 but **pretrained models CC BY-NC** | CPU run unproven, not run | unknown | Vietnamese |
| **viXTTS** (capleaf) | yes | XTTS-v2 fine-tune; run #2 failed on `torchcodec` | **Coqui CPML = non-commercial** | possible (CPU slow) | unknown | Vietnamese (XTTS base: ~17 languages) |
| **VieNeu-TTS** | yes | 0.3B GGUF runs on CPU: RTF 0.61 on the runner in run #2; English terms mispronounced | **0.5B Apache-2.0; 0.3B-q4-gguf CC BY-NC** (HF metadata); newer v3 Turbo also stated Apache-2.0 on its card (verify); a proprietary v4 is not open | yes (ran in run #2) | CER 0.170, audible weaknesses on "token"/"prompt" | Vietnamese |
| **F5-TTS-Vietnamese-ViVoice** (hynt) | yes | flow-matching, GPU preferred | **cc-by-nc-sa-4.0** | not run | unknown | Vietnamese |
| other HF/GitHub community voices (forks of viXTTS, nmnduy/vietTTS, ntdgo/ttsvi ...) | yes | mostly mirrors of the above | inherit the parent's non-commercial licence | – | – | Vietnamese |

Conclusions
- Only two Vietnamese options are plausibly free **and** commercial: Piper vi voices (licence per voice still to verify; quality weak in run #2) and **VieNeu-TTS 0.5B/v3 (Apache-2.0)** once pinned and listened to. Everything else is non-commercial or paid.
- Viettel/FPT/Vbee are legitimate hosted APIs with small free quotas. A quota of 50–100 k chars/month covers roughly 55–110 Shorts/month at ~900 chars, i.e. ~2–4 per day, not 10/day; they do **not** replace Adam for volume, but could replace it for Vietnamese hero Shorts if their licence allows commercial use. All are Vietnamese-only, so they cannot give the "same voice in 5 languages" brand identity.
- No sample added to the lab: using Viettel/FPT/Vbee needs an account and an API key, which I will not create or enter without the owner's explicit OK.

Steps if the owner wants one tested (owner actions): (1) register at viettelai.vn (or fpt.ai / vbee.vn) with the owner's account and read the free plan + commercial terms; (2) create an API token; (3) add it as GitHub secret `VIETTEL_TTS_TOKEN` (never in chat/repo) via `scripts/set-secrets.sh`; (4) tell the lab session, which then adds a `viettel` engine to `render/voice_lab/lab.py` and re-runs `mode=quick-vi`.

### 9b. OmniVoice (k2-fsa/OmniVoice) — desk research, not run
- **Licence:** code Apache-2.0, **pre-trained weights CC-BY-NC** (training-data constraint, e.g. Emilia) → **not usable for our monetised channels**. The model card also forbids unauthorised voice cloning/impersonation.
- **Languages:** claims 600+ (paper evaluates up to 102); Vietnamese, English, German, French, Portuguese are very likely covered but pt-BR vs pt-PT and quality per language are unverified. Zero-shot cloning needs a 3–10 s reference clip **plus its transcript**; cross-lingual cloning carries the reference accent. "Voice design" was trained on Chinese/English only.
- **CPU/Actions:** official examples are GPU (`cuda`/`mps`); community CPU/FP16/GGUF ports exist but no official CPU quickstart, speed/RTF unknown (diffusion LM, expected slow on 2–4 vCPU). Not run: not worth a lab slot while the weights are non-commercial. If the owner wants it for private listening only, add an `omnivoice` engine to `lab.py` (pip `omnivoice`, CPU device, ref clip = an edge-tts voice, **not** a real person) and a `mode=omnivoice` job; expect >15 min and a ~GB download.
- The repo `huytranvan2010/AI-auto-generate-video` uses it as a local Vietnamese TTS endpoint (`POST /tts`); same licence limit applies to anyone publishing monetised output.

### 9c. VieNeu checkpoint verified (run 46821719471, mode=vieneu, artifact `voice-lab-vieneu` 15575412913)
`Vieneu()` default downloads **`pnnbao-ump/VieNeu-TTS-v3-Turbo`** (+ audio codec `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX`), i.e. **not** the CC-BY-NC 0.3B GGUF. The v3 Turbo card states Apache-2.0 (web search; confirm on the card, and check the codec's licence, before commercial use). CPU on the runner: load 3.3 s, RTF 0.75 (this run) / 0.61 (run #2). So the §3/§9 "default checkpoint unknown" caveat is resolved: VieNeu v3 Turbo is the only open Vietnamese voice that is both free and (per its card) commercial. Quality still needs the owner's ear: ASR heard "token"/"prompt caching" wrong in run #2.

## 10. Expressive, self-hosted, commercial-OK open models (desk research 2026-12-02; web search of model cards/trackers, tracker pages are community-maintained → re-verify the LICENSE file of the exact repo before shipping)
Owner question: "smoother, human-like intonation, free, self-run, commercial use". Columns: vi/en/pt-BR/de/fr support; licence of weights (code/codec can differ); expressiveness; CPU on Actions?

| Model | Languages | Licence (weights) | Expressiveness | CPU on Actions |
|---|---|---|---|---|
| **Chatterbox Multilingual** (Resemble) | 23 incl. en, pt, de, fr; **no vi** | MIT (HF card; NVIDIA catalogue page cites its own agreement → check); output carries an inaudible PerTh watermark | `exaggeration` / `cfg_weight` emotion control; Turbo (350M, English) adds tags `[laugh] [chuckle] [cough]…` | examples use CUDA; CPU works but slow, untested → **added to lab** |
| **Qwen3-TTS 0.6B/1.7B** (Alibaba) | zh, en, ja, ko, de, fr, ru, pt, es, it; **no vi** | Apache-2.0 (HF cards) | natural-language style/emotion instructions on 1.7B (0.6B disputed); voice design | community C engine: 0.6B RTF 0.5–0.7 on an M1; PyTorch CPU slower → **added to lab (0.6B CustomVoice)** |
| **VieNeu-TTS v3 Turbo** | vi only | Apache-2.0 per card (codec licence to check) | decent, mispronounces English terms | yes, RTF 0.6–0.75 (measured) |
| Orpheus TTS (Canopy) | English 3B; multilingual *research preview*: fr, de, ko, hi, zh, es/it; **no vi, no pt** | repo/cards say Apache-2.0, some aggregators say Llama-3.2 licence → verify; multilingual repos gated | emotion tags `<laugh> <sigh>…` (English; multilingual tags unclear) | 3B Llama-based: GPU needed in practice |
| Kokoro-82M | en, es, fr, hi, it, ja, pt-BR, zh; no vi/de | Apache-2.0 | calm, no tags | yes (measured RTF 0.26–0.30) |
| Zonos (Zyphra) | multilingual list changes (en + a few); vi unlikely | Apache-2.0 (tracker) | emotion/speed controls | ~6 GB VRAM → GPU |
| Dia (Nari) | English only | Apache-2.0 | dialogue with `(laughs)` tags | GPU |
| Sesame CSM-1B | English | Apache-2.0 (tracker) | conversational | GPU preferred |
| Parler-TTS | English | Apache-2.0 | prompt-described style | slow CPU |
| MeloTTS | en, es, fr, zh, ja, ko (no vi/pt/de) | MIT | plain | yes, fast |
| StyleTTS2 | English | code MIT but weights/phonemizer terms unclear | good prosody | CPU slow |
| Higgs Audio v2/TTS 2 (Boson) | en, zh, de, ko (+ more per 3rd parties) | model card "other" + extra commercial terms; **v3 research/non-commercial** | very expressive | GPU |
| VibeVoice (Microsoft) | not verified | not verified (search returned nothing) | long-form multi-speaker | GPU |
| Fish Speech / OpenAudio S1-mini, S2 | multilingual | **non-commercial; commercial needs a written licence from Fish Audio** | strong, emotion tags | GPU |
| F5-TTS (+ vi fine-tunes) | vi fine-tunes exist | **CC-BY-NC** (Emilia data) → all derivatives NC | good | GPU |
| XTTS-v2 / viXTTS | 17 langs / vi | **Coqui CPML non-commercial** | good | slow CPU |
| Viterbox (Chatterbox vi fine-tune) | vi (+ base langs) | **CC BY-NC 4.0** | – | – |
| ZaloPay vietnamese-tts | vi | listed CC-BY-4.0, base model/data not verified | – | – |
| ZeroTTS (vi) | vi | not verified | claims RTF 0.5 on CPU | claimed yes |

**Findings**
- No Apache/MIT Vietnamese fine-tune of Chatterbox/Orpheus/F5 was found: every Vietnamese community model with a stated licence is non-commercial (inherits Emilia/viVoice/Coqui terms). For Vietnamese the legit free options stay: VieNeu v3 Turbo (Apache), Piper (weak), edge-tts (grey licence).
- "More human than Adam, free, commercial" does not exist today for Vietnamese. For **en/pt-BR/de/fr**, Chatterbox Multilingual (MIT) and Qwen3-TTS (Apache-2.0) are the two real contenders; both need listening and a CPU speed check (see §10b).
- **Free GPU** (Kaggle/Colab): Kaggle's Terms of Use restrict use to internal personal non-commercial use, so generating monetised content there is a licence risk; Colab terms were not verified. Both need an owner account and are manual, not CI. Not registered, not recommended. Alternative: lower-cost GPU only if the owner approves spend.

### 10b. Lab run (mode=expressive: Chatterbox multilingual + Qwen3-TTS 0.6B, CPU, en/pt/de/fr, same 3 sentences, x1.22 + loudnorm)
Run 46822494694.
- **Qwen3-TTS 0.6B CustomVoice (speaker "Ryan")**: ran on the CPU runner; artifact `voice-lab-qwen3` (id 15576601376: `qwen3_en|pt|de|fr.mp3`). Load 27 s; **RTF 6.3–6.5** (≈ 6.4 CPU-seconds per audio second ⇒ a 60 s Short ≈ 6.5 min, 10 Shorts/day ≈ 65 min of free runner time; long-form 6 min ≈ 40 min → exceeds the 30-min job limit unless split per chapter). Apache-2.0. No CER computed (not in the merge job): listen first.
- **Chatterbox Multilingual (default voice, exaggeration/cfg defaults)**: ran on CPU; artifact `voice-lab-chatterbox` (id 15577535844: `chatterbox_en|pt|de|fr.mp3`). Load 35 s; **RTF 4.1–4.7** (faster than Qwen3 here). MIT. No CER computed: listen first. The whole job took far longer than the generation itself (install + ~GB model download), so budget ~15–20 min of runner time per job even for short clips.
- Both are CPU-feasible for batch jobs on Actions but far slower than Kokoro (RTF 0.3) and edge-tts. Use them only for hero Shorts in en/pt/de/fr if the owner prefers their intonation over Kokoro/edge; neither supports Vietnamese.

### 9d. Decision: VieNeu-TTS v3 Turbo = main FREE Vietnamese candidate (owner listened to `vieneu_vi.mp3`: "fairly good")
- Licence status: model card says Apache-2.0 (web search). Codec `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX`: only an aggregator shows `apache-2.0`; the OpenMOSS GitHub README says it follows the root LICENSE file → **not confirmed from the primary source yet**. `mode=vtune` pulls the real HF `cardData.license` + LICENSE text of both repos into `voice-lab-vtune/licences.json`; confirm before commercial use.
- Open items being tested by `mode=vtune`: (1) licences above; (2) Vietnamese phonetic respelling of English terms (Chrome→"crôm", token→"tô-ken", prompt→"prom", caching→"ké-sinh") with CER/ASR before vs after; (3) voice and parameter options exposed by the installed `vieneu` API, all with x1.22. Results are appended below after the run.

### 9e. VieNeu v3 Turbo tuning results (run 46822560893, `mode=vtune`, artifact `voice-lab-vtune` 15576620542; ASR = faster-whisper small, 1 sample each, sampling is stochastic → low confidence)
- **Licences (read from the HF repos by the workflow):** `pnnbao-ump/VieNeu-TTS-v3-Turbo` = `license: apache-2.0`; its README FAQ states the licence covers all shipped artifacts incl. the preset voices and that generated audio "may be used in commercial and monetized content". Both `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano` and `...-Nano-ONNX` carry `license: apache-2.0` in HF metadata (no separate LICENSE file text was found in the repos; keep the notices when redistributing). → **commercial use is allowed per the model cards.** Note `infer(..., apply_watermark=True)` is the default (inaudible watermark; keep AI-voice disclosure anyway).
- **API found** (`infer(text, ref_audio, voice, style, denoise, temperature=0.8, top_k=25, top_p=0.95, repetition_penalty=1.2, silence_p=0.15, phoneme_dict=…)`): 20 preset voices with style tags (e.g. "Thiện Minh — Nam · Bắc · kể chuyện", "Thiền Tâm Đức — kể chuyện", "Trúc Ly — Nữ", "Adam bựa — Nam · tự nhiên", "Mai Anh — tin tức"); **no speed parameter** → keep ffmpeg x1.22; a `phoneme_dict` argument exists (built-in way to force pronunciations, not tested).
- **Voices (orig text, phonetic respelling, CER vs script):** Adam bựa 0.132 · Trúc Ly 0.146 · default 0.160 · Thiện Minh 0.167. **Temperature:** 0.5 → 0.146, default 0.8 → 0.160, 1.0 → 0.201 (worse, garbles words). Use temperature 0.5–0.6.
- **English terms:** respelling helps only where the term is dense: sentence set "Chrome/ChatGPT/prompt/token/caching": CER 0.337 raw → 0.247 respelled; ASR heard "tô kèn"/"kết sinh" (close to intended) versus "tốt cần"/"cả sinh" raw. "Chrome"→"crôm" did **not** help (ASR heard "cơ dụng") and "prompt" stays garbled ("Prom"). On the 3 original sentences there was no gain (0.160 respelled vs 0.136 raw, within noise). Recommendation: respell only `token → tô-ken`, `caching → ké-sinh`, keep product names as-is, and try the `phoneme_dict` argument next; always verify by ear.

### 9f. Owner decision on English terms in VieNeu (2026-12-02): READ THE ORIGINAL TEXT, NO PHONETIC RESPELLING
The owner listened to `vieneu_vi.mp3` (original text) and `orig_phon`: the original spelling pronounces English terms better (the ASR-based CER in §9e was misleading). Rule: send VieNeu the script text unchanged (token, caching, ChatGPT stay as written). Only "prompt" is still under test (variants `prompt_raw`, `prom-pờ`, `prôm`, and `phoneme_dict` with IPA / Vietnamese respelling) in `mode=round2`; judge by ear first, ASR second.

### 10c. Round 2 (`mode=round2`, three jobs, artifacts `voice-lab-r2vieneu`, `voice-lab-r2qwenvi`, `voice-lab-r2kokoro`)
- **VieNeu:** every preset voice (20) reads the 3 Vietnamese sentences (original text, temperature 0.5, x1.22) → `vieneu_<voice>.mp3`; `report.json` lists label (gender · region · style), CER, ASR. Plus Thiện Minh and Trúc Ly reading the 3 English sentences and one Vietnamese sentence full of English terms (`*_en.mp3`, `*_mix.mp3`) and the model-card lines that mention English/code-switching; plus "prompt" pronunciation variants (`vieneu_prompt_*.mp3`).
- **Qwen3-TTS 0.6B reading Vietnamese** (not an official language): `language=Auto` and `Vietnamese`, speaker Ryan + one other speaker, with ASR CER (does it keep the tones?).
- **Kokoro voices (speed 1.0, then x1.22 + loudnorm):** en am_liam, am_michael, am_eric, am_echo, am_puck, am_onyx, af_heart, af_nicole, af_sky, af_bella, bm_lewis, bm_daniel; pt-BR pm_alex, pm_santa, pf_dora; fr ff_siwis. From memory of the community voice-grade table (unverified): the best-graded voices are `af_heart` and `af_bella`; of the male voices `am_michael` and `am_puck` grade highest (C+), `am_liam/am_eric/am_echo/am_onyx` and `bm_*` grade lower. For a "young tech reviewer" feel try `am_puck`, `am_michael`, `af_heart`.
Results are appended below after the run.

#### 10c results (run 46825244613; ASR = faster-whisper small, 1 sample per item → indicative only; listen)
- **Kokoro voices** (artifact `voice-lab-r2kokoro` 15577696101): 16 files `kokoro_<lang>_<voice>.mp3`, RTF 0.44–0.52 on the runner. Nothing to rank by CER (all ≈ equal); judge by ear.
- **Qwen3-TTS 0.6B reading Vietnamese** (artifact `voice-lab-r2qwenvi` 15576848112): `language="Vietnamese"` is **rejected** (supported: auto, chinese, english, french, german, italian, japanese, korean, portuguese, russian, spanish) but `language="Auto"` works: Ryan CER 0.177, aiden CER 0.163 (VieNeu ≈ 0.12–0.20), RTF ≈ 4.7. English terms are still mangled by Ryan ("tục con", "Promcasting"); aiden heard "token", "Chrome caching". Other speakers not tried: dylan, eric, ono_anna, serena, sohee, uncle_fu, vivian. Tones look intact by ASR; naturalness unknown.
- **VieNeu v3 Turbo** (artifact `voice-lab-r2vieneu` 15577437764, 25 voices listed — the card says 23 built-in presets across North/Central/South; `report.json` has gender · region · style label, CER and ASR per voice, text unchanged, temperature 0.5, x1.22):
  - Lowest CER (≈ most intelligible): Mỹ Duyên (nữ·Nam·đọc truyện) 0.109; Adam bựa, Mai Anh (nữ·Bắc·tin tức), Hải Đăng, Đức Trí 0.116; Trúc Ly, Quỳnh Anh 0.122; Phạm Tuyên 0.136; Adam (nam·Nam) 0.136. Storytelling-style voices: Thiền Tâm Đức 0.150, Thanh Bình 0.184, Thục Đoan 0.177, Ngọc Linh 0.204, Thiện Minh 0.190 (storytelling but less clear in ASR), Thái Sơn 0.218. **Central-accent voices are weakest**: Quang Sơn 0.347, Ngọc Trân 0.225.
  - **English / code-switching: yes.** The model card states "seamless bilingual (En–Vi) code-switching", inline emotion cues, 48 kHz, trained from scratch on ~10 000 h English–Vietnamese. Measured: Thiện Minh and Trúc Ly read the 3 English sentences with CER 0.119 (ASR transcribed them nearly verbatim; only "prompt caching" → "prom catching" for Thiện Minh). On the Vietnamese sentence full of English terms ("Mở Chrome, dán prompt vào ChatGPT rồi bật prompt caching để tiết kiệm token."): **Trúc Ly CER 0.049** (heard "Chrome", "prompt", "caching", "token" correctly) vs Thiện Minh 0.246 (mis-heard "Chrome" for "prompt"/"caching") → voice choice matters for terms; Trúc Ly is the safest tested.
  - **"prompt" fix:** only the respelling **"prom-pờ"** was recognised as "prompt" by ASR (raw text → "Prom"; "prôm" → hallucinated; `phoneme_dict` with IPA or Vietnamese respelling did not help: it was accepted without error but pronounced "pôn pôn"/dropped). Still judge by ear; with Trúc Ly the raw word "prompt" was already fine, so respell only when a specific voice mis-reads it.

### 10d. Emotion / prosody (`mode=emotion`; artifacts `voice-lab-emotion-vieneu`, `voice-lab-emotion-kokoro`)
- **VieNeu v3 Turbo cue syntax (model card, README "Full features guide"):** inline cues `[cười]` (laugh), `[thở dài]` (sigh), `[hắng giọng]` (clear throat), marked **EXPERIMENTAL**; example `tts.infer("Nghe hay quá đi [cười]. Để mình nói tiếp [hắng giọng].", voice="Phạm Tuyên")`. The `style` argument is **ignored** on v3 Turbo ("pick the reading character through the voice"). Card tip: temperature ≈ 0.8 is the most stable, higher = more expressive but less stable (our earlier single-sample test preferred 0.5; use 0.8 for the emotion test). No cue for emphasis/whisper is documented.
- Test: voices Trúc Ly, Thiện Minh, Mỹ Duyên, Mai Anh read 3 storytelling paragraphs (~15 s each, with `...`, `!`, `?`, `;`, `:`) twice, plain vs with cues (`vieneu_emo_<voice>_plain|tags.mp3`, x1.22); `report.json` checks that cue words are not read aloud.
- **Kokoro `am_puck`** without any extra model (files `kokoro_puck_A_plain|B_punct|C_speed|D_pauses.mp3`): A plain; B punctuation (`...`, em-dash `—`, `!`, `?`); C per-sentence speed 0.95/0.95/1.0/1.05 (exclamations 1.05); D punctuation + variable pauses (0.7 s after `?`/`:`, 0.5 s after `!`, 0.25 s otherwise), all x1.22 + loudnorm. Kokoro has no emotion tags; control is punctuation, speed per sentence and silence gaps only.

## Chốt của chủ kênh (owner decision, 2026-12-02)
- **Tiếng Việt = `vieneu_vi.mp3`** (run mode=full/mode=vieneu, `Vieneu()` default, original text, no phonetic respelling). Exactly how it was made: `tts = Vieneu()`; `tts.infer(text=<sentence>)` for each of the 3 sentences (no `voice`, no `temperature` argument) → ffmpeg concat (0.35 s gaps) → `atempo=1.22` → `loudnorm I=-16 TP=-1.5 LRA=11` → mono 44.1 kHz mp3 128k. Checkpoint downloaded: `pnnbao-ump/VieNeu-TTS-v3-Turbo` (Apache-2.0) + codec `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX` (Apache-2.0).
- **Which voice/params that is:** the model card says "Default voice: **Minh Quân**" (README, voice list). The call passed `voice=None`, so it is the SDK default = Minh Quân (NOT independently confirmed: `tts.resolve_voice_name(None)` returned the string "None" in run 46826750208; only the README says Minh Quân). Parameters = the installed `infer()` defaults: `temperature=0.8, top_k=25, top_p=0.95, max_new_frames=300, repetition_penalty=1.2, repetition_window=64, silence_p=0.15, crossfade_p=0.0, denoise=True, use_ref_codes=True, apply_watermark=True, max_chars=256`; `style` ignored on v3 Turbo; 48 kHz output resampled to 44.1 kHz by ffmpeg; speed only through ffmpeg `atempo` (no model speed parameter). Pipeline pin to reproduce: `pip install vieneu` (version at run time; pin `vieneu==3.7.1`-era after checking `pip show vieneu` in the run log).
- **English = Kokoro `am_puck`** (speed 1.0 then x1.22 + loudnorm); **Qwen3-TTS 0.6B `en` is the backup** (Apache-2.0, RTF ≈ 6.4 on CPU).
- Emotion/prosody tuning for Vietnamese is tested on this same default voice (`mode=emotion`: default voice at temperature 0.8 and 0.5, plain vs cues `[cười] [thở dài] [hắng giọng]`) plus Trúc Ly, Thiện Minh, Mỹ Duyên, Mai Anh for comparison.

#### 10d results (run 46826750208, `mode=emotion`)
- **Kokoro am_puck** (artifact `voice-lab-emotion-kokoro` 15578024172): A plain 26.8 s, B punctuation 29.1 s, C per-sentence speed 27.0 s, D punctuation+pauses 29.5 s (3 paragraphs, 11-13 sentences, x1.22). Judge by ear.
- **VieNeu** (artifact `voice-lab-emotion-vieneu` 15577817332, 12 files `vieneu_emo_<voice>_<temp>_<plain|tags>.mp3`): default voice (voice=None, = the owner's chosen voice) at temperature 0.8 and 0.5, Trúc Ly, Thiện Minh, Mỹ Duyên, Mai Anh at 0.8. ASR shows **no cue word was read aloud** in any `tags` file (so `[cười] [thở dài] [hắng giọng]` are consumed as cues, not spoken); whether they actually sound like laughter/sighs must be judged by ear (experimental feature). Durations (3 paragraphs, x1.22): default t0.8 17.6/17.4 s, default t0.5 17.8/14.8 s (tags version 3 s shorter: faster/flatter?), Trúc Ly 16.6/17.0, Thiện Minh 17.8/19.5, Mai Anh 19.9/20.4, Mỹ Duyên 25.2/26.6 (slowest delivery).

## Chốt cuối — emphasis/prosody settings (objective, run 46829691570 `mode=analyze`, artifact `voice-lab-analysis` 15580256373)
Metrics per file (librosa pyin F0 in semitones, RMS dB spread, pause gaps >0.08 s at -35 dB, faster-whisper CER, 3-gram repeats, ASR/ref word-count ratio, peak). Rule: drop files with repeats/clipping/word drops, keep CER within +0.03 of the best comparable file, then take the highest F0 + energy variation. Caveats: 1 sample per config; CER is vs the plain text, so Kokoro B/D (which add 3 words such as "right?") show +0.03 CER that is NOT a real loss (ASR/ref length 1.00); no naturalness metric exists, this only measures delivery variation and stability.

**Vietnamese: VieNeu v3 Turbo, default voice (the owner's `vieneu_vi`), plain text, NO tags, temperature 0.8.**
| config (vi) | CER | F0 std st | F0 P10–P90 | energy std dB | pause mean s | ASR/ref words |
|---|---|---|---|---|---|---|
| **default t0.8 plain** | **0.069** | 3.38 | 9.2 | 7.35 | 0.24 | 0.99 |
| default t0.5 plain | 0.083 | 3.42 | 8.9 | 7.05 | 0.26 | 0.99 |
| default t0.8 **tags** | 0.163 | 3.43 | 8.9 | 8.21 | 0.26 | **0.92** (words dropped) |
| default t0.5 **tags** | 0.229 | 3.37 | 8.9 | 7.16 | 0.26 | **0.83** (words dropped) |
| Thiện Minh t0.8 plain | 0.083 | **4.14** | 10.5 | 7.37 | 0.21 | 0.99 |
| Mỹ Duyên t0.8 plain | 0.052 | 3.85 | 10.6 | 7.82 | 0.30 | 0.99 (slow: 15.6 chars/s) |
| Trúc Ly t0.8 plain | 0.090 | 3.22 | 8.3 | 6.04 | 0.25 | 0.99 |
| Mai Anh t0.8 plain | 0.083 | 3.69 | 9.2 | 6.65 | 0.29 | 0.99 |
- **Tags `[cười] [thở dài] [hắng giọng]` are rejected:** they did not raise pitch variation (3.43 vs 3.38) and swallowed neighbouring words (ASR/ref 0.92 and 0.83, CER ×2–3). Not read aloud, but they hurt intelligibility.
- **Temperature 0.8 over 0.5:** lower CER, higher P10–P90 and energy variation; also the model-card default. Do not go above 0.8 (earlier test at 1.0 garbled words).
- Keep the default voice (owner's choice): no other voice beats it by a decisive margin on both clarity and variation. Optional alternative if the owner wants livelier pitch: **Thiện Minh** (+22 % F0 std, same speed, CER 0.083, storytelling style) — judge by ear.
- Pauses are already natural (mean 0.24 s, none >0.6 s). Write real punctuation in the script (`?`, `!`, `…`, `:`): VieNeu uses it.
- Parameters to pass: `Vieneu()`; `tts.infer(text=<one paragraph ≤256 chars>, temperature=0.8)` (no `voice` = default voice; keep other defaults); text unchanged (no phonetic respelling, no tags); concat paragraphs with 0.35 s; ffmpeg `atempo=1.22,loudnorm=I=-16:TP=-1.5:LRA=11`.

**English: Kokoro `am_puck`, variant B (punctuation-rich text), speed 1.0, per-sentence synthesis, then trim + controlled gaps (untested part flagged).**
| variant | F0 std st | F0 P10–P90 | energy std dB | pause mean s | pause ratio | ASR/ref words |
|---|---|---|---|---|---|---|
| A plain | 3.58 | 8.8 | 7.73 | 0.96 | 0.36 | 0.99 |
| **B punct** (`...`, `—`, `!`, `?`) | **4.01** | **9.44** | 7.68 | 0.94 | 0.39 | 1.00 |
| C per-sentence speed 0.95–1.05 | 3.54 | 8.5 | 7.86 | 0.96 | 0.36 | 0.99 |
| D punct + variable pauses | 3.79 | 9.1 | 7.82 | 0.96 | 0.39 | 1.00 |
- **Punctuation (B) gives the most pitch variation (+12 % F0 std, +7 % P10–P90 vs plain); per-sentence speed (C) does nothing** (3.54 vs 3.58). Variable gaps (D) had no effect on pauses because every Kokoro sentence carries ~0.9 s of built-in silence (pause mean ≈ 0.95 s, 36–39 % of the time is silence versus 13–19 % for VieNeu): the pause pattern I requested was swamped. **Fix (not yet verified by a run): trim each synthesised sentence's leading/trailing silence** (`ffmpeg -af silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=1:stop_threshold=-45dB:stop_duration=0.1` or numpy trim, keep 0.05 s) **before** adding the intended gaps (0.25 s between sentences, 0.45 s after `?`, `:` and `...`, 0.6 s between paragraphs). Expect pause ratio ≈ 0.15–0.2 and a faster, less choppy delivery.
- Parameters to pass: `KPipeline(lang_code="a")`; split script into sentences; `pipe(sentence, voice="am_puck", speed=1.0)`; text with punctuation as in variant B (use `...` for hesitation, `—` for asides, `!` for emphasis, `?`); trim silence; gaps as above; ffmpeg `atempo=1.22,loudnorm=I=-16:TP=-1.5:LRA=11`. Do not use per-sentence speed changes. Qwen3-TTS 0.6B (en, Apache-2.0, RTF ≈ 6.4) remains the backup voice.

## Owner rejections (2026-12-02)
- **VieNeu "Thiện Minh" (kể chuyện)**: owner said this voice style is NOT suitable; never use it. Vietnamese remains the VieNeu default voice (Minh Quân) unless the owner picks another, and any new Vietnamese candidate must be young, energetic, professional (tech reviewer), not "storyteller".
- Chatterbox: rejected earlier (owner "không ổn"). Mai Anh (female) excluded by the male-voice criterion.

## Chốt cuối (2) — pt-BR / de / fr = Qwen3 "design một lần → ref clip → clone" (runs 46837032598, 46840999076, 46841382899)

**Quyết định (chủ kênh giao toàn quyền):** pt-BR, de, fr dùng Qwen3-TTS **VoiceDesign 1.7B một lần** (seed 1234, instruct `young male tech reviewer, enthusiastic, confident, clear, professional`, accent bản ngữ) để tạo **ref clip**, rồi **Qwen3-TTS-12Hz-0.6B-Base** `create_voice_clone_prompt` + `generate_voice_clone` tái dùng prompt cho mọi câu. Không dùng "oneshot" (ghép nhiều câu trong 1 lần generate) và không design từng câu.
- en vẫn theo chốt cũ (Kokoro `am_puck`, dự phòng Qwen3 Aiden); vi = VieNeu v3 Turbo giọng Hải Đăng (chủ nghe "khá ok"), nguyên văn, temperature 0.7.

**Vì sao (cosine ECAPA giữa các câu, min/mean):** design từng câu (cách cũ, en) .350/.435 = lẫn giọng; clone từ 1 ref: en .767/.794, pt .741/.773, de .760/.777, fr .754/.764 (giống ref .80–.85); oneshot .63–.70 min và chỉ giống ref .41–.58. Mốc cùng giọng: Kokoro .75–.83, VieNeu .67–.73, Aiden .775, Ryan .681. CER ASR 0.07–0.10, RTF clone ≈ 4.4–4.7 trên 4 vCPU (VoiceDesign thuần ≈ 10).

**Công thức cho `render/tts.py` (longform):**
1. Ref clip cố định trong repo: `assets/voice-refs/design2_{en,pt,de,fr}_ref.wav` (giọng do AI tự tạo bằng VoiceDesign, KHÔNG clone người thật; Qwen3-TTS Apache-2.0, đầu ra dùng thương mại được). Ref text (phải đúng với clip) nằm trong `render/voice_lab/lab.py` → `D2_REF`.
2. `Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.float32)`; `prompt = model.create_voice_clone_prompt(ref_audio=<ref.wav>, ref_text=D2_REF[lang])` một lần/ngôn ngữ; mỗi câu `torch.manual_seed(1234+i); model.generate_voice_clone(text=câu, language={"pt-BR":"Portuguese","de":"German","fr":"French"}[lang], voice_clone_prompt=prompt)`.
3. Cùng chuỗi ffmpeg: `atempo=1.22,loudnorm=I=-16:TP=-1.5:LRA=11`, mono 44.1 kHz. Chỉ chạy trên GitHub Actions (CPU, `pip install qwen-tts` + torch CPU).
4. Chỉ chạy lại VoiceDesign nếu muốn giọng mới (mode `design2q` xuất 4 ref .wav mới); đổi ref = đổi giọng cả kênh.

## Chốt cuối (3) — cấu hình giọng mặc định cho `render/tts.py` + `render-long` (chủ kênh DUYỆT 5 mẫu, tts-sample run 46865537458)

| ngôn ngữ | provider (`tts: "auto"`) | giọng / tham số | dự phòng |
|---|---|---|---|
| vi | VieNeu v3 Turbo | **Hải Đăng**, temperature 0.7, nguyên văn, không cue tag, nối 0.35 s | Piper `vi_VN-vais1000-medium`. **"Thiện Minh" bị cấm.** |
| en | Kokoro | `am_puck`, speed 1.0, từng câu, cắt im lặng −45 dB (giữ 0.05 s), gap 0.25/0.45/0.6 s | Qwen3 CustomVoice (Ryan), Piper |
| pt-BR / de / fr | Qwen3-TTS 0.6B-Base **clone** | ref clip `assets/voice-refs/design2_{pt,de,fr}_ref.wav` (+ en), prompt tạo 1 lần/ngôn ngữ, `seed 1234+i`, mỗi câu 1 generate | Piper |
| mọi ngôn ngữ | hậu kỳ | `atempo` 1.22 (9:16) / 1.15 (16:9) + `loudnorm I=-16 TP=-1.5 LRA=11`, mono 44.1 kHz | — |

- Chuỗi `auto` trong `tts.py`: `vi: vieneu→piper`, `en: kokoro→qwen3→piper`, `pt-BR/de/fr: qwen3clone→piper`, cuối cùng edge (chỉ khi không bắt buộc free). Script dài dùng `"tts": "auto"`; ElevenLabs chỉ cho script `hero`.
- Chạy chỉ trên GitHub Actions: `render-long.yml` (job `tts` song song, theo từng shard) → job `render`. Qwen3 clone RTF ≈ 4.5 ⇒ video 6 phút ≈ 25–30 phút CPU/ngôn ngữ; dùng `shards=4` cho pt-BR/de/fr.
- **Bản nháp câm (silent draft):** `render-long` với `draft=true` bỏ hẳn job TTS, render hình + phụ đề với thời lượng ước tính (~2.6 từ/giây), 0 đồng, không tải model. Dùng để duyệt layout trước khi tốn CPU TTS. Mẫu: `render/long/context-windows.vi.json` (`tts: auto`).
