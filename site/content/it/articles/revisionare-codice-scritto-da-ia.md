---
id: review-ai-code
title: Come revisionare il codice scritto dall'IA prima di fidarti
seo_title: Revisionare il codice dell'IA prima di fidarti
description: Revisiona il codice dell'IA in ordine fisso: ambito, test, dipendenze, righe rischiose, prova reale. Con uno scanner Python per i diff.
order: 221
category: workflows
tags: revisione del codice|Programmazione|test
tagkeys: code-review|coding
flow: Controlla l'ambito>Controlla i test>Controlla i pacchetti>Leggi le righe>Esegui
glance: Leggi prima=l'elenco dei file modificati|Allarme=un test cancellato|Prova=l'hai eseguito tu
anchors: revisionare codice generato dall'IA|come fare code review del codice IA|posso fidarmi del codice IA|checklist revisione codice IA
sources: Google: cosa cercare in una code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: revisionare codice generato dall'IA|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: buone pratiche|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Intermedio
value: Un ordine di revisione con condizioni di stop e uno scanner Python solo con la libreria standard che indica le righe del diff da leggere per prime.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Il tuo strumento di IA ha appena modificato diversi file e dice che funziona tutto. Prima di crederci, **controlla cinque cose in quest'ordine: l'ambito della modifica, i test, le nuove dipendenze, le righe rischiose e il comportamento quando lo esegui tu**. Fermati e rimandalo indietro appena una fallisce. Non accettare codice che non sai spiegare.

Questa pagina riguarda come giudicare una modifica. Non dipende dallo strumento che l'ha scritta. Se prima ti serve una via per annullare, crea un [checkpoint con Git](@guide:git-for-ai-coding).

## La checklist di revisione

- I file modificati corrispondono al compito, senza extra non spiegati.
- Nessun test è stato cancellato, saltato o indebolito.
- Ogni nuova dipendenza esiste, è quella che intendevi ed è necessaria.
- Nessun segreto, controllo di sicurezza disattivato o errore ingoiato in silenzio.
- Sai spiegare ogni riga modificata con parole tue.
- Hai eseguito i test e provato la funzione, anche con un input sbagliato.

L'ordine è voluto. I primi controlli sono rapidi e possono respingere una modifica prima che tu spenda tempo a leggerla con attenzione.

## 1. Controlla l'ambito

```bash
git status --short
git diff HEAD --stat
```

I file non tracciati compaiono in `git status` ma non in `git diff`, come lascia intendere il [manuale di git diff](https://git-scm.com/docs/git-diff), che confronta solo commit, area di staging e file tracciati. Esegui `git add -N .` per rendere visibili nel diff i file nuovi e `git reset -q` quando hai finito di leggere. Il reset toglie tutto dallo staging e lascia stare i tuoi file. Non saltarlo: finché un file nuovo è marcato solo così, `git restore --staged --worktree` e `git reset --hard` lo cancellano e `git stash` fallisce. Se lo strumento ha già fatto commit, usa `git diff <checkpoint>..HEAD --stat`.

Di ogni file chiediti: perché doveva cambiare? Una correzione di bug che riscrive anche la configurazione, riformatta un'intera cartella o modifica uno script di build merita una domanda. Le grandi modifiche miste sono difficili da revisionare. Chiedi di rimuovere le parti non pertinenti o di dividerle in commit separati.

## 2. Controlla i test prima del codice

Apri per prime le modifiche ai test. La [guida di GitHub alla revisione del codice generato dall'IA](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) mette in guardia in modo specifico dai test rimossi o saltati per far passare una build. Fai attenzione anche a un valore atteso cambiato per adattarsi a un output sbagliato e a un mock che sostituisce proprio la cosa sotto test.

La [guida di Google per i revisori](https://google.github.io/eng-practices/review/reviewer/looking-for.html) chiede se i test fallirebbero davvero se il codice si rompesse. Puoi verificarlo direttamente: annulla la correzione, tieni il nuovo test ed eseguilo. Un test che passa ancora non dimostra nulla sulla correzione.

I test superati mostrano solo che i casi testati passano. Se lo stesso strumento ha scritto sia il codice sia i test, possono condividere lo stesso malinteso. Aggiungi almeno un caso tuo, preso dal requisito e non dal codice.

## 3. Controlla ogni nuova dipendenza

Guarda `requirements.txt`, `pyproject.toml`, `package.json` o equivalenti, e le nuove righe di import. Il codice generato può nominare un pacchetto o una funzione che non esiste. La guida di GitHub cita anche lo slopsquatting, che definisce un attacco teorico con pacchetti falsi o malevoli. Il timore è che qualcuno pubblichi un pacchetto con un nome che i modelli tendono a inventare.

Prima di installare, trova il pacchetto sul suo registro ufficiale. Conferma la grafia, il link al sorgente del progetto, la manutenzione e la licenza. Esistere non basta, perché esiste anche un pacchetto malevolo. Chiediti se basterebbe la libreria standard o un pacchetto che usi già.

## 4. Scansiona, poi leggi le righe rischiose

Lo script qui sotto legge un diff e indica le righe che meritano attenzione per prime. Usa solo la libreria standard, funziona offline e non esegue il tuo codice.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Salvalo come `diff_scan.py` ed esegui `python3 diff_scan.py` senza argomenti per scansionare l'esempio incorporato:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Poi eseguilo sulla tua modifica, scrivendo il diff fuori dal progetto:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

Per le righe rimosse il numero si riferisce al file vecchio; per quelle aggiunte, al nuovo. Una voce `dependency-file` usa 0 perché segnala l'intero file.

È una ricerca di schemi, non uno strumento di sicurezza. Non vede errori di logica, la maggior parte dei segreti e molti linguaggi, e può segnalare righe innocue. Un'asserzione modificata appare come `test-removed` anche quando quella nuova va bene. **Un rapporto vuoto non significa che il codice sia sicuro.** Cancella poi il file diff se può contenere dati privati.

### Leggi ciò che lo scanner non può giudicare

Ora leggi tutto il diff. Per ogni nuovo pezzo di logica chiediti:

- Che cosa succede con input vuoto, mancante, enorme o ostile?
- Dove l'input dell'utente raggiunge una query al database, un comando di shell, un percorso di file o una pagina web?
- Chi può chiamarlo, e dove viene controllato?
- Che cosa succede se la chiamata di rete o la scrittura del file fallisce a metà?
- Esiste già altrove nel progetto?

Anche la complessità è un rilievo. La guida di Google considera troppo complesso il codice che chi legge non capisce in fretta, e mette in guardia dal costruire per esigenze che non hai ancora. Chiedi la versione più semplice.

## 5. Eseguilo tu

Esegui i test nel tuo terminale. Poi usa la funzione come farebbe un utente: il caso normale, un input vuoto, un tipo sbagliato e un'azione ripetuta. Usa dati e credenziali di prova, mai quelli di produzione.

Un messaggio che dice «tutti i test passano» è un'affermazione. L'output sul tuo schermo è la prova. Se il progetto non ha test, annota i passi che hai provato e i risultati, così puoi ripeterli dopo la modifica successiva. Per le funzioni che chiamano un modello, aiutano alcuni esempi fissi, come in [valutare un LLM](@guide:llm-eval).

Eseguire codice sconosciuto ha un rischio proprio. Leggi gli script di installazione e i nuovi comandi di shell prima di lanciare qualcosa, e preferisci un ambiente isolato senza segreti veri.

## Quando respingere invece di riparare

Rimanda indietro la modifica, o ricomincia, quando non sai spiegarla, quando tocca molto più del compito, quando i test sono stati indeboliti senza motivo, o quando ripararla richiederebbe più tempo che riscriverla. Dai un motivo preciso: «il test sull'importo negativo è stato rimosso, ripristinalo e correggi la funzione».

Commisura lo sforzo al rischio. Uno script usa e getta su dati copiati richiede un passaggio più leggero. Login, pagamenti, permessi, cancellazione di dati e migrazioni richiedono una persona che conosca quell'area. Se non sei tu, dillo e chiedine una.

## Approfondimento: un secondo revisore

Un revisore fresco aiuta perché non ha seguito il ragionamento che ha prodotto il codice. Le [buone pratiche di Claude Code](https://code.claude.com/docs/en/best-practices) descrivono la revisione di un diff in un subagente nuovo, e avvertono anche che un revisore a cui si chiede di trovare problemi tenderà a trovare qualcosa. Chiedigli di riferire le lacune che incidono sulla correttezza e verifica da te ogni rilievo.

Un modello revisore può sbagliare con sicurezza, per le ragioni spiegate nelle [allucinazioni dell'IA](@guide:hallucination). Aggiunge un paio d'occhi; non si assume responsabilità. Anche commenti o documenti dentro il codice possono tentare di pilotarlo, come descritto nella [prompt injection](@guide:prompt-injection).

Per scegliere tra assistenti, esegui [lo stesso test di programmazione](@guide:chatgpt-vs-claude-coding) sul tuo compito. Per le abitudini di sessione su pianificazione e lettura delle modifiche, tieni a portata la [scheda di Claude Code](@res:claude-code), e guarda il [progetto per la prima sessione](@guide:claude-code) se il flusso da terminale è nuovo per te.

## Domande frequenti

### Posso revisionare codice dell'IA se sono un principiante?

Puoi controllare ambito, test cancellati, nuovi pacchetti e comportamento. Chiedi allo strumento di spiegare le righe, poi conferma la spiegazione nella documentazione ufficiale. Per sicurezza o denaro, fatti aiutare da un revisore esperto.

### Basta che i test passino?

No. I test coprono solo i casi che contengono. Leggi cosa asseriscono, aggiungi un tuo caso e prova la funzione a mano.

### L'IA dovrebbe revisionare il proprio codice?

Può cogliere qualche errore, soprattutto in una sessione nuova. Tratta il risultato come suggerimenti. Non sostituisce la tua lettura e la tua esecuzione dei test.

### Quanto codice devo revisionare alla volta?

Abbastanza poco da capirlo fino in fondo. Se l'attenzione cala, chiedi una modifica più piccola. Diversi commit piccoli si controllano e si annullano più facilmente di uno grande.
