---
id: agents
title: Agenti IA: cosa sono e come funzionano davvero
description: Cosa sono gli agenti IA, come funziona il ciclo con gli strumenti, dove aiutano, dove sbagliano e come costruire in sicurezza un primo agente.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
---

"Agente di IA" è uno dei termini più abusati della tecnologia di oggi. I fornitori lo applicano a tutto, da un chatbot con un nome altisonante a software capaci di navigare sul web, modificare file ed eseguire programmi. Questa guida mette ordine: una definizione pratica, un quadro chiaro di come funzionano gli **agenti IA**, uno sguardo onesto ai loro limiti e un modo sicuro per cominciare.

## Una definizione pratica

Un chatbot risponde a un messaggio. Un **agente di IA** persegue un obiettivo attraverso più passaggi. Decide cosa fare dopo, usa **strumenti** per agire sul mondo, guarda i risultati e va avanti finché ritiene di aver raggiunto l'obiettivo oppure ha bisogno di aiuto.

Gli ingredienti essenziali:

1. **Un modello** che ragiona e decide, come un modello linguistico di grandi dimensioni.
2. **Strumenti** che il modello può chiamare: ricerca web, calcolatrice, query a un database, editor di file, esecutore di codice, funzione per preparare una bozza di email.
3. **Un ciclo** che restituisce i risultati degli strumenti al modello perché scelga il passo successivo.
4. **Un obiettivo e delle istruzioni** che definiscono cosa significa riuscire e cosa è vietato.

Non c'è nulla di mistico. Le linee guida di ingegneria di Anthropic sull'argomento, molto lette, tracciano una distinzione utile tra **workflow**, in cui i passaggi sono fissati dal codice, e **agenti**, in cui è il modello a dirigere i propri passi. Molti prodotti reali sono workflow, e spesso è la scelta migliore.

## Il ciclo dell'agente

```
obiettivo -> il modello ragiona -> sceglie uno strumento -> lo strumento gira -> risultato restituito
              ^                                                                       |
              +---------------------- si ripete finché ha finito --------------------+
```

Un esempio concreto: chiedi a un agente "Trova le tre cartucce per stampante più economiche compatibili con il modello X e mettile in un foglio di calcolo."

1. Il modello decide di cercare sul web.
2. Legge i risultati e decide che gli serve una pagina di compatibilità.
3. Apre la pagina, estrae i codici dei componenti, cerca i prezzi.
4. Chiama uno strumento per fogli di calcolo per scrivere le righe.
5. Controlla il proprio lavoro e riferisce con le fonti.

A ogni passaggio il modello vede l'intera cronologia, ed è per questo che gli agenti consumano molti [token](@guide:tokens) e richiedono un'attenta [gestione del contesto](@guide:context).

## Come funzionano gli strumenti

Uno strumento è una funzione che il modello può richiedere. Lo descrivi con un nome, una breve descrizione e gli input che accetta. Il modello non esegue lo strumento da sé: produce una richiesta strutturata, il tuo software esegue lo strumento e il risultato torna al modello sotto forma di testo. Progettare bene gli strumenti pesa molto sulla qualità dell'agente: nomi chiari, descrizioni chiare, azioni piccole e mirate e messaggi di errore utili.

Molti strumenti possono essere collegati tramite standard aperti come il **Model Context Protocol (MCP)**, che definisce un modo comune per far dialogare le applicazioni di IA con strumenti e fonti di dati esterni. Non serve conoscerne i dettagli per beneficiare degli strumenti che lo supportano.

## Dove gli agenti aiutano

Gli agenti danno il meglio quando un compito è **a più passaggi, dal percorso incerto e verificabile**:

- Compiti di programmazione: leggere un codebase, fare una modifica, eseguire i test, correggere i fallimenti.
- Ricerca: raccogliere fonti, confrontarle, preparare un riassunto con i link.
- Lavori sui dati: ripulire file, unire fogli, produrre report.
- Operatività: smistare ticket, preparare risposte da far approvare a una persona.

Funzionano meglio quando il risultato può essere verificato da test, regole o un revisore umano.

## Dove gli agenti faticano

- **Errori che si accumulano.** Un piccolo sbaglio iniziale può deviare i passaggi successivi. Catene più lunghe offrono più occasioni di uscire di strada.
- **Costi e tempi.** Molti passaggi e chiamate a strumenti significano molti token e risultati più lenti di una singola risposta.
- **Troppa sicurezza di sé.** I modelli possono dichiarare di aver avuto successo senza una verifica adeguata.
- **Obiettivi poco chiari.** "Migliora il nostro marketing" non è un compito che un agente possa portare a termine. "Scrivi tre oggetti email sotto i 50 caratteri per questo annuncio" lo è.
- **Azioni rischiose.** Cancellare dati, inviare messaggi o spendere denaro non dovrebbe avvenire senza approvazione.
- **Prompt injection.** Se un agente legge pagine web o email, un testo nascosto al loro interno può provare a dargli nuove istruzioni. Tratta i contenuti esterni come dati, non come comandi, e limita ciò che l'agente può fare.

## Workflow o agente? Una guida rapida alla scelta

| Situazione | Cosa usare |
| --- | --- |
| I passaggi sono sempre gli stessi | Un workflow fisso, magari con una chiamata al modello per passaggio |
| I passaggi dipendono da ciò che si trova lungo la strada | Un agente |
| Una domanda, una risposta | Un semplice prompt, nessun agente |
| Le risposte devono venire dai tuoi documenti | [RAG](@guide:rag), eventualmente come strumento di un agente |
| Azioni ad alto rischio | Approvazione umana a ogni passaggio rischioso |

Parti dal progetto più semplice che funziona. Aggiungi autonomia solo quando ne vale il costo.

## Progettare un primo agente sicuro

1. **Scegli un lavoro ristretto** con una fine chiara: "riassumi ogni mattina in una tabella i nuovi ticket di assistenza."
2. **Dagli prima strumenti di sola lettura.** Cerca, leggi ed elenca prima di scrivere, inviare o cancellare.
3. **Scrivi istruzioni esplicite**: l'obiettivo, gli strumenti consentiti, cosa fare nei casi dubbi e quando fermarsi a chiedere a una persona.
4. **Fissa dei limiti**: un numero massimo di passaggi, un budget di token e un timeout.
5. **Richiedi l'approvazione** per tutto ciò che è irreversibile.
6. **Registra tutto** per poter rivedere cosa ha fatto l'agente e perché.
7. **Prova con esempi reali** e mantieni un piccolo insieme di valutazione. Monitora successi, costi e tipi di fallimento.
8. **Migliora strumenti e istruzioni** prima di ricorrere a un modello più grande.

## Sistemi multi-agente

Alcuni sistemi usano più agenti, per esempio uno che pianifica, uno che fa ricerca e uno che rivede. Può aiutare con compiti grandi, ma aggiunge costi e complessità, e gli errori di coordinamento diventano nuovi punti di rottura. Prova prima con un singolo agente ben progettato.

## Esempi quotidiani che forse usi già

Gli assistenti di programmazione che modificano file ed eseguono test, le modalità di ricerca nelle app di chat che navigano e compilano report e gli strumenti di workflow che richiamano modelli dentro le automazioni sono tutti simili ad agenti. Se vuoi provare un agente di programmazione in prima persona, leggi la nostra [guida a Claude Code per principianti](@guide:claude-code).

## Punti chiave da ricordare

- Un agente è un modello più strumenti più un ciclo, orientati a un obiettivo.
- I workflow fissi sono spesso più semplici e affidabili degli agenti aperti.
- Gli agenti rendono al meglio nei compiti a più passaggi e verificabili.
- Rischi: errori che si accumulano, costi, azioni rischiose e prompt injection.
- Parti in piccolo, in sola lettura, con registri, limiti e approvazione umana.

Usa qui sotto la checklist gratuita sul design degli agenti prima di costruirne o adottarne uno.

## Domande frequenti

### Un agente di IA è la stessa cosa di un chatbot?

No. Un chatbot risponde ai messaggi. Un agente persegue un obiettivo in più passaggi e usa strumenti per agire. Alcuni chatbot includono funzioni da agente.

### Gli agenti pensano da soli?

Scelgono i passaggi in base al ragionamento del modello su obiettivo e risultati, entro gli strumenti e le regole che fornisci. Non hanno obiettivi propri al di là di quelle istruzioni.

### È sicuro dare a un agente accesso ai miei file o alla mia email?

Solo con cautela. Concedi il minimo accesso necessario, preferisci all'inizio la sola lettura, richiedi approvazione per inviare o cancellare e fai attenzione ai contenuti non attendibili come le pagine web.

### Devo saper programmare per usare un agente?

Non sempre. Molti prodotti includono agenti con interfaccia di chat. Costruirne uno personalizzato richiede di solito codice o uno strumento di automazione no-code.

### Cos'è MCP?

Il Model Context Protocol è uno standard aperto per collegare le applicazioni di IA a strumenti e fonti di dati in modo coerente.
