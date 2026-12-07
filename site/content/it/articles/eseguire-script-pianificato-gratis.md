---
id: schedule-scripts
title: Eseguire uno script a orari fissi gratis: un runbook
seo_title: Eseguire uno script pianificato gratis: runbook
description: Pianifica uno script con cron, launchd, Utilità di pianificazione o GitHub Actions, aggiungi log e heartbeat e segui un runbook se un job si ferma.
order: 232
category: workflows
tags: cron job|pianificazione attività|scripting
tagkeys: cron|task-scheduling|scripting
flow: Esegui a mano>Avvolgi con log e lock>Scegli uno scheduler>Prova subito>Controlla l'heartbeat
glance: Costo=Gratis sul tuo computer|Rischio principale=Guasto silenzioso|Controlla prima=La macchina era sveglia
anchors: eseguire uno script a orari fissi|cron job per principianti|pianificare uno script Python|launchd o cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Principiante
value: Un wrapper per job eseguibile, solo libreria standard, con lock, log e controllo di obsolescenza, più un runbook sintomo per sintomo per i job non partiti.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Come si fa a eseguire uno script ogni mattina senza pagare un server? Usa lo scheduler che il tuo sistema ha già: **cron** su Linux, **launchd** su Mac, l'**Utilità di pianificazione** (Task Scheduler) su Windows. Se il tuo computer è spesso spento, l'alternativa gratuita da valutare è un workflow pianificato di GitHub Actions. In ogni caso, richiama lo script con il percorso completo, scrivi un log e tieni traccia dell'ultimo successo, così ti accorgi quando si ferma.

Il wrapper Python qui sotto l'abbiamo eseguito. Gli snippet per cron, launchd, Utilità di pianificazione e GitHub Actions seguono la documentazione e le pagine di manuale collegate, ma non li abbiamo eseguiti come job pianificati: prova quindi ciascuno sul tuo sistema.

Questa pagina è un runbook. Prima configuri il job in modo che un guasto sia visibile. Poi, quando qualcosa va storto, risali dal sintomo alla causa.

## Scegli dove far girare il job

| Opzione | Adatta a | Limite principale |
| --- | --- | --- |
| cron | Macchine Linux sempre accese | Le esecuzioni perse durante la sospensione vengono saltate |
| launchd | macOS | Un file property list è più prolisso |
| Utilità di pianificazione | Windows | Contano le impostazioni di account e accesso |
| GitHub Actions | Job che non richiedono file locali | Le esecuzioni possono ritardare o saltare |

Se il job legge file sul tuo portatile, tienilo sul portatile. Se chiama soltanto servizi web pubblici, un runner ospitato può andare bene. Per i flussi che collegano app senza codice, leggi [come funziona l'automazione con l'IA](@guide:automation) prima ancora di scrivere uno script. Il [pianificatore gratuito della prima automazione](@res:automation) ti aiuta a mettere per iscritto l'attivatore, i passaggi e il piano in caso di guasto.

## Prima di pianificare: rendi il job sicuro senza sorveglianza

Uno scheduler avvia il tuo script mentre nessuno guarda. Controlla prima questi punti:

- Funziona da qualsiasi cartella, perché costruisce i percorsi a partire dalla propria posizione.
- Non aspetta mai input da tastiera.
- Termina con un codice di uscita diverso da zero quando fallisce.
- Non fa danni se viene eseguito due volte nello stesso giorno.
- Legge i segreti da un luogo protetto, non dalla riga di comando. Vedi [come conservare le chiavi API in modo sicuro](@guide:api-key-safety).

Il wrapper qui sotto gestisce le parti che di solito si saltano. Prende un lock, così due copie non possono sovrapporsi. Scrive un log con rotazione, così il file non cresce all'infinito. Registra l'ultimo successo e sa dirti quando quella registrazione è troppo vecchia. Salvalo come `job.py` ed esegui `python3 job.py`. Usa solo la libreria standard e non richiede la rete.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Stampa:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

Per l'uso reale, sostituisci il blocco dimostrativo con il tuo compito. Usa una cartella fissa come `Path(__file__).resolve().parent` e chiudi con `raise SystemExit(run_job(my_task, folder))`. Un job giornaliero si può controllare con un limite di 26 ore, che lascia un po' di margine. La [documentazione di RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) spiega le due impostazioni di dimensione.

## Configurare cron su Linux

Apri la tua tabella con `crontab -e`. Ogni riga ha cinque campi orari e poi il comando: minuto, ora, giorno del mese, mese, giorno della settimana. Questa riga parte ogni giorno alle 06:17:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

Il [manuale di crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) elenca trappole che vale la pena conoscere. Un `%` senza escape nel comando diventa un a capo, quindi scrivi `\%`. L'ultima riga deve terminare con un a capo. Se limiti sia il giorno del mese sia il giorno della settimana, il job parte quando uno dei due corrisponde. Inoltre cron imposta `SHELL` su `/bin/sh`, non sulla shell in cui scrivi tu. Non fare affidamento sul `PATH` del terminale: usa percorsi completi, che trovi con `which python3`.

## Configurare launchd su Mac

La [guida archiviata di Apple ai job pianificati](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) preferisce launchd e definisce cron deprecato. Salva questo come `~/Library/LaunchAgents/local.daily-job.plist`, con i tuoi percorsi:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Caricalo con `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Avvialo subito con `launchctl kickstart gui/$(id -u)/local.daily-job`. Ispezionalo con `launchctl print` e lo stesso target. `launchctl bootout` con quel target lo rimuove.

macOS può impedire a un job in background di leggere le cartelle Scrivania, Documenti o Download, quindi tieni lo script e i suoi file altrove, per esempio in `~/jobs`.

Secondo il manuale di `launchd.plist` su macOS, un job a calendario perso durante la sospensione parte quando il Mac si risveglia. Un job con `StartInterval` perde quell'attivazione. Nessuno dei due viene eseguito mentre il Mac è spento.

## Configurare l'Utilità di pianificazione su Windows

Dal prompt dei comandi, questo crea un'attività giornaliera:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Sostituisci il percorso di Python con quello mostrato da `where python`. Al primo tentativo usa percorsi senza spazi, così eviti virgolette annidate. Il riferimento di `schtasks create` su Microsoft Learn avverte che `schtasks` non verifica né i percorsi dei file né le password, quindi un'attività può essere creata e non funzionare mai. Nell'output di `/v`, controlla **Logon Mode** (modalità di accesso): `Interactive only` (impostato da `/it`) significa che l'attività parte solo mentre quell'utente ha effettuato l'accesso. Su un portatile, apri anche l'app Utilità di pianificazione e controlla la scheda **Conditions** (Condizioni; l'impostazione sull'alimentazione di rete) e la scheda **Settings** (Impostazioni; esecuzione dopo un avvio mancato) dell'attività, altrimenti un'esecuzione a batteria o durante la sospensione può semplicemente non avvenire.

## Usare GitHub Actions quando il computer è spento

Metti un file di workflow in `.github/workflows/`:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

La [documentazione dell'evento schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) dice che gli orari sono in UTC a meno che tu non imposti un fuso orario, e che l'intervallo minimo è di cinque minuti. Le esecuzioni pianificate usano solo il branch predefinito. Possono ritardare quando il carico è alto, soprattutto all'inizio di un'ora, e alcune possono essere scartate. In un repository pubblico la pianificazione viene disattivata dopo 60 giorni senza attività.

Quanto ai costi, la [pagina di fatturazione di GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) dice che i runner standard ospitati sono gratuiti per i repository pubblici. I repository privati nel piano gratuito hanno una quota mensile limitata. Controlla la pagina prima di farci affidamento. Non aspettarti che i file scritti da un'esecuzione siano presenti in quella successiva: salva i risultati in un posto durevole. Non hai mai usato i repository? Parti dalle [basi di Git](@guide:git-for-ai-coding).

## Runbook: il job non è partito

Procedi in quest'ordine e fermati alla prima risposta.

1. **Eseguilo a mano** con l'esatto comando usato dallo scheduler. Se fallisce qui, è un problema dello script.
2. **Guarda i log.** Nessuna nuova riga significa che lo script non è mai partito. Una riga "skipped" significa che il lock era occupato. Una riga "failed" riporta l'errore. Uno "start" senza né "done" né "failed" significa che è ancora in esecuzione, è bloccato o è stato terminato.
3. **Controlla la macchina.** A quell'ora era accesa e sveglia?
4. **Controlla la pianificazione.** Verifica il fuso orario e i cinque campi.
5. **Controlla l'ambiente.** Confronta percorsi completi, cartella di lavoro, account utente e permessi.
6. **Avvialo adesso** con il comando di esecuzione dello scheduler, poi rileggi il log.

## Runbook: è partito ma ha fatto la cosa sbagliata

| Sintomo | Causa probabile | Prima azione |
| --- | --- | --- |
| "command not found" | `PATH` corto nello scheduler | Usa percorsi completi |
| "file not found" | Cartella di lavoro diversa | Costruisci i percorsi da `__file__` |
| Sempre "skipped" | Lock lasciato da un'esecuzione terminata | Verifica che non giri nulla, elimina il lock |
| Funziona solo a mano | Variabili o permessi mancanti | Registra l'utente e i nomi delle variabili, mai i valori |
| Le chiamate web falliscono a raffica | Limite di richieste | Aggiungi [retry con backoff](@guide:rate-limit-429) |
| Output duplicato | Due scheduler hanno lo stesso job | Rimuovine uno |

Dopo ogni correzione, avvia un'esecuzione e leggi il log. Scrivi una riga su cosa si era rotto e cosa hai cambiato.

## Approfondimento

Il file di heartbeat serve solo se qualcosa lo legge. Un secondo job pianificato, più semplice, può chiamare `is_stale` e avvisarti. Se entrambi stanno su un solo computer, si fermano entrambi quando si ferma lui. Per qualsiasi cosa importante, metti il controllo su una macchina o un servizio diverso.

Il lock qui è volutamente semplice. Considera abbandonato un lock più vecchio di un'ora, quindi alza quel limite se il tuo job può durare di più. Due processi potrebbero anche contendersi la rimozione di un vecchio lock. Se una sovrapposizione danneggerebbe i dati, usa invece una transazione di database o un lock del sistema operativo.

Il passaggio all'ora legale può far sì che un orario locale si ripeta due volte o non esista affatto. Pianificare lontano dalle ore del cambio, o usare UTC, evita il problema.

## Punti chiave

- Per prima cosa esegui lo script a mano con l'esatto comando dello scheduler.
- Registra l'avvio, il risultato e l'ultimo successo.
- Dai per scontato che la macchina possa essere in sospensione e decidi se un'esecuzione persa conta.
- Rivedi qualsiasi script scritto da un'IA prima di lasciarlo senza sorveglianza, con questa [routine di revisione del codice](@guide:review-ai-code).

## Domande frequenti

### Un cron job viene eseguito se il computer è in sospensione?

Il semplice cron lo salta e aspetta il successivo orario pianificato, secondo la guida di Apple. Su macOS, un job a calendario di launchd parte dopo il risveglio. Nessuno dei due viene eseguito mentre la macchina è spenta.

### Su Mac è meglio cron o launchd?

Apple raccomanda launchd. cron va ancora bene per un rapido esperimento personale, ma launchd gestisce meglio la sospensione per i job a calendario.

### Posso pianificare uno script Python gratis senza un server?

Sì. Usa lo scheduler del tuo computer, oppure un workflow pianificato di GitHub Actions entro i limiti descritti sopra.

### Come faccio a sapere che un job pianificato si è fermato in silenzio?

Registra l'ora di ogni successo e controllane l'età da un altro posto. Una casella senza messaggi di errore non dimostra che il job sia stato eseguito.
