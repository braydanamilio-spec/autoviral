---
id: git-for-ai-coding
title: Git per programmare con l'IA: checkpoint e annullamento
seo_title: Git per programmare con l'IA: annulla in sicurezza
description: Le basi di Git per gli strumenti di coding IA: fai un commit prima dell'agente, poi annulla modifiche, file nuovi o commit col comando giusto.
order: 220
category: workflows
tags: Git|Programmazione|annullare modifiche
tagkeys: git|coding
flow: Checkpoint>Lascia lavorare lo strumento>Leggi il diff>Tieni o annulla>Verifica
glance: Prima dello strumento=commit su un branch|File nuovi=restore li lascia|Mai coperti=file ignorati
anchors: git per programmare con l'IA|annullare le modifiche dell'IA al codice|checkpoint git prima dell'IA|git restore vs revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Principiante
value: Una tabella di annullamento per situazione e una demo Python con la sola libreria standard che prova ogni comando in un repository temporaneo, incluso ciò che resta.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Per usare in sicurezza uno strumento di coding con IA, **fai un commit dello stato funzionante prima che lo strumento lo tocchi, lavora su un branch separato, leggi il diff e poi tieni o annulla**. Per modifiche non committate a file tracciati usa `git restore`. Per i file nuovi, guarda l'anteprima con `git clean -n`. Per un commit già fatto usa `git revert`. Un commit è il tuo checkpoint. Tutto ciò che Git non traccia ne resta fuori.

Questa pagina tratta solo Git, quindi vale per qualsiasi strumento che modifichi file nella tua cartella. Per una guida specifica a uno strumento, vedi la [prima sessione di Claude Code](@guide:claude-code). Per giudicare se le modifiche sono buone, leggi [come revisionare il codice scritto dall'IA](@guide:review-ai-code).

## Crea un checkpoint prima di avviare lo strumento

Esegui questi comandi nella cartella del progetto:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

Il secondo `git status` è importante. `git add -A` mette in staging ogni modifica non ignorata, quindi leggi l'elenco prima del commit. Se vedi un file `.env`, una chiave o un grande file di dati, toglilo dallo staging con `git restore --staged <file>` e aggiungilo a `.gitignore`. In un repository nuovo senza ancora commit, quel comando non ha nulla da cui ripristinare, quindi usa `git rm --cached <file>`. La guida su [come conservare le chiavi API](@guide:api-key-safety) spiega cosa fare se una chiave è già stata committata.

Se non c'è nulla da committare, un checkpoint ce l'hai già: l'ultimo commit. Annota il suo hash breve con `git log --oneline -1`. Il nuovo branch fa sì che la linea principale resti com'era mentre lo strumento sperimenta.

Tieni le richieste piccole. Un compito per commit ti dà molti punti a cui tornare, invece di una sola grande modifica da accettare o rifiutare in blocco.

## Guarda cosa è cambiato davvero

```bash
git status --short
git diff HEAD
git diff --staged
```

Secondo il [manuale di git diff](https://git-scm.com/docs/git-diff), il semplice `git diff` confronta i tuoi file con l'area di staging, `--staged` confronta l'area di staging con l'ultimo commit e `git diff HEAD` mostra entrambe insieme. Nessuno mostra i file non tracciati. Un file del tutto nuovo compare in `git status` ma non nel diff. Esegui `git add -N <file>` per marcarlo, e il suo contenuto compare. **Poi esegui `git restore --staged <file>` per togliere il segno.** Finché il segno c'è, Git tratta il file come parte dell'area di staging: `git restore --staged --worktree` e `git reset --hard` lo cancellano dal disco e `git stash` fallisce.

Gli strumenti che eseguono comandi di shell possono anche fare commit da soli. Controlla anche `git log --oneline`. Se il lavoro è già committato sul tuo branch, confrontalo con il checkpoint con `git diff <checkpoint>..HEAD`.

## Scegli l'annullamento adatto al danno

| Situazione | Comando | Cosa lascia |
| --- | --- | --- |
| Un file tracciato è sbagliato, non committato | `git restore --staged --worktree -- path` | Ogni altra modifica |
| Tutte le modifiche tracciate sono sbagliate | `git restore --staged --worktree -- .` | File non tracciati e ignorati |
| File nuovi che non vuoi | `git clean -nd`, poi `git clean -fd` | File ignorati |
| Non sei sicuro, vuoi una cartella pulita | `git stash push -u` | File ignorati |
| Commit sbagliato, la cronologia deve restare | `git revert <commit>` | I commit successivi |
| Ti serve un file da un vecchio commit | `git restore --source=<commit> -- path` | L'area di staging |
| Tutto il branch è un vicolo cieco | commit o stash, poi `git switch -` | Il branch, che puoi rivisitare |

### Modifiche non committate

[`git restore`](https://git-scm.com/docs/git-restore) senza opzioni ripristina l'albero di lavoro dall'area di staging. Se lo strumento ha già messo in staging le sue modifiche, torna la versione in staging, non il tuo checkpoint. Aggiungendo `--staged --worktree` si reimpostano entrambi dall'ultimo commit. Un file nuovo già in staging viene cancellato da questo comando, perché l'ultimo commit non lo contiene. Sovrascrive anche le tue modifiche non committate, per questo il checkpoint viene prima.

### File nuovi

Il ripristino non rimuove i file non tracciati. Lo fa [`git clean`](https://git-scm.com/docs/git-clean), in modo definitivo. Esegui sempre la prova a secco `git clean -nd` e leggi ogni nome. Non aggiungere `-x` alla leggera: rimuove anche i file ignorati, dove spesso stanno le impostazioni locali.

### Parcheggiare invece di cancellare

[`git stash push -u`](https://git-scm.com/docs/git-stash) salva le modifiche tracciate e i file non tracciati, poi pulisce la cartella. Riprendili con `git stash pop`. Se il pop incontra un conflitto, Git conserva la voce di stash, quindi non si perde nulla mentre lo risolvi.

### Commit

[`git revert`](https://git-scm.com/docs/git-revert) registra un nuovo commit che ne inverte uno precedente. Richiede un albero di lavoro pulito. Poiché la cronologia viene solo estesa, è la scelta giusta per il lavoro già inviato con push.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) riporta indietro il branch e sovrascrive i file tracciati. Le modifiche non committate vanno perse. Il manuale avverte anche che può sovrascrivere file non tracciati. Usalo solo dopo aver controllato `git status` e se è proprio quello che vuoi.

## Recupera un commit eliminato

Se con un reset hai eliminato un commit, guarda il [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` indica dove si trovava HEAD un movimento fa. Dopo più movimenti, scegli la riga giusta dall'elenco. Il reflog è locale al tuo clone e le voci scadono; il manuale indica come predefiniti 30 giorni per le voci irraggiungibili e 90 per quelle raggiungibili. Aiuta con i commit. Non è un backup del lavoro che non hai mai committato.

## Dimostralo in un repository usa e getta

Salva questo come `undo_demo.py`. Richiede Python e il programma `git`, usa solo la libreria standard, funziona offline e crea una propria cartella temporanea che cancella alla fine. Ignora le impostazioni Git globali e non tocca mai il tuo progetto.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Esegui `python3 undo_demo.py`. Un'esecuzione riuscita stampa:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Guarda l'ultima riga. Lo script ha modificato `.env` e nessun passo ha riportato il vecchio valore, perché Git non l'ha mai avuto. Se un file di impostazioni è importante, copialo fuori dal progetto prima di una sessione rischiosa.

## Cosa un checkpoint Git non copre

- I file ignorati, come `.env` o database locali elencati in `.gitignore`.
- Tutto ciò che sta fuori dalla cartella del repository, compresa la configurazione globale.
- Gli effetti dei comandi: modifiche al database, email inviate, release distribuite, pacchetti installati.
- I commit già inviati con push, che altri possono aver scaricato.
- Un segreto trapelato. Rimuovere il file non rende di nuovo sicura la chiave; revocala.

Per questi la difesa viene prima. Limita ciò che lo strumento può eseguire e tieni lontane le credenziali vere. Anche il testo che lo strumento legge può tentare di pilotarlo, come spiega la pagina sulla [prompt injection](@guide:prompt-injection). Le abitudini generali sono in [usare l'IA in sicurezza](@guide:safety).

## Approfondimento: checkpoint integrati e regole di progetto

Alcuni strumenti mantengono punti di ripristino propri. La [pagina sul checkpointing](https://code.claude.com/docs/en/checkpointing) di Claude Code dice che `/rewind` ripristina i file modificati con i suoi strumenti di modifica dei file. Un file cambiato solo da comandi di shell non viene tracciato, e la pagina afferma che i checkpoint non sostituiscono il controllo di versione. Altri strumenti si comportano diversamente, quindi leggi la loro documentazione prima di contare su un pulsante di annullamento.

Puoi anche scrivere le tue regole Git dove lo strumento le legge, per esempio «non fare commit o push senza chiedere». La [guida alla configurazione di CLAUDE.md](@guide:claude-md-project-setup) mostra come per uno strumento. Un'istruzione non è un lucchetto, quindi controlla comunque `git log` dopo. La [scheda di Claude Code](@res:claude-code) elenca i comandi di sessione accanto alle abitudini Git.

## Domande frequenti

### Mi serve GitHub per questo?

No. Ogni comando qui funziona in un repository locale creato con `git init`. Un remoto aggiunge una copia altrove, utile se il disco si rompe, ma contiene solo ciò che hai inviato con push.

### Che differenza c'è tra restore, revert e reset?

`restore` cambia il contenuto dei file. `revert` aggiunge un nuovo commit che ne annulla uno precedente. `reset` sposta il puntatore del branch e, con `--hard`, sovrascrive anche i tuoi file.

### Devo lasciare che lo strumento di IA esegua comandi Git?

I comandi di lettura come `git status` e `git diff` sono a basso rischio. Pensaci prima di consentire `commit` e sii severo con `push`, `reset` e `clean`, perché i loro effetti sono più difficili o impossibili da annullare.

### Posso annullare le modifiche se ho dimenticato il checkpoint?

In parte. I file tracciati possono tornare all'ultimo commit, ma così si scarta anche il tuo lavoro non committato in essi. Esegui prima `git stash push -u` per non perdere nulla, poi recupera ciò che ti serve.
