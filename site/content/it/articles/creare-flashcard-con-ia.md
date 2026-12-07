---
id: ai-flashcards
title: Come creare flashcard e un piano di studio con l'IA
seo_title: Creare flashcard e piano di studio con l'IA
description: Trasforma i tuoi appunti in flashcard IA verificate, esportale per Anki e crea un piano di ripasso distribuito con un breve script Python offline.
order: 225
category: workflows
tags: flashcard|studio|strumenti gratuiti
tagkeys: flashcards|study|students
flow: Scegli gli appunti>Chiedi schede con citazioni>Controlla ogni scheda>Importa>Programma i ripassi
glance: Ogni scheda richiede=una citazione dai tuoi appunti|Formato=testo separato da tabulazioni|Piano=distribuisci i ripassi, poi richiama
anchors: creare flashcard con l'IA|generatore di flashcard IA|piano di studio con l'IA|da appunti a schede Anki
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Principiante
value: Uno script eseguibile che scarta le schede IA senza riscontro nei tuoi appunti, esporta un file di testo per Anki e distribuisce i giri di ripasso prima della data d'esame.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'IA può trasformare un mucchio di appunti in flashcard su cui contare? Sì, se tratti il suo output come una bozza. La via breve per **creare flashcard con l'IA** è questa: dalle solo i tuoi appunti, chiedi un fatto per scheda più la frase esatta che lo sostiene, scarta ogni scheda la cui frase non è nei tuoi appunti, leggi tu il resto e poi distribuisci i ripassi nei giorni prima dell'esame. L'IA ti fa risparmiare la digitazione. Ricordare resta compito tuo.

Questa guida parla solo di schede e calendario dei ripassi. Per sapere cosa è consentito a scuola e dove l'IA non dovrebbe pensare al posto tuo, leggi prima [IA per studenti](@guide:ai-tools-for-students).

## Che cosa dice la ricerca sullo studio con le schede

Le flashcard sono utili perché ti costringono a richiamare una risposta invece di rileggerla. In un [articolo dell'American Educator che riassume una rassegna di ricerche](https://www.aft.org/ae/fall2013/dunlosky), John Dunlosky valuta le prove di autoverifica e la pratica distribuita (studio diluito nel tempo) tra le strategie più efficaci, e riferisce che la rilettura ha effetti incostanti. Il [manuale di Anki](https://docs.ankiweb.net/background.html) si basa sulle stesse due idee, che chiama richiamo attivo (active recall) e ripetizione dilazionata (spaced repetition).

Questa ricerca riguarda il modo in cui le persone studiano. Non riguarda le schede scritte dall'IA e non promette un voto.

## Passo 1: scegli una fonte piccola

Prendi una lezione o una sezione di capitolo. Una fonte breve è facile da controllare, e il controllo è la parte lenta. Usa i tuoi appunti o materiale che hai il permesso di caricare. Togli nomi, matricole e dati di altre persone; la [checklist per un uso sicuro dell'IA](@res:safety) ne parla. Come un sito tratta i dati personali è descritto nella sua informativa, come la nostra nella [pagina sulla privacy](@page:privacy).

Se la fonte è un PDF lungo, [riassumerlo con l'IA](@guide:ai-summarize-documents) può aiutarti a decidere quale parte conta. Crea le schede dal testo originale, non dal riassunto, così gli errori non si accumulano.

## Passo 2: chiedi schede che puoi controllare

```text
Crea flashcard dagli appunti compresi tra i marcatori. Non usare nient'altro.
Regole:
- Un fatto per scheda. Risposta di 15 parole al massimo.
- Aggiungi un terzo campo: una citazione esatta dagli appunti che sostiene la risposta.
- Salta tutto ciò che gli appunti non dicono. Non colmare le lacune.
- Scrivi le righe così: domanda | risposta | citazione
INIZIO APPUNTI
(incolla i tuoi appunti)
FINE APPUNTI
```

La citazione è la parte importante. Trasforma "è vero?" in "questa frase è nei miei appunti, e dice proprio questo?". La prima metà può controllarla uno script. La seconda ha bisogno di te.

Uno strumento ancorato alle fonti è un'altra strada. Secondo [la pagina di assistenza di Google](https://support.google.com/gemininotebook/answer/16958963?hl=en), Gemini Notebook (in precedenza NotebookLM) può generare flashcard dalle fonti che carichi, ti permette di impostare la difficoltà e cancellare schede, e offre il download in CSV. Il download può essere bloccato per alcune fonti con restrizioni. Vedi la [guida a NotebookLM](@guide:notebooklm-guide). L'ancoraggio alle fonti riduce il rischio di [contenuti inventati](@guide:hallucination); non elimina la tua revisione.

## Passo 3: controlla le schede, esportale, programma i ripassi

Salva questo come `cards.py` ed esegui `python3 cards.py`. Usa solo la libreria standard. Gli appunti e le sei schede in bozza sono **dati di esempio scritti da me a mano**; nessun modello li ha prodotti. Copia in `DRAFT` la risposta che hai ottenuto dall'IA, come tuple di domanda, risposta e citazione.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Stampa (le tabulazioni tra domanda e risposta sono mostrate come spazi):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Sopravvivono tre schede. La scheda 4 cita una frase che negli appunti non esiste. La scheda 5 ripete una domanda. La scheda 6 mette troppo in una sola risposta.

## Che cosa lo script non può cogliere

Una scheda può citare perfettamente i tuoi appunti ed essere comunque sbagliata. La citazione potrebbe non sostenere la risposta, la domanda potrebbe essere ambigua, o i tuoi appunti stessi potrebbero contenere un errore. Leggi ogni scheda tenuta e passa questa checklist:

- La citazione risponde davvero a questa domanda?
- C'è una sola risposta ragionevole?
- Capirai la domanda tra un mese, senza la lezione aperta?
- È un solo fatto, non un elenco di cinque?
- Una formula, una data o un nome corrispondono al tuo libro di testo?

| Scheda debole | Problema | Scheda migliore |
| --- | --- | --- |
| "Parlami dei token" | Nessuna risposta chiara | "Che cos'è un token?" |
| "Un embedding è un elenco di numeri?" | Si può indovinare sì o no | "Di cosa è fatto un embedding?" |
| "Elenca tutte le proprietà della finestra di contesto" | Troppi fatti | Una scheda per proprietà |

## Passo 4: importa in un'app di flashcard

L'output dello script è un file di testo separato da tabulazioni con due righe di intestazione. Per scriverlo su disco, salva il risultato di `to_anki(good)` con codifica UTF-8, per esempio `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

Il [manuale di Anki sull'importazione di testo](https://docs.ankiweb.net/importing/text-files.html) dice di usare un file di testo semplice in UTF-8 e documenta righe di intestazione come `#separator` e `#html` per Anki 2.1.54 e successivi. Dice anche che Anki usa il primo campo per trovare i duplicati e che, per impostazione predefinita, aggiorna una nota corrispondente dello stesso tipo. Controlla le opzioni di importazione prima di confermare, soprattutto se hai già un mazzo.

Anche la carta funziona. Scrivi la domanda su un lato e la risposta sull'altro.

## Passo 5: costruisci il piano di studio

La funzione `plan` assegna a ogni argomento quattro giri. Ogni giro successivo arriva almeno 1, poi 3, poi 7 giorni dopo il precedente, con al massimo tre voci al giorno. **Questi intervalli sono un esempio scelto da me, non un risultato di ricerca.** Cambiali secondo il tuo calendario. Il punto sostenuto dalle fonti citate sopra è che i ripassi sono distribuiti e richiedono il richiamo.

Se l'esame è troppo vicino, la funzione elenca ciò che non ci sta invece di nasconderlo. A quel punto decidi: meno argomenti, meno giri o più voci al giorno. Riempie i giorni nell'ordine della tua lista di argomenti, quindi metti per primi quelli più difficili o che pesano di più.

Se usi un'app con un proprio programmatore di ripetizione dilazionata, lascia che sia l'app a scandire le singole schede. Usa il calendario solo per il materiale nuovo e le prove d'esame passate.

Puoi anche chiedere a un assistente di abbozzare il piano, ma fornisci i fatti e poi controlla i conti:

```text
Data dell'esame: <data>. Giorni e minuti di studio: <elenco>.
Argomenti con la mia autovalutazione 1-5: <elenco>.
Abbozza un piano che ritorni su ogni argomento in giorni separati e inizi dal richiamo.
Elenca ciò che non ci sta. Non presumere tempo extra.
```

## Una sessione che sfrutta bene le schede

1. Leggi la domanda e di' o scrivi la risposta prima di girare la scheda.
2. Valutala con onestà. "L'avrei saputa" conta come sbagliata.
3. In caso di errore, apri gli appunti originali alla frase citata.
4. Riscrivi una scheda che ti ha confuso invece di memorizzarne la formulazione.
5. Chiudi risolvendo un problema o spiegando un'idea senza alcuna scheda.

L'ultimo passo conta perché le schede coprono fatti piccoli. Temi, dimostrazioni e risoluzione di problemi richiedono esercizio nella loro forma propria.

## Approfondimento

**Unicode e spaziatura.** Lo script normalizza il testo e ignora maiuscole e spazi ripetuti prima di confrontare le citazioni. Rifiuterà comunque una citazione con punteggiatura modificata. È voluto: guardala invece di allentare il controllo.

**`#` iniziale.** Il manuale di Anki dice che le righe che iniziano con `#` sono trattate come commenti. Se una domanda inizia con quel carattere, riformulala prima dell'esportazione.

**Citazioni brevi.** Una citazione di una sola parola supera il test e prova poco. Se succede spesso, richiedi una lunghezza minima.

**Entrambe le direzioni.** Per il lessico potresti volere termine verso definizione e definizione verso termine. Aggiungi le coppie invertite dopo il controllo e assicurati che ogni domanda invertita abbia ancora una sola risposta.

**Conserva l'indicazione della fonte.** Aggiungi a ogni scheda il capitolo o la pagina per ritrovare il passo in seguito.

**Regole del corso.** Alcuni corsi limitano il caricamento del materiale delle lezioni su servizi online. Chiedi prima di caricare, e consulta la [nota sui contenuti IA](@page:ai) di questo sito per sapere come segnaliamo il nostro uso.

## Punti chiave

- Dai all'IA solo i tuoi appunti e chiedi una citazione di supporto su ogni scheda.
- Scarta con lo script le schede senza supporto, poi leggi tu le altre.
- Tieni un fatto per scheda con una risposta chiara.
- Distribuisci i ripassi su più giorni e rispondi prima di guardare.
- Considera gli intervalli di ripasso modificabili, non una regola.

## Domande frequenti

### Le flashcard create dall'IA sono accurate?

Non automaticamente. Possono riportare male una fonte o aggiungere cose che non ha mai detto. Il controllo delle citazioni coglie le fonti mancanti, la tua lettura coglie quelle sbagliate.

### Quante schede dovrei fare?

Non esiste un numero universale. Fanne quante riesci a controllare e ripassare davvero. Elimina le schede che interrogano su minuzie di cui il tuo corso non ha bisogno.

### Mi serve Anki?

No. Va bene qualsiasi app di flashcard, un foglio di calcolo o la carta. Il file di testo di questa guida segue il formato di importazione documentato da Anki.

### L'IA può pianificare tutto il mio ripasso?

Può abbozzarlo. Le tue ore reali e i tuoi argomenti deboli li conosci tu, quindi correggilo e rivedilo dopo ogni prova.

Prossimo passo: prendi dieci frasi dai tuoi ultimi appunti e fanne cinque schede. Se vuoi anche un foglio stampabile, il [Creatore di piani di lezione e schede](/it/apps/worksheet-maker/) ti permette di scrivere le domande controllate in un documento.
