---
id: ai-translation
title: Tradurre documenti con l'IA mantenendo i termini coerenti
seo_title: Tradurre documenti con l'IA: termini coerenti
description: Fissa prima un glossario, traduci a sezioni allegandolo, poi controlla termini e numeri con il codice. Con un verificatore offline eseguibile.
order: 222
category: workflows
tags: traduzione IA|glossario|documenti
tagkeys: ai-translation|glossary|documents
flow: Estrai il testo>Concorda un glossario>Traduci per sezioni>Controlla con il codice>Revisione umana
glance: Strumento chiave=un glossario approvato|Controlla=termini, numeri, segnaposto|Serve ancora=un lettore della lingua di arrivo
anchors: tradurre documenti con l'IA|glossario per traduzione IA|terminologia coerente nella traduzione|traduzione di documenti con IA
sources: DeepL API: glossari|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossari|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: buone pratiche di prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Principiante
value: Una routine che parte dal glossario e un verificatore collaudato con la sola libreria standard che gestisce i termini sovrapposti e segnala termini mancanti, numeri cambiati e segnaposto persi.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'errore più comune è incollare un lungo documento in una chat e chiedere la traduzione, senza una lista di parole. Per **tradurre documenti con l'IA** e mantenere coerente la terminologia, fai quattro cose: concorda un glossario prima di iniziare, invia il glossario pertinente con ogni sezione, controlla con il codice termini e numeri nell'output e fai rivedere il testo da qualcuno che legge la lingua di arrivo. Il glossario è la parte che si salta, ed è quella che impedisce a una funzione del prodotto di comparire con tre nomi.

## Errore 1: iniziare senza un glossario

Un modello sceglie ogni volta una parola ragionevole. Ragionevole non è lo stesso che identica, soprattutto quando il documento viene tradotto in più richieste. Scrivi i termini che non devono variare:

- nomi di prodotto, funzione e menu, compresi quelli che restano nella lingua originale;
- qualifiche e ruoli, come «owner» rispetto ad «administrator»;
- parole giuridiche, mediche o tecniche con un equivalente concordato nella tua organizzazione;
- parole ambigue, con il significato che intendi.

Bastano due colonne: termine di partenza, termine di arrivo. Tieni il file in CSV, così lo leggono persone e programmi. Puoi chiedere a un modello di proporre termini candidati dal testo di partenza, ma ogni riga dovrebbe approvarla chi conosce il settore. Una voce sbagliata del glossario viene ripetuta fedelmente ovunque.

| Termine di partenza | Francese approvato | Nota |
| --- | --- | --- |
| workspace | espace de travail | L'area condivisa, non una scrivania |
| billing account | compte de facturation | Non abbreviare in "compte" |
| workspace owner | propriétaire de l'espace de travail | Un ruolo con diritti aggiuntivi |

## Errore 2: una sola richiesta enorme, o frasi isolate

Una richiesta enorme è difficile da controllare e può raggiungere un limite di output; vedi [cosa sono i token](@guide:tokens) e [come funziona la finestra di contesto](@guide:context). Le frasi singole perdono il contesto che decide cosa significano «it» o «charge». Dividi per titolo o sezione, mantieni le interruzioni di paragrafo e numera i file.

Un prompt da adattare:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[una sezione del testo di partenza]
</document>
Traduci il documento in francese per clienti aziendali.
Usa il termine di arrivo del glossario per ogni termine di partenza, adattando solo la grammatica, per esempio la concordanza.
Mantieni invariati nel significato interruzioni di paragrafo, numeri, date e testo tra {parentesi graffe}.
Se una frase è ambigua o un termine manca nel glossario, elencalo dopo la traduzione.
```

La [guida al prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) consiglia tag in stile XML per separare le istruzioni dall'input, di mettere i documenti lunghi vicino all'inizio e di spiegare il motivo di un'istruzione. Ne parliamo in [scrivere prompt più chiari](@guide:prompts). Se chiami un modello tramite API, metti le regole permanenti in un prompt di sistema.

## Errore 3: presumere che il glossario dello strumento si comporti come credi

I servizi di traduzione dedicati hanno funzioni di glossario, con regole che conviene leggere prima. Questi punti erano sulle pagine ufficiali il 2026-12-05.

| Servizio | Cosa dice la sua pagina |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Un glossario contiene dizionari, uno per coppia di lingue, e si seleziona con `glossary_id`. La traduzione di documenti con glossario richiede `source_lang`. Dimensione massima 10 MiB; il thai non è supportato per i glossari. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Il confronto distingue maiuscole e minuscole per impostazione predefinita, e si può disattivare. Un glossario CSV o TSV unidirezionale ha due colonne e nessuna riga di intestazione. I termini più lunghi di 1024 byte sono ignorati, come anche certe stopword. |

Queste sono API per sviluppatori. Un'app o un sito per consumatori della stessa azienda può offrire funzioni diverse, quindi controlla la pagina di aiuto del prodotto che usi davvero. Piani, prezzi e lingue supportate cambiano.

## Errore 4: controllare solo rileggendo

Una traduzione scorrevole può comunque saltare una frase, trasformare 30 giorni in 60 o scambiare il nome di un ruolo. Uno script non può giudicare lo stile, ma può confrontare ciò che si conta. Quello qui sotto richiede solo Python 3.9 o successivo, senza rete e senza chiavi. Lo script:

1. carica un glossario a due colonne e rifiuta duplicati o celle vuote;
2. conta prima i termini più lunghi, così «workspace» dentro «workspace owner» non viene contato due volte;
3. confronta numeri e `{placeholders}`;
4. controlla paragrafo per paragrafo, dopo aver verificato che il numero di paragrafi coincida.

Il testo viene prima normalizzato, perché una lettera accentata può essere memorizzata come un solo carattere o come lettera più segno; la [pagina di Python su unicodedata](https://docs.python.org/3/library/unicodedata.html) spiega la forma NFC usata qui.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

Salvalo come `check_terms.py` ed esegui `python3 check_terms.py`. Output dell'esecuzione del 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Per usarlo sui tuoi file, sostituisci le tre stringhe di esempio con il contenuto del tuo glossario, della sezione di partenza e di quella tradotta, e rimuovi le due righe `assert`, che testano solo l'esempio.

### Cosa lo script non intercetta

Confronta le forme esatte delle parole. Plurali, desinenze dei casi e altre flessioni saranno segnalati come mancanti anche quando sono corretti, quindi elenca le forme che ti aspetti o tratta il rapporto come una lista da controllare. Non funziona per le lingue scritte senza spazi tra le parole, come giapponese, cinese o thai. Il confronto dei numeri ignora punti e virgole perché 1,000.5 e 1.000,5 coincidano, il che significa anche che 1.5 e 15 appaiono uguali. Numeri scritti in lettere, unità convertite e date riformattate richiedono una persona.

## Errore 5: saltare il passaggio umano e la domanda sulla privacy

Chiedi al revisore di guardare dove gli errori costano di più: negazioni, importi, scadenze, obblighi («may» contro «must»), nomi e titoli. Chiedere al modello di ritradurre il risultato può far emergere un «non» perso, ma una retrotraduzione che si legge bene non dimostra che la traduzione sia giusta. I modelli possono anche aggiungere contenuti o appianarli, il problema descritto nelle [allucinazioni dell'IA](@guide:hallucination). La nostra [checklist di fact-checking](@res:hallucination) va bene per questo passaggio.

Prima di caricare qualsiasi cosa, chiediti se il documento può uscire dalla tua organizzazione. Contratti, fascicoli del personale e informazioni sui pazienti spesso non possono. Vedi [usare l'IA in sicurezza](@guide:safety) e tieni a portata la [checklist per l'uso sicuro](@res:safety).

Se la tua fonte è una scansione, [trasforma l'immagine in testo](@guide:ocr-text) e correggi prima quel testo. Se ti serve solo il succo e non una traduzione, [riassumere il documento](@guide:ai-summarize-documents) è un compito diverso e più piccolo.

## Approfondimento: mantenere la coerenza tra versioni

Tratta il glossario come codice sorgente. Assegnagli una versione, registra chi ha approvato ogni modifica e annota quale versione è stata usata per ogni file tradotto. Quando il documento di partenza viene rivisto, traduci solo le sezioni cambiate, ma esegui il verificatore sull'intero documento, così le vecchie sezioni vengono confrontate con il nuovo glossario.

Con molti file, invia solo le righe del glossario il cui termine di partenza compare nella sezione corrente. Così le richieste restano brevi e il revisore vede più facilmente quali regole si applicavano. Conserva una coppia di traduzioni approvata per alcuni paragrafi difficili e rieseguili quando cambi modello o prompt, nel modo descritto in [testare le risposte dell'IA](@guide:llm-eval).

**Quando questo non vale:** traduzioni certificate, giurate o regolamentate hanno requisiti propri, e una bozza dell'IA da sola non li soddisfa. Chiedi all'ente destinatario cosa accetta.

## Domande frequenti

### L'IA può tradurre un intero PDF mantenendo l'impaginazione?

Alcuni servizi traducono direttamente i file di documento, ma i risultati dipendono dal formato e dal prodotto. Controlla alcune pagine con tabelle, note a piè di pagina e intestazioni prima di fidarti, e confronta i numeri con l'originale.

### Quanto deve essere grande il glossario?

Parti dai termini che causerebbero vera confusione se variassero. Una breve lista approvata e mantenuta è più utile di una lunga lista che nessuno ha controllato.

### Perché il modello ignora un termine del glossario?

Il glossario può essere sepolto in un prompt lungo, il termine può comparire in un'altra forma grammaticale, o due voci possono essere in conflitto. Invia meno voci ma pertinenti, dichiara che sono obbligatorie e controlla l'output con il codice.

### È meglio un chatbot generico o un servizio di traduzione?

Dipende dalla coppia di lingue e dal testo. Traduci la stessa pagina rappresentativa con entrambi, poi falli confrontare da un lettore della lingua di arrivo senza che sappia quale è quale.
