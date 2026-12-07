---
id: rag
title: Costruisci un piccolo RAG sui tuoi documenti e mettilo alla prova
description: Costruisci un piccolo RAG in circa 25 righe di Python, esegui un set di test di 17 domande e scopri dove fallisce il recupero: 11 domande letterali su 12 centrate, 0 parafrasi su 5.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: RAG | recupero | set di test | chunking | embedding | valutazione
value: Un retriever eseguibile di 25 righe, un set di test di 17 domande con i nostri risultati reali e un modo per distinguere i fallimenti del recupero da quelli della generazione.
image: /img/resources/rag-starter-checklist.svg
image_alt: Flusso da documenti a chunk, a indice, ai risultati migliori, con punteggi di test di 11 su 12 per le domande letterali e 0 su 5 per quelle parafrasate.
---

Abbiamo costruito un piccolo RAG su tre documenti brevi e gli abbiamo fatto 17 domande. Su 12 domande che riutilizzavano le parole dei documenti, il chunk (blocco di testo) giusto è arrivato primo 11 volte. Su 5 domande che dicevano la stessa cosa con altre parole, è arrivato primo **0 volte**. Questo divario è la vera lezione del RAG: la pipeline è facile, ed è il set di test a dirti se funziona.

![Pipeline del piccolo RAG e i nostri risultati di test|Documenti, chunk, indice, risultati migliori e punteggio sulle 17 domande](/img/resources/rag-starter-checklist.svg)

Questo è un mini-progetto. Costruirai il retriever, scriverai un set di test, leggerai i risultati e deciderai che cosa cambiare. Se vuoi prima il concetto, leggi [Il RAG per principianti](@guide:rag). Se ti serve un tutorial completo con un manuale, vedi [il tutorial sul RAG passo dopo passo](@guide:rag-hands-on-tutorial).

## Perché partire da una versione minuscola

RAG significa: prima che il modello risponda, il tuo codice cerca il testo più pertinente e lo mette nel prompt. La maggior parte dei fallimenti avviene in quella ricerca, non nel modello. Una versione minuscola ti permette di vedere la ricerca fallire, su dati abbastanza piccoli da poterli leggere di persona.

**Il nostro insieme di documenti.** Le tre checklist originali di questa famiglia di risorse (RAG, finestra di contesto, prompt caching), così com'erano prima di questa riscrittura. Dopo la divisione sulle intestazioni `##` e l'eliminazione delle sezioni sotto le 8 parole, avevamo **16 chunk** e circa 450 parole di contenuto. È poco, ma è testo reale con vere sovrapposizioni tra gli argomenti (tutti e tre citano «prompt», «domanda» e «risposta»), ed è proprio questo a rendere difficile il recupero.

## Passo 1: decidi se ti serve davvero il RAG

- **Il materiale è troppo grande per essere incollato in ogni prompt.** Perché: incollare è più semplice e spesso è meglio. Verifica: conta i token (circa 100 token ogni 75 parole inglesi, secondo l'[articolo di aiuto di OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Se tutto entra nella finestra del tuo modello con spazio per la risposta, incolla e fermati. Vedi la guida «Prompting, RAG o fine-tuning a confronto».
- **Un solo caso d'uso, piccolo e reale.** Perché: «chatta con tutti i nostri documenti» non si può testare. Verifica: riesci a scrivere 20 domande per quel caso.
- **Chi può vedere quali documenti.** Perché: il recupero ignora i permessi, a meno che tu non li aggiunga. Verifica: scegli due utenti con diritti diversi e controlla che un chunk di un file riservato non arrivi mai nel prompt dell'altro utente.

## Passo 2: prepara e dividi

Prima pulisci: rimuovi menu, duplicati e versioni vecchie. Poi dividi lungo titoli e paragrafi, con un po' di sovrapposizione se le sezioni sono lunghe. Ogni chunk conserva il nome del file e il titolo, così una risposta può citarlo. Il nostro script lo fa in poche righe.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Lo abbiamo eseguito il 2026-12-02 con Python 3. Assegna ai chunk un punteggio in base alle parole condivise, pesate per rarità (un punteggio in stile TF-IDF). **Non usa embedding**, quindi è un retriever a parole chiave. È voluto: è la base di partenza che un modello di embedding deve battere.

## Passo 3: calcola gli embedding e archiviali (la versione reale)

In un RAG di produzione sostituisci `score` con questo: calcoli una volta sola l'embedding di ogni chunk con un unico modello di embedding, archivi i vettori in un indice, calcoli l'embedding di ogni domanda con **lo stesso modello** e prendi i chunk più vicini. Mescolare due modelli dà distanze prive di significato. Verifica: salva il nome del modello accanto all'indice e rifiuta di interrogarlo con un modello diverso.

## Passo 4: rispondi a partire dai passaggi

Invia al modello i 3-5 chunk migliori con istruzioni rigorose. Usa la ricerca ibrida (parole chiave più vettori) se contano termini esatti, come i codici prodotto. Il prompt:

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

Verifica: fai una domanda la cui risposta non sta nei tuoi documenti. La risposta giusta è «Non l'ho trovata». Se il modello risponde comunque, rendi più rigoroso il prompt prima di toccare qualsiasi altra cosa.

## Passo 5: il set di test e i nostri risultati

Scrivi 20 domande con una risposta nota e una fonte nota. Noi ne abbiamo scritte 17: 12 che riutilizzano le parole dei documenti e 5 parafrasi. Per ciascuna abbiamo registrato la posizione del chunk corretto.

| Insieme di domande | Domande | Chunk giusto al 1º posto | Chunk giusto nei primi 3 |
| --- | --- | --- | --- |
| Letterali (riusano le parole del documento) | 12 | 11 | 12 |
| Parafrasate (stesso significato, altre parole) | 5 | 0 | 1 |

Quattro delle parafrasi e dove sono finite:

| Domanda | Chunk corretto | Posizione ottenuta (su 16) |
| --- | --- | --- |
| Which things get billed against my token budget? | What fills the window | 6 |
| My bill did not drop after the change, what now? | Verify (caching) | 12 |
| How do I stop the bot from making things up? | Prompt for the generation step | 16 |
| Is it safe to ship this to customers? | Launch | 15 |

Posizione 16 su 16: il chunk corretto è arrivato ultimo. Questi sono **problemi di recupero**: il passaggio giusto non è mai arrivato al modello, quindi nessuna modifica al prompt può risolverli. Segna ogni errore come recupero (chunk sbagliati) o generazione (chunk giusti, risposta sbagliata). La correzione dipende da quale dei due è.

**Avvertenza.** Abbiamo scritto le 12 domande letterali dopo aver letto i chunk, quindi quel punteggio è ottimistico. Gli utenti reali parlano più come le parafrasi.

## Passo 6: cambia una cosa alla volta

Prossimi esperimenti, in quest'ordine, ciascuno rieseguito sulle stesse 17 domande:

1. Sostituisci il punteggio a parole chiave con gli embedding. Le parafrasi dovrebbero migliorare.
2. Aggiungi la ricerca ibrida, così i termini esatti continuano a corrispondere.
3. Prova diverse dimensioni dei chunk. Troppo piccoli perdono il contesto; troppo grandi diluiscono la corrispondenza.
4. Aggiungi un re-ranker sui primi 10 per scegliere i 3 migliori.
5. Solo dopo modifica il prompt.

Se una modifica aiuta un insieme e ne peggiora un altro, tieni l'impostazione precedente. Se cambi due cose insieme, non saprai quale ha funzionato.

## Prima del lancio

Mostra le fonti agli utenti, dai loro un modo per segnalare una risposta sbagliata, rimuovi o etichetta le versioni vecchie dei documenti e controlla l'informativa sulla privacy di ogni fornitore coinvolto. La lista stampabile qui sotto contiene l'elenco completo.

## Errori comuni

- Fare il test con domande copiate dai documenti e poi fidarsi del punteggio.
- Cambiare chunking e prompt nella stessa esecuzione.
- Lasciare nell'indice versioni vecchie dei documenti.
- Nascondere le fonti: senza una citazione nessuno può verificare una risposta.
- Saltare il test del «non trovato», così il bot inventa le risposte.

## Approfondimento

**Metriche.** I numeri qui sopra sono il tasso di successo a k (il chunk giusto è tra i primi k?). Se ci sono più chunk pertinenti per domanda, aggiungi il richiamo a k e un punteggio sensibile alla posizione. Tienili separati dalla qualità della risposta, che richiede una valutazione umana o con una griglia.

**Recupero contestuale.** Il [post di Anthropic sul contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) descrive come aggiungere un breve contesto specifico del chunk prima di calcolare l'embedding, per ridurre gli errori dovuti al contesto perso. Provalo sul tuo set; non dare per scontato che i miglioramenti si trasferiscano.

**Sicurezza.** Il testo recuperato è un input non attendibile. Un documento può contenere istruzioni rivolte al modello, e i chunk dei file riservati vanno filtrati prima che arrivino nel prompt.

**Quando questo non vale:** se i tuoi dati entrano nella finestra, se ti servono risposte esatte da un database (usa SQL) o se ti serve una nuova competenza invece di nuovi fatti, il RAG è probabilmente lo strumento sbagliato.

## Domande frequenti

### Quante domande di test mi servono?

Parti da 20: abbastanza per vedere uno schema, poche abbastanza da valutarle a mano. Più avanti aggiungi al set ogni fallimento reale degli utenti.

### Un retriever a parole chiave è «vero» RAG?

La fase di recupero può essere a parole chiave, vettoriale o ibrida. La nostra versione a parole chiave è una base da battere, non una raccomandazione.

### Perché il recupero è fallito se la risposta era nei documenti?

La domanda e il passaggio hanno lo stesso significato ma non le stesse parole. Di solito aiutano gli embedding, la ricerca ibrida e titoli dei chunk migliori. Misura, non tirare a indovinare.

### Mi serve un database vettoriale?

Per qualche centinaio di chunk bastano un file e un indice in memoria. Passa a un database vettoriale quando dimensioni o velocità ti ci costringono.

### Il RAG può eliminare del tutto le allucinazioni?

No. Le riduce dando al modello delle fonti, ma il modello può comunque interpretare male i passaggi. Le citazioni permettono ai lettori di verificare. Vedi [Le allucinazioni dell'IA spiegate](@guide:hallucination).

**Fonti (controllate il 2026-12-02)**

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OpenAI API docs: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

I nostri numeri di test vengono da un'esecuzione dello script qui sopra il 2026-12-02. Valgono solo per quel piccolo insieme di documenti.

## Correlati

- [Il RAG per principianti: risposte alle domande dello scettico](@guide:rag)
- [Tutorial sul RAG passo dopo passo](@guide:rag-hands-on-tutorial)
- Prompting, RAG o fine-tuning a confronto
- [La finestra di contesto spiegata](@guide:context)
- [Risoluzione dei problemi della finestra di contesto](@res:context)

## Checklist da stampare {#print}

### Decidere

- [ ] Il materiale è troppo grande per essere incollato in ogni prompt.
- [ ] Ho scelto un solo caso d'uso piccolo e reale (per esempio una FAQ o un manuale).
- [ ] So chi può vedere quali documenti (regole di accesso).

### Preparare la conoscenza

- [ ] Documenti raccolti e puliti (menu e duplicati rimossi).
- [ ] Divisi in chunk lungo titoli e paragrafi, con una piccola sovrapposizione.
- [ ] Ogni chunk conserva titolo e fonte, così può essere citato.
- [ ] Embedding creati con un solo modello di embedding, usato sia per i chunk sia per le domande.
- [ ] Chunk ed embedding archiviati in un indice (database vettoriale o altro database con ricerca vettoriale).

### Rispondere

- [ ] L'embedding della domanda è calcolato con lo stesso modello.
- [ ] Recuperati i 3-5 chunk migliori (prova la ricerca ibrida per i termini esatti).
- [ ] Il prompt dice: rispondi solo dai passaggi, cita [n], dichiara se non hai trovato nulla.

### Testare

- [ ] 20 domande di test con risposte e pagine di origine note.
- [ ] Ogni risultato segnato come corretto, parzialmente corretto o sbagliato.
- [ ] Per ogni fallimento ho annotato: problema di recupero o problema di generazione.
- [ ] Cambio una sola cosa alla volta: dimensione dei chunk, ricerca ibrida, re-ranking, prompt.

### Lanciare

- [ ] Le fonti sono visibili agli utenti.
- [ ] C'è un modo per segnalare una risposta sbagliata.
- [ ] Le versioni vecchie dei documenti sono rimosse o etichettate.
- [ ] Le informative sulla privacy di tutti i fornitori coinvolti sono controllate.
