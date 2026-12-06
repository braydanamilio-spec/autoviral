---
id: vertical-video
title: Trasformare un video orizzontale in verticale 9:16 gratis
seo_title: Video da orizzontale a verticale 9:16, gratis
description: Trasforma un video 16:9 in 9:16 per Shorts, Reels o TikTok gratis: ritaglio, sfondo sfocato o bande, con il browser o con FFmpeg.
order: 213
category: workflows
tags: video verticale|Shorts|video
tagkeys: vertical-video|shorts|video
flow: Scegli l'inquadratura>Taglia il clip>Riadatta>Aggiungi sottotitoli>Guardalo sul telefono
glance: Costo=gratis|Uscita comune=1080 x 1920|Compromesso=il ritaglio tiene circa un terzo della larghezza
anchors: video orizzontale in verticale|da 16:9 a 9:16|creare Shorts da video lungo|ffmpeg crop 9:16
sources: Guida di YouTube: Shorts di tre minuti|https://support.google.com/youtube/answer/15424877;;Guida di YouTube: iniziare con gli Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: specifiche degli annunci in-feed ad asta|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (specifiche dei Reels)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;Filtri FFmpeg: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Principiante
value: Una tabella decisionale tra ritaglio, sfocatura o impaginazione, comandi FFmpeg testati e uno script con la sola libreria standard che calcola la finestra di ritaglio e quanta immagine perdi.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Hai un bel video panoramico e lo vuoi sul telefono, in verticale. Modi gratuiti per farlo: **ritagliare** una finestra 9:16 se il soggetto resta in una zona, oppure **adattare** l'immagine intera sopra uno sfondo sfocato se i bordi contano. [Ritaglia clip verticali](/it/apps/vertical-clipper/) fa entrambe le cose nel browser senza caricare il file; FFmpeg le fa dalla riga di comando. Una dimensione di uscita comune è 1080 x 1920.

## Scegli prima l'inquadratura

Passare alla forma del telefono non è un semplice ridimensionamento. Tenere tutta l'altezza di un fotogramma 16:9 e tagliarlo a 9:16 conserva solo circa il 31,6% della larghezza. Decidi cosa puoi permetterti di perdere.

| Il tuo materiale | Usa | Perché |
| --- | --- | --- |
| Una persona, abbastanza ferma | Ritaglio | Il viso riempie lo schermo |
| Chi parla si sposta tra due punti | Ritaglio, diviso in più clip | Ogni clip ha la sua posizione |
| Registrazione dello schermo, diapositive, grafico | Adattamento con sfondo sfocato | Ritagliare toglierebbe parole |
| Due persone molto distanti | Adattamento, o clip separati per ciascuna | Una finestra stretta non le contiene entrambe |
| Testo piccolo che va letto | Registra di nuovo o ricostruisci in verticale | Il testo rimpicciolito può essere illeggibile sul telefono |

Un percorso rapido per decidere:

1. Metti in pausa in vari momenti. Disegna (o immagina) una finestra stretta larga un terzo.
2. Tutto ciò che conta resta dentro un'unica posizione della finestra? Ritaglia.
3. Ci sta solo se la finestra salta in certi momenti? Dividi il video in quei punti.
4. Altrimenti adatta l'immagine intera e usa lo spazio vuoto per un titolo o i sottotitoli.

## Cosa dicono le piattaforme

Verificato il 2026-12-05, e le pagine delle piattaforme cambiano:

- **YouTube:** la sua [pagina di aiuto sugli Shorts](https://support.google.com/youtube/answer/15424877) dice che i video caricati dopo le date indicate con proporzioni **quadrate o verticali**, fino a **tre minuti**, sono classificati come Shorts. Un'altra [pagina di aiuto](https://support.google.com/youtube/answer/10059070) indica 1080p come risoluzione massima degli Shorts.
- **Annunci TikTok:** le [specifiche degli annunci in-feed ad asta](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) consigliano il verticale 9:16, almeno 540 x 960 per gli annunci non Spark. È una specifica pubblicitaria, non una regola per i post normali.
- **Reels di Instagram tramite API:** il [riferimento per la pubblicazione](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) consiglia 9:16 per evitare ritagli o spazi vuoti, con 23-60 FPS. Il caricamento nell'app può seguire altri limiti.

Non pubblichiamo valori in pixel per le "zone sicure". Pulsanti e didascalie coprono parti dello schermo in modo diverso a seconda di app e formato, quindi controlla l'anteprima su un telefono vero.

## Opzione 1: nel browser con Ritaglia clip verticali

1. Apri [Ritaglia clip verticali](/it/apps/vertical-clipper/) e scegli un file video dal tuo dispositivo. I link a YouTube o a post social non sono accettati.
2. Imposta **Inizio** e **Fine** del clip. Parte con i primi 30 secondi; puoi avere fino a 20 clip.
3. In **Inquadratura** scegli **Ritaglia per riempire** e sposta posizione orizzontale, posizione verticale e zoom (fino a 4 volte), oppure scegli **Immagine intera su sfondo sfocato**.
4. Se vuoi, allega un file SRT o WebVTT. I tempi si contano dall'inizio del clip, quindi usa lo scostamento se il file è sincronizzato sul video completo.
5. Scegli la dimensione di uscita, 720 x 1280 (predefinita) o 1080 x 1920, e premi **Esporta questo clip** o **Esporta tutti**.
6. Scarica e guarda ogni file.

Da sapere prima di iniziare:

- l'esportazione è in **tempo reale**: un clip di un minuto richiede circa un minuto e la scheda deve restare visibile;
- la posizione del ritaglio è fissa per ogni clip; non segue i volti;
- il video viene ricodificato, quindi si perde un po' di qualità;
- il risultato è MP4 o WebM a seconda del browser; controlla che la destinazione lo accetti;
- il riquadro tratteggiato dell'area sicura è una guida approssimativa dello strumento, non una specifica di piattaforma, e non viene esportato.

## Opzione 2: con FFmpeg

Questi tre comandi sono stati eseguiti con FFmpeg 8.1.2 su un video di prova sintetico 1920 x 1080, e ognuno ha prodotto un file 1080 x 1920. La [documentazione dei filtri](https://ffmpeg.org/ffmpeg-filters.html) spiega ogni filtro usato.

**Ritaglio centrale:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Immagine intera con bande nere:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Immagine intera sopra una copia sfocata:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

L'immagine va ricodificata; `-c:a copy` mantiene il [flusso audio com'è](https://ffmpeg.org/ffmpeg.html). Se il tuo formato audio non può stare in MP4, sostituiscilo con `-c:a aac`. Aggiungi `-ss 60 -t 30` prima del nome di uscita per esportare 30 secondi a partire dal primo minuto.

## Calcolare il ritaglio per un soggetto fuori centro

Se chi parla sta a sinistra del centro, indica la sua posizione con un numero da 0 (bordo sinistro) a 1 (bordo destro). Questo script con la sola libreria standard calcola la finestra e stampa il comando. Per funzionare non serve FFmpeg e non apre alcun video.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Salvalo come `vertical.py` ed esegui `python3 vertical.py`. La nostra esecuzione ha stampato:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Leggi i numeri come un avviso sulla qualità. Un ritaglio da 720p viene ingrandito 2,67 volte, da 1080p 1,78 volte, mentre il 4K viene ridotto. Ingrandire non aggiunge dettagli. Con l'adattamento, l'immagine intera occupa solo il 31,6% del riquadro verticale, quindi il suo testo diventa piccolo.

## Insidie da controllare

- I **sottotitoli impressi** nella sorgente possono essere tagliati dal ritaglio. Parti da un master pulito e aggiungi i sottotitoli dopo aver riadattato. Vedi [come creare sottotitoli SRT](@guide:srt-subtitles).
- **Loghi e sottopancia** ai bordi spariscono o vengono dimezzati.
- Il **movimento rapido** può uscire dal riquadro. Guarda tutto il clip, non solo la miniatura.
- L'**audio** non migliora con il riadattamento. Controllalo con la [nostra guida al volume](@guide:audio-loudness).
- **Diritti.** Riutilizza solo filmati e musica che possiedi o che sei autorizzato a usare.

Un buon clip ha anche bisogno di un inizio che abbia senso da solo. Per pianificare, leggi [IA per YouTuber](@guide:ai-for-youtube-creators), gli [strumenti video IA gratuiti](@guide:free-ai-video-tools) e la [checklist del flusso di lavoro IA gratuito](@res:free-workflow). Prima di pubblicare qualcosa con voci o immagini sintetiche, guarda come gestiamo la [dichiarazione dei contenuti IA](@page:ai).

## Approfondimento

**Perché numeri pari.** Lo script arrotonda dimensioni e scostamenti per difetto a valori pari, una scelta sicura per il comune formato pixel 4:2:0. La finestra risulta così di 606 pixel invece degli esatti 607,5, con un allungamento lievissimo quando viene scalata a 1080 x 1920.

**Rapporto d'aspetto dei pixel.** `setsar=1` segna i pixel come quadrati, così i player non deformano il risultato. Nella nostra prova di ritaglio l'analisi ha riportato un rapporto di visualizzazione 9:16.

**Come registra lo strumento nel browser.** Riproduce il tuo file, disegna ogni fotogramma su un canvas e registra quel canvas con l'audio tramite MediaRecorder, con valori richiesti di 8 Mbps per 1080p e 5 Mbps per 720p. La codifica effettiva la decide il browser.

**Soggetti in movimento.** Nessuno dei due metodi qui insegue un volto. Dividere in clip è il sostituto manuale. Per un movimento continuo usa un editor video con i fotogrammi chiave.

**Limiti del nostro test.** Abbiamo controllato le dimensioni di uscita su filmati sintetici. Non abbiamo confrontato la qualità d'immagine, né provato file di telefono ruotati o sorgenti HDR, né caricato i risultati su alcuna piattaforma.

## Domande frequenti

### Il formato quadrato 1:1 basta per gli Shorts?

La pagina di YouTube conta i video quadrati o verticali fino a tre minuti. Il quadrato però non riempie lo schermo alto di un telefono.

### Meglio esportare a 720 x 1280 o 1080 x 1920?

Usa 1080 x 1920 quando la sorgente ha abbastanza dettaglio e il dispositivo riesce a registrarlo in modo fluido; altrimenti prova 720 x 1280.

### Il mio video viene caricato da Ritaglia clip verticali?

No. Viene letto, riprodotto e registrato dentro la scheda del browser.

### Posso invece ruotare il video di 90 gradi?

Così gli spettatori vedono tutto di lato. Ruota solo se il filmato è stato girato in verticale e salvato di traverso.

### Posso avere i sottotitoli senza digitarli?

[Studio sottotitoli](/it/apps/subtitle-studio/) può creare nel browser una bozza a partire dal parlato. Leggila prima di imprimerla.
