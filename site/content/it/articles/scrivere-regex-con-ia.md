---
id: ai-regex
title: Scrivere una regex con l'IA e testarla prima di usarla
seo_title: Scrivere regex con l'IA e testarle prima dell'uso
description: Chiedi all'IA una regex nel modo giusto, poi testala in Python: casi da accettare e da rifiutare, trappole nascoste e un timeout per gli schemi lenti.
order: 224
category: prompting
tags: regex|programmazione con IA|qualità dell'IA
tagkeys: regex|ai-coding|ai-testing
flow: Descrivi il formato>Elenca gli esempi>Chiedi uno schema>Esegui i test>Cronometra il caso peggiore
glance: Chiedi con=esempi da accettare e da rifiutare|Controlla con=re.fullmatch|Attento a=backtracking lento
anchors: scrivere regex con l'IA|generatore di regex IA|testare una regex|regex da un prompt
sources: Documentazione Python: modulo re|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: buone pratiche di prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Principiante
value: Un banco di prova eseguibile con la sola libreria standard che mostra una regex plausibile che accetta due input da rifiutare, più un test con timeout che intercetta uno schema fuori controllo.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

Quella riga sembra uno schema corretto per un codice d'ordine come `ORD-2026-0042`. In Python con `re.match`, però, accetta anche il codice seguito da un a capo, e un codice scritto con cifre arabo-indiane. Quindi la risposta breve a **come scrivere una regex con l'IA** è questa: dai all'IA il formato esatto più esempi che devono corrispondere e che non devono corrispondere, chiedi uno schema per il tuo linguaggio, poi esegui quegli esempi come test prima che lo schema tocchi dati reali. Cronometralo anche contro un input lungo che quasi corrisponde.

Questa guida costruisce quel test in un unico file Python. Usa solo la libreria standard e non richiede rete.

## Perché una regex scritta dall'IA ha bisogno di un test

Un'espressione regolare è densa. Un solo carattere cambia ciò che accetta, e uno schema sbagliato di solito non genera errori. Si limita a far passare dati cattivi o a scartare quelli buoni. Un assistente IA può produrre uno schema che si legge bene e manca comunque le tue regole, nello stesso modo in cui può affermare un [fatto sbagliato con sicurezza](@guide:hallucination). Non può conoscere regole che non gli hai mai detto.

La buona notizia è che una regex è una delle cose più facili da verificare. Per qualsiasi input la risposta è sì o no. Non devi fidarti della spiegazione che accompagna lo schema. Ti servono dei casi.

## Passo 1: scrivi le regole prima del prompt

Prenditi un minuto e scrivi il formato in frasi semplici. Per il codice d'ordine:

- Inizia con le lettere maiuscole `ORD`.
- Poi un trattino, quattro cifre, un trattino e quattro cifre.
- Cifre significa solo da 0 a 9.
- Nulla può precedere o seguire, compresi spazi e a capo.

Poi elenca esempi da entrambi i lati. I rifiuti contano di più, perché uno schema che accetta tutto supera ogni esempio positivo.

| Input | Deve corrispondere | Regola messa alla prova |
| --- | --- | --- |
| `ORD-2026-0042` | Sì | Caso normale |
| testo vuoto | No | Nulla digitato |
| `ORD-2026-42` | No | Troppo poche cifre |
| `ORD-2026-00421` | No | Troppe cifre |
| `ord-2026-0042` | No | Minuscole |
| `ORD-2026-0042` più uno spazio | No | Caratteri finali |
| `ORD-2026-0042` più un a capo | No | Interruzione di riga finale |
| Cifre arabo-indiane | No | "Cifra" più ampia di 0-9 |

## Passo 2: chiedi all'IA

Di' quale linguaggio o strumento eseguirà lo schema, perché i dialetti delle regex differiscono. Uno schema scritto per JavaScript può comportarsi diversamente in Python, in un database o in un editor di testo.

```text
Scrivi un'espressione regolare per Python 3, usata con re.fullmatch.
Formato: ORD, trattino, 4 cifre, trattino, 4 cifre. Le cifre sono solo ASCII 0-9.
Deve corrispondere: ORD-2026-0042, ORD-1999-0000
NON deve corrispondere: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (spazio finale)
Evita le ripetizioni annidate. Spiega ogni parte in una riga.
Poi elenca altri cinque input che potrebbero rompere il tuo schema.
```

La [guida al prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) descrive gli esempi come uno dei modi più affidabili per orientare l'output, e suggerisce di chiedere al modello di controllare la risposta rispetto a criteri di test. Aiuta, ma il modello che controlla sé stesso non è un test. L'ultima riga del prompt è solo una fonte di idee per altri casi. La risposta attesa per ciascuno la decidi tu. Per saperne di più su come strutturare le richieste, vedi [come scrivere prompt efficaci](@guide:prompts), oppure prepara una bozza nel [generatore di prompt IA](/it/apps/prompt-builder/).

Non incollare record reali di clienti come esempi. Inventa valori con la stessa forma, come consiglia la [checklist per l'uso sicuro dell'IA](@res:safety) per i dati privati in generale.

## Passo 3: esegui i test

Nel file qui sotto, `DRAFT` è uno schema **scritto a mano per illustrare una plausibile prima risposta**. Nessun modello l'ha prodotto, e non dice nulla su alcun prodotto. Sostituiscilo con ciò che restituisce il tuo assistente. Salva il file come `regex_test.py` ed esegui `python3 regex_test.py`.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Stampa:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

L'esecuzione richiede circa due secondi perché lo schema rischioso viene fermato dal timeout.

## Passo 4: leggi i due fallimenti

**L'a capo.** La [documentazione di Python](https://docs.python.org/3/library/re.html) dice che `$` corrisponde alla fine della stringa, o subito prima di un a capo finale. Quindi `^...$` con `re.match` accetta un codice che porta con sé un'interruzione di riga. `re.fullmatch` chiede che corrisponda l'intera stringa, che è ciò di cui ha bisogno un validatore.

**Le cifre.** La stessa documentazione dice che per gli schemi testuali `\d` corrisponde a qualsiasi cifra decimale Unicode, non solo da 0 a 9. Scrivi `[0-9]`, oppure passa il flag `re.ASCII`, quando un sistema a valle si aspetta cifre semplici.

Nessuno dei due fallimenti è visibile se provi solo il caso normale. Compaiono entrambi perché l'elenco dei casi è stato scritto a partire dalle regole, non dallo schema.

Se vuoi davvero le cifre Unicode, cambia il valore atteso nell'elenco dei casi. Il test registra la tua decisione; non la prende al posto tuo.

## Passo 5: cronometra il caso peggiore

Alcuni schemi sono corretti e comunque pericolosi. Molti motori regex lavorano con il backtracking: quando una corrispondenza fallisce, provano altri modi di suddividere il testo. La [pagina di OWASP su ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) spiega che per certi schemi il numero di percorsi cresce in modo esponenziale con la lunghezza dell'input. Il suo segnale d'allarme è un gruppo ripetuto che contiene un'altra ripetizione, o alternative sovrapposte, come `(a+)+$`.

`(\w+\s?)+` ha quella forma. Lo spazio è facoltativo, quindi una sequenza di lettere può essere divisa tra le ripetizioni del gruppo in un numero enorme di modi. Con 40 lettere seguite da `!`, la corrispondenza non è terminata entro i due secondi concessi. La riscrittura `\w+(?:\s\w+)*` richiede un separatore prima di ogni nuova parola, il che elimina l'ambiguità.

I due schemi non sono identici. Quello rischioso accetta uno spazio finale e quello più sicuro no. Ogni volta che sostituisci uno schema per motivi di velocità, riesegui i casi da accettare e da rifiutare per vedere cos'altro è cambiato.

Un test con timeout è un indizio sugli input che hai provato, non una dimostrazione. Prova lunghe sequenze di ogni classe di caratteri che il tuo schema ripete, ciascuna terminata da un carattere che forza il fallimento.

## Chiedi una riparazione, non un nuovo tentativo

Quando un caso fallisce, rimanda lo schema, l'input che fallisce, cosa è successo e cosa ti aspettavi:

```text
Schema: ^ORD-\d{4}-\d{4}$  usato con re.match
Input: "ORD-2026-0042\n"  ottenuto: corrispondenza  atteso: nessuna corrispondenza
Correggi solo questo e spiega quale parte lo ha causato.
```

Dopo la riparazione, riesegui **tutti** i casi. Una correzione per un input può romperne un altro. È la stessa abitudine di [testare un prompt prima di cambiarlo](@guide:llm-eval), solo più economica, perché la valutazione è esatta.

Tieni i casi accanto al codice. Quando in seguito qualcuno modifica lo schema, le vecchie regole vengono ancora controllate. Se usi un assistente di programmazione nel tuo progetto, la [guida a Claude Code per principianti](@guide:claude-code) mostra come fargli eseguire un file del genere per te; leggi le sue modifiche ai casi con la stessa attenzione di quelle allo schema.

## Quando una regex è lo strumento sbagliato

Usa un parser o una libreria quando l'input ha annidamenti o una grammatica pubblicata, come HTML, JSON o CSV con campi tra virgolette. Per le date, uno schema può controllare la forma, ma non che il 30 febbraio non esista; analizza il valore con `datetime`. Per gli indirizzi email, un controllo di forma non rigido più un messaggio di conferma ti dice più di uno schema lunghissimo.

## Approfondimento

**Escaping.** Scrivi gli schemi Python come stringhe raw, `r"..."`, così le barre rovesciate arrivano invariate al motore regex. Se costruisci uno schema da testo dell'utente, passa quel testo attraverso `re.escape`.

**Limiti di lunghezza.** Controlla la lunghezza dell'input prima della corrispondenza. È un limite economico a quanto può peggiorare uno schema lento, anche se gli schemi esponenziali possono bloccarsi anche su input brevi, come mostra il caso delle 40 lettere.

**Input casuali.** Oltre ai casi scelti a mano, genera molte stringhe dai caratteri usati dal tuo formato e confronta la regex con un secondo controllo più semplice scritto con `split` e `isdigit`. Ricorda che `isdigit` accetta anche cifre non ASCII, quindi controlla anche `isascii`.

**Altri motori.** Questo banco di prova verifica solo il comportamento di Python. Se lo schema girerà in un browser o in un database, esegui lì gli stessi casi.

## Punti chiave

- Scrivi le regole e i casi da rifiutare prima di leggere lo schema dell'IA.
- Valida con `re.fullmatch`, e usa `[0-9]` quando intendi cifre ASCII.
- Considera le ripetizioni annidate o sovrapposte un motivo per fare un test con timeout.
- Riesegui tutti i casi dopo ogni modifica, per quanto piccola.
- Tieni il file di test accanto al codice che usa lo schema.

## Domande frequenti

### Posso fidarmi di una regex che l'IA spiega chiaramente?

Non sulla base della sola spiegazione. Una spiegazione chiara può descrivere ciò che l'autore intendeva e non ciò che fa il motore. Esegui i casi.

### Quanti casi di test bastano?

Non c'è un numero fisso. Copri ogni regola con almeno un input che viola solo quella regola, più l'input vuoto, caratteri in più a entrambe le estremità e un input lungo che quasi corrisponde.

### È sicuro incollare i miei dati nel prompt?

Usa valori inventati con la stessa forma. Leggi le condizioni sui dati del servizio prima di condividere qualcosa di reale, e guarda come questo sito usa l'IA nella [pagina sui contenuti IA](@page:ai).

### E se non uso Python?

Il metodo è lo stesso: un elenco di input con i risultati attesi, eseguito nel motore che userà lo schema.

Prossimo passo: esercitati su un formato del tuo lavoro. Hai finito quando sai dire quale regola protegge ogni caso rifiutato.
