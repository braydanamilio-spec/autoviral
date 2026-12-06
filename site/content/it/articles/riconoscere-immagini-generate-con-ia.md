---
id: spot-ai-images
title: Come capire se un'immagine è generata dall'IA (e i limiti)
seo_title: Riconoscere un'immagine generata dall'IA
description: Un'immagine è generata dall'IA? Controlla fonte, Content Credentials, etichette IPTC, filigrane, indizi visivi e cosa un esito negativo non prova.
order: 218
category: workflows
tags: immagini IA|provenienza dei contenuti|verifica
tagkeys: ai-images|content-provenance|verification
flow: Trova la fonte>Leggi la provenienza>Controlla la filigrana>Esamina i pixel>Decidi
glance: Miglior primo passo=trovare la fonte|Un mancato riscontro prova=pochissimo|In dubbio=non condividere
anchors: come capire se un'immagine è generata dall'IA|riconoscere immagini IA|questa foto è IA|controllare le Content Credentials
sources: C2PA: documento esplicativo|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: FAQ|https://c2pa.org/faqs/;;Google: verificare i contenuti generati dall'IA in Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: guida ai metadati fotografici|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: IA generativa e frodi|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Principiante
value: Una tabella riscontro contro mancato riscontro per ogni controllo e uno script offline che cerca marcatori di provenienza, con i limiti spiegati chiaramente.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Non puoi stabilire in modo affidabile se un'immagine è generata dall'IA solo guardandola. L'approccio più utile è combinare quattro controlli, in quest'ordine: **trovare da dove viene l'immagine**, **leggere i dati di provenienza nel file**, **interrogare un rilevatore di filigrane che copra lo strumento probabile** e solo dopo **cercare difetti visivi**. Un esito positivo da un segnale affidabile può dirti qualcosa. Un esito negativo non prova quasi mai che l'immagine sia vera.

Quindi la risposta onesta a "è IA?" spesso è "non posso dirlo". È comunque utile: se un'immagine vuole farti pagare, condividere o andare nel panico, non riuscire a confermarla è un motivo sufficiente per aspettare.

## Cosa può e non può dire ogni controllo

| Controllo | Un riscontro significa | Un mancato riscontro significa |
| --- | --- | --- |
| Fonte originale | Qualcuno che ne risponde l'ha pubblicata, con un contesto | Non l'hai ancora trovata |
| Content Credentials | Esiste un registro firmato di origine e modifiche | Nulla: sono facoltative e si possono rimuovere |
| Etichetta di origine IPTC | Il file dichiara un'origine IA | Nulla: le etichette possono mancare o essere cancellate |
| Rilevatore di filigrane | È stata trovata la filigrana che conosce | Solo che quella filigrana non è stata rilevata |
| Esame visivo | Un motivo per dubitare | Nulla: un'immagine pulita può comunque essere generata |

Leggi due volte la colonna di destra. È lì che avviene la maggior parte degli errori.

## Passo 1: trova la fonte prima di ingrandire

Chiediti chi l'ha pubblicata per primo, quando e che cosa sostiene che mostri. Fai una ricerca inversa per immagini con un motore di ricerca che già usi. Cerca una copia precedente, una versione più grande oppure una testata giornalistica o un account ufficiale che se ne sia assunto la responsabilità.

Questo passaggio coglie anche un problema che nessun rilevatore di IA coglierà: una **foto vera con una didascalia falsa**. Una vecchia foto di un'alluvione presentata come quella di oggi non è affatto sintetica, eppure inganna.

Se l'affermazione è importante, applica le stesse abitudini che useresti per le risposte testuali. La [checklist di verifica delle risposte IA](@res:hallucination) è un breve elenco adatto.

## Passo 2: leggi i dati di provenienza

Alcune fotocamere, editor e generatori allegano le **Content Credentials**, basate sullo standard C2PA. Il [documento esplicativo C2PA](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) le descrive come un registro della provenienza di un contenuto, legato crittograficamente ad esso. Le modifiche che spezzano il legame tra registro e file si possono rilevare.

Lo stesso documento è chiaro sui limiti:

- La provenienza da sola non può dirti se il contenuto è vero o accurato.
- La cronologia può essere incompleta, per esempio dopo modifiche in uno strumento che non la registra.
- Le credenziali sono facoltative, quindi la loro assenza non rende inaffidabile un'immagine.

Le [FAQ di C2PA](https://c2pa.org/faqs/) dicono anche che i dati possono essere separati dal file. Filigrane invisibili o impronte digitali possono aiutare a recuperarli, ma non dovresti contarci per ogni immagine.

Un secondo segnale, più semplice, è un campo dei metadati chiamato Digital Source Type. La [guida IPTC ai metadati fotografici](https://www.iptc.org/std/photometadata/documentation/userguide/) dice che i contenuti generati dall'IA dovrebbero usare il valore `trainedAlgorithmicMedia`. È una dichiarazione scritta nel file, non un risultato forense.

## Un rapido controllo locale con Python

Questo script cerca in un file alcuni di quei marcatori testuali. Funziona offline, usa solo la libreria standard e non carica nulla. Conta quando l'immagine è privata.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

Salvalo come `scan_marks.py`. Esegui `python3 scan_marks.py photo.jpg` sul tuo file, oppure eseguilo senza argomenti per l'autotest, che stampa:

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Sii preciso su cos'è un riscontro. Lo script **non verifica alcuna firma**. Si limita a notare che certe lettere compaiono da qualche parte nel file. Chiunque può scrivere quelle lettere in un file, e i dati compressi o salvati altrove sfuggiranno. Considera un riscontro un motivo per esaminare le credenziali con un verificatore vero e proprio.

Quando puoi, lavora sul file originale. Uno screenshot è una nuova immagine dello schermo, quindi non aspettarti che porti i metadati del file originale. Chiedi al mittente il file stesso.

## Passo 3: usa un rilevatore di filigrane, conoscendone la portata

Google incorpora nei contenuti dei suoi modelli di IA una filigrana invisibile chiamata SynthID, e l'app Gemini può controllarne la presenza. Secondo la [pagina di aiuto di Google](https://support.google.com/gemini/answer/16722517):

- Il controllo della filigrana riconosce solo contenuti creati con gli strumenti di IA di Google.
- Se SynthID non viene rilevata, l'immagine può comunque essere stata creata da un altro sistema di IA.
- Un risultato può essere inconcludente, per esempio quando c'è troppo poco dettaglio per portare una filigrana o una modifica era molto piccola.
- Gemini può anche leggere le Content Credentials dalla versione 2.2 in poi provenienti dai prodotti elencati; i metadati archiviati in remoto non sono supportati.
- Ci sono limiti di dimensione dei file e una quota giornaliera.

Quindi "Gemini non ha trovato SynthID" è un'affermazione ristretta, non un certificato di innocenza. Inoltre caricare il file lo invia a una terza parte. Non caricare senza riflettere documenti d'identità, immagini mediche o foto private di altre persone; vedi la [checklist di riservatezza per l'IA](@guide:ai-privacy-checklist).

I siti che promettono un unico punteggio di "probabilità IA" meritano cautela. Chiediti su quali generatori sono stati testati, cosa fanno con file ridimensionati o ricompressi e dove sono pubblicate le prove. Se non riesci a scoprirlo, non trattare il punteggio come una prova.

## Passo 4: guarda l'immagine, come ultimo passo

L'[avviso pubblico dell'FBI sulle frodi con l'IA generativa](https://www.ic3.gov/PSA/2024/PSA241203) suggerisce di cercare imperfezioni come mani o piedi distorti, denti o occhi irrealistici, volti strani, accessori irrealistici, ombre sbagliate, filigrane e movimenti strani nei video.

Un ordine pratico per un'immagine fissa:

1. Mani, orecchie, denti e occhi.
2. Testo su cartelli, tesserini e confezioni.
3. Ombre e riflessi: concordano su dove sta la luce?
4. Bordi dove capelli, occhiali o gioielli incontrano lo sfondo.
5. Dettagli ripetuti o fusi nelle folle e nei motivi.

Sono indizi, non test. Le foto vere possono sembrare strane per mosso, filtri, compressione o effetti di bellezza. I generatori cambiano, quindi un difetto un tempo comune può non comparire nella prossima immagine che vedrai. Se vuoi capire come si producono queste immagini, leggi la guida ai [generatori di immagini IA gratuiti](@guide:free-ai-image-generators).

## Una decisione, passo per passo

Immagina una foto inoltrata di un ponte crollato nella tua città, con la richiesta di condividerla subito.

- Cerchi e non trovi alcuna autorità locale o testata che ne parli.
- Il file non ha credenziali, il che non ti dice nulla.
- Il controllo della filigrana non segnala nulla, il che esclude solo ciò che quel controllo può vedere.
- Una ringhiera appare piegata in modo strano: potrebbe essere un danno, la compressione o la generazione.

La conclusione corretta è **non verificata**. Non condividerla. Non devi dimostrare che è falsa per rifiutarti di inoltrarla.

## Quando sono in gioco soldi o sicurezza

Un'immagine falsa è spesso un pezzo di una truffa: un "parente" in ospedale, un "pacco" con la foto del danno, il profilo di qualcuno che non hai mai incontrato. In questi casi smetti di analizzare i pixel e verifica la persona attraverso un canale di cui già ti fidi. La guida alle truffe telefoniche con voci IA e deepfake spiega come organizzarlo con la tua famiglia.

Per le abitudini quotidiane con gli strumenti di IA, la [guida a usare l'IA in sicurezza](@guide:safety) e la [checklist stampabile per l'uso sicuro](@res:safety) sono buone compagne. Se pubblichi tu delle immagini, dillo quando l'IA le ha create o modificate; la nostra [dichiarazione sui contenuti IA](@page:ai) mostra un modo di farlo.

## Approfondimento: verifiche di firma contro stime

Due tipi di strumenti si confondono facilmente. Un **verificatore di provenienza** controlla una firma: questo registro è stato firmato, e corrisponde ancora al file? Un **rilevatore** stima qualcosa dal contenuto o cerca un marchio nascosto. Il primo può essere netto sul registro senza dire nulla sui file che non ne hanno. Il secondo può coprire file senza metadati, ma solo fin dove arriva il suo metodo.

Anche una firma valida lascia una domanda: ti fidi di chi ha firmato, e che cosa ha affermato esattamente? Il documento esplicativo C2PA attribuisce al firmatario solo specifiche asserzioni elencate, e dice che l'identità non è coperta dalla sola specifica di base. Leggi cosa dice il registro invece di fermarti al bollino.

## Punti chiave

- Parti dalla fonte, non dai pixel.
- Un riscontro può informarti; un mancato riscontro prova pochissimo.
- Sappi quali generatori copre un rilevatore.
- Quando qualcuno vuole soldi o un'azione urgente, verifica la persona invece dell'immagine.

## Domande frequenti

### Esiste uno strumento che dica con certezza che una foto è vera?

Non in base all'assenza di segnali. Una provenienza valida da un firmatario di cui ti fidi può sostenere da dove viene un file. Non prova comunque che la scena significhi ciò che afferma la didascalia.

### Se mancano i metadati, qualcuno sta nascondendo qualcosa?

Non necessariamente. I metadati possono andare persi con una normale copia, uno screenshot o un'elaborazione. I dati mancanti sono semplicemente mancanti.

### Devo fidarmi dei miei occhi per i volti?

Usali per far sorgere un dubbio, non per risolverlo. Verifica la fonte e, per le richieste da persone che conosci, chiamale a un numero salvato.

### Cosa scrivo se non riesco a decidere?

Di' "Non sono riuscito a verificare questa immagine" ed elenca cosa hai controllato. È più utile di un'ipotesi sicura di sé.
