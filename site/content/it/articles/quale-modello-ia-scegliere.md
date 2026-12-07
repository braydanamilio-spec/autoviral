---
id: choosing-an-ai-model
title: Quale modello IA usare? Un albero decisionale per compito
description: Non sai quale modello IA usare? Rispondi a poche domande sì/no sul compito e sui vincoli e arriva alla fascia giusta, senza inseguire ogni novità.
date: 2027-01-21
publish_at: 2027-01-21T08:00
order: 129
category: basics
tags: modelli|confronto|guida alla scelta
tagkeys: models|comparison|decision-guide
flow: Definisci il compito>Fissa i vincoli>Scegli una fascia>Prova sui tuoi dati>Rivedi ogni mese
glance: Metodo=Prima il compito, poi il modello|Fasce=Veloce, bilanciata, la più capace|Test chiave=Esegui i tuoi esempi
anchors: quale modello IA usare|scegliere un modello IA|qual è il miglior modello IA|come scegliere un modello IA
sources: Anthropic Docs: Models overview|https://platform.claude.com/docs/en/models/overview;;OpenAI Docs: Models|https://developers.openai.com/api/docs/models;;Google AI for Developers: Gemini models|https://aistudio.google.com/docs/models;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, tokens, caching, context
level: Principiante
verified: 2026-12-02
value: Un calcolo del costo mensile con prezzi segnaposto dichiarati, una scheda di valutazione da copiare e una regola sul costo atteso degli errori per decidere quando pagare un modello più grande.
format: decision-tree
opening: definition-contrast
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Scegliere un modello non è scegliere un marchio. Un marchio è un logo e un abbonamento. Un modello è una combinazione specifica di qualità, velocità, prezzo, quantità di testo che può considerare, strumenti che può usare e politica sui dati che si applica, e tutto questo varia per fascia anche dentro la stessa azienda. Chiedersi «qual è il modello migliore?» mescola le due cose, e nessuna classifica può rispondere per il tuo compito del martedì.

Per questo la guida parte invece dalla tua situazione. Rispondi in ordine alle domande qui sotto, segui il ramo e arrivi a una fascia e a un piccolo test, non al nome di un prodotto. I nomi cambiano ogni poche settimane, quindi per le gamme attuali vai alle pagine dei fornitori: la [panoramica dei modelli di Anthropic](https://platform.claude.com/docs/en/models/overview), la [pagina dei modelli di OpenAI](https://developers.openai.com/api/docs/models) e la [pagina dei modelli Gemini di Google](https://aistudio.google.com/docs/models). I benchmark pubblici servono a stilare una rosa di candidati, ma provano cose specifiche in condizioni specifiche e raramente rispecchiano i tuoi documenti, il tuo tono o la tua tolleranza al rischio.

## L'albero

Leggi dall'alto in basso. Fermati al primo ramo che scatta.

```
D1  L'input conterrà dati privati o riservati?
 |- SÌ -> Controlla PRIMA tipo di account e condizioni sui dati. Non accettabili? Fermati,
 |        o togli i dati. Accettabili? Passa a D2 solo con strumenti approvati.
 '- NO -> D2

D2  Una risposta sbagliata ti costa più di circa un'ora di rimedi?
 |- SÌ -> Foglia C (il più capace) + verifica indipendente
 '- NO -> D3

D3  L'input è lungo (un report intero, un contratto o molte pagine)?
 |- SÌ -> Scegli un modello con contesto sufficiente; foglia B o C. Verifica sulla fonte.
 '- NO -> D4

D4  Lo esegui centinaia o migliaia di volte (classificare, etichettare, estrarre)?
 |- SÌ -> Foglia A (veloce, economico) + elenco chiaro di etichette + test su un campione
 '- NO -> D5

D5  Ti servono ricerca web, file, immagini, fogli di calcolo o esecuzione di codice?
 |- SÌ -> Scegli l'app/il piano che offre lo strumento, poi la fascia bilanciata (foglia B)
 '- NO -> Foglia B (bilanciata), scendi ad A se è più di quanto ti serve
```

## Leggere ogni ramo

### D1: Prima la sensibilità

Testare la qualità è tempo perso se il tipo di account o le condizioni sui dati escludono lo strumento, quindi chiarisci questo prima di tutto. La nostra [checklist sulla riservatezza](@guide:ai-privacy-checklist) e la [guida alla sicurezza](@guide:safety) spiegano cosa guardare. Se non riesci a confermare le condizioni, rimuovi i dettagli sensibili o usa un altro strumento approvato.

### D2: Il costo atteso di un errore

Una regola semplice: se una risposta sbagliata ti costa un'ora di rimedi anche solo in una piccola percentuale di casi, una fascia più capace può ripagarsi. Per una decisione ad alta posta, usa l'opzione più capace a cui hai accesso, poi verifica in modo indipendente e coinvolgi una persona qualificata. La nostra [guida alle allucinazioni](@guide:hallucination) mostra come controllare l'output.

### D3: Lunghezza

Quanto testo deve tenere insieme il modello? Leggi della [finestra di contesto](@guide:context) e dei [token](@guide:tokens), perché gli input lunghi costano di più e possono mettere in difficoltà i modelli. Per un report lungo, fornisci il testo completo e verifica i punti chiave sull'originale.

### D4: Volume

Una domanda al giorno o diecimila richieste al mese? Ad alto volume dominano costo e caching; vedi il [prompt caching spiegato](@guide:caching).

### D5: Strumenti e il resto

Non tutti i modelli o le app offrono ogni strumento. Velocità e budget (gratis, abbonamento o pagamento a consumo, quindi controlla la pagina dei prezzi attuale) decidono in caso di parità. Alcune app scelgono il modello per te automaticamente: in quel caso le etichette delle fasce qui sotto descrivono comunque lo schema.

## Le foglie: cosa scegli e cosa ti costa

La maggior parte dei fornitori offre circa tre fasce. Le etichette differiscono, ma i compromessi sono stabili.

| Foglia | Fascia | Adatta a | Compromesso |
| --- | --- | --- | --- |
| A | Veloce e piccola | Riscritture, etichettature, brevi riassunti, bozze che correggerai | Può deludere su ragionamenti sottili o documenti lunghi |
| B | Bilanciata | Scrittura quotidiana, analisi, aiuto nel codice | Un'impostazione predefinita sensata, né il più economico né il più forte |
| C | La più capace (spesso con ragionamento esteso) | Problemi difficili, documenti lunghi, errori costosi | Più lenta e più cara |

La regola pratica: **parti dal centro, scendi se è più di quanto ti serve, e sali solo se i risultati non bastano nel tuo test.** Salire deve essere una risposta alle prove, non all'entusiasmo.

Dove finiscono di solito i compiti comuni: riscrivere un paragrafo con un tono più cordiale è A o B. Riassumere un report lungo è B o C con verifica. Fare il debug di uno script è B o C, meglio con esecuzione del codice o integrazione nell'editor (per un confronto sul codice, vedi [ChatGPT o Claude per programmare](@guide:chatgpt-vs-claude-coding)). Domande quotidiane e studio si adattano a un assistente gratuito, e la nostra [guida a Gemini per principianti](@guide:gemini-beginner-guide) mostra un modo per esplorare un account gratuito. Classificare centinaia di messaggi di assistenza è A con un elenco chiaro di etichette. Per un confronto diretto tra i grandi assistenti leggi il nostro [confronto ChatGPT, Claude e Gemini](@guide:compare), e per la cassetta degli attrezzi più ampia esistono raccolte dei migliori strumenti IA gratuiti.

## Prova prima di impegnarti

L'albero ti dà un candidato. Un test di dieci minuti lo conferma.

1. Raccogli **da tre a cinque esempi reali** del tuo compito, senza dettagli sensibili.
2. Scrivi **un prompt chiaro**, identico parola per parola per ogni modello. Vedi [prompt engineering per principianti](@guide:prompt-engineering-guide).
3. Esegui ogni esempio con due o tre modelli o fasce candidate.
4. **Assegna un punteggio ai risultati** per precisione, utilità, tono e fatica di correzione.
5. Annota **velocità e costo** accanto alla qualità.
6. **Scegli l'opzione più economica che raggiunge la tua soglia,** e scrivi perché.

Valuta tu i risultati, o almeno controllali a campione, invece di lasciare che un modello dia il voto alle proprie risposte. Poi dai alla decisione una scadenza: rivedila ogni mese o quando cambiano prezzo, politica, fascia o compito, e nel frattempo ignora gli annunci di nuove uscite. Cambiare di continuo ti costa abitudini di prompting e istruzioni salvate.

## Approfondimento: mettere numeri sulla decisione

### Stimare il costo con ipotesi dichiarate

Per un'API o qualsiasi piano a consumo, il costo mensile è circa richieste x (token di input x prezzo input + token di output x prezzo output). I prezzi qui sotto sono **segnaposto ipotetici**, non i prezzi reali di alcun fornitore. Sostituiscili con le cifre della pagina dei prezzi attuale.

| | Fascia A (segnaposto) | Fascia B (segnaposto) |
| --- | --- | --- |
| Prezzo input per milione di token | 1 | 5 |
| Prezzo output per milione di token | 4 | 20 |
| Carico: 10.000 richieste, 2.000 token di input e 500 di output ciascuna (20M in, 5M out) | 20 + 20 = 40 al mese | 100 + 100 = 200 al mese |

La differenza è di 160 al mese. Sali solo se i risultati migliori valgono più di quella cifra. Se le stesse lunghe istruzioni si ripetono in ogni richiesta, il [prompt caching](@guide:caching) può cambiare questa aritmetica.

### Una scheda di valutazione da copiare

```
compito: [UNA FRASE]       regola obbligatoria: [es. nessun numero inventato]
esempio | modello/fascia | corretto? (0-2) | tono ok? (0-2) | minuti di correzione | secondi per rispondere
1       | [A]            |                 |                |                      |
1       | [B]            |                 |                |                      |
```

Usa lo stesso prompt per ogni riga. Qualsiasi violazione della regola obbligatoria squalifica un modello, qualunque siano gli altri punteggi.

### Insidie dalla pratica

- **Giudicare da un solo esempio:** usane almeno da tre a cinque.
- **Prompt cucito su un modello:** un'ora sul prompt A, poi un confronto scorretto con un prompt B non rifinito.
- **Ignorare i ritiri:** i fornitori ritirano le versioni vecchie secondo calendari pubblicati (vedi la [pagina di Anthropic sulle deprecazioni](https://platform.claude.com/docs/en/about-claude/model-deprecations)), quindi fissa una versione nelle automazioni e metti in calendario un controllo.
- **Politica sui dati per ultima:** ecco perché D1 sta in cima all'albero.

**Quando questo non vale:** se l'app del tuo assistente sceglie il modello per te, o il tuo datore di lavoro ne impone uno, non puoi scegliere la fascia, e la parte utile è il test: scopri cosa fa male e compensa nel prompt. I prezzi in questo articolo sono volutamente non reali, quindi controlla sempre le pagine dei fornitori.

## Prendi la scheda di confronto

Vuoi una struttura per i tuoi test? Usa la [risorsa gratuita di confronto](@res:free-workflow) per registrare compito, vincoli, punteggi e scelta finale in un unico posto.

## Punti chiave

- Parti da compito e vincoli, non da una classifica o da un marchio.
- Chiarisci prima la sensibilità dei dati, poi costo degli errori, lunghezza, volume e strumenti.
- Ragiona per fasce (veloce, bilanciata, la più capace) e sali solo quando il tuo test lo richiede.
- Prova due o tre opzioni su tre-cinque esempi reali prima di decidere.
- Fissa una data di revisione e ignora l'entusiasmo per le nuove uscite nel frattempo.

## Domande frequenti

### Qual è il miglior modello IA in assoluto?
Non esiste un unico modello migliore per ogni compito. Qualità, velocità, costo e supporto agli strumenti variano, quindi la scelta migliore dipende dal tuo lavoro, dai tuoi vincoli e da un rapido test con i tuoi esempi.

### Mi serve ogni volta il modello più recente?
Di solito no. Il modello più nuovo o più capace può essere più lento e più caro, e uno più piccolo può gestire benissimo i compiti semplici. Fai il salto quando il tuo test mostra un divario reale.

### I punteggi dei benchmark sono affidabili per scegliere un modello?
Servono a stilare una rosa di candidati, ma misurano compiti specifici in condizioni specifiche. I tuoi documenti e i tuoi standard sono una guida migliore.

### Meglio un assistente per tutto o più di uno?
Uno è più semplice, e molti si trovano bene con un solo assistente bilanciato. Usarne un secondo per lavori particolari, come documenti lunghi o codice, può avere senso quando hai prove che aiuta.

### Ogni quanto dovrei rivedere la scelta?
Un controllo mensile o trimestrale basta alla maggior parte delle persone. Rivedi prima se cambiano prezzi, politiche o i tuoi compiti.
