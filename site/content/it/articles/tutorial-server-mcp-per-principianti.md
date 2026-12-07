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
sources: Panoramica sull'architettura di MCP|https://modelcontextprotocol.io/docs/learn/architecture;;Costruire un server MCP|https://modelcontextprotocol.io/docs/develop/build-server;;Panoramica di Claude Code|https://code.claude.com/docs/en/overview;;Pagina principale della documentazione MCP|https://modelcontextprotocol.io
related: mcp, agents, safety, claude-code
level: Intermedio
value: Un server MCP in Python in sola lettura che funziona davvero, con la configurazione dell'host e una checklist delle minacce, pensato per un primo tool che non può fare danni.
verified: 2026-12-02
format: mini-project
opening: quote-from-docs
---

Puoi costruire un server MCP funzionante in meno di un'ora senza dare a un'IA nulla di pericoloso da toccare? Sì, se il primo strumento è in sola lettura. Questo **tutorial sul server MCP per principianti** ti guida attraverso un piccolo strumento Python, `list_tasks`, che legge un file di testo, poi lo collega a un'app di IA e mostra l'assistente mentre lo chiama. MCP, il Model Context Protocol, è uno standard aperto per collegare le applicazioni di IA a strumenti e dati esterni, e la [panoramica sull'architettura](https://modelcontextprotocol.io/docs/learn/architecture) lo divide in host, client e server. Se vuoi prima il contesto, leggi la nostra introduzione a [che cos'è MCP](@guide:mcp).

## Che cosa costruisci

Un server può offrire tre elementi base: **tool** (funzioni che il modello può chiamare), **risorse** (dati da leggere) e **prompt** (modelli riutilizzabili). Costruirai un solo tool, `list_tasks`, che legge un breve file di testo con le attività. Niente può cancellare, inviare o modificare nulla. I tre partecipanti:

```text
 [ Host: Claude Desktop / IDE ]
        |  contiene
 [ Client ] ---- una connessione ---- [ Server: il tuo tasks_server.py ]
                                              |
                                        tasks.txt (sola lettura)
```

Requisiti: Python 3.10 o più recente e l'SDK Python di MCP, come descritto nella guida ufficiale [per costruire un server MCP](https://modelcontextprotocol.io/docs/develop/build-server). I nomi nell'SDK cambiano tra le versioni, quindi segui quella guida per i comandi aggiornati. Il codice qui sotto è adattato dal suo avvio rapido in Python, ma non lo abbiamo provato su ogni versione dell'SDK.

Usiamo **stdio**, un processo locale avviato dall'host. Non ha esposizione di rete e non richiede un login da progettare. L'altro trasporto, Streamable HTTP, serve ai server remoti e richiede un'autenticazione adeguata (la documentazione raccomanda OAuth per i token): rimandalo a dopo.

## Tappa 1: crea il file delle attività

Crea una cartella e un file `tasks.txt` con tre o quattro righe, per esempio "Inviare il report - mar" e "Prenotare il dentista - gio".

Risultato atteso: `cat tasks.txt` stampa le tue righe. Annota il percorso assoluto del file.

## Tappa 2: scrivi il server

Salva questo come `tasks_server.py`, sostituendo il percorso segnaposto:

```python
# tasks_server.py - un solo tool in sola lettura. Sostituisci il percorso segnaposto.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # solo stderr: mai print() in un server stdio
mcp = MCPServer("tasks")
TASKS_FILE = Path("/PERCORSO/ASSOLUTO/DI/tasks.txt")   # segnaposto

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """Elenca le attività dal file dell'utente. Sola lettura. Usalo quando chiedono cosa è in scadenza."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines deve essere tra 1 e 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Impossibile leggere il file delle attività.")
    logger.info("list_tasks chiamato")
    return "\n".join(lines[:max_lines]) or "L'elenco delle attività è vuoto."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Perché è fatto così: il percorso è fisso nel codice, quindi il modello non può indirizzarlo verso un altro file. L'argomento ha un limite, gli errori sono leggibili e la docstring dice quando usare il tool. Il modello sceglie i tool in base a nome e descrizione, quindi diciture vaghe portano a chiamate sbagliate. Un server stdio comunica su standard input e output: non usare mai `print()`; scrivi i log su standard error, altrimenti i messaggi del protocollo possono rovinarsi.

Risultato atteso: se avvii il file da terminale, resta in attesa in silenzio, senza errori. Fermalo con Ctrl+C.

## Tappe 3 e 4: prova, poi collega

### Tappa 3: prova senza un modello di IA

Il progetto MCP elenca un Inspector tra gli strumenti di sviluppo: mostra l'elenco dei tool e ti permette di provare una chiamata senza alcun modello. Segui la guida alla costruzione per il comando aggiornato.

Risultato atteso: vedi un solo tool, `list_tasks`, con la sua descrizione e l'argomento `max_lines`, e una chiamata restituisce le tue righe.

### Tappa 4: registralo in un host

In un host come Claude Desktop la configurazione usa una voce `mcpServers` con un comando e degli argomenti (i percorsi sono segnaposto; la posizione del file cambia da host a host, quindi controlla la sua documentazione):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/PERCORSO/ASSOLUTO/DEL/PROGETTO", "run", "tasks_server.py"]
    }
  }
}
```

Riavvia completamente l'host.

Risultato atteso: l'host mostra un nuovo tool o connettore chiamato "tasks".

## Tappa 5: fai una domanda che richiede il tool

Chiedi: "Che cosa scade questa settimana?" L'host dovrebbe mostrare una richiesta di approvazione per `list_tasks`. È voluto: i tool sono funzioni che il modello può chiamare con l'approvazione dell'utente. Approva.

Risultato atteso: la risposta contiene le tue righe di attività. Che cosa è successo sotto il cofano: il client ha scoperto l'elenco dei tool, l'host ha dato al modello nomi, descrizioni e schemi, il modello ha prodotto una chiamata, l'host l'ha inviata al tuo server e il modello ha usato il risultato. Anche l'output dei tool occupa la [finestra di contesto](@guide:context), quindi restituisci solo ciò che serve.

## Non ha funzionato: cause in ordine di probabilità

| Sintomo | Causa più probabile | Controllo |
| --- | --- | --- |
| Il tool non compare | Host non riavviato del tutto, comando di avvio errato o server andato in errore | Esegui il comando a mano e leggi l'errore |
| Il tool compare ma non viene mai chiamato | Descrizione vaga | Di' quando usarlo, aggiungi un esempio di input |
| Strani errori di protocollo | Qualcosa scrive su standard output | Cerca `print(`; scrivi i log su stderr |
| Risultato poco utile | Output troppo lungo o senza etichette | Restituisci testo breve e ben etichettato |
| Smette di funzionare dopo un aggiornamento | MCP e gli SDK evolvono | Rileggi la documentazione della tua versione |

## Approfondimento: sicurezza e quando andare oltre

Un server è codice che agisce per conto di un'IA, quindi usa la cautela che useresti con qualsiasi programma con accesso ai tuoi file. Le guide a [usare l'IA in sicurezza](@guide:safety) e agli [agenti di IA](@guide:agents) vanno più a fondo. L'essenziale: privilegio minimo (una cartella, non tutto il disco), prima la sola lettura, approvazioni attive finché non ti fidi, esegui solo server di fonti che conosci dopo aver letto il loro codice e tieni i segreti nelle variabili d'ambiente.

Prima di aggiungere un secondo tool, fai questa verifica delle minacce:

1. Esiste un tool che legge testo non attendibile e insieme scrive o invia qualcosa? Separali. Il testo in file o email può contenere istruzioni rivolte al modello (prompt injection).
2. Ogni argomento è validato e limitato?
3. L'output potrebbe contenere istruzioni? Tratta l'output dei tool come dati.
4. Le approvazioni restano attive per tutto ciò che cambia uno stato?

| Esigenza | Scelta migliore |
| --- | --- |
| Un file o uno script locale per te | Un piccolo server stdio come questo |
| Integrazione standard con un'app | Un server esistente di cui ti fidi, dopo aver letto il codice |
| Faccende programmate e basate su regole | Un flusso fisso, come nel nostro [tutorial su n8n](@guide:n8n-tutorial-beginners) |

Prossimi passi: aggiungere un secondo tool, esporre un file come risorsa o scrivere un modello di prompt. La [panoramica di Claude Code](https://code.claude.com/docs/en/overview) elenca MCP tra i modi per estenderlo, e la [pagina principale della documentazione MCP](https://modelcontextprotocol.io) rimanda al resto. Per strumenti gratuiti con cui esercitarti, vedi i [migliori strumenti di IA gratuiti](@guide:best-free-ai-tools).

**Quando questo non vale:** Se vuoi solo usare server già pronti, non devi scriverne uno. E un server stdio sul tuo portatile è un ambiente di apprendimento: un server remoto condiviso richiede autenticazione, registrazione e revisione ben oltre questo elenco.

Prima di dare a un assistente un nuovo potere, leggi la [checklist sugli agenti di IA](@res:agents), che ti aiuta a decidere che cosa un agente può fare, che cosa richiede approvazione e che cosa deve restare fuori limite.

## Punti chiave

- Un server MCP è un piccolo programma che espone tool, risorse o prompt a un'app di IA tramite un client.
- Parti da un solo tool in sola lettura e da una connessione stdio locale.
- Nomi e descrizioni chiari dei tool permettono al modello di usarli correttamente.
- Prova con uno strumento da sviluppatore prima di coinvolgere un assistente e segui la guida ufficiale per il codice aggiornato.
- Usa il privilegio minimo, tieni attive le approvazioni e tratta ogni input come non attendibile.

## Domande frequenti

### Che cos'è un server MCP?

È un programma che rende disponibili strumenti, dati o modelli di prompt alle applicazioni di IA tramite il Model Context Protocol. L'app di IA si collega con un client, scopre ciò che il server offre e può chiamarlo quando serve.

### Devo saper programmare per creare un server MCP?

Sì, creare un server tuo richiede programmazione. Usare server già pronti può richiedere solo una configurazione nelle impostazioni di un'app. In ogni caso, leggi prima a che cosa può accedere il server.

### Che differenza c'è tra un server MCP locale e uno remoto?

Un server locale gira sul tuo computer, di solito con il trasporto stdio. Uno remoto gira su una rete e si raggiunge con Streamable HTTP, di norma con autenticazione. Nessuno dei due è automaticamente più sicuro: giudica ciascuno da chi lo gestisce e da ciò che può raggiungere.

### Quali app di IA possono usare i server MCP?

MCP è uno standard aperto, e la documentazione ufficiale cita vari host, tra cui Claude Desktop e Claude Code. Il supporto varia per app e versione: controlla la documentazione della tua app.

### È sicuro collegare un server MCP al mio assistente?

Può esserlo, se limiti l'accesso, usi server di fonti fidate e tieni attive le approvazioni. Il rischio dipende da ciò che il server può fare e dai contenuti che il modello legge, non dal solo protocollo.
