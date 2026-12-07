---
id: context
title: Perché l'IA ha dimenticato le tue istruzioni: risoluzione dei problemi della finestra di contesto
description: Perché una chat lunga peggiora: cinque sintomi, cause e rimedi, più un prompt di passaggio di consegne da 200 parole e il calcolo dei token per una chat tipica di 20 scambi.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: finestra di contesto | chat lunga | dimenticanze | riassunto di passaggio | token | documenti lunghi
value: Una tabella sintomo-rimedio per chat lunghe e testi incollati voluminosi, un prompt di passaggio pronto da copiare e il calcolo dei token che mostra perché la maggior parte delle «dimenticanze» non dipende da una finestra piena.
image: /img/resources/context-window-checklist.svg
image_alt: Tabella che associa cinque sintomi di una lunga chat con l'IA, come una regola ignorata o una risposta troncata, alla loro causa probabile e al rimedio.
---

La tua chat è andata benissimo per dieci minuti. Poi l'IA ha smesso di seguire il tuo formato, ha iniziato a ripetersi o ha ignorato l'ultima pagina del documento. La supposizione abituale è «la finestra è piena». Spesso non lo è. Una chat di 20 scambi con un documento di 6.000 parole incollato pesa circa 17.000 token (mostriamo il calcolo più sotto), molto meno dei limiti della maggior parte dei modelli attuali. La causa di solito è il disordine, la posizione o la deriva, e ognuna ha un rimedio diverso.

![Sintomi di una chat lunga, cause e rimedi|Cinque sintomi associati a causa e rimedio](/img/resources/context-window-checklist.svg)

Usa questa pagina come un manuale di riparazione: trova il sintomo, controlla la causa, applica il rimedio, poi verifica. Per il contesto generale, leggi [la finestra di contesto spiegata](@guide:context).

## Prima di tutto, che cosa c'è nella finestra

La finestra di contesto è tutto ciò che il modello legge per una risposta. Ogni parte qui sotto conta, e anche la risposta che stai aspettando occupa spazio.

| Parte | Conta? |
| --- | --- |
| Istruzioni di sistema | Sì |
| Tutti i messaggi precedenti | Sì |
| File incollati o allegati | Sì |
| Risultati di strumenti e ricerche | Sì |
| La risposta in corso di scrittura | Sì |

Le dimensioni della finestra variano per modello e per piano e cambiano spesso. La [documentazione sulla finestra di contesto](https://platform.claude.com/docs/en/build-with-claude/context-windows) di Anthropic elenca limiti diversi per modelli diversi, quindi controlla il modello esatto che usi. Alcune app tagliano o riassumono anche i vecchi messaggi senza avvisarti; se il comportamento cambia di colpo, sospetta anche questo.

## Sintomo 1: «Ha ignorato l'ultima parte del mio documento»

**Causa probabile:** Hai incollato molto più di quanto servisse al compito, quindi la parte utile si trova in mezzo a un input lungo. Liu et al. ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) hanno rilevato che i modelli usano le informazioni in modo meno affidabile quando si trovano in mezzo a un input lungo rispetto all'inizio o alla fine.

**Rimedio:**

- Chiediti: mi serve tutto il documento o una sola sezione? Incolla la sezione.
- Rimuovi il superfluo: intestazioni, firme, testo ripetuto.
- Indica l'obiettivo e il formato dell'output in una o due frasi.
- Metti la domanda accanto al materiale, oppure ripetila dopo. La [guida al prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) di Anthropic suggerisce, per gli input lunghi, di mettere prima i documenti lunghi e la richiesta alla fine, e afferma che nei suoi test questo può migliorare la qualità. Considerala un suggerimento da verificare sul tuo compito.

**Come verificare:** poni una domanda la cui risposta si trova solo nella sezione centrale. Se non la trova ancora, dividi il documento e fai una domanda per sezione.

## Sintomo 2: «Ha smesso di seguire la mia istruzione iniziale»

**Causa probabile:** Le istruzioni del primo scambio competono con tutto ciò che è stato detto dopo. Una regola data una sola volta, molto indietro, si perde facilmente.

**Rimedio:** Ripeti la regola in una riga breve all'inizio del messaggio successivo. Per le regole che ti servono sempre, mettile in un prompt di sistema o in un'istruzione di progetto invece che nella chat. Vedi i prompt di sistema spiegati.

**Come verificare:** dopo averla ripetuta, chiedi un output di prova e controllalo. Se la regola funziona di nuovo per qualche scambio, la causa era la deriva.

## Sintomo 3: «La chat si è allungata e la qualità è peggiorata»

**Causa probabile:** Deriva dell'argomento. La chat contiene tre temi, e i vecchi dettagli spostano le risposte di lato.

**Rimedio:**

- L'argomento è ancora lo stesso? Se no, apri una nuova chat.
- Superati circa 20 scambi? Chiedi un riassunto e continua in una chat nuova. Il 20 è una nostra regola pratica, non un limite documentato.
- Usa il prompt di passaggio qui sotto.

**Come verificare:** nella nuova chat, poni una domanda che richiede le vecchie decisioni. Se il riassunto è buono, la risposta coincide.

### Il riassunto di passaggio da 200 parole

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Incolla il risultato come primo messaggio di una nuova chat. Leggilo prima di incollarlo: un riassunto sbagliato porta un fatto sbagliato nella nuova chat.

## Sintomo 4: «La risposta si è interrotta a metà»

**Causa probabile:** Input e output condividono la finestra. Un testo incollato enorme lascia poco spazio per una risposta lunga.

**Rimedio:** Lascia spazio per una risposta lunga: accorcia l'input, oppure chiedi l'output a parti («scrivi prima le sezioni da 1 a 3»). **Come verificare:** la risposta ora si chiude in modo normale, non a metà frase.

## Sintomo 5: «Si ripete o si contraddice»

**Causa probabile:** I messaggi precedenti contengono entrambe le versioni di una decisione (prima bozza e seconda bozza), e il modello non ha motivo di preferire l'ultima.

**Rimedio:** Di' qual è quella definitiva: «Ignora la bozza 1. La versione 3 è quella attuale». Oppure apri una nuova chat con solo il testo finale.

## Esempio svolto: quanto è grande una chat di 20 scambi?

Ipotesi (nostre, a scopo illustrativo): i tuoi messaggi hanno in media 80 parole, le risposte 250 parole, hai incollato un documento di 6.000 parole, e 100 token corrispondono a circa 75 parole inglesi (l'[articolo di aiuto](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) di OpenAI). I tokenizzatori reali variano, quindi considera il risultato una stima.

- Parole per scambio: 80 + 250 = 330, quindi 20 scambi sono 6.600 parole.
- Aggiungi il documento: 6.600 + 6.000 = 12.600 parole.
- Token: 12.600 / 0,75 = **16.800 token**.

Se la finestra del tuo modello è di 200.000 token, questo è l'8,4%. Nulla è uscito dalla finestra. Quindi qui «ha dimenticato» riguarda l'attenzione e il disordine, non la capacità. Ridurre il documento alla sola sezione rilevante di 1.500 parole porterebbe il totale a 8.100 parole, circa 10.800 token.

## Errori comuni

- Partire dalla risposta «la finestra è piena» prima di misurare.
- Continuare una chat che mescola più lavori.
- Incollare un intero rapporto per una domanda su una sola tabella.
- Fidarsi di un riassunto di passaggio senza leggerlo.
- Supporre che una grande finestra dichiarata significhi qualità uguale su tutta la sua estensione.

## Approfondimento

**Costo e velocità.** A ogni scambio viene reinviata l'intera cronologia, quindi una chat lunga costa di più a ogni scambio e risponde più lentamente. Se la parte iniziale è identica tra una richiesta e l'altra, il [prompt caching](@guide:caching) può rendere meno costoso quel prefisso ripetuto.

**Strumenti e risultati di ricerca.** Gli agenti riempiono la finestra con l'output degli strumenti. Chiedi agli strumenti risultati piccoli, e cancella o riassumi quelli vecchi.

**Recupero invece di incollare.** Se ti servono continuamente parti di un grande corpus, il [RAG](@guide:rag) invia ogni volta solo i pezzi rilevanti.

**Quando i nostri consigli non valgono:** se il tuo strumento gestisce il contesto per te (riassunti automatici, funzioni di memoria), alcuni passi sono già fatti. Controlla la sua documentazione. La cifra di 20 scambi e il limite di 200 parole sono abitudini che funzionano per noi, non specifiche tecniche.

## Domande frequenti

### Come faccio a sapere quanti token ho usato?

Usa il contatore di token del tuo fornitore o il campo di utilizzo nella risposta dell'API. Le app di chat spesso non mostrano nulla, quindi stima: 100 token sono circa 75 parole inglesi.

### Devo sempre aprire una nuova chat per ogni compito?

Per compiti non collegati, sì. Per un unico compito connesso, tieni una sola chat e riassumi quando si allunga.

### Una finestra più grande risolve le dimenticanze?

Elimina il limite rigido, non i problemi di attenzione. Posizione e disordine contano ancora, quindi mantieni gli input mirati.

### Dove devo mettere la domanda in un prompt lungo?

Accanto al materiale, oppure ripetuta dopo. Verifica quale funziona meglio sul tuo compito.

### Il riassunto di passaggio è sicuro per i dati privati?

Copia tutto ciò che la chat conteneva. Rimuovi qualsiasi cosa che non incolleresti in uno strumento nuovo. Vedi [usare l'IA in sicurezza](@guide:safety).

**Fonti (controllate il 2026-12-02)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Il calcolo dei token è una nostra stima basata sulle ipotesi indicate, non una misurazione.

## Correlati

- [La finestra di contesto spiegata](@guide:context)
- [Che cosa sono i token](@guide:tokens)
- [Il prompt caching spiegato](@guide:caching)
- [Il RAG per principianti](@guide:rag)
- [Costruisci un piccolo RAG e mettilo alla prova](@res:rag)

## Checklist da stampare {#print}

### Prima di incollare

- [ ] Mi serve tutto il documento o solo una sezione?
- [ ] Ho rimosso il superfluo (intestazioni, firme, testo ripetuto)?
- [ ] Ho scritto l'obiettivo e il formato dell'output in una o due frasi?
- [ ] La domanda è accanto al materiale, o ripetuta dopo?

### Durante una chat lunga

- [ ] L'argomento è ancora lo stesso? Se no, apri una nuova chat.
- [ ] Il modello ha smesso di seguire un'istruzione iniziale? Ripetila.
- [ ] Ho superato circa 20 scambi? Chiedi un riassunto.
- [ ] Sto lasciando spazio per una risposta lunga?

### Quando si allunga

- [ ] Ho usato il riassunto di passaggio da 200 parole e l'ho incollato come primo messaggio di una nuova chat.
- [ ] Ricordo che cosa riempie la finestra: istruzioni, messaggi precedenti, file, risultati degli strumenti e la risposta.
- [ ] Ho controllato la documentazione del mio modello, perché le dimensioni della finestra variano e cambiano spesso.
