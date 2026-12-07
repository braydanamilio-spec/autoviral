---
id: hallucination
title: Allucinazioni dell'IA: 7 errori comuni e come evitarli
description: Che cosa sono le allucinazioni dell'IA, perché accadono e i sette errori più comuni nel gestirle, con un rimedio per ciascuno e una routine di verifica.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
seo_title: Allucinazioni IA: cosa sono e come riconoscerle
value: Una tabella decisionale in base alla posta in gioco, uno snippet per verificare le citazioni e una serie di 10 domande di prova trasformano i consigli sulle allucinazioni in una routine da applicare già oggi.
verified: 2026-12-02
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai and Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (Anthropic docs)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
format: mistakes
opening: generic-you-situation
---

Chiedi a un assistente IA una fonte e ti restituisce una citazione ordinata, con autori, rivista e anno. La cerchi e l'articolo non esiste. Questa è un'**allucinazione**: un testo fluido e sicuro di sé, ma falso, non supportato o inventato. I ricercatori la studiano da anni, per esempio nella [rassegna sulle allucinazioni nella generazione di linguaggio naturale](https://arxiv.org/abs/2202.03629). Il modello non ha alcuna intenzione di ingannare: ha prodotto un testo che sembrava giusto.

Le allucinazioni seguono schemi precisi, e lo stesso vale per gli errori che facciamo quando ce le troviamo davanti. Qui sotto trovi sette errori che si ripetono sempre uguali. Per ciascuno: che cosa succede, perché succede e come rimediare.

## Errori su ciò che sembra giusto (1-3)

### Errore 1: scambiare il fluido per vero

**Che cosa succede:** un paragrafo scorrevole e sicuro di sé finisce in una relazione senza alcun controllo.

**Perché:** un modello linguistico è addestrato a prevedere il testo che probabilmente segue. Il suo compito di fondo è produrre testo **plausibile**, non verificare testo **vero**, e usa lo stesso tono sicuro sia per i fatti che conosce bene sia per quelli che ricorda a metà. La conoscenza è inoltre compressa, non conservata come un ordinato database, quindi i dettagli rari possono risultare sfocati o mancanti, e c'è una data limite dell'addestramento.

**Rimedio:** considera ogni output una bozza da verificare. Parti dalle affermazioni più facili da falsificare: nomi, numeri, date, citazioni e link.

### Errore 2: fidarsi di una citazione perché ha l'aspetto di una citazione

**Che cosa succede:** tieni un riferimento perché ha un autore plausibile, una rivista e un formato da DOI.

**Perché:** il *formato* di una citazione si imita facilmente senza che esista un articolo vero. Quando al modello mancano le informazioni, i vuoti vengono riempiti con qualcosa che ha la forma di una risposta.

**Rimedio:** cerca titolo e autore in una biblioteca, in una banca dati o sul sito dell'editore. Se non lo trovi, presumi che non sia reale. Apri ogni link e leggi il passaggio che dovrebbe sostenere l'affermazione.

### Errore 3: fare domande che suggeriscono la risposta

**Che cosa succede:** chiedi "Che cosa diceva il rapporto del 2019 di X su Y?" e ottieni un riassunto dettagliato di un rapporto che non è mai esistito.

**Perché:** la domanda dà per scontato il rapporto, quindi il modello costruisce sulla premessa invece di metterla in discussione.

**Rimedio:** formula la domanda in modo neutro ("Esiste un rapporto del 2019 di X su Y?") e consenti il rifiuto: "Se non sei sicuro, dillo. Non inventare fonti."

## Errori sulle domande di controllo e sulle fonti (4-5)

### Errore 4: affidarsi a "Sei sicuro?"

**Che cosa succede:** insisti, il modello si scusa e cambia una risposta giusta, oppure difende una sbagliata.

**Perché:** la seconda risposta è un'altra generazione di testo plausibile, non una revisione della prima.

**Rimedio:** chiedi su che cosa si basa: "Riporta la frase del testo che sostiene questa affermazione." Oppure riformula la domanda in un altro modo: se la risposta cambia da un tentativo all'altro, considerala incerta. Meglio ancora, controlla su una fonte indipendente.

### Errore 5: non fornire al modello il testo di partenza

**Che cosa succede:** chiedi di un documento a memoria e ricevi un riassunto sicuro che dice cose che il documento non dice.

**Perché:** senza materiale su cui appoggiarsi, il modello ripiega su schemi generali.

**Rimedio:** incolla il testo e di' al modello di rispondere solo in base a quello:

```
Rispondi usando solo il testo tra i tag <document>.
Se la risposta non è nel testo, scrivi "Non trovato nel documento."
Riporta la frase che hai usato.

<document>
...incolla qui il testo...
</document>
```

Quando la fonte è troppo grande per essere incollata, la [generazione aumentata dal recupero](@guide:rag) preleva automaticamente i passaggi rilevanti. Per i testi lunghi da incollare ricorda il limite della [finestra di contesto](@guide:context) e il fatto che i testi molto lunghi possono essere usati in modo disomogeneo. Anche una richiesta vaga invita al riempitivo: restringi il compito come spieghiamo in [scrivere prompt migliori](@guide:prompts).

## Errori sulla quantità di controllo (6-7)

### Errore 6: credere che la ricerca sul web renda tutto sicuro

**Che cosa succede:** l'assistente mostra le fonti e tu smetti di controllare.

**Perché:** un assistente con ricerca può leggere male una pagina, riassumerla in modo eccessivo o citare una fonte che non sostiene l'affermazione.

**Rimedio:** apri le fonti e leggi la parte rilevante. Preferisci le risposte che mostrano le fonti e dosa lo sforzo sulla posta in gioco:

| Situazione | Routine minima | Compromesso |
| --- | --- | --- |
| Brainstorming, riscrittura di un tuo testo | Una scorsa veloce | Rapido, protezione bassa |
| Fatti per una nota interna | Apri ogni fonte, controlla a campione i numeri | Qualche minuto a pagina |
| Risposte su un documento lungo | Prompt con citazione obbligatoria più controllo sulla stringa (sotto) | Prompt più lunghi, più [token](@guide:tokens) |
| Pubblicazioni, aspetti legali, medici, finanziari | Fonte primaria più una persona qualificata | La più lenta, l'unica sicura |

### Errore 7: controllare solo la prima affermazione

**Che cosa succede:** la frase iniziale regge, quindi le dieci successive passano senza controllo.

**Perché:** nelle risposte lunghe e in più passaggi, piccoli errori iniziali si trascinano fino alla fine, e numeri, statistiche e dettagli oscuri sono proprio dove si nascondono i valori plausibili ma sbagliati.

**Rimedio:** fai un passaggio semplice. Evidenzia ogni affermazione verificabile, segnala ciascuna come **controllata**, **da controllare** o **rimossa**, verifica su una fonte primaria, sostituisci con una formula prudente (o elimina) ciò che non riesci a verificare e tieni nota delle fonti.

## Approfondimento: il minimo non è zero

Un risultato teorico di [Kalai e Vempala](https://arxiv.org/abs/2311.14648) sostiene che un modello linguistico statisticamente calibrato deve avere allucinazioni sui fatti "arbitrari", che non si possono ricavare dai dati di addestramento, con una frequenza vicina a quella dei fatti che compaiono una sola volta nell'addestramento. In parole semplici: **i fatti isolati (la data di fondazione di una piccola azienda, il numero di pagina di un articolo minore) sono il punto in cui il tirare a indovinare è incorporato nel sistema.** Prendilo come un motivo di cautela, non come la misura di un prodotto specifico.

Anche la [guida di Anthropic sulle allucinazioni](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) elenca le stesse mosse di fondo: consentire il "non lo so", estrarre prima citazioni testuali e far sì che ogni affermazione rimandi a una citazione. Precisa che queste misure riducono le allucinazioni ma non le eliminano. La [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) tratta la disinformazione come una categoria di rischio a sé; per le abitudini sicure oltre i fatti leggi l'[uso sicuro dell'IA](@guide:safety).

### Verifica le citazioni, non le impressioni

Un modello può inventare anche una "citazione". Questo piccolo script (Python semplice, senza librerie) segnala le citazioni che non sono nel tuo testo:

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

Scrivi dieci domande di cui conosci già le risposte: quattro fatti comuni, tre poco noti, due con una premessa falsa (un rapporto che non esiste) e una che chiede una citazione. Falle all'assistente che usi, registra risposte giuste, sbagliate e "ammesso di non sapere", e ripeti la prova quando cambia il modello. È una misura tua, quindi non serve il punteggio di nessun altro.

**Quando questo non vale:** per la scrittura creativa, la narrativa o il brainstorming, il contenuto "inventato" è proprio lo scopo e verificare non ha senso. Per i compiti con un controllore deterministico (codice con test, calcoli che puoi rifare) esegui il controllore invece di una routine manuale.

Vuoi una versione stampabile? Scarica qui sotto la [checklist gratuita di verifica delle risposte dell'IA](@res:hallucination).

## Punti chiave

- Un'allucinazione è un output fluido e sicuro di sé, ma falso o non supportato.
- I modelli prevedono testo plausibile, quindi possono riempire i vuoti con dettagli inventati.
- Il rischio sale con fatti poco noti, numeri, citazioni ed eventi recenti.
- Controlla i dettagli, apri le fonti e confronta le affermazioni importanti.
- Riduci il rischio fornendo il testo di partenza, ammettendo il "non lo so", restringendo i compiti e verificando in proporzione alla posta in gioco.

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
