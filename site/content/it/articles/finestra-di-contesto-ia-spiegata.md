---
id: context
title: Finestra di contesto IA: perché l'IA si dimentica
description: Problemi con la finestra di contesto: istruzioni dimenticate, risposte che scadono, errori di lunghezza e fatti ignorati, con cause in ordine e rimedi.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Aggiunge una formula del budget di contesto, un modello di prompt per documenti lunghi, un test di posizione e un elenco dei modi di fallire, tutti legati a fonti primarie.
verified: 2026-12-06
sources: Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic, Prompting best practices (long context)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: troubleshooting
opening: mistake
---

L'errore più comune nelle chat lunghe è dare la colpa al modello. "Si è dimenticato quello che ho detto" sembra una distrazione, e allora si ripete la richiesta a voce più alta. Nella maggior parte dei casi il modello non ha dimenticato niente: il testo non era mai sulla sua scrivania, oppure era sepolto così in fondo da contare quasi zero. La scrivania è la **finestra di contesto**: la quantità massima di testo, misurata in [token](@guide:tokens), che un modello può considerare in un colpo solo. Il modello non ti ricorda da un turno all'altro. Ogni risposta nasce dal testo che gli viene inviato di nuovo come input, e la finestra è il limite di dimensione per quell'input più la risposta che sta per scrivere.

Questa pagina è organizzata per sintomo. Trova il tuo, leggi le cause probabili in ordine di frequenza, fai la verifica rapida e applica il rimedio.

## Indice dei sintomi

| Cosa vedi | Causa più probabile | Vai a |
| --- | --- | --- |
| Ha dimenticato la mia prima istruzione | Messaggi vecchi scartati o sepolti | Sintomo 1 |
| Le risposte diventano vaghe man mano che la chat cresce | Attenzione diluita da una finestra ingombra | Sintomo 2 |
| "Troppo lungo" o errore 400 | Input più risposta superano la finestra | Sintomo 3 |
| Non vede un dato che ho incollato | Il dato sta in mezzo a un input molto lungo | Sintomo 4 |
| La chat è lenta e costosa | Tutto viene reinviato a ogni turno | Sintomo 5 |

## Sintomo 1: "Ha dimenticato quello che ho scritto all'inizio"

**Cause probabili, in ordine**

1. L'app ha scartato in silenzio i messaggi più vecchi quando la finestra si è riempita. I prodotti gestiscono la finestra piena in tre modi: rifiutano, eliminano i messaggi vecchi oppure riassumono le parti più datate e tengono il riassunto.
2. L'istruzione c'è ancora, ma è sepolta sotto molti messaggi successivi.
3. Una funzione di "memoria" ha inserito altro testo che le fa concorrenza. La memoria salva fatti selezionati e li reinserisce nelle chat future, quindi occupa di nuovo la finestra.

**Come verificare:** Chiedi: "Citami la mia prima istruzione parola per parola". Se non ci riesce, il testo è sparito (causa 1). Se la cita ma la ignora, sospetta la causa 2.

**Rimedio:** Riscrivi le regole chiave in un messaggio recente, tienile brevi e, dove il prodotto lo permette, mettile in un prompt di sistema (vedi la [guida ai prompt di sistema](@guide:system-prompts)). Per i progetti lunghi, apri una chat nuova con un riassunto: "Riassumi in meno di 200 parole le decisioni prese, i punti aperti e i vincoli". È compressione manuale del contesto e funziona in qualsiasi app.

## Sintomo 2: "Le risposte peggiorano con la chat lunga"

**Cause probabili, in ordine**

1. Ingombro. Testo vecchio e a metà pertinente compete con la domanda attuale per l'attenzione. La documentazione di Anthropic lo chiama "context rot": al crescere dei token, precisione e capacità di richiamo calano.
2. Contraddizioni tra istruzioni iniziali e finali.
3. Grossi output di strumenti o ricerche incollati in chat e mai rimossi.

**Come verificare:** Incolla la tua ultima domanda in una chat nuova con solo i dati che servono. Se la risposta è nettamente migliore, il problema era l'ingombro.

**Rimedio:** Nuovo compito, nuova chat. Porta con te solo un breve riassunto. Non riempire la finestra solo perché puoi: una finestra grande ti permette di includere di più, ma a ogni turno può essere più lenta e costosa.

## Sintomo 3: "Messaggio troppo lungo" o errore 400 dell'API

**Cause probabili, in ordine**

1. Il solo input supera la finestra.
2. L'input ci sta, ma input più risposta riservata no.
3. Input nascosto che non hai contato: prompt di sistema, definizioni degli strumenti, documenti recuperati, immagini, token di ragionamento.

**Come verificare:** Conta con lo strumento del provider invece di tirare a indovinare. Come ordine di grandezza, l'[articolo OpenAI sui token](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) indica che 100 token equivalgono a circa 75 parole inglesi, quindi 100.000 token sono nell'ordine delle 75.000 parole. Le dimensioni cambiano per modello e piano: la [documentazione Anthropic sulle finestre di contesto](https://platform.claude.com/docs/en/build-with-claude/context-windows) parla di fino a 1 milione di token su alcuni modelli e 200.000 su altri. Controlla il modello esatto che usi.

**Rimedio:** Invia la porzione rilevante, non tutto il file: incolla il capitolo 3 se serve solo il capitolo 3, oppure una funzione con le sue dipendenze dirette invece dell'intero repository. Per grandi raccolte di documenti, il [RAG](@guide:rag) trova da solo i passaggi pertinenti. Riduci la lunghezza richiesta della risposta se è lei a far traboccare il vaso.

## Sintomo 4: "Ha ignorato un dato che avevo incollato"

**Cause probabili, in ordine**

1. La posizione. Liu e colleghi, in ["Lost in the Middle"](https://arxiv.org/abs/2307.03172), hanno rilevato che i modelli usano in modo meno affidabile le informazioni che stanno a metà di un input lungo rispetto a quelle all'inizio o alla fine.
2. La domanda è lontana dal materiale a cui si riferisce.
3. Il dato era ambiguo o formulato in modo diverso dalla domanda.

**Come verificare:** Esegui il test di posizione nella sezione di approfondimento qui sotto. Richiede circa 10 minuti e ti dà una prova sul tuo modello.

**Rimedio:** Metti il materiale lungo per primo e la domanda per ultima, ripeti la domanda in fondo e chiedi al modello di citare il passaggio su cui si basa. Più avanti trovi un modello pronto.

## Sintomo 5: "La chat è lenta e costosa"

**Cause probabili, in ordine**

1. L'intera conversazione viene reinviata a ogni turno, quindi costo e attesa crescono con la lunghezza.
2. Grossi output di strumenti vengono reinviati a ogni giro di un ciclo di agente (vedi la [guida agli agenti](@guide:agents)).
3. Un lungo prefisso invariato viene ricalcolato ogni volta.

**Come verificare:** Guarda i numeri di utilizzo restituiti dall'API o mostrati dall'app. Se i token di input crescono a ogni turno, hai la conferma della causa 1.

**Rimedio:** Riassumi la cronologia, accorcia i risultati degli strumenti e riusa il testo stabile con il [prompt caching](@guide:caching) dove il provider lo supporta. Il caching cambia ciò che paghi, non se il testo conta per la finestra.

## Approfondimento per esperti

**Formula del budget.** Input utilizzabile = finestra - output riservato - prompt di sistema - definizioni degli strumenti. Conta tutto ciò che sta nella richiesta, compresi risultati degli strumenti, immagini e, su molti modelli, i token di ragionamento. Esempio con numeri ipotetici: finestra da 200.000, 8.000 riservati alla risposta, 2.000 di prompt di sistema, 3.000 di strumenti lasciano circa 187.000 per documenti e cronologia.

**Comportamento ai limiti (API Anthropic, secondo la sua documentazione).** Se il solo input supera la finestra, l'API restituisce un errore 400. Sui modelli più recenti, input più output massimo possono superare la finestra e la generazione si ferma con un motivo di arresto dedicato. Gli altri provider si comportano diversamente, quindi prova.

**Modello per documenti lunghi.** Materiale per primo, domanda per ultima:

```
<documents>
  <document><source>[nome del file]</source><document_content>[testo]</document_content></document>
</documents>
<instructions>[regole, formato di output, "cita il passaggio su cui ti basi"]</instructions>
<question>[la tua domanda, ripetuta qui in fondo]</question>
```

La [guida al prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) raccomanda quest'ordine per input da 20.000 token in su e riferisce che la domanda in fondo può migliorare la qualità nei suoi test. Consideralo uno spunto da verificare sul tuo compito.

**Test di posizione (10 minuti).** Scegli un documento lungo e un dato che conosci. Poni la stessa domanda con il dato vicino all'inizio, a metà e alla fine. Ripeti tre volte ciascuna e annota i successi.

| Posizione del dato | Prova 1 | Prova 2 | Prova 3 |
| --- | --- | --- | --- |
| Inizio | | | |
| Metà | | | |
| Fine | | | |

È una prova tua, sul tuo modello. In questo articolo non pubblichiamo alcun benchmark.

**Modi di fallire:**

- Troncamento silenzioso nelle app di chat, con regole che svaniscono.
- Reinvio di grandi output di strumenti a ogni giro di un agente.
- Funzioni di memoria che aggiungono testo nascosto.

**Quando questo non vale:** Per chat brevi e file piccoli, nulla di tutto ciò conta. E se il provider offre il riassunto lato server dei turni vecchi, capisci come funziona prima di costruire il tuo. Per le sessioni di programmazione, come file di progetto e sessioni usano la finestra è spiegato nella nostra [guida a Claude Code](@guide:claude-code).

## Punti chiave
- La finestra di contesto è il massimo di token che un modello gestisce in una volta, input e output insieme.
- Istruzioni, cronologia, file, risultati degli strumenti e risposta condividono lo stesso spazio.
- Le chat lunghe possono peggiorare prima di raggiungere il limite: tienile mirate.
- Riassunti, chat nuove, estratti mirati e caching sono i rimedi principali.
- Le dimensioni delle finestre cambiano spesso: consulta la documentazione del tuo modello.

La nostra [checklist gratuita sulla finestra di contesto](@res:context) qui sotto ti dà una breve routine da eseguire prima di incollare un documento grande o di proseguire una chat lunga. Per la struttura dei prompt, vedi le nostre [abitudini per i prompt](@guide:prompts).

**Fonti (controllate il 2026-12-06)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Domande frequenti

### La finestra di contesto è la stessa cosa della memoria del modello?

In senso lato è la memoria di lavoro a breve termine del modello per la risposta in corso. Non è un archivio a lungo termine. Le funzioni di memoria di alcune app sono un livello separato che reinserisce fatti salvati nella finestra.

### Una finestra più grande dà sempre risposte migliori?

No. Una finestra più grande permette di includere più materiale, ma input molto lunghi possono essere più lenti, più costosi e talvolta meno affidabili nell'usare i dettagli a metà. Un contesto mirato di solito vince.

### Perché l'IA ha dimenticato la mia prima istruzione?

O la conversazione ha superato la finestra e i messaggi più vecchi sono stati scartati, oppure l'istruzione era sepolta tra molti messaggi successivi. Ripeti le regole chiave e tieni le chat brevi.

### Come controllo quanta finestra ho usato?

Alcune app e API mostrano il consumo. Altrimenti stima con la regola di circa quattro caratteri per token oppure usa il contatore del tuo provider.

### Posso ingrandire la finestra?

Non da solo. È una proprietà del modello e a volte del tuo piano. Puoi usarla in modo più efficiente o scegliere un modello con una finestra più ampia.
