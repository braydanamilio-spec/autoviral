---
id: hallucination
title: Allucinazioni dell'IA: perché i modelli inventano
description: Che cosa sono le allucinazioni dell'IA, perché accadono, dove il rischio è maggiore e le abitudini per scoprire e ridurre le risposte inventate.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
seo_title: Allucinazioni IA: cosa sono e come riconoscerle
---

Chiedi a un assistente IA una fonte e ti restituisce una citazione impeccabile, con autori, rivista e anno. La cerchi e l'articolo non esiste. Questa è un'**allucinazione**: un testo fluido e sicuro di sé, ma falso, non supportato o inventato. Le **allucinazioni dell'IA** sono uno dei limiti più importanti da capire se usi l'IA per qualcosa che conta.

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

## Punti chiave

- Un'allucinazione è un output fluido e sicuro di sé, ma falso o non supportato.
- I modelli prevedono testo plausibile, quindi possono riempire i vuoti con dettagli inventati.
- Il rischio sale con fatti poco noti, numeri, citazioni ed eventi recenti.
- Controlla i dettagli, apri le fonti e confronta le affermazioni importanti.
- Riduci il rischio fornendo il testo di partenza, ammettendo il "non lo so", restringendo i compiti e verificando in proporzione alla posta in gioco.

Vuoi una versione stampabile? Scarica qui sotto la checklist gratuita di verifica delle risposte dell'IA.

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
