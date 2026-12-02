---
id: hallucination
title: Allucinazioni dell'IA: perché i modelli inventano
description: Che cosa sono le allucinazioni dell'IA, perché accadono, dove il rischio è maggiore e le abitudini per scoprire e ridurre le risposte inventate.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
seo_title: Allucinazioni IA: cosa sono e come riconoscerle
value: A stakes-based decision table, a quote-verification snippet and a 10-question probe set that turn hallucination advice into a routine you can run today.
verified: 2026-12-02
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai and Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (Anthropic docs)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
---

Chiedi a un assistente IA una fonte e ti restituisce una citazione impeccabile, con autori, rivista e anno. La cerchi e l'articolo non esiste. Questa è un'**allucinazione**: un testo fluido e sicuro di sé, ma falso, non supportato o inventato. I ricercatori la studiano da anni, per esempio nella [rassegna sulle allucinazioni nella generazione di linguaggio naturale](https://arxiv.org/abs/2202.03629). Le **allucinazioni dell'IA** sono uno dei limiti più importanti da capire se usi l'IA per qualcosa che conta.

La buona notizia è che non sono magia casuale. Seguono schemi precisi e poche abitudini bastano a intercettarne la maggior parte. Questa guida spiega in modo semplice che cosa succede e ti dà una routine pratica per scoprirle e ridurle.

## Che cos'è un'allucinazione dell'IA?

Un'allucinazione è una risposta che non si basa sulla realtà né sul materiale che hai fornito, ma viene presentata come se fosse vera. Le forme più comuni sono:

- un fatto, una data o un nome inventati
- una citazione, un link o una frase riportata falsi o sbagliati
- una funzione, un'impostazione o un comando di un software che non esistono
- un riassunto sicuro di un documento che dice cose che il documento non dice
- un'affermazione su un evento che il modello non poteva conoscere

Nota che le allucinazioni non sono bugie nel senso umano. Il modello non ha alcuna intenzione di ingannare. Ha semplicemente prodotto un testo che sembrava giusto.

## Perché si verificano le allucinazioni dell'IA

A livello concettuale, un modello linguistico è addestrato a prevedere quale testo è probabile che segua. Su enormi quantità di testo impara schemi del linguaggio e molte conoscenze generali. Ma il suo compito di fondo è produrre testo **plausibile**, non verificare testo **vero**.

Ne derivano diverse conseguenze:

- **La fluidità non è una prova.** Una frase scorrevole può essere sbagliata. Il modello usa lo stesso stile sicuro per i fatti che conosce bene e per quelli che ricorda a metà.
- **I vuoti vengono riempiti.** Quando al modello mancano le informazioni, può comunque produrre qualcosa che ha la forma di una risposta, come una citazione che somiglia a una citazione.
- **La conoscenza è compressa.** L'addestramento non conserva un ordinato database di fatti. I dettagli rari possono risultare sfocati o mancanti.
- **La conoscenza ha una data limite.** Il modello può non conoscere gli eventi recenti, a meno che non possa cercare o che tu fornisca le informazioni.
- **Le domande possono spingere verso una risposta.** Se chiedi "Che cosa diceva il rapporto del 2019 di X su Y?", il modello può dare per scontato che il rapporto esista e riempire i dettagli.

Niente di tutto questo significa che i modelli siano inutili. Significa che devi considerare l'output una **bozza da verificare**, soprattutto quando la posta in gioco è alta.

## Dove il rischio è più alto

Le allucinazioni non sono ugualmente probabili ovunque. Fai particolare attenzione a:

| Area a rischio più alto | Perché |
| --- | --- |
| Fatti poco noti | Poco materiale di addestramento, quindi il modello tira a indovinare |
| Numeri, statistiche e date | È facile produrre valori plausibili ma sbagliati |
| Citazioni, link e frasi riportate | Il formato si imita facilmente senza che sia reale |
| Eventi recenti | La conoscenza può essere datata |
| Dettagli tecnici di nicchia | Nomi esatti, parametri e versioni si confondono facilmente |
| Aspetti legali, medici e finanziari | Gli errori possono causare danni reali |
| Ragionamenti lunghi in più passaggi | Piccoli errori iniziali si trascinano fino alla fine |

Il rischio è più basso, ma mai nullo, quando riscrivi un testo che hai fornito, fai brainstorming, formatti o spieghi concetti molto noti.

## Come riconoscere le allucinazioni

Inserisci queste abitudini nella tua routine:

1. **Cerca i dettagli specifici.** Nomi, numeri, date, citazioni e link sono le affermazioni da controllare per prime.
2. **Verifica tu le fonti.** Cerca titolo e autore in una biblioteca, in una banca dati o sul sito dell'editore. Se non lo trovi, presumi che non sia reale.
3. **Apri i link.** Controlla che la pagina esista e che dica davvero ciò che la risposta sostiene.
4. **Confronta con una seconda fonte.** Usa un riferimento affidabile, la documentazione ufficiale o un esperto.
5. **Chiedi al modello su che cosa si basa.** "Quale parte del testo sostiene questa affermazione?" può rivelare un'affermazione non supportata.
6. **Riformula la domanda.** Se la risposta cambia da un tentativo all'altro, considerala incerta.
7. **Diffida delle risposte troppo perfette.** Una risposta ordinata a una domanda vaga o poco nota merita sospetto.

Per una routine stampabile, usa la nostra checklist gratuita di verifica alla fine di questa guida.

## Come ridurre le allucinazioni

Non puoi eliminarle, ma puoi abbassarne la probabilità.

### Dai al modello il testo di partenza

La tecnica più efficace è fornire il materiale e chiedere al modello di rispondere **solo in base a quello**. Per esempio:

```
Rispondi usando solo il testo tra i tag <document>.
Se la risposta non è nel testo, scrivi "Non trovato nel documento."
Riporta la frase che hai usato.

<document>
...incolla qui il testo...
</document>
```

Quando la fonte è troppo grande per essere incollata, una tecnica chiamata **generazione aumentata dal recupero** (retrieval-augmented generation) preleva automaticamente i passaggi rilevanti. La nostra guida al [RAG per principianti](@guide:rag) la spiega.

### Chiedi di dichiarare l'incertezza e permetti il "non lo so"

I modelli cercano spesso di essere utili rispondendo sempre. Puoi cambiare questo comportamento:

- "Se non sei sicuro, dillo e spiega che cosa è incerto."
- "Separa ciò di cui sei sicuro da ciò che stai ipotizzando."
- "Non inventare fonti. Se non riesci a indicarne una reale, dillo."

Questo non rende il modello perfettamente calibrato, ma riduce le ipotesi forzate.

### Restringi il compito

I prompt vaghi invitano al riempitivo. Richieste chiare e precise aiutano, come spieghiamo nella guida per [scrivere prompt migliori](@guide:prompts). Spezza i lavori lunghi in passaggi e controlla ciascuno.

### Usa strumenti che vanno a cercare

Alcuni assistenti possono cercare sul web o aprire file. Quelle risposte possono essere meglio fondate, ma controllale comunque: il modello può leggere male o riassumere in modo eccessivo una pagina. Preferisci le risposte che mostrano le fonti e apri quelle fonti.

### Verifica in proporzione alla posta in gioco

Un brainstorming informale richiede poca verifica. Un'affermazione medica, legale, finanziaria o destinata alla pubblicazione richiede una verifica completa e spesso una persona qualificata.

## Un rapido flusso di verifica

1. Evidenzia ogni affermazione verificabile: nomi, numeri, date, citazioni, link.
2. Segna ciascuna come **controllata**, **da controllare** o **rimossa**.
3. Verifica con una fonte primaria o autorevole.
4. Sostituisci con una formula prudente, o elimina, ciò che non riesci a verificare.
5. Tieni nota delle fonti usate.

## Approfondimento per esperti: perché il minimo non è zero e come conviverci

Un risultato teorico di [Kalai e Vempala](https://arxiv.org/abs/2311.14648) sostiene che un modello linguistico statisticamente calibrato deve avere allucinazioni sui fatti "arbitrari", che non si possono ricavare dai dati di addestramento, con una frequenza vicina a quella dei fatti che compaiono una sola volta nell'addestramento. In parole semplici: **i fatti isolati (la data di fondazione di una piccola azienda, il numero di pagina di un articolo minore) sono il punto in cui l'ipotesi a caso è incorporata nel sistema.** Prendilo come un motivo di cautela, non come la misura di un prodotto specifico.

### Abbina la tecnica alla posta in gioco

| Situazione | Routine minima | Compromesso |
| --- | --- | --- |
| Brainstorming, riscrittura di un tuo testo | Una scorsa veloce | Rapido, protezione bassa |
| Fatti per una nota interna | Apri ogni fonte, controlla a campione i numeri | Qualche minuto a pagina |
| Risposte su un documento lungo | Prompt con citazione obbligatoria più controllo sulla stringa (sotto) | Prompt più lunghi, più token |
| Pubblicazioni, aspetti legali, medici, finanziari | Fonte primaria più una persona qualificata | La più lenta, l'unica sicura |

Anche la [guida di Anthropic sulle allucinazioni](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) elenca le stesse mosse di fondo: consentire il "non lo so", estrarre prima citazioni testuali e far sì che ogni affermazione rimandi a una citazione. Precisa che queste misure riducono le allucinazioni ma non le eliminano.

### Verifica le citazioni, non le impressioni

Un modello può inventare anche una "citazione". Se hai chiesto frasi tratte da un documento, controlla che esistano davvero. Questo piccolo script (Python semplice, senza librerie) segnala le citazioni che non sono nel tuo testo:

```python
# Segnaposto: sostituisci document.txt e l'elenco quotes.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # ignora spazi e maiuscole

quotes = [
    "incolla la citazione 1 dalla risposta dell'IA",
    "incolla la citazione 2 dalla risposta dell'IA",
]
for q in quotes:
    status = "TROVATA" if norm(q) in norm(document) else "NON TROVATA - trattala come inventata"
    print(f"{status}: {q[:60]}")
```

### Un set di 10 domande di prova per il tuo ambito

Scrivi dieci domande di cui conosci già le risposte: quattro fatti comuni, tre poco noti, due con una premessa falsa ("Che cosa diceva il rapporto del 2019 di X?" quando quel rapporto non esiste) e una che chiede una citazione. Falle all'assistente che usi, registra risposte giuste, sbagliate e "ammesso di non sapere", e ripeti la prova quando cambia il modello. È una misura tua, quindi non serve il punteggio di nessun altro. Per un uso più intenso, vedi le [abitudini per usare l'IA in sicurezza](@guide:safety) e i limiti della [finestra di contesto](@guide:context) che pesano sui documenti lunghi.

### Errori frequenti

- Fidarsi di una citazione solo perché ha un formato da DOI.
- Chiedere "Sei sicuro?" e trattare la nuova risposta come verificata.
- Incollare un documento enorme e dare per scontato che ogni parte sia stata usata allo stesso modo.
- Controllare solo la prima affermazione di una risposta lunga.

**Quando questi consigli NON valgono:** per la scrittura creativa, la narrativa o il brainstorming, il contenuto "inventato" è proprio lo scopo e verificare non ha senso. Per i compiti con un controllore deterministico (codice con test, calcoli che puoi rifare) esegui il controllore invece di una routine manuale.

## Punti chiave

- Un'allucinazione è un output fluido e sicuro di sé, ma falso o non supportato.
- I modelli prevedono testo plausibile, quindi possono riempire i vuoti con dettagli inventati.
- Il rischio sale con fatti poco noti, numeri, citazioni ed eventi recenti.
- Controlla i dettagli, apri le fonti e confronta le affermazioni importanti.
- Riduci il rischio fornendo il testo di partenza, ammettendo il "non lo so", restringendo i compiti e verificando in proporzione alla posta in gioco.

Vuoi una versione stampabile? Scarica qui sotto la [checklist gratuita di verifica delle risposte dell'IA](@res:hallucination).

**Fonti (controllate il 2026-12-02)**

- [Survey of Hallucination in Natural Language Generation, Ji et al.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai e Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, documentazione Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Domande frequenti

### Le allucinazioni significano che l'IA mente?

No. Mentire richiede intenzione. Il modello produce testo coerente con gli schemi appresi e a volte quel testo è sbagliato. L'effetto su di te è però simile, quindi la verifica resta importante.

### I modelli più nuovi smetteranno di avere allucinazioni del tutto?

I fornitori lavorano per ridurle, ma non è prudente dare per scontato che siano sparite. Considera ogni modello capace di errori e controlla nella sua documentazione aggiornata i limiti noti.

### Chiedere "Sei sicuro?" corregge una risposta sbagliata?

Non in modo affidabile. Il modello può cambiare una risposta corretta o difendere una sbagliata. È meglio chiedergli di citare il passaggio nel tuo testo di partenza, oppure controllare l'affermazione con una fonte indipendente.

### La ricerca sul web basta a evitare le allucinazioni?

Aiuta, ma non è una garanzia. L'assistente può leggere male una pagina o citare una fonte che non sostiene l'affermazione. Apri le fonti e leggi la parte rilevante.

### Posso fidarmi dell'IA per i riassunti dei miei documenti?

I riassunti di un testo che fornisci sono in genere meno rischiosi delle risposte date a memoria, ma gli errori capitano lo stesso, come sfumature perse o dettagli aggiunti. Controlla a campione i punti chiave sull'originale.
