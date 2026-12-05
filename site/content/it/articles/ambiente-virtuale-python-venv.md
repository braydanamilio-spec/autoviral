---
id: python-venv
title: Ambienti virtuali Python per eseguire script di IA
description: Usa un ambiente virtuale Python per script IA senza toccare il Python di sistema: albero decisionale, comandi esatti e un controllo offline.
order: 230
category: workflows
tags: Programmazione|principianti|ambiente virtuale
tagkeys: coding|beginners
flow: Decidi>Crea il venv>Attiva>Installa>Salva l'elenco
glance: Crea=python3 -m venv .venv|Controlla=sys.prefix != sys.base_prefix|Se si rompe=elimina e ricrea
anchors: ambiente virtuale Python|python venv|externally managed environment|pip install script IA
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Principiante
value: Un albero decisionale tra venv, pipx e nulla, più uno script offline eseguibile che dimostra quale interprete è isolato.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'errore comune è eseguire `pip install` per uno script di IA direttamente nel Python che il computer usa già. La soluzione: **dai a ogni progetto il suo ambiente virtuale**. Nella cartella del progetto crealo con `python3 -m venv .venv`, attivalo con `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`), poi installa con `python -m pip install`. Se qualcosa si rompe, elimina `.venv` e ricostruiscilo.

Un ambiente virtuale è una cartella con un proprio spazio per i pacchetti installati. La [documentazione di venv di Python](https://docs.python.org/3/library/venv.html) dice che per impostazione predefinita è isolato dai pacchetti dell'installazione di base. Così un progetto può avere le versioni delle librerie che gli servono senza cambiare ciò che vedono gli altri progetti.

Non è una sandbox di sicurezza. Uno script al suo interno può comunque leggere i tuoi file e usare la tua rete con i tuoi permessi. [Controlla il codice scritto dall'IA](@guide:review-ai-code) prima di eseguirlo.

## Decidi cosa ti serve

Scorri le domande e fermati al primo "sì".

```text
1. Stai installando un'app da riga di comando che vuoi ovunque (non una libreria)?
   sì -> valuta pipx
2. pip ha rifiutato con un messaggio "externally managed"?
   sì -> crea un venv, non forzare
3. È un esperimento usa e getta?
   sì -> un venv in una cartella temporanea, da eliminare dopo
4. Lo script importerà qualcosa fuori dalla libreria standard?
   sì -> un venv per progetto
5. Solo libreria standard?
   sì -> il venv è facoltativo
```

| La tua situazione | Scelta | Perché |
| --- | --- | --- |
| Uno script che chiama un servizio IA tramite una libreria | venv nel progetto | Le versioni restano con il progetto |
| Due progetti richiedono versioni diverse di una libreria | Due venv | Un ambiente contiene una sola versione |
| Uno strumento finito, come un formattatore | pipx | Crea un ambiente per ogni app |
| Un breve script con la sola libreria standard | Niente, oppure un venv | Non c'è nulla da installare |

[pipx](https://pipx.pypa.io/stable/) serve per applicazioni che esegui come comandi. Non sostituisce un ambiente di progetto in cui il tuo codice importa librerie.

## Crea e attiva l'ambiente

macOS e Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

Nel vecchio Prompt dei comandi esegui `.venv\Scripts\activate.bat`. Con la shell fish usa `source .venv/bin/activate.fish`. `requests` è solo un pacchetto di esempio, e installarlo richiede una connessione di rete.

Se PowerShell rifiuta di eseguire lo script di attivazione, la documentazione di Python segnala che potresti doverlo consentire per il tuo utente:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Questo modifica un'impostazione di sicurezza di Windows per il tuo account. Su un computer di lavoro chiedi prima a chi lo gestisce, oppure salta l'attivazione come descritto sotto.

Quando hai finito, digita `deactivate`. La volta successiva basta riattivare; non ricrei né reinstalli.

Scrivere `python -m pip` invece del semplice `pip` è un'abitudine utile. Installa nell'interprete che è `python` in quel momento, così devi controllare una cosa sola.

## Salta l'attivazione quando intralcia

L'attivazione è una comodità per il terminale. La documentazione dice che puoi invece chiamare l'interprete dell'ambiente con il percorso completo:

```bash
.venv/bin/python my_script.py
```

Su Windows il percorso è `.venv\Scripts\python.exe`. È comodo per attività pianificate e task dell'editor, dove nessuno digita `activate`. In un editor, seleziona l'interprete dentro `.venv` così il pulsante Esegui usa lo stesso del terminale.

## Controlla quale Python stai usando davvero

Gran parte della confusione da "module not found" nasce da un interprete che installa e un altro che esegue. Il test documentato è che, dentro un ambiente virtuale, `sys.prefix` è diverso da `sys.base_prefix`.

Il programma seguente usa solo la libreria standard e funziona offline. Dice se l'interprete corrente è in un venv, ne costruisce uno temporaneo senza pip, pone la stessa domanda al suo interprete e lo rimuove. Salvalo come `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Esegui `python3 venv_check.py`. Avviato da un interprete normale, non attivato, l'output è:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

La prima riga riporta `True` se lo esegui dentro un ambiente. La terza riga mostra che i pacchetti di sistema sono nascosti al nuovo ambiente.

## Salva e ricostruisci le dipendenze

Un ambiente è usa e getta. La documentazione dice di non spostarlo né copiarlo e di non inserirlo in Git. Quello che conservi è l'elenco dei pacchetti.

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

Il [riferimento di pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) dice che l'output elenca i pacchetti installati nel formato requirements. Dice anche che non è un lockfile né il risultato di un risolutore di dipendenze. Un elenco creato su un sistema può richiedere modifiche su un altro.

Da Python 3.13, `venv` scrive un `.gitignore` per Git dentro l'ambiente. Con le versioni precedenti, aggiungi `.venv/` al file di esclusione del progetto. Vedi [Git per programmare con l'IA](@guide:git-for-ai-coding) per i checkpoint.

Gli script di IA spesso richiedono una chiave API. Non scriverla nel codice o in `requirements.txt` e non tenerla dentro `.venv`. Segui la guida per [conservare le chiavi API in sicurezza](@guide:api-key-safety).

## Quando pip dice che il sistema è gestito esternamente

Alcuni sistemi operativi contrassegnano il proprio Python in modo che pip non vi installi nulla fuori da un ambiente virtuale. La [specifica di packaging](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) spiega che quei pacchetti appartengono a un altro strumento, di solito il gestore di pacchetti del sistema.

Non ricorrere a `--break-system-packages`. La specifica considera rischiosa questa forzatura e avverte che mescolare gli strumenti può, nel caso peggiore, rompere il sistema operativo. Crea invece un venv. Per le app da riga di comando usa pipx.

Evita anche `sudo pip install` per aggirare un errore di permessi. Mette file dove il sistema si aspetta di comandare.

## Risolvi i problemi comuni

| Sintomo | Causa probabile | Cosa fare |
| --- | --- | --- |
| `ModuleNotFoundError` dopo l'installazione | Installato in un altro interprete | Esegui il controllo, poi reinstalla con `python -m pip` |
| Ambiente rotto dopo aver rinominato la cartella | Gli ambienti non si possono spostare | Elimina `.venv`, ricrea, reinstalla dall'elenco |
| Non funziona più dopo un aggiornamento di Python | Punta al vecchio Python di base | Ricrealo |
| `python` non trovato su macOS o Linux | Il comando è `python3` | Crea con `python3`; dopo l'attivazione `python` funziona |
| L'installazione fallisce durante la compilazione di un pacchetto | Versione di Python o strumenti di build | Leggi la prima riga di errore e i requisiti del pacchetto |

Quando chiedi aiuto a uno strumento di IA, dagli l'errore esatto e l'output di `python --version`. Prima rimuovi chiavi e percorsi personali.

## Prima di eseguire uno script che qualcuno ti ha dato

Che venga da un collega, da un tutorial o da un assistente, tratta un nuovo script in quest'ordine.

Primo, leggi le righe di import in alto. Tutto ciò che non fa parte della libreria standard va installato, quindi questo ti dice se un ambiente ti serve. Nota che il nome da installare può essere diverso da quello da importare. Prendi il nome di installazione dalla documentazione della libreria, non da un'ipotesi.

Secondo, guarda ogni nome di pacchetto prima di installarlo. Un nome digitato male o inventato può non esistere, o appartenere a qualcuno di cui non intendi fidarti. Un ambiente virtuale non ti protegge da un pacchetto cattivo.

Terzo, crea l'ambiente, installa solo ciò che serve allo script ed eseguilo su una copia dei tuoi dati. Se funziona, salva l'elenco dei pacchetti accanto al codice, con una breve nota sulla versione di Python usata. La prossima persona, compreso te tra sei mesi, non dovrà indovinare.

## Punti chiave

- Un progetto, una cartella `.venv`, creata prima della prima installazione.
- Installa con `python -m pip` così sai quale interprete riceve il pacchetto.
- Conserva `requirements.txt`; considera `.venv` usa e getta.
- Un ambiente virtuale separa i pacchetti, non i permessi.
- Non forzare installazioni in un Python gestito dal sistema.

## Approfondimento

**Su cosa si basa l'isolamento.** L'ambiente ha un file `pyvenv.cfg`. La sua voce `include-system-site-packages` è `false`, a meno che tu non l'abbia creato con `--system-site-packages`.

**Un pip aggiornato fin dall'inizio.** `python3 -m venv --upgrade-deps .venv` aggiorna pip mentre crea l'ambiente. Serve una connessione di rete.

**Dove andare ora.** Se il tuo script chiama un modello ospitato, aggiungi [retry con backoff per gli errori 429](@guide:rate-limit-429). Se preferisci un modello sul tuo computer, vedi [eseguire un modello offline](@guide:local-llm). Per script sui dati, prova a [pulire un CSV disordinato](@guide:clean-csv). Se un assistente scrive lo script con te, inizia con una [prima sessione sicura con Claude Code](@guide:claude-code).

## Domande frequenti

### Mi serve un nuovo ambiente virtuale per ogni script?

No. Usane uno per progetto. Più script che condividono le stesse librerie possono condividere un ambiente.

### Posso eliminare la cartella .venv?

Sì, se i tuoi file non sono al suo interno. Tieni il codice fuori da `.venv` e conserva un elenco dei pacchetti, poi ricreala quando vuoi.

### Un venv installa una versione diversa di Python?

No. È costruito su un Python che hai già. Per un'altra versione, installa prima quell'interprete e poi crea l'ambiente con esso.

### Un ambiente virtuale rende sicuro uno script sconosciuto?

No. Separa solo i pacchetti. Lo script e ogni pacchetto installato girano con i permessi del tuo utente.
