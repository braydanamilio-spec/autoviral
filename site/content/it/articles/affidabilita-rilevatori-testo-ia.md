---
id: ai-writing-detectors
title: Affidabilità dei rilevatori di testo IA: cosa prova un punteggio
seo_title: Rilevatore di testo IA: quanto è affidabile?
description: Un rilevatore di IA dà una stima, non una prova. Cosa hanno trovato i test pubblicati, perché contano i falsi positivi e come rivedere un testo segnalato.
order: 235
category: basics
tags: rilevatori IA|falsi positivi|integrità accademica
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Ottieni un punteggio>Trattalo come un indizio>Raccogli altre prove>Parla con chi ha scritto>Decidi in modo equo
glance: Un punteggio è=una stima, non una prova|Rischio principale=accusare un vero autore|Prove migliori=bozze, fonti, colloquio
anchors: rilevatore di testo IA|quanto sono accurati i rilevatori di IA|falso positivo rilevatore IA|affidabilità del rilevamento di testi IA
sources: OpenAI: AI classifier for indicating AI-written text|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;OpenAI Help: educators and AI-generated content|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff et al.: testing of detection tools|https://arxiv.org/abs/2306.15666;;Liang et al.: GPT detectors and non-native writers|https://arxiv.org/abs/2304.02819;;University of Sydney: responsible AI use for students|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Vanderbilt University: disabling Turnitin's AI detector|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Principiante
value: Un calcolatore eseguibile del tasso di base che mostra quante segnalazioni colpiscono veri autori con tassi di errore ipotizzati, più una checklist per una revisione equa.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

26% e 9%. Sono le cifre che OpenAI ha pubblicato per il proprio classificatore su un insieme di test in inglese. Etichettava come "likely AI-written" (probabilmente scritto da IA) il 26% dei testi scritti dall'IA e dava la stessa etichetta al 9% dei testi scritti da persone. OpenAI ha ritirato lo strumento il 20 luglio 2023, citando il suo basso tasso di accuratezza.

Era un solo strumento, più vecchio, quindi quei numeri non descrivono ogni prodotto di oggi. La lezione però resta: un **rilevatore di testo IA** restituisce un'ipotesi su un testo. Non osserva chi lo ha scritto. Usa un punteggio come motivo per guardare meglio, mai come la prova in sé.

## Cosa un rilevatore può e non può sapere

Un rilevatore legge il testo finito e ne confronta gli schemi con quelli appresi da esempi. Non era presente quando il testo è stato scritto. Non vede le bozze, gli appunti né chi scrive.

| Un risultato può suggerire | Un risultato non dimostra |
|---|---|
| La formulazione somiglia a testo che lo strumento tratta come prodotto da una macchina | Chi ha digitato le parole |
| Questo passaggio forse merita un secondo sguardo | Che una regola sia stata violata |
| La stima dello strumento per questa versione del testo | Se l'aiuto dell'IA fosse permesso per questo compito |
| Nulla di certo quando il punteggio è basso | Che lo abbia scritto una persona |

Le ultime due righe si dimenticano facilmente. Uno studente può aver usato uno strumento consentito e averlo dichiarato. Neanche un punteggio basso è un certificato.

## Cosa hanno trovato i test pubblicati

- **Un test su più strumenti.** Weber-Wulff e colleghi hanno testato 12 strumenti pubblici e due sistemi commerciali su testi dell'epoca di ChatGPT. Hanno concluso che gli strumenti non erano né accurati né affidabili e tendevano a etichettare il testo come scritto da persone.
- **Autori non madrelingua.** Liang e colleghi hanno testato diversi rilevatori molto usati. Gli scritti di persone non madrelingua inglese venivano sistematicamente classificati per errore come generati dall'IA, mentre quelli dei madrelingua erano identificati correttamente. Gli autori hanno invitato alla cautela nei contesti di valutazione e istruzione.
- **Il produttore di ChatGPT.** Un articolo di assistenza di OpenAI per gli educatori dice che la sua ricerca non ha mostrato che i rilevatori siano abbastanza affidabili per giudizi sugli studenti. Avverte anche che testi scritti da persone vengono a volte segnati come generati dall'IA.
- **Input brevi e insoliti.** OpenAI ha riferito che il suo classificatore era inaffidabile sui testi brevi, peggiore fuori dall'inglese e inaffidabile sul codice.

Questi studi risalgono al 2023. Strumenti e modelli sono cambiati da allora, in entrambe le direzioni. Considera i risultati come prova di tipi di errore noti, non come classifica attuale. Per qualsiasi strumento tu stia valutando, chiedi su quali lingue, lunghezze di testo e gruppi di autori è stata verificata la sua dichiarazione di accuratezza.

## Perché anche un piccolo tasso di errore fa male alle persone

Contano due numeri. Il **tasso di falsi positivi** è la quota di testi umani che vengono segnalati. Il **tasso di rilevamento** è la quota di testi IA che vengono segnalati. Nessuno dei due ti dice quanto è probabile che un particolare testo segnalato sia davvero scritto dall'IA. Questo dipende anche da quanto è comune il testo IA nel mucchio.

La Vanderbilt University lo ha sottolineato quando nel 2023 ha disattivato il rilevatore di IA di Turnitin. Ha richiamato il tasso di falsi positivi dell'1% dichiarato da Turnitin. Applicato ai 75.000 elaborati che l'università aveva inviato nel 2022, quel tasso avrebbe potuto significare circa 750 elaborati etichettati in modo sbagliato.

Puoi provare le tue ipotesi con questo breve script. Tutti gli input sono inventati a scopo illustrativo. Nessuno misura un prodotto.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

L'output è:

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

Lo strumento è identico in tutte e tre le righe. È cambiata solo la quota di testo IA. Nell'ultima riga, più della metà delle persone segnalate non ha fatto nulla del genere. Nella realtà raramente conosci quella quota, quindi non puoi calcolare le probabilità per una singola persona.

## Un modo equo di gestire una segnalazione

Per insegnanti, redattori e responsabili, una segnalazione dovrebbe avviare un percorso, non concluderlo.

1. Annota lo strumento, la data, il testo controllato e le parole esatte del risultato.
2. Controlla la regola applicabile. L'aiuto dell'IA era vietato, limitato o permesso con dichiarazione?
3. Apri le fonti citate. I riferimenti inventati sono qualcosa che puoi verificare direttamente. Vedi [perché l'IA si inventa le cose](@guide:hallucination).
4. Chiedi bozze, appunti o cronologia delle versioni, ricordando che non tutti le conservano.
5. Parla con chi ha scritto dell'argomentazione e di come l'ha costruita. Lascia che risponda prima di qualsiasi decisione.
6. Segui la procedura pubblicata, compreso il ricorso. Non basare la conclusione sul solo punteggio.

La pagina per gli studenti della University of Sydney dice che il punteggio di un rilevatore non è l'unica prova usata nei suoi casi di integrità. Altre istituzioni hanno procedure proprie, quindi leggi la tua.

Pensa anche alla riservatezza. Incollare il lavoro di qualcuno in un sito di terzi significa inviarlo a quell'azienda. Vanderbilt ha indicato la gestione poco chiara dei dati tra le sue preoccupazioni. Controlla prima gli strumenti approvati dalla tua istituzione e la [checklist di riservatezza per l'IA](@guide:ai-privacy-checklist).

## Se è stato segnalato un tuo testo

Niente panico, e non inventare nulla. Chiedi quale strumento è stato usato, cosa diceva il risultato e quali altre prove esistono. Raccogli bozze, appunti, fonti e cronologia dei file. Spiega a voce il tuo ragionamento. Se hai usato l'IA in qualunque modo, di' esattamente come.

Non passare il testo per un rilevatore dopo l'altro riscrivendo finché il punteggio scende. Così si modificano le prove e non si impara nulla sulla paternità. Per i lavori futuri, impara le regole del corso e tieni una traccia, come in [usare l'IA per i saggi senza violare le regole](@guide:ai-essay-rules).

## Approfondimento

**L'accuratezza non è un solo numero.** Uno strumento può essere regolato per segnalare meno. Allora accusa meno autori veri e lascia passare più testo IA. Un fornitore che cita solo un lato racconta metà della storia.

**Paternità mista.** Molti testi sono in parte umani e in parte dello strumento: un suggerimento grammaticale qui, una frase tradotta là. "È stato scritto dall'IA?" può non avere un sì o un no. Una regola chiara sugli aiuti permessi funziona meglio di un verdetto sullo stile.

**Progettazione delle verifiche.** Bozze a tappe, brevi domande orali e quesiti legati al lavoro in classe danno prove dirette dell'apprendimento. Gli studenti possono esserne informati in anticipo.

**I chatbot come giudici.** Chiedere a ChatGPT se ha scritto un passaggio non è un test. OpenAI dice che tali risposte non hanno una base affidabile e possono essere inventate.

**Le immagini sono un problema a parte.** I rilevatori di testo non dicono nulla sulle figure. Vedi [come capire se un'immagine è generata dall'IA](@guide:spot-ai-images). Per le abitudini quotidiane leggi [usare l'IA in sicurezza](@guide:safety), e per lo studio [IA per studenti](@guide:ai-tools-for-students).

## Domande frequenti

### Un rilevatore di IA può dimostrare che qualcuno ha usato l'IA?

No. Stima solo in base al testo. Una prova o una conclusione equa richiedono altri elementi, come il racconto della persona, le bozze o errori verificabili, nell'ambito di una procedura pubblicata.

### Perché è stato segnalato un testo scritto da me?

Di solito non puoi saperlo, perché molti strumenti non spiegano il risultato. La ricerca pubblicata ha trovato che gli scritti in inglese di non madrelingua venivano classificati male più spesso. OpenAI cita anche la scrittura formulaica o molto concisa come possibile fattore.

### I rilevatori a pagamento sono più accurati di quelli gratuiti?

Il prezzo da solo non lo dice. Lo studio del 2023 su più strumenti includeva due sistemi commerciali e ha comunque raggiunto un giudizio complessivo critico. Chiedi test indipendenti su testi simili ai tuoi.

### Un rilevatore funziona per il vietnamita o altre lingue?

Non darlo per scontato. OpenAI ha riferito prestazioni più deboli fuori dall'inglese per il proprio classificatore. Per qualsiasi altro strumento, cerca test nella tua lingua prima di fidarti.
