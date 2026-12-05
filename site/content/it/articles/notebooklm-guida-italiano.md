---
id: notebooklm-guide
title: Tutorial NotebookLM: i tuoi PDF per studiare meglio
description: Tutorial NotebookLM per principianti: aggiungi PDF e appunti come fonti, fai domande con citazioni, crea guide di studio e controlla le risposte.
date: 2026-12-10
publish_at: 2026-12-10T08:00
order: 103
category: workflows
tags: NotebookLM|Ricerca|Strumenti gratuiti
tagkeys: notebooklm|research|free-tools
flow: Raccogli le fonti>Caricale in un blocco>Fai domande con citazioni>Genera materiali di studio>Verifica le citazioni
glance: Ideale per=Domande sui tuoi file|Funzione chiave=Citazioni nel testo|Attenzione=Controlla ogni citazione
anchors: tutorial NotebookLM|NotebookLM|guida NotebookLM|blocco appunti basato sulle fonti|chattare con i PDF
sources: Guida di NotebookLM|https://support.google.com/notebooklm/answer/16164461;;Google: NotebookLM ora è Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM ora è Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Principiante
value: Un modello di registro delle affermazioni e un elenco dei casi di citazione fuori bersaglio, per risposte basate sulle fonti verificabili e non solo citate.
format: story-case
opening: definition-contrast
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

NotebookLM non è un chatbot che sa le cose. È un lettore che conosce solo ciò che gli consegni. Questa differenza decide come usarlo, quanto fidarti e che cosa può comunque andare storto, e questo **tutorial NotebookLM** è costruito attorno a un caso illustrativo che mostra tutti e tre gli aspetti.

Prima una nota sul nome. Google ha annunciato nel luglio 2026 che NotebookLM ora si chiama Gemini Notebook. Articoli, video e alcune pagine di aiuto meno recenti dicono ancora NotebookLM, e questa guida usa entrambi i nomi per la stessa famiglia di prodotti.

## Che cos'è e che cosa non è

La [pagina di aiuto](https://support.google.com/notebooklm/answer/16164461) di Google descrive l'aggiunta a un blocco appunti di fonti come PDF, siti web, video di YouTube, file audio, Documenti Google e Presentazioni Google, con risposte in chat basate su quelle fonti e mostrate con citazioni nel testo. È quindi un blocco appunti ancorato alle fonti, non un assistente generico che per caso accetta file.

Il cambio di nome è spiegato nel post di Google [NotebookLM ora è Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) e in una [nota di Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html), secondo cui i blocchi condivisi e i link esistenti continuano a funzionare. Menu, piani e disponibilità variano per account e area geografica, perciò considera ogni elenco di passaggi, compreso il nostro, come uno schema e segui ciò che mostra il tuo schermo.

Il meccanismo sottostante è il recupero delle informazioni: trovare i passaggi nei tuoi file e rispondere a partire da quelli. La nostra [guida al RAG](@guide:rag) spiega l'idea, e la [guida alla finestra di contesto](@guide:context) spiega perché un modello non può semplicemente leggere una quantità illimitata di testo in una volta.

## Caso illustrativo: dodici PDF e una rassegna della letteratura

Lo scenario è illustrativo, non è il resoconto di una prova reale. Una studentessa ha dodici file per una rassegna della letteratura: tre articoli di rivista, un rapporto di policy, le slide delle lezioni e diverse dispense scansionate. Ne ha letti due. Un chatbot generico non vede i file, e scorrerne altri dieci alla ricerca di una statistica ricordata a metà è lento.

La storia in sequenza:

```text
1. Crea un blocco solo per questa rassegna. Aggiungi i dodici file. Rinominali ("Smith 2023 indagine", non "scan_0034").
2. Domanda ampia:  "Quali sono gli argomenti principali di queste fonti, e dove sono in disaccordo?"
3. Risposta:       quattro temi, ognuno con citazioni.
4. Clicca la citazione del tema 2. Il passaggio descrive un'opinione OPPOSTA.
   -> la risposta ha esagerato il consenso.
5. Chiedi ancora:  "Riscrivi il tema 2 usando solo le fonti che lo sostengono, ed elenca le fonti che sostengono il contrario."
6. Chiedi:         "Definisci <termine chiave> in ogni fonte. Cita le parole esatte."
   -> due autori usano il termine in modo diverso. Diventa un paragrafo della rassegna.
7. Scrive la propria analisi e cita le opere originali. Lo strumento le ha detto dove leggere; non ha scritto il lavoro.
```

## Che cosa mostra il caso

Tre cose valgono anche per il tuo lavoro.

**La prima risposta è una mappa, non un risultato.** Il passo 4 è tutta la lezione: una citazione accanto a una frase non dimostra la frase. Tratta la prima risposta come un elenco di punti da leggere.

**Restringere la richiesta è meglio che ripetere la domanda.** Il passo 5 ha cambiato l'istruzione, non solo le parole. Chiedere le fonti contrarie costringe lo strumento a mostrare ciò che aveva tralasciato. I buoni prompt in cerca di prove hanno questa forma:

- "Elenca ogni affermazione su X, con la fonte di ciascuna."
- "Confronta come la Fonte A e la Fonte B definiscono Y. Cita le parole esatte."
- "Che cosa dice questo documento su Z? Se non lo dice, fammelo sapere."

L'ultimo è il più importante. Uno strumento ancorato alle fonti riduce il rischio di fatti inventati, ma non può eliminarlo. Per richieste più precise, vedi la nostra [guida al prompt engineering](@guide:prompt-engineering-guide).

**I materiali generati sono bozze.** La pagina di aiuto elenca tipi di output come guide di studio, documenti di sintesi, panoramiche audio e mappe mentali, e pagine collegate trattano flashcard e quiz. La disponibilità cambia, quindi guarda le opzioni dentro il tuo blocco.

| Output | Controllare prima di fidarsi |
| --- | --- |
| Guida di studio | Punti mancanti o distorti |
| Flashcard e quiz | Domande sbagliate o ambigue |
| Panoramica audio | I riassunti parlati possono appiattire le sfumature |
| Sintesi o rapporto | Citazioni e date |
| Mappa mentale | Se i collegamenti tra le idee sono reali |

## Dove il caso avrebbe potuto andare storto

Se alla studentessa fosse capitata una di queste situazioni, lo stesso flusso sarebbe fallito in silenzio.

- Una fonte mancante, superata o sbagliata produce risposte mancanti, superate o sbagliate. Lo strumento non può sapere che esiste un'edizione più recente.
- Le dispense scansionate con colonne, tabelle o note a piè di pagina possono essere estratte male. Controlla a campione una tabella sul PDF.
- I documenti riservati o personali richiedono prima una verifica delle regole. Leggi i termini di Google e le norme della tua organizzazione, e vedi la nostra guida a [usare l'IA in sicurezza](@guide:safety).
- I lavori di corso hanno regole proprie. Segui la politica della tua scuola; la nostra guida [IA per studenti](@guide:ai-tools-for-students) la affronta.

Per alternative gratuite e strumenti complementari, vedi la nostra rassegna dei migliori strumenti di IA gratuiti. Se raggiungi un limite sul numero di fonti o sulla dimensione dei file, controlla le pagine di aiuto aggiornate di Google, perché limiti e funzioni dei piani cambiano.

## Approfondimento: registro delle affermazioni e citazioni fuori bersaglio

Non copiare mai l'output dello strumento direttamente nel tuo lavoro. Registra ogni affermazione che usi davvero.

```text
| Affermazione (parole mie) | File fonte | Pagina / sezione | Verificata aprendo il passaggio? | Note |
| ------------------------- | ---------- | ---------------- | -------------------------------- | ---- |
| <affermazione>            | <file>     | <p. 12>          | sì / no                          |      |
```

Un prompt che lo alimenta:

```text
Elenca le cinque affermazioni più importanti su <argomento>. Per ognuna indica: l'affermazione in una frase,
il nome della fonte e la frase esatta che la sostiene. Se un'affermazione non ha un sostegno diretto, scrivi "nessun sostegno diretto".
```

L'errore da tenere d'occhio è la **citazione fuori bersaglio**: il passaggio citato è vicino all'affermazione ma non la sostiene. Leggi la frase, non solo il numero di pagina. Anche il recupero ha un punto cieco: se il passaggio giusto non viene mai recuperato, la risposta può ignorarlo senza dirtelo. Chiedi quindi al blocco di elencare ciò che non è riuscito a trovare.

Quale strumento per quale situazione:

| Situazione | Scelta migliore | Compromesso |
| --- | --- | --- |
| Molti file, servono risposte con citazioni | Blocco appunti ancorato alle fonti | Controlla i limiti attuali di fonti del piano |
| Un solo documento breve | Incollalo in un assistente qualsiasi | Rapido, ma senza interfaccia per le citazioni |
| Fatti oltre i tuoi file | Assistente generico più controlli sul web | Più rischio di dettagli inventati |
| Materiale riservato | Nessuno dei due, finché non verifichi le regole | Anonimizza o rinuncia |

**Quando questo consiglio NON vale.** Se le tue fonti sono minuscole, o ti serve una risposta che lì non c'è, un blocco aggiunge solo attrito. E un registro è eccessivo per la lettura occasionale; usalo quando citerai il risultato o ci baserai una decisione.

Prima di affidarti a una risposta, scorri la [checklist di verifica delle risposte](@res:hallucination): ti dà una routine semplice per intercettare affermazioni sicure di sé ma sbagliate.

## Punti chiave

- NotebookLM, ora chiamato Gemini Notebook, risponde dalle fonti che aggiungi e mostra citazioni nel testo.
- Un blocco per argomento dà risposte più chiare di un mucchio misto di file.
- Chiedi le prove e ciò che manca, poi apri tu le citazioni.
- Guide di studio, quiz e riassunti audio sono bozze da controllare, non fatti definitivi.
- Limiti, funzioni e nomi cambiano, quindi usa come riferimento le pagine di aiuto aggiornate di Google.

## Domande frequenti

### A che cosa serve NotebookLM?

Serve a fare domande sui tuoi documenti, come PDF, pagine web e appunti, a riassumerli e a organizzarli. Le risposte vengono dalle tue fonti e includono citazioni. Studenti, ricercatori e professionisti lo usano per capire più in fretta grandi raccolte di letture.

### NotebookLM è la stessa cosa di Gemini Notebook?

Google ha annunciato nel luglio 2026 che NotebookLM ora si chiama Gemini Notebook. Secondo l'azienda, i blocchi e i link esistenti continuano a funzionare, e alcune pagine di aiuto e guide usano ancora il vecchio nome. Per i dettagli sul tuo account controlla le pagine aggiornate di Google.

### NotebookLM è gratuito?

Disponibilità e limiti dipendono dal tipo di account Google e cambiano nel tempo, perciò qui non riportiamo numeri. Controlla le pagine di aiuto aggiornate di Google e i dettagli del piano del tuo account per vedere che cosa è incluso.

### NotebookLM può sbagliare?

Sì. L'ancoraggio alle fonti riduce le risposte inventate, ma non elimina letture errate, contesto mancante o errori da testo estratto male. Apri le citazioni e confronta con il documento originale.

### Posso caricare documenti privati o riservati?

Solo se hai il diritto di condividerli e hai letto i termini sulla privacy del prodotto e le regole della tua organizzazione. Se hai dubbi, non caricare il file. Usa materiale pubblico o anonimizzato mentre impari lo strumento.
