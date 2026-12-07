---
id: mcp
title: Cos'è MCP (Model Context Protocol): guida a fondo
description: MCP è uno standard aperto che collega le app di IA a strumenti e dati. Parte da un'analogia, mostra lo schema dei pezzi e scende nei dettagli tecnici.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
seo_title: Cos'è MCP in ambito IA: guida per principianti
value: Un server MCP minimo da copiare e incollare, una tabella che abbina ogni minaccia alla sua contromisura in base ai principi di sicurezza della specifica e una checklist da usare prima di installare server di terzi.
verified: 2026-12-02
sources: Introducing the Model Context Protocol (Anthropic, 25 Nov 2024)|https://www.anthropic.com/news/model-context-protocol;;MCP specification|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (official quickstart)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
format: explainer-deep
opening: mistake
---

Il primo errore che si fa con MCP è quasi sempre questo: trovi un server per i file, lo punti all'intera cartella personale, disattivi le richieste di approvazione "per risparmiare clic" e chiedi all'assistente di "mettere un po' d'ordine". Nulla nel protocollo ti ha fermato, perché MCP è l'impianto idraulico, non un sistema di sicurezza. Per evitare questo errore serve un'immagine chiara di che cos'è MCP e di dove sta ciascun pezzo. È ciò che costruisce questa guida, partendo da una sola analogia e arrivando ai dettagli sul filo.

**MCP** sta per **Model Context Protocol**. È uno standard aperto che Anthropic ha [annunciato il 25 novembre 2024](https://www.anthropic.com/news/model-context-protocol) per dare alle applicazioni di IA un modo comune di collegarsi a strumenti e dati. Da allora molte altre aziende e progetti open source ne hanno aggiunto il supporto.

## Un'analogia: la presa universale

Prima di uno standard condiviso, ogni app di IA aveva bisogno di un'integrazione su misura per ogni strumento. Con cinque app e dieci strumenti potevano servire fino a cinquanta collegamenti separati da costruire e mantenere. Pensa a un portatile con una presa diversa per ogni dispositivo che possiedi. MCP è la presa unica standard: incapsuli uno strumento una volta sola come server MCP e qualsiasi app che parla MCP può collegarsi. La [specifica](https://modelcontextprotocol.io/specification/latest) dice che i messaggi sono JSON-RPC 2.0 e che il progetto si è ispirato al Language Server Protocol.

L'analogia ha un limite da ricordare: una presa fa passare dati e nient'altro. Non decide se il dispositivo dall'altra parte sia affidabile.

## Lo schema in parole

```
  TU
   |  chiedi, approvi o neghi
   v
+--------------------------+        +-------------------+
| HOST (l'app di IA)       |        | MODELLO           |
|  +--------------------+  | <----> | decide se usare   |
|  | CLIENT MCP         |  |        | uno strumento     |
|  +---------+----------+  |        +-------------------+
+------------|-------------+
             |  messaggi JSON-RPC 2.0
             |  (locale: stdio  |  remoto: rete)
             v
+--------------------------+
| SERVER MCP               |   espone: strumenti / risorse / prompt
|  incapsula un file       |
|  system, un database,    |
|  un calendario...        |
+--------------------------+
```

Il flusso ha cinque passaggi. Configuri un server nella tua app di IA. L'app chiede al server che cosa offre. Quando fai una richiesta, il modello può scegliere di richiamare una funzionalità. L'app invia la chiamata al server e restituisce il risultato al modello. Il modello usa il risultato per risponderti. Molte app ti chiedono di approvare una chiamata prima che venga eseguita: tieni attivo questo passaggio finché non capisci bene il server.

## Dentro la scatola: le tre cose che un server offre

| Concetto | Che cos'è | Chi lo controlla | Esempio semplice |
| --- | --- | --- | --- |
| **Strumenti** (tools) | Azioni che il modello può chiedere di eseguire | Il modello propone, tu approvi | "Crea un evento in calendario", "esegui una query su un database" |
| **Risorse** (resources) | Dati che l'app può leggere come contesto | L'app o l'utente le seleziona | Un file, un documento, un record di database |
| **Prompt** (prompts) | Modelli di prompt riutilizzabili | L'utente ne sceglie uno | "Riassumi questa relazione in un formato standard" |

Regola pratica: **gli strumenti fanno cose, le risorse forniscono informazioni, i prompt forniscono punti di partenza.** Un server può offrire uno solo dei tre tipi o tutti, e non ogni app supporta ogni concetto, quindi controlla la documentazione dell'app che usi.

I server possono girare in due posti. I **server locali** girano sul tuo computer, spesso avviati dalla tua app, e possono raggiungere tutto ciò che raggiunge il tuo utente. I **server remoti** girano su internet, di solito gestiti da un fornitore, quindi affidi a quel fornitore le tue richieste e i tuoi dati. Nessuno dei due è sicuro per definizione. La domanda giusta è: chi ha scritto questo server, a che cosa può accedere e che cosa fa con i miei dati? In pratica MCP è uno dei modi con cui un [agente di IA](@guide:agents) ottiene mani e occhi, strumenti come [Claude Code](@guide:claude-code) possono usare i server per estendere ciò che sanno fare e un server può essere il ponte attraverso cui un assistente recupera dati, in affiancamento al [RAG](@guide:rag).

## Un server minimo (Python, stdio)

La [guida rapida ufficiale](https://modelcontextprotocol.io/docs/develop/build-server) installa `mcp[cli]` con `uv`, richiede Python 3.10 o superiore e indica di usare l'SDK Python 2.0.0 o successivo. I nomi delle classi dell'SDK sono cambiati tra una versione e l'altra, quindi **controlla la documentazione aggiornata** prima di copiare.

```python
# Schema basato sulla guida rapida ufficiale. I nomi tra virgolette sono segnaposto.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # nome del server mostrato al client

@mcp.tool()
async def word_count(text: str) -> str:
    """Conta le parole di un testo."""   # il modello legge questa descrizione
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # server locale avviato dall'app di IA
```

Due dettagli mostrano come si incastrano i pezzi. La docstring diventa la descrizione dello strumento che il modello legge e che entra nel suo [contesto](@guide:context), ed è per questo che la specifica tratta le descrizioni come input non fidato proveniente da server non fidati. E la guida rapida avverte che un server stdio non deve mai scrivere su stdout (quindi niente `print()`), perché corrompe i messaggi JSON-RPC: scrivi i log su stderr.

## Dove l'analogia si rompe: la sicurezza sotto il cofano

I [principi di sicurezza](https://modelcontextprotocol.io/specification/latest) della specifica dicono che gli utenti devono dare il consenso prima che i dati vengano condivisi o che uno strumento venga invocato, che gli strumenti rappresentano esecuzione di codice arbitrario e che le descrizioni degli strumenti vanno considerate non fidate, a meno che il server non sia attendibile. Il protocollo non può imporlo: devono farlo l'host e tu. Le abitudini generali sono nella guida sull'[uso sicuro dell'IA](@guide:safety).

| Rischio | Esempio | Contromisura |
| --- | --- | --- |
| Perimetro troppo ampio | Server di file puntato sull'intero disco | Una cartella, sola lettura |
| Testo di strumento non fidato | Una descrizione o un risultato con istruzioni nascoste | Solo fonti fidate, approvazioni sempre attive |
| Prompt injection tramite i contenuti | Una pagina web che l'assistente legge | Non combinare input non fidato, dati privati e strumenti che inviano all'esterno |
| Autonomia eccessiva | Uno strumento che può cancellare o pagare | Separare strumenti di lettura e scrittura, richiedere conferma |
| Segreti trapelati | Un token in una configurazione che condividi | Variabili d'ambiente, token ristretti e di breve durata |

La **prompt injection** è il testo che il modello legge, in una pagina web, in un'email o in un documento, e che contiene istruzioni per fargli fare qualcosa che non hai chiesto. Questi rischi corrispondono a voci come Prompt Injection ed Excessive Agency della [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

Prima di installare un server di terzi rispondi a cinque domande: chi lo mantiene e puoi leggerne il codice sorgente; quali permessi o ambiti esatti richiede; se gira in locale con i tuoi diritti di utente o da remoto con i tuoi dati che escono dalla macchina; se puoi partire con un account usa e getta e un accesso in sola lettura; e se sai come rimuoverlo e revocarne il token. Poi parti in piccolo: un caso d'uso a basso rischio, come una cartella di appunti non sensibili, sola lettura, approvazione manuale attiva, dati innocui di prova, e allarga passo dopo passo.

**Quando questo non vale:** se usi solo i connettori integrati di un'app ospitata con una policy gestita da un amministratore, buona parte di questo viene gestita per te, anche se l'idea del privilegio minimo resta valida. E per un compito una tantum, un semplice script o una chiamata API può essere più comodo di MCP.

Stai per dare degli strumenti a un assistente? Scarica la nostra [checklist gratuita per progettare un agente](@res:agents) e ripassa obiettivo, strumenti, limiti e punti di revisione prima di collegare qualsiasi cosa.

## Punti chiave

- MCP è uno standard aperto, introdotto da Anthropic nel novembre 2024, per collegare le app di IA (client) a strumenti e dati (server).
- Sostituisce molte integrazioni su misura con un unico modo comune di collegarsi.
- I server possono offrire strumenti (azioni), risorse (dati) e prompt (modelli).
- I server locali girano sul tuo computer; quelli remoti online. Nessuno dei due è sicuro per definizione.
- Applica il privilegio minimo, fidati solo dei server che conosci, stai attento alla prompt injection e tieni attive le approvazioni.

**Fonti (controllate il 2026-12-02)**

- [Introducing the Model Context Protocol, Anthropic, 25 novembre 2024](https://www.anthropic.com/news/model-context-protocol)
- [Specifica di MCP](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, guida rapida ufficiale](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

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
