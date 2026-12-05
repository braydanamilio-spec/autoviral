---
id: sharpen-photo
title: Come migliorare una foto sfocata con l'IA, e dove fallisce
seo_title: Foto sfocata: come migliorarla con l'IA (e i limiti)
description: Rendere nitida una foto sfocata: riconosci la sfocatura, scegli filtro o restauro IA e controlla i dettagli che il software può aver inventato.
order: 237
category: workflows
tags: nitidezza delle foto|upscaling IA|fotoritocco
tagkeys: photo-sharpening|ai-upscaling|image-editing
flow: Trova l'originale>Riconosci la sfocatura>Scegli un metodo>Confronta a grandezza piena>Etichetta il risultato
glance: Lieve morbidezza=prova un filtro|Risultato IA=una stima, non un recupero|Non farci mai affidamento per=volti, targhe, documenti
anchors: rendere nitida una foto sfocata|togliere la sfocatura con l'IA|limiti dell'upscaling IA delle foto|correggere una foto fuori fuoco
sources: Google Photos: editing features|https://www.google.com/photos/editing/;;Pillow: ImageFilter reference|https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html;;Real-ESRGAN repository|https://github.com/xinntao/Real-ESRGAN;;PULSE repository and note|https://github.com/adamian98/pulse;;Google: image generation and editing with Gemini|https://aistudio.google.com/docs/image-generation
related: free-ai-image-generators, spot-ai-images, ocr-text, ai-privacy-checklist
level: Principiante
value: Una dimostrazione eseguibile che due segnali diversi possono sfocarsi in valori identici, più una tabella dei sintomi per scegliere la correzione e controlli sui dettagli inventati.
format: troubleshooting
opening: myth
date: 2027-03-05
publish_at: 2027-03-05T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

I film fanno credere che si possa ingrandire una macchia e premere "migliora" finché appare la verità. Il software reale non può prometterlo. Per **rendere nitida una foto sfocata**, cerca prima un originale migliore, poi capisci che tipo di sfocatura hai e infine prova la correzione più delicata che funziona. Gli strumenti IA possono far sembrare una foto molto più definita, ma parte di quella definizione può essere un'ipotesi del modello.

Va bene per un'istantanea di vacanza che vuoi stampare. Non va bene quando qualcuno userà l'immagine per decidere chi è una persona, cosa dice un numero o cosa è successo.

## Prima di ogni strumento: trova un file migliore

Molte foto "sfocate" sono solo copie piccole o molto compresse.

- Cerca nel rullino originale o nella libreria cloud, non nella copia passata da un'app di chat.
- Chiedi a chi te l'ha mandata il file vero, non uno screenshot.
- Controlla gli scatti vicini. Una raffica o un secondo tentativo può essere nitido.
- Per una foto stampata, scansiona di nuovo la stampa con il vetro pulito invece di ingrandire una vecchia scansione.
- Lascia intatto l'originale e lavora su una copia.

Un fotogramma davvero più nitido batte qualsiasi ricostruzione, perché contiene informazioni effettivamente catturate.

## Dai un nome al problema

Ingrandisci a grandezza piena e guarda i bordi piccoli.

| Cosa vedi | Causa probabile | Cosa provare per primo |
| --- | --- | --- |
| Leggermente morbida ovunque | Lieve errore di fuoco o ridimensionamento | Un filtro di nitidezza, intensità bassa |
| Bordi doppi o strisciati in una direzione | Mosso della fotocamera o soggetto in movimento | Una funzione anti-sfocatura, con attese modeste |
| Soggetto morbido, sfondo nitido | Il fuoco è finito dietro il soggetto | Anti-sfocatura IA, poi controlla bene i volti |
| Blocchi quadrati e aloni | Forte compressione | Trova il file originale |
| Nitida ma minuscola | Bassa risoluzione | Un upscaler |
| Grana e puntini colorati | Rumore da poca luce | Riduci il rumore prima di aumentare la nitidezza |

L'upscaling e la nitidezza sono lavori diversi. L'upscaling aggiunge pixel. La nitidezza o l'anti-sfocatura cambiano l'aspetto dei bordi. Uno strumento può fare bene una cosa e male l'altra.

## Correzione 1: un normale filtro di nitidezza

Un filtro classico non inventa oggetti. Aumenta il contrasto intorno a bordi che ci sono già. Nella libreria Pillow di Python, il [riferimento di ImageFilter](https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html) elenca `UnsharpMask` con tre impostazioni: radius, percent (l'intensità) e threshold, la minima variazione di luminosità da rendere più nitida. I programmi di fotoritocco offrono controlli simili, con nomi variabili.

Parti basso. Cerca contorni chiari attorno ai bordi scuri, pelle ruvida e grana più forte. Significano che hai esagerato. Giudica a grandezza piena, poi di nuovo alla dimensione in cui le persone la vedranno davvero.

## Correzione 2: un pulsante anti-sfocatura in un'app di foto

Google descrive Photo Unblur nella sua [pagina sulle modifiche di Google Foto](https://www.google.com/photos/editing/) come un miglioramento delle foto fuori fuoco, nuove e vecchie, e nella sezione delle domande dice che è pensato per affrontare il mosso e il tremolio della fotocamera. I passaggi mostrati sono: apri la foto sfocata, tocca Edit, tocca Actions, seleziona Unblur (etichette in inglese). I menu cambiano e una funzione può non comparire su ogni dispositivo o account, quindi segui la pagina aggiornata se la tua è diversa.

Provala su una copia, poi confrontala affiancata all'originale.

## Correzione 3: un modello IA di restauro o upscaling

[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) è un progetto open source per restaurare e ingrandire immagini e video. Il suo repository dice che i modelli sono addestrati su dati sintetici e include modelli rivolti alle immagini anime. Offre uno script Python e un programma portatile, e nota che la versione portatile può differire leggermente e mostrare incoerenze a blocchi perché elabora l'immagine a riquadri.

Scegli un modello pensato per il tuo tipo di immagine. Un modello adatto ai disegni può appiattire la trama di una fotografia. Se esegui uno script, un [ambiente virtuale Python](@guide:python-venv) tiene i suoi pacchetti separati dal resto del tuo lavoro.

## Correzione 4: chiedere a un editor di immagini via chat

Alcuni assistenti possono modificare un'immagine caricata a partire da un'istruzione testuale. Google lo documenta per la [modifica di immagini con Gemini](https://aistudio.google.com/docs/image-generation), afferma che le immagini generate portano una filigrana SynthID e ricorda di avere i diritti su ciò che carichi. Questa strada ridisegna il contenuto, quindi chiedi in modo ristretto:

```text
Riduci la sfocatura in questa foto e lasciala per il resto invariata.
Non cambiare volti, espressioni, testi, loghi, colori o inquadratura.
Non aggiungere né rimuovere oggetti.
Se un dettaglio è illeggibile, lascialo morbido invece di indovinare.
```

L'istruzione riduce la probabilità di modifiche. Non garantisce nulla, quindi devi comunque confrontare. Per capire cosa sono questi editor, vedi i [generatori di immagini IA gratis](@guide:free-ai-image-generators).

## Perché il dettaglio perso non torna semplicemente indietro

La sfocatura mescola i valori vicini. Originali diversi possono dare esattamente lo stesso risultato sfocato, e allora nessun metodo può capire dal solo risultato da quale sei partito. Questo piccolo script lo mostra su una singola riga di valori di luminosità:

```python
def blur(row):
    """Average each group of three neighbouring pixels."""
    return [sum(row[i:i + 3]) // 3 for i in range(len(row) - 2)]

flat = [100] * 9              # plain grey
striped = [160, 40, 100] * 3  # strong fine detail

assert flat != striped
assert blur(flat) == blur(striped) == [100] * 7
print("original A:", flat)
print("original B:", striped)
print("both blur to:", blur(flat))
```

Una riga grigia uniforme e una fortemente a strisce diventano identiche. La sfocatura reale di una fotocamera è più complicata, e in parte si può invertire, soprattutto quando è lieve e ben compresa. Il punto resta: dove il dettaglio è sparito, uno strumento che ti mostra un dettaglio lo ha preso altrove, per esempio dai suoi dati di addestramento.

Il progetto [PULSE](https://github.com/adamian98/pulse) per l'upscaling dei volti lo dice chiaramente. La sua nota afferma che crea volti immaginari di persone che non esistono e che non aiuta a identificare o ricostruire l'immagine originale. La nota riguarda PULSE, non ogni prodotto. È comunque un buon avvertimento da tenere presente con qualsiasi miglioratore di volti.

## Controlla il risultato in cerca di dettagli inventati

Affianca le due versioni allo stesso ingrandimento e scorri questa lista.

- **Volti:** forma degli occhi, denti, nei, rughe. Chiedi a qualcuno che conosce la persona se le somiglia ancora.
- **Testo:** insegne, etichette, targhe. Una lettera nitida può essere la lettera sbagliata.
- **Motivi:** tessuti, capelli, foglie, mattoni. Attento a trame ripetute o cerose.
- **Mani e piccoli oggetti:** conta dita, bottoni e riquadri delle finestre.
- **Bordi:** cerca aloni e contorni che si sono spostati.

Se un dettaglio esiste solo nella versione elaborata, consideralo non confermato. Per leggere testo da una foto, lavora sull'originale e verifica a occhio, come descritto in [OCR gratis per foto e scansioni](@guide:ocr-text).

## Quando fermarsi

Fermati quando ogni nuovo passaggio aggiunge ruvidezza senza aggiungere nulla che tu possa verificare. Usare più strumenti in catena tende a sommare le loro ipotesi. A volte il risultato onesto è una stampa più piccola: una foto morbida mostrata in piccolo spesso rende meglio di una grande con un volto di plastica.

Non usare un'immagine migliorata dall'IA per identificare un sospetto, risolvere una disputa, leggere un'immagine medica o confermare un documento. Conserva l'originale e dallo alla persona qualificata a esaminarlo.

## Riservatezza e onestà

Molti strumenti caricano la tua immagine. Prima di inviare foto di famiglia, bambini, documenti d'identità o materiale di lavoro, leggi come il servizio gestisce i caricamenti. La [checklist di riservatezza per l'IA](@guide:ai-privacy-checklist) aiuta, e l'[informativa sulla privacy](@page:privacy) di questo sito copre le nostre pagine. Al momento non offriamo uno strumento per rendere nitide le foto. Il nostro [compressore di immagini](/it/apps/image-compressor/) serve a ridimensionare e ridurre i file. Non ripristina i dettagli.

Quando condividi un'immagine migliorata dove la precisione conta, di' che è stata elaborata con l'IA e conserva l'originale. L'altro lato del problema è spiegato in [come capire se un'immagine è generata dall'IA](@guide:spot-ai-images).

## Approfondimento

**Ordine delle operazioni.** Un ordine sensato è: ritaglia, riduci il rumore, togli la sfocatura o ingrandisci, poi applica una leggera nitidezza per la dimensione finale. Rendere nitido prima il rumore lo fa sembrare un dettaglio.

**Salva senza nuovi danni.** Tieni una copia di lavoro senza perdita ed esporta quella compressa solo alla fine.

**Mosso o fuoco.** Il mosso ha una direzione. Il fuoco mancato si diffonde in modo più uniforme. Uno strumento fatto per l'uno può fare poco per l'altro.

**Confronta in modo equo.** Un risultato ingrandito accanto a un originale piccolo sembra sempre impressionante. Guardali entrambi alla stessa dimensione.

**Annota cosa hai fatto.** Scrivi strumento, modello e impostazioni accanto al file esportato, così tu o altri potrete ripetere o mettere in discussione il risultato.

## Domande frequenti

### L'IA può rendere perfettamente nitida una foto sfocata?

Non in modo affidabile. Spesso può migliorare l'aspetto di una foto leggermente morbida. Dove l'informazione manca, stima, e la stima può essere sbagliata pur sembrando convincente.

### Posso rendere nitida una foto sfocata senza IA?

Sì, se la morbidezza è lieve. Una maschera di contrasto alza il contrasto dei bordi senza modelli generativi. Non può ripristinare un dettaglio mai registrato.

### Un upscaler è la stessa cosa di uno strumento anti-sfocatura?

No. Un upscaler aumenta le dimensioni in pixel. L'anti-sfocatura cerca di correggere morbidezza o strisciate. Alcuni prodotti combinano le due cose.

### Posso usare una foto migliorata per identificare qualcuno?

Non farci affidamento. Il miglioramento può cambiare i tratti del volto. Usa il file originale e rivolgiti a un esaminatore qualificato.
