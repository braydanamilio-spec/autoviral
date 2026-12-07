---
id: compress-video
title: Come comprimere un video senza perdita visibile di qualità, gratis
seo_title: Comprimere un video senza perdita visibile
description: Riduci un video gratis con FFmpeg: scegli la qualità, prova un breve campione, confronta a occhio e con SSIM e conserva il file originale.
order: 216
category: workflows
tags: compressione video|FFmpeg|video
tagkeys: compression|ffmpeg|video
flow: Conserva l'originale>Prova un campione>Scegli la qualità>Codifica>Confronta>Condividi
glance: Costo=gratis|Strumento=FFmpeg con libx264|Regola=giudica con i tuoi occhi
anchors: comprimere video senza perdere qualità|ridurre dimensione file video gratis|ffmpeg crf|rendere un video più leggero
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Codec FFmpeg: opzioni libx264|https://ffmpeg.org/ffmpeg-codecs.html;;Formati FFmpeg: faststart per mov/mp4|https://ffmpeg.org/ffmpeg-formats.html;;Filtri FFmpeg: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;Guida di YouTube: codifica consigliata per i caricamenti|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Principiante
value: Un test riproducibile che mostra come la grana cambia dimensione e SSIM a parità di CRF, più uno script con la sola libreria standard per rispettare un limite di dimensione.
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Questa è la risposta breve: conserva l'originale, ricodifica le immagini con un'impostazione a qualità costante (CRF), copia l'audio e poi guarda il risultato. Un numero CRF più alto dà un file più piccolo e una qualità inferiore. Nessuna ricodifica con perdita è matematicamente senza perdite, quindi l'obiettivo onesto è una perdita che non riesci a vedere alle dimensioni a cui guarderai davvero il video. Il valore 20 qui è il nostro punto di partenza per una prova, non una risposta universale.

## Prima di comprimere: serve davvero?

La compressione è sempre uno scambio. Controlla prima questi punti:

- **Taglia ciò che non ti serve.** Eliminare un lungo avvio silenzioso risparmia spazio senza toccare il resto.
- **Controlla la risoluzione.** [Controlla un video prima di pubblicarlo](/it/apps/video-checker/) mostra risoluzione e durata nel browser, senza caricare il file.
- **Chiediti cosa accetta la destinazione.** Una piattaforma potrebbe ricodificare comunque il tuo caricamento, quindi inviarle un file molto piccolo può significare due giri di perdita.
- **Devi solo cambiare contenitore?** Usa lo stream copy. La [documentazione di FFmpeg](https://ffmpeg.org/ffmpeg.html) dice che copia i pacchetti senza decodificarli né codificarli, quindi non c'è perdita di qualità e nemmeno, o quasi, risparmio di spazio.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Il comando fallisce se il contenitore di destinazione non può ospitare il codec del tuo file. Tra i nostri strumenti nel browser non c'è un compressore video: [Comprimi e converti immagini](/it/apps/image-compressor/) è solo per le immagini. Per il video, questa guida usa FFmpeg su un computer.

## Tre modi per rendere più piccolo un file

| Approccio | Controlli | Va bene quando | Punto debole |
| --- | --- | --- | --- |
| Qualità costante (CRF) | Il livello di qualità | Vuoi che abbia un bell'aspetto | La dimensione finale non si conosce prima |
| Bitrate obiettivo | La dimensione approssimativa | C'è un limite rigido di caricamento | Le scene difficili possono peggiorare |
| Risoluzione inferiore | Il numero di pixel | Il pubblico usa schermi piccoli | Soffrono i dettagli fini e il testo piccolo |

La [documentazione dei codec di FFmpeg](https://ffmpeg.org/ffmpeg-codecs.html) descrive `crf` come l'impostazione della qualità nella modalità a qualità costante, e `preset` e `tune` come impostazioni del preset di codifica e della messa a punto. Un preset più lento impiega più tempo di calcolo per comprimere. Non dare per scontato quanto faccia risparmiare sul tuo materiale: prova due preset sullo stesso campione.

## Il comando, opzione per opzione

- `-c:v libx264` codifica in H.264, una scelta ampiamente supportata. La [pagina di YouTube sul caricamento](https://support.google.com/youtube/answer/1722171) consiglia H.264 in MP4 con crominanza 4:2:0 e lo stesso frame rate della registrazione.
- `-crf 20` è la manopola della qualità.
- `-preset slow` scambia tempo con efficienza.
- `-pix_fmt yuv420p` produce video 4:2:0.
- `-c:a copy` lascia l'audio esattamente com'era. Se MP4 non può contenere il tuo codec audio, usa `-c:a aac -b:a 192k`.
- `-movflags +faststart` sposta l'indice all'inizio del file dopo la codifica, come descrive la [documentazione dei formati](https://ffmpeg.org/ffmpeg-formats.html). Lo richiede anche la pagina di YouTube.

Non aggiungere `-r` per cambiare il frame rate, a meno che tu non lo voglia davvero.

## Prova prima su un campione breve

Codificare un video lungo per poi scoprire che si vede male fa perdere tempo. Ritaglia un pezzo di 20 secondi con il materiale più difficile: movimento rapido, zone scure, grana, fogliame, coriandoli o testo piccolo.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Ripeti con alcuni numeri, per esempio 18, 23 e 28. Poi guarda a schermo intero, a velocità normale, sullo schermo che usa il tuo pubblico. Metti in pausa sullo stesso fotogramma in ciascuna versione. Scegli il numero più alto il cui risultato non riesci a distinguere dall'originale.

## Che cosa è successo quando l'abbiamo eseguito

Abbiamo creato con FFmpeg 8.1.2 due video sintetici in 720p da 4 secondi: un segnale di prova pulito e lo stesso segnale con grana casuale aggiunta. Salva questo come `c.sh` in una cartella vuota ed esegui `bash c.sh`. Sovrascrive `clean.mp4`, `grainy.mp4` e `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

La nostra esecuzione ha stampato:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Le dimensioni sono in byte. SSIM confronta l'output con la sua sorgente; 1 significa identico secondo quella misura. I tuoi numeri possono differire con un'altra build o un altro computer.

Ne ricaviamo tre cose. Primo, lo stesso CRF ha dato dimensioni molto diverse: a 18 il file con grana era circa dieci volte quello pulito. Secondo, il file con grana si è ridotto nettamente tra 18 e 23, e il suo SSIM è sceso molto nello stesso passaggio: gran parte di ciò che è stato buttato via era grana. Terzo, si tratta di filmati artificiali con rumore artificiale. Mostrano un comportamento, non i numeri che otterrai.

SSIM è un numero per fare una prima scrematura, non un verdetto. Non sa cosa interessa ai tuoi spettatori. FFmpeg ha anche un [filtro libvmaf](https://ffmpeg.org/ffmpeg-filters.html) per la misura VMAF, se la tua build lo include; qui non l'abbiamo usato.

## Quando c'è un limite di dimensione rigido

Se un modulo o una chat rifiuta tutto ciò che supera una certa dimensione, calcola a ritroso: dimensione divisa per durata dà il bitrate totale. Sottrai l'audio e quello che resta è per il video. Questo script usa solo la libreria standard.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Esegui `python3 budget.py`. Il nostro output:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

I 100 MB sono solo un esempio; usa il limite reale e controlla se conta un megabyte come 1.000.000 o 1.048.576 byte. Lo script tiene un margine del 3% per l'overhead del contenitore, che è una nostra ipotesi. Man mano che i bit per pixel calano, aspettati danni visibili e valuta una risoluzione più bassa.

Poi codifica in due passate, sostituendo 2458 con il tuo valore (sintassi per macOS e Linux; su Windows scrivi `NUL` al posto di `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Controlla dopo la dimensione effettiva; il codificatore punta a una media e non la garantisce.

Per ridurre anche la risoluzione, aggiungi `-vf "scale=-2:720"` a entrambe le passate. Il `-2` mantiene le proporzioni con una larghezza pari.

## Errori comuni

- Ricomprimere più e più volte un'esportazione già compressa. Torna all'originale.
- Sovrascrivere il file sorgente.
- Lanciare questi comandi su filmati HDR senza controllare. Scrivono video a 8 bit e non fanno il tone mapping da HDR a SDR, quindi i colori possono risultare sbagliati. Prova prima un campione.
- Giudicare su un'anteprima grande quanto un telefono quando il pubblico usa un televisore.
- Alzare il bitrate di una sorgente scadente aspettandosi che i dettagli tornino.
- Comprimere prima di montare. Prima monta, comprimi per ultimo.

Se il problema è l'audio, comprimere non lo risolve. Vedi [rimuovere il rumore di fondo](@guide:denoise-audio) e [normalizzare il volume](@guide:audio-loudness). Per l'inquadratura vedi [da video orizzontale a verticale](@guide:vertical-video), e per i sottotitoli [creare sottotitoli SRT](@guide:srt-subtitles). La nostra guida agli [strumenti video IA gratuiti](@guide:free-ai-video-tools), [IA per YouTuber](@guide:ai-for-youtube-creators) e la [checklist del flusso di lavoro gratuito](@res:free-workflow) coprono il resto del processo.

## Approfondimento

**Perché la grana costa cara.** Un codificatore video risparmia spazio riutilizzando ciò che è simile tra i fotogrammi e al loro interno. La grana casuale è diversa in ogni fotogramma, quindi c'è poco da riutilizzare. Togliere il rumore prima di codificare dà file più piccoli ma cambia l'immagine, ed è una scelta creativa.

**Confrontare in modo equo.** Esegui SSIM solo su file con la stessa risoluzione e i fotogrammi allineati. Se hai ridotto la scala dell'output, riportala su prima del confronto e dillo.

**Codec più recenti.** Il tuo FFmpeg potrebbe includere codificatori H.265 o AV1. I loro numeri CRF non sono intercambiabili con quelli di H.264, e dovresti verificare la riproduzione sui dispositivi di destinazione. Qui non li abbiamo provati.

**Limiti del test.** Quattro secondi, contenuto sintetico, un preset e un computer. Non abbiamo fatto un test visivo formale.

## Domande frequenti

### Si può comprimere un video senza alcuna perdita?

Raramente con un risparmio utile. Lo stream copy non perde nulla ma cambia a malapena la dimensione. La ricodifica con perdita risparmia spazio e perde qualcosa.

### Quale CRF dovrei usare?

Il numero più alto che sul tuo campione ti sembra ancora uguale. I filmati sono troppo diversi per una sola risposta.

### Perché il mio file è diventato più grande?

Probabilmente la sorgente era già più compressa di quanto chieda la tua impostazione. Tieni la sorgente o prova un CRF più alto.

### `-c:a copy` influisce sulla qualità?

No. I pacchetti audio passano invariati.

### Va bene un compressore online gratuito?

Può darsi, ma carichi il tuo file presso qualcun altro. Leggi prima le sue condizioni sulla privacy. FFmpeg lavora sul tuo computer.
