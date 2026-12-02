---
id: mcp
title: Cos'è MCP (Model Context Protocol): guida per principianti
description: MCP è uno standard aperto per collegare le app di IA a strumenti e dati. Scopri client, server, strumenti, risorse, prompt e le basi della sicurezza.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
seo_title: Cos'è MCP in ambito IA: guida per principianti
---

Se segui le notizie sull'IA, avrai visto le lettere **MCP** accanto a parole come "connettori", "integrazioni" e "agenti". MCP sta per **Model Context Protocol**. È uno standard aperto che Anthropic ha introdotto alla fine del 2024 per dare alle applicazioni di IA un modo comune di collegarsi a strumenti e dati. Da allora molte altre aziende e progetti open source hanno aggiunto il supporto.

Se ti chiedi **cos'è MCP**, questa guida lo spiega senza gergo: quale problema risolve, come si incastrano i pezzi, i tre concetti principali, la differenza tra server locali e remoti e le abitudini di sicurezza da avere prima di collegare qualsiasi cosa.

## Il problema che MCP risolve

Un modello linguistico da solo può lavorare soltanto con il testo che gli dai. Per essere utile nel lavoro vero, spesso deve uscire da sé: leggere un file, cercare in un database, controllare un calendario, creare un ticket. Prima di uno standard condiviso, ogni app di IA aveva bisogno di un'integrazione su misura per ogni strumento. Con cinque app e dieci strumenti, potevano servire fino a cinquanta collegamenti separati da costruire e mantenere.

MCP offre una "forma di spina" comune. Uno strumento viene incapsulato una volta sola come **server** MCP e qualsiasi app di IA che parla MCP può usarlo. Un'analogia diffusa è quella della porta universale: invece di un cavo diverso per ogni dispositivo, usi un solo connettore standard.

## L'architettura di base di MCP

MCP ha tre ruoli:

- **Host o app client**: l'applicazione di IA che usi, come un assistente di chat, uno strumento di programmazione o un framework per agenti. Contiene un **client** MCP che dialoga con i server.
- **Server**: un piccolo programma che espone le funzionalità di uno strumento o di una fonte di dati, come un file system, un database, un calendario o un gestore di progetti.
- **Il modello**: decide, in base alla tua richiesta, se usare ciò che i server offrono.

Il flusso è questo:

1. Colleghi (configuri) un server nella tua app di IA.
2. L'app chiede al server che cosa offre.
3. Quando fai una richiesta, il modello può scegliere di richiamare una funzionalità.
4. L'app invia la chiamata al server e restituisce il risultato al modello.
5. Il modello usa il risultato per risponderti.

Molte app ti chiedono di approvare una chiamata prima che venga eseguita. Tieni attivo questo passaggio finché non capisci bene che cosa fa un server.

## I tre concetti fondamentali

I server MCP possono offrire tre tipi di cose:

| Concetto | Che cos'è | Esempio semplice |
| --- | --- | --- |
| **Strumenti** (tools) | Azioni che il modello può chiedere di eseguire | "Crea un evento in calendario", "esegui una query su un database" |
| **Risorse** (resources) | Dati che l'app può leggere come contesto | Un file, un documento, un record di database |
| **Prompt** (prompts) | Modelli di prompt riutilizzabili che l'utente può scegliere | "Riassumi questa relazione in un formato standard" |

Una regola pratica: **gli strumenti fanno cose, le risorse forniscono informazioni, i prompt forniscono punti di partenza.** Un singolo server può offrire solo uno di questi tipi o tutti e tre. Non tutte le app di IA supportano ogni concetto, quindi controlla la documentazione dell'app che usi.

## Server locali e server remoti

I server possono girare in due posti:

- **I server locali** girano sul tuo computer, spesso avviati dalla tua app di IA. Sono comodi per lavorare con i tuoi file o con strumenti locali. Possono avere accesso a tutto ciò che il tuo utente può raggiungere, quindi fai attenzione a che cosa possono toccare.
- **I server remoti** girano su internet, di solito gestiti da un fornitore di servizi. Ti colleghi via rete, spesso con un accesso o una schermata di autorizzazione. Sono comodi per i servizi online, ma ti fidi di quel fornitore per le tue richieste e i tuoi dati.

Nessuno dei due è sicuro per definizione. La domanda giusta è: chi ha scritto questo server, a che cosa può accedere e che cosa fa con i miei dati?

## Che cosa puoi fare con MCP?

Alcuni esempi quotidiani di ciò che un assistente con MCP potrebbe fare, a seconda dei server che colleghi:

- leggere e riassumere file di una cartella scelta
- cercare informazioni in un sito di documentazione
- interrogare un database in sola lettura
- creare o aggiornare attività in uno strumento di gestione progetti
- aiutare un assistente di programmazione a ispezionare un repository

MCP è uno dei modi con cui un [agente di IA](@guide:agents) ottiene mani e occhi. Strumenti come [Claude Code](@guide:claude-code) possono usare server MCP per estendere ciò che sanno fare. Si affianca anche al [RAG](@guide:rag): un server può essere il ponte attraverso cui un assistente recupera i dati rilevanti.

## Sicurezza: la parte da non saltare

Dare a un'IA l'accesso a degli strumenti significa darle il potere di agire, quindi usa la stessa cautela che useresti con qualsiasi software che ha accesso ai tuoi account.

### Applica il privilegio minimo

Dai a ogni server il minimo accesso che gli serve. Preferisci la sola lettura quando possibile. Limita un server di file a una cartella, non a tutto il disco. Usa account o token con permessi ristretti ed evita di collegare un account amministratore principale.

### Fidati solo dei server di cui ti fidi

Un server è codice che può girare sulla tua macchina o gestire i tuoi dati. Installa server solo da fonti che riconosci, leggi quali permessi richiedono e consulta la documentazione aggiornata del progetto. Diffida dei pacchetti sconosciuti con un nome accattivante.

### Fai attenzione alla prompt injection

Il testo che il modello legge può contenere istruzioni nascoste, per esempio in una pagina web, in un'email o in un documento. Si chiama **prompt injection**. Se un assistente legge contenuti non attendibili e ha anche strumenti potenti, un aggressore potrebbe provare a ingannarlo per fargliene fare un uso improprio. Riduci il rischio così:

- tieni attive le richieste di conferma per le azioni delicate
- non combinare contenuti non attendibili con l'accesso a dati privati e con la possibilità di inviarli all'esterno
- controlla che cosa l'assistente intende fare prima di autorizzarlo

### Proteggi i segreti

Tieni chiavi e token fuori dai prompt e dai documenti condivisi. Usa le opzioni di configurazione sicura offerte dall'app o dal server e revoca gli accessi che non usi più.

### Tieni ordine

Disattiva i server che non usi, rivedi ogni tanto l'elenco di quelli collegati e consulta la documentazione aggiornata del fornitore per aggiornamenti e avvisi di sicurezza.

## Un modo sicuro per iniziare

1. Scegli un caso d'uso a basso rischio, come leggere una cartella di appunti non sensibili.
2. Scegli un server da una fonte che riconosci e leggi la sua documentazione.
3. Concedi un accesso in sola lettura e con un perimetro ristretto.
4. Lascia attiva l'approvazione manuale.
5. Prova con dati innocui e osserva che cosa l'assistente chiede di fare.
6. Amplia passo dopo passo solo se ti senti a tuo agio.

## Punti chiave

- MCP è uno standard aperto, introdotto da Anthropic alla fine del 2024, per collegare le app di IA (client) a strumenti e dati (server).
- Sostituisce molte integrazioni su misura con un unico modo comune di collegarsi.
- I server possono offrire strumenti (azioni), risorse (dati) e prompt (modelli).
- I server locali girano sul tuo computer; quelli remoti online. Nessuno dei due è sicuro per definizione.
- Applica il privilegio minimo, fidati solo dei server che conosci, stai attento alla prompt injection e tieni attive le approvazioni.

## Domande frequenti

### MCP è solo per Claude?

No. L'ha introdotto Anthropic, ma è uno standard aperto e altre app e altri strumenti di IA possono supportarlo. Controlla la documentazione di ogni app per vedere che cosa supporta.

### Devo saper programmare per usare MCP?

Non sempre. Molte app permettono di aggiungere server già pronti dalle impostazioni. Costruire un server tuo richiede invece competenze di programmazione.

### Qual è la differenza tra MCP e un'API?

Un'API è un'interfaccia specifica di un singolo servizio. MCP è un protocollo comune che permette alle app di IA di scoprire e usare in modo coerente le funzionalità di molti server, e un server spesso incapsula un'API al suo interno.

### MCP è sicuro?

Il protocollo è un modo di collegare le cose, quindi la sicurezza dipende dai server che scegli, dai permessi che concedi e dalle tue impostazioni. Applica il privilegio minimo e tieni attive le approvazioni.

### Che cos'è la prompt injection?

È quando il testo che l'IA legge, come una pagina web o un'email, contiene istruzioni che cercano di far fare all'IA qualcosa che non hai chiesto. È un buon motivo per essere prudenti con strumenti potenti e contenuti non attendibili.
