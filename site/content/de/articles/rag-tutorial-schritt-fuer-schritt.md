---
id: rag-hands-on-tutorial
title: RAG Tutorial Schritt für Schritt: Eigene Dokumente nutzen
description: RAG Tutorial Schritt für Schritt: So bringst du einem KI-Assistenten dein eigenes Handbuch bei, mit Chunking, Embeddings, Suche und Tests.
date: 2026-12-08
publish_at: 2026-12-08T09:00
order: 111
category: agents-tools
tags: RAG|Eigene Dokumente|Tutorial
tagkeys: rag|own-documents|tutorial
flow: Dokumente sammeln>In Chunks teilen>Embeddings speichern>Passende Chunks abrufen>Antwort mit Quellen
glance: Ziel=Antworten aus deinen Dokumenten|Kernschritt=Sinnvolle Chunks und gute Suche|Test=Fragen mit bekannter Antwort stellen
anchors: RAG Tutorial|RAG Schritt für Schritt|RAG selbst bauen|Chunking|Eigene Dokumente mit KI nutzen
sources: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Introducing Contextual Retrieval (Anthropic)|https://www.anthropic.com/news/contextual-retrieval;;Building effective agents (Anthropic)|https://www.anthropic.com/engineering/building-effective-agents;;Prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering
related: rag, context, hallucination, prompts
level: Fortgeschrittene Einsteiger
verified: 2026-12-08
---

Tom hat ein Firmenhandbuch mit mehr als hundert Seiten. Neue Kolleginnen fragen ihn jeden Tag dasselbe: Wie beantrage ich Homeoffice? Wer genehmigt Reisekosten? Er lädt das PDF in einen Chat und bekommt zuerst gute Antworten, später aber Quatsch, weil das Dokument für den Chat zu groß wird. Dann baut er sich etwas Besseres: einen Assistenten, dem er das Handbuch Stück für Stück beibringt. Das ist ein **RAG Tutorial Schritt für Schritt** aus der Praxis.

In diesem Beitrag lernst du, wie ein solches System aufgebaut ist und wie du eine kleine erste Version selbst planst, testest und verbesserst. Wenn du RAG noch nie gehört hast, lies zuerst die Einführung [RAG für Einsteiger](@guide:rag). Hier geht es ums Machen.

## Was du vorher wissen solltest

RAG steht für Retrieval-Augmented Generation. Der Begriff stammt aus einer Forschungsarbeit von Patrick Lewis und Kolleginnen und Kollegen aus dem Jahr 2020: Ein Sprachmodell wird mit einem durchsuchbaren Wissensspeicher kombiniert, damit es beim Antworten auf externes Wissen zugreifen kann. Im Alltag heißt das: Bevor die KI antwortet, sucht ein Programm passende Textstellen heraus und legt sie dem Modell vor.

Das löst zwei typische Probleme. Erstens kennt das Modell deine privaten Dokumente nicht. Zweitens passen große Dokumentensammlungen nicht in jedes [Kontextfenster](@guide:context). Mit RAG schickst du nur die wenigen Stellen, die zur Frage passen.

### Wann du kein RAG brauchst

Der Anthropic-Leitfaden zum Bau von Agenten rät, mit der einfachsten Lösung zu beginnen und nur dann Komplexität hinzuzufügen, wenn sie das Ergebnis messbar verbessert. Ist dein Material kurz, füge es einfach in den Prompt ein. RAG lohnt sich, wenn die Sammlung groß ist, sich oft ändert oder Antworten mit Quellen belegt sein sollen.

## Schritt 1: Ziel und Testfragen festlegen

Bevor du irgendetwas baust, schreibe auf, wofür der Assistent da ist. Tom entscheidet: Er soll Fragen zu Urlaub, Homeoffice und Reisekosten beantworten und sagen, auf welcher Seite die Antwort steht.

Schreibe dann 15 bis 20 echte Testfragen auf, deren Antwort du kennst. Dieser kleine Prüfstand ist dein wichtigstes Werkzeug. Ohne ihn weißt du später nicht, ob eine Änderung etwas verbessert oder verschlechtert hat. Die Anbieter-Dokumentationen von OpenAI und Anthropic betonen beide, dass man Prompts und Systeme mit Tests und Auswertungen verbessern sollte, statt nach Gefühl zu schrauben.

## Schritt 2: Dokumente sammeln und bereinigen

Sammle alle Quellen an einem Ort: PDFs, Wiki-Seiten, Notizen. Dann räumst du auf.

- Entferne Dubletten und veraltete Versionen.
- Lösche Kopf- und Fußzeilen, die auf jeder Seite wiederkehren.
- Prüfe, ob Tabellen und Listen beim Umwandeln in Text lesbar bleiben.
- Notiere zu jedem Dokument Titel, Datum und Herkunft. Diese Metadaten brauchst du später für die Quellenangabe.

Wichtig: Gib nur Dokumente in ein solches System, die dort liegen dürfen. Personenbezogene oder vertrauliche Daten gehören nicht in Dienste, deren Datenverarbeitung du nicht geprüft hast. Hinweise findest du im Beitrag zum [sicheren Umgang mit KI](@guide:safety).

## Schritt 3: In Chunks aufteilen

Das Handbuch ist zu lang, um es als Ganzes zu durchsuchen. Du zerlegst es in **Chunks**, also Textabschnitte. Hier entscheidet sich viel über die Qualität.

### Wie groß sollen Chunks sein?

Eine feste Zahl, die immer passt, gibt es nicht. Zu kleine Chunks verlieren den Zusammenhang, zu große enthalten viel Rauschen und machen die Suche ungenauer. Ein guter Startpunkt sind Abschnitte entlang der natürlichen Gliederung: eine Überschrift mit ihrem Absatz. Probiere zwei oder drei Größen aus und vergleiche die Ergebnisse mit deinen Testfragen.

### Kontext im Chunk bewahren

Ein Chunk mit dem Satz „Die Frist beträgt vier Wochen“ sagt nichts, wenn nicht dabeisteht, wofür. Anthropic beschreibt dieses Problem in seinem Beitrag zu Contextual Retrieval: Ein aus dem Dokument gelöster Abschnitt nennt oft nicht, worauf er sich bezieht, und wird dann bei der Suche übersehen. Die vorgeschlagene Lösung ist, jedem Chunk vorab eine kurze Erklärung voranzustellen, wo er im Gesamtdokument steht. Für den Anfang genügt auch eine einfache Variante: Setze Dokumenttitel und Überschrift vor jeden Chunk.

## Schritt 4: Embeddings erzeugen und speichern

Ein Embedding-Modell wandelt jeden Chunk in eine Zahlenliste um, die seine Bedeutung abbildet. Ähnliche Inhalte liegen dann nah beieinander. Du speicherst Zahlen, Originaltext und Metadaten in einer Vektordatenbank oder einem Suchindex.

Welche Modelle und Datenbanken du verwendest, hängt von deinem Werkzeug ab. Viele No-Code-Dienste und Assistenten mit Dateiupload erledigen diese Schritte im Hintergrund. Konkrete Preise und Limits findest du jeweils auf der aktuellen Seite des Anbieters, da sie sich ändern. Wichtig ist nur: Frage und Chunks müssen mit demselben Embedding-Modell erzeugt werden, sonst passen die Zahlen nicht zusammen.

## Schritt 5: Passende Chunks abrufen

Wenn jemand eine Frage stellt, passiert Folgendes:

1. Die Frage wird mit demselben Embedding-Modell in Zahlen umgewandelt.
2. Das System sucht die ähnlichsten Chunks, zum Beispiel die besten fünf.
3. Optional kombinierst du die Bedeutungssuche mit einer klassischen Stichwortsuche, damit Begriffe wie Formularnummern oder Produktcodes sicher gefunden werden.
4. Die Treffer wandern in den Prompt.

Teste an dieser Stelle zuerst nur die Suche, noch ohne Antwort der KI: Steht bei jeder Testfrage der richtige Chunk unter den Treffern? Wenn nicht, liegt das Problem in Chunking, Bereinigung oder Suche, und der beste Prompt der Welt wird es nicht retten.

## Schritt 6: Den Prompt für die Antwort bauen

Jetzt bekommt das Modell Anweisung, Material und Frage. Ein bewährtes Muster:

```
Du bist Assistent für unser Firmenhandbuch.
Beantworte die Frage nur anhand der Textstellen unten.
Wenn die Antwort dort nicht steht, sage: "Dazu finde ich nichts im Handbuch."
Nenne am Ende Dokument und Abschnitt als Quelle.

Textstellen:
[Chunk 1] ...
[Chunk 2] ...

Frage: ...
```

Die zwei wichtigsten Zeilen sind „nur anhand der Textstellen“ und „sage, dass du nichts findest“. Sie senken das Risiko erfundener Antworten, beseitigen es aber nicht. Mehr zu diesem Thema liest du bei den [KI-Halluzinationen](@guide:hallucination). Wie du solche Anweisungen sauber formulierst, steht im [Prompt-Leitfaden](@guide:prompts).

## Schritt 7: Testen, Fehler finden, verbessern

Lass nun alle Testfragen durchlaufen und vergleiche die Antworten mit deinem Wissen. Typische Fehlerbilder und ihre Ursachen:

| Beobachtung | Mögliche Ursache | Was du probierst |
| --- | --- | --- |
| Richtige Stelle wird nicht gefunden | Chunks zu groß oder ohne Kontext | Kleinere Chunks, Titel voranstellen |
| Treffer sind ähnlich, aber falsch | Veraltete oder doppelte Dokumente | Quellen bereinigen |
| Antwort ignoriert die Treffer | Prompt zu vage | „Nur anhand der Textstellen“ ergänzen |
| Antwort mischt mehrere Regeln | Zu viele oder widersprüchliche Chunks | Weniger Treffer, Datum beachten |
| Keine Quellenangabe | Metadaten fehlen | Titel und Seite mitgeben |

Ändere immer nur eine Sache und wiederhole den Test. So erkennst du, was wirkt.

## Grenzen von RAG

RAG ist kein Garant für Wahrheit. Das Modell kann auch bei guten Treffern falsch zusammenfassen, und eine schlechte Suche liefert schlechtes Material. Außerdem musst du den Index pflegen: Ändert sich das Handbuch, muss auch die Sammlung aktualisiert werden. Rechne außerdem damit, dass zusätzliche Treffer im Prompt mehr [Tokens](@guide:tokens) verbrauchen. Und bei sensiblen Fragen, etwa zu Recht, Gesundheit oder Finanzen, bleibt der Mensch verantwortlich.

## Dein Fahrplan für den Start

Starte klein: zehn Dokumente, zwanzig Testfragen, ein Wochenende. Wenn die Ergebnisse stimmen, erweiterst du die Sammlung. Wer später aus dem Assistenten ein System bauen will, das selbstständig Werkzeuge nutzt, findet bei den [KI-Agenten](@guide:agents) den nächsten Schritt.

Die kostenlose [RAG-Checkliste mit Testfragen-Vorlage](@res:rag) hilft dir, die sieben Schritte abzuhaken. Hol sie dir, bevor du dein erstes Dokument hochlädst.

## Key takeaways

- RAG sucht vor der Antwort passende Textstellen und legt sie dem Modell vor.
- Die Qualität hängt stark von sauberen Quellen und sinnvollem Chunking ab.
- Schreibe vor dem Bauen Testfragen mit bekannten Antworten und prüfe Suche und Antwort getrennt.
- Fordere im Prompt Quellenangaben und erlaube ein „Ich finde nichts dazu“.
- Auch RAG kann Fehler machen: Wichtige Antworten immer gegenprüfen.

## FAQ

### Was ist RAG und wofür brauche ich es?

RAG kombiniert eine Suche in deinen Dokumenten mit einem Sprachmodell. Du brauchst es, wenn die KI Fragen zu Material beantworten soll, das sie nicht kennt oder das nicht komplett in den Prompt passt, etwa ein Handbuch oder eine Wissensdatenbank.

### Muss ich programmieren können, um RAG zu nutzen?

Nicht unbedingt. Viele Assistenten und No-Code-Werkzeuge bieten Dateiupload mit eingebauter Suche. Für volle Kontrolle über Chunking und Suche sind Grundkenntnisse in einer Programmiersprache hilfreich. Welche Funktionen dein Werkzeug hat, steht in dessen aktueller Dokumentation.

### Wie groß sollten Chunks sein?

Dafür gibt es keinen festen Wert. Beginne mit Abschnitten entlang der Überschriften, probiere ein bis zwei andere Größen aus und vergleiche, welche Variante bei deinen Testfragen die besten Treffer liefert.

### Ist RAG besser als Fine-Tuning?

Sie lösen unterschiedliche Aufgaben. RAG eignet sich für Fakten und Dokumente, die sich ändern, Fine-Tuning eher für Stil und Verhalten. Für Fragen zu eigenen Unterlagen ist RAG meist der einfachere Anfang.

### Verhindert RAG Halluzinationen?

Es reduziert sie, wenn die Suche passende Texte findet und der Prompt zur Quellentreue auffordert. Ganz ausschließen kann es Fehler nicht. Prüfe wichtige Antworten anhand der angegebenen Quelle.
