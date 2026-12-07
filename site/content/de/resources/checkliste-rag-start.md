---
id: rag
title: Baue ein winziges RAG auf deinen eigenen Dokumenten und teste es
description: Baue in etwa 25 Zeilen Python ein winziges RAG, lass einen Testsatz mit 17 Fragen laufen und sieh, wo das Retrieval scheitert: 11 von 12 wörtlichen Fragen treffen, 0 von 5 Umformulierungen.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: RAG | Retrieval | Testsatz | Chunking | Embeddings | Evaluation
value: Ein lauffähiger Retriever in 25 Zeilen, ein Testsatz mit 17 Fragen samt unseren echten Ergebnissen und eine Methode, Retrieval-Fehler von Generierungsfehlern zu unterscheiden.
image: /img/resources/rag-starter-checklist.svg
image_alt: Ablauf von Dokumenten über Chunks und Index zu den Top-Treffern, mit Testergebnissen von 11 von 12 bei wörtlichen und 0 von 5 bei umformulierten Fragen.
---

Wir haben ein kleines RAG über drei kurze Dokumente gebaut und ihm 17 Fragen gestellt. Bei 12 Fragen, die die Wörter der Dokumente wiederverwendeten, stand der richtige Chunk 11-mal auf Platz 1. Bei 5 Fragen, die dasselbe mit anderen Worten sagten, stand er **0-mal** auf Platz 1. Diese Lücke ist die eigentliche Lehre aus RAG: Die Pipeline ist einfach, und erst der Testsatz verrät dir, ob sie funktioniert.

![Winzige RAG-Pipeline und unsere Testergebnisse|Dokumente, Chunks, Index, Top-Treffer und das Ergebnis der 17 Fragen](/img/resources/rag-starter-checklist.svg)

Das ist ein Mini-Projekt. Du baust den Retriever, schreibst einen Testsatz, liest die Ergebnisse und entscheidest, was du änderst. Wenn du zuerst das Konzept lesen willst, lies [RAG für Einsteiger](@guide:rag). Für ein vollständiges Tutorial mit Handbuch siehe [das Schritt-für-Schritt-RAG-Tutorial](@guide:rag-hands-on-tutorial).

## Warum mit einer winzigen Version anfangen

RAG heißt: Bevor das Modell antwortet, sucht dein Code den passendsten Text heraus und legt ihn in den Prompt. Die meisten Fehler passieren bei dieser Suche, nicht im Modell. Mit einer winzigen Version kannst du beobachten, wie die Suche scheitert, und zwar an Daten, die klein genug sind, um sie selbst zu lesen.

**Unser Dokumentenset.** Die drei ursprünglichen Checklisten dieser Ressourcenfamilie (RAG, Kontextfenster, Prompt Caching) in dem Zustand vor dieser Überarbeitung. Nach dem Teilen an den `##`-Überschriften und dem Verwerfen von Abschnitten unter 8 Wörtern hatten wir **16 Chunks** und etwa 450 inhaltliche Wörter. Das ist wenig, aber es ist echter Text mit echten Überschneidungen zwischen den Themen (alle drei erwähnen „prompt“, „question“ und „answer“), und genau das macht das Retrieval schwierig.

## Schritt 1: Entscheide, ob du überhaupt RAG brauchst

- **Das Material ist zu groß, um es in jeden Prompt einzufügen.** Warum: Einfügen ist einfacher und oft besser. So prüfst du es: Zähle die Tokens (etwa 100 Tokens pro 75 englische Wörter, laut dem [Hilfeartikel von OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Passt alles mit Platz für die Antwort in das Fenster deines Modells, füge es einfach ein und hör auf. Siehe [Prompting, RAG oder Fine-Tuning](@res:choose-approach).
- **Ein kleiner, echter Anwendungsfall.** Warum: „Chat mit allen unseren Dokumenten“ lässt sich nicht testen. So prüfst du es: Du kannst 20 Fragen dazu schreiben.
- **Wer welche Dokumente sehen darf.** Warum: Das Retrieval ignoriert Berechtigungen, solange du sie nicht einbaust. So prüfst du es: Wähle zwei Nutzer mit unterschiedlichen Rechten und prüfe, dass ein Chunk aus einer geschützten Datei nie im Prompt des anderen Nutzers landet.

## Schritt 2: Vorbereiten und teilen

Zuerst aufräumen: Menüs, Dubletten und alte Versionen entfernen. Dann an Überschriften und Absätzen teilen, bei langen Abschnitten mit etwas Überlappung. Jeder Chunk behält Dateiname und Überschrift, damit eine Antwort ihn zitieren kann. Unser Skript erledigt das in wenigen Zeilen.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Wir haben das am 2026-12-02 mit Python 3 ausgeführt. Es bewertet Chunks nach gemeinsamen Wörtern, gewichtet nach ihrer Seltenheit (eine Bewertung im TF-IDF-Stil). Es verwendet **keine Embeddings**, ist also ein Stichwort-Retriever. Das ist Absicht: Es ist die Basislinie, die ein Embedding-Modell schlagen muss.

## Schritt 3: Embeddings erzeugen und speichern (die echte Version)

In einem produktiven RAG ersetzt du `score` hierdurch: Du erzeugst für jeden Chunk einmal ein Embedding mit einem einzigen Embedding-Modell, speicherst die Vektoren in einem Index, erzeugst für jede Frage ein Embedding mit **demselben Modell** und nimmst die nächstgelegenen Chunks. Wer zwei Modelle mischt, erhält bedeutungslose Abstände. So prüfst du es: Speichere den Modellnamen neben dem Index und verweigere Abfragen mit einem anderen Modell.

## Schritt 4: Aus den Passagen antworten

Schicke die besten 3 bis 5 Chunks mit strengen Anweisungen an das Modell. Nutze die Hybridsuche (Stichwörter plus Vektoren), wenn exakte Begriffe wie Produktcodes wichtig sind. Der Prompt:

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

So prüfst du es: Stelle eine Frage, deren Antwort nicht in deinen Dokumenten steht. Die richtige Antwort lautet „Ich konnte es nicht finden“. Antwortet das Modell trotzdem, verschärfe zuerst den Prompt, bevor du irgendetwas anderes anfasst.

## Schritt 5: Der Testsatz und unsere Ergebnisse

Schreibe 20 Fragen mit bekannter Antwort und bekannter Quelle. Wir haben 17 geschrieben: 12, die die Wörter der Dokumente wiederverwenden, und 5 Umformulierungen. Für jede haben wir den Rang des richtigen Chunks festgehalten.

| Fragenset | Fragen | Richtiger Chunk auf Platz 1 | Richtiger Chunk in den Top 3 |
| --- | --- | --- | --- |
| Wörtlich (verwendet Wörter aus den Dokumenten) | 12 | 11 | 12 |
| Umformuliert (gleiche Bedeutung, andere Wörter) | 5 | 0 | 1 |

Vier der Umformulierungen und wo sie gelandet sind:

| Frage | Richtiger Chunk | Erreichter Rang (von 16) |
| --- | --- | --- |
| Which things get billed against my token budget? | What fills the window | 6 |
| My bill did not drop after the change, what now? | Verify (caching) | 12 |
| How do I stop the bot from making things up? | Prompt for the generation step | 16 |
| Is it safe to ship this to customers? | Launch | 15 |

Rang 16 von 16: Der richtige Chunk kam zuletzt. Das sind **Retrieval-Probleme**: Die richtige Passage hat das Modell nie erreicht, deshalb kann keine Prompt-Änderung sie beheben. Markiere jeden Fehlschlag als Retrieval (falsche Chunks) oder Generierung (richtige Chunks, schlechte Antwort). Die Lösung hängt davon ab, welches von beiden vorliegt.

**Einschränkung:** Wir haben die 12 wörtlichen Fragen geschrieben, nachdem wir die Chunks gelesen hatten, deshalb ist dieses Ergebnis zu optimistisch. Echte Nutzer klingen eher wie die Umformulierungen.

## Schritt 6: Ändere immer nur eine Sache

Die nächsten Experimente, in dieser Reihenfolge, jeweils mit denselben 17 Fragen wiederholt:

1. Ersetze die Stichwortbewertung durch Embeddings. Die Umformulierungen sollten besser werden.
2. Ergänze die Hybridsuche, damit exakte Begriffe weiterhin treffen.
3. Probiere Chunk-Größen aus. Zu klein verliert Kontext, zu groß verwässert den Treffer.
4. Ergänze einen Re-Ranker über den Top 10, der die besten 3 auswählt.
5. Erst danach den Prompt bearbeiten.

Hilft eine Änderung bei einem Set und schadet beim anderen, behalte die alte Einstellung. Wenn du zwei Dinge gleichzeitig änderst, weißt du nicht, welches gewirkt hat.

## Vor dem Start

Zeige den Nutzern die Quellen, gib ihnen eine Möglichkeit, eine schlechte Antwort zu melden, entferne alte Dokumentversionen oder kennzeichne sie, und prüfe die Datenschutzerklärung jedes beteiligten Anbieters. Die druckbare Liste unten enthält den vollständigen Satz.

## Häufige Fehler

- Mit Fragen testen, die aus den Dokumenten kopiert sind, und dann dem Ergebnis vertrauen.
- Chunking und Prompt im selben Durchlauf ändern.
- Alte Dokumentversionen im Index lassen.
- Quellen verbergen: Ohne Zitat kann niemand eine Antwort prüfen.
- Den Test „nicht gefunden“ überspringen, sodass der Bot Antworten erfindet.

## Weiterführend

**Metriken.** Die Zahlen oben sind die Trefferquote bei k (steht der richtige Chunk in den Top k). Bei mehreren relevanten Chunks pro Frage ergänze Recall bei k und ein rangbewusstes Maß. Halte sie getrennt von der Antwortqualität, die menschliche Bewertung oder eine Bewertung nach Raster braucht.

**Contextual Retrieval.** Der [Beitrag von Anthropic zu Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) beschreibt, vor dem Embedding einen kurzen chunk-spezifischen Kontext hinzuzufügen, um Fehltreffer durch verlorenen Kontext zu verringern. Teste das mit deinem eigenen Set; gehe nicht davon aus, dass sich Gewinne übertragen.

**Sicherheit.** Abgerufener Text ist nicht vertrauenswürdige Eingabe. Ein Dokument kann Anweisungen enthalten, die sich an das Modell richten, und Chunks aus geschützten Dateien müssen gefiltert werden, bevor sie den Prompt erreichen.

**Wann unser Rat nicht gilt:** Wenn deine Daten ins Fenster passen, wenn du exakte Datenbankantworten brauchst (nutze SQL) oder wenn du eine neue Fähigkeit statt neuer Fakten brauchst, ist RAG wahrscheinlich das falsche Werkzeug.

## Häufige Fragen

### Wie viele Testfragen brauche ich?

Fang mit 20 an: genug, um ein Muster zu sehen, und klein genug, um sie von Hand zu bewerten. Nimm später jeden echten Fehler von Nutzern in den Testsatz auf.

### Ist ein Stichwort-Retriever „echtes“ RAG?

Der Retrieval-Schritt kann auf Stichwörtern, Vektoren oder beidem beruhen. Unsere Stichwortversion ist eine Basislinie, die es zu schlagen gilt, keine Empfehlung.

### Warum ist das Retrieval gescheitert, obwohl die Antwort in den Dokumenten stand?

Frage und Passage haben dieselbe Bedeutung, aber nicht dieselben Wörter. Embeddings, Hybridsuche und bessere Chunk-Titel helfen meistens. Miss nach, statt zu raten.

### Brauche ich eine Vektordatenbank?

Für einige hundert Chunks genügen eine Datei und ein Index im Arbeitsspeicher. Wechsle zu einem Vektorspeicher, wenn Größe oder Geschwindigkeit dich dazu zwingen.

### Kann RAG Halluzinationen vollständig verhindern?

Nein. Es senkt sie, weil das Modell Quellen bekommt, aber das Modell kann Passagen trotzdem falsch lesen. Zitate lassen Leser nachprüfen. Siehe [KI-Halluzinationen erklärt](@guide:hallucination).

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OpenAI API docs: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Unsere Testzahlen stammen aus unserem eigenen Lauf des obigen Skripts am 2026-12-02. Sie gelten nur für dieses winzige Dokumentenset.

## Verwandte Themen

- [RAG für Einsteiger: Antworten auf skeptische Fragen](@guide:rag)
- [RAG-Tutorial Schritt für Schritt](@guide:rag-hands-on-tutorial)
- [Prompting, RAG oder Fine-Tuning](@res:choose-approach)
- [Kontextfenster erklärt](@guide:context)
- [Kontextfenster: Fehlersuche](@res:context)

## Checkliste zum Ausdrucken {#print}

### Entscheiden

- [ ] Das Material ist zu groß, um es in jeden Prompt einzufügen.
- [ ] Ich habe einen kleinen, echten Anwendungsfall gewählt (zum Beispiel eine FAQ oder ein Handbuch).
- [ ] Ich weiß, wer welche Dokumente sehen darf (Zugriffsregeln).

### Wissen vorbereiten

- [ ] Dokumente gesammelt und bereinigt (Menüs und Dubletten entfernt).
- [ ] In Chunks entlang von Überschriften und Absätzen geteilt, mit etwas Überlappung.
- [ ] Jeder Chunk behält Titel und Quelle, damit er zitiert werden kann.
- [ ] Embeddings mit einem Embedding-Modell erzeugt, das für Chunks und Fragen gleich ist.
- [ ] Chunks und Embeddings in einem Index gespeichert (Vektorspeicher oder Datenbank mit Vektorsuche).

### Antworten

- [ ] Die Frage wird mit demselben Modell eingebettet.
- [ ] Die besten 3 bis 5 Chunks abgerufen (für exakte Begriffe die Hybridsuche ausprobieren).
- [ ] Der Prompt sagt: nur aus den Passagen antworten, [n] zitieren, sagen, wenn nichts gefunden wurde.

### Testen

- [ ] 20 Testfragen mit bekannten Antworten und Quellseiten.
- [ ] Jedes Ergebnis als richtig, teilweise richtig oder falsch markiert.
- [ ] Bei jedem Fehler notiert: Retrieval-Problem oder Generierungsproblem.
- [ ] Ich ändere immer nur eine Sache: Chunk-Größe, Hybridsuche, Re-Ranking, Prompt.

### Starten

- [ ] Quellen sind für Nutzer sichtbar.
- [ ] Es gibt eine Möglichkeit, eine schlechte Antwort zu melden.
- [ ] Alte Dokumentversionen sind entfernt oder gekennzeichnet.
- [ ] Datenschutzerklärungen aller beteiligten Anbieter sind geprüft.
