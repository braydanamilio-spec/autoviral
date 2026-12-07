---
id: ai-agents-examples
title: Esempi di agenti IA: 3 piccoli utili e 1 da evitare
description: Esempi pratici di agenti IA per le faccende quotidiane, come funziona ciascuno passo per passo e perché un'idea popolare non va mai realizzata.
date: 2026-12-30
publish_at: 2026-12-30T08:00
order: 115
category: agents-tools
tags: agenti IA|esempi|automazione
tagkeys: ai-agents|examples|automation
flow: Scegli una faccenda>Dai gli strumenti>Fissa i limiti>Controlla l'output>Allarga piano
glance: Ideale per=Faccende ripetitive|Rischio principale=Troppa autonomia|Inizia con=Un solo strumento, in sola lettura
anchors: esempi di agenti IA|agenti IA esempi pratici|piccoli agenti IA|agenti IA reali
sources: Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents;;Model Context Protocol|https://modelcontextprotocol.io;;Approvazione umana per le chiamate agli strumenti (documentazione n8n)|https://docs.n8n.io/advanced-ai/human-in-the-loop-tools;;Panoramica di Claude Code|https://code.claude.com/docs/en/overview
related: agents, mcp, agent-skills, mcp-server-tutorial, n8n-tutorial-beginners
level: Principiante
verified: 2026-12-02
value: Una regola per scegliere tra flusso di lavoro e agente, un contratto in sola lettura da copiare con la regola UNKNOWN e un test degli errori sicuri di sé eseguibile in un pomeriggio.
format: story-case
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Quale delle tue faccende settimanali potrebbe prendersi in carico oggi un agente IA, e quale ti pentiresti di avergli affidato? La maggior parte degli **esempi di agenti IA** online risponde solo alla prima metà. Questo articolo risponde a entrambe, con uno scenario e poi un'analisi semplice del perché finisce così.

Se vuoi prima le definizioni, leggi la nostra [guida agli agenti IA in parole semplici](@guide:agents) e torna qui. In breve, seguendo l'articolo tecnico di Anthropic su [come costruire agenti efficaci](https://www.anthropic.com/research/building-effective-agents): i flussi di lavoro seguono percorsi scritti in anticipo, mentre gli agenti decidono da sé i propri passi. Lo stesso articolo consiglia di partire dalla cosa più semplice che funziona e di aggiungere autonomia solo quando aiuta chiaramente.

## Lo scenario (illustrativo)

Questo è un caso inventato, non qualcosa che abbiamo misurato. La titolare di un piccolo studio di design, chiamiamola Mara, ha quattro idee per un agente:

1. Ordinare le ricevute della settimana in un foglio di calcolo.
2. Trasformare appunti sparsi di riunione in un elenco di attività.
3. Controllare una cartella di bozze in cerca di link rotti.
4. Rispondere da solo a ogni email in arrivo dai clienti.

Tre di queste fanno buoni piccoli agenti. Una non va mai realizzata nel modo in cui lei la immagina. Tutto quello che segue è l'analisi di questa divisione, più ciò che puoi copiare.

## Analisi 1: che cosa hanno in comune le tre idee buone

Metti le quattro idee una accanto all'altra e lo schema si vede facilmente.

| Idea | Input | Rischio se sbaglia | Verdetto |
| --- | --- | --- | --- |
| Ordina ricevute | File che controlli tu | Numero sbagliato in un foglio | Buon primo agente |
| Appunti in attività | Il tuo testo | Attività persa o inventata | Buono, con citazioni della fonte |
| Controllo link | Le tue bozze | Tempo sprecato | Buono, resta in sola lettura |
| Risposta automatica ai clienti | Messaggi dall'esterno | Fiducia persa, dati trapelati | Salta, solo bozze |

Ogni agente che passa ha le stesse quattro parti: un obiettivo in una frase semplice, un breve elenco di strumenti, limiti su ciò che può toccare e un punto di controllo umano prima di qualsiasi cosa irreversibile. Le tre idee sicure, inoltre, leggono materiale tuo e scrivono in un posto che guarderai prima di chiunque altro.

## Analisi 2: come si costruisce ciascun agente sicuro

**Ordina ricevute.** Legge ogni file di una cartella dedicata, estrae data, fornitore, importo e una categoria suggerita, e scrive una riga per ricevuta. Dagli accesso solo a quella cartella, un insieme fisso di colonne e una colonna "da controllare" che compila ogni volta che un campo non è chiaro. Va in crisi con foto sfocate, valute insolite e totali che includono la mancia, perché il modello può tirare a indovinare invece di ammettere il dubbio. La soluzione è una regola: se un valore non si legge, scrivi UNKNOWN e non stimare mai. Il nostro pezzo sulle [allucinazioni dell'IA](@guide:hallucination) spiega perché questa regola conta.

**Appunti in attività.** Trasforma una trascrizione in azioni da fare, con responsabile e scadenza solo quando sono stati detti davvero. È un buon primo agente perché l'input è testo che hai già e l'output si controlla facilmente sulla fonte. Fagli citare la frase da cui nasce ogni attività, segnare i responsabili non detti come "non indicato" e, all'inizio, incolla tu le attività ai colleghi. Per le trascrizioni lunghe, la guida alla [finestra di contesto](@guide:context) spiega quando dividere l'input.

**Controllo di link e file.** Apre una cartella di bozze, trova ogni link, verifica se risponde e segnala quelli rotti. Strumenti come [Claude Code](@guide:claude-code) sono fatti per questo ciclo di leggere, eseguire e riferire, e la [panoramica ufficiale di Claude Code](https://code.claude.com/docs/en/overview) descrive come lavora con file e comandi sul tuo computer. Questo insegna l'idea di sicurezza principale: parti in sola lettura. Fagli prima solo riferire, poi proporre modifiche, e rivedi le differenze (diff) prima di accettare qualsiasi cosa.

## Analisi 3: perché la quarta idea fallisce

Un agente che legge ogni messaggio dei clienti e risponde da solo unisce in una volta le tre proprietà più rischiose:

- **Azioni irreversibili**: un'email inviata non si può ritirare.
- **Input aperto**: i clienti possono scrivere qualsiasi cosa, compreso un testo che cerca di pilotare il modello.
- **Posta in gioco alta**: un prezzo, una promessa o un tono sbagliati possono rovinare un rapporto.

La prompt injection è un problema reale ogni volta che un agente legge testo non attendibile e può agire in base a esso. La nostra guida a [usare l'IA in sicurezza](@guide:safety) ne parla. Il progetto migliore prepara le risposte nella cartella delle bozze, segnala i messaggi urgenti e aspetta che sia tu a premere invia. La documentazione di n8n descrive questo schema come [revisione umana delle chiamate agli strumenti dell'IA](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools): una persona approva o nega una specifica chiamata, tramite canali come Slack, Gmail o Telegram, prima che venga eseguita.

## Approfondimento: flusso di lavoro o agente, e un contratto da incollare

La maggior parte delle faccende non ha bisogno di un agente a briglia sciolta. Usa questa regola pratica, che segue la distinzione dell'articolo di Anthropic.

| Se i passi sono... | Costruisci... | Perché |
| --- | --- | --- |
| Sempre nello stesso ordine (leggi file, estrai, scrivi riga) | Un flusso fisso con dentro una sola chiamata al modello | Più economico, ripetibile, facile da correggere |
| Stesso obiettivo, ma il percorso dipende da ciò che trova | Un agente con pochi strumenti e un tetto di passi | La flessibilità vale il costo e la variabilità in più |
| Tocca denaro, clienti o cancellazioni | Un flusso o un agente che fa solo bozze, più un passaggio di approvazione | Un'azione sbagliata non si annulla |

Ecco un contratto riutilizzabile per l'ordina ricevute. Incollalo come prompt di sistema e cambia le parti tra parentesi angolari.

```text
Obiettivo: leggi ogni ricevuta in <CARTELLA> e produci una riga CSV.
Colonne: date (AAAA-MM-GG), vendor, total, currency, category, needs_review.
Regole:
- Usa solo il contenuto dei file. Non stimare e non dedurre mai.
- Se un valore è illeggibile o manca, scrivi UNKNOWN e imposta needs_review=yes.
- Non spostare, rinominare o cancellare alcun file.
- Fermati dopo <20> file e riferisci quante righe hai scritto.
```

Insidie che si ripresentano continuamente:

- **Nessun tetto di passi.** Un agente che gira in tondo su uno strumento che fallisce può bruciare tempo e utilizzo a pagamento. Fissa un numero massimo di passi.
- **Strumenti ampi "per sicurezza".** Ogni strumento in più è superficie d'attacco in più.
- **Fidarsi della riga di riepilogo.** "Tutto fatto" è un'affermazione, non una prova. Controlla a campione le righe sugli originali.
- **Testo non attendibile accanto a strumenti potenti.** Email, pagine web e documenti condivisi possono contenere istruzioni rivolte al modello. Non mettere mai contenuti che non controlli nello stesso agente che ha uno strumento per inviare, cancellare o pagare.

**Quando questo non vale:** Se un compito è puramente deterministico, come rinominare file secondo uno schema fisso, uno script normale è più sicuro di qualsiasi agente. E in ambiti regolamentati come buste paga o cartelle cliniche, la politica della tua organizzazione viene prima di qualsiasi suggerimento qui.

## Dare gli strumenti a un agente

Gli agenti diventano più utili quando possono raggiungere sistemi reali, e gli standard aiutano. Il [Model Context Protocol](https://modelcontextprotocol.io) è uno standard aperto per collegare le app di IA a strumenti e dati; la nostra spiegazione di [MCP](@guide:mcp) mostra come i server espongono le azioni, e il [tutorial sul server MCP](@guide:mcp-server-tutorial) ti accompagna nel costruirne uno. Se preferisci un editor visuale, [n8n per principianti](@guide:n8n-tutorial-beginners) collega un modello alle app con poco codice. Qualunque strada scegli:

1. Concedi l'accesso minimo necessario, idealmente in sola lettura.
2. Usa un account o un token separato con permessi ristretti.
3. Registra ogni azione, così puoi vedere che cosa è successo.
4. Mantieni un'approvazione umana prima di tutto ciò che invia, cancella o paga.

Elenchi di strumenti e funzioni cambiano spesso, quindi controlla la documentazione aggiornata di ogni prodotto prima di contare su una capacità.

## Testa prima di fidarti

Fai girare l'agente dieci volte su esempi veri di cui conosci già le risposte. Conta quante volte ha avuto ragione, quante ha detto "non sono sicuro" e quante ha sbagliato con sicurezza. È l'ultimo numero quello che conta: un solo totale sbagliato detto con sicurezza fa più danni di dieci celle onestamente segnate UNKNOWN. Annota anche quanto ti costa la supervisione. Un agente che ti fa risparmiare dieci minuti ma richiede dieci minuti di controllo non è ancora un guadagno. Per trasformare un obiettivo vago in istruzioni precise aiuta la [guida a scrivere prompt](@guide:prompts); è il grosso del lavoro in un buon agente.

Vuoi progettare il tuo? Prendi la nostra [checklist gratuita per progettare un agente](@res:agents) e passa in rassegna obiettivo, strumenti, limiti e punti di controllo prima di costruire qualsiasi cosa.

## Punti chiave

- I buoni piccoli agenti hanno un obiettivo chiaro, pochi strumenti e limiti fermi.
- Parti in sola lettura, poi consenti le bozze, poi le azioni, in quest'ordine.
- Mantieni un'approvazione umana prima di inviare, cancellare o pagare.
- Chiedi all'agente di dire "sconosciuto" invece di indovinare, e verifica sulle fonti.
- Evita risposte del tutto autonome a messaggi esterni; fai preparare bozze e rivedile.
- Misura gli errori commessi con sicurezza, non solo l'accuratezza media.

## Domande frequenti

### Quali sono alcuni esempi semplici di agenti IA?

Esempi semplici sono un ordina ricevute che compila un foglio di calcolo, uno strumento che trasforma gli appunti di riunione in attività con le fonti citate e un controllore che trova i link rotti in una cartella di bozze. Ognuno ha un obiettivo, un accesso limitato e un modo facile di verificare il risultato.

### Un chatbot è la stessa cosa di un agente IA?

Non proprio. Un chatbot risponde a un prompt, mentre un agente può compiere più passi verso un obiettivo, usare strumenti e reagire ai risultati. Molti prodotti mescolano le due cose, quindi guarda se il sistema può agire da solo, non solo parlare.

### Posso costruire un agente IA senza programmare?

Spesso sì. Strumenti di automazione visuale come n8n permettono di collegare un modello alle app e aggiungere passaggi di approvazione con poco o nessun codice. Per lavori più flessibili potresti voler imparare un po' di scripting, ma si impara molto anche con gli strumenti senza codice.

### È sicuro usare agenti IA con i miei account?

Può esserlo, se limiti ciò che possono raggiungere. Usa permessi ristretti, token separati, accesso in sola lettura dove possibile e approvazione umana per le azioni delicate. Non dare mai a un agente il tuo accesso da amministratore principale.

### Quale agente IA dovrebbe costruire per primo un principiante?

Scegli una faccenda in sola lettura su file che controlli, come riassumere appunti in attività o elencare link rotti. L'input è tuo, l'output si controlla facilmente e un errore costa poco. Aggiungi potere solo dopo che si è dimostrato affidabile.
