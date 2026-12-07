---
id: audio-loudness
title: Volume dei video (LUFS): come normalizzarlo gratis
seo_title: Normalizzare il volume dei video (LUFS) gratis
description: Cosa significa LUFS, quali target sono davvero pubblicati e come misurare e normalizzare gratis l'audio dei tuoi video con FFmpeg o Audacity.
order: 212
category: workflows
tags: LUFS|audio|video
tagkeys: loudness|audio|video
flow: Misura>Scegli un target>Controlla i picchi>Normalizza>Misura di nuovo
glance: Costo=strumenti gratuiti|Unità=LUFS (integrata)|Attenzione a=true peak e frequenza di campionamento
anchors: normalizzare il volume audio|cosa sono i LUFS|ffmpeg loudnorm due passaggi|video troppo basso
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Principiante
value: Un misuratore di loudness testato con la sola libreria standard e un calcolo del guadagno, più un'esecuzione FFmpeg a due passaggi misurata, inclusi i casi in cui cambia in silenzio modalità o frequenza.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify dichiara di riprodurre i brani a [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/); Apple raccomanda ai podcaster di mantenersi [intorno a -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). Per normalizzare gratis il tuo video: misura la loudness integrata, scegli il target che la destinazione pubblica davvero, esegui due volte il filtro `loudnorm` di FFmpeg (oppure Loudness Normalization in Audacity), lascia intatta l'immagine e misura di nuovo il risultato.

## I LUFS in parole semplici

LUFS significa "loudness units relative to full scale". È un numero che indica quanto **suona** forte un intero programma, non quanto è alta la sua forma d'onda. Nei file normali tutti i valori sono negativi, e più vicino a zero significa più forte: -14 è più forte di -23. LKFS è la stessa unità con un altro nome.

La misura è definita in [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770); la versione indicata come in vigore al nostro controllo era la BS.1770-5. In breve, il segnale viene filtrato per assomigliare al modo in cui sentiamo, mediato su blocchi brevi, e i blocchi molto deboli vengono ignorati perché le pause non abbassino il numero.

Tre numeri si confondono facilmente:

- **Loudness integrata (LUFS):** l'intero file in un solo valore. È a questo che si riferiscono i target.
- **True peak (dBTP):** il livello più alto della forma d'onda ricostruita, incluso ciò che accade tra i campioni.
- **Sample peak (dBFS):** il campione memorizzato più alto. Può essere inferiore al true peak.

## Quale target usare?

Usa il valore pubblicato da chi riceve il file. Questi sono quelli che abbiamo potuto confermare su pagine ufficiali il 2026-12-05:

| Pubblicato da | Si applica a | Loudness | Picco |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Programmi broadcast | -23,0 LUFS | -1 dBTP in produzione |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Audio dei podcast | circa -16 LKFS, ±1 dB | true peak non oltre -1 dB FS |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Master musicali e riproduzione | -14 LUFS | true peak sotto -1 dB; -2 se più forte di -14 |

**E YouTube, TikTok o i Reels?** Non diamo alcun numero. La [pagina di YouTube sulla codifica di caricamento](https://support.google.com/youtube/answer/1722171) che abbiamo controllato elenca codec audio, canali, frequenza di campionamento e bitrate, ma nessun target di loudness. Le cifre ripetute nei blog per queste piattaforme non sono qualcosa che possiamo verificare. Se un cliente o una piattaforma ti dà un target scritto, usa quello. Se nessuno lo fa, scegli un valore, usalo per tutti i tuoi video e ascoltali accanto a video che trovi confortevoli. È uno stile di casa, non una regola.

## Misura prima di cambiare qualcosa

La via più rapida non richiede installazioni. Il nostro [Video Checker](/it/apps/video-checker/) legge un file video o audio nel browser, senza caricarlo, e mostra loudness integrata e sample peak. Conosci i suoi limiti:

- misura soltanto; non modifica il file;
- la casella del target parte da -14 come riferimento comune, non come regola, quindi scrivi il tuo;
- riporta il **sample peak**, non il true peak;
- misura l'audio solo fino a 15 minuti e 500 MB, dopo che il browser lo ha ricampionato a 48 kHz.

Con FFmpeg installato, questo stampa i numeri necessari al passo successivo e non scrive alcun file:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Qui -16 è solo un target di esempio. Sostituiscilo con il tuo. Alla fine del log ottieni `input_i`, `input_tp`, `input_lra`, `input_thresh` e `target_offset`.

## Normalizza con FFmpeg in due passaggi

La [documentazione di loudnorm](https://ffmpeg.org/ffmpeg-filters.html) descrive l'uso a passaggio singolo e doppio. Per un file finito usane due: reinserisci i valori misurati.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Usa i **tuoi** numeri misurati, non questi. `-c:v copy` [copia il flusso video](https://ffmpeg.org/ffmpeg.html) senza ricodificarlo, quindi viene elaborato solo l'audio. `TP=-1.5` lascia un po' più di margine rispetto a -1; quel margine è una nostra scelta. Se lo digiti in zsh con variabili di shell, scrivi `${VAR}` dentro le virgolette, perché `$VAR:l` lì ha un significato speciale.

### Cosa è successo quando l'abbiamo eseguito

Abbiamo creato un video di prova di 40 secondi con un tono sintetico a 997 Hz che cambia livello ogni 10 secondi, usando FFmpeg 8.1.2. Questo comando lo genera, così puoi ripetere il test:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

È un tono, non parlato, quindi considera i risultati una dimostrazione di comportamento. Abbiamo misurato ogni file con il comando di misura sopra (`input_i` e `input_tp`) ed eseguito il secondo passaggio una volta per target, cambiando solo `I=`. Un'altra versione di FFmpeg può dare numeri leggermente diversi.

| Esecuzione | Modalità segnalata | Loudness rimisurata | True peak rimisurato |
| --- | --- | --- | --- |
| Prima | nessuna | -21,57 LUFS | -17,88 dBTP |
| Target -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Target -5 (volutamente estremo) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Due lezioni. Primo, leggi la riga "Normalization Type". La documentazione dice che la modalità lineare richiede tutti e quattro i valori misurati, un loudness range target non inferiore a quello della sorgente e un guadagno che non spinga il true peak oltre il tuo limite; altrimenti ripiega sulla modalità **dinamica**, che cambia il livello nel tempo. Secondo, la modalità dinamica non ha centrato esattamente il target estremo: l'uscita misurava -5,24 LUFS per un target di -5, con il true peak al limite di -1,5. Misura sempre il file in uscita.

Abbiamo anche eseguito un passaggio singolo a -16 senza `-ar 48000`: l'audio in uscita risultava a **96.000 Hz**. La documentazione spiega che la modalità dinamica sovracampiona a 192 kHz per rilevare i true peak e dice di impostare esplicitamente la frequenza di uscita.

## In alternativa, normalizza con Audacity

Se preferisci i pulsanti e lavori su un file audio, il [manuale di Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) colloca la funzione in **Effect > Volume and Compression > Loudness Normalization** (nomi dei menu in inglese). Scegli la loudness percepita e scrivi il tuo target; il valore predefinito è -23 LUFS. Nota l'opzione "dual mono": è attiva di default e cambia il modo in cui si misura una traccia mono, quindi un altro misuratore può discostarsi di circa 3 LU. Non abbiamo eseguito Audacity per questa guida; questo paragrafo segue il manuale. Rimetti l'audio esportato nel video con il tuo editor.

## Controlla i conti con Python

Questo script richiede solo la libreria standard e niente FFmpeg. Implementa la misura a 48 kHz, poi chiede: se alzo semplicemente il volume fino al target, i picchi ci stanno ancora?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Salvalo come `loudness.py` ed esegui `python3 loudness.py`. La nostra esecuzione ha stampato:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

I due segnali hanno la stessa loudness, eppure uno non si può semplicemente alzare: un singolo clic è già vicino al fondo scala. Il guadagno è una sottrazione (target meno misurato) e ogni picco si sposta della stessa quantità. Quando non ci sta, devi riparare il clic, limitare i picchi o accettare un target più basso.

Per misurare un tuo file, esporta un WAV a 48 kHz e 16 bit (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), poi chiama `lufs(read_wav("a.wav"))`. Sul file di prova sopra, questo script ha dato -21,44 LUFS e il filtro `ebur128` di FFmpeg ha riportato -21,4 per l'originale AAC. Con un file silenzioso `lufs` restituisce `None`. Python puro è lento sui file lunghi.

## Risolvi i problemi che la normalizzazione non risolve

- **La musica copre la voce.** Un unico valore di guadagno sposta entrambe. Abbassa prima la musica nell'editor.
- **Un interlocutore è molto più basso.** Regola quella sezione o traccia prima di normalizzare l'insieme.
- **Sale anche il rumore.** Alzare una registrazione debole alza il fruscio della stessa quantità.
- **Registrazione in clipping.** La distorsione già presente nel file resta lì.

## Dove si inseriscono gli altri nostri strumenti

[Script to Video Studio](/it/apps/script-to-video-studio/) livella la voce fuori campo IA che genera in base all'**RMS** (target -16 dBFS, picco mantenuto pari o inferiore a -1 dBFS). L'RMS non è LUFS, quindi misura il video esportato se hai un requisito di loudness. [Vertical Clipper](/it/apps/vertical-clipper/) non ha il controllo del volume; regola prima il livello della sorgente, poi vedi come trasformare un video orizzontale in verticale.

Per il resto del flusso di lavoro leggi [strumenti video IA gratuiti](@guide:free-ai-video-tools), [IA per YouTuber](@guide:ai-for-youtube-creators), [creare sottotitoli SRT](@guide:srt-subtitles) e la nostra [checklist del flusso di lavoro IA gratuito](@res:free-workflow). Se le voci IA fanno parte del tuo video, consulta [la nostra informativa sui contenuti IA](@page:ai) per vedere come etichettiamo le nostre.

## Approfondimento

**Gating.** Il misuratore usa blocchi di 400 ms con sovrapposizione del 75%. I blocchi pari o inferiori a -70 LKFS vengono scartati, poi quelli più di 10 LU sotto la media rimanente. Per questo l'ultimo controllo dello script, che aggiunge silenzio, quasi non sposta il risultato.

**Canali.** Lo stesso segnale mono su due canali misura circa 3 LU in più che su uno. Decidi cosa stai misurando prima di confrontare gli strumenti.

**Loudness range.** L'LRA descrive quanto varia la loudness. Nel nostro test, un tono costante con LRA misurata di 0,00 è rimasto in modalità dinamica anche con target -16, con tutti i valori misurati forniti e `linear=true`. Lo abbiamo creato con `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Se lo vedi, non presumere la modalità lineare: leggi il riepilogo.

**La normalizzazione in riproduzione non è la tua.** Spotify dichiara di applicare un guadagno durante la riproduzione e di poter limitare quanto alza un brano debole per via dell'headroom. Altri servizi possono comportarsi diversamente, e non affermiamo nulla su quelli che non abbiamo controllato.

**Limiti dello script.** Gestisce uno o due canali, solo coefficienti a 48 kHz, solo il sample peak, e non è stato certificato con segnali di prova ufficiali oltre le asserzioni mostrate.

## Domande frequenti

### Più forte è sempre meglio?

No. Se un servizio abbassa i file forti, la loudness in più non porta nulla e una limitazione pesante può costarti qualità.

### La normalizzazione sul picco è la stessa cosa?

No. Scala in base al picco più alto. Due file con picchi uguali possono suonare con loudness molto diverse.

### Normalizzare riduce la qualità del video?

Con `-c:v copy` il video non viene ricodificato. Nel nostro comando l'audio è ricodificato in AAC, quindi conserva l'originale.

### Posso farlo da telefono?

Puoi misurare con Video Checker in un browser mobile, se riesce a decodificare il file. La via FFmpeg sopra è pensata per un computer.

### Perché due misuratori non concordano?

Controlla quale file ha letto ciascuno, true peak contro sample peak, il ricampionamento e la gestione del mono.
