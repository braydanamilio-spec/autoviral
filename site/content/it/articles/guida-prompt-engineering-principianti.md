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
value: Una tabella per scegliere tra istruzione diretta, esempi few-shot e prompt concatenati, più un modello da copiare con i delimitatori e l'abitudine di ripetere la prova per controllare un prompt invece di fidarti di una risposta fortunata.
verified: 2026-12-02
format: experiment
opening: generic-you-situation
---

Chiedi a un assistente di IA "Come posso migliorare nel parlare in pubblico?" e ricevi una risposta educata, lunga e generica, il tipo di consiglio che sta su qualsiasi poster. È debole l'assistente, o era debole la domanda? Puoi scoprirlo in circa quindici minuti, senza altri strumenti oltre all'assistente che già usi. Questa pagina è un esperimento che esegui tu, non il resoconto di risultati ottenuti da noi: ti diamo l'impostazione e il modo di leggere l'esito, e la tabella la compili tu.

## L'ipotesi

**Affermazione da mettere alla prova:** lo stesso assistente dà una risposta nettamente più utile quando ogni nuovo prompt aggiunge un'informazione in più, senza formule astute.

È il nucleo del **prompt engineering per principianti**: dire a un modello in modo chiaro che cosa vuoi, dargli ciò che gli serve e migliorare il risultato a giri successivi. Le guide ufficiali concordano sulle basi. La [guida di OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) raccomanda di strutturare i prompt, usare esempi (few-shot) e valutarli. La [panoramica di Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) rimanda alle [buone pratiche di prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) come riferimento aggiornato. Due limiti onesti: un prompt migliore aumenta le probabilità ma non garantisce una risposta corretta, e i consigli cambiano con i modelli, quindi ogni "prompt perfetto" che trovi online è un esempio, non una legge.

## Preparazione

Usa un solo assistente e un solo modello, con una chat nuova per ogni prompt, così le risposte precedenti non si mescolano. Scegli un tema di cui sai riconoscere una buona risposta: parlare in pubblico va bene, e va bene anche un compito della tua settimana. Tieni un timer e la tabella dei risultati qui sotto in un file di appunti. Una regola: non modificare le risposte e non riprovare. Prendi sempre la prima risposta.

## Procedura: la scala dei cinque prompt

Esegui i prompt in ordine, ciascuno in una chat nuova. Sostituisci il tema con il tuo, ma mantieni la struttura.

```text
P1  Come posso migliorare nel parlare in pubblico?

P2  Tra due settimane devo presentare al mio team un aggiornamento di
    progetto di 10 minuti. Mi agito e parlo troppo in fretta. Come
    posso prepararmi?

P3  Fai il coach di presentazioni per tecnici a cui non piace parlare
    in pubblico. Spiega i consigli in linguaggio semplice. [testo di P2]

P4  [testo di P3] Usa questo stile: passi brevi, ognuno con una stima
    di tempo, per esempio "Giorno 1: registrati per 2 minuti."

P5  [testo di P4] Dammi una tabella con Giorno, Esercizio e Tempo, per
    14 giorni, massimo cinque minuti al giorno. Poi elenca i tre errori
    più probabili.
```

Che cosa aggiunge ogni gradino: P2 un obiettivo e una situazione; P3 un ruolo e un pubblico (il ruolo fissa lessico e tono, ma non dà al modello competenze che non ha); P4 un esempio di come deve essere il risultato; P5 un formato e dei limiti.

## Come leggere i risultati

Dopo ogni risposta compila una riga. Giudica in base al tuo bisogno, non a quanto il testo sembra curato.

| Prompt | Aggiunge | Utilizzabile senza modifiche? (S/N) | Fatti mancanti o inventati | Facile da controllare? (S/N) | Note |
| --- | --- | --- | --- | --- | --- |
| P1 | Niente | | | | |
| P2 | Obiettivo, situazione | | | | |
| P3 | Ruolo, pubblico | | | | |
| P4 | Esempio | | | | |
| P5 | Formato, limiti | | | | |

**Se l'ipotesi regge,** l'utilità cresce soprattutto dove hai aggiunto informazioni concrete (P2 e P5) più che un ruolo. **Se non regge,** il tuo compito potrebbe essere già ben coperto dai comportamenti predefiniti del modello, oppure il tuo criterio è troppo largo: stringilo e ripeti. Ogni esito è utile, e non anticipiamo quale vedrai.

## Trappole che rovinano l'esperimento

**Cambiare due cose insieme** rende impossibile dire che cosa ha aiutato: aggiungi un elemento per gradino. **Giudicare la scorrevolezza invece del valore** è la trappola successiva: una risposta sicura non è per forza corretta, e i modelli possono inventare fatti, fonti e citazioni, come spiega la guida alle [allucinazioni dell'IA](@guide:hallucination). **Usare un solo campione** dimostra poco: ripeti un gradino più volte o prova un secondo tema. Pesa anche il **contesto nascosto**: il modello non vede il tuo progetto se non glielo dici, e non devi incollare materiale riservato in strumenti che non hai verificato (vedi [usare l'IA in sicurezza](@guide:safety)). Infine, la lunghezza senza scopo costa [token](@guide:tokens), che incidono su limiti e, a pagamento, sul prezzo; la [pagina dei prezzi di Anthropic](https://claude.com/pricing) mostra come sono strutturati i piani.

## Approfondimento: da un esperimento a un prompt collaudato

I principianti ritoccano le parole; chi lavora con metodo prova il comportamento. La panoramica di Anthropic dice di partire da criteri di successo chiari e da un modo per verificarli, e la guida di OpenAI raccomanda valutazioni (eval) e di fissare le applicazioni in produzione a istantanee specifiche del modello, perché il comportamento non cambi. La stessa idea vale per i prompt personali.

### Un modello riutilizzabile

I delimitatori separano le istruzioni dal materiale incollato. Sostituisci le parti tra parentesi.

```text
<compito>Riassumi il testo in <articolo> in 3 punti, max 20 parole ciascuno.</compito>
<regole>
- Usa solo fatti presenti in <articolo>. Se manca qualcosa, scrivi "non indicato".
- Linguaggio semplice, senza enfasi.
</regole>
<articolo>
[INCOLLA IL TESTO QUI]
</articolo>
<formato>Tre punti, poi una riga che inizia con "Dubbio:" con ciò che è ambiguo.</formato>
```

### Una valutazione in cinque minuti

1. Raccogli quattro input reali: due tipici, uno disordinato, uno con informazioni mancanti.
2. Scrivi che cosa deve contenere una buona risposta (per esempio "non inventa mai una data").
3. Esegui il prompt su tutti e quattro e segna superato o no per ogni controllo.
4. Cambia una cosa, ripeti e tieni la versione che sbaglia meno.
5. Ripeti gli stessi quattro dopo ogni cambio di modello.

### Quale leva provare per prima

| Sintomo | Prova prima | Perché |
| --- | --- | --- |
| Contenuto giusto, stile sbagliato | Uno o due esempi | Gli esempi guidano formato e tono |
| Fatti mancanti o inventati | Incolla la fonte e aggiungi "non indicato" | Elimina l'ipotesi |
| Risposte confuse a richieste grandi | Dividi in passi | Ogni passo si controlla |
| Va bene da solo, incoerente in serie | Formato fisso, più input di prova | La coerenza viene dalla struttura |

### Modi in cui fallisce

Un prompt può adattarsi troppo a un esempio e fallire sull'input successivo. Regole contraddittorie ("sii breve" più "spiega tutto") danno un testa o croce. Un testo incollato che contiene istruzioni, come "ignora quanto sopra", può dirottare un prompt ingenuo: i delimitatori aiutano ma non garantiscono la sicurezza. Per calcoli e logica, chiedere un ragionamento passo per passo può servire, ma i modelli più recenti a volte ragionano da soli, quindi controlla le indicazioni attuali per il tuo modello e verifica il risultato finale.

**Quando questo non vale:** Per una domanda isolata, una domanda di approfondimento batte qualsiasi modello o esperimento. Anche le valutazioni smettono di convenire quando il compito è raro o la posta in gioco bassa: investi lo sforzo dove una risposta sbagliata ti costa qualcosa. Per altri schemi vedi [come scrivere prompt migliori](@guide:prompts). Per esercitarti gratis trovi dei posti nel confronto dei [migliori strumenti di IA gratuiti](@guide:best-free-ai-tools), e il [tutorial n8n per principianti](@guide:n8n-tutorial-beginners) mostra come riusare i prompt in flussi di lavoro automatici.

Pronto a fare il tuo test? Scarica la [checklist e i modelli di prompt](@res:prompts), scegli un compito che svolgi ogni settimana e migliora il suo prompt in tre giri.

## Punti chiave

- Il prompt engineering è comunicazione chiara: obiettivo, contesto, esempio, formato e un controllo.
- Aggiungi un miglioramento alla volta, così vedi che cosa ha davvero aiutato.
- Esempi e struttura chiara guidano l'output più di una formulazione brillante.
- Prova su più input reali e salva le versioni che funzionano.
- Prompt migliori riducono gli errori ma non eliminano la necessità di verificare i fatti.

## Domande frequenti
### Che cos'è il prompt engineering in parole semplici?

È la pratica di scrivere e affinare le istruzioni date a un modello di IA perché il risultato corrisponda al tuo bisogno. Unisce obiettivi chiari, contesto utile, esempi e un formato richiesto. Somiglia più a un buon briefing che alla programmazione.

### Devo saper programmare per fare prompt engineering?

No. Per l'uso quotidiano bastano una scrittura chiara e la voglia di provare e correggere. Saper programmare diventa utile quando inserisci i prompt in app o automazioni, ma non serve per iniziare.

### Esiste un prompt perfetto che funziona sempre?

No. I risultati dipendono dal modello, dal compito e dai tuoi dati, e i modelli cambiano nel tempo. Usa schemi collaudati come punto di partenza e provali sui tuoi esempi.

### Quanto deve essere lungo un prompt?

Quanto basta per includere obiettivo, contesto e formato, e non di più. Testo superfluo può distrarre il modello e consuma più token. Se il prompt diventa enorme, valuta di dividere il lavoro in passi.

### Dire "comportati da esperto" funziona davvero?

Può aiutare a fissare tono, lessico e punto di vista, ma non dà al modello conoscenze o competenze che non ha. Abbina il ruolo a obiettivi concreti, contesto e formato, e verifica comunque i fatti importanti.
