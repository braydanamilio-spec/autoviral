---
id: embeddings
title: Cosa sono gli embedding? Una piccola ricerca da provare
seo_title: Cosa sono gli embedding? Ricerca per similarità
description: Gli embedding trasformano il testo in liste di numeri per confrontare i significati. La similarità del coseno in Python, i limiti e come testarli.
order: 215
category: basics
tags: embedding|ricerca semantica|come funziona l'IA
tagkeys: embeddings|semantic-search|how-ai-works
flow: Testo>Modello di embedding>Vettore>Confronta i vettori>Risultati ordinati
glance: Embedding=una lista di numeri|Confronto con=similarità del coseno|Regola=stesso modello per tutti i vettori
anchors: cosa sono gli embedding|embedding spiegati|esempio di similarità del coseno|ricerca semantica per principianti
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Principiante
value: Un esperimento eseguibile che mette a confronto vettori basati sul significato e vettori basati solo sulla grafia, mostrando perché le parole in comune non sono il significato, più un metodo per testare un modello vero.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un **embedding** è una lista di numeri che rappresenta un pezzo di testo (o un'immagine, o un altro elemento), prodotta da un modello in modo che elementi con significato affine ricevano liste vicine tra loro. Non è un riassunto, né le parole stesse. Confronti due liste con un po' di aritmetica, e il punteggio ti dice quanto il modello le considera correlate. È il motore dietro la ricerca per significato.

Il contrasto con la ricerca ordinaria è il punto. La ricerca per parole chiave chiede: "questi testi hanno parole in comune?". La ricerca con embedding chiede: "il modello ha messo questi testi vicini?". "I cannot log in" (non riesco ad accedere) e "Reset your password" (reimposta la password) non condividono alcuna parola significativa, eppure una persona vede subito il legame.

## Una mappa, in parole semplici

Immagina di appuntare frasi su una mappa. Le frasi sulle password si raggruppano in un angolo, quelle sui rimborsi in un altro. Un embedding sono le coordinate di uno spillo. Le mappe vere hanno due coordinate; gli embedding ne hanno molte di più, spesso centinaia o migliaia.

Il [Machine Learning Crash Course di Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) descrive un embedding come un vettore in uno spazio di embedding, dove la distanza tra due elementi si può leggere come la loro similarità relativa. Avverte anche che le singole dimensioni raramente sono comprensibili come etichette del tipo "quanto è un dessert". Non aspettarti quindi che la posizione 17 significhi "denaro".

I modelli di embedding sono parenti dei [grandi modelli linguistici](@guide:llm-explained), ma l'output è diverso. Un modello di chat scrive testo. Un modello di embedding restituisce numeri. Entrambi leggono prima il testo come [token](@guide:tokens).

## A che cosa servono

La [guida agli embedding di OpenAI](https://developers.openai.com/api/docs/guides/embeddings) elenca usi come questi:

| Uso | Domanda a cui risponde |
| --- | --- |
| Ricerca | Quali testi sono più correlati alla mia richiesta? |
| Clustering | Quali messaggi formano gruppi? |
| Raccomandazioni | Cos'altro assomiglia a questo elemento? |
| Rilevamento di anomalie | Quale elemento è diverso dagli altri? |
| Classificazione | A quale etichetta è più vicino questo testo? |

Tutti e cinque sono la stessa mossa: trasformare le cose in vettori, poi confrontare le distanze.

## La similarità del coseno, una volta per tutte

Il punteggio comune è la **similarità del coseno**: quanto due frecce puntano nella stessa direzione. Moltiplica le posizioni corrispondenti, somma, poi dividi per le due lunghezze. Stessa direzione dà 1. Angolo retto dà 0. La lunghezza è ignorata, quindi `[1, 2]` e `[10, 20]` ottengono 1.

Un esempio svolto con due posizioni: prendi `a = [3, 4]` e `b = [4, 3]`. I prodotti corrispondenti sono 12 e 12, totale 24. Ogni freccia ha lunghezza 5. Il punteggio è quindi 24 diviso 25, cioè 0,96.

OpenAI raccomanda la similarità del coseno per i suoi embedding e nota che sono normalizzati a lunghezza 1, quindi un semplice prodotto scalare dà lo stesso valore. La [documentazione di Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) dice lo stesso degli embedding di Voyage AI e afferma che Anthropic non offre un proprio modello di embedding.

## L'esperimento: significato contro grafia

Ecco una ricerca minuscola che puoi eseguire con il solo Python. Ha due parti:

- **Vettori di tipo semantico** impostati da me a mano, con tre posizioni etichettate. Nessun modello li ha prodotti. Mostrano a cosa punta un buon modello di embedding.
- **Vettori basati solo sulla grafia**, calcolati dal testo: conteggi di pezzi di tre lettere. Sono calcoli veri, e non sanno nulla del significato.

Salvalo come `embed_demo.py` ed esegui `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

Stampa:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## Che cosa mostra il risultato

Il primo blocco riesce perché ho scritto la risposta nei numeri. Non è una prova su alcun modello. Mostra solo la meccanica: quando testi correlati hanno vettori vicini, la ricerca è un ordinamento per punteggio.

Il secondo blocco è la vera lezione. Usando solo la grafia, tutte e tre le richieste scelgono la frase sbagliata, con punteggi vicini a zero. Le coppie che vanno insieme condividono pochissimi pezzi di tre lettere. Colmare quel divario è il compito di un modello di embedding addestrato: impara da grandi quantità di testo quali espressioni vanno insieme, così non devi etichettare tu le posizioni.

Nota anche che ogni ricerca restituisce qualcosa. Persino un punteggio di 0,07 produce un "miglior risultato". Un sistema che non dice mai "niente di pertinente" mostrerà con sicurezza assurdità. Imposta un punteggio minimo e sceglilo dalle tue domande di prova, perché gli intervalli dei punteggi cambiano da modello a modello.

## Inserisci un modello vero

Sostituisci i vettori fatti a mano con una chiamata al modello. Tutto il resto (`cosine` e `search`) rimane. Hai due opzioni principali:

- **Un'API ospitata.** Invii testo e ricevi vettori. Controlla le condizioni sui dati e i costi attuali del fornitore prima di inviare qualcosa di privato.
- **Una libreria locale** come Sentence Transformers. La sua [pagina sulla ricerca semantica](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) spiega come mappare una raccolta e una richiesta nello stesso spazio. I file del modello vanno scaricati una volta, e la qualità varia.

Per lingue diverse dall'inglese, cerca un modello multilingue. La [pagina dei modelli pre-addestrati](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) ne elenca alcuni che coprono il vietnamita tra molte lingue e consiglia di testare i candidati sul proprio compito invece di fidarsi di una classifica.

Una regola non ammette eccezioni: calcola gli embedding di documenti e richiesta con **lo stesso modello**. Vettori di modelli diversi vivono su mappe diverse. Se cambi modello, ricalcola tutto.

Alcuni modelli vogliono sapere se un testo è una richiesta o un documento. La [pagina di Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) chiama "asimmetrica" la ricerca da domanda breve a passaggio lungo e offre metodi separati per richieste e documenti. Il parametro `input_type` di Voyage ha uno scopo simile.

## Testa prima di fidarti

Scrivi 20 richieste vere e indica quale testo dovrebbe uscire primo per ciascuna. Esegui la ricerca e conta quante volte il testo giusto è primo e quante volte è tra i primi tre. Aggiungi alcune richieste che non dovrebbero corrispondere a nulla. Poi confronta due modelli sulla stessa lista. È la stessa abitudine di qualsiasi [piccola valutazione](@guide:llm-eval).

Leggi gli errori. Le cause tipiche sono testi molto corti, testi lunghi che mescolano più argomenti, gergo interno e codici esatti. Per codici come `ERR-4012`, affianca una normale ricerca per parole chiave.

## Dove si inserisce rispetto al RAG

La generazione aumentata dal recupero (RAG) usa la ricerca con embedding per trovare passaggi e li passa a un modello di chat. Questa pagina si ferma al passo di ricerca. Per l'intera pipeline, leggi [RAG per principianti](@guide:rag) e poi costruisci il [tutorial pratico sul RAG](@guide:rag-hands-on-tutorial). Se non sai se ti serve davvero il recupero, confrontalo con le altre opzioni in [prompting, RAG o fine-tuning](@guide:choose-approach). La [checklist per iniziare con il RAG](@res:rag) aiuta a pianificare un primo progetto.

Molti progetti utili con gli embedding non richiedono un modello di chat: raggruppare ticket di supporto, individuare domande quasi duplicate o suggerire articoli correlati. Ognuno produce una lista che puoi ispezionare.

## Approfondimento

**Normalizza una volta.** Dividi ogni vettore per la sua lunghezza quando lo memorizzi. In seguito la similarità del coseno è solo un prodotto scalare, che costa meno.

**Le dimensioni costano memoria.** Un calcolo semplice: 100.000 vettori per 1.024 numeri per 4 byte sono circa 410 megabyte, prima di qualsiasi indice. Vettori più corti risparmiano spazio; misura quanta precisione perdi. Se accorci da te i vettori di OpenAI, la guida dice di normalizzare di nuovo.

**Ricerca su larga scala.** Confrontare la richiesta con ogni vettore è semplice ed esatto. La pagina di Sentence Transformers suggerisce questo approccio per raccolte fino a circa un milione di voci; oltre, valuta indici di vicini più prossimi approssimati, che cedono un po' di precisione in cambio di velocità.

**Simile non vuol dire vero.** "Il negozio è aperto la domenica" e "Il negozio è chiuso la domenica" parlano della stessa cosa e possono ottenere punteggi vicini. La similarità non è accordo né verifica dei fatti.

**I vettori memorizzati sono dati.** Trattali con la stessa cura e le stesse regole di accesso del testo da cui provengono.

## Limiti di questa pagina

I vettori impostati a mano illustrano solo la geometria. Qui non ho eseguito un vero modello di embedding, quindi questa pagina non afferma nulla su come un modello valuti le tue frasi. Esegui la tua lista di test prima di affidarti a uno.

## Punti chiave

- Un embedding è una lista di numeri disposta in modo che elementi affini siano vicini.
- La similarità del coseno confronta la direzione, non la lunghezza.
- Usa un solo modello per documenti e richieste.
- Ogni ricerca restituisce un primo risultato, quindi imposta e testa una soglia.
- Simile non significa corretto.

## Domande frequenti

### Un embedding è la stessa cosa di un token?

No. Un token è un pezzo di testo che il modello legge. Un embedding è un vettore che descrive un elemento, che può essere un'intera frase o un documento.

### Mi serve un database vettoriale?

Non per una raccolta piccola. Una lista in memoria e la funzione `search` qui sopra bastano per imparare e testare.

### Posso recuperare il testo da un embedding?

Un embedding non è progettato per essere decodificato, ma non trattarlo come anonimo. Proteggilo come il testo di origine.

### Perché il mio miglior risultato è sbagliato?

Spesso il blocco di testo copre più argomenti, il modello è debole per la tua lingua o la richiesta usa un codice esatto. Guarda gli errori e aggiungi la ricerca per parole chiave dove i termini devono corrispondere esattamente.

Prossimo passo: [come il RAG usa questa ricerca](@guide:rag).
