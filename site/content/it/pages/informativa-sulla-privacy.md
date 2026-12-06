---
id: privacy
title: Informativa sulla privacy
short: Privacy
description: Come AI Step Guide tratta i dati personali: i pochi dati raccolti, le finalità, i destinatari, i tempi di conservazione e i diritti dell'interessato.
effective: 2026-12-02
updated: 2026-12-02
---

La presente Informativa sulla privacy spiega come {{operator}} («noi», «nostro») tratta i dati personali quando si visita AI Step Guide (il «Sito»). Il Sito è un sito educativo statico che funge anche da punto di raccordo per i nostri canali YouTube e Facebook. È stato progettato per raccogliere il minor numero possibile di dati personali, e questa informativa descrive in linguaggio semplice che cosa significhi in concreto.

In sintesi: non gestiamo account utente, commenti, pubblicità né tracciamento pubblicitario, non utilizziamo cookie di tracciamento e non vendiamo né condividiamo le informazioni personali degli utenti. Gli unici dati che trattiamo sono i dati tecnici necessari per erogare il Sito, una piccola preferenza di lingua memorizzata nel browser dell'utente e i messaggi che l'utente sceglie di inviarci. Misuriamo le visite solo con Cloudflare Web Analytics, rispettoso della privacy (senza cookie, senza tracciamento tra siti).

## 1. Chi siamo

Il Sito è gestito da {{operator}}, con sede in {{country}}. Ai fini del Regolamento generale sulla protezione dei dati dell'UE («GDPR»), del GDPR del Regno Unito, del Codice in materia di protezione dei dati personali italiano (D.Lgs. 196/2003, «Codice Privacy», ove applicabile) e di leggi analoghe, {{operator}} è il «titolare del trattamento» (nella LGPD brasiliana, il «controlador»; nel CCPA/CPRA della California, la «business») per i limitati dati personali descritti di seguito.

È possibile contattarci per qualsiasi questione relativa a questa informativa tramite: {{contact}}.

## 2. Dati che raccogliamo

Manteniamo questo elenco breve di proposito. Trattiamo soltanto le seguenti categorie di dati.

### 2.1 Log del server e della CDN

Quando si carica una pagina, il browser invia una richiesta al nostro fornitore di hosting. Come quasi ogni sito web, l'infrastruttura di hosting registra automaticamente informazioni tecniche su tale richiesta, tipicamente:

- l'indirizzo IP;
- il tipo di browser e di dispositivo (lo «user agent»);
- l'URL della pagina o del file richiesto;
- la data e l'ora della richiesta e lo stato della risposta.

Il Sito è ospitato su Firebase Hosting, un servizio di Google. Questi log sono generati e trattati dal fornitore di hosting per consentire l'erogazione del Sito, mantenerlo sicuro e proteggerlo da abusi. Non costruiamo profili dei visitatori a partire da tali dati.

### 2.2 Corrispondenza

Se l'utente ci contatta, ad esempio via email o tramite il modulo di contatto, riceviamo il contenuto del messaggio e i dati che sceglie di includere. Il modulo di contatto presente nelle pagine [Contatti](@page:contact) e [Collaborazioni](@page:partnerships) raccoglie nome, indirizzo email, argomento, oggetto, messaggio e lingua di interfaccia della pagina. Usiamo questi dati esclusivamente per rispondere: non per attività di marketing o newsletter, non per profilazione, e non li vendiamo né li condividiamo. Per proteggere il modulo da bot e abusi, l'indirizzo IP viene trattato tecnicamente (senza essere da noi conservato) da Cloudflare Turnstile (protezione anti-bot, senza cookie pubblicitari) e da un Cloudflare Worker che applica un limite al numero di richieste. Il messaggio viene recapitato per email alla casella di posta del gestore del sito (Google mail) tramite Cloudflare Email Routing. Non teniamo alcun database né alcuna copia dei messaggi sui nostri server. Cloudflare e Google agiscono come responsabili del trattamento o destinatari (si veda la sezione 7).

### 2.3 Area di amministrazione riservata al titolare

Esiste un'area riservata al solo gestore del sito. Utilizza l'accesso con Google ed esiste unicamente per il gestore. Non è destinata ai visitatori, non c'è nulla a cui accedere e non creiamo account per i visitatori.

### 2.4 Che cosa avviene nel browser (preferenza di lingua)

Alcune operazioni avvengono esclusivamente all'interno del browser e non vengono mai inviate a noi né ad alcun server:

- **Scelta della lingua:** se si seleziona manualmente una lingua nel selettore di lingua, il Sito memorizza un elemento funzionale nel localStorage del browser con la chiave `lang` (con valore en, vi, pt, de, fr, es, id, hi, ja, ko, ru, tr, it, ar o th), in modo che la scelta venga ricordata nelle visite successive. Se si chiude il banner di suggerimento della lingua, viene memorizzato `langbar` con valore 1, così che il banner non ricompaia. Questi elementi non sono cookie, non sono usati per il tracciamento, non lasciano mai il browser e possono essere cancellati in qualsiasi momento dalle impostazioni del browser. Non viene memorizzato nulla se l'utente non compie la scelta.
- **Suggerimento della lingua:** alla prima visita alla home page e alle guide in inglese, il Sito legge localmente nel browser l'impostazione della lingua (navigator.languages) e il fuso orario per suggerire, o aprire, la versione linguistica corrispondente. Questi dati non vengono inviati ad alcun server e non viene utilizzato alcun servizio di geolocalizzazione IP.
- **Ricerca e stimatore di token:** la pagina di ricerca e lo stimatore di token funzionano nel browser. Ciò che vi si digita viene elaborato sul dispositivo dell'utente e non ci viene inviato.
- **Strumenti gratuiti e creatore di video:** gli strumenti gratuiti di questo sito, compreso il creatore di video, funzionano interamente nel browser. I testi, le impostazioni e i video creati non vengono caricati sui nostri server. Qualora in futuro attivassimo un assistente facoltativo per la scrittura di script con l'IA, l'argomento digitato verrebbe inviato al nostro server e a un fornitore di IA terzo per generare una bozza, e aggiorneremmo prima questa informativa.

Poiché questi dati restano sul dispositivo dell'utente, non li riceviamo e non possiamo accedervi.

### 2.5 Nessun altro dato

Non raccogliamo altri dati personali dei visitatori. In particolare, si veda la sezione 3.

## 3. Dati che non raccogliamo

Per evitare qualsiasi dubbio, alla data della presente informativa il Sito:

- **non prevede account utente**, registrazione o accesso per i visitatori;
- **non prevede commenti**, forum o contenuti generati dagli utenti;
- **non prevede moduli** che raccolgano dati personali diversi dal modulo di contatto descritto alla sezione 2.2;
- **non prevede pubblicità** né cookie o identificatori pubblicitari;
- usa solo Cloudflare Web Analytics, rispettoso della privacy (senza cookie, senza tracciamento tra siti), e nessun altro cookie o pixel di tracciamento;
- **non utilizza il fingerprinting** né il tracciamento tra siti diversi;
- **non utilizza servizi di geolocalizzazione IP**;
- **non raccoglie consapevolmente dati personali sensibili** (come dati sanitari, biometrici o finanziari) né dati relativi a minori.

Se in futuro aggiungeremo strumenti di analisi, pubblicità, commenti o qualsiasi altra funzione che tratti dati personali, aggiorneremo questa informativa prima che la funzione entri in uso. Se aggiungeremo strumenti di analisi gratuiti, indicheremo lo strumento, descriveremo quali dati raccoglie e, ove la legge lo richieda, chiederemo prima il consenso.

## 4. Basi giuridiche del trattamento

Ove si applichino il GDPR, il GDPR del Regno Unito o leggi analoghe, per ogni utilizzo di dati personali dobbiamo disporre di una base giuridica. Le nostre sono:

- **Legittimo interesse** (art. 6, par. 1, lett. f, GDPR): per i log del server, la sicurezza e la prevenzione degli abusi, nonché per mantenere il Sito disponibile e funzionante. Bilanciamo tali interessi con i diritti dell'utente e manteniamo i dati al minimo.
- **Consenso**: ove vi facciamo affidamento, ad esempio per eventuali strumenti di analisi facoltativi o cookie che potremmo aggiungere in futuro. Il consenso può essere revocato in qualsiasi momento e la revoca non pregiudica la liceità del trattamento effettuato prima di essa.
- **Obbligo di legge**: quando dobbiamo conservare o comunicare informazioni per adempiere alla legge, a un ordine dell'autorità giudiziaria o a una richiesta valida di un'autorità.
- **Esecuzione di misure su richiesta dell'interessato / legittimo interesse**: quando l'utente ci scrive e dobbiamo leggere il messaggio e rispondere.

La preferenza di lingua memorizzata nel browser è di natura funzionale e viene impostata solo su richiesta dell'utente, quando sceglie una lingua. Ove si applichi la LGPD brasiliana, ci basiamo sulle basi equivalenti (legittimo interesse, consenso e adempimento di un obbligo di legge). Ove si applichi la legge vietnamita, trattiamo i dati sulla base del consenso o di altri presupposti consentiti dal Decreto 13/2023/ND-CP e dalla Legge sulla protezione dei dati personali, per quanto applicabili.

## 5. Perché utilizziamo i dati

Utilizziamo i limitati dati sopra descritti solo per:

1. erogare il Sito al browser dell'utente e mantenerlo affidabile e sicuro;
2. ricordare la scelta di lingua e proporre una lingua pertinente;
3. individuare, prevenire e indagare abusi, attacchi e problemi tecnici;
4. leggere e rispondere ai messaggi che ci vengono inviati;
5. conservare registrazioni ove la legge lo richieda;
6. tutelare i nostri diritti, difenderci in giudizio e far rispettare i nostri [Termini di utilizzo](@page:terms).

Non utilizziamo i dati per pubblicità, profilazione o processi decisionali automatizzati, e non li vendiamo.

## 6. Cookie e tecnologie analoghe

Il Sito attualmente non imposta cookie propri e non utilizza tecnologie di tracciamento. Utilizza gli elementi di localStorage del browser descritti alla sezione 2.4 esclusivamente per la preferenza di lingua. I dettagli completi, compreso ciò che accade quando si seguono link verso siti di terzi, sono riportati nella nostra [Cookie Policy](@page:cookies). Nelle pagine che contengono il modulo di contatto viene caricato Cloudflare Turnstile per la protezione anti-bot; esso non imposta cookie pubblicitari o di tracciamento (si veda la [Cookie Policy](@page:cookies)). Ove applicabile, restano ferme le regole italiane in materia di cookie e altri strumenti di tracciamento, incluso il provvedimento del Garante per la protezione dei dati personali sui cookie e altri strumenti di tracciamento.

## 7. Chi riceve i dati (responsabili e destinatari)

Non vendiamo né cediamo in locazione dati personali. I dati possono essere trattati dai seguenti soggetti:

- **Google (Firebase Hosting e infrastruttura correlata):** ospita il Sito e tratta i log del server e della CDN in qualità di nostro fornitore di servizi. Anche l'accesso con Google utilizzato per l'area di amministrazione riservata al titolare è fornito da Google. Google tratta i dati secondo i propri termini e la propria informativa sulla privacy.
- **Cloudflare:** fornisce Turnstile (protezione anti-bot sul modulo di contatto), un Worker che gestisce il modulo e applica il limite di richieste, e Email Routing che inoltra il messaggio. Cloudflare tratta l'indirizzo IP e il contenuto del messaggio per nostro conto, in qualità di responsabile del trattamento.
- **Google (posta):** riceve il messaggio nella casella di posta del gestore del sito, in qualità di nostro fornitore del servizio di posta elettronica e destinatario.
- **YouTube (Google) e Meta (Facebook):** il Sito rimanda ai nostri canali. Quando si fa clic su un link e si lascia il Sito, YouTube o Meta ricevono i dati dell'utente secondo le proprie politiche e possono impostare cookie (si veda la sezione 11). Al momento non incorporiamo nel Sito i loro lettori o widget.
- **Altri siti collegati:** gli articoli e le risorse possono rimandare a siti esterni, ad esempio i fornitori di strumenti di IA. Una volta lasciato il Sito, si applicano le prassi sulla privacy di quel sito.
- **Consulenti professionali e autorità:** ove necessario per adempiere alla legge, tutelare i nostri diritti o rispondere a una richiesta legittima.
- **Successori:** se il Sito venisse trasferito a un altro gestore, i dati verrebbero trasferiti nel rispetto della presente informativa.

## 8. Trasferimenti internazionali

Il nostro fornitore di hosting opera con un'infrastruttura globale; pertanto i log relativi alla visita possono essere trattati in paesi diversi da quello dell'utente, compresi gli Stati Uniti. Ove si applichino il GDPR, il GDPR del Regno Unito o leggi analoghe, tali trasferimenti si fondano su garanzie predisposte dal fornitore, quali una decisione di adeguatezza, le clausole contrattuali standard della Commissione europea (e l'addendum del Regno Unito o l'IDTA, ove pertinente) o altri meccanismi di trasferimento leciti. È possibile chiederci informazioni su tali garanzie tramite il recapito indicato sopra. Il modulo di contatto si avvale di Cloudflare e di Google mail, che operano anch'essi a livello globale; di conseguenza ciò che si invia tramite il modulo può essere trattato negli Stati Uniti o in altri paesi. Ove si applichino il GDPR, il GDPR del Regno Unito o leggi analoghe, per questi fornitori si fa affidamento sulle stesse tipologie di garanzie sopra descritte.

## 9. Per quanto tempo conserviamo i dati

- **Log del server:** conservati dal fornitore di hosting per il periodo stabilito dalle sue politiche. Non controlliamo né prolunghiamo tale periodo.
- **Preferenza di lingua:** resta nel browser finché non viene cancellata; non possiamo vederla né rimuoverla per conto dell'utente.
- **Corrispondenza:** conservata solo per il tempo necessario a gestire la richiesta e gli eventuali seguiti, e poi eliminata. I messaggi inviati tramite il modulo di contatto non sono memorizzati in un database né copiati sui nostri server; esistono solo nella casella di posta del gestore. È possibile chiederci in qualsiasi momento di eliminare il proprio messaggio scrivendo a {{contact}}. Possiamo conservarlo più a lungo ove la legge lo richieda o sia necessario per difenderci in giudizio.
- **Dati tecnici del modulo di contatto:** l'indirizzo IP è trattato da Cloudflare (Turnstile e Worker di limitazione delle richieste) solo per eseguire il controllo e non è da noi conservato; si applicano le regole di conservazione di Cloudflare.
- **Qualsiasi altro dato:** non conserviamo altri dati personali dei visitatori.

## 10. Sicurezza

Ci affidiamo alle misure di sicurezza del fornitore di hosting (compresa l'erogazione cifrata tramite HTTPS) e manteniamo il Sito semplice: è statico, non dispone di un database di dati dei visitatori né di account per i visitatori, il che riduce i rischi. L'area di amministrazione è riservata al gestore tramite accesso con Google. Nessun sistema è perfettamente sicuro e non possiamo garantire una sicurezza assoluta. Qualora una violazione di dati personali riguardi l'utente e la legge lo richieda, lo informeremo, così come l'autorità competente, secondo quanto previsto.

## 11. Link e piattaforme di terzi

Il Sito contiene link verso YouTube, Facebook e altri siti web esterni. Non controlliamo tali siti, i loro contenuti né i loro cookie e le loro prassi in materia di dati. Fare clic su un link, guardare un video su YouTube o seguire la nostra pagina Facebook è disciplinato dalle politiche di quella piattaforma. Si invita a leggerle. Qualsiasi rapporto di affiliazione, qualora venisse mai utilizzato, sarà indicato e spiegato nella nostra [Informativa sull'affiliazione](@page:affiliate).

## 12. Diritti dell'interessato

A seconda del luogo in cui si risiede, l'utente può avere tutti o alcuni dei diritti seguenti. Li rispettiamo nei confronti di tutti i visitatori nei limiti del ragionevole, anche ove la legge non lo imponga rigorosamente.

### 12.1 UE e Regno Unito (GDPR e GDPR del Regno Unito)

L'utente ha il diritto di accedere ai propri dati personali, di ottenerne la rettifica, la cancellazione («diritto all'oblio») o la limitazione del trattamento; di riceverli in un formato portabile; di opporsi al trattamento fondato sul legittimo interesse; e di revocare il consenso in qualsiasi momento ove il trattamento si basi sul consenso. Ha inoltre il diritto di proporre reclamo a un'autorità di controllo, quale l'autorità nazionale per la protezione dei dati nell'UE oppure l'Information Commissioner's Office (ICO) nel Regno Unito. In Italia l'autorità di controllo è il Garante per la protezione dei dati personali (www.garanteprivacy.it), davanti al quale è possibile proporre reclamo ai sensi degli artt. 77 GDPR e 140-bis ss. del Codice Privacy, ove applicabili.

### 12.2 California (CCPA/CPRA)

I residenti in California hanno il diritto di sapere quali informazioni personali vengono raccolte, utilizzate e comunicate; di chiederne la cancellazione; di chiedere la correzione di informazioni inesatte; di esercitare l'opt-out dalla «vendita» o dalla «condivisione» delle informazioni personali; e di non subire discriminazioni per l'esercizio di tali diritti. **Non vendiamo né condividiamo informazioni personali** secondo la definizione della legge californiana e non le utilizziamo per la pubblicità comportamentale cross-context.

### 12.3 Brasile (LGPD)

Ai sensi dell'articolo 18 della LGPD è possibile chiedere la conferma che trattiamo i propri dati; l'accesso agli stessi; la correzione di dati incompleti, inesatti o non aggiornati; l'anonimizzazione, il blocco o la cancellazione di dati non necessari o eccessivi; la portabilità; informazioni sui soggetti con cui condividiamo i dati; informazioni sulla possibilità di negare il consenso e sulle relative conseguenze; e la revoca del consenso. È inoltre possibile presentare reclamo all'Autorità nazionale brasiliana per la protezione dei dati (ANPD).

### 12.4 Vietnam

Ai sensi del Decreto 13/2023/ND-CP sulla protezione dei dati personali e della Legge sulla protezione dei dati personali, l'utente ha, tra gli altri, il diritto di essere informato, di prestare o revocare il consenso, di accedere ai propri dati, correggerli e cancellarli, di limitare il trattamento o opporvisi, di chiedere la messa a disposizione dei dati e di presentare reclami. Il trattamento fondato sul consenso richiede un consenso chiaro, volontario e specifico, e per i dati dei minori di 16 anni è necessario il consenso di un genitore o tutore.

### 12.5 Altrove

Se la legge locale riconosce all'utente altri diritti, li rispetteremo nella misura in cui si applichino.

## 13. Come esercitare i propri diritti

La richiesta va inviata tramite il recapito indicato qui: {{contact}}. Per aiutarci a rispondere, si prega di indicare quale diritto si intende esercitare e quale legge nazionale si applica, fornendo dettagli sufficienti per individuare le informazioni che la riguardano. Poiché conserviamo pochissimi dati (principalmente la corrispondenza), potremmo dover chiedere all'utente di confermare la propria identità prima di dar seguito a una richiesta, e non chiederemo più informazioni di quelle necessarie.

Ci proponiamo di rispondere entro un mese (o entro il termine stabilito dalla legge applicabile, ad esempio 45 giorni ai sensi del CCPA) e comunicheremo all'utente se ci occorre più tempo. Non addebitiamo alcun costo, salvo il caso di richieste manifestamente infondate o eccessive. Si noti che non possiamo accedere ai log del server detenuti dal fornitore di hosting né cancellarli, ma è possibile rivolgere una richiesta direttamente a quest'ultimo. I residenti in California possono avvalersi di un agente autorizzato per presentare una richiesta per loro conto. Se l'utente non è soddisfatto della nostra risposta, può proporre reclamo all'autorità per la protezione dei dati (in Italia, il Garante per la protezione dei dati personali).

## 14. Minori

Il Sito è destinato a un pubblico generale e non si rivolge ai minori. Non raccogliamo consapevolmente dati personali di minori di 13 anni (COPPA negli Stati Uniti), né di soggetti al di sotto dell'età del consenso digitale nel proprio paese (tra 13 e 16 anni ai sensi del GDPR, a seconda dello Stato membro; in Italia 14 anni, ai sensi dell'art. 2-quinquies del Codice Privacy, ove applicabile), né di minori di 16 anni in Vietnam senza il consenso dei genitori. Se si ritiene che un minore ci abbia inviato dati personali, si prega di contattarci e provvederemo a eliminarli.

## 15. Decisioni automatizzate e profilazione

Non effettuiamo processi decisionali automatizzati né profilazione che producano effetti giuridici o effetti analogamente significativi sull'utente. Il Sito non personalizza i contenuti in base al comportamento dell'utente; l'unico adattamento è il suggerimento della lingua descritto alla sezione 2.4, che viene eseguito localmente nel browser.

## 16. Contenuti creati con l'IA

Parte dei nostri contenuti viene redatta con l'assistenza dell'IA e verificata dall'IA e da test automatici, e la voce narrante dei nostri video è generata dall'IA. Ciò non comporta il trattamento di dati personali dei visitatori. Per maggiori informazioni si veda la nostra [Informativa sui contenuti IA](@page:ai).

## 17. Modifiche alla presente informativa

Possiamo aggiornare questa informativa di tanto in tanto, ad esempio se aggiungiamo una funzione che tratti dati personali. Modificheremo la data di «aggiornamento» in cima alla pagina e, per le modifiche sostanziali, renderemo la modifica visibile sul Sito prima o al momento della sua entrata in vigore. Si consiglia di consultarla periodicamente.

## 18. Contatti

Per domande su questa informativa o per esercitare i propri diritti, contattare {{operator}} tramite: {{contact}}.

Pagine correlate: [Cookie Policy](@page:cookies), [Termini di utilizzo](@page:terms), [Esclusione di responsabilità](@page:disclaimer), [Note legali](@page:imprint), [Contatti](@page:contact).
