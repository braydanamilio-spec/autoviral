---
id: tokens
title: Cosa sono i token IA? Guida semplice e pratica
description: Cosa sono i token IA: le unità che i modelli leggono, scrivono e fatturano. Come stimarli e come consumarne meno ogni giorno.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
---

Se hai già usato ChatGPT, Claude o Gemini, ti sei imbattuto nella parola **token**. Compare nelle pagine dei prezzi, nei limiti di utilizzo e in messaggi di errore come "maximum context length exceeded". Eppure la maggior parte delle spiegazioni o la salta del tutto o la seppellisce sotto la matematica. In questa guida scopri **cosa sono i token IA** in italiano semplice, impari a stimarli senza strumenti e trovi abitudini pratiche che fanno risparmiare soldi e tempo.

## Che cos'è un token?

Un token è il più piccolo frammento di testo con cui lavora un modello linguistico. Prima che il modello legga il tuo messaggio, un programma chiamato **tokenizer** (o tokenizzatore) spezza il testo in pezzi. Quei pezzi sono i token. Il modello non vede lettere o frasi intere come le vedi tu: vede una sequenza di ID, cioè semplici numeri che rimandano a voci di un vocabolario fisso.

Un token può essere:

- una parola comune intera, come `casa` o `acqua`
- una parte di una parola lunga o rara, come `in` + `credib` + `ile`
- un singolo carattere o un segno di punteggiatura
- uno spazio unito alla parola che lo segue
- un frammento di codice, come `def` o `();`

La suddivisione esatta dipende dal tokenizer del modello. Famiglie di modelli diverse usano tokenizer diversi, quindi la stessa frase può produrre un numero di token differente a seconda del prodotto.

## Come stimare i token in modo rapido

Per una stima approssimativa non serve alcun software. La documentazione di OpenAI indica una regola pratica per il normale testo inglese: **un token vale circa quattro caratteri, ovvero circa tre quarti di parola**. Ne derivano queste proporzioni:

| Testo | Dimensione approssimativa in token |
| --- | --- |
| Una frase breve | da 15 a 25 |
| Un paragrafo di circa 100 parole | da 130 a 140 |
| Una pagina di circa 500 parole | da 650 a 700 |
| Un articolo di 5.000 parole | da 6.500 a 7.000 |

Considera questi valori come ordini di grandezza. Il conteggio reale varia in base al lessico, alla formattazione e alla lingua. Se ti serve un numero preciso, usa il contatore di token offerto dal tuo provider: Anthropic, OpenAI e Google pubblicano strumenti o endpoint API per contare i token.

## Perché altre lingue e il codice costano spesso di più

I tokenizer vengono costruiti a partire da grandi raccolte di testi, e in queste raccolte l'inglese di solito domina. Per questo le parole inglesi sono spesso un solo token, mentre le parole italiane, tedesche, francesi o vietnamite possono essere spezzate in più pezzi. Lo stesso concetto espresso in due lingue può quindi consumare un numero di token sensibilmente diverso. La differenza dipende dal tokenizer, per cui non esiste un moltiplicatore unico di cui fidarsi.

Il codice e i dati strutturati si comportano in modo simile. Indentazione, parentesi, virgolette e nomi di variabile lunghi aggiungono token. Un file JSON formattato con molti livelli di annidamento può pesare molto di più delle stesse informazioni scritte come breve elenco.

La lezione pratica: **misura, non tirare a indovinare**, soprattutto se lavori in più lingue o incolli molto codice.

## Perché i token IA sono importanti

### 1. I token determinano il prezzo

La maggior parte delle API di IA fattura a token. Di solito si paga una tariffa per i **token di input** (quelli che invii) e una tariffa diversa, spesso più alta, per i **token di output** (quelli che il modello scrive in risposta). Gli abbonamenti, come quelli delle app di chat, nascondono tutto dietro un prezzo mensile, ma impongono comunque dei limiti d'uso, e quei limiti sono legati al consumo di token.

### 2. I token determinano il limite di memoria

Ogni modello ha una **finestra di contesto**, cioè il numero massimo di token che può gestire in una singola conversazione. Contano il tuo prompt, i messaggi precedenti, gli eventuali file allegati e la risposta del modello. Quando raggiungi il limite, l'app rifiuta la richiesta, taglia i messaggi più vecchi oppure li riassume. La nostra guida sulla [finestra di contesto](@guide:context) approfondisce l'argomento.

### 3. I token influiscono sulla velocità

I modelli generano il testo un token alla volta. Una risposta più lunga impiega più tempo ad arrivare, e un input più lungo richiede più tempo per essere elaborato. Se vuoi risposte più rapide, chiedi output più brevi.

### 4. I token influiscono sulla qualità

Più token non significa sempre meglio. Un prompt enorme e disordinato può seppellire l'istruzione importante. Dare al modello esattamente ciò che gli serve, e non di più, spesso migliora la risposta oltre ad abbassare il costo.

## Come consumare meno token

Ecco alcune abitudini che funzionano con quasi ogni strumento.

1. **Apri una nuova chat per ogni nuovo argomento.** Una conversazione lunga viene reinviata al modello a ogni turno, quindi i vecchi messaggi irrilevanti continuano a costarti.
2. **Sii preciso sull'output.** "Riassumi in cinque punti elenco" è più economico e più utile di una richiesta generica.
3. **Incolla solo ciò che serve.** Al posto di un documento intero, incolla la sezione rilevante, oppure chiedi al modello di lavorare a partire da un breve riassunto scritto da te.
4. **Elimina il superfluo.** Firme delle email, intestazioni ripetute e lunghe avvertenze aggiungono token senza aggiungere significato.
5. **Usa la struttura con giudizio.** Un elenco puntato ordinato è di solito più leggero di lunghi paragrafi di contesto, ma un JSON con molti livelli può pesare più del testo semplice.
6. **Riutilizza le istruzioni stabili.** Se invii ogni volta le stesse istruzioni lunghe, valuta il [prompt caching](@guide:caching), che molti provider offrono per ridurre il costo del testo ripetuto.
7. **Scegli la dimensione giusta del modello.** I modelli più piccoli costano meno per token e spesso bastano per compiti semplici come la classificazione o la formattazione.

## Equivoci comuni

**"Un token è una parola."** Non è vero. Le parole brevi e comuni sono spesso un solo token, ma parole lunghe, nomi propri e numeri possono richiederne diversi.

**"I token riguardano solo ciò che scrivo io."** Neanche questo è vero. Contano anche le istruzioni di sistema, i messaggi precedenti, i file caricati, i risultati degli strumenti e la risposta del modello.

**"Se la risposta è breve, il conto è basso."** Alcuni modelli spendono token aggiuntivi per il ragionamento interno prima di rispondere, e questi token di ragionamento possono essere fatturati come output. Controlla nella documentazione del tuo provider come funziona per il modello che usi.

**"Tutti i provider contano allo stesso modo."** Non è così. Controlla sempre il contatore del modello specifico che stai usando.

## Un piccolo esempio pratico

Immagina di incollare un report di 3.000 parole e di chiedere un riassunto. Con la regola pratica, il report vale circa 4.000 token. Aggiungi un'istruzione di 50 parole, circa 70 token, e ricevi un riassunto di 200 parole, circa 270 token. In quel singolo turno hai inviato circa 4.070 token di input e ne hai ricevuti circa 270 di output. Se ora fai una domanda di approfondimento nella stessa chat, molte app inviano di nuovo l'intero scambio precedente, quindi il turno successivo parte con oltre 4.300 token prima ancora che tu abbia scritto una parola. Ecco perché aprire una chat nuova, o chiedere al modello di lavorare da un breve riassunto, fa risparmiare così tanto.

## Punti chiave da ricordare

- Un token è un piccolo frammento di testo, più o meno quattro caratteri in inglese.
- Input e output vengono entrambi contati, e di solito entrambi fatturati.
- Le finestre di contesto si misurano in token, quindi i token limitano quanto un modello può "ricordare" in una volta.
- Lingua, codice e formattazione cambiano il conteggio: usa un contatore vero quando conta.
- Prompt brevi e mirati, chat nuove e caching sono i risparmi più facili.

Vuoi un promemoria di una pagina? Scarica qui sotto la scheda gratuita sui token e tienila accanto alla tastiera.

## Domande frequenti

### Quanti token ci sono in 1.000 parole?

Per il normale inglese, da 1.300 a 1.400 circa, secondo la regola dei tre quarti di parola per token. Altre lingue e il codice possono dare conteggi più alti, quindi per una cifra esatta usa il contatore del tuo provider.

### Spazi e punteggiatura contano come token?

Sì, fanno parte del testo che il tokenizer elabora. Gli spazi sono di solito legati alla parola che segue, mentre i segni di punteggiatura sono spesso token a sé.

### Anche immagini e file usano token?

La maggior parte dei modelli moderni accetta immagini, PDF e altri file, e anche questi vengono convertiti in token. La quantità dipende dal tipo di file, dalle dimensioni e dalle regole del provider, quindi consulta la documentazione del tuo modello.

### Perché lo stesso testo dà conteggi diversi in strumenti diversi?

Ogni famiglia di modelli ha il proprio tokenizer con il proprio vocabolario. Vocabolari diversi spezzano lo stesso testo in modi diversi, quindi i conteggi cambiano.

### Posso vedere il consumo di token in una app di chat?

Alcune app mostrano il consumo o ti avvisano quando la conversazione si fa lunga. Se la tua non lo fa, stima con la regola dei quattro caratteri oppure incolla il testo in un contatore di token del provider.
