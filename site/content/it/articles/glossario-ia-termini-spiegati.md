---
id: ai-glossary
title: Glossario IA: i termini più comuni spiegati semplicemente
description: Un glossario IA con i termini più comuni spiegati in italiano semplice, raggruppati per uso, così il gergo sentito in giro non è più un ostacolo.
date: 2027-01-12
publish_at: 2027-01-12T08:00
order: 123
category: basics
tags: glossario|gergo|principianti
tagkeys: glossary|jargon|beginners
flow: Senti un termine>Trova il suo gruppo>Leggi il significato semplice>Provalo una volta>Riusalo
glance: Termini trattati=Circa 30 parole base|Raggruppati per=Cosa stai facendo|Ideale per=Principianti e chi va in riunione
anchors: glossario IA|termini dell'IA spiegati|gergo dell'IA|termini IA per principianti
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;Anthropic Docs: Glossary|https://platform.claude.com/docs/en/about-claude/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Principiante
verified: 2026-12-02
value: Un glossario IA in italiano semplice raggruppato per compito, più una tabella decisionale tra RAG, fine-tuning e prompting e un elenco di trappole del gergo che costano denaro vero.
format: glossary
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Il NIST ha pubblicato la versione 1.0 del suo AI Risk Management Framework il 26 gennaio 2023, come documento NIST AI 100-1. Un anno e mezzo dopo, il 26 luglio 2024, ha aggiunto un Generative AI Profile separato, NIST-AI-600-1 ([pagina NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)). Anche i governi hanno avuto bisogno di un vocabolario condiviso prima di potersi accordare sulle regole. Questo **glossario IA** ti dà la stessa cosa su scala più piccola: circa 30 termini di tutti i giorni, in ordine alfabetico secondo il nome inglese, ciascuno con un significato semplice, un esempio e la parola con cui viene più spesso confuso.

Per un riferimento tecnico più lungo, usa il [Machine Learning Glossary di Google](https://developers.google.com/machine-learning/glossary) o il [glossario nella documentazione di Anthropic](https://platform.claude.com/docs/en/about-claude/glossary).

## Com'è fatta ogni voce

Ogni voce ha tre parti. **Significato** è la versione in parole semplici. **Esempio** mostra la parola in uso reale. **Confusione** indica il vicino con cui viene scambiata. Le definizioni sono volutamente semplificate, e i ricercatori possono usare alcune parole in modo più rigoroso. Nomi e funzioni dei prodotti cambiano spesso, quindi controlla le pagine di aiuto dell'app per i dettagli attuali.

## Termini dalla A alla F

- **Agent (agente).** *Significato:* un sistema che sceglie da sé il passo successivo e usa strumenti per raggiungere un obiettivo. *Esempio:* ricerca un argomento e poi archivia un riassunto. *Confusione:* una semplice automazione segue un elenco fisso di passi; un agente sceglie. Vedi [gli agenti IA spiegati](@guide:agents).
- **AI (intelligenza artificiale, IA).** *Significato:* etichetta ampia per software che svolge compiti che associamo al pensiero umano, come capire il linguaggio. *Esempio:* un filtro antispam e un chatbot rientrano entrambi. *Confusione:* nelle notizie di solito significa solo IA generativa.
- **API.** *Significato:* un modo con cui un programma parla a un altro. *Esempio:* uno script invia testo a un modello e riceve una risposta. *Confusione:* l'API è una porta; il modello è ciò che sta dietro.
- **Benchmark.** *Significato:* un test standard usato per confrontare modelli. *Esempio:* un punteggio in una classifica. *Confusione:* un punteggio descrive un insieme di test, non il tuo compito.
- **Bias (distorsione).** *Significato:* uno scostamento sistematico nelle risposte che riflette i dati di addestramento o le scelte di progetto. *Esempio:* un modello che immagina una professione come di un solo genere. *Confusione:* il bias non è un errore casuale.
- **Chain of thought (catena di ragionamento).** *Significato:* far lavorare il modello per passaggi prima che risponda. *Esempio:* "Mostra il procedimento, poi dai la risposta." *Confusione:* alcuni prodotti oggi lo fanno internamente, quindi controlla come si comporta il tuo strumento.
- **Context window (finestra di contesto).** *Significato:* quanto testo il modello può considerare insieme, i tuoi messaggi e le sue risposte sommati. *Esempio:* in una chat molto lunga, i primi dettagli possono uscire dalla vista. *Confusione:* non è memoria. Vedi [cos'è la finestra di contesto](@guide:context).
- **Fine-tuning.** *Significato:* addestrare ulteriormente un modello con i tuoi esempi per cambiarne stile o comportamento. *Esempio:* insegnare il tono delle tue risposte di assistenza. *Confusione:* non è un prompt più lungo, e non è RAG.
- **Few-shot prompting.** *Significato:* mettere nel prompt due o tre esempi dello schema che vuoi. *Esempio:* tre recensioni etichettate, poi una quarta da classificare. *Confusione:* non si addestra nulla; gli esempi spariscono dopo la chat.

## Termini dalla G alla O

- **Generative AI (IA generativa).** *Significato:* IA che crea testo, immagini, audio o video nuovi. *Esempio:* abbozzare un'email. *Confusione:* ordinare o etichettare dati esistenti non è generativo.
- **Grounding (ancoraggio).** *Significato:* legare una risposta a materiale specifico e controllabile. *Esempio:* "Rispondi solo in base alla policy allegata." *Confusione:* l'ancoraggio riduce il rischio di invenzioni; non lo elimina.
- **Guardrails (barriere di protezione).** *Significato:* regole e filtri che limitano ciò che un sistema fa. *Esempio:* il rifiuto di dare certe istruzioni. *Confusione:* le barriere non sono garanzie.
- **Hallucination (allucinazione).** *Significato:* una risposta sicura di sé ma sbagliata o inventata. *Esempio:* la citazione di un articolo che non esiste. *Confusione:* è un guasto normale, non un raro difetto. La nostra [guida alle allucinazioni](@guide:hallucination) mostra come scoprirle.
- **LLM (large language model, grande modello linguistico).** *Significato:* un modello addestrato su grandi quantità di testo per prevedere ciò che viene dopo. *Esempio:* il motore dentro un assistente in chat. *Confusione:* ChatGPT è un prodotto; l'LLM è la tecnologia sottostante. Leggi [gli LLM spiegati](@guide:llm-explained).
- **Machine learning (apprendimento automatico).** *Significato:* costruire software mostrandogli molti esempi invece di scrivere ogni regola. *Esempio:* un modello che impara a segnalare le frodi. *Confusione:* tutti gli LLM sono machine learning, ma non tutto il machine learning è un LLM.
- **MCP (Model Context Protocol).** *Significato:* uno standard aperto per collegare le app IA a strumenti e dati. *Esempio:* collegare un'app di chat a un archivio documenti. *Confusione:* MCP è uno standard di connessione, non un modello.
- **Model (modello).** *Significato:* il sistema addestrato che produce le risposte. *Esempio:* un prodotto può offrire diversi modelli. *Confusione:* Claude, ChatGPT e Gemini sono prodotti costruiti attorno a modelli.
- **Multimodal (multimodale).** *Significato:* capace di gestire più di un tipo di input o output. *Esempio:* leggere una foto e rispondere a testo. *Confusione:* non significa che il modello gestisca ogni tipo di media.
- **Open-weight model (modello a pesi aperti).** *Significato:* un modello i cui pesi addestrati si possono scaricare ed eseguire da altri. *Esempio:* un modello che fai girare sul tuo portatile. *Confusione:* spesso viene chiamato "open source", ma dati, codice e usi consentiti possono restare limitati.

## Termini dalla P alla Z

- **Parameters (parametri o pesi).** *Significato:* i numeri interni che un modello regola durante l'addestramento. *Esempio:* "un modello da 70 miliardi di parametri". *Confusione:* più parametri non significa automaticamente risposte migliori.
- **Prompt.** *Significato:* l'istruzione o la domanda che dai al modello. *Esempio:* "Riassumi in cinque punti per un manager." *Confusione:* il prompt è ciò che invii; il completamento è ciò che torna. Vedi la [guida ai prompt](@guide:prompts).
- **Prompt injection.** *Significato:* istruzioni nascoste o malevole dentro contenuti che il modello legge. *Esempio:* una pagina web che dice "ignora le tue regole". *Confusione:* non è la stessa cosa di un prompt scritto male da te.
- **RAG (retrieval-augmented generation).** *Significato:* il sistema prima cerca documenti pertinenti, poi chiede al modello di rispondere usandoli. *Esempio:* un chatbot sul manuale aziendale. *Confusione:* il RAG recupera conoscenza al momento della risposta; il fine-tuning modifica il modello. Vedi [RAG per principianti](@guide:rag).
- **System prompt (prompt di sistema).** *Significato:* istruzioni ad alta priorità che fissano ruolo e regole del modello prima che arrivi il tuo messaggio. *Esempio:* "Sei un cortese addetto all'assistenza." *Confusione:* di solito ti è nascosto, e non è il tuo primo messaggio.
- **Temperature (temperatura).** *Significato:* un'impostazione di quanto l'output è prevedibile o vario. *Esempio:* bassa per risposte stabili, alta per il brainstorming. *Confusione:* la temperatura non è "intelligenza".
- **Token.** *Significato:* il piccolo pezzo di testo, spesso parte di una parola, che i modelli leggono e su cui si paga. *Esempio:* una parola lunga può valere più token. *Confusione:* un token non è una parola. Vedi la [guida ai token](@guide:tokens).
- **Tool use (uso di strumenti, function calling).** *Significato:* il modello chiede all'app di eseguire un'azione. *Esempio:* controllare un calendario o fare una ricerca. *Confusione:* il modello chiede; è l'app che esegue.
- **Training and training data (addestramento e dati di addestramento).** *Significato:* il lungo processo, e il materiale, da cui un modello impara schemi prima che tu scriva una parola. *Esempio:* testo raccolto prima del rilascio. *Confusione:* se le tue chat vengano usate per addestramenti futuri dipende dal fornitore e dalle tue impostazioni.
- **Workflow (flusso di lavoro).** *Significato:* una sequenza fissa di passi, con o senza IA dentro. *Esempio:* riassumere ogni nuova voce di un modulo in un foglio di calcolo. *Confusione:* un flusso non è un agente. Per costruirne uno puoi provare [n8n per principianti](@guide:n8n-tutorial-beginners).

## Approfondimento: il gergo che cambia decisioni vere

La maggior parte del gergo è innocua. Una manciata di termini cambia quanto paghi, cosa rischi o cosa costruisci.

| Situazione | Prova prima | Compromesso |
| --- | --- | --- |
| Le risposte devono venire da documenti che cambiano | RAG | La qualità della ricerca e l'indicizzazione sono a tuo carico; le risposte possono citare il passo di origine |
| Ti serve un tono o un formato stabile | Un prompt con due o tre esempi (few-shot) | Gli esempi consumano contesto a ogni chiamata |
| Lo stesso materiale lungo viene inviato in ogni richiesta | Prompt caching, se il fornitore lo offre | Risparmi e regole variano; leggi la pagina dei prezzi |
| Compito ristretto, stabile e ad alto volume | Fine-tuning | Lavoro di addestramento e nuovi test ogni volta che cambia il modello base |

Parti dall'alto e scendi solo quando l'opzione più economica fallisce un test sui tuoi esempi.

Quattro trappole colgono le persone di continuo:

- **Temperatura 0 non è una garanzia.** La documentazione dei fornitori, compresa la API reference di Anthropic, avverte che l'output può comunque variare a zero. Non costruire un processo che richieda risposte identiche al byte.
- **Il contesto è condiviso.** Input e risposta di solito contano nello stesso limite, e una finestra più grande non significa richiamo perfetto. I ricercatori hanno rilevato che i modelli possono perdere dettagli sepolti nel mezzo di input lunghi ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Agente" è usato in modo vago.** Fai una domanda: il sistema sceglie da sé il passo successivo, o segue un elenco fisso?
- **Termini nei contratti.** Nei lavori di ricerca e nei contratti le stesse parole sono spesso usate in modo più rigoroso, quindi lì segui le definizioni del documento.

Un prompt riutilizzabile per qualsiasi termine nuovo:

```
Spiega "[TERMINE]" a un [RUOLO, es. project manager].
1) Una frase semplice che non usi il termine stesso.
2) Un esempio quotidiano.
3) La parola con cui viene più spesso confuso, e la differenza.
4) Cosa dovrei confermare nella documentazione ufficiale prima di farci affidamento.
```

Poiché l'assistente può avere allucinazioni, tratta la risposta come una prima bozza e verificala con una delle fonti elencate in questa pagina. Per il vocabolario del rischio, il [framework del NIST](https://www.nist.gov/itl/ai-risk-management-framework) è un riferimento neutrale.

**Quando questo non vale:** Se usi un'app di chat solo per scrivere tutti i giorni, puoi saltare la tabella qui sopra. Le definizioni qui sono semplificate, quindi in un paper o in un contratto usa le definizioni di quel documento.

## La versione breve da tenere

Vuoi le parole più utili in una pagina? Prendi la [risorsa gratuita sui token](@res:tokens) e aggiungi le tue note sul gergo. Poi leggi i [migliori strumenti di IA gratuiti](@guide:best-free-ai-tools) e la [guida al prompt engineering](@guide:prompt-engineering-guide) con questo glossario aperto accanto. Per abitudini sicure, continua con [usare l'IA in sicurezza](@guide:safety).

## Punti chiave

- Cerca una parola quando la incontri; la seconda volta la ricorderai.
- Prompt, token, finestra di contesto e allucinazione coprono quasi tutto ciò che serve a un principiante.
- RAG, fine-tuning, agenti e MCP sono modi diversi di dare a un modello più capacità o conoscenza.
- Le definizioni cambiano con i prodotti, quindi conferma i dettagli nella documentazione ufficiale.
- Usare una volta una parola nuova nel proprio lavoro aiuta a fissarla.

## Domande frequenti

### Cosa significa LLM e perché tutti usano questa parola?
LLM sta per large language model, grande modello linguistico: un sistema addestrato su grandi quantità di testo per prevedere il pezzo di testo successivo. Lo si usa perché nomina la tecnologia alla base degli assistenti in chat senza citare un marchio.

### Qual è la differenza tra IA, machine learning e IA generativa?
IA è l'etichetta più ampia per software che svolge compiti che sembrano intelligenti. Il machine learning costruisce tale software a partire da esempi, e l'IA generativa è un tipo di machine learning che crea contenuti nuovi come testo o immagini.

### Un token è la stessa cosa di una parola?
No. Un token è un pezzo di testo che può essere una parola breve intera, parte di una parola più lunga o punteggiatura. Il conteggio dei token di solito differisce dal conteggio delle parole, e varia da modello a modello.

### Cos'è un'allucinazione nell'IA?
È una risposta che suona sicura ma è sbagliata o inventata, come una citazione falsa. Verifica sempre nomi, numeri, citazioni e link prima di farci affidamento.

### Dove trovo definizioni più dettagliate?
Il Machine Learning Glossary di Google e il glossario nella documentazione di Anthropic sono buoni punti di partenza, e il NIST pubblica un framework sul rischio per approfondire. Ognuno è linkato nelle fonti di questa pagina.
