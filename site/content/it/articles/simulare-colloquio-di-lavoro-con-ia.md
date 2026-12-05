---
id: ai-interview-practice
title: Allenarsi al colloquio con l'IA: un mini progetto
seo_title: Simulare un colloquio di lavoro con l'IA
description: Prova il colloquio con un'IA: crea una banca di storie, fai una simulazione a una domanda per volta e controlla le risposte con uno script Python offline.
order: 233
category: workflows
tags: allenamento al colloquio|colloquio simulato|ricerca di lavoro
tagkeys: interview-practice|mock-interview|job-search
flow: Leggi l'annuncio>Scrivi storie vere>Fai una simulazione>Controlla le risposte>Ripeti ad alta voce
glance: Tempo=Circa una serata|Ti servono=Un annuncio e 4 storie vere|Rischio=Risposte imparate a memoria o inventate
anchors: esercitarsi al colloquio con l'IA|colloquio simulato con IA|prompt per simulare un colloquio|esercizio metodo STAR
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Principiante
value: Un prompt da copiare per l'intervistatore simulato e un controllo offline eseguibile che segnala parti STAR mancanti, risposte solo al "noi" e numeri che non puoi dimostrare.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Hai un colloquio tra pochi giorni, nessuno libero per provare e la sensazione che le risposte ti usciranno nell'ordine sbagliato. Puoi **esercitarti a un colloquio di lavoro con l'IA** così: dalle l'annuncio, chiedile di fare l'intervistatore e porre una domanda alla volta, rispondi ad alta voce e solo dopo chiedi un parere. Usa solo storie vere. L'IA è uno sparring partner, non un giudice che stabilisce se verrai assunto.

Questo mini progetto richiede circa una serata. Alla fine avrai una piccola banca di storie, la trascrizione di un colloquio simulato e uno script che controlla le tue risposte scritte.

## Che cosa costruisci

| Pezzo | Che cos'è | Finito quando |
| --- | --- | --- |
| Elenco di domande | Domande ricavate dall'annuncio | Ognuna è collegata a un requisito |
| Banca di storie | Quattro esempi veri della tua vita | Ognuno ha quattro brevi parti |
| Simulazione | Una chat che fa una domanda alla volta | Hai risposto a cinque ad alta voce |
| Controllo | Uno script Python offline | Ogni segnalazione è risolta o spiegata |

Il curriculum è un lavoro a parte. Se va ancora sistemato, fallo prima con la guida al [curriculum con l'IA senza falsità](@guide:ai-resume-builder). Qui ci esercitiamo solo a parlare di ciò che è già vero.

## Passo 1: trasforma l'annuncio in domande

Copia l'annuncio in una nuova chat con questa richiesta:

```text
Questo è un annuncio di lavoro. Elenca le cinque competenze che richiede più chiaramente.
Per ciascuna, cita le parole dell'annuncio e poi proponi una domanda
da colloquio che la metta alla prova. Non inventare requisiti.
```

Confronta tu le citazioni con l'annuncio. Un modello può aggiungere un requisito che suona tipico ma non c'è: è una forma di [allucinazione dell'IA](@guide:hallucination). Aggiungi anche le domande semplici: perché questo ruolo, perché stai lasciando o sei disponibile, e che cosa vorresti chiedere tu.

## Passo 2: scrivi la banca di storie prima di chattare

Molte domande da colloquio chiedono un esempio. Una struttura diffusa è STAR. Il [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) britannico la descrive così:

- **Situation (situazione):** il contesto che hai affrontato.
- **Task (compito):** di che cosa eri responsabile.
- **Action (azione):** i passi specifici che hai compiuto.
- **Result (risultato):** che cosa è successo e che cosa hai imparato.

La stessa pagina suggerisce di abbinare gli esempi alla descrizione del ruolo e di attingere a lavoro, casa o volontariato. L'[ufficio carriere del MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) consiglia di preparare da tre a cinque storie adattabili. Suggerisce anche di dedicare la maggior parte della risposta alle tue azioni, con circa il 60 per cento come riferimento, e di dire "io" per la tua parte.

Scrivi ogni storia come quattro brevi appunti, non come un copione. Se non hai esperienze retribuite, usa un progetto di un corso, un'associazione o una responsabilità in famiglia. Se un risultato non ha un numero, di' a parole che cosa è cambiato. Non inventarne mai uno.

## Passo 3: fai il colloquio simulato

Incolla questo in una nuova chat, poi aggiungi l'annuncio e i tuoi appunti:

```text
Fai l'intervistatore per l'annuncio qui sotto.
Regole:
1. Fai UNA domanda, poi fermati e aspetta la mia risposta.
2. Dopo la risposta, fai una domanda di approfondimento su un punto debole.
3. Non lodare, non riscrivere e non dare voti finché non scrivo FEEDBACK.
4. Non aggiungere mai fatti alla mia esperienza.
5. Dopo cinque domande, dai un parere: cita le mie parole,
   indica che cosa non era chiaro e chiedi che cosa manca.
Annuncio: [incolla]
I miei appunti sulle storie: [incolla, senza nomi]
```

Assegnare un ruolo e dare istruzioni chiare e specifiche segue i [consigli di Anthropic sul prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), e l'idea vale anche per altri assistenti. Qualsiasi assistente di chat può provarci. Se continua a fare tre domande insieme, ripeti la regola 1. Per capire perché la formulazione cambia il comportamento, vedi [come scrivere prompt efficaci](@guide:prompts).

Rispondi ad alta voce con un timer, poi scrivi o detta all'incirca ciò che hai detto. Leggere dallo schermo una risposta levigata allena la capacità sbagliata. Una modalità vocale aiuta, se il tuo strumento ce l'ha, ma controllane a parte le impostazioni sulla privacy.

## Passo 4: controlla le risposte offline

Uno script non può dire se una storia è convincente. Può cogliere lacune meccaniche senza inviare nulla da nessuna parte. Salva questo come `interview_check.py` ed esegui `python3 interview_check.py`. La storia di esempio è **inventata per mostrare il codice**. Sostituiscila con la tua.

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

Stampa:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

La velocità di 130 parole al minuto e il limite di due minuti sono ipotesi per questo esercizio, non standard. Cronometrati una volta e cambiali. La soglia del 40 per cento è volutamente più larga di quella indicata dal MIT, così segnala solo le parti di azione chiaramente povere.

Attenzione: lo schema `[a-z0-9']+` e il controllo su "I" e "we" sono pensati per l'inglese; in italiano le lettere accentate spezzano le parole e "io" e "noi" non vengono riconosciuti, quindi non fidarti del conteggio delle parole, dei controlli su lunghezza e azione o della segnalazione sul "noi".

## Passo 5: chiedi un parere che puoi usare

Scrivi FEEDBACK, poi insisti sui dettagli:

```text
Per ognuna delle mie risposte: cita una frase poco chiara,
di' a quale parte della domanda non ho risposto e fammi
una domanda la cui risposta la renderebbe più forte.
Non scrivere una risposta modello.
```

Chiedere domande invece di una risposta modello lascia tue le parole. Se l'assistente riscrive comunque, confronta riga per riga e cancella ogni affermazione che non gli hai fornito tu.

Prendi con cautela i commenti sul tono o sulla sicurezza. Una chat di testo non ha sentito la tua voce. Registrati con il telefono e ascolta una volta velocità, intercalari e finali che si spengono.

## Passo 6: ripeti in una versione più difficile

Fai un secondo giro con delle modifiche:

1. Togli gli appunti dalla vista.
2. Chiedi all'IA di mescolare l'ordine delle domande.
3. Chiedi una domanda su un errore che hai commesso.
4. Chiedi una domanda a cui non sai rispondere ed esercitati a dirlo con onestà.
5. Concludi facendo le tue due domande sul ruolo.

Per il "non lo so" funziona uno schema semplice: di' che cosa non sai, che cosa sai di vicino all'argomento e come lo scopriresti.

## Proteggi la tua privacy

Rimuovi indirizzo, numero di telefono, numeri di documento e nomi di altre persone prima di incollare. Lascia fuori tutto ciò che il tuo datore di lavoro attuale o precedente considererebbe riservato. In ChatGPT, la [pagina di OpenAI sui controlli dei dati](https://help.openai.com/en/articles/7730893-data-controls-faq) descrive un'impostazione per impedire che le nuove chat vengano usate per l'addestramento e un'opzione di chat temporanea. Altri strumenti funzionano diversamente, quindi controlla ognuno. La [checklist delle impostazioni sulla privacy](@guide:ai-privacy-checklist) e la [checklist per l'uso sicuro dell'IA](@res:safety) coprono il resto.

## Approfondimento

**Chiedi un intervistatore scettico.** Un modello cordiale può accettare risposte vaghe. Digli di chiedere "che cosa hai fatto esattamente?" ogni volta che un'azione non è chiara.

**Confronta due sessioni.** Usa le stesse cinque domande a un giorno di distanza. Annota quali domande di approfondimento ti mettono ancora in difficoltà.

**Esercita la lingua del colloquio.** Se si svolgerà in una seconda lingua, rispondi in quella lingua e chiedi le correzioni dopo il giro, non durante.

**Conosci i limiti.** L'IA non conosce i criteri di valutazione di quel datore di lavoro, e le informazioni pubbliche su un'azienda che riporta possono essere superate o sbagliate. Verificale sulle pagine dell'azienda. Un amico, un mentore o un orientatore possono notare cose che una chat non coglie.

## Punti chiave

- Prima scrivi storie vere, poi lascia che l'IA le interroghi.
- Una domanda alla volta, risposta ad alta voce, parere alla fine.
- Togli i numeri che non puoi dimostrare.
- Fermati prima che le risposte suonino imparate a memoria.

Se la simulazione ha fatto emergere una lacuna nelle competenze, pianificala con la [roadmap di studio di 30 giorni](@guide:ai-learning-roadmap). Per altri schemi di prompt riutilizzabili, vedi il [modello di prompt](@res:prompts).

## Domande frequenti

### L'IA può dirmi se supererò il colloquio?

No. Non conosce gli altri candidati né come decide il datore di lavoro. Usala per trovare le risposte poco chiare.

### È barare esercitarsi con l'IA?

Provare in anticipo è preparazione. Usare un aiuto nascosto durante un colloquio vero è un'altra cosa, quindi segui le regole del datore di lavoro.

### Devo imparare a memoria la risposta migliore?

No. Il National Careers Service consiglia di parlare in modo naturale, e il MIT sconsiglia i copioni imparati a memoria. Ricorda i punti, non le frasi.

### E se ho poca esperienza di lavoro?

Usa esempi veri dallo studio, dal volontariato o da casa, e di' chiaramente da dove vengono.
