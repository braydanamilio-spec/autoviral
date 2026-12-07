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
value: Una routine di controllo delle formule con un prompt da copiare che obbliga l'IA a elencare le proprie ipotesi, un modello di tabella di prova con i casi limite e una regola per decidere quando sostituire una formula con una tabella pivot o con Power Query.
verified: 2026-12-02
format: troubleshooting
opening: myth
---

**Mito: se l'IA ha scritto la formula e Excel mostra un numero, il numero è giusto.** Non è così. Excel controlla solo che la formula sia valida, non che significhi ciò che intendevi. Una formula può funzionare senza errori e sommare comunque le righe sbagliate, saltare i nomi con uno spazio in fondo o arrotondare troppo presto. L'**IA per Excel e i fogli di calcolo** è ottima per spiegare e abbozzare, e inaffidabile come giudice di se stessa.

Per questo la pagina è organizzata come arrivano davvero i problemi: per sintomo. Trova ciò che vedi, scorri le cause probabili in ordine, conferma ciascuna con un controllo rapido e poi applica la correzione. Le idee valgono per Excel, Google Fogli e strumenti simili.

| Che cosa vedi | Vai a |
| --- | --- |
| #VALORE! in molte righe | Sintomo 1 |
| Un totale sbagliato senza avvisi, o giusto solo sulla riga 2 | Sintomo 2 |
| #N/D, #NOME? o una formula incollata che viene rifiutata | Sintomo 3 |
| Nessun errore ma non ti fidi | Dimostra la correzione |

## Da dove partire: che cosa dare all'assistente

Un modello non vede la tua cartella di lavoro se non gliela mostri, quindi tira a indovinare colonne, intervalli e tipi di dato. Dagli questo, con valori finti al posto di quelli veri:

```text
Uso Excel per Microsoft 365 su Windows, impostazioni italiane. Colonna A: codici prodotto (testo).
Colonna B: quantità (numeri, alcune celle vuote). Foglio "Prezzi": codici in A, prezzi unitari in B.
La colonna C deve mostrare quantità x prezzo, e niente quando la quantità è vuota.
Formula: [formula]. Errore: [messaggio esatto].
Spiega che cosa non va, dammi una formula corretta per la riga 2 e tre casi di prova da controllare a mano.
```

L'ultima frase è la più importante: obbliga l'assistente a dire che aspetto ha una risposta corretta. Usa dieci righe o meno, rese anonime: più dati incolli, più riempi la [finestra di contesto](@guide:context) senza guadagnare precisione. Sostituisci nomi, email e importi, controlla le opzioni sui dati dello strumento (OpenAI le descrive nelle [FAQ sui controlli dei dati](https://help.openai.com/en/articles/7730893-data-controls-faq)) e rispetta le regole del tuo datore di lavoro; vedi [usare l'IA in sicurezza](@guide:safety). La guida ai [prompt efficaci](@guide:prompts) e le [buone pratiche di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) spiegano perché il contesto cambia i risultati. L'assistente di Microsoft è descritto in [Introduzione a Copilot in Excel](https://support.microsoft.com/en-us/copilot-excel); ciò che ottieni dipende da piano, piattaforma e impostazioni.

## Sintomo 1: #VALORE! in molte righe

**Cause probabili, dalla più comune**

1. Una formula a monte restituisce `""` (stringa vuota). È testo, e moltiplicare testo dà #VALORE!. Un tipico report mensile con quaranta errori in una colonna spesso si riduce proprio a questo.
2. Numeri memorizzati come testo, per esempio da un'importazione CSV.
3. Uno spazio o uno spazio non separabile dentro una cella numerica.
4. Un intervallo usato dove ci si aspetta un singolo valore.

**Come verificare:** Clicca su una cella con errore e usa Formule > Valuta formula, che Microsoft descrive in [Valutare una formula annidata un passaggio alla volta](https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time). Procedi finché non trovi la prima parte che diventa errore o testo. Per contare i numeri salvati come testo (adatta l'intervallo):

```excel
=SOMMA.PRODOTTO(NON(VAL.NUMERO(B2:B100))*(B2:B100<>""))
```

Un valore maggiore di 0 significa che alcune voci sono testo.

**Rimedio:** Per la causa 1, restituisci 0 invece di `""` e nascondi gli zeri con un formato numerico, oppure proteggi chi usa il risultato: `=SE(C2="";"";C2*D2)`. Per le cause 2 e 3, converti in una colonna di appoggio e fai puntare la formula lì.

## Sintomo 2: il totale è sbagliato, o solo la riga 2 sembra giusta

Non compare alcun errore, e per questo è il sintomo pericoloso.

**Cause probabili**

1. Nomi con spazi finali: `SOMMA.PIÙ.SE` non abbina "Rossi " a "Rossi".
2. Un intervallo che si ferma prima delle righe nuove, o riferimenti a colonna intera mescolati con intervalli fissi.
3. Arrotondamenti applicati troppo presto, che accumulano piccole differenze.
4. Duplicati contati due volte, o celle vuote trattate come zero quando andrebbero saltate.

**Come verificare:** Filtra un cliente e somma gli importi a mano. Poi prova le righe limite: una vuota, un duplicato, un negativo, un valore di testo, un cliente senza ordini (mostra 0 e non un errore?).

**Rimedio:** Pulisci i nomi in una colonna di appoggio con `=ANNULLA.SPAZI(A2)`, usa una tabella così le righe nuove sono incluse in automatico e arrotonda una sola volta, alla fine. Chiedi all'assistente "una versione che un principiante possa mantenere" invece di una riga astuta.

## Sintomo 3: #N/D, #NOME? o la formula viene rifiutata

**Cause probabili**

1. **#NOME?** o rifiuto per una funzione che la tua versione non ha. `CERCA.X` (in inglese `XLOOKUP`) esiste in Microsoft 365 e in Excel 2021, ma non in versioni più vecchie come Excel 2016 o 2019.
2. **Impostazioni regionali.** In Italia gli argomenti si separano con il punto e virgola e i nomi delle funzioni sono in italiano. Una formula copiata da un sito o da un assistente in inglese, con virgole e `IF`, `SUMIFS`, `VLOOKUP`, viene rifiutata solo per questo.
3. **#N/D** da una ricerca a corrispondenza esatta che non trova la chiave: ancora spazi finali, oppure numeri da una parte e testo dall'altra.
4. Un ordine degli argomenti scambiato, che i modelli producono a volte.

**Come verificare:** Di' all'assistente la tua versione e le impostazioni regionali, e chiedi un'alternativa con `INDICE`/`CONFRONTA` se il problema è `CERCA.X`. Controlla la chiave di ricerca con `=VAL.NUMERO(A2)` su entrambi i lati.

**Rimedio:** Usa la funzione compatibile, sostituisci le virgole con il punto e virgola e i nomi inglesi con quelli italiani, e pulisci le colonne chiave. Chiedi direttamente all'assistente: "scrivi la formula con i nomi delle funzioni di Excel in italiano e il punto e virgola".

## Dimostra la correzione: celle di controllo che non si fidano dell'autore

Chiunque abbia scritto la formula, aggiungi un secondo metodo indipendente. Se la colonna F contiene i totali per cliente calcolati con `SOMMA.PIÙ.SE` da un foglio Ordini:

```excel
=SE(ARROTONDA(SOMMA(Ordini!C:C)-SOMMA(F2:F50);2)=0;"OK";"DIFFERENZA")
```

Un cliente mancante dall'elenco o un nome con uno spazio fuori posto fanno comparire DIFFERENZA. Tieni un foglio di dati grezzi che non modifichi mai, costruisci le formule su un altro foglio, colora gli input in modo diverso dalle formule e scrivi in un commento lo scopo delle formule complesse. Se dopo la spiegazione dell'IA non sai spiegare la formula a un collega, semplificala.

## Approfondimento: quale strumento, e quando non vale

Chiedi all'assistente quale approccio è adatto prima che scriva una formula di 400 caratteri.

| Esigenza | Usa | Compromesso |
| --- | --- | --- |
| Calcolo una tantum | Formula | Rapido, ma la logica resta nascosta nelle celle |
| Pulizia ripetuta di importazioni disordinate | Power Query (Recupera e trasforma dati) | Passaggi ripetibili; richiede un po' di studio |
| Procedure grandi o ricorrenti | Uno script o un database | Più lavoro iniziale, test più semplici |

Altre insidie: le funzioni volatili che rallentano i file grandi e le "correzioni" dell'IA che cambiano in silenzio un intervallo o un arrotondamento. La stessa abitudine di verificare prima di fidarsi vale per i dati di ricerca, come in [IA per articoli scientifici](@guide:ai-for-research-papers). Le risposte sbagliate dette con sicurezza sono lo schema descritto nelle [allucinazioni dell'IA](@guide:hallucination), e un assistente gratuito è facile da trovare nella nostra lista dei [migliori strumenti di IA gratuiti](@guide:best-free-ai-tools).

**Quando questo non vale:** Se il foglio alimenta bilanci, verifiche o cifre regolamentate, prima viene il processo di revisione e di controllo delle modifiche della tua organizzazione, e i suggerimenti dell'IA sono solo bozze. Per un elenco personale usato una volta, questo livello di controllo è più di quanto serva.

## Il passo successivo

Scarica o salva la [checklist gratuita per verificare i fatti dell'IA](@res:hallucination) e tienila accanto al foglio su cui lavori. Le domande sono quelle che tengono onesto il lavoro con le formule dell'IA: da dove viene questo dato, posso confermarlo con un secondo metodo, che cosa succede ai margini. Abbinala alla [guida al prompt engineering](@guide:prompt-engineering-guide) per una routine che puoi riusare su ogni foglio.

## Punti chiave

- Una formula che restituisce un numero non è la prova che il numero sia corretto.
- Parti dal sintomo, scorri le cause in ordine e conferma ciascuna con un controllo rapido.
- Dai all'assistente versione, contenuto delle colonne ed errore esatto, e chiedi i casi di prova.
- Aggiungi una cella di riconciliazione e rendi anonimi i dati che condividi.

## Domande frequenti
### ChatGPT può correggere le formule di Excel?

Sì, spesso riesce a spiegare perché una formula fallisce e a proporne una corretta se gli dai la formula, l'errore e una descrizione delle colonne. Non vede il tuo file, quindi prova il risultato su righe che sai calcolare a mano.

### È sicuro caricare il mio foglio di calcolo su uno strumento di IA?

Non senza riflettere. I fogli contengono spesso dati personali o riservati. Usa campioni anonimi, controlla le impostazioni sui dati dello strumento e segui la politica del tuo datore di lavoro. Per i file sensibili usa solo strumenti approvati dalla tua organizzazione.

### Qual è la migliore IA per Excel?

Dipende dalla tua situazione. Gli assistenti integrati come Copilot lavorano sul tuo file dove disponibili, mentre i chatbot generali sono flessibili e utili per spiegare le formule. Disponibilità e limiti cambiano: controlla le pagine di aiuto aggiornate e prova con un piccolo esempio.

### Perché l'IA mi dà una formula che non funziona?

I motivi comuni sono il contesto mancante sulla struttura del foglio, una funzione che la tua versione di Excel non ha, argomenti nell'ordine sbagliato, nomi di funzione in inglese con le impostazioni italiane, o dati salvati come testo invece che come numeri. Dai più dettagli e chiedi i casi di prova.

### L'IA può pulire dati disordinati in Excel?

Può suggerire formule, funzioni di testo o passaggi per separare, ripulire e uniformare le colonne. Applicali prima a una copia dei dati e confronta un campione dei risultati con l'originale prima di sostituire qualsiasi cosa.
