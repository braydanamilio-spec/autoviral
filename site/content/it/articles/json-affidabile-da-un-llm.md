---
id: structured-output
title: Come ottenere JSON affidabile da un LLM
description: Usa l'output strutturato vincolato da uno schema, poi valida nel codice. Un validatore Python eseguibile con nuovi tentativi e i casi di errore.
date: 2027-01-18
publish_at: 2027-01-18T08:00
order: 204
category: prompting
tags: output strutturato|JSON|prompting
tagkeys: structured-output|json|prompting
flow: Definisci uno schema>Usa l'output strutturato>Controlla il motivo di stop>Valida nel codice>Riprova con l'errore
glance: Opzione migliore=schema imposto dall'API|Serve ancora=controlli nel tuo codice|Da sorvegliare=rifiuti e risposte tagliate
anchors: output strutturato LLM|ottenere JSON da un LLM|JSON schema LLM|IA che restituisce JSON
sources: Claude: output strutturati|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: output strutturati|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: output strutturato|https://aistudio.google.com/docs/structured-output;;Python: modulo json|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Intermedio
value: Un validatore testato basato sulla libreria standard con un ciclo di nuovi tentativi che rifiuta input accettati da Python per impostazione predefinita, più una tabella da sintomo a soluzione.
format: troubleshooting
opening: answer-first
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Per ottenere JSON affidabile da un LLM, fai tre cose. Primo, usa la funzione di **output strutturato** del tuo fornitore con un JSON Schema, non solo la frase «rispondi in JSON». Secondo, controlla perché la risposta si è fermata. Terzo, **valida il risultato nel tuo codice** e riprova un numero limitato di volte, rimandando l'errore esatto. Uno schema fissa la forma della risposta. Non dimostra che i valori siano giusti.

## Perché «per favore restituisci JSON» si rompe

Un prompt è una richiesta, non un vincolo. La risposta può sembrare a posto in una finestra di chat e comunque far andare in crash il tuo parser. Sintomi tipici e rimedi:

| Sintomo | Causa probabile | Rimedio |
| --- | --- | --- |
| Testo prima del JSON | Il modello sta facendo conversazione | Output strutturato; altrimenti rifiuta e riprova |
| JSON racchiuso in un blocco di codice | Abitudine di formattazione da chat | Togli solo i delimitatori esterni del blocco di codice |
| Si interrompe a metà | Limite dei token di output | Controlla il motivo di stop, alza il limite |
| Un numero arriva come stringa | Tipo mai specificato | Metti i tipi nello schema e controllali |
| Categoria inventata | Campo aperto | Usa `enum` |
| Forma valida, valore sbagliato | Il modello ha tirato a indovinare | Controlli di business, revisione umana |

Le prime righe sono problemi di formato. L'ultima è un problema di [allucinazione](@guide:hallucination), e nessun parser può risolverlo.

## Tre livelli di controllo

**Livello 1: solo il prompt.** Descrivi i campi, dai un esempio e chiedi di restituire solo l'oggetto. Funziona ovunque, anche in un'app di chat, ma non garantisce nulla. [Scrivere prompt più chiari](@guide:prompts) aiuta, e il [Prompt Builder](/it/apps/prompt-builder/) è un posto per preparare l'istruzione.

**Livello 2: modalità JSON.** Alcune API offrono una modalità che produce JSON valido senza imporre il tuo schema. La [guida di OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) traccia questa linea: sia la modalità JSON sia gli Structured Outputs danno JSON valido, ma solo i secondi seguono il tuo schema, e consiglia gli Structured Outputs ogni volta che è possibile.

**Livello 3: output vincolato da uno schema.** Invii un JSON Schema insieme alla richiesta. È l'opzione da usare come scelta predefinita.

## Come lo chiama ogni fornitore

I nomi qui sotto sono stati letti sulle pagine ufficiali il 2026-12-05. Cambiano, quindi apri la pagina prima di copiare.

| Fornitore | Dove va lo schema | Da sapere |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, tipo `json_schema` | Gli oggetti richiedono `additionalProperties: false`; i limiti numerici e di lunghezza delle stringhe non sono supportati nello schema grezzo |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, tipo `json_schema`, `strict: true` | Rifiuti e risposte incomplete vanno gestiti separatamente |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` con `mime_type: application/json` e `schema` | Solo un sottoinsieme di JSON Schema; alcune parole chiave non vengono imposte |

Ognuno supporta un **sottoinsieme** di JSON Schema, e i sottoinsiemi differiscono. Per la Claude API, gli helper degli SDK possono rimuovere i vincoli non supportati da ciò che viene inviato e continuare a validare quelli originali; con uno schema grezzo, una funzione non supportata restituisce un errore 400.

Se il modello deve chiamare una tua funzione invece di risponderti, usa le chiamate a strumenti. È il caso tipico nelle configurazioni con [agenti IA](@guide:agents) e [MCP](@guide:mcp).

## Progetta uno schema che il modello possa compilare

- Dai ai campi nomi che dicano cosa sono: `delivery_date`, non `d1`.
- Usa `enum` per le scelte chiuse. Aggiungi un valore `other` o `unknown` così il modello non è costretto a mentire.
- Consenti `null` per le informazioni che possono mancare nell'input.
- Tieni l'annidamento poco profondo. La pagina di Gemini avverte che schemi molto grandi o annidati in profondità possono essere rifiutati.
- Aggiungi testo in `description` dove un campo è ambiguo.

Metti le regole del compito nel prompt di sistema e la forma nello schema. Non mantenere due descrizioni diverse degli stessi campi.

## Validare e riprovare (eseguibile)

Questo script richiede solo Python 3.9 o successivo. Non usa rete né chiavi. Un modello finto restituisce tre risposte fisse: una con chiacchiere, una con un tipo sbagliato, una racchiusa in un blocco di codice ma corretta.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Salvalo come `check_json.py` ed esegui `python3 check_json.py`. L'output della nostra esecuzione del 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Questo testa il validatore e il ciclo, non un modello. Per usarlo davvero, sostituisci la lambda con una funzione che chiama il tuo fornitore e restituisce `(text, stop_reason)`. Le stringhe `refusal` e `max_tokens` per il motivo di stop sono quelle usate da Claude; riporta a queste i valori degli altri fornitori.

Con una risposta tagliata, un nuovo tentativo con lo stesso limite probabilmente fallirà di nuovo. Alza il limite di output dentro la tua funzione `ask`. Vedi [cosa sono i token](@guide:tokens) per capire come si contano i limiti.

## Insidie che sopravvivono allo schema

**Rifiuti e troncamenti.** La [pagina di Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) dice che un rifiuto restituisce lo stato 200 con `stop_reason: "refusal"`, e il testo potrebbe non rispettare lo schema. Uno stop `max_tokens` può lasciarlo incompleto. OpenAI descrive un campo `refusal` e uno stato `incomplete`.

**Maiuscole negli enum.** La stessa pagina di Claude dice che le maiuscole delle stringhe `enum` e `const` non sono garantite. Lì confronta senza distinguere maiuscole e minuscole, poi riporta al valore canonico. L'esempio sopra è volutamente rigido.

**Python è permissivo.** Secondo la [documentazione del modulo json](https://docs.python.org/3/library/json.html), `json.loads` accetta `NaN` e `Infinity` e conserva solo l'ultimo valore di una chiave ripetuta. I due hook nello script rifiutano entrambi. Un letterale enorme come `1e999` viene comunque letto come infinito, e un intero di 400 cifre viene accettato ma è troppo grande per essere convertito in float, da cui il limite superiore su `price` (imposta il tuo).

**`True` è un intero in Python.** `isinstance(True, int)` è vero, quindi lo script usa `type(...) is int`.

**Input non attendibile.** Un JSON valido estratto da un'email può comunque portare i valori di un attaccante. Leggi la [difesa dalla prompt injection](@guide:prompt-injection) prima di agire automaticamente su di esso.

**Quando questo non vale:** se la risposta la legge una persona, il testo semplice è di solito migliore. Se l'output è prosa lunga, infilarla tutta in un'unica stringa JSON aggiunge rischi di escaping e poco valore. E se una regola o un'espressione regolare può estrarre il campo esattamente, forse non ti serve affatto un modello.

## Approfondimento

La decodifica vincolata limita quali token il modello può produrre, così l'output rientra in una grammatica costruita dal tuo schema. Anthropic documenta conseguenze da mettere in conto: il primo uso di uno schema aggiunge latenza di compilazione, le grammatiche compilate restano in cache per 24 ore dall'ultimo utilizzo e gli schemi complessi possono essere rifiutati con un errore 400. Campi facoltativi e tipi unione aggiungono complessità.

Anche l'ordine può contare. Sulla Claude API le proprietà obbligatorie vengono emesse per prime, poi quelle facoltative. Non dipendere dall'ordine delle chiavi nel tuo parser.

Lo schema JSON stesso può essere messo in cache separatamente dai tuoi messaggi, quindi non inserire dati personali o segreti nei nomi delle proprietà o nei valori degli enum.

Infine, misura sui tuoi dati. Tieni un file di input reali con gli output attesi, eseguilo dopo ogni modifica a prompt, schema o modello e conta separatamente due numeri: le risposte che non superano la validazione e quelle che la superano ma sono sbagliate.

## Domande frequenti

### L'output strutturato garantisce risposte corrette?

No. Vincola la forma. Anche la documentazione di Gemini consiglia di validare sempre i valori nella tua applicazione.

### Posso ottenere JSON da un'app di chat senza API?

Puoi chiederlo con un elenco di campi e un esempio. Tratta il risultato come non verificato e passalo in un parser prima di usarlo.

### Il mio codice dovrebbe riparare automaticamente il JSON rotto?

Con cautela. Togliere i delimitatori esterni del blocco di codice è a basso rischio. Indovinare le parentesi mancanti può trasformare una risposta troncata in dati sbagliati che sembrano completi. Meglio riprovare.

### Quanti nuovi tentativi devo consentire?

Scegli un numero piccolo e fisso; l'esempio ne usa tre. Se continua a fallire, registra l'input e passalo a una persona, perché probabilmente lo schema o il prompt vanno sistemati.
