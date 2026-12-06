---
id: ocr-text
title: OCR gratis: estrai testo da foto o PDF scansionati
seo_title: OCR gratis: copiare testo da foto e PDF scansionati
description: Modi gratuiti per trasformare foto o PDF scansionati in testo: telefono, Windows, Google Docs, Tesseract, OCRmyPDF e un controllo in Python.
order: 214
category: workflows
tags: OCR|PDF|Strumenti gratuiti
tagkeys: ocr|pdf|free-tools
flow: Ottieni un'immagine pulita>Scegli uno strumento>Estrai il testo>Controlla numeri e nomi>Salva con l'originale
glance: Una foto=strumenti di testo di telefono o Windows|PDF scansionato=OCRmyPDF|Controlla sempre=numeri, nomi, tabelle
anchors: OCR gratis|copiare testo da immagine|rendere ricercabile un PDF scansionato|controllare errori OCR
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Principiante
value: Una tabella decisionale per le vie OCR gratuite e un controllo Python eseguibile che trova cifre errate con il tasso di errore sui caratteri, le parole miste e i totali ricalcolati.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Ti servono le parole di una foto o di una scansione senza riscriverle? Usa quello che hai già. Per una singola foto, usa lo strumento di testo del telefono o del computer. Per un'immagine o un piccolo PDF che puoi caricare, aprilo con Google Docs da Google Drive. Per un PDF scansionato che vuoi tenere privato e rendere ricercabile, esegui **OCRmyPDF** sul tuo computer. Poi controlla ogni numero e nome con l'originale, perché l'OCR commette errori silenziosi.

OCR significa riconoscimento ottico dei caratteri: un software guarda un'immagine di lettere e indovina quali caratteri sono. La parola "indovina" conta. Una scansione che a te sembra perfetta può comunque trasformare un 7 in un 1.

## Scegli la via con una tabella

| Il tuo materiale | Via gratuita | Resta sul dispositivo? | A cosa fare attenzione |
| --- | --- | --- | --- |
| Una foto salvata su iPhone | Live Text | Controlla le condizioni sulla privacy di Apple | Non disponibile in ogni lingua o regione |
| Qualcosa su uno schermo Windows 11 | Strumento di cattura, Text actions | Sì, secondo Microsoft | Copia e incolla, poi controlla |
| Un'immagine nei tuoi appunti | OneNote, Copy Text from Picture | Dipende dalla sincronizzazione | Il riconoscimento può richiedere tempo |
| Un'immagine o un piccolo PDF | Google Drive, apri con Google Docs | No, viene caricato | Tabelle e colonne spesso perse |
| PDF scansionato, molte pagine | OCRmyPDF | Sì | Installazione e un terminale |
| Singole immagini in uno script | Tesseract | Sì | La qualità dell'immagine conta molto |

Prima di caricare ovunque documenti d'identità, cartelle cliniche o contratti, leggi la [checklist sulle impostazioni di privacy](@guide:ai-privacy-checklist). Se il documento non è tuo da condividere, tienilo in locale.

## Via 1: lo strumento che hai già

**iPhone.** La [guida di Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) lo descrive così: assicurati che Live Text sia attivo nelle impostazioni "Language & Region" (etichetta inglese), apri la foto, tocca il pulsante di rilevamento del testo, seleziona il testo e copialo. Incollalo in una nota. Live Text non è offerto per ogni lingua e regione, quindi controlla che la tua sia coperta.

**Windows 11.** La [pagina di Microsoft sullo Strumento di cattura](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) dice di fare una cattura, scegliere **Text actions**, poi copiare tutto il testo o una parte. Microsoft dichiara che questo riconoscimento avviene localmente sul dispositivo.

**OneNote.** Inserisci l'immagine, fai clic destro e scegli **Copy Text from Picture**. Per una stampa di più pagine, OneNote può copiare una pagina o tutte. [Microsoft fa notare](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) che il comando potrebbe non comparire subito mentre l'immagine è ancora in elaborazione.

## Via 2: da Google Drive a Google Docs

Da computer, carica il file su Drive, fai clic destro, scegli **Open with**, poi **Google Docs**. Ottieni un nuovo documento con il testo riconosciuto.

La [pagina di aiuto di Google](https://support.google.com/drive/answer/176692?hl=en) pone condizioni che conviene conoscere prima di dare la colpa allo strumento:

- Il file dovrebbe essere di 2 MB o meno.
- Il testo dovrebbe essere alto almeno 10 pixel.
- La pagina deve essere nel verso giusto, quindi ruotala prima.
- Funzionano meglio immagini nitide con luce uniforme e contrasto chiaro, così come i font comuni.
- Grassetto, corsivo e interruzioni di riga probabilmente vengono mantenuti. Elenchi, tabelle, colonne e note a piè di pagina probabilmente no.

Se il PDF è più grande, dividilo oppure usa la via locale qui sotto.

## Via 3: locale e privata, per i PDF scansionati

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) è open source. Usa il motore Tesseract e aggiunge un livello di testo a un PDF scansionato, così puoi cercare e copiare mentre la pagina continua ad apparire come la scansione. Dopo averlo installato (segui la documentazione per il tuo sistema), il comando di base è:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

Opzioni utili dal [cookbook](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l eng+fra` per lingue miste; ogni pacchetto linguistico deve essere installato. Senza `-l` si presume l'inglese.
- `--deskew` raddrizza le pagine leggermente inclinate.
- `--rotate-pages` corregge le pagine di traverso o capovolte.
- `--sidecar output.txt` scrive anche il testo riconosciuto in un file di testo semplice.

Se il PDF contiene già testo, per impostazione predefinita il programma si ferma con un errore. È un indizio che forse l'OCR non ti serve affatto: prova prima a selezionare il testo nel lettore PDF.

Per una singola immagine, la [riga di comando di Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) stampa il testo a schermo con `-` come nome di uscita:

```bash
tesseract page.png - -l eng
```

Il suo [elenco delle lingue](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) assegna un codice a ogni lingua, come `vie` per il vietnamita. Aggiungendo `tsv` alla fine del comando ottieni una tabella con una colonna `conf`, un valore di confidenza per ogni parola riconosciuta. I valori bassi indicano dove guardare per primo. Un valore alto non prova la correttezza.

## Quando il risultato è spazzatura

Sistema l'immagine prima di cambiare strumento. La [guida alla qualità di Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) elenca le cause più comuni:

| Sintomo | Causa probabile | Cosa provare |
| --- | --- | --- |
| Molte lettere sbagliate ovunque | Bassa risoluzione | Scansiona di nuovo a 300 DPI o più |
| Righe fuse o mescolate | Pagina inclinata | Raddrizza o rifai la foto di fronte |
| Simboli strani ai bordi | Bordi scuri dello scanner | Ritagliali |
| Risultato vuoto o scarso con ritaglio stretto | Nessun margine, o uno enorme | Lascia un piccolo bordo |
| Puntini letti come punteggiatura | Rumore | Luce migliore, scansione più pulita |
| Valori di tabella confusi | Impaginazione non compresa | Ritaglia le colonne o riscrivi la tabella |

Con il telefono, tienilo parallelo alla pagina, illumina di lato per evitare riflessi e riempi l'inquadratura con la pagina.

La scrittura a mano è un problema a parte. La documentazione di OCRmyPDF dice che non può riconoscerla. Avverte anche che l'ordine di lettura su più colonne può risultare errato e che può restituire testo senza senso.

## Controlla gli errori, non limitarti a scorrere

Una lettura veloce manca proprio gli errori che costano denaro. Usa tre controlli economici:

1. **Misura** su un campione: scrivi a mano qualche riga e confronta.
2. **Segnala le parole sospette** che mescolano lettere e cifre, come `B1ue`.
3. **Ricalcola** tutto ciò che ha un'aritmetica: importi delle righe e totali.

Salva questo come `check_ocr.py` ed esegui `python3 check_ocr.py`. Usa solo la libreria standard. Lo scontrino è **inventato a mano** per illustrare il metodo; nessun motore OCR lo ha prodotto.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Stampa:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Tre caratteri sbagliati danno un tasso di errore di appena 3,4 per cento, che sembra buono. Eppure il totale è sbagliato. Il terzo errore, 57000 letto come 51000, non mescola lettere e cifre, quindi lo coglie solo il controllo aritmetico. Per questo un solo punteggio non basta.

Adatta i pattern di `check_sums` al tuo formato e sostituisci `TRUTH` e `OCR` con il tuo testo. Aggiorna o rimuovi le righe `assert`, che fissano i risultati dell'esempio.

## Ripulire con un assistente IA

Un assistente in chat può sistemare le righe spezzate o trasformarle in una tabella. Può anche "correggere" in silenzio un numero o inventare una parola mancante, una forma di [allucinazione](@guide:hallucination). Chiedigli di lasciare invariato ogni carattere salvo tua approvazione, di segnare le parti illeggibili come `[?]`, poi confronta la sua risposta con il testo OCR, non solo con la tua memoria.

Per documenti lunghi, vedi [come riassumere PDF con l'IA](@guide:ai-summarize-documents), ed esegui prima l'OCR. Per spostare tabelle in un foglio di calcolo, leggi [IA per Excel](@guide:ai-for-excel). Tieni a portata di mano la [checklist di verifica dei fatti](@res:hallucination) per le cifre che citerai.

## Per approfondire

**Tasso di errore su caratteri e parole.** Lo script calcola la distanza di edit (inserimenti, cancellazioni, sostituzioni) divisa per la lunghezza del testo di riferimento. Il tasso di errore sulle parole fa lo stesso con le parole ed è più severo, perché una sola lettera sbagliata rovina l'intera parola. Entrambi richiedono un riferimento affidabile scritto da una persona.

**Unicode conta nelle lingue con accenti.** La stessa lettera accentata può essere memorizzata come un solo code point o come lettera più segno. Lo script normalizza prima entrambi i testi in un'unica forma, così testi dall'aspetto identico non contano come errore.

**Campiona dove fa male.** In un archivio grande, controlla pagine dalle scansioni peggiori, non solo la prima. In tutto ciò che è legale, medico o finanziario, controlla ogni cifra, qualunque cosa dica il tasso di errore.

**Conserva l'originale.** L'output OCR è una copia di comodo. La scansione resta la prova, quindi salva entrambe con nomi coerenti.

## Dove non funziona

Font stilizzati, timbri sopra il testo, carta termica sbiadita, scrittura a mano e impaginazioni fitte a più colonne spesso sconfiggono gli strumenti gratuiti. In questi casi riscrivere a mano può essere più veloce che correggere. Il controllo aritmetico aiuta solo dove i numeri devono concordare; non può verificare un numero di conto sbagliato o un nome letto male.

## Punti chiave

- Per una singola immagine usa lo strumento integrato del telefono o di Windows.
- Usa OCRmyPDF quando un PDF scansionato deve restare sul tuo computer.
- Migliora l'immagine prima di cambiare strumento.
- Verifica numeri e nomi e ricalcola i totali.
- Conserva la scansione originale accanto al testo.

## Domande frequenti

### L'OCR gratuito va bene per le fatture?

Spesso per una prima bozza, mai senza controllo. Ricalcola i totali e confronta gli identificativi un carattere alla volta.

### Come capisco se un PDF è scansionato?

Prova a selezionare una frase nel lettore. Se puoi selezionare solo l'intera pagina come immagine, è probabilmente una scansione.

### L'OCR può mantenere l'impaginazione delle tabelle?

Non contarci. Google dice che tabelle e colonne probabilmente non vengono rilevate, e la guida di Tesseract dice che le tabelle sono difficili senza lavoro aggiuntivo sul layout.

### È sicuro caricare un documento per l'OCR?

Dipende dal documento e dal servizio. Per materiale sensibile, preferisci uno strumento locale e leggi le condizioni sui dati del servizio.

Prossimo passo: [usare l'IA per riassumere il testo estratto](@guide:ai-summarize-documents).
