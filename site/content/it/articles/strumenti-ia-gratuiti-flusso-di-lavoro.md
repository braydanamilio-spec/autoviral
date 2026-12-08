---
id: free-workflow
title: Strumenti IA gratuiti: checklist di un flusso completo
description: Una checklist che concatena strumenti IA gratuiti per pianificare, cercare, scrivere, rivedere e illustrare, con registro dei limiti e regola per pagare.
date: 2026-11-25
order: 8
resource: free-workflow
related: prompts, tokens, rag
seo_title: Strumenti IA gratuiti: flusso di lavoro dalla A alla Z
value: Un modello di registro dei limiti e una regola per decidere se pagare o ruotare gli strumenti, basati sulle pagine ufficiali dei fornitori su limiti e controlli dei dati.
verified: 2026-12-06
sources: Gemini Notebook (NotebookLM) usage limits|https://support.google.com/notebooklm/answer/17670842;;Gemini Notebook (NotebookLM) plans|https://support.google.com/notebooklm/answer/16213268;;OpenAI, Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-faq;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
format: checklist
opening: command-or-code
---

```
Strumento | Fase | Tipo di limite | Reset | Addestra sui miei dati? | Uso commerciale? | URL fonte | Data verifica
```

Questa riga è l'abitudine più utile di tutta la guida: un **registro dei limiti**, con una riga per ogni strumento gratuito. I piani gratuiti cambiano spesso, quindi la competenza che dura non è memorizzare i numeri, ma controllarli in fretta. Qui sotto trovi l'intero flusso come checklist da spuntare a ogni progetto: pianificare, cercare, scrivere, rivedere, illustrare, pubblicare. Di proposito non citiamo limiti esatti: apri la pagina di ciascun fornitore e annota che cosa dice oggi.

## Preparazione: prima di iniziare qualsiasi progetto

- [ ] Crea il registro dei limiti (sopra) in un file di testo semplice che controlli tu, così gli appunti si spostano tra strumenti diversi.
- [ ] Per ogni strumento che pensi di usare, compila la riga dalla pagina ufficiale, non da un blog.
- [ ] Ricontrolla ogni riga più vecchia di un mese prima di farci affidamento.
- [ ] Disattiva addestramento o cronologia dove lo strumento lo permette (vedi il gruppo sulla privacy più sotto).
- [ ] Decidi quale strumento serve a quale fase, così il modello più potente resta per il passaggio difficile.

## Fasi 1 e 2: pianificare e cercare

- [ ] Scrivi quattro righe con parole tue: obiettivo, pubblico, formato e vincoli (lunghezza, scadenza, tono).
- [ ] Incollale in un assistente generico e chiedi una scaletta più le domande a cui deve rispondere. Usa le abitudini della nostra [guida ai prompt](@guide:prompts): obiettivo chiaro, contesto, formato.
- [ ] Carica fonti affidabili in uno strumento di ricerca basato sui documenti, come NotebookLM di Google: è l'idea del [RAG](@guide:rag) trasformata in prodotto.
- [ ] Chiedi riassunti, confronti e citazioni **con le posizioni**, poi apri davvero quelle posizioni.
- [ ] Preferisci le fonti primarie: documentazione ufficiale, articoli scientifici, comunicati delle aziende.
- [ ] Considera non verificata qualsiasi statistica senza fonte e non pubblicarla. Il [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) è un buon riferimento primario per ragionare sul rischio dell'IA.
- [ ] Annota la data in cui hai controllato ogni dato che cambia in fretta.

## Fasi 3 e 4: scrivere e rivedere

- [ ] Dai all'assistente la scaletta, i tuoi appunti e il pubblico; chiedi una sezione alla volta. Richieste brevi e precise consumano meno [token](@guide:tokens).
- [ ] Incolla un breve campione di tuoi testi e chiedi di imitarne il tono.
- [ ] Se raggiungi un limite, passa a un altro strumento per la sezione successiva oppure aspetta il reset.
- [ ] Cambia ruolo in revisione: l'assistente fa da redattore, non da autore. Chiedigli di elencare le affermazioni che richiedono una fonte, trovare le frasi oltre le 25 parole, segnalare il gergo e controllare nomi, date e numeri.
- [ ] Leggi il testo ad alta voce tu stesso e correggi ciò che suona male.
- [ ] Passa un normale controllo ortografico e grammaticale.

## Fasi 5 e 6: immagini e pubblicazione

- [ ] Controlla licenza e condizioni d'uso per l'impiego commerciale di immagini generate o di modelli grafici.
- [ ] Aggiungi il testo alternativo alle immagini importanti.
- [ ] Non generare immagini ingannevoli di persone reali.
- [ ] Dichiara i contenuti generati con l'IA dove la piattaforma lo richiede o dove i lettori vorrebbero ragionevolmente saperlo.
- [ ] Verifica fatti e numeri sulle fonti e assicurati che non ci siano informazioni private o riservate.
- [ ] Clicca ogni link; conferma che le dichiarazioni (uso dell'IA, link di affiliazione) siano presenti.
- [ ] Fai leggere il testo a una persona, meglio se non soltanto l'autore.
- [ ] Dopo la pubblicazione annota che cosa hanno chiesto o frainteso i lettori e riportalo nel prossimo piano.

## Far durare i limiti gratuiti

- [ ] Usa lo strumento più piccolo che basta al compito.
- [ ] Apri una chat nuova per ogni nuovo compito, così il vecchio contesto non si accumula (vedi la [guida alla finestra di contesto](@guide:context)).
- [ ] Raggruppa le domande in un unico messaggio ben strutturato.
- [ ] Limita l'output: «cinque punti» oppure «meno di 150 parole».
- [ ] Tieni una libreria di prompt già collaudati.
- [ ] Pianifica i lavori pesanti attorno ai reset delle quote.

## Gruppo privacy

- [ ] Leggi le impostazioni di privacy di ogni strumento gratuito: i servizi gratuiti possono trattare i dati in modo diverso dai piani a pagamento o aziendali.
- [ ] Non incollare mai password, elenchi di clienti, bilanci non ancora pubblicati o altro materiale riservato in uno strumento che non hai valutato.
- [ ] Per il percorso completo delle impostazioni usa la [checklist sulla privacy](@guide:ai-privacy-checklist).

## Approfondimento: che cosa dicono le fonti primarie e quando pagare

**Controllato il 2026-12-06.** Le pagine di aiuto di Google ora intitolano NotebookLM «Gemini Notebook». La sua [pagina sui limiti d'uso](https://support.google.com/notebooklm/answer/17670842) non indica un numero fisso per il piano gratuito «standard», dice che la quota si rinnova ogni 5 ore fino a un limite settimanale e avverte che i limiti possono cambiare. La [pagina dei piani](https://support.google.com/notebooklm/answer/16213268) indica 100 quaderni per utente e 50 fonti per quaderno senza un piano a pagamento. La [pagina sui controlli dei dati](https://help.openai.com/en/articles/7730893-data-controls-faq) di OpenAI spiega che l'impostazione «Improve the model for everyone» è attiva per impostazione predefinita sugli account personali e si può disattivare mantenendo la cronologia, e descrive la condivisione dei dati come attiva per impostazione predefinita sugli spazi di lavoro personali di ChatGPT Free, Plus e Pro. Per un confronto assistente per assistente c'è il [confronto tra ChatGPT, Claude e Gemini](@guide:compare).

**Regola per decidere quando pagare.** Paga solo se valgono tutte e tre: lo stesso limite ti blocca almeno una volta alla settimana, il lavoro ti fa guadagnare o risparmiare denaro e nessuna alternativa gratuita copre quella fase. Altrimenti ruota gli strumenti per fase. Il compromesso: ruotare costa tempo di copia e incolla e obbliga a tenere gli appunti in un file semplice che controlli tu.

**Trappole**

- Fidarsi del limite citato da un blog: i numeri invecchiano in poche settimane.
- I pulsanti di feedback possono cambiare ciò che è idoneo all'addestramento in alcuni servizi: leggi la pagina delle impostazioni, non solo il nome dell'interruttore.
- Mescolare materiale di clienti in un account consumer gratuito.
- Pubblicare un numero prodotto dall'assistente senza aprirne la fonte (vedi le [allucinazioni dell'IA](@guide:hallucination)).

**Quando questo non vale:** Se lavori con un account aziendale o scolastico, i termini e i controlli dei dati dell'organizzazione sostituiscono le regole consumer descritte qui: chiedi al tuo amministratore. I team che hanno bisogno di tracce di audit o di limiti garantiti dovrebbero guardare ai piani business.

Scarica qui sotto la [checklist gratuita del flusso di lavoro](@res:free-workflow) e riutilizzala a ogni progetto.

## Punti chiave

- Concatena gli strumenti per fase: pianificare, cercare, scrivere, rivedere, illustrare, pubblicare.
- Tieni un registro dei limiti compilato dalle pagine ufficiali e ricontrollalo ogni mese.
- Considera l'IA un aiuto per bozza e revisione, non una fonte di verità.
- Paga per un collo di bottiglia provato, non per ogni strumento.
- Proteggi la privacy e dichiara l'uso dell'IA quando è opportuno.

**Fonti (controllate il 2026-12-06)**
- [Limiti d'uso di Gemini Notebook (NotebookLM)](https://support.google.com/notebooklm/answer/17670842)
- [Piani di Gemini Notebook (NotebookLM)](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI, Controlli dei dati in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Domande frequenti

### Qual è il miglior strumento IA gratuito?

Non esiste un unico strumento migliore. Assistenti diversi sono più forti in compiti diversi e i loro piani gratuiti e modelli cambiano spesso. Provane due o tre sui tuoi compiti e tieni quelli che fanno per te.

### Posso usare commercialmente i contenuti generati con l'IA?

Spesso sì, ma dipende dalle condizioni di ogni strumento, dalla legge locale e dalla piattaforma su cui pubblichi. Leggi i termini di licenza e dichiara l'uso dell'IA quando è richiesto.

### Come evito i dati sbagliati?

Chiedi le fonti, aprile una per una, confrontale con documenti primari e non pubblicare mai statistiche non verificate. I modelli possono sembrare sicuri anche quando sbagliano.

### I piani gratuiti proteggono i miei dati?

Non necessariamente. Le condizioni variano. Controlla le impostazioni sulla privacy ed evita di incollare materiale riservato.

### Che cosa faccio se finisco l'uso gratuito a metà progetto?

Salva gli appunti in un file semplice, passa a un altro strumento per il passo successivo oppure aspetta l'azzeramento. Pianificare per fasi rende tutto più semplice.
