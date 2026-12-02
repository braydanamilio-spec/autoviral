---
id: rag
title: RAG für Einsteiger: KI mit eigenen Dokumenten füttern
description: Was ist RAG in der KI? Retrieval-Augmented Generation einfach erklärt: Ablauf, Abgrenzung zum Fine-Tuning und Schritte zur ersten eigenen Version.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, agents
---

KI-Assistenten wissen viel, aber sie kennen **deine** Dokumente nicht: dein Firmenhandbuch, deine Produktanleitungen, deine Notizen. Außerdem hört ihr Wissen an einem Stichtag des Trainings auf. **Retrieval-Augmented Generation**, fast immer zu **RAG** abgekürzt, ist der gängigste Weg, diese Lücke zu schließen. Wer wissen will, was RAG in der KI bedeutet, findet hier die Antwort: wie RAG funktioniert, aus welchen Teilen es besteht, wo es scheitert und wie du eine kleine erste Version baust.

## Die Idee in einem Satz

RAG heißt: **Bevor das Modell antwortet, werden passende Informationen aus einer vertrauenswürdigen Quelle gesucht und in den Prompt gelegt**, damit das Modell mit diesem Material antwortet statt allein aus dem Gedächtnis.

Es ist wie eine Open-Book-Klausur. Die Schülerin (das Modell) schreibt die Antwort weiterhin selbst, darf aber vorher im Lehrbuch nachschlagen, und du siehst, welche Seiten sie benutzt hat.

## Warum nicht einfach alles in den Prompt einfügen?

Ist dein Material kurz, kannst du das tun und solltest es auch. Für eine Richtlinie mit drei Seiten ist Einfügen einfacher, als etwas zu bauen. Das Problem beginnt bei großen Mengen. Jedes Modell hat ein begrenztes [Kontextfenster](/de/guides/kontextfenster-erklaert/), und selbst wenn eine große Sammlung hineinpasst, ist es langsam und teuer, sie bei jeder Frage mitzuschicken, und der relevante Teil kann darin untergehen. RAG löst das, indem es pro Frage nur die **wenigen passendsten Stücke** sendet.

## So funktioniert RAG: die Pipeline

Ein typisches RAG-System hat zwei Phasen.

### Phase 1: Wissen vorbereiten (vorab erledigt)

1. **Sammeln**: Deine Dokumente, also PDFs, Webseiten, Wiki-Seiten, Support-Tickets, Notizen.
2. **Bereinigen**: Menüs, Dubletten und offensichtliches Rauschen entfernen.
3. **In Chunks aufteilen**: Jedes Dokument wird in Passagen zerlegt, zum Beispiel mit einigen hundert Wörtern, oft mit etwas Überlappung, damit Gedanken nicht mittendrin abgeschnitten werden. Eine Teilung entlang natürlicher Grenzen wie Überschriften und Absätzen funktioniert meist besser als ein Schnitt nach fester Länge.
4. **Embeddings erzeugen**: Ein Embedding-Modell verwandelt jeden Chunk in eine Zahlenliste, die seine Bedeutung abbildet. Chunks zu ähnlichen Themen erhalten ähnliche Zahlen.
5. **Speichern**: Embeddings und Originaltext landen in einer **Vektordatenbank** oder einem Suchindex. Viele allgemeine Datenbanken unterstützen inzwischen ebenfalls Vektorsuche.

### Phase 2: Eine Frage beantworten (bei jeder Anfrage)

1. **Frage einbetten**: mit demselben Embedding-Modell.
2. **Abrufen**: Die Chunks, deren Embeddings der Frage am nächsten liegen. Das nennt man Ähnlichkeitssuche.
3. **Prompt bauen**: Anweisungen, die abgerufenen Chunks und die Frage.
4. **Antwort erzeugen**, idealerweise mit Verweisen darauf, welche Chunks verwendet wurden.

```
Frage -> einbetten -> Index durchsuchen -> beste Chunks
                                           |
   Prompt = Anweisungen + Chunks + Frage -> Modell -> Antwort + Quellen
```

## Embeddings in einfachen Worten

Ein Embedding platziert Text auf einer riesigen unsichtbaren Landkarte, sodass Texte mit ähnlicher Bedeutung nah beieinanderliegen. „Wie setze ich mein Passwort zurück?“ und „Ich habe meinen Login vergessen“ liegen nahe zusammen, obwohl sie kaum gemeinsame Wörter haben. Deshalb findet RAG passende Passagen auch bei abweichender Formulierung, was eine reine Stichwortsuche oft verfehlt.

Viele Produktivsysteme kombinieren beides: Stichwortsuche für exakte Begriffe wie Produktcodes und Embedding-Suche für Bedeutung. Das nennt man oft **Hybridsuche**.

## RAG im Vergleich zu Fine-Tuning

Oft kommt die Frage, ob man „das Modell mit unseren Daten trainieren“ sollte. Fine-Tuning (Feinabstimmung) und RAG lösen unterschiedliche Probleme.

| | RAG | Fine-Tuning |
| --- | --- | --- |
| Geeignet für | Fakten, Dokumente, sich oft ändernde Informationen | Stil, Format, spezialisiertes Verhalten |
| Wissen aktualisieren | Dokumente ersetzen oder hinzufügen | Modell neu trainieren |
| Kann Quellen zeigen | Ja | Nicht von Haus aus |
| Einrichtungsaufwand | Mittel | Höher |
| Risiko veralteter Antworten | Gering, wenn der Index aktuell ist | Höher |

Für „Fragen aus unseren Dokumenten beantworten“ ist RAG meist die richtige erste Wahl.

## Wo RAG schiefgeht

RAG ist keine automatische Genauigkeit. Die meisten Fehler haben wenige Ursachen:

- **Schlechte Chunks.** Schneidet ein Chunk eine Tabelle durch oder verliert seine Überschrift, sieht das Modell verwirrenden Text.
- **Falsche Treffer.** Die richtige Passage existiert, steht aber nicht in den Top-Ergebnissen. Abhilfe schaffen besseres Chunking, Hybridsuche und das Neusortieren der Ergebnisse mit einem weiteren Modell (Re-Ranking).
- **Zu viel oder zu wenig Kontext.** Zehn lose passende Chunks können das Modell ablenken, ein einziger kann die Antwort verfehlen.
- **Das Modell ignoriert die Quellen.** Sag ihm ausdrücklich: Antworte nur aus den gelieferten Passagen und sag „Ich weiß es nicht“, wenn die Antwort nicht darin steht.
- **Veraltete oder widersprüchliche Dokumente.** Alte Fassungen einer Richtlinie im Index führen zu alten Antworten. Halte den Index aktuell und kennzeichne Versionen.
- **Preisgabe sensibler Daten.** Durchsuchen alle Nutzer denselben Index, achte darauf, dass Zugriffsregeln greifen und jeder nur abruft, was er sehen darf.

## Eine einfache Anweisung für den Antwortschritt

```
Beantworte die Frage ausschließlich anhand der folgenden Passagen.
Enthalten die Passagen die Antwort nicht, sage, dass du sie nicht finden konntest.
Nenne nach jeder Aussage die Nummer der Passage, etwa [2].

Passagen:
[1] ...
[2] ...

Frage: ...
```

Dieser eine Prompt verhindert viele Halluzinationen und macht Antworten leichter überprüfbar.

## So baust du dein erstes RAG, Schritt für Schritt

1. **Wähle einen kleinen, echten Anwendungsfall**: zum Beispiel ein FAQ mit 30 Seiten oder einen Ordner mit Produkthandbüchern.
2. **Schreibe 20 Testfragen** mit den richtigen Antworten und den Seiten, auf denen sie stehen. Das ist dein Evaluationsset.
3. **Beginne mit einem einfachen Aufbau**: nach Überschriften teilen, mit einem gehosteten Embedding-Modell einbetten, in einem leichten Vektorspeicher oder für einen Prototyp sogar in einer lokalen Datei ablegen.
4. **Rufe die 3 bis 5 besten Chunks ab** und nutze die Anweisung von oben.
5. **Lass deine 20 Fragen laufen** und markiere jede Antwort als richtig, teilweise richtig oder falsch. Notiere, ob der Fehler im Retrieval oder in der Generierung lag.
6. **Verbessere eins nach dem anderen**: Chunk-Größe, Hybridsuche, Re-Ranking, Formulierung des Prompts.
7. **Zeige Nutzern die Quellen** und biete einen Weg, schlechte Antworten zu melden.

Es gibt Frameworks und verwaltete Dienste, die vieles davon automatisieren, und mehrere KI-Produkte haben eingebaute „Chat mit deinen Dateien“-Funktionen. Sie eignen sich gut, um das Konzept zu lernen, bevor du Code schreibst.

## Wann du kein RAG brauchst

- Dein Material passt bequem in den Prompt, eventuell mit [Prompt Caching](/de/guides/prompt-caching-erklaert/), damit wiederholtes Lesen günstig bleibt.
- Die Aufgabe verlangt Denken oder Schreiben, nicht das Nachschlagen von Fakten.
- Das Wissen ist klein und stabil genug, um es direkt in die Anweisungen zu schreiben.

## RAG und Agenten

Ein [KI-Agent](/de/guides/ki-agenten-erklaert/) kann Retrieval als eines seiner Werkzeuge nutzen: Er entscheidet, wann er sucht, wonach er sucht und ob er erneut sucht, wenn die ersten Ergebnisse schwach sind. Viele moderne Systeme mischen beide Ideen.

## Das Wichtigste auf einen Blick

- RAG ruft zuerst passenden Text ab und lässt das Modell dann daraus antworten.
- Die Pipeline: Chunking, Embedding, Speichern, Abrufen, Antworten mit Quellenangabe.
- Bei sich ändernden Fakten ist es besser als Fine-Tuning, und es kann Quellen zeigen.
- Die Qualität hängt vor allem von Chunking, Retrieval und klaren Anweisungen ab.
- Teste mit einem festen Fragenset, bevor du dem System vertraust.

Nutze unten die kostenlose [Checkliste für den RAG-Start](/de/resources/checkliste-rag-start/), wenn du dein erstes Projekt planst.

## Häufige Fragen

### Wofür steht RAG?

Retrieval-Augmented Generation: Die Textgenerierung des Modells wird durch abgerufene Informationen ergänzt.

### Verhindert RAG Halluzinationen vollständig?

Nein. Es verringert sie, weil Antworten auf gelieferten Text gestützt werden, aber Modelle können trotzdem etwas falsch lesen oder zu stark verallgemeinern. Quellenangaben, strenge Anweisungen und Tests helfen.

### Brauche ich eine Vektordatenbank?

Für einen kleinen Prototyp nicht unbedingt. Eine einfache Datei oder ein Index im Arbeitsspeicher kann genügen. Bei großen oder häufig aktualisierten Sammlungen ist eine Vektordatenbank oder eine Datenbank mit Vektorsuche praktisch.

### Wie groß sollten Chunks sein?

Eine allgemeingültige Zahl gibt es nicht. Viele Projekte starten mit einigen hundert Wörtern und passen nach Tests an. Achte auf natürliche Grenzen wie Überschriften und teste mehrere Größen gegen dein Fragenset.

### Ist RAG privat?

Das hängt davon ab, wo deine Dokumente und Embeddings liegen und welche Dienste sie verarbeiten. Lies die Datenrichtlinien aller beteiligten Anbieter und behalte Zugriffskontrollen bei. Bei personenbezogenen Daten sind in der EU zusätzlich die Vorgaben der DSGVO zu beachten.
