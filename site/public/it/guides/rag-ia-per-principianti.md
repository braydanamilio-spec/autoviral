# RAG IA per principianti: dai all'IA i tuoi documenti

> Cos'è il RAG (retrieval-augmented generation), come funziona, quando preferirlo al fine-tuning e come costruire una prima versione semplice.

Gli assistenti di IA sanno moltissime cose, ma non conoscono **i tuoi** documenti: il manuale della tua azienda, le schede dei tuoi prodotti, i tuoi appunti. Inoltre smettono di imparare a una certa data di addestramento. La **retrieval-augmented generation**, quasi sempre abbreviata in **RAG** (in italiano si può rendere come generazione aumentata dal recupero), è il modo più comune per colmare questa lacuna. Questa guida al RAG nell'IA spiega come funziona, da quali parti è composto, dove sbaglia e come costruire una piccola prima versione.

## L'idea in una frase

RAG significa: **prima che il modello risponda, cerca le informazioni rilevanti in una fonte attendibile e inseriscile nel prompt**, così il modello risponde usando quel materiale e non solo la memoria.

È come un esame a libro aperto. Chi scrive la risposta è sempre lo studente (il modello), ma può prima consultare il manuale, e tu puoi vedere quali pagine ha usato.

## Perché non incollare semplicemente tutto nel prompt?

Se il materiale è breve, puoi farlo e dovresti farlo. Per una policy di 3 pagine, incollarla è più semplice che costruire qualcosa. Il problema nasce quando il materiale è grande. Ogni modello ha una [finestra di contesto](https://aistepguide.com/it/guides/finestra-di-contesto-ia-spiegata/) limitata e, anche quando una grande raccolta ci sta, inviarla tutta a ogni domanda è lento e costoso e può seppellire la parte rilevante. Il RAG risolve il problema inviando solo i **pochi pezzi più pertinenti** per ogni domanda.

## Come funziona il RAG: la pipeline

Un tipico sistema RAG ha due fasi.

### Fase 1: preparare la conoscenza (si fa in anticipo)

1. **Raccogli** i documenti: PDF, pagine web, pagine di wiki, ticket di assistenza, appunti.
2. **Puliscili**: elimina menu, duplicati e rumore evidente.
3. **Dividili in chunk**: spezza ogni documento in brani, per esempio di poche centinaia di parole ciascuno, spesso con una piccola sovrapposizione per non tagliare a metà le idee. Dividere lungo confini naturali come titoli e paragrafi di solito funziona meglio che tagliare a lunghezza fissa.
4. **Crea gli embedding**: un modello di embedding trasforma ogni chunk in un elenco di numeri che ne cattura il significato. I chunk su argomenti simili finiscono con numeri simili.
5. **Archivia** gli embedding e il testo originale in un **database vettoriale** o in un indice di ricerca. Molti database generalisti supportano ormai anche la ricerca vettoriale.

### Fase 2: rispondere a una domanda (ogni volta che qualcuno chiede)

1. **Calcola l'embedding della domanda** con lo stesso modello di embedding.
2. **Recupera** i chunk i cui embedding sono più vicini alla domanda. Si chiama ricerca per similarità.
3. **Costruisci il prompt**: istruzioni, chunk recuperati e domanda.
4. **Genera** la risposta, idealmente con riferimenti a quali chunk sono stati usati.

```
domanda -> embedding -> ricerca nell'indice -> chunk migliori
                                               |
   prompt = istruzioni + chunk + domanda -> modello -> risposta + fonti
```

## Gli embedding in parole semplici

Un embedding è un modo per collocare il testo su un'enorme mappa invisibile, in modo che testi dal significato simile stiano vicini. "Come reimposto la password?" e "Ho dimenticato il mio login" stanno vicine anche se hanno poche parole in comune. Per questo il RAG riesce a trovare passaggi rilevanti anche quando la formulazione è diversa, cosa che la sola ricerca per parole chiave spesso non riesce a fare.

Molti sistemi in produzione combinano entrambi gli approcci: la ricerca per parole chiave per termini esatti come i codici prodotto e la ricerca per embedding per il significato. Spesso si chiama **ricerca ibrida**.

## RAG o fine-tuning

Spesso ci si chiede se convenga "addestrare il modello sui nostri dati". Fine-tuning e RAG risolvono problemi diversi.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Ideale per | Fatti, documenti, informazioni che cambiano spesso | Stile, formato, comportamenti specializzati |
| Aggiornare la conoscenza | Sostituire o aggiungere documenti | Riaddestrare il modello |
| Può mostrare le fonti | Sì | Non in modo naturale |
| Impegno di avvio | Moderato | Più alto |
| Rischio di risposte obsolete | Basso se l'indice viene aggiornato | Più alto |

Per "rispondere a domande a partire dai nostri documenti", il RAG è di solito la prima scelta giusta.

## Dove il RAG sbaglia

Il RAG non garantisce precisione in automatico. La maggior parte dei fallimenti dipende da poche cause:

- **Chunk fatti male.** Se un chunk taglia a metà una tabella o perde il suo titolo, il modello vede un testo confuso.
- **Recupero sbagliato.** Il passaggio giusto esiste ma non è tra i primi risultati. Tra i rimedi: un chunking migliore, la ricerca ibrida e il riordino dei risultati con un altro modello (re-ranking).
- **Troppo contesto o troppo poco.** Recuperare dieci chunk solo vagamente affini può distrarre il modello. Recuperarne uno può far perdere la risposta.
- **Il modello ignora le fonti.** Diglielo in modo esplicito: rispondi solo in base ai passaggi forniti e di' "non lo so" se la risposta non c'è.
- **Documenti obsoleti o contraddittori.** Vecchie versioni di una policy nell'indice portano a risposte vecchie. Tieni aggiornato l'indice ed etichetta le versioni.
- **Esposizione di dati sensibili.** Se le domande di tutti gli utenti cercano nello stesso indice, assicurati che le regole di accesso siano rispettate, così ciascuno recupera solo ciò che può vedere.

## Un'istruzione semplice per la fase di generazione

```
Rispondi alla domanda usando solo i passaggi qui sotto.
Se i passaggi non contengono la risposta, di' che non l'hai trovata.
Dopo ogni affermazione, cita il numero del passaggio, per esempio [2].

Passaggi:
[1] ...
[2] ...

Domanda: ...
```

Questo singolo prompt previene molte [allucinazioni](https://aistepguide.com/it/guides/allucinazioni-ia-cosa-sono/) e rende le risposte più facili da verificare.

## Come costruire il tuo primo RAG, passo dopo passo

1. **Scegli un caso d'uso piccolo e reale**: per esempio una FAQ di 30 pagine o una cartella di manuali di prodotto.
2. **Scrivi 20 domande di prova** con le risposte corrette e le pagine in cui si trovano. È il tuo insieme di valutazione.
3. **Parti da una configurazione semplice**: dividi per titoli, calcola gli embedding con un modello ospitato, archivia in un vector store leggero o anche in un file locale per un prototipo.
4. **Recupera i 3-5 chunk migliori** e usa l'istruzione qui sopra.
5. **Esegui le tue 20 domande** e segna ogni risposta come corretta, parzialmente corretta o sbagliata. Annota se l'errore è stato di recupero o di generazione.
6. **Migliora una cosa alla volta**: dimensione dei chunk, ricerca ibrida, re-ranking, formulazione del prompt.
7. **Mostra le fonti agli utenti** e prevedi un modo per segnalare le risposte sbagliate.

Esistono framework e servizi gestiti che automatizzano buona parte del lavoro, e diversi prodotti di IA includono funzioni integrate di "chatta con i tuoi file". Sono un buon modo per imparare il concetto prima di scrivere codice.

## Quando non ti serve il RAG

- Il materiale sta comodamente nel prompt, magari con il [prompt caching](https://aistepguide.com/it/guides/prompt-caching-spiegato/) per rendere economiche le letture ripetute.
- Il compito richiede ragionamento o scrittura, non la ricerca di fatti.
- La conoscenza è abbastanza piccola e stabile da essere inclusa nelle istruzioni.

## RAG e agenti

Un [agente di IA](https://aistepguide.com/it/guides/agenti-ia-cosa-sono/) può usare il recupero come uno dei suoi strumenti, decidendo quando cercare, cosa cercare e se cercare di nuovo quando i primi risultati sono deboli. Molti sistemi moderni sono un misto delle due idee.

## Approfondimento per esperti: rendere misurabile il recupero

Questo articolo è la guida ai concetti. Qui si tratta di decidere e di controllare.

**Schema decisionale**

| La tua situazione | Prova prima | Compromesso |
| --- | --- | --- |
| Poche decine di pagine, che cambiano di rado | Incolla tutto e usa la cache ([prompt caching](https://aistepguide.com/it/guides/prompt-caching-spiegato/)) | Semplice, ma il costo cresce a ogni domanda |
| Centinaia di pagine, che cambiano ogni settimana | RAG con ricerca ibrida | Chunking, indicizzazione e valutazione sono a tuo carico |
| Le risposte richiedono uno stile aziendale, non fatti | Prompt migliori, poi fine-tuning | Il fine-tuning non aggiunge fatti affidabili e citabili |

**Un controllo minimo del recupero (circa 15 righe).** Presuppone `pip install sentence-transformers numpy`; il nome del modello è una piccola scelta comune, quindi consulta la [documentazione di Sentence Transformers](https://www.sbert.net/) per le opzioni attuali.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...testo del chunk 0...", "...testo del chunk 1..."]   # i tuoi chunk
tests = [("Come reimposto la password?", 0)]                    # (domanda, indice del chunk giusto)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # vettori unitari: prodotto scalare = coseno

hits = 0
for domanda, giusto in tests:
    q = model.encode([domanda], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += giusto in top3
print(f"hit rate@3: {hits}/{len(tests)}")
```

Eseguilo sulle tue 20 domande. Se il chunk giusto non compare nei primi 3, correggi il recupero prima di toccare il prompt. Il numero che stampa è tuo, non un benchmark.

**Modalità di errore da conoscere**

- **Chunk orfani.** Un chunk che dice "il fatturato è cresciuto del 3%" non nomina l'azienda. L'articolo di Anthropic sul [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) antepone a ogni chunk una breve spiegazione; sui propri insiemi di test riporta che i fallimenti nei primi 20 risultati scendono dal 5,7% al 2,9% in combinazione con la ricerca per parole chiave (i tuoi risultati saranno diversi).
- **Bias di posizione.** I modelli usano in modo meno affidabile le informazioni a metà di input lunghi rispetto a inizio e fine ([Liu e colleghi](https://arxiv.org/abs/2307.03172)). Metti per primi i chunk migliori e tieni basso il numero.
- **Documenti avvelenati.** Una pagina recuperata può contenere istruzioni rivolte al modello. Tratta il testo recuperato come dato e segui le [indicazioni OWASP sulla prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilegi minimi, contenuti non fidati etichettati come tali, approvazione umana per le azioni rischiose.
- **Fughe di accesso.** Filtra in base ai permessi di chi chiede prima del recupero, non dopo la generazione.

**Quando questi consigli NON valgono.** Se l'intero corpus sta in un solo prompt, salta la pipeline. Se le domande richiedono di ragionare su molti documenti insieme (per esempio "riassumi tutti i contratti"), il semplice recupero top-k è poco adatto: valuta una ricerca ad agente o riassunti preparati in anticipo. L'idea originale è in [Lewis e colleghi (2020)](https://arxiv.org/abs/2005.11401); consideralo un riferimento di fondo, non una ricetta.

## Punti chiave da ricordare

- Il RAG recupera prima il testo rilevante, poi chiede al modello di rispondere a partire da esso.
- La pipeline: dividere in chunk, creare embedding, archiviare, recuperare, generare con citazioni.
- È meglio del fine-tuning per fatti che cambiano e può mostrare le fonti.
- La qualità dipende soprattutto da chunking, recupero e istruzioni chiare.
- Prova con un insieme fisso di domande prima di fidarti.

Usa la [checklist gratuita di partenza sul RAG](https://aistepguide.com/it/resources/checklist-rag-iniziale/) quando pianifichi il tuo primo progetto.

### Fonti (controllate il 2026-12-02)

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Documentazione di Sentence Transformers](https://www.sbert.net/)

## Domande frequenti

### Cosa significa RAG?

Retrieval-augmented generation: la generazione del modello viene arricchita con informazioni recuperate.

### Il RAG elimina del tutto le allucinazioni?

No. Le riduce ancorando le risposte al testo fornito, ma i modelli possono comunque fraintendere o generalizzare troppo. Citazioni, istruzioni rigorose e valutazione aiutano.

### Mi serve un database vettoriale?

Per un piccolo prototipo non necessariamente. Può bastare un semplice file o un indice in memoria. Per raccolte grandi o aggiornate di frequente è pratico un database vettoriale o un database con ricerca vettoriale.

### Quanto devono essere grandi i chunk?

Non esiste un numero universale. Molti progetti partono da poche centinaia di parole e correggono dopo i test. Rispetta i confini naturali come i titoli e prova più dimensioni sul tuo insieme di domande.

### Il RAG è privato?

Dipende da dove sono archiviati i tuoi documenti e gli embedding e da quali servizi li elaborano. Leggi le politiche sui dati di tutti i provider coinvolti e mantieni attivi i controlli di accesso.

---
AI Step Guide · https://aistepguide.com/it/guides/rag-ia-per-principianti/
