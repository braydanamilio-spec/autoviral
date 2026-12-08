---
id: rag
title: RAG per principianti: le domande di un collega scettico
description: Il RAG spiegato con le domande di un collega scettico: cos'è, quando evitarlo, come fallisce e come misurarne la qualità con un test semplice.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, settings, choose-approach, agents
value: Un controllo misurabile del recupero, una tabella decisionale tra incollare, RAG e fine-tuning, e modi di fallire documentati con fonti.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
format: qa-interview
opening: mistake
---

L'errore più comune con il RAG è costruirlo troppo presto: un team mette in piedi un database vettoriale, una pipeline di embedding e uno script di suddivisione per un regolamento di tre pagine che sarebbe entrato tranquillamente nel prompt. L'errore opposto è altrettanto frequente: incollare mille pagine a ogni richiesta e poi stupirsi che sia lento, costoso e impreciso. Questa pagina è un colloquio a domande e risposte, costruito sulle obiezioni che un collega scettico di solito fa prima di approvare un progetto RAG. Le risposte sono brevi di proposito.

## Le basi

**D: Cos'è il RAG in una frase?**
Prima che il modello risponda, il tuo software cerca il testo pertinente in una fonte fidata e lo mette nel prompt, così il modello risponde da quel materiale e non solo dalla memoria. Il nome sta per retrieval-augmented generation, cioè generazione aumentata dal recupero.

**D: Perché non incollare semplicemente tutti i documenti nel prompt?**
Se ci stanno, fai proprio così. Ogni modello ha una [finestra di contesto](@guide:context) limitata e, anche quando una grande raccolta ci sta, inviarla tutta a ogni domanda è lento, costoso e può seppellire il passaggio giusto. Il RAG invia per ogni domanda solo i pochi pezzi più pertinenti.

**D: Quali sono le parti in movimento?**
Due fasi. In anticipo raccogli, ripulisci, dividi in blocchi (chunk), calcoli gli embedding e archivi i documenti. Per ogni domanda calcoli l'embedding della domanda, recuperi i blocchi più vicini, costruisci il prompt e generi.

```
domanda -> embedding -> ricerca nell'indice -> blocchi migliori
                                                   |
     prompt = istruzioni + blocchi + domanda -> modello -> risposta + fonti
```

**D: Cos'è davvero un embedding?**
Un elenco di numeri che colloca un pezzo di testo su una mappa dei significati. "Come reimposto la password?" e "Ho dimenticato le credenziali di accesso" finiscono vicine pur condividendo poche parole. Per questo il recupero trova passaggi che la ricerca per parole chiave perde. Molti sistemi in produzione uniscono le due cose, in un approccio spesso chiamato ricerca ibrida, così codici prodotto e altri termini esatti trovano comunque corrispondenza.

## Le obiezioni dello scettico

**D: Il fine-tuning non è il modo "giusto" per insegnare al modello i nostri dati?**
Di solito no, per i fatti. Il fine-tuning cambia comportamento e stile; non ti dà una conoscenza affidabile, citabile e facile da aggiornare.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Ideale per | Fatti, documenti, informazioni che cambiano | Stile, formato, comportamenti specializzati |
| Aggiornare la conoscenza | Sostituisci o aggiungi documenti | Riaddestri il modello |
| Può mostrare le fonti | Sì | Non in modo naturale |
| Impegno di avvio | Moderato | Maggiore |

**D: Il RAG elimina le allucinazioni?**
No. Le riduce ancorando la risposta al testo fornito. I modelli possono comunque fraintendere un passaggio, fondere male due passaggi o rispondere oltre ciò che il testo dice. Per il quadro generale vedi la guida alle [allucinazioni](@guide:hallucination).

**D: Posso fidarmi se la risposta cita una fonte?**
Solo se controlli che il passaggio citato sostenga davvero l'affermazione. Una citazione dimostra cosa è stato recuperato, non che il modello l'abbia letto bene. Controlla a campione le citazioni a mano.

**D: Quale istruzione conviene per la fase di generazione?**
Qualcosa di secco:

```
Rispondi alla domanda usando solo i passaggi qui sotto.
Se i passaggi non contengono la risposta, dì che non l'hai trovata.
Dopo ogni affermazione cita il numero del passaggio, per esempio [2].

Passaggi:
[1] ...
[2] ...

Domanda: ...
```

**D: È privato?**
Dipende da dove sono archiviati documenti ed embedding e da quali servizi li elaborano. Leggi le politiche sui dati di ciascun fornitore e mantieni i controlli di accesso. Per le basi vedi anche come [usare l'IA in sicurezza](@guide:safety).

## Le decisioni

**D: Quando conviene saltare il RAG?**
Quando il materiale ci sta comodamente nel prompt (magari con il [prompt caching](@guide:caching) per tenere economiche le letture ripetute), quando il compito è ragionare o scrivere e non cercare fatti, o quando la conoscenza è abbastanza piccola e stabile da stare nelle istruzioni.

**D: Come scelgo tra incollare, RAG e fine-tuning?**

| La tua situazione | Prova per prima | Compromesso |
| --- | --- | --- |
| Poche decine di pagine, raramente modificate | Incolla tutto e usa la cache | Semplice, ma il costo cresce a ogni domanda |
| Centinaia di pagine, aggiornate ogni settimana | RAG con ricerca ibrida | Gestisci tu suddivisione, indice e valutazione |
| Le risposte richiedono uno stile aziendale, non fatti | Prompt migliori, poi fine-tuning | Il fine-tuning non aggiunge fatti affidabili e citabili |

**D: Che rapporto c'è tra RAG e agenti?**
Un [agente IA](@guide:agents) può usare il recupero come uno dei suoi strumenti, decidendo quando cercare, cosa cercare e se cercare di nuovo quando i risultati sono deboli. Molti sistemi moderni mescolano le due cose.

## Come fallisce

**D: Perché i sistemi RAG danno risposte sbagliate?**
Soprattutto per cinque motivi, grosso modo nell'ordine in cui conviene controllarli:

- Blocchi sbagliati: un blocco taglia a metà una tabella o perde il titolo.
- Recupero sbagliato: il passaggio giusto esiste ma non è tra i primi risultati. Aiutano una suddivisione migliore, la ricerca ibrida e il re-ranking.
- Quantità di contesto sbagliata: dieci blocchi vagamente pertinenti distraggono, uno solo può non contenere la risposta.
- Il modello ignora le fonti: digli esplicitamente di rispondere solo da quelle.
- Documenti obsoleti o in contraddizione: vecchie versioni di un regolamento nell'indice producono risposte vecchie.

**D: E il controllo degli accessi?**
Filtra in base ai permessi di chi chiede prima del recupero, non dopo la generazione. Altrimenti un utente può ricevere testo che non dovrebbe vedere.

## Approfondimento: rendere misurabile il recupero

**D: Come faccio a sapere se il mio recupero è buono?**
Misuralo prima di toccare il prompt. Lo schema qui sotto presuppone `pip install sentence-transformers numpy`. Il modello indicato è una comune opzione piccola e multilingue, adatta all'italiano, che questa pagina non ha verificato nella documentazione: controlla la [documentazione di Sentence Transformers](https://www.sbert.net/) per le scelte attuali.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

blocchi = ["...testo del blocco 0...", "...testo del blocco 1..."]   # i tuoi blocchi
prove = [("Come reimposto la password?", 0)]    # (domanda, indice del blocco giusto)

modello = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
emb = modello.encode(blocchi, normalize_embeddings=True)   # vettori unitari: prodotto scalare = coseno

successi = 0
for domanda, giusto in prove:
    q = modello.encode([domanda], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    successi += giusto in top3
print(f"hit rate@3: {successi}/{len(prove)}")
```

Eseguilo su 20 domande scritte da te. Se il blocco giusto non compare nei primi 3, sistema prima il recupero. Il numero che stampa è tuo, non un benchmark.

**D: Quali modi di fallire preoccupano gli esperti?**

- **Blocchi orfani.** Un blocco che dice "il fatturato è cresciuto del 3%" non nomina l'azienda. L'articolo di Anthropic sul [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) antepone a ogni blocco una breve spiegazione; sui propri set di test riporta che i fallimenti di recupero nei primi 20 scendono dal 5,7% al 2,9% in combinazione con la ricerca per parole chiave (i tuoi risultati saranno diversi).
- **Bias di posizione.** I modelli usano in modo meno affidabile le informazioni a metà di un input lungo rispetto a inizio o fine ([Liu et al.](https://arxiv.org/abs/2307.03172)). Metti i blocchi migliori per primi e tieni il numero basso.
- **Documenti avvelenati.** Una pagina recuperata può contenere istruzioni rivolte al modello. Tratta il testo recuperato come dati e segui le [indicazioni OWASP sulla prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilegi minimi, contenuto non fidato etichettato, approvazione umana per le azioni a rischio.

**D: Quando tutto questo non vale?**
Se l'intero corpus entra in un solo prompt, salta la pipeline. Se le domande richiedono ragionamento su molti documenti insieme (per esempio "riassumi tutti i contratti"), il semplice recupero dei primi k blocchi non è adatto: valuta una ricerca di tipo agente o riassunti preparati in anticipo. L'idea originale è in [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401); consideralo un riferimento di base, non una ricetta.

## La tua prima costruzione, in sette righe

1. Scegli un caso d'uso reale e piccolo, per esempio una FAQ di 30 pagine.
2. Scrivi 20 domande di prova con la risposta corretta e le pagine in cui si trova.
3. Dividi per titoli, calcola gli embedding, archivia in un indice leggero.
4. Recupera i 3-5 blocchi migliori e usa l'istruzione qui sopra.
5. Segna ogni risposta come corretta, parziale o sbagliata, e annota se ha fallito il recupero o la generazione.
6. Cambia una cosa alla volta: dimensione dei blocchi, ricerca ibrida, re-ranking, formulazione.
7. Mostra le fonti agli utenti e dai loro un modo per segnalare le risposte sbagliate.

Usa la [checklist di partenza gratuita](@res:rag) qui sotto quando pianifichi il tuo primo progetto.

## Punti chiave

- Il RAG recupera prima il testo pertinente, poi chiede al modello di rispondere da quello.
- Saltalo quando il materiale sta nel prompt.
- Batte il fine-tuning per i fatti che cambiano e può mostrare le fonti.
- La qualità dipende soprattutto da suddivisione, recupero e istruzioni secche.
- Prova con un insieme fisso di domande prima di fidarti.

**Fonti (controllate il 2026-12-06)**

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers documentation](https://www.sbert.net/)

## Domande frequenti

### Cosa significa RAG?

Retrieval-augmented generation: la generazione del modello è aumentata da informazioni recuperate.

### Il RAG elimina del tutto le allucinazioni?

No. Le riduce ancorando le risposte al testo fornito, ma i modelli possono comunque fraintendere o generalizzare troppo. Aiutano citazioni, istruzioni rigide e valutazione.

### Mi serve un database vettoriale?

Per un piccolo prototipo, non necessariamente: può bastare un file semplice o un indice in memoria. Per raccolte grandi o aggiornate di frequente è pratico un database vettoriale o un database con ricerca vettoriale.

### Quanto grandi devono essere i blocchi?

Non esiste un numero universale. Molti progetti partono da alcune centinaia di parole e correggono dopo i test. Rispetta i confini naturali come i titoli e prova diverse dimensioni sul tuo insieme di domande.

### Il RAG è privato?

Dipende da dove sono archiviati documenti ed embedding e da quali servizi li elaborano. Leggi le politiche sui dati di tutti i fornitori coinvolti e mantieni i controlli di accesso.
