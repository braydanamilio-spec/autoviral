---
id: get-api-key
title: Come ottenere una chiave API Gemini (o Claude) in sicurezza
seo_title: Come ottenere la chiave API Gemini (e quella Claude)
description: Come ottenere una chiave API Gemini in Google AI Studio o Claude nella Console: passaggi ufficiali, fatturazione, dati, limiti e primi controlli.
order: 239
category: workflows
tags: chiavi API|sicurezza IA|Gemini API
tagkeys: api-keys|ai-security
flow: Scegli il fornitore>Leggi i termini>Crea la chiave>Limitala>Imposta la variabile
glance: Dove=solo nella console ufficiale|Abbonamento chat Claude=l'API si paga a parte|Prima regola=mai incollare la chiave in una chat
anchors: come ottenere una chiave API Gemini|chiave API Gemini|chiave API Claude|creare una chiave API
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Principiante
value: I passaggi di creazione dei due fornitori affiancati, con le decisioni da prendere prima e subito dopo aver creato la chiave.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T08:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Ecco come ottenere una chiave API Gemini: **accedi a Google AI Studio, apri la [pagina delle chiavi API](https://aistudio.google.com/apikey), crea una chiave, limitala e conservala fuori dal tuo codice**. Per Claude, accedi alla Claude Console, apri la pagina delle chiavi API, scegli Create key, imposta scadenza e ambito e copiala subito, perché viene mostrata una sola volta. Le sezioni che seguono spiegano cosa decidere lungo il percorso, così la chiave non ti riserverà sorprese.

I nomi dei pulsanti e le schermate cambiano. Se questa pagina e quella del fornitore non coincidono, segui il fornitore.

## Decidi se ti serve davvero una chiave

Una chiave permette a un programma di chiamare un modello. Ti serve per eseguire un tuo script o per collegare uno strumento che la richiede. Non ti serve per chattare in un'app o su un sito. Se l'idea è nuova, leggi prima [che cos'è un'API](@guide:what-is-api). Se vuoi solo provare Gemini in chat, la [guida a Gemini per principianti](@guide:gemini-beginner-guide) è il punto di partenza più semplice.

| Domanda | API Gemini | API Claude |
| --- | --- | --- |
| Dove si creano le chiavi | Google AI Studio | Claude Console |
| Variabile letta dagli strumenti | `GEMINI_API_KEY` o `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Fatturazione | Esiste un piano gratuito; il piano a pagamento richiede la fatturazione | Separata dai piani chat di Claude |
| Limitare una chiave | Restringerla all'API Gemini e per origine | Scadenza e ambito del workspace |

## Controlla questo prima di fare clic

- **Età e termini.** I [termini dell'API Gemini](https://aistudio.google.com/docs/terms) di Google richiedono che gli utenti abbiano almeno 18 anni. Leggi i termini aggiornati del fornitore che scegli.
- **Che fine fanno i tuoi prompt.** Nei servizi Gemini non a pagamento, Google dichiara di usare prompt e risposte per migliorare i propri prodotti, che revisori umani possono leggerli e che non devi inviare informazioni sensibili, riservate o personali. I servizi a pagamento sono trattati diversamente, e i termini hanno regole specifiche per gli utenti nel SEE, in Svizzera e nel Regno Unito. I termini dicono anche che, se rendi disponibile un'app o un client API a utenti di queste aree, si possono usare solo servizi a pagamento.
- **Chi paga.** Il [centro assistenza di Claude](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) dice che l'uso dell'API è fatturato separatamente dai piani chat a pagamento. Alcuni piani possono includere crediti API, quindi controlla cosa dice il tuo.
- **Di chi è l'account.** Un account di lavoro o scolastico può bloccare la creazione di chiavi o richiedere un'approvazione. Chiedi prima, invece di usare una chiave personale per dati di lavoro.

## Ottenere una chiave API Gemini

1. Vai su Google AI Studio digitando l'indirizzo o usando un segnalibro, e accedi.
2. Apri la pagina delle chiavi API. Secondo la [guida ufficiale sulle chiavi](https://aistudio.google.com/docs/api-key), le chiavi si creano lì. Se hai già un progetto Google Cloud, potresti doverlo prima importare in AI Studio.
3. Crea una chiave e scegli o conferma il progetto. Se la schermata lo consente, dalle un nome che dica a cosa serve.
4. Copia la chiave in un gestore di password o di segreti. Non parcheggiarla in un'app di note, in una bozza di email o in una chat con te stesso.
5. Controlla le sue restrizioni.

La guida di Google dice che le nuove chiavi create in AI Studio sono "auth keys", legate a un account di servizio e limitate all'API Gemini per impostazione predefinita. Dice anche che le chiavi senza restrizioni del vecchio tipo vengono rifiutate. Se riutilizzi una vecchia chiave e le chiamate falliscono, guarda qui prima di tutto. Per una chiave senza restrizioni, la guida mostra come limitarla alla sola API Gemini. Puoi inoltre limitare quali indirizzi IP o applicazioni possono usare una chiave, dalla pagina delle credenziali di Google Cloud.

Sui costi, la [pagina di fatturazione](https://aistudio.google.com/docs/billing) dice che i nuovi account partono da un piano gratuito con determinati modelli e limiti. Passare al piano a pagamento significa collegare un account di fatturazione, e al momento della verifica la pagina indicava un prepagamento minimo di 5 dollari statunitensi o equivalente. Descrive anche i limiti di spesa e dice che gli addebiti possono superare il limite di un progetto perché i dati di fatturazione arrivano in ritardo. Un limite è un freno con un ritardo, non un muro.

## Ottenere una chiave API Claude

1. Accedi alla [Claude Console](https://platform.claude.com/) oppure crea lì un account.
2. Apri la pagina delle chiavi API.
3. Scegli **Create key**. I [passaggi ufficiali](https://platform.claude.com/docs/en/get-api-key) segnalano che la finestra può prima proporre altri modi di collegarsi.
4. Dai un nome alla chiave, poi scegli quanto dura, per conto di chi agisce e quale workspace copre.
5. Copiala immediatamente. La Console mostra la chiave completa una sola volta. Se la perdi, creane una nuova.

La scadenza non si può cambiare dopo la creazione, secondo il [riferimento sulle chiavi](https://platform.claude.com/docs/en/manage-claude/api-keys). Per un esperimento del fine settimana, scegline una breve. Per qualcosa che gira senza supervisione, decidi chi la ruoterà prima di scegliere nessuna scadenza. Lo stesso riferimento consiglia una chiave personale per uno strumento che esegui solo tu e una chiave di account di servizio per lavori condivisi o non presidiati.

Se il pulsante Create key manca o è disattivato, il tuo ruolo potrebbe non consentirlo, oppure un amministratore dell'organizzazione ha disattivato la creazione di chiavi. Chiedi all'amministratore. Non prendere in prestito la chiave di un collega.

Potresti anche non aver bisogno di una chiave di lunga durata. La [pagina di Anthropic sull'autenticazione](https://platform.claude.com/docs/en/manage-claude/authentication) dice che sul tuo computer puoi accedere con il suo strumento da riga di comando invece di creare una chiave. Nota che una `ANTHROPIC_API_KEY` impostata ha la precedenza su quell'accesso.

## Passare la chiave al tuo programma

Entrambi i fornitori documentano le variabili d'ambiente. In bash o zsh, questo legge il valore senza mostrarlo a schermo né scriverlo nella cronologia dei comandi:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Incolla la chiave dopo la prima riga e premi Invio. Per Claude, usa `ANTHROPIC_API_KEY` in entrambe le righe. La variabile dura solo per quella sessione di terminale, il che è un bene mentre sperimenti. Su Windows, impostala dalle impostazioni delle variabili d'ambiente e apri un nuovo terminale.

Una trappola dal lato Gemini: Google dice che se sono impostate sia `GOOGLE_API_KEY` sia `GEMINI_API_KEY`, vince `GOOGLE_API_KEY`. Un vecchio valore lì può far sembrare rotta una chiave nuova.

Per confermare che la variabile esiste senza stamparla, esegui:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Questo prova solo che la variabile non è vuota. Non prova che la chiave sia valida. Per quello, segui l'avvio rapido del fornitore, ad esempio [Get started with Claude](https://platform.claude.com/docs/en/get-started), con una richiesta molto piccola. Installa le librerie in un [ambiente virtuale Python](@guide:python-venv) così il sistema resta pulito.

Conservare la chiave oltre una sessione, usare un file `.env`, tenerla fuori da Git e gestire una fuga sono temi a parte. Sono trattati passo per passo in [come conservare le chiavi API in sicurezza](@guide:api-key-safety). Leggilo prima del tuo primo commit.

## Quando la prima chiamata fallisce

| Cosa vedi | Dove guardare probabilmente |
| --- | --- |
| Errore di autenticazione | Variabile vuota, nome sbagliato, spazio in più, chiave scaduta o disattivata |
| Errore di permesso | Ruolo, workspace o restrizioni della chiave |
| Errore che nomina un header del workspace | Una chiave Claude con ambito sull'intera organizzazione |
| Troppe richieste | Limite di frequenza o quota del tuo livello |
| Messaggio su fatturazione o credito | Configurazione della fatturazione di quel progetto o account |

Per risposte ripetute di "troppe richieste", vedi [limiti 429 e backoff](@guide:rate-limit-429). Quando chiedi aiuto, invia il tipo di errore e l'ID della richiesta, mai la chiave.

## Approfondimento

**Una chiave per ogni uso.** Chiavi separate per i test e per tutto ciò che è reale ti permettono di spegnerne una senza rompere l'altra. L'[articolo di Anthropic sulle buone pratiche](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) lo suggerisce, insieme al controllo delle pagine di utilizzo e dei log.

**Strumenti di terze parti.** Incollare una chiave nel sito o nell'app di qualcun altro gli dà la possibilità di spendere sul tuo account. Anthropic consiglia di farlo solo se ti fidi dello sviluppatore. Offerte di chiavi gratis o economiche da sconosciuti sono un motivo per andarsene.

**Mai distribuire una chiave dentro un'app.** La guida di Google dice di non scrivere le chiavi nel codice di app web o mobili. Metti un tuo server tra l'app e il fornitore.

**Stima prima di mettere in ciclo.** Uno script che ritenta o gira a orari può consumare molto più di un singolo test. Impara [come si contano i token](@guide:tokens) e perché [crescono i costi degli agenti](@guide:agent-cost). Imposta il limite di spesa che il tuo account offre prima di lasciare qualcosa senza supervisione.

**Rimuovi ciò che non usi.** La Claude Console permette di disattivare una chiave, operazione reversibile, o di eliminarla, operazione permanente. Google consiglia di creare e distribuire una sostituta prima di disattivare una vecchia chiave ancora in servizio. Se una chiave è trapelata, la velocità conta più della continuità del servizio.

## Domande frequenti

### Una chiave API Gemini è gratuita?

Google descrive un piano gratuito con modelli e limiti di frequenza ridotti. Limiti e idoneità possono cambiare, quindi leggi la pagina di fatturazione del tuo account prima di farci affidamento.

### Un abbonamento chat Claude a pagamento include una chiave API?

L'API è fatturata separatamente dai piani chat a pagamento. Le chiavi si creano nella Claude Console. Controlla se il tuo piano include crediti API.

### Ho chiuso la finestra senza copiare la chiave Claude. Posso rivederla?

No. La chiave completa è mostrata una sola volta. Elimina quella inutilizzata e creane un'altra.

### Posso usare la stessa chiave su due computer?

Tecnicamente funziona, ma chiavi separate sono più facili da tracciare e spegnere. Dai a ogni persona la sua chiave.

### Devo incollare la mia chiave in un chatbot per correggere il codice?

No. Sostituiscila con un segnaposto. Se l'hai già incollata, crea una nuova chiave e ritira la vecchia.
