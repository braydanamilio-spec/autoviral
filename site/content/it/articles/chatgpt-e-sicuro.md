---
id: is-chatgpt-safe
title: ChatGPT è sicuro? Cosa succede dopo che premi Invio
description: ChatGPT è sicuro? Segui un messaggio dopo l'invio, scopri come funzionano i controlli sui dati e impara abitudini semplici per proteggere la privacy.
date: 2026-12-22
publish_at: 2026-12-22T08:00
order: 109
category: basics
tags: sicurezza di ChatGPT|privacy|controlli dei dati
tagkeys: chatgpt-safety|privacy|data-controls
flow: Invii un messaggio>Salvato nel tuo account>Può servire per l'addestramento>Controlli e cancellazione>Le tue abitudini più sicure
glance: Risposta breve=abbastanza sicuro con buone abitudini|Rischio maggiore=ciò che scegli di incollare|Controllo migliore=controlli dati e chat temporanea
anchors: ChatGPT è sicuro|sicurezza di ChatGPT|ChatGPT è sicuro da usare|privacy di ChatGPT|controlli dei dati di ChatGPT
sources: OpenAI Help: Data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;OpenAI: How your data is used to improve model performance|https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/;;OpenAI Help: Temporary Chat FAQ|https://help.openai.com/en/articles/8914046-temporary-chat-faq;;Walters and Wilder, Scientific Reports: fabrication and errors in ChatGPT citations|https://www.nature.com/articles/s41598-023-41032-5
related: safety, hallucination, ai-writing-detectors, prompts, best-free-ai-tools
level: Principiante
verified: 2026-12-02
value: Una tabella decisionale che abbina la sensibilità dei dati a specifici controlli di ChatGPT (con l'avvertenza sui 30 giorni di conservazione della chat temporanea) e un piccolo script offline di oscuramento da eseguire prima di incollare.
format: qa-interview
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**30 giorni.** È il periodo per cui, secondo le pagine di assistenza di OpenAI, una copia di una chat temporanea può essere conservata per motivi di sicurezza, anche se la chat non compare mai nella cronologia ([FAQ sulla chat temporanea](https://help.openai.com/en/articles/8914046-temporary-chat-faq), controllata il 2026-12-02). È un buon esempio del perché "ChatGPT è sicuro" non ha una risposta di una parola: il controllo esiste, funziona e ha comunque una nota a piè di pagina.

Segue un botta e risposta costruito sulle domande che farebbe un collega scettico. Le risposte sono brevi e dirette. Si basano sulle pagine di assistenza del fornitore stesso, che cambiano, quindi controlla le versioni attuali prima di fare affidamento su un dettaglio.

## La risposta breve e cosa significa "sicuro"

**D: Allora, è sicuro o no?**
R: Per le attività quotidiane e a basso rischio è molto usato, e il fornitore pubblica controlli per i tuoi dati. "Sicuro" però non è un'etichetta sì o no. Si divide in quattro domande distinte: privacy (chi può vedere e conservare ciò che scrivi), accuratezza (ci si può fidare della risposta), sicurezza (l'account o gli strumenti collegati possono essere abusati) e comportamento (può essere ingannato o usato per produrre contenuti dannosi).

**D: Perché dividere?**
R: Perché uno strumento può andare bene in un aspetto ed essere debole in un altro. Una chat privata con una risposta sbagliata resta un problema, e una risposta corretta costruita su dati che non avresti mai dovuto condividere è anch'essa un problema.

## Domande sulla privacy

**D: Cosa succede al mio messaggio quando premo Invio?**
R: Il tuo testo, più eventuali file o immagini, viaggia verso i server del fornitore. Il modello genera una risposta a partire dal messaggio e dalla conversazione precedente, chiamata [finestra di contesto](@guide:context). In una chat normale la conversazione viene salvata nella cronologia del tuo account. Se la memoria è attiva, alcune informazioni possono passare da una chat all'altra.

**D: I miei dati vengono usati per l'addestramento?**
R: Negli account personali Free, Plus e Pro, secondo le pagine di assistenza di OpenAI l'impostazione "Improve the model for everyone" è attiva per impostazione predefinita (controllato il 2026-12-02), quindi i contenuti possono essere usati per migliorare i modelli a meno che tu non la disattivi in Impostazioni e Controlli dei dati. Gli spazi di lavoro Business, Enterprise ed Edu sono descritti come non usati per l'addestramento per impostazione predefinita. La formulazione è nella [FAQ sui controlli dei dati](https://help.openai.com/en/articles/7730893-data-controls-faq) e nella pagina su [come i tuoi dati vengono usati per migliorare le prestazioni dei modelli](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/).

**D: Se mi oppongo, i miei dati vengono cancellati?**
R: No. L'opposizione ferma l'uso per l'addestramento; non cancella le chat salvate. Cancellare una chat la rimuove dalla tua vista, e le pagine del fornitore descrivono per quanto tempo le copie possono essere conservate per motivi di sicurezza o legali.

**D: La chat temporanea risolve il problema?**
R: In parte. Non compare nella cronologia e non viene usata per addestrare i modelli, ma la copia di sicurezza di 30 giorni citata sopra significa che non è una cassaforte.

**D: C'è una trappola che non mi aspetterei?**
R: I pulsanti di feedback. Secondo le pagine di assistenza di OpenAI, se dai un pollice su o giù, l'intera conversazione legata a quel feedback può essere usata per addestrare i modelli anche se ti sei opposto all'addestramento generale. Evitali nelle chat sensibili.

**D: Cosa non devo mai incollare?**
R: Tratta la casella della chat come una cartolina, non come una busta sigillata. Non incollare password, codici monouso, frasi di recupero o chiavi API; numeri di documento completi o dati bancari e di carte; informazioni private altrui, come dati medici o legali di un cliente; documenti aziendali riservati, a meno che la tua organizzazione abbia approvato strumento e piano; né qualsiasi cosa che non vorresti sentire leggere ad alta voce in riunione. Quando ti serve aiuto su un testo sensibile, sostituisci nomi, numeri e luoghi con segnaposto come [CLIENTE] e [IMPORTO], poi reinserisci tu i dettagli veri. La nostra guida a [usare l'IA in sicurezza](@guide:safety) approfondisce questa abitudine.

## Domande sull'accuratezza

**D: Posso fidarmi di ciò che dice?**
R: Non ciecamente. Può produrre testo scorrevole ma sbagliato, la cosiddetta allucinazione. Uno studio sulle citazioni bibliografiche generate da ChatGPT, pubblicato su [Scientific Reports](https://www.nature.com/articles/s41598-023-41032-5) (Walters e Wilder, 2023), ha trovato riferimenti inventati e con errori; per le percentuali esatte e i modelli testati consulta l'articolo. Verifica tutto ciò che conta, soprattutto le affermazioni mediche, legali, finanziarie e accademiche.

**D: Come rendo gli errori più facili da individuare?**
R: Chiedi fonti, il grado di incertezza e un ragionamento passo dopo passo; la nostra guida a [scrivere prompt migliori](@guide:prompts) mostra come, e l'approfondimento sulle [allucinazioni dell'IA](@guide:hallucination) mostra come riconoscerle.

## Domande sulla sicurezza di account e strumenti

**D: Qual è il rischio realistico per l'account?**
R: Una normale igiene dell'account copre quasi tutto: una password forte e unica e la verifica in due passaggi; l'app o il sito ufficiali al posto di cloni "gratis" somiglianti ed estensioni del browser che chiedono il tuo accesso; un controllo di connettori, plugin o app collegati, rimuovendo quelli che non usi; e il logout sui computer condivisi.

**D: Cos'è la prompt injection?**
R: Quando un assistente legge pagine web o documenti non affidabili e ha anche accesso a strumenti, un testo nascosto può tentare di guidarlo. Sii prudente nel dare a un assistente del genere l'accesso a strumenti e fermati se una risposta ti chiede di cliccare, eseguire o installare qualcosa.

## Approfondimento: abbina i dati al controllo giusto

La domanda "è sicuro" diventa risolvibile quando classifichi ciò che stai per incollare. Questa tabella riflette le pagine di assistenza di OpenAI controllate il 2026-12-02; piani e impostazioni predefinite cambiano, quindi rileggile.

| Classe di dati | Esempio | Come gestirli |
| --- | --- | --- |
| Pubblici | Un articolo pubblicato che vuoi riassumere | Qualsiasi chat va bene |
| Personali ma a basso rischio | La bozza della tua lettera di presentazione | Esclusione dall'addestramento o chat temporanea; rimuovi i contatti |
| Dati personali altrui | Uno scambio di email con un cliente | Oscura prima, oppure usa solo uno strumento approvato dal datore di lavoro |
| Regolamentati o segreti | Cartelle sanitarie, credenziali, dati finanziari non pubblicati | Non incollarli in un account privato |

**Sappi cosa ciascun controllo non fa.** Escludersi dall'addestramento non è cancellare. La chat temporanea tiene la chat fuori da cronologia e addestramento, eppure una copia può essere conservata fino a 30 giorni. Cancellare una chat non garantisce l'eliminazione immediata ovunque. Gli spazi di lavoro Business, Enterprise ed Edu sono esclusi dall'addestramento per impostazione predefinita, ma questo non elimina le regole di conservazione e accesso del tuo datore di lavoro.

**Un piccolo script di oscuramento.** Le espressioni regolari intercettano gli identificativi evidenti prima che tu incolli. Salvalo come `redact.py` ed esegui `python3 redact.py < draft.txt`:

```python
import re, sys
# Order matters: cards first, then emails, then phone numbers
PATTERNS = [
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]
text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
sys.stdout.write(text)
```

Non intercetta nomi, indirizzi o contesti che identificano qualcuno, e può catturare troppo nei numeri lunghi. Rileggi il risultato prima di incollarlo.

**Insidie dalla pratica:** pensare che i pulsanti di feedback siano innocui nelle chat private, lasciare attiva la memoria per temi di lavoro, installare estensioni del browser somiglianti che leggono le tue pagine e incollare un intero scambio quando bastava un paragrafo.

**Quando questo consiglio NON si applica.** Se la tua organizzazione concede in licenza un assistente con un proprio contratto e proprie condizioni sul trattamento dei dati, sono quelle condizioni, non queste indicazioni per utenti privati, a stabilire cosa puoi incollare. Altri assistenti come Claude o Gemini hanno impostazioni predefinite diverse, e l'uso delle API è regolato da condizioni separate.

## Un'ultima domanda: in pratica cosa faccio?

**D: Dammi una routine da seguire.**
R: Eseguila prima di premere Invio. (1) Contiene dati privati di qualcuno? Sostituiscili. (2) È un segreto, una chiave o una password? Non incollarlo. (3) La chat è sensibile? Usa la chat temporanea o verifica prima i controlli dei dati. (4) Sono al lavoro? Segui la politica sull'IA della mia organizzazione. (5) Agirò in base alla risposta? Verificala. (6) La risposta mi chiede di cliccare, eseguire o installare qualcosa? Fermati e controlla. (7) Ho dato un feedback su una chat privata? Forse è meglio evitare.

Per una versione stampabile usa la nostra [checklist gratuita per l'uso sicuro dell'IA](@res:safety). È facile da condividere con famiglia, studenti o un team che ha appena iniziato a usare i chatbot. Se stai ancora scegliendo gli strumenti, il nostro elenco dei migliori strumenti IA gratuiti offre un punto di partenza, e la [guida al prompt engineering](@guide:prompt-engineering-guide) ti aiuta a ottenere di più senza condividere troppo.

## Punti chiave

- "ChatGPT è sicuro" significa in realtà quattro domande: privacy, accuratezza, sicurezza dell'account e comportamento.
- Nei piani individuali i contenuti possono essere usati per migliorare i modelli a meno che tu non disattivi il controllo sui dati; i piani aziendali sono descritti come non usati per l'addestramento per impostazione predefinita.
- La chat temporanea e l'impostazione "Improve the model for everyone" sono controlli separati, e i pulsanti di feedback possono avere un effetto proprio.
- Non incollare password, chiavi, numeri di documento o informazioni private altrui.
- Verifica sempre le risposte importanti e proteggi l'account con una password forte e la verifica in due passaggi.

## Domande frequenti

### ChatGPT è sicuro per domande personali?

Per domande generali è comunemente usato, e puoi ridurre il rischio disattivando l'addestramento nei Controlli dei dati e usando la chat temporanea per i temi sensibili. Evita di inserire numeri di documento, password o dati privati altrui. Verifica con un professionista tutto ciò che è importante, come consigli di salute o legali.

### ChatGPT conserva le mie conversazioni?

Le chat normali vengono salvate nella cronologia dell'account così puoi tornarci. Cancellare una chat la rimuove dalla tua vista, e le pagine di assistenza di OpenAI descrivono per quanto tempo alcuni dati possono essere conservati per motivi di sicurezza o legali. Leggi la formulazione attuale, perché può cambiare.

### ChatGPT può leggere i miei file e le mie password?

Può lavorare solo con ciò che carichi o incolli nella conversazione, o con i connettori che hai scelto di attivare. Non vede automaticamente il tuo dispositivo né le password salvate, quindi non incollare mai una password o un segreto in chat.

### La versione a pagamento è più sicura di quella gratuita?

I piani individuali a pagamento e i piani aziendali sono cose diverse. OpenAI descrive gli spazi di lavoro aziendali come Business, Enterprise ed Edu come non usati per l'addestramento per impostazione predefinita, mentre i piani individuali dipendono dalle tue impostazioni sui dati. Controlla la pagina del piano invece di presumere che pagare cambi la privacy.

### Posso usare ChatGPT per documenti di lavoro?

Solo se il tuo datore di lavoro lo consente. Molte organizzazioni hanno strumenti, piani e regole approvati per i dati riservati. Nel dubbio, chiedi al reparto IT o compliance prima di incollare materiale di clienti o dell'azienda.
