---
id: hallucination
title: Checklist per verificare le risposte dell'IA: come controllare i fatti
description: Come verificare una risposta dell'IA in 20 minuti: un caso svolto con sei affermazioni, gli otto tipi di affermazione da controllare sempre e una checklist stampabile.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: allucinazioni dell'IA | verifica dei fatti | verificare le risposte dell'IA | citazioni | prompt per risposte accurate
value: Un caso svolto che mostra come sei affermazioni di una sola risposta dell'IA sono state verificate, corrette o tolte, più i tipi di affermazione che meritano un controllo ogni volta.
image: /img/resources/ai-fact-check-checklist.svg
image_alt: Tabella di sei affermazioni tratte da una risposta dell'IA, ciascuna con il controllo fatto e il risultato: due tenute, due corrette, due eliminate.
---

In una risposta dell'IA con sei fatti, spesso due sono sbagliati o introvabili. Non è una promessa valida per un modello in particolare. È un buon motivo per controllare prima di pubblicare. Qui sotto trovi un caso svolto, poi la checklist che ne deriva.

![Sei affermazioni di una risposta dell'IA e cosa ha trovato il controllo|Scenario illustrativo: numeri inventati, metodo reale.](/img/resources/ai-fact-check-checklist.svg)

## Il caso: una presentazione con sei «fatti»

**Lo dichiariamo in modo esplicito: questo è uno scenario illustrativo, non un fatto reale. L'azienda, i nomi e i numeri sono inventati per mostrare il metodo.**

Mai gestisce un piccolo negozio di e-bike. Venerdì ha un appuntamento in banca. Mercoledì sera chiede a un assistente IA: «Dammi una breve panoramica del mercato delle e-bike, con statistiche, una fonte accademica e una citazione di un esperto».

La risposta arriva in pochi secondi. Sembra curata. Contiene sei affermazioni verificabili:

1. Il mercato delle e-bike è cresciuto del 38% nel 2023.
2. Uno studio del 2022 di «Chen e Ruiz» mostra che le e-bike riducono gli spostamenti in auto dei pendolari.
3. Una citazione dell'amministratore delegato di un marchio noto: «Chi pedala vuole l'autonomia prima di tutto».
4. Un link a un rapporto di settore.
5. Il marchio leader è stato fondato nel 2015.
6. Una batteria tipica dura 80 km.

Mai non si fida del tono. Fa quello che dice la checklist: evidenzia ogni affermazione verificabile, poi apre ogni fonte.

### Che cosa ha trovato (circa 20 minuti)

| # | Affermazione | Che cosa ha fatto | Risultato |
| --- | --- | --- | --- |
| 1 | Crescita del 38% | Ha cercato il rapporto di mercato originale | Il rapporto dice 12%. **Corretta.** |
| 2 | Chen e Ruiz, 2022 | Ha cercato titolo e autori in una banca dati di articoli scientifici | Quello studio non esiste. **Eliminata.** |
| 3 | Citazione dell'amministratore delegato | Ha cercato la trascrizione dell'intervista | Non c'è. **Eliminata.** |
| 4 | Link al rapporto di settore | L'ha aperto e ha letto la pagina corrispondente | Funziona e dice ciò che dice la risposta. **Tenuta.** |
| 5 | Fondato nel 2015 | Ha controllato il sito ufficiale del marchio | Corretto. **Tenuta.** |
| 6 | Batteria da 80 km | Ha letto la scheda tecnica del produttore | 60 km per quel modello. **Corretta.** |

Due tenute, due corrette, due eliminate. Nota lo schema. La risposta era giusta dove era *generica* (un anno di fondazione, un link facile da trovare). Era sbagliata dove era *precisa e difficile da verificare*: una percentuale, uno studio, una citazione.

Mai ha inviato una presentazione più pulita, con tre fatti solidi e una nota su dove ciascuno era stato preso. In banca le hanno chiesto del 12%. Lei aveva il rapporto aperto davanti.

## Perché succede di continuo

Un modello linguistico scrive le parole successive più probabili. Non cerca i fatti, a meno che tu non gli dia uno strumento di ricerca o un tuo testo. Quando non sa, una supposizione scorrevole è facile da produrre quanto un'affermazione vera. Per questo una risposta sbagliata suona esattamente come una giusta. Ecco perché diciamo: scorrevole non significa vero.

## Passo 1: prima di chiedere

Queste quattro abitudini eliminano molti errori prima che nascano.

- **Incolla il testo di partenza** quando la risposta deve venire da un documento. Il modello riassume allora il tuo testo invece della sua memoria. Verifica: chiedi «Quale frase lo sostiene?» e trovala.
- **Scrivi «Se non sei sicuro, dillo».** Dà al modello una via d'uscita sicura. Verifica: prova con una domanda che sai senza risposta; una buona risposta lo ammette.
- **Chiedigli di non inventare fonti, link o citazioni.** Non fermerà tutto, ma il numero di elementi falsi cala. Verifica: controlla che ogni link si apra.
- **Tieni il compito circoscritto.** «Riassumi questa pagina in cinque punti» è più sicuro di «dimmi tutto sulle e-bike». Verifica: conta quante affermazioni devi ora controllare; meno sono, meglio è.

## Passo 2: gli otto tipi di affermazione da controllare sempre

| Tipo di affermazione | Perché sbaglia | Come verificare |
| --- | --- | --- |
| Nomi, titoli, ruoli professionali | Le persone cambiano ruolo; i nomi si confondono | Sito ufficiale o elenco affidabile |
| Numeri e statistiche | Cifre plausibili sono facili da produrre | Rapporto o dataset originale |
| Date ed eventi recenti | I dati di addestramento hanno una data limite | Notizie affidabili o comunicato ufficiale |
| Citazioni e articoli scientifici | I titoli possono essere cuciti con parole vere | Cerca titolo e autore in una biblioteca o in una banca dati |
| Link | Gli indirizzi possono sembrare giusti e non portare da nessuna parte | Aprili e leggi la parte rilevante |
| Frasi citate | Il modello parafrasa, poi aggiunge le virgolette | Trova il testo originale |
| Codice, comandi, impostazioni | Le opzioni cambiano con la versione | Documentazione ufficiale e una prova di esecuzione |
| Questioni legali, mediche, finanziarie | Le regole dipendono dal luogo e dalla persona | Professionista qualificato o fonte ufficiale |

## Passo 3: dopo la risposta

Segui questo ordine. È lo stesso che ha usato Mai.

1. **Evidenzia ogni affermazione che si può verificare.** Se non sai dire che cosa la dimostrerebbe falsa, è un'opinione, non un fatto.
2. **Apri ogni fonte e conferma che dice ciò che la risposta sostiene.** Una fonte vera può comunque essere citata male.
3. **Confronta i punti importanti con una seconda fonte indipendente.** Due pagine che si copiano a vicenda sono una sola fonte.
4. **Per le risposte basate su un documento, chiedi «Quale parte del mio testo lo sostiene?»** Poi trova tu stesso quella parte.
5. **Riformula la domanda in un altro modo e confronta.** Se le risposte divergono, considera entrambe non verificate.
6. **Elimina o attenua tutto ciò che non hai potuto verificare.** «Secondo alcuni rapporti» è onesto solo se un rapporto esiste.
7. **Annota le fonti che hai usato.** La settimana prossima non te le ricorderai.
8. **Chiedi a una persona qualificata di rivedere i contenuti ad alto rischio.** Salute, diritto, denaro e sicurezza rientrano qui.

## Errori comuni

- **Controllare solo l'affermazione che sembra strana.** Le allucinazioni spesso sembrano ordinarie.
- **Chiedere allo stesso modello «sei sicuro?»** Può confermare o cambiare idea senza nessuna prova nuova. Usa una fonte esterna.
- **Fidarsi di una fonte perché esiste.** Leggi la pagina: molte affermazioni sbagliate citano documenti reali.
- **Saltare il controllo perché lo strumento ha la ricerca sul web.** La ricerca aiuta, ma il riassunto di ciò che ha trovato può essere comunque sbagliato.

## Approfondimento

I ricercatori descrivono due grandi tipi di allucinazione: un output che contraddice la fonte fornita e un output che nessuna fonte può sostenere. Il rimedio da provare per primo è diverso. Per il primo tipo, restringi il contesto e le istruzioni. Per il secondo, aggiungi il recupero di documenti o una verifica. Una rassegna del settore offre la tassonomia, e OpenAI ha pubblicato un'analisi secondo cui addestramento e valutazione premiano l'indovinare più dell'ammettere l'incertezza, il che aiuta a capire perché i modelli tirano a indovinare con sicurezza.

La retrieval-augmented generation (RAG, generazione potenziata dal recupero di documenti; vedi [RAG per principianti](@guide:rag)) riduce le risposte non supportate ma non le elimina: il modello può ignorare, fraintendere o fidarsi troppo del testo recuperato. Nella tua pipeline, registra ogni affermazione con la sua fonte e dopo ogni modifica prova un insieme fisso di domande.

**Quando questo non vale:** per brainstorming, nomi o prime bozze, un controllo completo fa perdere tempo. Adatta l'impegno alla posta in gioco. Una battuta sbagliata costa poco; una dose sbagliata no.

## Domande frequenti

### Posso far smettere un'IA di avere allucinazioni?

No. Puoi ridurle con un testo di partenza, compiti circoscritti e il permesso di dire «non lo so», ma non puoi eliminarle. Metti in conto di verificare tutto ciò che conta.

### Le citazioni di un'IA con ricerca sul web contano come verificate?

No. Apri il link e leggi il passaggio corrispondente. La citazione mostra dove ha cercato lo strumento, non che il riassunto sia giusto.

### Quanto deve durare il controllo?

Dipende dalla posta in gioco. Nel caso qui sopra, sei affermazioni hanno richiesto circa 20 minuti. Una bozza informale può richiedere due minuti di lettura veloce.

**Fonti (controllate il 2026-12-02)**

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (documentazione di Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Correlati

- [Le allucinazioni dell'IA spiegate](@guide:hallucination)
- [Usare l'IA in sicurezza](@guide:safety)
- [RAG per principianti](@guide:rag)
- [Checklist per l'uso sicuro dell'IA](@res:safety)
- [Scrivere prompt migliori](@guide:prompts)

## Checklist da stampare {#print}

### Prima di chiedere

- [ ] Ho incollato il testo di partenza quando la risposta deve venire da un documento.
- [ ] Ho detto al modello: «Se non sei sicuro, dillo».
- [ ] Gli ho chiesto di non inventare fonti, link o citazioni.
- [ ] Ho tenuto il compito circoscritto e specifico.

### Affermazioni ad alto rischio: da controllare sempre

| Tipo di affermazione | Come verificare |
| --- | --- |
| Nomi, titoli, ruoli professionali | Sito ufficiale o elenco affidabile |
| Numeri e statistiche | Rapporto o dataset originale |
| Date ed eventi recenti | Notizie affidabili o comunicato ufficiale |
| Citazioni e articoli scientifici | Cerca titolo e autore in una biblioteca o in una banca dati |
| Link | Aprili e leggi la parte rilevante |
| Frasi citate | Trova il testo originale |
| Codice, comandi, impostazioni | Documentazione ufficiale e una prova di esecuzione |
| Questioni legali, mediche, finanziarie | Professionista qualificato o fonte ufficiale |

### Dopo la risposta

- [ ] Ho evidenziato ogni affermazione che si può verificare.
- [ ] Ho aperto ogni fonte e confermato che dice ciò che la risposta sostiene.
- [ ] Ho confrontato i punti importanti con una seconda fonte indipendente.
- [ ] Per le risposte basate su un documento ho chiesto «Quale parte del mio testo lo sostiene?».
- [ ] Ho riformulato la domanda in un altro modo e confrontato le risposte.
- [ ] Ho eliminato o attenuato tutto ciò che non ho potuto verificare.
- [ ] Ho annotato le fonti che ho usato.
- [ ] Ho chiesto a una persona qualificata di rivedere i contenuti ad alto rischio.

### Segnali d'allarme

- Dettagli molto precisi su un argomento poco noto
- Fonti che non riesci a trovare
- Risposte che cambiano quando ripeti la domanda
- Tono sicuro senza una base dichiarata

### Promemoria

L'output dell'IA è una bozza. Scorrevole non significa vero.
