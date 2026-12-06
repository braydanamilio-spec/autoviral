---
id: embeddings
title: Was sind Embeddings? Eine kleine Ähnlichkeitssuche
seo_title: Was sind Embeddings? Ähnlichkeitssuche zum Testen
description: Embeddings machen aus Text Zahlenlisten, mit denen Software Bedeutung vergleicht. Kosinus-Ähnlichkeit in reinem Python, Grenzen und Tests.
order: 215
category: basics
tags: Embeddings|Semantische Suche|Wie KI funktioniert
tagkeys: embeddings|semantic-search|how-ai-works
flow: Text>Embedding-Modell>Vektor>Vektoren vergleichen>Sortierte Treffer
glance: Embedding=eine Liste von Zahlen|Vergleich mit=Kosinus-Ähnlichkeit|Regel=dasselbe Modell für alle Vektoren
anchors: was sind Embeddings|Embeddings erklärt|Kosinus-Ähnlichkeit Beispiel|semantische Suche für Einsteiger
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Einsteiger
value: Ein ausführbares Experiment, das bedeutungsartige Vektoren mit Vektoren vergleicht, die nur die Schreibweise abbilden und zeigt, warum Wortüberlappung nicht Bedeutung ist, plus eine Testmethode für echte Modelle.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Ein **Embedding** ist eine Liste von Zahlen, die für ein Stück Text (oder ein Bild oder ein anderes Objekt) steht. Ein Modell erzeugt sie so, dass Objekte mit verwandter Bedeutung nah beieinander liegende Listen erhalten. Es ist keine Zusammenfassung und nicht die Wörter selbst. Du vergleichst zwei Listen mit etwas Rechnen, und der Wert sagt dir, für wie verwandt das Modell sie hält. Das ist der Motor hinter der Suche nach Bedeutung.

Der Gegensatz zur gewöhnlichen Suche ist der Punkt. Die Stichwortsuche fragt: „Teilen diese Texte Wörter?“ Die Embedding-Suche fragt: „Hat das Modell diese Texte nah beieinander platziert?“ „I cannot log in“ (Ich kann mich nicht anmelden) und „Reset your password“ (Setze dein Passwort zurück) teilen kein bedeutungstragendes Wort, doch ein Mensch sieht den Zusammenhang sofort.

## Eine Landkarte, in einfachen Worten

Stell dir vor, du steckst Sätze als Nadeln auf eine Karte. Sätze über Passwörter sammeln sich in einer Ecke, Sätze über Rückerstattungen in einer anderen. Ein Embedding sind die Koordinaten einer Nadel. Echte Karten haben zwei Koordinaten; Embeddings haben viel mehr, oft Hunderte oder Tausende.

Der [Machine Learning Crash Course von Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) beschreibt ein Embedding als Vektor in einem Embedding-Raum, in dem sich der Abstand zwischen zwei Objekten als ihre relative Ähnlichkeit lesen lässt. Er warnt auch, dass einzelne Dimensionen selten so verständlich sind wie Bezeichnungen vom Typ „Dessert-Haftigkeit“. Erwarte also nicht, dass Position 17 „Geld“ bedeutet.

Embedding-Modelle sind Verwandte der [großen Sprachmodelle](@guide:llm-explained), aber die Ausgabe ist anders. Ein Chat-Modell schreibt Text. Ein Embedding-Modell liefert Zahlen. Beide lesen Text zuerst als [Tokens](@guide:tokens).

## Wofür man sie nutzt

Der [Embeddings-Leitfaden von OpenAI](https://developers.openai.com/api/docs/guides/embeddings) nennt Anwendungen wie diese:

| Anwendung | Beantwortete Frage |
| --- | --- |
| Suche | Welche Texte passen am besten zu meiner Anfrage? |
| Clustering | Welche Nachrichten bilden Gruppen? |
| Empfehlungen | Was ähnelt diesem Objekt noch? |
| Anomalieerkennung | Welches Objekt ist anders als der Rest? |
| Klassifikation | Welchem Label steht dieser Text am nächsten? |

Alle fünf sind derselbe Zug: Dinge in Vektoren verwandeln und dann Abstände vergleichen.

## Kosinus-Ähnlichkeit, einmal erklärt

Der gängige Wert ist die **Kosinus-Ähnlichkeit**: Wie sehr zeigen zwei Pfeile in dieselbe Richtung? Multipliziere die jeweils passenden Positionen, addiere sie und teile durch die beiden Längen. Gleiche Richtung ergibt 1. Rechter Winkel ergibt 0. Die Länge wird ignoriert, also erreichen `[1, 2]` und `[10, 20]` den Wert 1.

Ein Rechenbeispiel mit zwei Positionen: Nimm `a = [3, 4]` und `b = [4, 3]`. Die passenden Produkte sind 12 und 12, zusammen 24. Jeder Pfeil hat die Länge 5. Der Wert ist also 24 geteilt durch 25, also 0,96.

OpenAI empfiehlt für seine Embeddings die Kosinus-Ähnlichkeit und merkt an, dass sie auf Länge 1 normalisiert sind, sodass ein einfaches Skalarprodukt denselben Wert liefert. Die [Dokumentation von Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) sagt dasselbe über die Embeddings von Voyage AI und stellt fest, dass Anthropic kein eigenes Embedding-Modell anbietet.

## Das Experiment: Bedeutung gegen Schreibweise

Hier ist eine winzige Suche, für die du nur Python brauchst. Sie hat zwei Teile:

- **Bedeutungsartige Vektoren**, die ich von Hand gesetzt habe, mit drei benannten Positionen. Kein Modell hat sie erzeugt. Sie zeigen, was ein gutes Embedding-Modell anstrebt.
- **Vektoren, die nur die Schreibweise abbilden**, aus dem Text berechnet: Zählungen von Dreibuchstaben-Stücken. Das sind echte Berechnungen, und sie wissen nichts über Bedeutung.

Speichere es als `embed_demo.py` und starte `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

Die Ausgabe:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## Was das Ergebnis zeigt

Der erste Block gelingt, weil ich die Antwort in die Zahlen geschrieben habe. Das ist kein Beleg über irgendein Modell. Es zeigt nur die Mechanik: Sobald verwandte Texte nahe Vektoren haben, ist Suche eine Sortierung nach Wert.

Der zweite Block ist die eigentliche Lektion. Nur mit der Schreibweise wählen alle drei Anfragen den falschen Satz, mit Werten nahe null. Die zusammengehörigen Paare teilen sehr wenige Dreibuchstaben-Stücke. Diese Lücke zu schließen ist die Aufgabe eines trainierten Embedding-Modells: Es lernt aus großen Textmengen, welche Ausdrücke zusammengehören, sodass du keine Positionen selbst benennen musst.

Beachte auch, dass jede Suche etwas zurückgibt. Selbst ein Wert von 0,07 ergibt einen „besten Treffer“. Ein System, das nie „nichts Passendes“ sagt, zeigt selbstbewusst Unsinn an. Setze einen Mindestwert und wähle ihn anhand deiner eigenen Testfragen, weil sich die Wertebereiche zwischen Modellen unterscheiden.

## Ein echtes Modell einsetzen

Ersetze die handgemachten Vektoren durch einen Modellaufruf. Alles andere (`cosine` und `search`) bleibt. Du hast zwei grundsätzliche Möglichkeiten:

- **Eine gehostete API.** Du sendest Text und erhältst Vektoren. Prüfe die Datenbedingungen und aktuellen Kosten des Anbieters, bevor du etwas Privates sendest.
- **Eine lokale Bibliothek** wie Sentence Transformers. Ihre [Seite zur semantischen Suche](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) erklärt, wie man eine Sammlung und eine Anfrage in denselben Raum einbettet. Die Modelldateien müssen einmal heruntergeladen werden, und die Qualität schwankt.

Für andere Sprachen als Englisch suche ein mehrsprachiges Modell. Die [Seite der vortrainierten Modelle](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) listet einige, die unter vielen Sprachen auch Vietnamesisch abdecken, und rät, Kandidaten an der eigenen Aufgabe zu testen, statt einer Rangliste zu vertrauen.

Eine Regel gilt ausnahmslos: Bette Dokumente und Anfrage mit **demselben Modell** ein. Vektoren verschiedener Modelle liegen auf verschiedenen Karten. Wechselst du das Modell, bette alles neu ein.

Manche Modelle wollen wissen, ob ein Text eine Anfrage oder ein Dokument ist. Die [Seite von Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) nennt die Suche mit kurzer Frage nach langem Abschnitt „asymmetrisch“ und bietet getrennte Methoden für Anfragen und Dokumente. Der Parameter `input_type` von Voyage dient einem ähnlichen Zweck.

## Erst testen, dann vertrauen

Schreibe 20 echte Anfragen auf und markiere, welcher Text bei jeder zuerst kommen sollte. Führe die Suche aus und zähle, wie oft der richtige Text an erster Stelle steht und wie oft unter den ersten drei. Ergänze einige Anfragen, die zu nichts passen sollten. Vergleiche dann zwei Modelle anhand derselben Liste. Das ist dieselbe Gewohnheit wie bei jeder [kleinen Evaluation](@guide:llm-eval).

Lies die Fehltreffer. Typische Ursachen sind sehr kurze Texte, lange Texte mit mehreren Themen, interner Jargon und exakte Codes. Für Codes wie `ERR-4012` ergänze eine normale Stichwortsuche.

## Wo das zu RAG passt

Retrieval-Augmented Generation nutzt die Embedding-Suche, um Passagen zu finden, und übergibt sie an ein Chat-Modell. Diese Seite endet beim Suchschritt. Für die ganze Pipeline lies [RAG für Einsteiger](@guide:rag) und baue dann das [praktische RAG-Tutorial](@guide:rag-hands-on-tutorial) nach. Bist du unsicher, ob du überhaupt Retrieval brauchst, vergleiche es mit den anderen Optionen: Prompting, RAG oder Fine-Tuning. Die [RAG-Starter-Checkliste](@res:rag) hilft, ein erstes Projekt zu planen.

Viele nützliche Embedding-Projekte brauchen kein Chat-Modell: Support-Tickets gruppieren, fast doppelte Fragen finden oder verwandte Artikel vorschlagen. Jedes davon liefert eine Liste, die du prüfen kannst.

## Zur Vertiefung

**Einmal normalisieren.** Teile jeden Vektor beim Speichern durch seine Länge. Später ist die Kosinus-Ähnlichkeit nur ein Skalarprodukt, was günstiger ist.

**Dimensionen kosten Speicher.** Eine einfache Rechnung: 100.000 Vektoren mal 1.024 Zahlen mal 4 Byte sind etwa 410 Megabyte, noch ohne Index. Kürzere Vektoren sparen Platz; miss, wie viel Genauigkeit du verlierst. Kürzt du OpenAI-Vektoren selbst, sagt der Leitfaden, dass du erneut normalisieren sollst.

**Suche in größerem Maßstab.** Die Anfrage mit jedem Vektor zu vergleichen ist einfach und exakt. Die Seite von Sentence Transformers empfiehlt diesen Ansatz für Sammlungen bis etwa eine Million Einträge; darüber hinaus lohnen sich Indizes für approximative nächste Nachbarn, die etwas Genauigkeit gegen Tempo tauschen.

**Ähnlich heißt nicht wahr.** „Der Laden ist sonntags geöffnet“ und „Der Laden ist sonntags geschlossen“ handeln von derselben Sache und können nah beieinander bewertet werden. Ähnlichkeit ist weder Zustimmung noch Faktencheck.

**Gespeicherte Vektoren sind Daten.** Behandle sie mit derselben Sorgfalt und denselben Zugriffsregeln wie den Text, aus dem sie stammen.

## Grenzen dieser Seite

Die von Hand gesetzten Vektoren veranschaulichen nur die Geometrie. Ich habe hier kein echtes Embedding-Modell ausgeführt, also behauptet diese Seite nichts darüber, wie ein Modell deine Sätze bewertet. Führe deine eigene Testliste aus, bevor du dich auf eines verlässt.

## Das Wichtigste in Kürze

- Ein Embedding ist eine Liste von Zahlen, so platziert, dass Verwandtes nah beieinander liegt.
- Die Kosinus-Ähnlichkeit vergleicht die Richtung, nicht die Länge.
- Nutze ein Modell für Dokumente und Anfragen.
- Jede Suche liefert einen obersten Treffer, also setze und teste einen Schwellenwert.
- Ähnlich heißt nicht korrekt.

## Häufige Fragen

### Ist ein Embedding dasselbe wie ein Token?

Nein. Ein Token ist ein Textstück, das das Modell liest. Ein Embedding ist ein Vektor, der ein Objekt beschreibt, das ein ganzer Satz oder ein Dokument sein kann.

### Brauche ich eine Vektordatenbank?

Nicht für eine kleine Sammlung. Eine Liste im Arbeitsspeicher und die Funktion `search` oben reichen zum Lernen und Testen.

### Kann ich den Text aus einem Embedding zurückgewinnen?

Ein Embedding ist nicht dafür gedacht, dekodiert zu werden, aber behandle es nicht als anonym. Schütze es wie den Ausgangstext.

### Warum ist mein bester Treffer falsch?

Oft deckt der Textabschnitt mehrere Themen ab, das Modell ist für deine Sprache schwach, oder die Anfrage nutzt einen exakten Code. Sieh dir die Fehltreffer an und ergänze Stichwortsuche, wo Begriffe exakt passen müssen.

Als Nächstes: [wie RAG diese Suche nutzt](@guide:rag).
