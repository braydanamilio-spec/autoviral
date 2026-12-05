---
id: screen-recording
title: Come registrare lo schermo con la voce, gratis
seo_title: Come registrare lo schermo con la voce, gratis
description: Registra lo schermo con la tua voce gratis e risolvi i problemi comuni: nessun suono, audio di sistema assente, permessi bloccati, fotogrammi persi.
order: 227
category: workflows
tags: registrazione dello schermo|video|audio
tagkeys: video|audio
flow: Scegli la sorgente>Consenti il microfono>Breve prova>Registra>Controlla l'audio>Scarica
glance: Costo=gratis, integrato nel sistema o nel browser|Serve=un browser in grado di catturare lo schermo|Obbligo=una breve prova prima della ripresa vera
anchors: registrare schermo con voce gratis|registrazione schermo senza audio|registratore schermo gratis con microfono|registrare schermo e audio
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Supporto Apple: registrare lo schermo sul Mac|https://support.apple.com/en-us/102618;;Supporto Apple: permesso per schermo e audio di sistema|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Supporto Apple: registrare lo schermo su iPhone|https://support.apple.com/en-us/102653;;Supporto Microsoft: Strumento di cattura|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Guida di Chrome: permessi per fotocamera e microfono|https://support.google.com/chrome/answer/2693767;;Matroska: ID dei codec|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handler|https://mp4ra.org/registered-types/handlers;;FFmpeg: documentazione di ffprobe|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Principiante
value: Un elenco di soluzioni sintomo per sintomo per registrazioni dello schermo mute o fallite, più uno script testato con la libreria standard che cerca una traccia audio nel file.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Hai una lezione da spiegare o un bug da mostrare, e premi registra. Poi il video si riproduce in silenzio. Per registrare gratis lo schermo con la tua voce nel browser, apri [Registratore schermo](/it/apps/screen-recorder/), lascia spuntato **Registra il microfono**, premi **Avvia registrazione**, scegli lo schermo, la finestra o la scheda e consenti il microfono. Registra dieci secondi, premi **Ferma** e riascoltali prima della ripresa vera.

## Scegli un registratore

| Dove sei | Opzione gratuita | Voce |
| --- | --- | --- |
| Browser desktop | [Registratore schermo](/it/apps/screen-recorder/) | Casella del microfono, spuntata per impostazione predefinita |
| Mac | [Barra strumenti Istantanea schermo](https://support.apple.com/en-us/102618), Shift-Command-5 | Scegli un microfono in Opzioni |
| Windows | [Strumento di cattura](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), tasto Windows + Maiusc + R | La pagina di aiuto che abbiamo letto non descrive le impostazioni audio, quindi fai una prova |
| iPhone | [Registrazione schermo nel Centro di Controllo](https://support.apple.com/en-us/102653) | Tieni premuto Registra, attiva il Microfono |

I menu cambiano da una versione di sistema all'altra. Segui la pagina collegata se il tuo è diverso. Lo strumento web non può catturare lo schermo su iPhone o iPad, perché quei browser non offrono la cattura dello schermo alle pagine web.

## Registra con lo strumento nel browser

1. Imposta **Cosa registrare** su schermo, finestra o scheda.
2. Lascia spuntato **Registra il microfono** per la tua voce.
3. Anche **Registra l'audio di schermo o scheda** è spuntato. Togli la spunta se vuoi solo la tua voce.
4. Spunta **Webcam in sovrimpressione** se vuoi il tuo volto in un angolo, poi scegli angolo, dimensione e forma.
5. Mantieni il conto alla rovescia di tre secondi o scegline un altro.
6. Premi **Avvia registrazione**, scegli cosa condividere e consenti le richieste di permesso.
7. Premi **Ferma**, riproduci il risultato e premi **Scarica**.

Anche interrompere la condivisione con il comando del browser termina la registrazione. Scarica prima di chiudere la pagina, perché la registrazione è tenuta in memoria. **Prova un esempio** crea una breve registrazione con un'animazione disegnata e un tono, senza richieste di permesso. Ti dice se il tuo browser è in grado di registrare.

## Soluzione: non c'è la voce

- Controlla che **Registra il microfono** fosse spuntato prima di premere Avvia. La casella è bloccata durante la registrazione.
- Controlla il permesso del sito nel browser. In Chrome, il [percorso documentato](https://support.google.com/chrome/answer/2693767) è Impostazioni, Privacy e sicurezza, Impostazioni sito, poi Microfono.
- Controlla che il sistema usi il microfono in cui stai parlando. Potrebbe essere selezionata invece una cuffia collegata o il microfono della webcam.
- Chiudi le app di chiamata che potrebbero tenere occupato il dispositivo, poi riprova.
- Se la pagina dice che l'accesso è stato bloccato, consentilo e premi di nuovo Avvia. Se dice che non è stato trovato alcun microfono, collegane uno.

Lo strumento richiede il microfono con cancellazione dell'eco e soppressione del rumore attivate. Sono richieste al browser, che decide cosa può applicare.

## Soluzione: non c'è l'audio del computer

La tua voce e il suono del computer sono due sorgenti separate. È il browser a decidere se può offrire la seconda. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) spiega che una traccia audio è inclusa solo se l'audio è supportato e disponibile per ciò che hai scelto di condividere.

Cerca quindi nella finestra di condivisione un interruttore per condividere l'audio. Se il suono viene da una pagina web, prova a condividere una scheda del browser invece dell'intero schermo. Se non arriva alcun audio condiviso, lo strumento mostra un avviso che dice che la registrazione non lo includerà. Leggi quell'avviso prima di parlare per venti minuti.

Se il browser non può mixare due sorgenti, lo strumento registra solo il microfono e lo dice. Quando può, le mixa in un'unica traccia. Dopo non puoi riequilibrarle, quindi tieni il volume dell'altro suono abbastanza basso perché la tua voce resti chiara.

## Soluzione: non parte

| Sintomo | Causa probabile | Cosa provare |
| --- | --- | --- |
| Messaggio "annullata o bloccata" | Hai chiuso la finestra di condivisione, o il sistema la blocca | Premi di nuovo Avvia; controlla il permesso di sistema |
| Niente da scegliere sul Mac | Il browser non ha il permesso per lo schermo | Menu Apple, Impostazioni di Sistema, Privacy e sicurezza, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) (nome in inglese) |
| Pulsante di avvio disattivato | Al browser manca una funzione necessaria | Leggi l'avviso sopra i controlli; prova un altro browser aggiornato |
| Webcam in sovrimpressione rifiutata | Registrazione da canvas o fotocamera non disponibili | Togli la spunta e registra solo lo schermo |
| "Nessuna fotocamera o microfono trovato" | Dispositivo mancante | Collegalo o togli la spunta a quell'opzione |

La condivisione dello schermo deve partire da un clic e va concessa ogni volta. È così che è progettata l'interfaccia del browser, non è un guasto.

## Soluzione: il video scatta o è strano

Con la webcam in sovrimpressione, lo strumento disegna entrambe le immagini su un canvas circa 30 volte al secondo. Una scheda nascosta o ridotta a icona può perdere fotogrammi, quindi fai una breve prova con le tue finestre reali. Senza sovrimpressione non c'è il passaggio sul canvas. Con la sovrimpressione, l'immagine combinata è anche limitata a 1920 pixel sul lato più lungo.

Il file può essere WebM o MP4. Lo strumento prova i formati in un ordine fisso, WebM per primo, e tiene il primo che il browser dichiara supportato. Una [risposta di supporto non è una garanzia](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) che la registrazione riesca. Alcuni lettori non permettono di scorrere un file appena registrato. Se un editor lo rifiuta, convertirlo o [comprimere il video](@guide:compress-video) può aiutare; conserva l'originale.

## Controlla se il file ha una traccia audio

Il silenzio può significare due cose diverse. Il file può non avere affatto una traccia audio, oppure avere una traccia che non ha registrato nulla. Questo script con la libreria standard cerca i marcatori delle tracce nei file WebM e MP4. Usa gli [ID dei codec Matroska](https://www.matroska.org/technical/codec_specs.html) e i [codici handler MP4](https://mp4ra.org/registered-types/handlers) `vide` e `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Salvalo come `tracks.py` ed esegui `python3 tracks.py`. Quando abbiamo eseguito questo blocco, ha stampato:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Per il tuo file, sostituisci tutto dal commento dei campioni in giù con `print(report(open("recording.webm", "rb").read()))`. Legge l'intero file in memoria. È una ricerca rapida di marcatori, non un parser completo, quindi può mancare altri codec o trovare byte per caso. Per una risposta approfondita, [ffprobe con `-show_streams`](https://ffmpeg.org/ffprobe.html) elenca ogni flusso.

Nessuna traccia audio significa che la sorgente non è mai stata catturata: torna ai permessi e alle caselle. Una traccia muta indica il microfono sbagliato o silenziato.

## Prima della ripresa vera

Chiudi le notifiche e tutto ciò che è privato. Una registrazione dell'intero schermo cattura qualunque cosa compaia, quindi preferisci una sola finestra o scheda. Non mostrare password o chiavi. Avvisa le persone se la loro voce o il loro volto verranno registrati. La nostra [informativa sulla privacy](@page:privacy) riguarda questo sito, e la [checklist per l'uso sicuro dell'IA](@res:safety) aiuta se in seguito invii il file a un servizio di IA.

Dopo, potresti voler [uniformare il volume](@guide:audio-loudness), [ridurre il rumore di fondo](@guide:denoise-audio) o [trasformare la registrazione in testo](@guide:transcribe-audio). Per la pubblicazione, vedi [IA per YouTuber](@guide:ai-for-youtube-creators) e la [checklist del flusso di lavoro gratuito](@res:free-workflow).

## Approfondimento

**Perché il timer continua a scorrere.** Lo strumento fa funzionare il timer e il disegno della sovrimpressione da un worker in background, perché i timer della pagina sono rallentati nelle schede nascoste. Aiuta, ma non promette il pieno frame rate.

**Memoria.** Il registratore raccoglie dati ogni secondo e alla fine costruisce un unico file. Le riprese lunghe richiedono più memoria. Per le cose importanti registra a parti.

**Cosa viene ricordato.** Lo strumento salva sul dispositivo le tue caselle e le scelte nei menu. Non vi salva la registrazione.

## Domande frequenti

### La mia registrazione dello schermo viene caricata?

No. Resta nella memoria della pagina finché non la scarichi.

### Posso registrare solo la voce?

Sì. Imposta **Cosa registrare** su **Solo microfono**.

### Posso mettere in pausa?

Sì, se il registratore del browser lo supporta. Usa **Pausa** e poi **Riprendi**.

### Posso registrare lo schermo di un telefono con questa pagina?

Non su iPhone o iPad, e anche molti altri browser mobili non offrono la cattura dello schermo. Usa il registratore del telefono.
