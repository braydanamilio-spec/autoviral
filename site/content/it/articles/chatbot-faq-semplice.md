---
title: Un semplice chatbot FAQ per un negozio, con passaggio umano
seo_title: Chatbot FAQ: costruiscine uno semplice per il negozio
description: Crea un semplice chatbot FAQ in puro Python per un negozio o un sito: risposte approvate, passaggio chiaro a una persona, test e limiti onesti.
tags: chatbot|piccole imprese|Python
tagkeys: chatbot|small-business|python
flow: Raccogli le domande>Definisci il passaggio>Esegui il codice>Mettilo in crisi>Pubblica
glance: Richiede=la libreria standard di Python|Risponde=solo con testo approvato|Se in dubbio=chiede o passa a una persona
anchors: chatbot FAQ|chatbot semplice per sito web|chatbot assistenza clienti per piccoli negozi|passaggio del chatbot a un operatore
level: Principiante
value: Un abbinatore eseguibile con test, compresi i casi di parità e di passaggio, più un resoconto onesto di dove l'abbinamento per parole chiave fallisce.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T08:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un cliente scrive di notte per chiedere se spedisci, e nessuno risponde fino al mattino. Per un piccolo negozio, un semplice **chatbot FAQ** può coprire questo caso: contiene un breve elenco di risposte approvate, abbina la domanda a una di esse e passa tutto il resto a una persona. Non ha bisogno di un modello linguistico e non può inventare una politica di reso, perché ripete solo il testo che hai scritto tu.

Qui sotto ne costruisci uno in puro Python, lo testi e decidi come metterlo davanti ai clienti.

## Scegli il tipo di bot

| Tipo | Come risponde | Rischio principale |
| --- | --- | --- |
| Pulsanti di menu | Il cliente tocca una scelta | Non gestisce il testo libero |
| Abbinatore per parole chiave (questo progetto) | Trova la risposta approvata più vicina | Fraintende formulazioni insolite |
| Modello linguistico sui tuoi documenti | Scrive una frase nuova | Può affermare cose non vere |

Inizia con il più semplice che copra le tue domande frequenti. Se in seguito aggiungi un modello, leggi prima [perché l'IA inventa le cose](@guide:hallucination).

## Passo 1: raccogli domande vere

Esamina i messaggi che ti è consentito usare e raggruppali. Rimuovi nomi, numeri di telefono e indirizzi. Orari di apertura, consegne, resi e pagamenti sono gruppi tipici, ma usa ciò che chiedono i tuoi clienti.

Per ogni gruppo scrivi una risposta approvata dal titolare. Tienila breve e mettici i fatti. Tutto ciò che cambia spesso, come giacenze o stato dell'ordine, non deve essere una risposta fissa.

## Passo 2: decidi cosa va a una persona

Scrivi questo elenco prima di qualsiasi codice:

- contestazioni sul denaro e rimborsi;
- merce danneggiata o mancante;
- rabbia o reclami;
- tutto ciò che riguarda salute, sicurezza o questioni legali;
- un cliente che chiede di parlare con una persona;
- qualsiasi domanda che il bot non riesce ad abbinare con chiarezza.

Il passaggio deve arrivare a qualcuno. Di' quando ci si può aspettare una risposta e controlla la coda.

## Passo 3: esegui il codice

Salva questo come `faq_bot.py` ed esegui `python3 faq_bot.py`. Usa solo la libreria standard. Il negozio e le sue regole sono inventati.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

La funzione `words` converte il messaggio in minuscolo e rimuove gli accenti con il modulo [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) di Python. `reply` cerca prima le parole che richiedono il passaggio. Altrimenti conta le parole chiave in comune e risponde solo quando un argomento vince. Una parità o zero corrispondenze danno "unsure" (incerto). In questo script "unsure" invia soltanto un messaggio, quindi la tua versione reale dovrebbe anche mettere quella conversazione nella coda del personale. Le parole di passaggio corrispondono in modo esatto: "refunds" non corrisponde a "refund" finché non la aggiungi.

## Passo 4: mettilo in crisi di proposito

Gli otto test mostrano solo che questi otto messaggi si comportano come previsto. Non dicono nulla su quanto spesso il bot abbia ragione con clienti veri. Prova refusi, due domande in un messaggio, gergo e negazioni come "I do not want to return it". Quest'ultima riceverà comunque la risposta sui resi, perché contare le parole ignora il significato.

Ogni volta che trovi un errore, aggiungi il messaggio a `TESTS`, poi cambia le parole chiave finché tutti i test passano di nuovo. È la stessa abitudine di [un piccolo set di valutazione](@guide:llm-eval). Rivedi regolarmente i messaggi non abbinati: mostrano quali risposte mancano.

Resisti alla tentazione di aggiungere come parole chiave termini molto comuni come "the" o "you". Alzano il punteggio dell'argomento sbagliato.

## Passo 5: mettilo davanti ai clienti

Lo script non ha una finestra di chat. Le strade comuni sono le funzioni di risposta automatica della piattaforma su cui i clienti ti scrivono già, un servizio di widget chat o un tuo piccolo servizio web che chiama `reply`. Controlla cosa consente la tua piattaforma e cosa dicono le sue regole prima di collegare qualsiasi cosa. Se lo colleghi da te, [che cos'è un'API](@guide:what-is-api) e [verificare i webhook](@guide:webhook) sono le prossime cose da imparare.

Qualunque strada tu scelga:

- di' all'inizio che si tratta di un assistente automatico;
- offri un modo visibile per raggiungere una persona;
- non chiedere in chat password, numeri di carta o documenti d'identità;
- conserva solo i messaggi che ti servono e limita chi può leggerli.

Sulla trasparenza, l'[articolo 50 dell'AI Act dell'UE](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) dice che i fornitori devono progettare i sistemi di IA che interagiscono direttamente con le persone in modo che queste siano informate di avere a che fare con un sistema di IA, a meno che sia evidente. Se un abbinatore basato su regole conti come sistema di IA, e quali norme si applichino dove vendi, sono domande a cui questa guida non risponde. Dire ai clienti che è automatico è comunque un'impostazione sensata, e questa non è consulenza legale.

## Se in seguito aggiungi un modello linguistico

Un modello gestisce meglio le formulazioni diverse, ma porta nuovi modi di fallire. La guida di Anthropic per [ridurre le allucinazioni](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) suggerisce di permettere esplicitamente al modello di dire che non sa. OWASP descrive la [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), in cui un input modifica il comportamento del modello in modi non voluti, e dice che non è chiaro se esista una prevenzione infallibile. Le sue mitigazioni includono limitare i privilegi del modello e richiedere l'approvazione umana per le azioni ad alto rischio.

Un progetto prudente mantiene le tue risposte approvate come unica fonte, lascia che il modello scelga tra di esse invece di scrivere liberamente e non gli permette mai di emettere rimborsi o modificare ordini. Per approfondire, vedi [limitare la prompt injection](@guide:prompt-injection).

## Approfondimento

Abbinare per significato invece che per parole esatte è possibile con gli [embedding](@guide:embeddings). Rispondere a partire da documenti più lunghi porta al [recupero di informazioni, costruito passo dopo passo](@guide:rag-hands-on-tutorial). Prima di entrambi, controlla che la versione semplice stia davvero fallendo: te lo dice il registro dei messaggi non abbinati. Per altri punti in cui l'IA può aiutare un negozio, vedi [strumenti IA per piccole imprese](@guide:ai-for-small-business).

## Tienilo corretto

Affida a una persona la responsabilità delle risposte. Quando cambia una regola di prezzo, un corriere o il calendario delle festività, aggiorna il bot lo stesso giorno e riesegui i test. Una risposta automatica sbagliata può costare più di una in ritardo. Tieni un modo semplice per spegnere il bot.

## Domande frequenti

### Devo pagare per un modello di IA?

Non per questa versione. L'abbinatore gira senza modello e senza rete. Hosting e piattaforme di chat hanno i propri termini.

### Può controllare lo stato di un ordine?

Non così com'è scritto. Servono un collegamento al tuo sistema degli ordini e un modo per confermare chi sta chiedendo, quindi all'inizio passalo a una persona.

### Con quante risposte dovrebbe partire?

Solo le domande che ricevi spesso e a cui puoi rispondere ogni volta allo stesso modo. Un elenco breve e corretto è più facile da mantenere.

### E se corrispondono due argomenti?

Il codice risponde che non è sicuro ed elenca gli argomenti. Tirare a indovinare tra due risposte è peggio che chiedere di nuovo.
