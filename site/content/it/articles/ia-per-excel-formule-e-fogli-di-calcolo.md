---
id: ai-for-excel
title: IA per Excel: formule spiegate, corrette e verificate
description: IA per Excel e fogli di calcolo: come farti spiegare una formula, correggerla e controllarla, con prompt pronti e verifiche per evitare errori.
date: 2026-12-31
publish_at: 2026-12-31T08:00
order: 114
category: workflows
tags: Excel|fogli di calcolo|formule
tagkeys: excel|spreadsheets|formulas
flow: Descrivi i dati>Chiedi la formula>Fatti spiegare i passaggi>Prova su pochi casi>Verifica il risultato
glance: Utile per=formule, errori e pulizia dei dati|Rischio=formula plausibile ma sbagliata|Controllo=prova su 3-5 righe calcolate a mano
anchors: IA per Excel|IA per i fogli di calcolo|formule Excel con l'IA|correggere una formula Excel|IA e Google Sheets
sources: Copilot in Excel (Supporto Microsoft)|https://support.microsoft.com/en-us/copilot-excel;;Gemini in Fogli Google (Guida di Google)|https://support.google.com/docs/answer/14218565;;Guida al prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering
related: prompts, hallucination, safety, free-workflow
level: Principiante
value: A formula-audit routine with a copy-paste prompt that forces the AI to list its assumptions, a test-table template with edge cases, and a decision rule for when a formula should be replaced by a pivot table or Power Query.
verified: 2026-12-02
---

Davide gestisce le spese di un piccolo negozio e ogni fine mese un foglio di calcolo gli restituisce un totale che non gli torna. In una cella c'è una formula lunga, scritta anni fa da un collega, e nessuno ricorda come funziona. Incolla la formula in un assistente e chiede: "Spiegami cosa fa, passo per passo". Scopre che somma anche le righe vuote di un intervallo mal impostato. Si fa proporre una correzione, la prova su cinque righe calcolate a mano e solo dopo la applica a tutta la colonna.

È il modo giusto di usare l'**IA per Excel e per i fogli di calcolo**: come assistente che spiega, propone e rilegge, mentre tu controlli il risultato. In questa guida trovi cosa può fare l'IA, prompt pronti per formule e errori, una routine di verifica e i rischi da tenere d'occhio, in particolare con i dati riservati.

## Cosa può fare l'IA con un foglio di calcolo

Le funzioni di IA integrate cambiano spesso, per cui conviene leggere le pagine ufficiali. Secondo il supporto Microsoft, [Copilot in Excel](https://support.microsoft.com/en-us/copilot-excel) può generare formule, riassumere dati, creare grafici e tabelle pivot, evidenziare, ordinare e filtrare, e richiede una licenza Copilot la cui disponibilità dipende dall'abbonamento e dalle impostazioni della tua organizzazione. La stessa pagina descrive modalità in cui l'assistente si limita a rispondere in chat, senza modificare il file, oppure propone un piano da approvare prima di intervenire.

Per Fogli Google, la [guida di Google](https://support.google.com/docs/answer/14218565) indica che Gemini può creare tabelle e formule, analizzare dati e costruire grafici, ma richiede un piano idoneo, funziona meglio con file nativi di Fogli (i file .xlsx vanno prima salvati come Fogli Google) e può dare risultati inesatti. Avverte inoltre che i grafici generati non si aggiornano se cambiano i dati di origine.

Anche senza strumenti integrati puoi usare un assistente generalista come ChatGPT, Claude o Gemini: descrivi i dati o incolla un piccolo esempio e chiedi la formula. È un buon punto di partenza, a patto di non caricare dati riservati (ne parliamo più avanti).

## Quattro compiti in cui l'IA è davvero utile

- **Spiegare una formula.** Ti dice, parte per parte, che cosa fa `SE`, `CERCA.VERT` o `CERCA.X` in quella cella.
- **Scrivere una formula da una descrizione.** "Somma gli importi della colonna C solo se la colonna B contiene 'Affitto'".
- **Trovare un errore.** Interpreta messaggi come `#VALORE!`, `#RIF!` o `#N/D` e propone cause probabili.
- **Pulire dati.** Separare nome e cognome, uniformare le date, togliere spazi in eccesso.

Attenzione alla lingua: in Excel italiano i nomi delle funzioni sono localizzati e il separatore degli argomenti è di solito il punto e virgola, mentre in inglese è la virgola. Dì all'assistente quale versione usi, altrimenti la formula potrebbe non funzionare quando la incolli.

## Il metodo in cinque passi

1. **Descrivi la struttura.** Indica nome delle colonne, tipo di dati (testo, numeri, date) e intervalli. Non serve incollare l'intero file: bastano intestazioni e tre righe di esempio.
2. **Dì cosa vuoi ottenere.** Il risultato atteso, in una frase precisa.
3. **Specifica programma e lingua.** Excel o Fogli Google, versione e lingua delle funzioni.
4. **Chiedi la spiegazione, non solo la formula.** Una formula spiegata si può controllare, una formula nuda no.
5. **Prova su pochi casi.** Calcola a mano tre o cinque righe, anche una con un valore anomalo, e confronta.

### Un prompt di partenza

```
Uso Excel in italiano (separatore: punto e virgola).
Colonne: A = data, B = categoria, C = importo.
Ecco tre righe di esempio:
01/11/2026 | Affitto | 800,00
03/11/2026 | Forniture | 120,50
05/11/2026 | Affitto | 50,00

Voglio il totale degli importi della categoria "Affitto" per novembre 2026.
Scrivimi la formula, spiegamela passo per passo e dimmi
quali casi particolari potrebbero rompere il risultato.
```

Più sai spiegare il problema, meglio funziona: i principi dei [prompt efficaci](@guide:prompts) valgono anche qui, come ricorda la [guida di OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) con l'invito a fornire esempi e a separare istruzioni e dati. Per i testi lunghi incollati nel prompt conta anche la [finestra di contesto](@guide:context).

## Confronto: formula scritta a mano e formula suggerita

| Aspetto | A mano | Con l'IA |
|---|---|---|
| Velocità | Dipende dall'esperienza | Spesso rapida per formule complesse |
| Comprensione | La capisci mentre la scrivi | Devi farti spiegare i passaggi |
| Rischio d'errore | Errori di battitura e di intervallo | Formula plausibile ma con ipotesi sbagliate |
| Controllo | Naturale, perché la conosci | Va fatto in modo esplicito |

## Verificare: il passo che evita i danni

Una formula suggerita dall'IA può essere ben scritta e comunque sbagliata, per esempio perché ha frainteso quali colonne contano o perché usa un intervallo troppo corto. Questo rientra nel tema delle [allucinazioni dell'IA](@guide:hallucination): un'affermazione sicura non è per questo corretta.

Una routine semplice:

1. **Prova su un campione.** Calcola a mano alcune righe e confrontale con il risultato.
2. **Testa i casi limite.** Celle vuote, testo al posto di numeri, date in formati diversi, valori negativi.
3. **Controlla gli intervalli.** Verifica che la formula copra tutte le righe, comprese quelle aggiunte in futuro.
4. **Usa un secondo controllo indipendente.** Una tabella pivot o un totale parziale ottenuto con un altro metodo.
5. **Lavora su una copia.** Prima di applicare modifiche massicce, salva una versione di backup del file.
6. **Annota la formula.** Scrivi in una cella di commento cosa fa e perché: sarai grato al te del futuro.

Quando un assistente integrato può modificare il foglio, vale la stessa prudenza: preferisci le modalità che mostrano un piano o una risposta in chat prima di applicare, e controlla il risultato.

## Dati e privacy: cosa non incollare

Un foglio di calcolo spesso contiene dati personali, stipendi, clienti, informazioni finanziarie. Prima di incollarli in un assistente:

- sostituisci nomi e codici con valori fittizi, o usa solo poche righe anonime;
- controlla le impostazioni di privacy dello strumento e le regole della tua azienda;
- non inserire mai password, IBAN completi o dati sanitari.

Per una panoramica più ampia leggi [usare l'IA in sicurezza](@guide:safety). Se invece vuoi inserire l'IA in una routine più larga di lavoro con strumenti gratuiti, dai un'occhiata al [flusso di lavoro con strumenti gratuiti](@guide:free-workflow).

## Approfondimento: audit di una formula prima di fidarti

Chiedi all'IA non solo la formula ma anche le ipotesi su cui si regge. Questo prompt le rende esplicite:

```
Dopo la formula, elenca:
1) le ipotesi che hai fatto sui miei dati,
2) tre casi che la romperebbero (celle vuote, testo nei numeri, date come testo),
3) un controllo alternativo con un metodo diverso (es. tabella pivot).
```

Poi costruisci una piccola tabella di test in un foglio a parte, con il risultato atteso calcolato a mano:

| Caso | Input | Atteso (a mano) | Risultato formula | OK? |
|---|---|---|---|---|
| Normale | [riga tipica] | [valore] | [valore] | |
| Cella vuota | [riga con buco] | [valore] | [valore] | |
| Testo nel numero | "1.200 €" come testo | [valore] | [valore] | |
| Categoria con spazio finale | "Affitto " | [valore] | [valore] | |

L'ultimo caso è una causa classica di somme che non tornano: uno spazio invisibile fa fallire il confronto. Chiedi di verificare anche questo.

**Formula, pivot o altro?** Una regola pratica nostra: se la stessa operazione si ripete su molti raggruppamenti (totali per categoria, per mese), una tabella pivot è più facile da controllare di dieci formule `SOMMA.SE`. Se devi pulire dati importati ogni mese, valuta Power Query in Excel invece di riscrivere formule ogni volta, ma verifica sulla guida Microsoft se è disponibile nella tua versione. Se il foglio è condiviso da più persone, evita formule che nessuno sa spiegare: documentale in una nota.

**Insidie che si incontrano spesso:**

- Formule in inglese incollate in un Excel italiano: errore di nome o di separatore.
- Intervalli fissi (`C2:C100`) che ignorano le righe aggiunte dopo: usa tabelle strutturate o intervalli più ampi, e controlla.
- Numeri memorizzati come testo, che sembrano giusti ma non si sommano.
- Funzioni nuove che non esistono nella versione di un collega.

**Quando questi consigli non si applicano.** Per modelli finanziari o fogli con conseguenze legali, un controllo a campione non basta: serve una revisione da parte di chi conosce il processo. E le funzioni di IA integrate possono modificare il file direttamente: nelle modalità che lo permettono lavora sempre su una copia.

## Errori comuni da evitare

- **Chiedere "sistemami il foglio" senza dettagli.** Il modello inventerà assunzioni.
- **Copiare la formula senza adattare i riferimenti di cella.** Controlla sempre che le colonne siano quelle giuste.
- **Fidarsi di una funzione che non conosci.** Cercala nella guida ufficiale del programma.
- **Applicare a tutto il file al primo tentativo.** Prova su una copia.
- **Dimenticare la versione.** Alcune funzioni esistono solo nelle versioni più recenti di Excel.

Se vuoi un promemoria rapido su come individuare e controllare le risposte sbagliate dell'IA, scarica la [checklist gratuita contro le allucinazioni](@res:hallucination) e usala ogni volta che applichi una formula nuova.

## Punti chiave

- L'IA è ottima per spiegare formule, proporre correzioni e pulire dati, ma non sostituisce il tuo controllo.
- Descrivi struttura, risultato atteso, programma e lingua delle funzioni.
- Fatti sempre spiegare la formula e provala su poche righe calcolate a mano.
- Lavora su una copia e non incollare dati personali o riservati.
- Le funzioni di IA integrate e le loro condizioni cambiano: consulta le pagine ufficiali di Microsoft e Google.

## FAQ

### Come uso l'IA per scrivere una formula Excel?

Descrivi le colonne, il risultato che vuoi e la lingua del tuo Excel, magari con tre righe di esempio. Chiedi poi la formula con la spiegazione dei passaggi e provala su pochi casi calcolati a mano.

### L'IA può correggere una formula che dà errore?

Spesso sì: incollando la formula e il messaggio di errore, come `#VALORE!`, l'assistente può indicare le cause probabili. Verifica comunque la correzione, perché potrebbe basarsi su ipotesi sbagliate sui tuoi dati.

### Copilot in Excel è gratuito?

Secondo il supporto Microsoft richiede una licenza Copilot, la cui disponibilità dipende dall'abbonamento e dalle impostazioni dell'organizzazione. Controlla la pagina ufficiale per le condizioni attuali.

### È sicuro caricare un file Excel con dati dei clienti in un assistente?

In genere è meglio di no, a meno che le regole della tua azienda e dello strumento lo permettano. Anonimizza i dati o usa righe di esempio fittizie, e non inserire mai password o dati sanitari.

### Come faccio a capire se la formula suggerita è giusta?

Calcola a mano alcune righe, inclusi casi limite come celle vuote o testo, e confronta il risultato. Aggiungi un controllo indipendente, per esempio una tabella pivot, e lavora su una copia del file.
