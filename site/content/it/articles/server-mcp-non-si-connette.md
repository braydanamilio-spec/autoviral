---
id: mcp-config-errors
title: Server MCP non si connette: correggi il JSON di config
description: Il server MCP non si connette? Controlla il percorso del file di config, i campi JSON e i log, poi lancia un checker Python (solo libreria standard).
order: 206
category: agents-tools
tags: MCP|risoluzione problemi|Claude Code
tagkeys: mcp|ai-agent
flow: Leggi lo stato>Trova il file giusto>Controlla il JSON>Esegui il comando>Leggi i log
glance: Primo controllo=claude mcp list|Trappola classica=url senza type|Dopo le modifiche=riavvia il client
anchors: server MCP non si connette|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Intermedio
value: Un checker Python (solo libreria standard) per i file di config MCP che non stampa mai i tuoi valori, con un esempio rotto eseguibile e una tabella dei sintomi.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Se il tuo server MCP non si connette, l'errore sta di solito in uno di quattro punti: **il file di config sbagliato, un JSON rotto o un campo errato, un comando di avvio che fallisce, oppure un client che non hai riavviato**. Controllali in quest'ordine. In Claude Code parti da `claude mcp list`. In Claude Desktop apri la config da Settings, Developer, Edit Config, poi leggi i log.

Questa pagina riguarda solo la riparazione. Per il concetto, leggi [cos'è MCP](@guide:mcp). Per costruire un server da zero, segui il [tutorial sul server MCP](@guide:mcp-server-tutorial).

## Prima abbina il sintomo

| Cosa vedi | Causa probabile | Prima azione |
| --- | --- | --- |
| Claude Code non mostra server MCP | Cartella, scope o file sbagliato | Controlla la tabella dei file qui sotto |
| `Failed to connect` | Il comando fallisce o l'URL non risponde | `claude mcp get <name>`, poi esegui tu il comando |
| `Pending approval` | Server di progetto non ancora approvato | Esegui `claude` e approva |
| `has a "url" but no "type"` | Voce remota senza tipo | Aggiungi `"type": "http"` (o `sse`, `ws`) |
| Timeout all'avvio | Primo avvio lento, per esempio il download di un pacchetto | Riprova o aumenta `MCP_TIMEOUT` |
| Connesso, ma nessuno strumento | Spesso manca una variabile d'ambiente | Leggi la documentazione del server, compila `env` |
| Server assente in Claude Desktop | Sintassi JSON, percorso errato, nessun riavvio completo | Controlla la sintassi, chiudi del tutto, leggi i log |

Le righe su Claude Code seguono la sua [guida alla risoluzione dei problemi](https://code.claude.com/docs/en/mcp-quickstart). Stati e messaggi cambiano tra le versioni, quindi aggiorna prima se i tuoi appaiono diversi.

## Stai modificando il file giusto?

| Client e scope | File |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (predefinito) | `~/.claude.json`, sotto la voce del progetto |
| Claude Code, project | `.mcp.json` nella radice del progetto |
| Claude Code, user | `~/.claude.json`, `mcpServers` al livello più alto |

Claude Desktop e Claude Code non condividono questi file. La documentazione di Claude Code elenca anche percorsi che **non** legge, tra cui `~/.claude/mcp.json` e `~/.claude/.mcp.json`. Un server con scope local appartiene al progetto in cui l'hai aggiunto, quindi sembra sparire in un'altra cartella. Aggiungilo di nuovo lì, oppure usa `--scope user`.

È la prima volta che usi lo strumento? Guarda la [prima sessione con Claude Code](@guide:claude-code). Nota che [CLAUDE.md](@guide:claude-md-project-setup) contiene istruzioni, non definizioni di server.

## Com'è fatto un file corretto

Questo `.mcp.json`, preso dal quickstart ufficiale, ha un server remoto e uno locale:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Le voci remote richiedono `type` e `url`. Le voci locali (stdio) richiedono `command`, di solito con `args`, e facoltativamente `env`. Claude Code legge una voce senza `type` come stdio, per questo un `url` da solo fallisce. La guida ufficiale di Claude Desktop mostra voci locali con `command` e `args`, quindi non dare per scontato che una voce remota copiata da Claude Code funzioni lì.

Errori tipici da cercare:

- Una virgola dopo l'ultimo elemento, o dei commenti. Il JSON standard non ammette né l'una né gli altri.
- Backslash singoli nei percorsi Windows. Nel JSON scrivi `C:\\Users\\name\\data`.
- L'intera riga di comando in `command`. Lì va il programma, e ogni argomento in `args`.
- Percorsi relativi come `./data`. La [guida al debug](https://modelcontextprotocol.io/docs/tools/debugging) avverte che la directory di lavoro può essere indefinita, quindi usa percorsi assoluti.
- La stessa chiave due volte. Il parser di Python tiene solo l'ultima, e altri parser potrebbero fare lo stesso senza dirlo.

Preferisci non scrivere il JSON a mano? Il [generatore di config MCP](/it/apps/mcp-config-generator/) costruisce il blocco per il tuo client.

## Esegui lo script diagnostico

Salva questo come `mcp_check.py`. Usa solo la libreria standard, gira sul tuo computer, non apre connessioni di rete e non avvia alcun server. Riporta nomi dei campi, nomi dei server e numeri di riga, mai i valori.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Esegui prima `python3 mcp_check.py` senza argomenti. Testa un esempio volutamente rotto incluso nello script e deve terminare con `self-test passed`. Questo è l'output di quell'esecuzione:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Due errori e tre avvisi, da tre voci rotte. Poi controlla il tuo file:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

Il codice di uscita è 1 quando c'è un `ERROR`. Le righe `WARN` sono suggerimenti che possono essere falsi allarmi. Un risultato pulito significa che la forma sembra giusta, **non** che il server funziona. Lo script non legge le voci per progetto annidate dentro `~/.claude.json`; per quelle usa `claude mcp get <name>`.

Non incollare la tua config in una chat o in una issue pubblica per chiedere aiuto. Può contenere token. Condividi invece le righe del checker.

## Testa il comando di avvio

Copia `command` e `args` in un terminale. È esattamente ciò che suggerisce la [guida ai server locali](https://modelcontextprotocol.io/docs/develop/connect-local-servers). Un programma che parte e poi aspetta input è un buon segno. Un errore di solito nomina ciò che manca, per esempio Node.js. Esegui solo pacchetti di cui ti fidi, perché girano con i tuoi permessi.

Se funziona nel terminale ma non nel client, confronta l'ambiente:

- Un server stdio eredita solo un insieme limitato di variabili d'ambiente. Passa ciò che gli serve tramite `env`.
- Il client potrebbe non trovare il programma. Esegui `which npx` (macOS, Linux) e usa il percorso completo in `command`.
- Controlla che il comando mostrato da `claude mcp get <name>` sia quello che intendevi. Quando aggiungi dalla CLI, `--` deve separare le opzioni di Claude dal comando del server.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` e `YOUR_KEY` sono segnaposto. Per un server remoto, `curl -I` con il suo URL mostra se risponde: `401` o `403` significa che devi autenticarti, mentre `404` o `405` può comunque significare che il server è attivo, perché molti endpoint accettano solo POST. In PowerShell usa `curl.exe`.

## Applica la modifica e leggi i log

Claude Code legge `.mcp.json` all'avvio della sessione, quindi esci e riavvia. Se in passato hai rifiutato un server di progetto, esegui `claude mcp reset-project-choices`. In Claude Desktop chiudi completamente l'app; chiudere la finestra non basta.

Per un primo avvio lento in Claude Code, alza il limite di avvio (millisecondi):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop scrive i log MCP qui:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` contiene eventi di connessione ed errori. `mcp-server-NAME.log` contiene lo stderr di quel server, che non riguarda solo errori. I log possono contenere dati privati, quindi leggili prima di condividerli.

## Approfondimento

**stdout appartiene al protocollo.** Un server stdio non deve scrivere log su stdout; un `print()` fuori posto può disturbare i messaggi. Scrivi i log su stderr.

**Testa senza il tuo client.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) si connette direttamente a un server:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Quando abbiamo controllato, richiedeva Node.js 22.23.4+, 24.22.1+ o 26.12.1+. Se Inspector si connette e il tuo client no, guarda config, ambiente e log del client. Se falliscono entrambi, guarda il server. La sua documentazione avverte anche che può memorizzare segreti di `env`, quindi leggi prima quella nota.

**Variabili in `.mcp.json`.** Claude Code espande `${VAR}` e `${VAR:-default}` in `command`, `args`, `env`, `url` e `headers`. Così un team può fare il commit del file senza includere i token. Una variabile non impostata e senza default resta come testo letterale e produce un avviso. Vedi il [riferimento MCP](https://code.claude.com/docs/en/mcp).

**Connesso non vuol dire sicuro.** I risultati degli strumenti sono testo che il modello legge, quindi valuta i rischi di [prompt injection](@guide:prompt-injection) e le abitudini di [usare l'IA in sicurezza](@guide:safety) prima di dare accesso in scrittura agli [agenti](@guide:agents).

## Domande frequenti

### Perché il server funziona in Claude Desktop ma non in Claude Code?

Leggono file diversi. Aggiungi il server anche a Claude Code. Su macOS o WSL, `claude mcp add-from-claude-desktop` può importare le voci.

### Perché le mie modifiche non cambiano nulla?

Controlla il percorso, poi riavvia il client. In Claude Code esegui `claude mcp list` e cerca un avviso di parsing; le voci malformate vengono saltate mentre le altre si caricano comunque.

### Un controllo superato significa che il server si connetterà?

No. Lo script legge testo. Problemi di credenziali, pacchetti, rete e protocollo richiedono il test del comando, i log o Inspector.

### Dove devo mettere le chiavi API?

In `env` per un file che solo tu puoi leggere, oppure, in Claude Code, dietro un riferimento `${VAR}`, che è la scelta per un `.mcp.json` condiviso. Non fare mai il commit di una chiave vera, e revoca qualsiasi chiave che hai condiviso per sbaglio.
