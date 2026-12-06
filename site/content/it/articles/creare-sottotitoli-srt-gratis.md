---
id: srt-subtitles
title: Creare sottotitoli SRT gratis e correggerli
seo_title: Come creare sottotitoli SRT gratis e correggerli
description: Crea sottotitoli SRT gratis con il riconoscimento vocale nel browser, poi correggi parole, righe lunghe e tempi con un controllo in Python.
order: 205
category: workflows
tags: sottotitoli SRT|riconoscimento vocale|video
tagkeys: subtitles|speech-to-text|video
flow: Trascrivi>Correggi le parole>Correggi la lunghezza delle righe>Correggi i tempi>Controlla>Carica
glance: Costo=gratis, funziona nel browser|File=.srt in UTF-8 semplice|Obbligo=leggere ogni riga di persona
anchors: come creare sottotitoli SRT|generatore SRT gratis|correggere i tempi dei sottotitoli|sottotitoli da voce a testo
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Principiante
value: Uno script testato, solo con la libreria standard, che trova sovrapposizioni e sottotitoli difficili da leggere e sposta i tempi, più una tabella di riparazione sintomo per sintomo.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-28
publish_at: 2026-12-28T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Per creare sottotitoli SRT gratis, apri lo [Studio sottotitoli](/it/apps/subtitle-studio/), aggiungi il video o l'audio in «Sottotitoli automatici da audio o video», scegli la lingua parlata, premi **Crea sottotitoli**, correggi il testo nel riquadro di ingresso e scarica il file `.srt`. Il riconoscimento vocale (Whisper) gira nel tuo browser: il modello viene scaricato, la tua registrazione non viene caricata. La bozza avrà comunque bisogno di una lettura umana.

## Cosa c'è dentro un file SRT

Un file SRT è testo semplice. Ogni sottotitolo (un «cue») ha un numero, un intervallo di tempo, una o più righe di testo e poi una riga vuota:

```text
1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,600 --> 00:00:06,000
Today we make subtitles.
```

Il tempo è composto da ore, minuti, secondi, poi una **virgola** e i millisecondi. La [pagina di assistenza di YouTube](https://support.google.com/youtube/answer/2734698) elenca SubRip (.srt) tra i formati di base, dice che il file deve essere UTF-8 semplice e che il markup di stile non viene riconosciuto. WebVTT è un parente stretto, ma inizia con la riga `WEBVTT` e usa un [punto prima dei millisecondi](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). Rinominare `.vtt` in `.srt` quindi non lo converte.

## Prepara la prima bozza

Due nostri strumenti gratuiti possono produrre un SRT. Scegli in base a ciò che devi fare dopo.

| | [Da voce a testo](/it/apps/speech-to-text/) | [Studio sottotitoli](/it/apps/subtitle-studio/) |
| --- | --- | --- |
| Ingresso | File audio, file video o microfono | File audio o video, oppure .srt, .vtt, .ass esistente |
| Origine dei tempi | Timestamp dei segmenti di Whisper | Timestamp delle parole di Whisper, raggruppati in cue |
| Modelli | tiny (circa 44 MB), base (circa 80 MB) | tiny (circa 41 MB), base (circa 77 MB) |
| Download | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Controllo lunghezza righe | No | 32, 37, 42 caratteri o disattivato; 1 o 2 righe |
| Ideale per | Una trascrizione con un file di sottotitoli veloce | Sottotitoli che intendi correggere |

Passaggi in Studio sottotitoli:

1. Scorri fino alla sezione dei sottotitoli automatici e aggiungi il file.
2. Scegli un modello. Prova prima base se il tuo dispositivo lo regge, e tiny se è troppo lento.
3. Scegli la lingua parlata invece del rilevamento automatico quando la conosci.
4. Premi **Crea sottotitoli** e attendi. La prima volta viene scaricato il modello.
5. I cue compaiono nel riquadro di ingresso. Il riquadro di uscita sotto segue le tue modifiche.
6. Premi **Scarica**.

Una trappola in Da voce a testo: i pulsanti `.srt` e `.vtt` costruiscono il file dai segmenti riconosciuti, **non** dal riquadro della trascrizione. Le parole che correggi in quel riquadro arrivano nel testo copiato e nel file `.txt`, ma non nel file dei sottotitoli. Per correggere i sottotitoli, scarica l'SRT, aprilo in Studio sottotitoli e modificalo lì.

## Correggi le parole

La [scheda del modello Whisper](https://github.com/openai/whisper/blob/main/model-card.md) avverte che il modello può scrivere testo mai pronunciato, può ripetersi ed è meno accurato per alcune lingue, accenti e dialetti. Quindi riproduci il video e leggi in parallelo. Guarda in particolare:

- nomi, nomi di prodotti e termini tecnici;
- numeri, prezzi, date e negazioni («può» contro «non può»);
- frasi che compaiono durante silenzi o musica;
- la stessa frase ripetuta più volte.

Se vuoi che un chatbot ti aiuti con la punteggiatura, digli di lasciare invariati numeri e intervalli di tempo, poi esegui il controllo qui sotto. Non incollare registrazioni private in un servizio che non hai verificato.

## Correggi lunghezza delle righe e velocità di lettura

Netflix pubblica regole di consegna per le proprie produzioni. Sono un utile metro di paragone, non una legge per il tuo canale. I [requisiti generali](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) consentono al massimo due righe e un cue che dura da cinque sesti di secondo a 7 secondi. La [guida di stile inglese](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) fissa 42 caratteri per riga e fino a 20 caratteri al secondo per i programmi per adulti.

Studio sottotitoli usa di default 42 caratteri e 2 righe. Un cue che non ci sta viene tagliato in più cue e, quando non ci sono i tempi delle parole, il tempo è diviso in proporzione ai caratteri. Controlla a orecchio i nuovi punti di taglio. Lo strumento non corregge un cue troppo veloce da leggere: accorcia la frase o allunga il cue.

## Correggi i tempi

| Sintomo | Causa probabile | Riparazione |
| --- | --- | --- |
| Ogni riga è in ritardo della stessa quantità | Sfasamento costante, per esempio è stata tolta un'intro | Numero negativo in **Sposta** |
| Ogni riga è in anticipo della stessa quantità | È stato aggiunto qualcosa all'inizio | Numero positivo in **Sposta** |
| Bene all'inizio, poi sempre peggio | Frame rate o velocità di riproduzione diversi | Dilata tutti i tempi con un unico fattore |
| Una sezione è sfasata dopo un taglio | Il video è stato montato | Ritemporizza dal taglio in poi, o trascrivi di nuovo |
| Due cue a schermo insieme | Tempi sovrapposti | Chiudi il primo prima che inizi il successivo |
| Caratteri strani | Codifica del testo sbagliata | Salva in UTF-8 |

**Sposta** è in secondi. Il più fa comparire i sottotitoli più tardi, il meno prima, e i tempi non scendono mai sotto zero.

Il menu del frame rate moltiplica ogni tempo per un rapporto fisso. La voce «23.976 → 25» moltiplica per circa 1,0427, rendendo i tempi più tardivi. «25 → 23.976» moltiplica per circa 0,959. Non fidarti della sola etichetta: dopo la scelta, prova una riga vicino alla **fine** del video. Se la deriva è raddoppiata, usa la voce opposta.

## Controlla il file con Python

Gli strumenti sopra non segnalano sovrapposizioni né velocità di lettura. Questo script usa solo la libreria standard, non richiede rete e inoltre sposta o dilata i tempi.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Salvalo come `srtcheck.py` ed esegui `python3 srtcheck.py`. Quando abbiamo eseguito questo blocco, ha stampato:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Per usarlo sul tuo file, sostituisci `SAMPLE` con `open("video.srt", encoding="utf-8-sig").read()`, cancella le righe `assert` (descrivono l'esempio) e salva il risultato in un nuovo file con `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. Senza `encoding`, alcuni sistemi (spesso Windows) si bloccano sul testo accentato o lo salvano nella codifica sbagliata. Conserva l'originale.

Il parser è volutamente severo: si ferma davanti a una riga vuota mancante o a un punto al posto della virgola. Un programma più tollerante potrebbe saltare in silenzio un cue del genere, quindi qui un errore ben visibile è più utile. I numeri dei cue nel suo rapporto contano dall'inizio del file.

## Carica su YouTube

In YouTube Studio, [i passaggi documentati](https://support.google.com/youtube/answer/2734796) sono: apri **Sottotitoli** (Subtitles), scegli il video, aggiungi la lingua, premi **Aggiungi** (Add), scegli **Carica file** (Upload file), seleziona **Con tempi** (With timing), premi **Continua** (Continue), seleziona il file e salva. Poi guarda il video con i sottotitoli attivi.

Se modifichi anche il video stesso, vedi gli strumenti video IA gratuiti, l'IA per chi crea contenuti su YouTube e un [flusso di lavoro con strumenti IA gratuiti](@guide:free-workflow). Per le registrazioni di chiamate, [verbali con l'IA](@guide:ai-meeting-notes) copre la parte di sintesi, e [cosa sono i token](@guide:tokens) spiega come i modelli tagliano il testo in pezzi.

## Approfondimento

**Come nascono i timestamp.** Entrambi gli strumenti decodificano l'audio a 16 kHz nel browser e lo trascrivono in finestre di 30 secondi con sovrapposizione. Da voce a testo chiede a Whisper i timestamp dei segmenti. Studio sottotitoli chiede i timestamp delle parole, poi inizia un nuovo cue a una pausa, dopo la punteggiatura finale, oltre una durata massima o quando il testo non ci sta più. Sono stime del modello, quindi un cue può iniziare un po' prima o dopo la voce.

**I tempi delle parole non restano nell'SRT.** L'SRT conserva solo l'intervallo del cue. Dopo i sottotitoli automatici, lo studio lavora sul testo SRT nel riquadro di ingresso, quindi un ASS karaoke ricavato da lì va controllato parola per parola.

**File stereo.** Gli strumenti fanno la media dei primi due canali. Se un parlante è su un canale molto basso, sistema il mix audio prima di trascrivere.

**Scelta del modello.** Il [repository di Whisper](https://github.com/openai/whisper) elenca modelli più grandi di tiny e base e dice che le prestazioni variano molto da lingua a lingua. Gli strumenti nel browser offrono solo i due piccoli. Se la bozza è scadente, un modello più grande eseguito in locale è un'opzione, al costo di installazione e memoria.

**Limiti del controllo.** Non può dire se le parole sono giuste o se un cue corrisponde alla voce. Conta i caratteri come code point Python, quindi normalizza prima (NFC) il testo accentato scomposto.

## Domande frequenti

### Posso fare i sottotitoli senza caricare il mio video?

Sì. In entrambi gli strumenti la registrazione è elaborata sul tuo dispositivo. Vengono scaricati solo i file del modello e del runtime.

### I sottotitoli sono impressi nell'immagine?

No. Ottieni un file separato. Studio sottotitoli non può imprimere i sottotitoli nel video; se ti serve, importa il file in un editor video.

### SRT o VTT?

Usa quello richiesto dalla destinazione. YouTube accetta entrambi. Le pagine web che usano l'elemento HTML `track` usano WebVTT.

### Gli strumenti possono tradurre i sottotitoli?

Questi strumenti trascrivono la lingua parlata; sono impostati per la trascrizione, non per la traduzione. Traduci il testo separatamente, mantieni i tempi e fallo leggere a qualcuno che conosce la lingua.

### Quanto tempo ci vuole?

Dipende dalla durata della registrazione, dal modello e dal dispositivo. Non diamo cifre; prova prima un estratto di un minuto.

→ [Strumenti IA gratuiti: checklist di un flusso completo](@guide:free-workflow) · [Verbali con l'IA: dalle riunioni confuse alle azioni](@guide:ai-meeting-notes) · [Token IA: 6 miti che ti fanno spendere di più](@guide:tokens) · [Usare l'IA in sicurezza](@guide:safety) · [Allucinazioni dell'IA: 7 errori comuni e come evitarli](@guide:hallucination)
