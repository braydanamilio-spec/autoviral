# Finestra di contesto IA: la memoria di lavoro spiegata

> Cos'è la finestra di contesto di un'IA, cosa la riempie, perché le chat lunghe peggiorano e come gestirla con ChatGPT, Claude o Gemini.

Incolli un documento lungo in un assistente IA, fai cinque domande e verso la sesta le risposte cominciano a perdere il filo. Oppure l'app ti dice che la conversazione è troppo lunga. La causa è quasi sempre la stessa: la **finestra di contesto IA**. Capirla trasforma un limite confuso in qualcosa che puoi gestire di proposito.

## Che cos'è la finestra di contesto?

La finestra di contesto è la quantità massima di testo, misurata in [token](https://aistepguide.com/it/guides/cosa-sono-i-token-ia/), che un modello può considerare in un dato momento. Pensala come la **memoria di lavoro** del modello, o come una scrivania di dimensioni fisse. Tutto ciò che serve al modello per la risposta attuale deve starci sopra. Ciò che non ci sta, per lui semplicemente non esiste.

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

Le dimensioni sono cresciute molto negli anni, da qualche migliaio di token a centinaia di migliaia. La [documentazione di Anthropic sulle finestre di contesto](https://platform.claude.com/docs/en/build-with-claude/context-windows) indica che la finestra arriva fino a 1 milione di token a seconda del modello, mentre altri modelli restano a 200.000. Le dimensioni cambiano a seconda del modello e del livello del prodotto, e variano spesso: controlla la documentazione del modello esatto che usi invece di fidarti di un numero letto in un articolo. Come ordine di grandezza, l'[articolo di aiuto di OpenAI sui token](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) stima 100 token in circa 75 parole inglesi, quindi 100.000 token valgono circa 75.000 parole.

Una finestra più grande è utile, ma non è magia.

## Cosa succede quando raggiungi il limite?

I vari prodotti gestiscono una finestra piena in modi diversi:

1. **Rifiutano** la richiesta e ti chiedono di accorciare l'input o di aprire una nuova chat.
2. **Eliminano i messaggi più vecchi** in silenzio, così il modello dimentica l'inizio.
3. **Riassumono** le parti più vecchie della conversazione e tengono il riassunto al loro posto.

La seconda opzione spiega una lamentela molto diffusa: "Ha dimenticato quello che gli avevo detto all'inizio". Con ogni probabilità l'istruzione è stata spinta fuori dalla finestra.

## Perché le conversazioni lunghe peggiorano anche prima del limite

Un gruppo di ricercatori (Liu e colleghi, ["Lost in the Middle"](https://arxiv.org/abs/2307.03172)) ha osservato che i modelli usano in modo meno affidabile le informazioni collocate nel mezzo di input lunghi rispetto a quelle all'inizio o alla fine. La documentazione di Anthropic descrive un effetto simile con il termine "context rot": al crescere del numero di token, precisione e capacità di richiamo peggiorano. Anche senza questo effetto, una chat lunga è piena di testo vecchio e solo in parte pertinente, che compete per l'attenzione con la tua domanda attuale. Un contesto gigantesco può inoltre essere più lento e più costoso, perché a ogni turno bisogna elaborare più token.

Quindi una finestra ampia non significa che tu debba riempirla. Trattala come un budget.

## Come gestire la finestra nella pratica

### Metti le istruzioni più importanti dove verranno notate

Indica con chiarezza obiettivo, vincoli e formato dell'output, e ripeti le regole chiave in un messaggio successivo se la chat è lunga. In un lavoro su un documento esteso, metti la domanda vicino al materiale a cui si riferisce, oppure riformulala alla fine.

### Ricomincia da capo quando cambia l'argomento

Nuovo compito, nuova chat. Non perdi nulla di importante e il modello parte con la scrivania libera. Se ti serve continuità, scrivi un breve riassunto delle decisioni prese finora e incollalo nella nuova chat.

### Riassumi invece di trascinarti dietro tutto

Chiedi al modello: "Riassumi le nostre decisioni, le questioni aperte e i vincoli in meno di 200 parole". Poi apri una nuova chat con quel riassunto. È una compressione manuale del contesto, e funziona in qualsiasi app.

### Invia la parte rilevante, non l'intero file

Se conta solo il capitolo 3, incolla il capitolo 3. Per il codice, condividi la funzione e le sue dipendenze dirette invece dell'intero repository. Per raccolte molto grandi di documenti, considera il [recupero delle informazioni (RAG)](https://aistepguide.com/it/guides/rag-ia-per-principianti/), che trova in automatico i passaggi pertinenti.

### Riutilizza a basso costo il contesto ripetuto

Se a ogni richiesta invii le stesse istruzioni lunghe o lo stesso materiale di riferimento, il [prompt caching](https://aistepguide.com/it/guides/prompt-caching-spiegato/) può ridurre costo e latenza della parte ripetuta presso i provider che lo supportano.

### Tieni conto del budget per l'output

Anche la risposta ha bisogno di spazio. Se incolli un input molto lungo e chiedi un output molto lungo, il totale può superare il limite anche quando il solo input ci stava.

## Finestra di contesto e funzioni di memoria

Molti assistenti offrono oggi una funzione di "memoria" che conserva informazioni su di te tra una chat e l'altra. È una cosa diversa dalla finestra di contesto. Le funzioni di memoria salvano informazioni selezionate e le inseriscono nelle conversazioni future, il che significa che ogni volta occupano di nuovo una parte della finestra. Non danno al modello un ricordo illimitato. La finestra resta il limite invalicabile per ogni singola risposta.

## Un modello mentale semplice

Immagina una lavagna di dimensioni fisse. A ogni turno, tu e l'app ci scrivete sopra. Quando è piena, qualcuno deve cancellare qualcosa oppure passare a una lavagna nuova. Il modello può ragionare solo su ciò che in quel momento è sulla lavagna. Il tuo compito è tenerla in ordine: scrivere ciò che conta, cancellare ciò che non serve e collocare i fatti chiave dove sono facili da trovare.

## Approfondimento per esperti

**La formula del budget.** Input utilizzabile = finestra - output riservato - prompt di sistema - definizioni degli strumenti. Nella richiesta conta tutto: risultati degli strumenti, immagini e, su molti modelli, anche i token di ragionamento. I prefissi in cache occupano comunque la finestra: il caching cambia quanto paghi, non se vengono contati. Esempio con numeri ipotetici: finestra da 200.000, 8.000 riservati alla risposta, 2.000 di prompt di sistema e 3.000 di strumenti lasciano circa 187.000 token per documenti e cronologia. Conta con lo strumento del provider invece di andare a occhio.

**Comportamento al limite (API di Anthropic, secondo la sua documentazione).** Se il solo input supera la finestra, l'API restituisce un errore 400. Sui modelli più recenti, input più output massimo possono superare la finestra e la generazione si ferma con un motivo di arresto dedicato. Altri provider si comportano in modo diverso: prova.

**Modello per documenti lunghi.** Metti prima il materiale e per ultima la domanda:

```
<documents>
  <document><source>[nome del file]</source><document_content>[testo]</document_content></document>
</documents>
<instructions>[regole, formato dell'output, "cita il passaggio su cui ti basi"]</instructions>
<question>[la tua domanda, riformulata qui in fondo]</question>
```

La [guida al prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) raccomanda questo ordine per input da 20.000 token in su e riferisce che, nei suoi test, la domanda in fondo può migliorare la qualità. Prendilo come un indizio da verificare sul tuo compito.

**Autotest (10 minuti).** Scegli un documento lungo e un dato che conosci. Fai la stessa domanda con il dato all'inizio, a metà e alla fine. Ripeti ogni prova tre volte e annota quante volte il modello lo trova. È una prova tua, sul tuo modello: in questo articolo non pubblichiamo alcun benchmark.

**Errori tipici:**

- Troncamento silenzioso nelle app di chat, così le regole spariscono.
- Reinviare a ogni turno di un agente enormi risultati di strumenti.
- Riempire la finestra solo perché si può, e poi pagare risposte lente e diluite.
- Funzioni di memoria che aggiungono testo nascosto.

**Quando questi consigli NON valgono.** Per chat brevi e file piccoli, tutto questo non conta. E se il provider offre il riassunto lato server dei turni vecchi, capisci come funziona prima di costruirti un sistema tuo.

## Punti chiave da ricordare

- La finestra di contesto è il massimo di token che un modello gestisce in una volta, input e output insieme.
- Istruzioni, cronologia, file, risultati degli strumenti e risposta condividono lo stesso spazio.
- Le chat lunghe possono peggiorare prima di raggiungere il limite, quindi tienile focalizzate.
- Riassunti, chat nuove, estratti mirati e caching sono gli strumenti principali.
- Le dimensioni delle finestre cambiano spesso: controlla la documentazione del tuo modello.

La nostra [checklist gratuita sulla finestra di contesto](https://aistepguide.com/it/resources/checklist-finestra-di-contesto/) qui sotto ti offre una breve routine da seguire prima di incollare un documento grande o di proseguire una chat lunga. Per le sessioni di programmazione vedi [Claude Code](https://aistepguide.com/it/guides/guida-claude-code-per-principianti/), per la struttura dei prompt le nostre [abitudini per i prompt](https://aistepguide.com/it/guides/come-scrivere-prompt-efficaci/).

**Fonti (controllate il 2026-12-02)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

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

---
AI Step Guide · https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/
