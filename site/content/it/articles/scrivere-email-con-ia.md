---
id: ai-email-writer
title: Scrivere email con l'IA: casi delicati, la tua voce
description: Usa l'IA per scrivere un'email delicata a un cliente, regolare il tono e farla suonare tua, senza far trapelare dati privati o inviare errori.
date: 2026-12-24
publish_at: 2026-12-24T08:00
order: 112
category: prompting
tags: scrivere email con IA|prompt per email|scrittura professionale
tagkeys: email-writer|email-prompts|professional-writing
flow: Definisci l'obiettivo>Dai il contesto>Fai la bozza>Regola il tono>Controlla e invia
glance: Uso migliore=Bozze e regolazione del tono|Mai condividere=Dati privati dei clienti|Ultimo passo=Leggi e invii tu
anchors: scrivere email con IA|generatore di email IA|assistente email IA|prompt per email|IA per scrivere email
sources: Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;Google Workspace Help: Help me write in Gmail|https://support.google.com/mail/answer/13955415;;Microsoft Support: Copilot in Outlook|https://support.microsoft.com/en-us/copilot-outlook
related: prompts, safety, prompt-engineering-guide, ai-resume-builder
level: Principiante
verified: 2026-12-02
value: Una nota di stile riutilizzabile più una coppia di prompt di controllo prima dell'invio per le email scritte con l'IA, una tabella decisionale in base alla posta in gioco su quando usare l'IA e le insidie delle catene di messaggi che quasi tutte le guide ignorano.
format: teardown
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

La guida al prompting di Anthropic riduce il mestiere a un'abitudine che hai già: istruisci il modello come istruiresti un nuovo collega capace che non ha mai visto il tuo progetto, con istruzioni chiare e il contesto che gli manca ([Anthropic: prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), parafrasato). La maggior parte delle delusioni di chi vuole **scrivere email con l'IA** dipende da istruzioni mancanti, non da un modello debole.

Il modo più rapido per vederlo è smontare una richiesta realistica. Qui sotto c'è un tipico primo tentativo, indicato come esempio, e lo sezioniamo riga per riga: cosa chiede, cosa il modello è costretto a indovinare e la riscrittura che chiude ogni lacuna.

## Il campione: un'email di ritardo, primo tentativo

Esempio illustrativo (inventato per questa analisi; la situazione è tipica, non è un caso di studio). Una designer freelance deve dire a un cliente di lunga data che la consegna slitterà di due settimane. Il primo prompt:

```text
Scrivi un'email al mio cliente dicendo che il progetto è in ritardo. Rendila professionale.
```

Un modello può riempire i vuoti solo con le scelte più medie. Aspettati una bozza con «spero che questa email ti trovi bene», vaghe «circostanze impreviste», delle scuse che sembrano più grandi del problema e spesso una nuova data inventata o un'offerta che non hai mai fatto. Qui il modello non ha niente di sbagliato. Il prompt ha lasciato aperte quattro decisioni, e il modello le ha prese al posto tuo.

## Analisi riga per riga

| Frammento del prompt | Cosa il modello deve indovinare | Errore che vedrai |
| --- | --- | --- |
| «Scrivi un'email» | Lunghezza, struttura, oggetto | Cinque paragrafi dove bastavano tre frasi |
| «al mio cliente» | Rapporto, anzianità, nome o cognome | Un'apertura rigida per qualcuno che conosci bene |
| «il progetto è in ritardo» | Perché, di quanto, cosa succede ora | Motivo inventato, data inventata |
| «Rendila professionale» | Calda o fredda, di scuse o ferma | Riempitivi aziendali generici |
| (mancante) | Regole su cosa NON aggiungere | Promesse, sconti, ammissioni di colpa |

Ogni riga corrisponde a una delle cinque parti di una buona richiesta: chi scrive e chi legge, l'obiettivo, i fatti e solo i fatti, tono e lunghezza, e le regole. Il sistema è tutto qui. Il resto della pagina è riscrittura commentata.

## La riscrittura, commentata

```text
Scrivi un'email da parte mia, una designer freelance, a un cliente con cui   <- chi scrive, chi legge
lavoro da due anni.                                                          <- rapporto
Obiettivo: comunicare che la consegna sarà due settimane dopo il previsto e  <- un solo obiettivo
proporre una chiamata giovedì.
Fatti: il suo feedback è arrivato con una settimana di ritardo. Nuova data di consegna: il 28.  <- solo fatti
Tono: cordiale, diretto, senza prostrarsi. Meno di 150 parole.               <- tono e lunghezza
Usa solo i fatti qui sopra. Non aggiungere promesse, sconti o motivazioni.   <- la regola che ti salva
Se ti servono informazioni, chiedimele. Dammi due opzioni per l'oggetto.
```

(Togli i commenti con le frecce prima di inviare il prompt; sono annotazioni per questa pagina.)

Prima e dopo, come diff di ciò che cambia nel comportamento dell'output:

```diff
- Scrivi un'email al mio cliente dicendo che il progetto è in ritardo. Rendila professionale.
+ Scrivi un'email da parte mia, designer freelance, a un cliente da due anni.
+ Obiettivo: consegna due settimane dopo; proporre una chiamata giovedì.
+ Fatti: feedback arrivato con una settimana di ritardo; nuova data il 28.
+ Tono: cordiale, diretto, meno di 150 parole. Usa solo questi fatti; se hai dubbi, chiedi.
```

Le ultime due righe portano gran parte del valore. «Usa solo i fatti qui sopra» ferma l'invenzione, e «chiedimele» trasforma una supposizione silenziosa in una domanda a cui puoi rispondere. Per una guida generale a questo mestiere, vedi la nostra [guida a scrivere prompt migliori](@guide:prompts) e la [guida al prompt engineering](@guide:prompt-engineering-guide).

## Analisi del problema della voce

Anche la richiesta riscritta può produrre una bozza che sembra di un estraneo. Guarda tre sintomi tipici in una bozza e la correzione in una riga per ciascuno:

| Nella bozza | Perché c'è | Correzione da aggiungere al prompt |
| --- | --- | --- |
| «Spero che tu stia bene» | L'apertura più comune nei testi di addestramento | «Non usare mai: spero che tu stia bene, torno sull'argomento, punti esclamativi» |
| Frasi lunghe e uniformi | Manca un campione di voce | Incolla due brevi email scritte da te: «Imita lunghezza delle frasi e cordialità» |
| Scuse pesanti | I modelli tendono a compiacere | «Fattuale, nessuna ammissione di colpa» (e fai controllare le formule legali da una persona qualificata, se conta) |

Poi modifica a mano due o tre parole, così l'email porta le tue impronte. Se la bozza continua a deragliare dopo molte correzioni, ricomincia dai tuoi punti elenco invece di rattoppare.

## Il tono è un parametro, non un azzardo

Una volta fissati i fatti, puoi chiedere diversi toni in pochi secondi e scegliere. Una tabella di partenza utile:

| Situazione | Richiesta di tono | Attenzione a |
| --- | --- | --- |
| Cattive notizie | «Onesto, calmo, orientato alla soluzione» | Nascondere la notizia o scusarsi troppo |
| Pagamento in ritardo | «Cortese ma fermo, prossimo passo chiaro» | Sembrare minaccioso |
| Rifiuto | «Gentile, breve, niente false speranze» | «Forse» vaghi |
| Scrivere ai superiori | «Rispettoso, conciso, prima la richiesta» | Troppo contesto |
| Sollecitare chi tace | «Leggero, senza colpevolizzare, facile da rispondere» | Frasi passivo-aggressive |

Per tutto ciò che ha conseguenze legali, finanziarie o di risorse umane, usa l'IA solo per la forma e fai rivedere il contenuto a una persona qualificata.

## Approfondimento: prompt di verifica, regola del rischio e fughe di dati

Un secondo prompt separato intercetta ciò che il prompt di scrittura ha inventato. Eseguilo in una nuova chat, incollando solo la bozza e l'elenco dei fatti:

```text
FATTI: [i tuoi fatti]
BOZZA: [l'email]
Elenca ogni data, importo, nome, impegno e richiesta presente nella bozza. Segna ciascuno come NEI FATTI o NON NEI FATTI.
Poi elenca tutto ciò che un lettore potrebbe prendere come una promessa. Non riscrivere.
```

Salva anche una nota di stile riutilizzabile e incollala all'inizio di ogni chat: il tuo ruolo, il tuo stile, le espressioni che non usi mai, la tua firma e le regole «usa solo i fatti che ti do; se ne manca uno, chiedimelo». Quanto applicare di tutto questo dipende dal rischio:

| Posta in gioco | Esempio | Approccio |
| --- | --- | --- |
| Bassa | Spostare una riunione | Bozza, scorri, invia |
| Media | Avviso di ritardo | I tuoi punti, parole dell'IA, prompt di verifica, invii tu |
| Alta | Controversia contrattuale, comunicazione HR, legale o regolamentata | Scrivila tu; l'IA può controllare solo il tono; fai rivedere |
| Emotiva | Condoglianze, scuse a un amico | Parole tue |

**Privacy.** Le email contengono informazioni di altre persone. Sostituisci password, dati bancari o di carte, numeri di documenti, informazioni sanitarie e condizioni riservate con segnaposto come [CLIENTE] e [IMPORTO], e incolla solo l'ultimo messaggio di una conversazione, non l'intera catena, perché il vecchio testo citato e i dettagli di altri viaggiano con lei. Controlla le impostazioni sui dati del tuo strumento; OpenAI documenta le sue opzioni nelle [FAQ sui controlli dei dati](https://help.openai.com/en/articles/7730893-data-controls-faq). Segui la politica sull'IA del tuo datore di lavoro e leggi la nostra guida a [usare l'IA in sicurezza](@guide:safety).

**Aiuti integrati.** Gmail ha [Help me write](https://support.google.com/mail/answer/13955415) e Outlook ha [Copilot](https://support.microsoft.com/en-us/copilot-outlook). La pagina di assistenza di Google dice che Help me write richiede un piano Google Workspace o Google AI idoneo e che gli account personali sono limitati ad alcune regioni (controllato il 2026-12-02), quindi leggi la pagina del tuo fornitore per vedere cosa vale per te.

**Altre insidie.** Gli errori di «rispondi a tutti» e di destinatario sbagliato non si risolvono con parole migliori, quindi controlla A e Cc per ultimi. In una seconda lingua, chiedi una retrotraduzione nella tua per verificare il senso. I fatti che il modello non può conoscere, come il tuo contratto o lo stato del progetto, sono il punto in cui inventa; vedi [allucinazioni dell'IA](@guide:hallucination).

**Quando NON si applica.** Le risposte di routine brevissime («Grazie, ricevuto») non richiedono un sistema. I team con regole di comunicazione rigide, come nella finanza o nella sanità regolamentate, dovrebbero usare solo modelli e strumenti approvati.

## Porta con te il modello

Il nostro [modello di prompt](@res:prompts) gratuito include strutture pronte che puoi adattare a email, riassunti e risposte. Se stai mettendo insieme un kit per cercare lavoro, abbinalo alla nostra guida al [curriculum con l'IA](@guide:ai-resume-builder) e sfoglia i migliori strumenti IA gratuiti per scegliere un assistente.

## Punti chiave

- Un'email IA debole è di solito una richiesta debole: ogni frase vaga costringe il modello a indovinare.
- Usa cinque parti: chi, obiettivo, fatti, tono e lunghezza, e regole come «usa solo questi fatti».
- Correggi la voce generica con un campione della tua scrittura e un elenco di frasi vietate.
- Esegui un prompt di verifica separato sulla bozza, poi leggi, controlla A e Cc e invia tu.
- Commisura l'impegno alla posta in gioco e non incollare mai dettagli privati che non condivideresti.

## Domande frequenti

### Posso usare l'IA per scrivere email al lavoro?

Spesso sì, ma controlla prima la politica sull'IA del tuo datore di lavoro, soprattutto se l'email contiene dati di clienti o dell'azienda. Usa strumenti approvati e tieni fuori dal prompt i dettagli riservati.

### Come faccio a rendere meno robotiche le email dell'IA?

Incolla un breve campione della tua vera scrittura, specifica il tono e il rapporto e vieta le frasi che non ti piacciono. Poi modifica a mano qualche parola. Funziona bene anche chiedere due o tre varianti e combinare le parti migliori.

### È sicuro incollare in ChatGPT l'email di un cliente?

Dipende dai dati e dalle impostazioni dello strumento. Togli nomi, numeri e informazioni riservate, o sostituiscili con segnaposto, e verifica le opzioni di controllo dei dati del fornitore. Per materiale regolamentato o riservato, usa solo strumenti approvati dalla tua organizzazione.

### Qual è la migliore IA per scrivere email?

Non ce n'è una sola migliore. Gli assistenti generici come ChatGPT, Claude e Gemini scrivono bene le bozze, e le app di posta offrono aiuti integrati. Funzioni, limiti e prezzi cambiano spesso, quindi prova un'email vera su uno o due e confronta tono e accuratezza.

### Devo dire che un'email è stata scritta con l'IA?

Non esiste una regola universale. Molte persone usano l'IA come revisore e considerano l'email propria, purché il contenuto sia accurato e se ne assumano la responsabilità. Segui le regole del tuo posto di lavoro o della tua scuola e sii trasparente se te lo chiedono.
