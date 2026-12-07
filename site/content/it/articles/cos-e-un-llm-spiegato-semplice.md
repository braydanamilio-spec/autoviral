---
id: llm-explained
title: Cos'è un LLM? I modelli linguistici in parole semplici
description: Cos'è un LLM? Scopri in parole semplici come un grande modello linguistico prevede il token successivo, impara dal testo e scrive saggi e codice.
date: 2026-12-29
publish_at: 2026-12-29T08:00
order: 113
category: basics
tags: cos'è un LLM|grandi modelli linguistici|come funziona l'IA
tagkeys: llm|language-models|how-ai-works
flow: Il testo diventa token>Il modello prevede il token successivo>Ripete molte volte>L'addestramento plasma le previsioni>Strumenti e verifiche
glance: Trucco di base=Prevedere il token successivo|Imparato da=Enormi quantità di testo|Limite principale=Scorrevole non vuol dire vero
anchors: cos'è un LLM|grande modello linguistico|LLM spiegato|come funzionano gli LLM|modelli linguistici di grandi dimensioni
sources: Vaswani et al., Attention Is All You Need (arXiv)|https://arxiv.org/abs/1706.03762;;Ouyang et al., Training language models to follow instructions with human feedback (arXiv)|https://arxiv.org/abs/2203.02155;;Google for Developers: Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Anthropic: buone pratiche di prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: tokens, context, hallucination, prompts
level: Principiante
verified: 2026-12-02
value: Una demo eseguibile di 15 righe su temperatura e softmax che rende tangibile il campionamento del token successivo, più una tabella per decidere quando serve un LLM, un motore di ricerca o del normale codice.
format: explainer-deep
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Se un grande modello linguistico si limita a indovinare la parola successiva, come fa a scrivere un intero saggio? La risposta onesta è che "indovinare la parola successiva" è un compito molto più ricco di quanto sembri, e questa guida spiega **che cos'è un LLM** smontando la macchina strato dopo strato. Un LLM (large language model, grande modello linguistico) è la tecnologia dietro ChatGPT, Claude, Gemini e molti altri assistenti. Non serve la matematica, ma arriviamo fino a una demo eseguibile.

## Un'analogia: il completamento automatico che ha letto una biblioteca

Pensa alla barra dei suggerimenti sopra la tastiera del telefono. Dopo "see you" propone tre parole. Ora immagina una versione addestrata non sui tuoi messaggi ma su un'enorme raccolta di libri, articoli, codice e conversazioni, e addestrata a seguire istruzioni invece che solo a continuare frasi. Dalle "The cat sat on the" e preferirà "mat" o "floor". Dalle un paragrafo e chiedile di andare avanti: continuerà a scegliere il pezzo successivo, ancora e ancora.

L'analogia ha dei limiti, e li segnaliamo strada facendo. La tastiera del telefono guarda l'ultima parola o le ultime due. Un LLM guarda tutto ciò che c'è finora nella conversazione. Il saggio nasce da questa differenza.

## L'intera macchina in un diagramma

```text
il tuo testo
   |
   v
[ 1. Tokenizer ]    "The cat sat" -> [The][ cat][ sat]  -> numeri
   |
   v
[ 2. Transformer ]  molti strati; l'attenzione decide quali token
   |                precedenti contano per il successivo
   v
[ 3. Punteggi ]     un punteggio per ogni possibile token successivo
   |
   v
[ 4. Campionamento ] softmax -> probabilità -> ne sceglie uno (temperatura)
   |
   v
nuovo token --> aggiunto al testo --> torna al passo 1 (ripeti)
```

Ogni risposta è questo ciclo eseguito molte volte. L'addestramento decide i numeri dentro il passo 2. Tutto il resto è contabilità.

## Approfondimento: dentro la macchina, strato per strato

### I token: che cosa legge davvero il modello

I modelli non leggono le parole come te. Il testo viene tagliato in **token**: a volte una parola intera, a volte un pezzo di parola, un segno di punteggiatura o uno spazio. Ogni token diventa un elenco di numeri. Limiti, velocità e costi si contano di solito in token, non in parole. La nostra guida su [che cosa sono i token](@guide:tokens) contiene degli esempi, e la [Guida rapida ai token](@res:tokens), gratuita, ti aiuta a stimare costi e limiti.

### L'attenzione: come il pronome trova il suo nome

L'invenzione chiave è il **transformer**, presentato nell'articolo del 2017 [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Il suo meccanismo di attenzione permette al modello di pesare quali token precedenti contano di più per il successivo. In "Il trofeo non entrava nella valigia perché era troppo grande", l'attenzione aiuta a collegare "era troppo grande" a "trofeo" e non a "valigia". Impilando molti strati di questo tipo, il modello riesce a tenere il filo di un saggio per paragrafi interi. È la parte che l'analogia della tastiera non sa spiegare.

### L'addestramento: da dove vengono i numeri

L'addestramento avviene per fasi, e i dettagli cambiano da un'azienda all'altra.

| Fase | Che cosa succede | Effetto |
| --- | --- | --- |
| Pre-addestramento | Legge un corpus di testo molto grande e impara a prevedere i token successivi | Abilità linguistica, conoscenze ampie |
| Addestramento sulle istruzioni | Impara da esempi di domande e buone risposte | Segue le richieste invece di continuare il testo |
| Addestramento con feedback | Un feedback umano o automatico ordina le risposte; il modello viene spinto verso quelle preferite | Più utile, più sicuro, meglio formattato |
| Valutazione | I team cercano errori, pregiudizi e abusi | Correzioni e nuove versioni |

L'articolo su come [addestrare modelli linguistici a seguire istruzioni con il feedback umano](https://arxiv.org/abs/2203.02155) descrive un modo influente di svolgere la fase di feedback. Il [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) gratuito di Google è un passo successivo ben strutturato.

### Perché ne esce un saggio

Per prevedere bene il token successivo su miliardi di frasi, un modello deve assorbire grammatica, stile, fatti comuni, il modo in cui si costruiscono gli argomenti e come si formatta il codice. Un saggio non viene pianificato come lo farebbe una persona. Emerge da migliaia di scelte ben informate sul token successivo, ciascuna condizionata da tutto ciò che precede. Questo spiega anche perché un modello può iniziare una frase con sicurezza e poi infilarsi in un vicolo cieco: quando scrive l'inizio non sempre conosce la fine.

## Guarda il campionamento con i tuoi occhi

Il modello produce un punteggio (un logit) per ogni possibile token successivo. Una softmax trasforma i punteggi in probabilità, e la temperatura le riscala prima che venga scelto un token. Questo codice gira su qualsiasi Python 3. I punteggi sono inventati a scopo illustrativo, non presi da un modello reale:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # sottrae il massimo per stabilità numerica
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["mat", "floor", "sofa", "democracy"]
logits = [4.0, 3.0, 2.5, -2.0]          # punteggi inventati
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

Alla temperatura 0,2 "mat" ottiene circa 0,99; a 2,0 scende a circa 0,47 e le parole improbabili guadagnano quota. Una temperatura bassa rende l'output più stabile, una alta più vario. Anche con impostazioni molto basse, i modelli ospitati spesso non sono perfettamente riproducibili, quindi non costruire un test che richieda due volte lo stesso testo. La nostra [guida ai prompt](@guide:prompts) mostra come sperimentare con queste impostazioni, e le [buone pratiche di prompting di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) coprono il lato delle istruzioni.

## Dove l'analogia si rompe: limiti e strumento giusto

**Che cosa non è un LLM.** Non è un motore di ricerca: se non è collegato a uno strumento di ricerca o a documenti, genera testo da schemi invece di andare a cercare. Non è una banca dati di fatti: conserva schemi statistici, quindi può mescolare o inventare dettagli. E la sua scorrevolezza è una qualità della scrittura, non una garanzia di esattezza.

**Perché inventa.** L'obiettivo è una continuazione plausibile, quindi quando mancano informazioni affidabili il testo più plausibile può essere falso. Succede più facilmente con fatti poco noti, eventi recenti, citazioni testuali, numeri e riferimenti. Vedi le [allucinazioni dell'IA](@guide:hallucination).

**La memoria è la finestra di contesto.** Il modello "vede" solo i token dentro la sua finestra: i tuoi messaggi, le sue risposte e gli eventuali file o risultati di strumenti. Non si porta dietro un ricordo nascosto delle chat passate, a meno che non sia attiva una funzione di memoria. Vedi la [guida alla finestra di contesto](@guide:context).

**Costi e limiti di conoscenza.** Nel transformer standard, il lavoro dell'attenzione cresce più che linearmente con la lunghezza dell'input, ed è uno dei motivi per cui gli input lunghi costano di più e sono più lenti. I fornitori fatturano a token e pubblicano i prezzi aggiornati. Inoltre il modello non sa nulla di ciò che è successo dopo la fine dei dati di addestramento, a meno che uno strumento non glielo fornisca.

| Compito | Scelta migliore | Perché |
| --- | --- | --- |
| Abbozzare, riformulare, riassumere un testo fornito | LLM | La lingua è il suo punto forte |
| Cercare un fatto attuale | Motore di ricerca, o un LLM con ricerca | Servono fonti fresche e citabili |
| Calcoli esatti, date, conteggi | Codice o calcolatrice | Deterministico e verificabile |
| Risposte dai tuoi documenti | LLM con recupero (retrieval) | Gli dà il testo giusto da leggere |

Dal meccanismo discendono abitudini pratiche: sii specifico (vedi [scrivere prompt migliori](@guide:prompts) e la [guida al prompt engineering](@guide:prompt-engineering-guide)), fornisci il testo di partenza quando i fatti contano, verifica nomi, numeri, date e citazioni, e tratta la prima risposta come una bozza. La nostra lista dei [migliori strumenti di IA gratuiti](@guide:best-free-ai-tools) mostra come si differenziano gli assistenti.

**Quando questo non vale:** L'immagine del "prevedere il token successivo" è corretta per il meccanismo di base, ma i prodotti reali aggiungono fasi di addestramento, strumenti, ricerca e a volte passaggi di ragionamento in più. Per questi sistemi, dire "indovina solo la parola successiva" sminuisce ciò che fa il prodotto intero, mentre dire "capisce" lo esagera. Le dimensioni dei modelli spesso non sono pubblicate, quindi diffida di qualsiasi singolo numero di parametri che vedi citato.

## Fai pratica con i token

Il modo più rapido per sentire come lavora un LLM è guardare token e contesto in pratica. Apri la nostra [Guida rapida ai token](@res:tokens), prova un tuo prompt e osserva come un messaggio più lungo occupa più spazio nella finestra. Dopo averlo visto, la previsione del token successivo smette di essere un'astrazione.

## Punti chiave

- Un LLM è un grande modello linguistico addestrato a prevedere il token successivo in un testo.
- L'attenzione sui token precedenti, ripetuta in un ciclo, trasforma la previsione in saggi, codice e conversazioni.
- L'addestramento unisce la lettura di grandi quantità di testo a esempi di istruzioni e feedback.
- Non è un motore di ricerca né una banca dati, e un testo scorrevole può essere comunque falso.
- Dai contesto e testo di partenza, e verifica i dettagli importanti.

## Domande frequenti

### Che cos'è un LLM in parole semplici?

Un LLM è un programma addestrato su un'enorme quantità di testo a prevedere che cosa viene dopo in una frase. Ripetendo questa operazione molte volte, può rispondere a domande, riassumere, tradurre e scrivere. Non va a cercare le risposte, a meno che non sia collegato a degli strumenti.

### ChatGPT è un LLM?

ChatGPT è un prodotto di chat costruito su grandi modelli linguistici. Il modello è il motore; l'app aggiunge l'interfaccia di chat, le regole di sicurezza e a volte strumenti come la ricerca o la lettura di file. Claude e Gemini funzionano in modo simile.

### Come imparano gli LLM?

Prima imparano gli schemi della lingua prevedendo testo da insiemi di dati molto grandi. Poi vengono messi a punto con esempi di buone risposte e con feedback, perché seguano le istruzioni e si comportino in modo più utile. Le aziende usano metodi diversi e raramente pubblicano tutti i dettagli.

### Perché gli LLM sbagliano i fatti?

Generano testo plausibile invece di recuperare fatti verificati. Quando un'informazione è rara, mancante o ambigua, la continuazione più plausibile può essere falsa. Dai al modello il materiale di partenza e verifica tutto ciò che conta.

### Un LLM pensa o capisce?

È oggetto di dibattito. Sa svolgere compiti che sembrano ragionamento, ma funziona elaborando numeri appresi dal testo e può fallire in modi sorprendenti. La cosa più prudente è considerarlo un potente strumento per il testo di cui controlli l'output, non una mente infallibile.
