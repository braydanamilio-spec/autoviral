---
id: prompts
title: Modello di prompt e analisi di un caso: da prompt debole a prompt forte
description: Smonta un prompt debole, ricostruiscilo con un modello di sei righe e sette abitudini, e impara a diagnosticare le risposte deboli dell'IA con una tabella sintomo-rimedio.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: prompt | modello di prompt | prompt engineering | scrittura con l'IA | risoluzione dei problemi
value: Un vero prima e dopo di un prompt, che mostra quale modifica risolve quale sintomo, più un modello riutilizzabile di sei righe.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: Confronto affiancato tra un prompt debole di una riga e un prompt migliorato, con le quattro modifiche che contano di più.
---

La maggior parte delle risposte deboli dell'IA nasce da un prompt povero, non da un modello debole. «Scrivi un post sulla nostra nuova app» sono sette parole, e il modello deve indovinare il pubblico, la lunghezza, il tono e le funzioni. Questa pagina smonta quel prompt, lo ricostruisce in quattro mosse e mostra che cosa risolve ciascuna.

![Un prompt di una riga, ricostruito in quattro mosse|Prima e dopo. Il prompt a destra fornisce fatti, pubblico, formato e una via d'uscita per le informazioni mancanti.](/img/resources/prompt-template-cheat-sheet.svg)

## L'analisi

### Prima

```
Write a post about our new app.
```

Che cosa deve indovinare il modello: chi lo legge, che cosa fa l'app, quanto è lungo il post, quale tono usare, quali affermazioni sono ammesse. Un modello che deve indovinare produrrà spesso un post lungo e generico, con funzioni che non hai mai creato. È un problema del prompt, e lo risolvi senza cambiare strumento.

### Dopo

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

È un esempio nostro, scritto per questa pagina. Il prompt ha circa 100 parole, quindi costa qualche centinaio di token in più rispetto alla versione di una riga. Vedi la nostra [guida ai token](@res:tokens) per sapere come contarli.

### Che cosa è cambiato e perché

| Modifica | Dove si vede | Perché aiuta |
| --- | --- | --- |
| Fatti forniti | il blocco «Facts» | Il modello non può conoscere il tuo prodotto. Senza fatti, ne inventa. |
| Pubblico indicato | «small shops, not technical» | La scelta delle parole, la lunghezza e il dettaglio seguono il lettore. |
| Formato e limite | «90 words, three bullets» | Ottieni qualcosa che puoi controllare in pochi secondi. |
| Una via d'uscita per i fatti mancanti | «write UNKNOWN» | Il modello ha un'alternativa sicura all'invenzione. |

La riga del ruolo è la modifica più piccola dell'elenco. Aiuta un po' il tono. I fatti e la via d'uscita fanno il lavoro pesante.

## Il modello, una riga alla volta

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Role (ruolo).** Che cos'è: una breve descrizione di chi deve impersonare il modello. Perché: fissa il vocabolario e il livello. Come verificare: leggi le prime due frasi della risposta; suonano come quella persona?
- **Goal (obiettivo).** Che cos'è: lo scopo del risultato. Perché: «annunciare» e «convincere» portano a bozze diverse. Come verificare: sai dire in una frase a che cosa serve l'output?
- **Context (contesto).** Che cos'è: i fatti e il materiale che il modello non può conoscere. Perché: sostituisce le congetture con i tuoi dati. Come verificare: evidenzia ogni affermazione della risposta e ritrovala nel tuo contesto.
- **Task (compito).** Che cos'è: l'unica cosa da fare. Perché: compiti misti danno risultati misti. Come verificare: la risposta svolge esattamente un solo lavoro?
- **Format (formato).** Che cos'è: struttura, lunghezza, tono. Perché: rende l'output verificabile e riutilizzabile. Come verificare: conta parole ed elenchi puntati.
- **Quality bar (soglia di qualità).** Che cos'è: regole, più il permesso di dire «sconosciuto». Perché: riduce i fatti inventati. Come verificare: prova togliendo di proposito un fatto e controlla che la risposta dica UNKNOWN.

## Le sette abitudini

1. **Indica l'obiettivo e il pubblico.** Senza di essi, il modello scrive per nessuno in particolare.
2. **Aggiungi il contesto che il modello non può conoscere.** Nomi, numeri, politiche, la fonte incollata.
3. **Descrivi il formato esatto dell'output e la lunghezza.** «Tabella con tre colonne», «150 parole».
4. **Includi uno o due esempi quando lo stile conta.** Una frase di esempio insegna il tono più in fretta degli aggettivi.
5. **Dividi il compito grande in passi.** Prima la scaletta, poi la bozza, poi la revisione. Controlla ogni passo prima del successivo.
6. **Definisci che aspetto ha un buon risultato.** Includi «di' se non sei sicuro».
7. **Itera con un feedback specifico.** «Accorcia il secondo punto elenco ed elimina la parola "rivoluzionario"» è meglio di «riprova». La nostra [guida al prompt engineering](@guide:prompt-engineering-guide) va più a fondo.

## Diagnosi di una risposta debole

| Sintomo | Rimedio |
| --- | --- |
| Troppo generica | Aggiungi il pubblico e uno scenario concreto |
| Formato sbagliato | Specifica struttura e lunghezza |
| Troppo lunga | Fissa un numero di parole o di elementi |
| Fatti inventati | Fornisci il testo della fonte; consenti «sconosciuto» |
| Ignora una regola | Mettila alla fine, breve ed esplicita |
| Incoerente | Aggiungi un esempio e una checklist |

## Errori comuni

- Incollare un documento lungo e fare una domanda vaga su di esso.
- Dare cinque obiettivi in un solo prompt.
- Descrivere lo stile solo con aggettivi («professionale ma divertente») e senza un esempio.
- Chiedere fatti che il modello non può conoscere e poi fidarsi della risposta.
- Ripetere sempre lo stesso prompt invece di modificarlo.
- Considerare una risposta riuscita per caso come una prova. Esegui un prompt alcune volte prima di farci affidamento.

## Approfondimento

**L'ordine conta.** Mettere prima un testo di partenza lungo e dopo la domanda spesso funziona meglio del contrario. La [panoramica sul prompt engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) di Anthropic è il riferimento principale per schemi come istruzioni chiare, esempi e tag strutturati.

**Le istruzioni riutilizzabili vanno in un prompt di sistema.** Se incolli ogni volta lo stesso ruolo e le stesse regole, spostali in un prompt di sistema. Vedi i prompt di sistema spiegati. Anche il testo stabile può finire in cache; vedi il [prompt caching](@guide:caching).

**Testa i prompt come il codice.** Conserva cinque input reali e l'output che ti aspetti. Rieseguili dopo ogni modifica al prompt. Una modifica che risolve un caso può romperne un altro, e lo vedi solo con un insieme fisso di test.

**Quando questo non vale:** le domande fattuali brevi non richiedono un modello. Per un rapido «che cosa significa questo errore?» basta una frase semplice. Anche specificare troppo può irrigidire l'output, quindi elimina le righe che non servono.

## Domande frequenti

### Mi serve una riga di ruolo ogni volta?

No. Spesso aiuta il tono, ma fatti, formato e via d'uscita per le informazioni mancanti di solito contano di più.

### Quanto deve essere lungo un prompt?

Quanto serve per contenere i fatti e i vincoli, e non di più. L'esempio qui sopra è di circa 100 parole.

### Perché il modello aggiunge comunque fatti che non ho fornito?

I modelli riempiono i vuoti per impostazione predefinita. Scrivi «use only the facts above» e consenti UNKNOWN. Poi verifica tu stesso le affermazioni importanti. La nostra [guida alle allucinazioni](@guide:hallucination) spiega perché succede.

### Posso usare lo stesso modello in qualsiasi strumento di IA?

Sì, è testo semplice. Strumenti diversi trattano input lunghi e istruzioni in modo un po' diverso, quindi prova con un esempio reale.

### È sicuro incollare dati aziendali in un prompt?

Non sempre. Controlla come il tuo strumento usa le tue conversazioni prima di incollare qualcosa di privato. La nostra [guida alla sicurezza](@guide:safety) copre le basi.

**Fonti (controllate il 2026-12-02)**

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## Correlati

- [Scrivere prompt migliori](@guide:prompts)
- [Guida al prompt engineering](@guide:prompt-engineering-guide)
- I prompt di sistema spiegati
- [Miti sui token e come contarli](@res:tokens)
- [Le allucinazioni dell'IA spiegate](@guide:hallucination)

## Checklist da stampare {#print}

### Modello da compilare

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Sette abitudini

- [ ] Ho indicato l'obiettivo e il pubblico.
- [ ] Ho aggiunto il contesto che il modello non può conoscere.
- [ ] Ho descritto il formato esatto dell'output e la lunghezza.
- [ ] Ho incluso uno o due esempi quando lo stile conta.
- [ ] Ho diviso il compito grande in passi.
- [ ] Ho definito che aspetto ha un buon risultato, compreso «di' se non sei sicuro».
- [ ] Itererò con un feedback specifico, non solo «riprova».

### Diagnosi di una risposta debole

- [ ] Troppo generica: ho aggiunto il pubblico e uno scenario concreto.
- [ ] Formato sbagliato: ho specificato struttura e lunghezza.
- [ ] Troppo lunga: ho fissato un numero di parole o di elementi.
- [ ] Fatti inventati: ho fornito il testo della fonte e consentito «sconosciuto».
- [ ] Ignora una regola: l'ho messa alla fine, breve ed esplicita.
- [ ] Incoerente: ho aggiunto un esempio e una checklist.

### Prima di inviare

- [ ] Nessuna password, nessun dato privato di clienti, nessun file riservato.
- [ ] So come questo strumento usa le mie conversazioni.
- [ ] Verificherò io stesso i fatti importanti.
