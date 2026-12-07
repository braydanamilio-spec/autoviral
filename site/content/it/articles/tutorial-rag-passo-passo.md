---
id: rag-hands-on-tutorial
title: Tutorial RAG passo passo: l'IA impara il tuo manuale
description: Tutorial RAG passo passo: dividi il manuale in chunk, calcola gli embedding, recuperali e fai rispondere l'IA dai tuoi documenti con le fonti.
date: 2026-12-23
publish_at: 2026-12-23T08:00
order: 111
category: agents-tools
tags: tutorial RAG|embedding|base di conoscenza
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: Raccogli i documenti>Dividi in chunk>Calcola e salva gli embedding>Recupera i migliori>Rispondi con le fonti
glance: Idea di base=Prima recupera, poi rispondi|Parte più difficile=Buoni chunk e documenti puliti|Controllo di sicurezza=Cita e verifica le fonti
anchors: tutorial RAG|tutorial RAG passo passo|costruire un sistema RAG|come creare un RAG|tutorial retrieval-augmented generation
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: Intermedio
verified: 2026-12-02
value: Uno script eseguibile senza dipendenze per chunking e recupero con un banco di prova recall@k, una tabella decisionale per le scelte su chunking e recupero e le falle di sicurezza (prompt injection, controllo degli accessi) che la maggior parte dei tutorial salta.
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

L'articolo di ricerca che ha dato il nome al RAG, di [Lewis e colleghi](https://arxiv.org/abs/2005.11401), abbina un generatore di testo preaddestrato a una memoria di documenti consultabile, così il modello può cercare le informazioni invece di affidarsi solo a ciò che ha memorizzato (nostra parafrasi dell'abstract). È tutta qui l'idea della retrieval-augmented generation, e puoi costruirne una miniatura funzionante in meno di un'ora. Questo **tutorial RAG passo passo** è un mini-progetto: cinque tappe, ognuna con un risultato che puoi controllare.

Se vuoi prima il concetto, leggi la nostra [spiegazione del RAG per principianti](@guide:rag).

## Cosa costruirai e cosa ti serve

Costruirai un piccolo assistente che risponde a domande su un manuale del personale e cita la sezione usata. Ha due fasi: **indicizzazione** (dividi il documento in chunk, trasformi ciascuno in un'impronta numerica chiamata embedding, li salvi) e **risposta** (calcoli l'embedding della domanda, trovi i chunk più vicini, li incolli nel prompt, dici al modello di rispondere solo a partire da quelli).

Ti servono Python 3 (solo libreria standard), un editor di testo e, facoltativamente, un assistente in chat in cui incollare il prompt finale. Tempo: da 30 a 60 minuti. La fase di embedding in questo progetto è un sostituto giocattolo a bag-of-words, così tutto gira offline; la tappa 5 mostra dove si inserisce un vero modello di embedding. Se non sei sicuro che il RAG sia lo strumento giusto, vedi la nota «Quando questo non vale» verso la fine.

Tutto ciò che segue è stato eseguito da noi in un ambiente Python 3 il 2026-12-02. Gli output mostrati sono quelli che abbiamo osservato sul piccolo file di esempio, non affermazioni sui tuoi documenti. Il manuale di esempio e le domande sono in inglese, come il codice.

## Le tappe

### Tappa 1: crea un piccolo file sorgente pulito

Salva questo come `handbook.md`. È un manuale inventato, scritto per questo tutorial:

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

Risultato atteso: un file di quattro sezioni. Con i tuoi documenti, mantieni i titoli (portano significato), elimina duplicati e vecchie versioni, converti le scansioni in testo vero con l'OCR e annota nome del file, sezione e data per le citazioni. Controlla prima la riservatezza; vedi [usare l'IA in sicurezza](@guide:safety).

### Tappa 2: dividi in chunk seguendo i titoli

Salva questo come `rag.py`. Divide in corrispondenza dei titoli markdown, poi in finestre di parole sovrapposte, e conserva il titolo come metadato:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Aggiungi questo in fondo, poi esegui `python3 rag.py`:

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

Risultato atteso (quello che abbiamo visto): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. Ogni sezione è più corta di 120 parole, quindi un chunk ciascuna. Con sezioni lunghe vedresti diversi chunk per titolo.

### Tappa 3: cerca e leggi il risultato migliore

Aggiungi alla fine del file:

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

Risultato atteso (quello che abbiamo visto): la prima riga inizia con `[Remote work]` e contiene "up to 3 days per week". Il secondo risultato era `[Annual leave]`, a ricordare che il secondo posto è spesso rumore.

### Tappa 4: metti alla prova da scettico

È nel recupero che la maggior parte dei sistemi RAG fallisce, quindi misuralo prima di toccare il prompt. Aggiungi domande con una sezione di origine nota:

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Risultato atteso (quello che abbiamo visto): `recall@1 0.8` e `recall@3 1.0`. Una domanda ha mancato il primo posto: quella sui pasti è finita su "Security", perché l'embedding giocattolo confronta le parole condivise e "meals", "business" e "trip" non compaiono nel testo di Expenses, che dice "travelling". Quell'errore è la lezione, non un difetto della tua copia. Un vero modello di embedding coglie il significato e dovrebbe cavarsela meglio; misura per scoprirlo invece di darlo per scontato. Usa da 15 a 30 domande vere sui tuoi documenti e includine alcune senza alcuna risposta. Controlla recupero, fedeltà alle fonti, rifiuti, citazioni e come aggiornerai l'indice quando cambia una regola.

### Tappa 5: componi il prompt di risposta

Incolla i chunk migliori in questo modello e invialo a un qualsiasi assistente in chat. La nostra [guida a scrivere prompt](@guide:prompts) e la [guida al prompt engineering](@guide:prompt-engineering-guide) spiegano perché c'è ogni parte, così come le [buone pratiche di prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):

```text
Sei un assistente per il nostro manuale del personale. Rispondi alla domanda usando solo
gli estratti qui sotto. Se la risposta non è negli estratti, scrivi "Non ho trovato questo
nel manuale." Dopo ogni affermazione, cita la fonte tra parentesi quadre con il nome della sezione.

Estratti:
[Remote work] Staff may work from home up to 3 days per week. ...

Domanda: Quanti giorni posso lavorare da casa?
```

Risultato atteso: una risposta come "Fino a 3 giorni a settimana [Remote work]". Poi chiedi qualcosa che il manuale non copre, per esempio il congedo parentale. Atteso: la frase di rifiuto. Se invece il modello risponde a memoria, rendi più stringente l'istruzione "solo gli estratti". Per andare oltre, sostituisci `embed` con la chiamata a un vero modello di embedding; usa lo stesso modello per chunk e domande, annotane il nome e ricalcola tutti gli embedding se lo cambi. La [guida agli embedding di OpenAI](https://developers.openai.com/api/docs/guides/embeddings) è un riferimento leggibile.

## Non ha funzionato

| Sintomo | Causa probabile | Prova |
| --- | --- | --- |
| Documento giusto, paragrafo sbagliato | Chunk troppo grandi | Chunk più piccoli lungo i titoli |
| Risposta interrotta a metà concetto | Chunk troppo piccoli, nessuna sovrapposizione | Più sovrapposizione, tieni il titolo nel chunk |
| Non trova codici e termini esatti | Gli embedding li sfumano | Aggiungi la ricerca per parole chiave (ibrida) |
| Il chunk giusto arriva solo al sesto posto | Ordinamento debole | Reranking, oppure alza k |
| Il modello ignora gli estratti | Al prompt manca un confine | Aggiungi "solo gli estratti" e la frase di rifiuto |
| `FileNotFoundError` | Cartella sbagliata | Esegui dalla cartella che contiene `handbook.md` |

Aggiungi la ricerca ibrida o il reranking solo dopo che la versione base funziona e puoi misurare la differenza.

## Approfondimento: contesto del chunk, sicurezza, costi e limiti

**Contesto perduto.** Un chunk può perdere il contesto del documento da cui proviene. Il post di Anthropic sul [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) aggiunge, prima dell'indicizzazione, una breve spiegazione di dove si colloca il chunk. Riporta che aggiungere contesto e combinare ricerca per parole chiave ed embedding ha ridotto i recuperi falliti nei test di Anthropic (per esempio dal 5,7% al 2,9% per i primi 20 chunk, e ancora di più con il reranking). Considerali risultati dell'azienda sui propri dati e misura sui tuoi.

**Sicurezza.** Tratta il testo recuperato come non attendibile: un documento può contenere istruzioni rivolte al modello (prompt injection). Applica il controllo degli accessi al momento del recupero, così le persone ottengono solo i chunk che possono leggere. Registra quali chunk sono stati usati per ogni risposta.

**Il costo come calcolo.** Il costo degli embedding è all'incirca (token totali di tutti i chunk) x (prezzo per token del fornitore), una volta, più il ricalcolo a ogni modifica. Conta i token con un tokenizzatore (vedi [token](@guide:tokens)) e controlla il prezzo attuale. Il costo di risposta cresce con k x dimensione del chunk per ogni domanda, e i chunk occupano la [finestra di contesto](@guide:context).

**Dati in tempo reale.** Se vuoi che l'assistente prenda i dati da strumenti invece che da una cartella statica, vedi il nostro [tutorial sul server MCP](@guide:mcp-server-tutorial). Il RAG riduce le allucinazioni ma non le elimina; vedi [allucinazioni dell'IA](@guide:hallucination).

**Quando questo non vale:** Se l'intero manuale sta comodamente nella finestra di contesto del modello e cambia raramente, incollarlo può essere meglio che costruire una pipeline. Se ti servono risposte esatte e strutturate come dei totali, una query a un database è lo strumento migliore. Una strada senza codice, come caricare file in un assistente basato sulle fonti, va bene per esperimenti personali ma ti dà meno controllo su chunking e recupero; costi e limiti variano, quindi controlla i prezzi, e vedi i [migliori strumenti di IA gratuiti](@guide:best-free-ai-tools).

## Parti con una checklist

Prima di puntare tutto questo su documenti veri, scorri la nostra [checklist iniziale per il RAG](@res:rag) gratuita. Trasforma le tappe qui sopra in un piano di una pagina che copre documenti, chunking, test e sicurezza, così intercetti i problemi sulla carta invece che davanti ai colleghi.

## Punti chiave

- Il RAG trova prima i pezzi pertinenti dei tuoi documenti, poi chiede al modello di rispondere a partire da quelli.
- La pipeline è: documenti puliti, chunk, embedding, ricerca, prompt con citazioni, test.
- Misura il recupero con un test di recall prima di modificare il prompt.
- Di' al modello di rispondere solo dagli estratti e di ammettere quando non trova qualcosa.
- Testa anche con domande senza risposta; il RAG riduce le allucinazioni ma non le elimina.

## Domande frequenti

### Cos'è il RAG in parole semplici?

RAG significa retrieval-augmented generation. Il sistema cerca nei tuoi documenti i passaggi più legati a una domanda e li dà all'IA perché risponda a partire da quelli, invece di affidarsi solo a ciò che ha imparato in addestramento.

### Devo saper programmare per costruire un sistema RAG?

Non per un primo esperimento. Alcuni assistenti permettono di caricare file e fare domande con citazioni. Per avere più controllo su chunking, ricerca e costi, il passo successivo è un piccolo script o un flusso low-code.

### Che differenza c'è tra RAG e fine-tuning?

Il RAG dà al modello informazioni aggiornate al momento della domanda ed è facile da aggiornare cambiando i documenti. Il fine-tuning modifica il comportamento del modello con un addestramento aggiuntivo ed è più adatto allo stile o al formato che a fatti che cambiano.

### Quanto devono essere grandi i chunk?

Non esiste una dimensione migliore in assoluto. Inizia con chunk che contengono ciascuno un'idea completa, come una sezione o pochi paragrafi, aggiungi una piccola sovrapposizione e testa il recupero con domande vere prima di modificare.

### Il RAG impedisce all'IA di avere allucinazioni?

Riduce il rischio perché il modello ha davanti il testo giusto, ma non lo elimina. Un recupero scadente, documenti mancanti o un prompt debole possono comunque produrre risposte sbagliate, quindi pretendi le citazioni e verifica le affermazioni importanti.
