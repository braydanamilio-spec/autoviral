---
id: caching
title: Prompt caching spiegato: paga meno il testo ripetuto
description: Come il prompt caching permette ai provider di IA di riutilizzare l'input ripetuto, riducendo costi e latenza, e come strutturare i prompt.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
---

Se sviluppi con le API di IA, o usi strumenti costruiti su di esse, noterai che la maggior parte delle richieste ripete lo stesso grosso blocco di testo: istruzioni lunghe, una guida di stile, il riassunto di un codebase, un documento di riferimento. Paghi per elaborare quel testo identico ancora e ancora. Il **prompt caching** è una funzione offerta da diversi provider per riutilizzare la parte ripetuta invece di ricalcolarla, e può ridurre sia i costi sia i tempi di attesa.

Questa guida spiega l'idea senza dare per scontato che tu sia uno sviluppatore, poi mostra cosa cambia se lo sei.

## Il problema che il caching risolve

Un modello linguistico legge tutto il suo input a ogni richiesta. Immagina un bot di assistenza le cui istruzioni sono lunghe 6.000 token, seguite da una domanda del cliente di 50 token. Senza caching, per ciascuna delle mille domande giornaliere il modello elabora circa 6.050 token, e il 99 per cento è identico ogni volta.

Questa ripetizione costa denaro, perché l'input viene fatturato a [token](@guide:tokens), e costa tempo, perché elaborare un input lungo richiede più tempo di uno breve.

## Cosa fa davvero il prompt caching

Quando il provider elabora il tuo prompt, costruisce una rappresentazione interna di quel testo. Con il caching, il provider può **conservare per breve tempo lo stato elaborato dell'inizio del tuo prompt**. Se la richiesta successiva comincia con esattamente lo stesso testo, il provider carica lo stato memorizzato invece di ricalcolarlo ed elabora solo la parte nuova.

Punti chiave:

- La corrispondenza deve riguardare l'**inizio** del prompt e deve essere **identica**, carattere per carattere. Si parla di corrispondenza sul prefisso (prefix match).
- Lo stato memorizzato è temporaneo. I provider lo tengono per un tempo limitato, spesso pochi minuti, e rinnovano la scadenza quando viene riutilizzato. Le durate esatte variano e possono essere configurabili, quindi leggi la documentazione.
- La risposta che ottieni è dello stesso tipo di quella che avresti senza caching. Il caching è un'ottimizzazione del modo in cui l'input viene elaborato, non una modifica del comportamento del modello.

## Come funzionano di solito i prezzi

I dettagli sui prezzi cambiano, quindi considera questo come uno schema generale e verifica le cifre nella pagina dei prezzi del tuo provider.

- La documentazione di Anthropic descrive un **sovrapprezzo per la scrittura** di un prefisso del prompt nella cache e un prezzo **molto più basso per la lettura**. Le letture dalla cache costano una piccola frazione del normale prezzo di input.
- OpenAI applica il caching in automatico sui modelli supportati per prompt abbastanza lunghi e riconosce uno sconto sulla parte di input memorizzata.
- Google offre il context caching per Gemini, con regole proprie per la conservazione e i prezzi.

Poiché la scrittura può costare un po' di più, il caching conviene quando lo stesso prefisso viene riutilizzato più volte entro la durata della cache. Per un prompt che invii una volta sola, non serve.

## Quando conviene

Buoni candidati:

1. **System prompt lunghi** condivisi da tutti gli utenti, come regole, guide di tono e descrizioni degli strumenti.
2. **Documenti di riferimento** su cui si pongono molte domande: un manuale, un contratto, un articolo scientifico.
3. **Esempi few-shot**, cioè gli input e output di esempio che inserisci per insegnare un formato.
4. **Conversazioni multi-turno e agenti**, in cui la parte iniziale della conversazione viene ripetuta a ogni turno.
5. **Grandi codebase o basi di conoscenza** forniti come contesto a un assistente di programmazione.

Candidati poco adatti: prompt brevi, prompt che cambiano completamente a ogni richiesta e lavori una tantum.

## Come strutturare i prompt per il caching

Poiché si può riutilizzare solo un **prefisso** identico, l'ordine conta.

**Metti prima il contenuto stabile e per ultimo quello che cambia.**

```
[ stabile ] istruzioni di sistema
[ stabile ] documenti di riferimento
[ stabile ] esempi
[ variabile ] la domanda attuale dell'utente
```

Errori comuni che rompono la cache:

- Mettere in cima al prompt un timestamp, il nome dell'utente o un ID casuale.
- Cambiare l'ordine di esempi o strumenti tra una richiesta e l'altra.
- Fare piccole modifiche alle istruzioni, che cambiano il prefisso e creano una nuova voce di cache.
- Inserire un elemento variabile a metà e aspettarsi che il testo successivo venga riutilizzato. Tutto ciò che viene dopo la prima differenza viene ricalcolato.

## Lunghezza minima e altri limiti

I provider richiedono di solito una lunghezza minima del prompt perché il caching si applichi, e questo minimo cambia secondo il provider e il modello. I prompt molto brevi semplicemente non vengono memorizzati. I provider limitano anche quanti punti di cache distinti puoi indicare e quanto a lungo vivono le voci. Controlla sempre la documentazione aggiornata del modello che usi, perché questi dettagli cambiano spesso.

## Il caching negli strumenti che già usi

Non devi chiamare un'API per trarne vantaggio. Molti assistenti di programmazione e strumenti basati su chat usano il caching dietro le quinte, così le conversazioni lunghe e i grandi contesti di progetto restano sostenibili e reattivi. Anche in questo caso le tue abitudini contano: tenere una descrizione stabile del progetto all'inizio del contesto ed evitare modifiche inutili aiuta quei sistemi a riutilizzare ciò che hanno già elaborato. Se usi un assistente come Claude Code, la nostra [guida per principianti](@guide:claude-code) spiega come si inseriscono i file di progetto e le sessioni.

## Il caching a confronto con altri modi di risparmiare

| Tecnica | Cosa fa risparmiare | Compromesso |
| --- | --- | --- |
| Prompt caching | Costo e tempo dell'input ripetuto | Richiede prefissi stabili, memorizzazione temporanea |
| Prompt più brevi | Token di ogni tipo | Meno dettagli per il modello |
| Modelli più piccoli | Prezzo per token | Può ridurre la qualità nei compiti difficili |
| [RAG](@guide:rag) | Evita di inviare interi documenti | Richiede un sistema di recupero |
| Riassumere la cronologia | Token nelle chat lunghe | Si perde qualche dettaglio |

Questi approcci si combinano bene. Un'architettura frequente prevede un system prompt in cache, il recupero dei documenti rilevanti e un breve riassunto dei turni precedenti.

## Come verificare che funzioni

Se usi un'API, leggi le informazioni di utilizzo restituite con ogni risposta. I provider riportano quanti token di input sono stati scritti nella cache, letti dalla cache ed elaborati normalmente. Se il valore delle "letture" resta a zero quando ti aspetti dei riscontri, probabilmente il prefisso cambia tra una richiesta e l'altra, oppure il prompt è più corto del minimo.

## Punti chiave da ricordare

- Il prompt caching riutilizza la forma elaborata di un prefisso di prompt identico.
- Riduce costo e latenza per i contenuti ripetuti, non per i prompt una tantum.
- Metti prima il contenuto stabile e per ultimo quello variabile.
- Non fidarti di prezzi o limiti di tempo esatti letti in un articolo: consulta la documentazione aggiornata del provider.
- Verifica con i report di utilizzo che i riscontri nella cache avvengano davvero.

Scarica qui sotto la checklist gratuita per controllare i tuoi prompt prima di metterli in produzione.

## Domande frequenti

### Il prompt caching cambia le risposte che ottengo?

No. Cambia il modo in cui l'input viene elaborato e fatturato, non ciò che viene chiesto al modello. La qualità dell'output non dovrebbe esserne influenzata.

### Quanto dura un prompt in cache?

Dipende dal provider e dalle impostazioni. Molte cache durano alcuni minuti e vengono rinnovate a ogni uso, e alcuni provider offrono opzioni più lunghe. Controlla la documentazione per le cifre esatte.

### Devo essere uno sviluppatore per usarlo?

Il controllo diretto richiede l'accesso alle API. Chi non sviluppa ne beneficia indirettamente, perché molti prodotti di IA usano il caching al loro interno.

### Il caching significa che il modello si ricorda di me?

No. Il caching è un'ottimizzazione temporanea delle prestazioni su testo identico. Non è una memoria di te o delle tue chat passate.

### Cosa impedisce un riscontro nella cache?

Qualsiasi modifica nel prefisso: formulazione diversa, contenuti riordinati, un nuovo timestamp, un modello o un elenco di strumenti diverso. Mantieni stabile l'inizio del prompt.
