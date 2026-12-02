---
id: context
title: Finestra di contesto IA: la memoria di lavoro spiegata
description: Cos'è la finestra di contesto di un'IA, cosa la riempie, perché le chat lunghe peggiorano e come gestirla con ChatGPT, Claude o Gemini.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
---

Incolli un documento lungo in un assistente IA, fai cinque domande e verso la sesta le risposte cominciano a perdere il filo. Oppure l'app ti dice che la conversazione è troppo lunga. La causa è quasi sempre la stessa: la **finestra di contesto IA**. Capirla trasforma un limite confuso in qualcosa che puoi gestire di proposito.

## Che cos'è la finestra di contesto?

La finestra di contesto è la quantità massima di testo, misurata in [token](@guide:tokens), che un modello può considerare in un dato momento. Pensala come la **memoria di lavoro** del modello, o come una scrivania di dimensioni fisse. Tutto ciò che serve al modello per la risposta attuale deve starci sopra. Ciò che non ci sta, per lui semplicemente non esiste.

Un modello linguistico non ti ricorda da una conversazione all'altra come farebbe una persona. Ogni volta che risponde, riceve di nuovo in ingresso il testo rilevante, e la finestra di contesto è il limite di dimensione per quell'input più la risposta che sta per scrivere.

## Cosa conta nella finestra?

Molti pensano che conti solo l'ultimo messaggio. In realtà la finestra contiene di solito tutto questo:

- **Le istruzioni di sistema** impostate dall'app o da te, come "Sei un tutor paziente".
- **L'intera conversazione finora**, i tuoi messaggi e le risposte precedenti del modello.
- **Il materiale allegato o incollato**: documenti, codice, fogli di calcolo, pagine web, immagini.
- **I risultati di strumenti e ricerche** recuperati dall'app per tuo conto.
- **La risposta in corso di scrittura**, che ha bisogno anch'essa di spazio.

Ecco perché una chat può andare benissimo per dieci turni e poi toccare all'improvviso il limite. Ogni turno aggiunge qualcosa al mucchio.

## Quanto sono grandi le finestre di contesto?

Le dimensioni sono cresciute molto negli anni, da qualche migliaio di token a centinaia di migliaia e, per alcuni modelli e piani, circa un milione o più. Cambiano a seconda del modello e del livello del prodotto, e variano spesso, quindi controlla la documentazione del modello esatto che usi invece di fidarti di un numero letto in un articolo. Come ordine di grandezza, 100.000 token corrispondono a circa 75.000 parole inglesi, cioè un lungo capitolo di libro o diversi report voluminosi.

Una finestra più grande è utile, ma non è magia.

## Cosa succede quando raggiungi il limite?

I vari prodotti gestiscono una finestra piena in modi diversi:

1. **Rifiutano** la richiesta e ti chiedono di accorciare l'input o di aprire una nuova chat.
2. **Eliminano i messaggi più vecchi** in silenzio, così il modello dimentica l'inizio.
3. **Riassumono** le parti più vecchie della conversazione e tengono il riassunto al loro posto.

La seconda opzione spiega una lamentela molto diffusa: "Ha dimenticato quello che gli avevo detto all'inizio". Con ogni probabilità l'istruzione è stata spinta fuori dalla finestra.

## Perché le conversazioni lunghe peggiorano anche prima del limite

I ricercatori hanno osservato che i modelli possono usare in modo meno affidabile le informazioni sepolte nel mezzo di input molto lunghi, un fenomeno spesso chiamato "lost in the middle" (perso nel mezzo). Anche senza questo effetto, una chat lunga è piena di testo vecchio e solo in parte pertinente, che compete per l'attenzione con la tua domanda attuale. Un contesto gigantesco può inoltre essere più lento e più costoso, perché a ogni turno bisogna elaborare più token.

Quindi una finestra ampia non significa che tu debba riempirla. Trattala come un budget.

## Come gestire la finestra nella pratica

### Metti le istruzioni più importanti dove verranno notate

Indica con chiarezza obiettivo, vincoli e formato dell'output, e ripeti le regole chiave in un messaggio successivo se la chat è lunga. In un lavoro su un documento esteso, metti la domanda vicino al materiale a cui si riferisce, oppure riformulala alla fine.

### Ricomincia da capo quando cambia l'argomento

Nuovo compito, nuova chat. Non perdi nulla di importante e il modello parte con la scrivania libera. Se ti serve continuità, scrivi un breve riassunto delle decisioni prese finora e incollalo nella nuova chat.

### Riassumi invece di trascinarti dietro tutto

Chiedi al modello: "Riassumi le nostre decisioni, le questioni aperte e i vincoli in meno di 200 parole". Poi apri una nuova chat con quel riassunto. È una compressione manuale del contesto, e funziona in qualsiasi app.

### Invia la parte rilevante, non l'intero file

Se conta solo il capitolo 3, incolla il capitolo 3. Per il codice, condividi la funzione e le sue dipendenze dirette invece dell'intero repository. Per raccolte molto grandi di documenti, considera il [recupero delle informazioni (RAG)](@guide:rag), che trova in automatico i passaggi pertinenti.

### Riutilizza a basso costo il contesto ripetuto

Se a ogni richiesta invii le stesse istruzioni lunghe o lo stesso materiale di riferimento, il [prompt caching](@guide:caching) può ridurre costo e latenza della parte ripetuta presso i provider che lo supportano.

### Tieni conto del budget per l'output

Anche la risposta ha bisogno di spazio. Se incolli un input molto lungo e chiedi un output molto lungo, il totale può superare il limite anche quando il solo input ci stava.

## Finestra di contesto e funzioni di memoria

Molti assistenti offrono oggi una funzione di "memoria" che conserva informazioni su di te tra una chat e l'altra. È una cosa diversa dalla finestra di contesto. Le funzioni di memoria salvano informazioni selezionate e le inseriscono nelle conversazioni future, il che significa che ogni volta occupano di nuovo una parte della finestra. Non danno al modello un ricordo illimitato. La finestra resta il limite invalicabile per ogni singola risposta.

## Un modello mentale semplice

Immagina una lavagna di dimensioni fisse. A ogni turno, tu e l'app ci scrivete sopra. Quando è piena, qualcuno deve cancellare qualcosa oppure passare a una lavagna nuova. Il modello può ragionare solo su ciò che in quel momento è sulla lavagna. Il tuo compito è tenerla in ordine: scrivere ciò che conta, cancellare ciò che non serve e collocare i fatti chiave dove sono facili da trovare.

## Punti chiave da ricordare

- La finestra di contesto è il massimo di token che un modello gestisce in una volta, input e output insieme.
- Istruzioni, cronologia, file, risultati degli strumenti e risposta condividono lo stesso spazio.
- Le chat lunghe possono peggiorare prima di raggiungere il limite, quindi tienile focalizzate.
- Riassunti, chat nuove, estratti mirati e caching sono gli strumenti principali.
- Le dimensioni delle finestre cambiano spesso: controlla la documentazione del tuo modello.

La nostra checklist gratuita qui sotto ti offre una breve routine da seguire prima di incollare un documento grande o di proseguire una chat lunga.

## Domande frequenti

### La finestra di contesto è la stessa cosa della memoria del modello?

Più o meno è la memoria di lavoro a breve termine del modello per la risposta in corso. Non è un archivio a lungo termine. Le funzioni di memoria di alcune app sono un livello separato che reinserisce nella finestra i fatti salvati.

### Una finestra di contesto più grande dà sempre risposte migliori?

No. Una finestra più grande permette di includere più materiale, ma input molto lunghi possono essere più lenti, più costosi e talvolta meno affidabili nell'uso dei dettagli che stanno nel mezzo. Di solito vince un contesto mirato.

### Perché l'IA ha dimenticato la mia prima istruzione?

O la conversazione ha superato la finestra e i messaggi più vecchi sono stati eliminati, oppure l'istruzione è rimasta sepolta tra molti messaggi successivi. Ripeti le regole chiave e mantieni le chat brevi.

### Come posso controllare quanta finestra ho usato?

Alcune app e API mostrano il consumo. In alternativa, stima con la regola di circa quattro caratteri per token oppure usa il contatore di token del tuo provider.

### Posso ingrandire la finestra?

Non da solo. È una proprietà del modello e a volte del tuo piano. Quello che puoi fare è usarla in modo più efficiente oppure scegliere un modello con una finestra più ampia.
