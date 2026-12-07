---
id: ai-privacy-checklist
title: Checklist di riservatezza per l'IA: controllo in 10 minuti
description: Checklist delle impostazioni privacy per ChatGPT, Claude e Gemini. Controlla addestramento, memoria, cronologia e condivisione in dieci minuti.
date: 2027-01-15
publish_at: 2027-01-15T08:00
order: 126
category: basics
tags: privacy|impostazioni|sicurezza
tagkeys: privacy|settings|safety
flow: Apri le impostazioni>Controlla l'addestramento>Rivedi la memoria>Pulisci la cronologia>Stabilisci le abitudini
glance: Tempo necessario=Circa dieci minuti|Copre=ChatGPT, Claude, Gemini|Idea chiave=Impostazioni più abitudini
anchors: checklist impostazioni privacy IA|impostazioni privacy IA|impostazioni privacy ChatGPT|checklist privacy IA
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Claude Privacy Center: Is my data used for model training?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Google Gemini Help: Gemini Apps Activity|https://support.google.com/gemini/answer/13278892;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: Principiante
verified: 2026-12-02
value: Uno script di oscuramento locale da copiare e una tabella verde/giallo/rosso per classificare i dati, basati su dettagli delle impostazioni che abbiamo riverificato sulle pagine di assistenza dei fornitori il 2026-12-02.
format: checklist
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Il mito: "Ho disattivato l'addestramento, quindi le mie chat sono private". Disattivare il miglioramento del modello cambia come possono essere usate le conversazioni future. Non cancella le chat salvate, non le nasconde a ogni sistema e non protegge un account in cui qualcun altro può accedere. Questa **checklist delle impostazioni privacy dell'IA** è un controllo di dieci minuti per gli account che hai già, raggruppato in modo da spuntare le voci. Nomi dei menu e valori predefiniti cambiano, quindi considera i passi come termini di ricerca e conferma ognuno sulla pagina di assistenza attuale del fornitore.

Nessuna impostazione rende priva di rischi la condivisione di dati sensibili. La mossa migliore per la privacy resta non incollare qualcosa che non potresti permetterti di veder trapelare. La nostra guida [usare l'IA in sicurezza](@guide:safety) e l'articolo [ChatGPT è sicuro?](@guide:is-chatgpt-safe) trattano questa mentalità.

## La checklist

Imposta un timer e passa in rassegna ogni gruppo per ogni assistente che usi.

### Gruppo 1: Account

- [ ] So se questo è un account personale, di lavoro o scolastico. I piani business ed enterprise sono spesso regolati da condizioni separate e un amministratore può controllare alcune impostazioni.
- [ ] L'account ha una password robusta e unica e la verifica in due passaggi.
- [ ] Ho rimosso i link condivisi che non mi servono più.
- [ ] Ho rivisto app collegate, plugin ed estensioni del browser e ho rimosso quelli che non uso.

### Gruppo 2: Addestramento e memoria

- [ ] Ho trovato l'impostazione sull'addestramento o su "migliora il modello" e ho scelto consapevolmente.
- [ ] Ho trovato l'impostazione della memoria e ho deciso se voglio la personalizzazione tra una chat e l'altra.
- [ ] So quale modalità di chat è temporanea o in incognito e la uso per le domande sensibili occasionali.

### Gruppo 3: Cronologia

- [ ] Ho deciso quanto devono restare le chat e ho impostato la cancellazione automatica dove il prodotto la offre.
- [ ] Ho cancellato le vecchie chat che contengono dati personali.
- [ ] Capisco che cancellare una chat la rimuove dalla mia vista, non necessariamente ovunque nello stesso momento.

### Gruppo 4: Abitudini

- [ ] Ho scritto la mia lista di cose da non incollare: password, numeri di carte e documenti, dati sanitari e tutto ciò che sono tenuto a proteggere.
- [ ] Oscuro nomi, indirizzi e numeri di conto prima di incollare (script qui sotto).
- [ ] Incollo solo il paragrafo che serve, non l'intero file.
- [ ] Ho impostato un promemoria per ripetere il controllo tra qualche mese.

## Dove si trovano le impostazioni, per assistente

I nomi vengono dalle pagine di assistenza dei fornitori al momento della scrittura, ma sono già stati rinominati in passato.

| Assistente | Dove guardare | Cosa dice la pagina di assistenza | Fonte |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | Negli spazi di lavoro personali Free, Plus e Pro la condivisione per migliorare il modello è attiva per impostazione predefinita; disattiva "Improve the model for everyone" e mantieni la cronologia. La memoria è un controllo separato. Le chat temporanee non entrano in cronologia, ricordi e miglioramento del modello, ma possono essere conservate fino a 30 giorni per sicurezza. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Privacy settings | Nei piani consumer (Free, Pro, Max) scegli se chat e sessioni di programmazione possono migliorare Claude (chiamato Model Improvement). Le chat in incognito non vengono usate nemmeno se l'opzione è attiva. Le conversazioni segnalate possono comunque essere usate per attività di sicurezza. Claude for Work e l'API hanno condizioni separate. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | Controlla se le conversazioni vengono salvate nel tuo account Google. I valori predefiniti dipendono da account e regione. Se disattivata, le conversazioni possono comunque essere conservate per un periodo limitato. Esistono la cancellazione automatica e "disattiva ed elimina". Gli account di lavoro e scuola possono non consentire modifiche. | [Google](https://support.google.com/gemini/answer/13278892) |

## Cosa fa e non fa ogni controllo

| Controllo | Cosa fa di solito | Cosa non fa |
| --- | --- | --- |
| Esclusione dall'addestramento | Impedisce che le chat future siano usate per migliorare i modelli | Rimuovere dati già usati o conservati |
| Memoria disattivata | Ferma la personalizzazione tra chat | Cancellare da sola le chat passate |
| Chat temporanea o in incognito | Salta memoria e uso per l'addestramento | Rendere il contenuto invisibile a ogni sistema |
| Cancellare una chat | La rimuove dalla tua vista e cronologia | Garantire la cancellazione immediata ovunque |
| Sicurezza forte dell'account | Protegge da chi accede fingendosi te | Controllare cosa fa il fornitore con i dati |

## Approfondimento: prima classifica, poi ripulisci

Le impostazioni aiutano solo se sai cosa stai proteggendo. Una regola a tre colori fa decidere in pochi secondi.

| Colore | Esempi | Regola |
| --- | --- | --- |
| Verde | Testo pubblico, i tuoi scritti già pubblicati | Incolla liberamente |
| Giallo | Note interne, nomi, bozze, tutto ciò che riguarda i clienti | Oscura, usa la modalità temporanea o un account di lavoro approvato |
| Rosso | Password, numeri di carte e documenti, dati sanitari, dati regolamentati o protetti da contratto | Mai incollare in una chat consumer |

Questo script Python maschera gli schemi più evidenti sul tuo computer prima che tu incolli. Salvalo come `scrub.py` ed esegui `python3 scrub.py < draft.txt`.

```python
import re, sys

# Order matters: card numbers first, so the phone pattern does not eat them.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

Non intercetta nomi, indirizzi stradali o segreti in testo libero, quindi leggi il risultato prima di incollare. È una rete di sicurezza, non una garanzia.

Dettagli che sorprendono, dalle pagine dei fornitori qui sopra, controllati il 2026-12-02 (le condizioni cambiano):

- **Temporanea non significa conservazione zero.** OpenAI dice che le chat temporanee possono essere conservate fino a 30 giorni per sicurezza, anche se non sono usate per migliorare i modelli.
- **I pulsanti di feedback possono copiare un'intera conversazione.** La pagina di Anthropic dice che pollice su o giù conserva la conversazione relativa fino a cinque anni.
- **Salvare una chat temporanea ne cambia lo stato.** OpenAI fa notare che una chat temporanea salvata segue le tue impostazioni normali.
- **Il contenuto incollato può portare istruzioni.** Testo nascosto in documenti o pagine web può pilotare un assistente, un rischio chiamato prompt injection. Controlla anche le risposte; la [guida alle allucinazioni](@guide:hallucination) mostra come, e ciò che hai scritto prima resta nel contesto della conversazione ([guida alla finestra di contesto](@guide:context)).

Se usi l'IA al lavoro, segui prima la policy del tuo datore di lavoro. Per prompt che evitano del tutto i dettagli privati, vedi la [guida al prompting](@guide:prompts) e la [guida al prompt engineering](@guide:prompt-engineering-guide). L'articolo sui migliori strumenti IA gratuiti indica cosa di solito si cede nei piani gratuiti. Il [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) è un riferimento neutrale per ragionare sul rischio.

**Quando questo non vale:** Su un account di lavoro o scolastico gestito, la policy e il contratto del tuo amministratore prevalgono sugli interruttori personali, quindi chiedi prima all'amministratore. E nessuna impostazione aiuta se qualcun altro entra nel tuo account: la verifica in due passaggi viene per prima.

## Fai ora il tuo controllo

Stampa o salva la [checklist di sicurezza](@res:safety) gratuita, apri le impostazioni di ogni assistente e spunta i gruppi mentre il timer corre.

## Punti chiave

- La privacy ha due metà: le impostazioni del fornitore e ciò che scegli di incollare.
- Cerca in ogni assistente l'impostazione sull'addestramento, la memoria, la cronologia e la modalità di chat temporanea.
- Escludersi dall'addestramento riguarda l'uso futuro e non cancella tutto.
- Il tipo di account conta: quelli di lavoro e scuola seguono regole diverse.
- Oscura i dati personali prima di incollare e rivedi le impostazioni ogni pochi mesi.

## Domande frequenti

### Come impedisco a ChatGPT di addestrarsi sulle mie chat?
Nelle impostazioni Data controls di ChatGPT disattiva l'opzione sul migliorare il modello per tutti. Anche le chat temporanee sono descritte come non usate per l'addestramento. Controlla la pagina di assistenza attuale di OpenAI, perché i nomi dei menu cambiano.

### Disattivare l'addestramento cancella le conversazioni passate?
No. In genere riguarda come vengono usate le conversazioni future, e le chat salvate restano finché non le cancelli. La cancellazione è un passo separato.

### Una chat in incognito o temporanea è del tutto privata?
No. Queste modalità di solito saltano memoria e uso per migliorare il modello, ma i fornitori possono comunque elaborare la conversazione per rispondere e possono applicarsi regole di revisione per la sicurezza. Non considerarle un permesso per incollare segreti.

### Gli account IA di lavoro o scuola sono diversi?
Spesso sì. I piani business ed education hanno di frequente condizioni sui dati separate, e gli amministratori possono controllare le impostazioni. Chiedi al team IT o leggi la documentazione del piano.

### Cosa non devo mai incollare in una chat IA?
Password, numeri di conti finanziari, numeri di documenti d'identità, dati riservati dei clienti e tutto ciò che sei tenuto per legge o per contratto a proteggere. Nel dubbio, oscura o lascia fuori.
