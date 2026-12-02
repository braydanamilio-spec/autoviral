---
id: mcp-server-tutorial
title: Tutorial server MCP per principianti: il primo tool
description: Tutorial server MCP per principianti: crea un piccolo tool sicuro in Python, collegalo a un assistente e capisci cosa succede a ogni passaggio.
date: 2026-12-21
publish_at: 2026-12-21T08:00
order: 106
category: agents-tools
tags: server MCP|tutorial|strumenti per agenti
tagkeys: mcp-server|tutorial|tools
flow: Scegli un compito piccolo>Scrivi il tool>Avvia il server>Collega l'assistente>Prova e limita i permessi
glance: Cosa costruisci=un server con un solo tool in sola lettura|Serve=Python e un client MCP|Regola d'oro=permessi minimi e niente output su stdout
anchors: server MCP|tutorial server MCP|creare un server MCP|server MCP per principianti|primo tool MCP
sources: Cos'è MCP (documentazione ufficiale)|https://modelcontextprotocol.io/docs/getting-started/intro;;Costruire un server MCP (documentazione ufficiale)|https://modelcontextprotocol.io/docs/develop/build-server;;SDK Python ufficiale per MCP|https://github.com/modelcontextprotocol/python-sdk
related: mcp, agents, safety, claude-code
level: Intermedio
value: A read-only MCP tool pattern that hard-codes its path, plus a decision table for what a first tool should and should not be allowed to do and a pre-install security checklist for third-party servers.
verified: 2026-12-02
---

Elena ha un assistente di IA che le scrive ottime email, ma ogni mattina deve copiare e incollare a mano lo stesso elenco di promemoria da un file di testo. Un giorno decide di fare una prova minuscola: dare all'assistente **un solo strumento**, che legge quel file e basta. Non può modificarlo, non può cancellarlo, non può uscire dalla sua cartella. Alla prima richiesta "cosa devo fare oggi?" l'assistente chiama lo strumento da solo, legge il file e risponde. È la prima volta che Elena capisce cosa significa davvero MCP.

Questo **tutorial sul server MCP per principianti** segue la stessa idea: costruire un server piccolo, sicuro e comprensibile, e osservarne ogni passaggio. Non serve essere sviluppatori esperti, ma ti aiuta conoscere un po' di Python e il terminale. Alla fine saprai cosa fa un server MCP, come si scrive un tool, come lo collegheresti a un assistente e quali precauzioni prendere.

## Che cos'è un server MCP, in breve

MCP, Model Context Protocol, è uno standard aperto per collegare applicazioni di IA a sistemi esterni, come file, database e strumenti. La [documentazione ufficiale](https://modelcontextprotocol.io/docs/getting-started/intro) lo paragona a una porta USB-C per le applicazioni di IA: un modo standard per collegare un assistente a ciò che sta fuori dalla chat. Se vuoi il quadro generale prima di procedere, leggi [cos'è MCP](@guide:mcp).

I ruoli sono tre:

- **Host o client:** l'applicazione di IA che parla con l'utente, per esempio un assistente desktop o un editor di codice compatibile.
- **Server MCP:** un programma che espone capacità all'host.
- **Capacità:** secondo la documentazione, un server può offrire *risorse* (dati simili a file), *tool* (funzioni che il modello può chiamare, con approvazione dell'utente) e *prompt* (modelli di richiesta già pronti).

In questo tutorial ci concentriamo su una sola capacità: un tool. È il caso più semplice e il più istruttivo, perché mostra come un [agente](@guide:agents) passa dal parlare al fare.

## Prima di iniziare: scegli un compito piccolo e sicuro

Il miglior primo tool è noioso. Ecco criteri utili:

- **Sola lettura.** Meglio leggere che scrivere.
- **Un solo scopo.** Per esempio "leggi il file dei promemoria" o "converti un'unità di misura".
- **Dati non sensibili.** Niente password, niente documenti riservati.
- **Risultato facile da controllare.** Così capisci subito se funziona.

Evita, per una prima prova, tool che inviano email, cancellano file o eseguono comandi. Ne parliamo nella sezione sulla sicurezza.

## Passo per passo: il tuo primo server

Il codice qui sotto segue lo schema dell'SDK Python ufficiale. Le librerie di MCP evolvono: nomi di classi e importazioni possono cambiare tra versioni, quindi confronta sempre con il [README dell'SDK](https://github.com/modelcontextprotocol/python-sdk) e con la [guida ufficiale per costruire un server](https://modelcontextprotocol.io/docs/develop/build-server) prima di copiare.

1. **Prepara l'ambiente.** L'SDK richiede una versione recente di Python (controlla il requisito attuale nel README). La guida ufficiale usa `uv` per creare il progetto e installare il pacchetto con `uv add "mcp[cli]"`; in alternativa puoi usare `pip install "mcp[cli]"`.
2. **Crea il file del server.** Per esempio `promemoria.py`.
3. **Definisci il tool.** Una funzione con tipi chiari e una descrizione: il modello legge la descrizione per capire quando usarla.
4. **Avvia il server in modalità stdio.** L'host lo lancerà come processo locale e parlerà con lui tramite standard input e output.
5. **Registra il server nell'host.** Ogni client ha il proprio modo di farlo.
6. **Prova con una richiesta semplice** e controlla cosa viene chiamato.

### Un esempio minimo

Questo esempio segue lo stile dell'esempio "Demo" del README dell'SDK, adattato a un tool in sola lettura:

```python
from pathlib import Path
from mcp.server import MCPServer

mcp = MCPServer("promemoria")

FILE = Path(__file__).parent / "promemoria.txt"

@mcp.tool()
def leggi_promemoria() -> str:
    """Restituisce il contenuto del file dei promemoria."""
    if not FILE.exists():
        return "Il file dei promemoria non esiste."
    return FILE.read_text(encoding="utf-8")

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Nota tre scelte deliberate: il percorso del file è fisso, quindi l'assistente non può scegliere quale file aprire; non c'è alcun argomento da cui far entrare percorsi arbitrari; e il tool non scrive nulla. Il nome della classe e la riga `mcp.run` possono variare con la versione dell'SDK: se il tuo ambiente segnala un errore di importazione, segui l'esempio aggiornato nella documentazione.

### Un avvertimento che salva ore di lavoro

Per i server che usano stdio, la guida ufficiale è esplicita: non scrivere mai sullo standard output. Un semplice `print()` rovina i messaggi JSON-RPC e il server smette di funzionare. Se ti serve un log, scrivi sullo standard error o su un file.

## Collegare il server all'assistente

Con un client desktop compatibile, come Claude per Desktop, la guida ufficiale descrive un file di configurazione in cui elenchi i server sotto la chiave `mcpServers`, indicando il comando da eseguire e i relativi argomenti. Le posizioni del file e il formato esatto dipendono dal sistema operativo e dalla versione dell'app, quindi segui la documentazione del client che usi invece di fidarti di un percorso ricordato a memoria.

Una volta riavviato il client, di solito comparirà un'indicazione che il server è attivo e la possibilità di vedere i tool disponibili. Chiedi allora: "Cosa devo fare oggi? Usa i miei promemoria." Per scrivere descrizioni di tool che il modello capisca, ti aiuta conoscere i [prompt efficaci](@guide:prompts). Quando il modello decide di chiamare il tool, il client dovrebbe chiederti conferma: leggi cosa sta per eseguire prima di approvare.

## Cosa può andare storto (e come rimediare)

| Sintomo | Causa probabile | Cosa fare |
|---|---|---|
| Il server non compare nel client | Errore nella configurazione o percorso sbagliato | Controlla il file di configurazione e i log del client |
| Il server parte e si ferma subito | Output scritto su stdout o errore di importazione | Rimuovi i `print`, leggi l'errore sulla riga di comando |
| L'assistente non usa il tool | Descrizione poco chiara | Riscrivi la docstring con scopo e quando usarlo |
| Il tool restituisce dati strani | Formato del file inatteso | Gestisci i casi vuoti o mal formattati nella funzione |

## Sicurezza: i permessi minimi prima di tutto

Un tool è un potere dato a un modello che può sbagliare. Per questo il principio guida è dare il minimo indispensabile:

- Limita l'accesso a una cartella specifica e non a tutto il disco.
- Preferisci tool in sola lettura finché non hai capito il comportamento.
- Non mettere chiavi o password nel codice o nei prompt.
- Diffida di testo proveniente da pagine web, email o file: può contenere istruzioni nascoste rivolte al modello. È il rischio di *prompt injection*.
- Mantieni la conferma manuale per le azioni che modificano qualcosa.
- Installa solo server di cui ti fidi: un server di terzi esegue codice sul tuo computer.

Per una panoramica più ampia di buone pratiche, leggi [come usare l'IA in sicurezza](@guide:safety). Se ti interessa vedere dove un tool MCP si inserisce in un ambiente di sviluppo, c'è anche la [guida a Claude Code](@guide:claude-code), uno dei client che supporta MCP.

## Approfondimento: rendere il tool davvero a prova di errore

Un tool in sola lettura con percorso fisso è già prudente, ma tre dettagli lo rendono più robusto. Questa variante limita la dimensione dell'output (un file enorme riempirebbe la [finestra di contesto](@guide:context) e costerebbe token) e gestisce gli errori di codifica:

```python
MAX_CARATTERI = 5000  # limite scelto da noi: adattalo

@mcp.tool()
def leggi_promemoria() -> str:
    """Legge il file dei promemoria. Usalo solo quando l'utente
    chiede cosa deve fare o quali scadenze ha. Non modifica nulla."""
    if not FILE.exists():
        return "Il file dei promemoria non esiste."
    testo = FILE.read_text(encoding="utf-8", errors="replace")
    return testo[:MAX_CARATTERI]
```

**Cosa dovrebbe (e non dovrebbe) poter fare un primo tool**

| Capacità | Rischio | Regola |
|---|---|---|
| Leggere un file fisso | Basso | Va bene per iniziare |
| Leggere un percorso scelto dal modello | Medio: può uscire dalla cartella | Valida e limita a una cartella |
| Scrivere o cancellare file | Alto | Solo con conferma manuale per ogni azione |
| Eseguire comandi o inviare messaggi | Molto alto | Non per un primo server |

**Prima di installare un server scritto da altri:**

- leggi il codice o scegli progetti con manutentori riconoscibili;
- controlla quali permessi chiede (file, rete, variabili d'ambiente);
- non passargli chiavi che non servono: un server locale può leggere ciò che il tuo utente può leggere;
- ricorda che anche i risultati di un tool sono testo che il modello leggerà: un file con istruzioni nascoste può influenzarlo.

**Per il debug**, il README dell'SDK descrive lo strumento MCP Inspector: avvia il server con il comando indicato lì (per esempio `uv run mcp dev promemoria.py`, da confrontare con la versione che usi) e provi il tool senza coinvolgere l'assistente.

**Quando questo tutorial non si applica.** Se ti serve solo collegare servizi diffusi (calendario, note, repository), spesso esistono già connettori ufficiali: scrivere un server proprio ha senso per dati o procedure tue. E per ambienti aziendali, installare server non verificati è una decisione che spetta a chi gestisce la sicurezza.

## Dove andare dopo il primo tool

Quando il piccolo server funziona, puoi crescere con ordine:

1. Aggiungi un secondo tool, sempre in sola lettura.
2. Aggiungi gestione degli errori con messaggi chiari.
3. Passa dai file a una sorgente di dati reale, come un calendario o un database di prova.
4. Solo alla fine valuta azioni di scrittura, con conferma esplicita.

Se vuoi una mappa per scegliere cosa automatizzare e con quali limiti, scarica la [checklist gratuita sugli agenti](@res:agents) e usala come promemoria prima di dare nuovi permessi a un assistente.

## Punti chiave

- Un server MCP espone tool, risorse e prompt a un assistente tramite uno standard aperto.
- Il primo tool ideale è piccolo, in sola lettura e basato su dati non sensibili.
- Con stdio non scrivere mai sullo standard output: rompe la comunicazione.
- Le API dell'SDK cambiano tra versioni: confronta sempre con la documentazione ufficiale.
- Permessi minimi, conferma manuale e server fidati sono le tre regole di sicurezza di base.

## FAQ

### Che cos'è un server MCP in parole semplici?

È un programma che offre a un assistente di IA alcune capacità, come leggere dati o eseguire funzioni, attraverso un protocollo standard. L'assistente può così usare strumenti esterni senza integrazioni su misura per ciascuno.

### Serve saper programmare per creare un server MCP?

Per costruirne uno sì, almeno nozioni di base di un linguaggio supportato, come Python. Per usare server già pronti spesso basta configurare il client, ma resta importante capire quali permessi stai concedendo.

### Quale linguaggio conviene per iniziare?

La documentazione ufficiale offre guide per più linguaggi. Python è una scelta comune per iniziare perché il codice è breve e leggibile. Scegli il linguaggio che già conosci meglio.

### Un server MCP è sicuro?

Dipende da cosa fa e da chi lo ha scritto. Un server in sola lettura con accesso limitato è molto più prudente di uno che può scrivere file o eseguire comandi. Usa permessi minimi e installa solo server di cui ti fidi.

### Perché il mio server non viene riconosciuto dall'assistente?

Le cause più frequenti sono un errore nella configurazione, un percorso sbagliato o un output sullo standard output che rompe il protocollo. Controlla i log del client e avvia il server da terminale per vedere eventuali errori.
