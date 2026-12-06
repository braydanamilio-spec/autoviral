---
id: api-key-safety
title: Come conservare le chiavi API e gestire una fuga
description: Chiavi API al sicuro: variabili d'ambiente, file .env, controlli Git, rotazione e risposta a una fuga, con uno scanner Python da eseguire oggi.
order: 211
category: workflows
tags: chiavi API|sicurezza IA|Git
tagkeys: api-keys|ai-security
flow: Tieni le chiavi fuori dal codice>Ignora .env>Scansiona file e cronologia>Limita la chiave>Ruota o revoca
glance: Chiave trapelata=prima revoca|.gitignore=solo file non tracciati|Condividi=nomi, mai valori
anchors: conservare chiavi API in sicurezza|fuga di chiave API|file .env git|rotazione chiave API
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Principiante
value: Uno scanner con la sola libreria standard che non stampa mai i valori trovati, una sequenza Git testata per un .env tracciato e un runbook per le fughe.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Stai per fare il push di un progetto e noti una chiave API nel codice. Per conservare le chiavi API in sicurezza, **tienile fuori dal codice sorgente, leggile dall'ambiente o da un gestore di segreti, non fare mai il commit del file che le contiene e dai a ogni chiave il minor potere possibile**. Se una chiave è già finita in un commit, in una chat o in uno screenshot, prima revocala. La pulizia viene dopo.

Una chiave API funziona come una password per un programma. Chi la possiede può agire a tuo nome, entro i permessi di quella chiave. Questo può significare addebiti sul tuo account o accesso ai tuoi dati.

## Scegli dove vive la chiave

| Dove | Ragionevole per | Principale debolezza |
| --- | --- | --- |
| Scritta nel codice sorgente | Niente | Viaggia con ogni copia e commit |
| Variabile d'ambiente | Script locali, servizi semplici | Visibile al processo e ai suoi figli |
| File `.env`, ignorato da Git | La macchina di un singolo sviluppatore | Un file di testo in chiaro su disco |
| Gestore di segreti | Team e produzione | Più configurazione e regole di accesso proprie |

Le variabili d'ambiente sono un passo avanti rispetto alla chiave scritta nel codice, non una cassaforte. Il [cheat sheet di OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) avverte che possono essere esposte tramite elenchi dei processi, processi figli, log e dump di crash. In produzione conviene usare un gestore di segreti dedicato.

## Usa una variabile d'ambiente

In bash o zsh, questo legge la chiave senza mostrarla e senza inserirne il valore nella cronologia dei comandi:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Incolla la chiave dopo la prima riga, poi premi Invio. La variabile dura per quella sessione della shell. In PowerShell `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` fa lo stesso lavoro, ma la cronologia potrebbe conservare la riga.

In Python, leggila e fermati subito se manca:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python acquisisce `os.environ` all'avvio dell'interprete, come spiega la [documentazione di os](https://docs.python.org/3/library/os.html). Una variabile impostata più tardi in un'altra finestra non comparirà in un programma già in esecuzione.

Non stampare la chiave per controllarla. Stampa se esiste.

## Usa un file .env senza farne il commit

Un file `.env` è un elenco di righe `NAME=value`. La libreria standard di Python non lo carica per te. In una shell POSIX puoi caricare un file semplice così:

```bash
set -a
. ./.env
set +a
```

La shell esegue quel file come codice, quindi carica solo un file che hai scritto o controllato per intero. Metti tra virgolette i valori che contengono spazi o simboli della shell.

Poi proteggilo prima del tuo primo commit:

```text
# .gitignore
.env
.env.*
!.env.example
```

Fai il commit di un `.env.example` con soli nomi e valori finti, come `DEMO_API_KEY=YOUR_KEY_HERE`. I colleghi scoprono quali variabili servono e nessun segreto viaggia.

### La trappola: un file che Git traccia già

La [documentazione di gitignore](https://git-scm.com/docs/gitignore) dice che i file già tracciati non ne sono interessati. Aggiungere `.env` a `.gitignore` in un secondo momento non cambia nulla. Controlla e correggi così:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Lo abbiamo eseguito in un repository usa e getta con una chiave finta. Il primo controllo non ha stampato nulla, perché il file era tracciato. Dopo `git rm --cached`, il secondo controllo ha stampato la regola corrispondente. Il log mostrava ancora il vecchio commit. **Rimuovere il file dal tracciamento non lo rimuove dalla cronologia.** Fai il commit della rimozione e considera trapelata qualsiasi chiave presente in quella cronologia, se il repository è mai stato condiviso. Avvisa prima i colleghi: quando fanno il pull di quel commit, Git può cancellare la loro copia di `.env`, quindi dovrebbero salvarla.

## Scansiona i file prima del push

Questo script usa solo la libreria standard. Cerca le forme di chiave più comuni e segnala file, riga e tipo. Non stampa mai il testo trovato. Salvalo fuori dal progetto come `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Eseguilo senza argomenti per testarlo su file temporanei con una chiave palesemente finta:

```bash
python3 keyscan.py
```

Questo è l'output della nostra esecuzione:

```text
app.py:2: prefixed key
self-test passed
```

Poi puntalo su un progetto:

```bash
python3 keyscan.py path/to/project
```

Il codice di uscita 1 significa che ci sono righe da controllare. Aspettati sia falsi allarmi sia mancate segnalazioni. Lo script conosce solo poche forme, salta i file grandi e ignora di proposito i veri file `.env`. Legge la cartella di lavoro, non la cronologia Git. Se salvi lo script nella cartella analizzata, segnalerà la propria chiave di test finta.

Per cercare una stringa nella cronologia, Git offre `-S`, che trova i commit che hanno cambiato il numero di occorrenze di quella stringa:

```bash
git log --all --oneline -S"sk-FAKE"
```

Cerca un prefisso breve e non segreto. Digitare un'intera chiave vera in un comando la salva nella cronologia della shell.

## Se una chiave è trapelata, segui questo ordine

- **Revocala o ruotala** nel pannello del fornitore. La [guida di GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) mette questo passo prima di qualsiasi pulizia della cronologia.
- **Crea una nuova chiave** con i soli permessi necessari e aggiorna i punti che la usano.
- **Controlla utilizzo e log** in cerca di richieste che non hai fatto. Se ne trovi, contatta il fornitore.
- **Rimuovi il segreto** da file attuali, log, ticket e messaggi in chat.
- **Decidi sulla cronologia.** Riscriverla è invasivo e facoltativo, una volta che la vecchia chiave è morta.
- **Aggiungi una protezione** perché la stessa strada non possa causare un'altra fuga.

Per riscrivere la cronologia, GitHub documenta lo strumento separato `git-filter-repo`. Leggi l'intera pagina prima di eseguirlo. Gli hash dei commit cambiano e un vecchio clone può rimandare indietro i dati. Delle copie possono sopravvivere anche in fork, cloni e viste in cache. Cancellare un file o un commit non sostituisce quindi mai la revoca della chiave.

## Pianifica la rotazione prima che serva

Rotazione significa sostituire una chiave di proposito. Una procedura tranquilla è questa: crea la nuova chiave, distribuiscila, verifica che le richieste vadano a buon fine, poi revoca la vecchia. Se sospetti una fuga, salta la sovrapposizione e revoca subito, anche se qualcosa si rompe.

Annota per ogni chiave: nome, quale servizio la usa, chi ne è responsabile e dove è conservata. Non annotare mai il valore. Poi scegli una data di revisione adeguata al rischio. OWASP consiglia di adeguare la frequenza di rotazione ai privilegi e all'esposizione della chiave.

## Per approfondire

**Riduci il raggio dei danni.** Usa una chiave per progetto e per persona. Imposta limiti di spesa dove il fornitore li offre e verifica se un limite blocca le richieste o invia solo un avviso. I [consigli di OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) trattano anche date di scadenza e allowlist di indirizzi IP.

**Tieni le chiavi fuori dal client.** Tutto ciò che viene distribuito a un browser o a un'app mobile può essere estratto. Metti un tuo server tra l'app e il fornitore.

**Lascia che anche la piattaforma vigili.** GitHub dichiara che il [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) copre gratuitamente l'intera cronologia dei repository pubblici. La [push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) può bloccare un push che contiene un tipo di segreto supportato. Non riconosce ogni segreto, e un blocco si può aggirare.

**Attenzione agli strumenti IA.** Un assistente di programmazione può leggere i file del tuo progetto. In [Claude Code](@guide:claude-code), una regola di negazione può bloccare la lettura di `.env`; vedi anche la [configurazione di CLAUDE.md](@guide:claude-md-project-setup) e il [cheat sheet di Claude Code](@res:claude-code). Una regola limita le letture di quello strumento, non di ogni programma che gli lasci eseguire. Per i server di strumenti, la nostra pagina sugli [errori di configurazione MCP](@guide:mcp-config-errors) mostra come condividere una configurazione senza condividere i valori. I contenuti letti da un agente possono portare istruzioni ostili, quindi leggi anche di [prompt injection](@guide:prompt-injection).

## Quando questi consigli non si applicano

Questa pagina è adatta a singoli e piccoli team. Le organizzazioni grandi o regolamentate hanno di solito regole obbligatorie su conservazione dei segreti, rotazione e segnalazione degli incidenti. Seguile e informa rapidamente il team di sicurezza in caso di fuga. Il nostro scanner è uno strumento didattico, non sostituisce uno scanner mantenuto. Per abitudini più generali, vedi [usare l'IA in sicurezza](@guide:safety) e la [checklist per un uso sicuro dell'IA](@res:safety).

## Domande frequenti

### Un repository privato è un posto sicuro per una chiave?

No. Collaboratori, integrazioni e cloni locali ne ricevono tutti una copia. Inoltre un repository può diventare pubblico in seguito.

### Ho cancellato subito il commit. Devo comunque ruotare la chiave?

Sì. Non puoi sapere chi l'ha copiata nel frattempo. La revoca è il passo che rende inutile la copia.

### Basta cifrare il file .env?

Aiuta in caso di disco perso o cartella condivisa. Il programma ha comunque bisogno del valore in chiaro, e anche la chiave di decifratura deve avere una casa sicura.

### Posso mandare una chiave a un collega in chat?

Evitalo. Dai a ogni persona la propria chiave, oppure condividila tramite un gestore di segreti che registra gli accessi.

### Cosa dovrebbe mostrare un log?

Il nome della variabile e se era presente. Mai il valore, e fai attenzione agli header completi delle richieste.
