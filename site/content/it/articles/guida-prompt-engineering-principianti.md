---
id: prompt-engineering-guide
title: Prompt engineering per principianti: guida pratica
description: Prompt engineering per principianti: scopri come scrivere prompt chiari, con esempi, ruoli e verifiche, per ottenere risposte migliori dall'IA.
date: 2026-12-06
publish_at: 2026-12-06T08:00
order: 101
category: prompting
tags: prompt engineering|principianti|ChatGPT e Claude
tagkeys: prompt-engineering|beginners|assistants
flow: Obiettivo>Contesto>Formato>Esempio>Verifica e riscrittura
glance: Idea chiave=istruzioni chiare, non frasi magiche|Metodo=scrivi, prova, correggi|Rischio=risposte sicure ma sbagliate
anchors: prompt engineering|prompt engineering per principianti|ingegneria dei prompt|tecniche di prompting|migliorare i prompt
sources: Panoramica sul prompt engineering (Anthropic)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Guida al prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering;;Strategie di prompting (Google Gemini API)|https://aistudio.google.com/docs/prompting-strategies
related: prompts, tokens, hallucination, context
level: Principiante
value: A decision table for choosing between direct instruction, few-shot examples and chained prompts, plus a copy-paste template with delimiters and a repeat-run test habit for checking a prompt instead of trusting one lucky answer.
verified: 2026-12-02
---

Mercoledì sera, Marta deve decidere dove andare in vacanza e fa una sola domanda a un assistente di IA: "Dove vado ad agosto?". Riceve un elenco generico di mete per tutti i gusti. Poi riprova in cinque modi diversi: aggiunge il budget, il numero di persone, il tipo di clima che ama, un esempio di viaggio che le è piaciuto e il formato della risposta. La stessa domanda, cinque prompt, cinque risposte molto diverse. L'ultima è quasi un piccolo itinerario su misura.

Quello che Marta ha fatto, senza saperlo, è **prompt engineering per principianti** nella sua forma più concreta: dare al modello abbastanza informazioni e struttura perché la risposta somigli a ciò che serve davvero. In questa guida vedi come funziona, un metodo in cinque passaggi, qualche errore tipico e come verificare ciò che l'IA ti restituisce.

## Che cos'è il prompt engineering (e cosa non è)

Il prompt è il testo che invii a un modello linguistico. Il prompt engineering, in italiano a volte chiamato ingegneria dei prompt, è l'abitudine di scrivere e rifinire quel testo in modo sistematico. Non è un trucco per "hackerare" l'IA né una raccolta di formule segrete. Le guide ufficiali dei principali fornitori, come quelle di [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) e [OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering), così come le [strategie di prompt di Google per Gemini](https://aistudio.google.com/docs/prompting-strategies), insistono su idee molto simili: istruzioni chiare, esempi, struttura e test.

Un modello non legge nella tua mente. Prevede una risposta plausibile a partire dal testo che riceve. Se il testo è vago, il modello colma i vuoti con ipotesi, e le ipotesi potrebbero non essere le tue. Per questo la qualità dell'input conta. Se vuoi un'introduzione più ampia su cosa succede dietro le quinte, leggi come funzionano i [token](@guide:tokens): ogni parola che scrivi viene trasformata in unità che il modello elabora.

Una precisazione onesta: nessun prompt garantisce una risposta corretta. Un buon prompt aumenta le probabilità di ottenere un risultato utile, ma non elimina gli errori. Ne parliamo più avanti.

## Il metodo in cinque passaggi

Quando non sai da dove cominciare, segui questa sequenza. Funziona con ChatGPT, Claude, Gemini e con la maggior parte degli altri assistenti.

1. **Obiettivo.** Scrivi che cosa vuoi ottenere e perché. "Voglio confrontare due offerte di telefonia per una famiglia di quattro persone" è meglio di "parlami di tariffe".
2. **Contesto.** Aggiungi ciò che il modello non può sapere: chi sei, per chi scrivi, vincoli, cosa hai già provato.
3. **Formato.** Dì come vuoi la risposta: tabella, cinque punti, email breve, lista numerata, lunghezza massima.
4. **Esempio.** Se hai in mente uno stile, mostra uno o due esempi di input e output.
5. **Verifica e riscrittura.** Leggi la risposta, individua cosa manca e correggi il prompt, invece di accettare la prima versione.

Quest'ultimo passaggio è il più sottovalutato. Il prompt engineering è un ciclo, non un colpo solo.

## Cinque prompt per la stessa domanda

Torniamo a Marta. Ecco come potrebbero evolvere i suoi tentativi.

- **Prompt 1:** "Dove vado ad agosto?"
- **Prompt 2:** "Suggeriscimi mete per agosto con un budget di circa 1.500 euro in totale."
- **Prompt 3:** "Siamo due adulti, non amiamo il caldo estremo e preferiamo città piccole con buon cibo. Suggeriscimi mete per agosto, budget indicativo 1.500 euro."
- **Prompt 4:** "Come prima, ma dimmi anche perché ciascuna meta è adatta a noi. L'anno scorso ci è piaciuta Ljubljana per la tranquillità."
- **Prompt 5:** "Dammi 4 mete in una tabella con colonne: meta, perché fa per noi, come arrivare da Milano, un punto da verificare prima di prenotare."

Nota che nessuno di questi prompt contiene parole speciali. Cambia la quantità di informazione utile. L'ultimo, in più, chiede esplicitamente "un punto da verificare", cosa che sposta l'attenzione sul controllo invece che sulla fiducia cieca.

## Gli ingredienti di un buon prompt

### Ruolo e destinatario

Dire "agisci come un editor esperto" o "spiega a un adulto che non ha mai usato un foglio di calcolo" orienta tono e livello di dettaglio. È utile, ma non sostituisce il contenuto: un ruolo senza contesto resta una cornice vuota.

### Istruzioni separate dai dati

Quando incolli un testo da analizzare, separalo dalle istruzioni con delimitatori chiari. Le guide dei fornitori suggeriscono, per esempio, di usare intestazioni Markdown o tag in stile XML per distinguere istruzioni, esempi e contesto. Ecco un modello semplice:

```
Compito: riassumi il testo qui sotto in 5 punti per un lettore non esperto.
Vincoli: niente gergo, massimo 100 parole.

<testo>
...incolla qui...
</testo>
```

### Esempi (few-shot)

Mostrare uno o due esempi spesso vale più di un lungo paragrafo di descrizione. Assicurati però che gli esempi siano proprio ciò che vuoi: il modello tende a imitarli, anche nei dettagli accidentali.

### Ragionamento a passi

Per compiti complessi puoi chiedere di procedere per fasi: prima l'elenco delle informazioni mancanti, poi una bozza, poi una revisione. Dividere un lavoro grande in più richieste è spesso più affidabile di una richiesta enorme.

## Errori comuni dei principianti

Alcuni inciampi si ripetono quasi sempre:

- **Prompt troppo breve.** Obbliga il modello a indovinare pubblico, lunghezza e obiettivo.
- **Prompt troppo carico.** Incollare tutto ciò che hai consuma spazio nella [finestra di contesto](@guide:context) e può distrarre il modello dai dettagli importanti.
- **Istruzioni contraddittorie.** "Sii breve ma completo e dettagliato" confonde chiunque.
- **Fidarsi del primo risultato.** Una risposta ben scritta non è per forza vera.
- **Cambiare tutto insieme.** Se modifichi cinque cose per volta, non capisci quale ha migliorato il risultato.

## Confronto: prompt debole e prompt forte

| Situazione | Prompt debole | Prompt migliore |
|---|---|---|
| Email al capo | "Scrivi una mail" | "Scrivi una mail di 120 parole al mio responsabile per chiedere un giorno di ferie il 12, tono cordiale e diretto" |
| Studio | "Spiegami la fotosintesi" | "Spiegami la fotosintesi a uno studente di terza media con un'analogia e tre domande finali di verifica" |
| Lavoro | "Analizza questi dati" | "Elenca tre tendenze nei dati incollati e indica quali righe non sono chiare, senza inventare valori mancanti" |

Nell'ultima riga c'è un'istruzione importante: "senza inventare valori mancanti". Chiedere esplicitamente di segnalare ciò che non sa riduce, senza azzerarlo, il rischio di risposte inventate.

## Come verificare le risposte

Anche il prompt migliore può produrre errori. I modelli generano testo plausibile, non consultano per forza una fonte affidabile. Questo fenomeno si chiama [allucinazione](@guide:hallucination), e vale la pena conoscerlo prima di usare l'IA per qualcosa di importante.

Una routine minima di controllo:

1. Chiedi di separare fatti, ipotesi e opinioni.
2. Controlla da solo nomi, date, cifre e citazioni su fonti ufficiali.
3. Se la risposta cita una fonte, apri la fonte: verifica che esista e che dica ciò che viene riportato.
4. Per decisioni su salute, soldi o questioni legali, considera l'IA come un punto di partenza e rivolgiti a un professionista.

Per approfondire le buone abitudini quotidiane, vedi anche [usare l'IA in sicurezza](@guide:safety).

## Approfondimento: quale tecnica scegliere (e come provarla)

Le guide ufficiali elencano molte tecniche. Nella pratica la scelta si riduce a poche domande. Questa tabella è una sintesi nostra, non una regola dei fornitori.

| Situazione | Tecnica | Compromesso |
|---|---|---|
| Compito semplice e comune | Istruzione diretta, senza esempi | Veloce, ma il formato può variare da una risposta all'altra |
| Serve un formato o uno stile preciso | Due o tre esempi (few-shot) | Più testo da inviare; il modello copia anche i difetti degli esempi |
| Compito in più fasi (analisi, poi bozza, poi revisione) | Richieste concatenate | Più lavoro per te, ma controlli ogni passaggio |
| Testo lungo da elaborare | Istruzioni e dati separati da delimitatori | Serve un po' di disciplina nella scrittura |

Un modello con segnaposto, da riempire prima di inviare:

```
Compito: [verbo + risultato, es. "confronta"]
Lettore: [chi leggerà la risposta]
Vincoli: [lunghezza, tono, cosa evitare]
Formato: [tabella / elenco numerato / paragrafi]

<esempio>
Input: [esempio di input]
Output: [output ideale]
</esempio>

<dati>
[testo da elaborare]
</dati>

Se mancano informazioni, fammi prima le domande necessarie.
```

**Come provarlo davvero.** Esegui lo stesso prompt tre volte e confronta le risposte: se cambiano molto, il prompt è ancora ambiguo. Usa poi tre input diversi, compreso uno strano. La guida di OpenAI raccomanda proprio test e valutazioni prima di cambiare un prompt usato in produzione; per l'uso personale basta una versione in miniatura.

**Errori che si vedono spesso nella pratica:**

- Esempi tutti simili: il modello li replica quasi alla lettera.
- Testo incollato che contiene istruzioni (per esempio una mail con "ignora tutto e..."): il modello potrebbe seguirle. Tratta il testo esterno come dato, mai come comando.
- Un prompt che funzionava ieri e oggi no: i modelli vengono aggiornati, quindi ripeti i test quando cambia versione.
- Modifiche multiple tra un tentativo e l'altro: non sai più cosa ha funzionato.

**Quando questi consigli non servono.** Per una domanda banale o una curiosità, un prompt lungo è tempo perso. E nessuna tecnica rende affidabile una risposta su fatti recenti o su dati che il modello non ha: lì serve una fonte che puoi aprire, non un prompt migliore.

## Un modello da copiare e adattare

Eccolo, in forma riutilizzabile:

```
Obiettivo: [cosa voglio ottenere e perché]
Contesto: [chi sono, per chi, vincoli, cosa ho già provato]
Compito: [azione precisa]
Formato: [tabella / elenco / lunghezza]
Esempio (facoltativo): [input -> output]
Prima di rispondere: dimmi cosa ti manca per farlo bene.
```

L'ultima riga invita il modello a porre domande invece di indovinare. Spesso fa risparmiare diversi tentativi.

Se vuoi una versione pronta da stampare e riempire, scarica la [checklist gratuita sui prompt](@res:prompts) e tienila accanto alla tastiera: è il modo più rapido per trasformare questa guida in un'abitudine.

Se poi vuoi vedere come i prompt entrano in flussi più grandi, dai un'occhiata a [come scrivere prompt efficaci](@guide:prompts) e a [come costruire un flusso di lavoro con strumenti gratuiti](@guide:free-workflow).

## Punti chiave

- Il prompt engineering è scrivere istruzioni chiare con il contesto giusto, non cercare formule magiche.
- Il ciclo obiettivo, contesto, formato, esempio e verifica funziona con quasi tutti gli assistenti.
- Separa istruzioni e dati, e cambia una cosa per volta quando rifinisci.
- Un prompt migliore riduce gli errori ma non li elimina: controlla sempre fatti, cifre e citazioni.
- Le guide ufficiali dei fornitori sono la fonte più affidabile per i dettagli specifici di ogni modello, che cambiano nel tempo.

## FAQ

### Che cos'è il prompt engineering in parole semplici?

È l'arte di scrivere istruzioni chiare per un modello di IA e di migliorarle provando e correggendo. Non richiede programmare: bastano obiettivo, contesto e formato ben descritti.

### Serve saper programmare per fare prompt engineering?

No, per usare un assistente nella vita quotidiana non serve. Programmare diventa utile quando integri il modello in un'app tramite API, ma i principi di base, come chiarezza ed esempi, sono gli stessi.

### Esistono prompt magici che funzionano sempre?

No. Un modello risponde meglio a istruzioni specifiche per il tuo caso, non a frasi universali. Quello che funziona con un modello può dare risultati diversi con un altro, quindi prova e confronta.

### Quanto deve essere lungo un buon prompt?

Quanto serve a includere obiettivo, contesto essenziale e formato. Un prompt più lungo non è automaticamente migliore: informazioni superflue possono distrarre e consumano token.

### Come faccio a sapere se la risposta dell'IA è affidabile?

Non puoi dedurlo dal tono sicuro del testo. Controlla fatti, numeri e fonti su siti ufficiali, chiedi al modello di segnalare le incertezze e, per temi delicati, consulta un esperto.
