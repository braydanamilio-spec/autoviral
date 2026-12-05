---
id: notebooklm-guide
title: NotebookLM Anleitung: PDFs als Lernpartner nutzen
description: NotebookLM Anleitung für Einsteiger: PDFs und Notizen als Quellen hinzufügen, Fragen mit Belegen stellen, Lernhilfen erstellen und selbst prüfen.
date: 2026-12-15
publish_at: 2026-12-15T09:00
order: 103
category: workflows
tags: NotebookLM|Recherche|Kostenlose Tools
tagkeys: notebooklm|research|free-tools
flow: Quellen sammeln>In ein Notizbuch laden>Fragen mit Belegen stellen>Lernhilfen erzeugen>Belege prüfen
glance: Ideal für=Fragen zu eigenen Dateien|Kernfunktion=Belege direkt im Text|Achtung=Jeden Beleg prüfen
anchors: NotebookLM Anleitung|NotebookLM|NotebookLM Tutorial|quellengebundenes Notizbuch|mit PDFs chatten
sources: NotebookLM-Hilfe|https://support.google.com/notebooklm/answer/16164461;;Google: NotebookLM heißt jetzt Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM ist jetzt Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Einsteiger
value: Eine Vorlage für ein Behauptungsprotokoll und eine Liste typischer Zitatabweichungen, damit quellengebundene Antworten prüfbar werden und nicht nur zitiert wirken.
format: story-case
opening: definition-contrast
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

NotebookLM ist kein Chatbot, der Dinge weiß. Es ist ein Leser, der nur das kennt, was du ihm gibst. Dieser Unterschied bestimmt, wie du es nutzen solltest, wie weit du ihm trauen kannst und was trotzdem schiefgehen kann. Diese **NotebookLM Anleitung** ist um einen Beispielfall herum aufgebaut, der alle drei Punkte zeigt.

Zuerst ein Hinweis zum Namen. Google hat im Juli 2026 angekündigt, dass NotebookLM jetzt Gemini Notebook heißt. Ältere Artikel, Videos und manche Hilfeseiten sagen weiterhin NotebookLM, und dieser Ratgeber verwendet beide Namen für dieselbe Produktfamilie.

## Was es ist und was nicht

Googles [Hilfeseite](https://support.google.com/notebooklm/answer/16164461) beschreibt, dass du Quellen wie PDFs, Websites, YouTube-Videos, Audiodateien, Google Docs und Google Slides zu einem Notizbuch hinzufügst. Die Antworten im Chat stützen sich auf diese Quellen und zeigen Belege direkt im Text. Es ist also ein quellengebundenes Notizbuch und kein allgemeiner Assistent, der zufällig Uploads annimmt.

Die Umbenennung steht in Googles eigenem Beitrag [NotebookLM heißt jetzt Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) und in einer [Mitteilung der Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html), laut der bestehende geteilte Notizbücher und Links weiter funktionieren. Menüs, Tarife und Verfügbarkeit unterscheiden sich je nach Konto und Region. Sieh also jede Schrittliste, auch unsere, als Muster und folge dem, was dein Bildschirm zeigt.

Der Mechanismus darunter heißt Retrieval: passende Stellen in deinen Dateien finden und daraus antworten. Unser [RAG-Ratgeber](@guide:rag) erklärt die Idee, und der Beitrag zum [Kontextfenster](@guide:context) erklärt, warum ein Modell nicht einfach beliebig viel Text auf einmal lesen kann.

## Beispielfall: zwölf PDFs und eine Literaturübersicht

Dieses Szenario ist erfunden und dient zur Veranschaulichung, es ist kein Bericht über einen echten Test. Eine Studentin hat zwölf Dateien für eine Literaturübersicht: drei Fachartikel, einen Politikbericht, Vorlesungsfolien und mehrere eingescannte Handouts. Zwei hat sie gelesen. Ein allgemeiner Chatbot sieht die Dateien nicht, und zehn weitere nach einer halb erinnerten Statistik zu durchsuchen, dauert.

Die Geschichte als Ablauf:

```text
1. Ein Notizbuch nur für diese Übersicht anlegen. Die zwölf Dateien hinzufügen. Umbenennen („Smith 2023 Umfrage“, nicht „scan_0034“).
2. Breit fragen:  „Was sind die Hauptargumente in diesen Quellen, und wo widersprechen sie sich?“
3. Antwort:       vier Themen, jeweils mit Belegen.
4. Den Beleg zu Thema 2 anklicken. Die Stelle beschreibt eine GEGENTEILIGE Ansicht.
   -> Die Antwort hat die Einigkeit übertrieben.
5. Neu fragen:    „Schreib Thema 2 nur mit Quellen neu, die es stützen, und nenne die Quellen, die das Gegenteil vertreten.“
6. Fragen:        „Definiere <Schlüsselbegriff> in jeder Quelle. Zitiere den Wortlaut.“
   -> Zwei Autoren verwenden den Begriff unterschiedlich. Daraus wird ein Absatz in der Übersicht.
7. Sie schreibt ihre eigene Analyse und zitiert die Originalwerke. Das Tool hat ihr gesagt, wo sie lesen soll; geschrieben hat es die Arbeit nicht.
```

## Was der Fall zeigt

Drei Dinge lassen sich auf deine eigene Arbeit übertragen.

**Die erste Antwort ist eine Landkarte, kein Ergebnis.** Schritt 4 ist die eigentliche Lektion: Ein Beleg neben einem Satz beweist den Satz nicht. Behandle die erste Antwort als Liste von Stellen, die du lesen solltest.

**Eingrenzen schlägt erneutes Fragen.** In Schritt 5 hat sich die Anweisung geändert, nicht nur die Formulierung. Wer nach den Gegenquellen fragt, zwingt das Tool zu zeigen, was es weggelassen hat. Gute Prompts auf der Suche nach Belegen sehen so aus:

- „Liste jede Behauptung über X auf, jeweils mit Quelle.“
- „Vergleiche, wie Quelle A und Quelle B Y definieren. Zitiere den genauen Wortlaut.“
- „Was sagt dieses Dokument über Z? Wenn es nichts dazu sagt, teile mir das mit.“

Der letzte Punkt ist der wichtigste. Ein quellengebundenes Tool senkt das Risiko erfundener Fakten, kann es aber nicht beseitigen. Mehr zu schärferen Anfragen findest du in unserer [Anleitung zum Prompt Engineering](@guide:prompt-engineering-guide).

**Erzeugte Lernhilfen sind Entwürfe.** Die Hilfeseite nennt Ausgabeformen wie Lernhilfen, Briefings, Audio-Zusammenfassungen und Mindmaps, verwandte Seiten behandeln Karteikarten und Quizze. Die Verfügbarkeit ändert sich, also schau dir die Optionen in deinem eigenen Notizbuch an.

| Ausgabe | Vor dem Vertrauen prüfen |
| --- | --- |
| Lernhilfe | Fehlende oder verzerrte Punkte |
| Karteikarten und Quizze | Falsche oder mehrdeutige Fragen |
| Audio-Zusammenfassung | Gesprochene Zusammenfassungen können Nuancen glätten |
| Briefing oder Bericht | Belege und Daten |
| Mindmap | Ob die Verbindungen zwischen den Ideen wirklich bestehen |

## Wo der Fall hätte schiefgehen können

Hätte einer dieser Punkte auf die Studentin zugetroffen, wäre derselbe Ablauf still gescheitert.

- Eine fehlende, veraltete oder falsche Quelle führt zu fehlenden, veralteten oder falschen Antworten. Das Tool kann nicht wissen, dass es eine neuere Auflage gibt.
- Eingescannte Handouts mit Spalten, Tabellen oder Fußnoten werden womöglich schlecht ausgelesen. Prüfe eine Tabelle stichprobenartig gegen das PDF.
- Vertrauliche oder persönliche Dokumente brauchen vorher eine Prüfung der Vorgaben. Lies Googles Bedingungen und die Regeln deiner Organisation, und sieh dir unseren Ratgeber [KI sicher nutzen](@guide:safety) an.
- Für Studienarbeiten gelten eigene Regeln. Halte dich an die Vorgaben deiner Einrichtung; unser Beitrag [KI-Tools für Studenten](@guide:ai-tools-for-students) behandelt das.

Kostenlose Alternativen und Ergänzungen findest du in unserer Übersicht der besten kostenlosen KI-Tools. Wenn du an eine Grenze bei der Anzahl der Quellen oder der Dateigröße stößt, schau auf Googles aktuelle Hilfeseiten, denn Limits und Tarifmerkmale ändern sich.

## Zur Vertiefung: Behauptungsprotokoll und Zitatabweichung

Kopiere Tool-Ausgaben nie direkt in deine Arbeit. Protokolliere jede Behauptung, die du wirklich verwendest.

```text
| Behauptung (meine Worte) | Quelldatei | Seite / Abschnitt | Durch Öffnen der Stelle geprüft? | Notizen |
| ------------------------ | ---------- | ----------------- | -------------------------------- | ------- |
| <Behauptung>             | <Datei>    | <S. 12>           | ja / nein                        |         |
```

Ein Prompt, der das Protokoll füttert:

```text
Nenne die fünf wichtigsten Behauptungen zu <Thema>. Gib für jede an: die Behauptung in einem Satz,
den Namen der Quelle und den genauen stützenden Satz. Wenn eine Behauptung keine direkte Stütze hat, schreib „keine direkte Stütze“.
```

Der Fehler, auf den du achten solltest, ist die **Zitatabweichung**: Die zitierte Stelle liegt nahe an der Behauptung, stützt sie aber nicht. Lies den Satz, nicht nur die Seitenzahl. Auch das Retrieval hat einen blinden Fleck: Wird die richtige Stelle nie gefunden, kann sie in der Antwort fehlen, ohne dass du es erfährst. Bitte das Notizbuch deshalb aufzulisten, was es nicht finden konnte.

Welches Tool zu welcher Situation passt:

| Situation | Beste Wahl | Nachteil |
| --- | --- | --- |
| Viele Dateien, belegte Antworten nötig | Quellengebundenes Notizbuch | Aktuelle Quellenlimits des Tarifs prüfen |
| Ein kurzes Dokument | In einen beliebigen Assistenten einfügen | Schnell, aber ohne Belegansicht |
| Fakten jenseits deiner Dateien | Allgemeiner Assistent plus Webprüfung | Höheres Risiko erfundener Details |
| Vertrauliches Material | Keins von beiden, bis die Vorgaben geprüft sind | Anonymisieren oder weglassen |

**Wann dieser Rat NICHT gilt.** Wenn deine Quellen winzig sind oder du eine Antwort brauchst, die nicht darin steht, macht ein Notizbuch nur Umstände. Und ein Protokoll ist für beiläufiges Lesen übertrieben; nutze es, wenn du aus dem Ergebnis zitierst oder darauf eine Entscheidung stützt.

Bevor du dich auf eine Antwort verlässt, geh die [Checkliste zum KI-Faktencheck](@res:hallucination) durch. Sie gibt dir eine einfache Routine, um selbstsichere, aber falsche Aussagen zu erwischen.

## Das Wichtigste auf einen Blick

- NotebookLM, jetzt Gemini Notebook genannt, antwortet aus den Quellen, die du hinzufügst, und zeigt Belege direkt im Text.
- Ein Notizbuch pro Thema liefert klarere Antworten als ein bunter Dateihaufen.
- Frag nach Belegen und nach dem, was fehlt, und öffne die Belege dann selbst.
- Lernhilfen, Quizze und Audio-Zusammenfassungen sind Entwürfe zum Prüfen, keine fertigen Fakten.
- Limits, Funktionen und Namen ändern sich, also nimm Googles aktuelle Hilfeseiten als Referenz.

## Häufige Fragen

### Wofür wird NotebookLM verwendet?

Man stellt damit Fragen zu eigenen Dokumenten wie PDFs, Webseiten und Notizen, fasst sie zusammen und ordnet sie. Die Antworten stammen aus deinen Quellen und enthalten Belege. Studierende, Forschende und Berufstätige nutzen es, um große Lesestapel schneller zu verstehen.

### Ist NotebookLM dasselbe wie Gemini Notebook?

Google hat im Juli 2026 angekündigt, dass NotebookLM jetzt Gemini Notebook heißt. Bestehende Notizbücher und Links sollen weiter funktionieren, und manche Hilfeseiten und Tutorials verwenden noch den alten Namen. Einzelheiten zu deinem Konto stehen auf Googles aktuellen Seiten.

### Ist NotebookLM kostenlos?

Verfügbarkeit und Limits hängen von der Art deines Google-Kontos ab und ändern sich mit der Zeit, deshalb nennen wir hier keine Zahlen. Was enthalten ist, steht auf Googles aktuellen Hilfeseiten und in den Tarifdetails deines Kontos.

### Kann NotebookLM Fehler machen?

Ja. Die Bindung an Quellen verringert erfundene Antworten, verhindert aber nicht Fehllesungen, fehlenden Kontext oder Fehler durch schlecht ausgelesenen Text. Öffne die Belege und vergleiche mit dem Originaldokument.

### Kann ich private oder vertrauliche Dokumente hochladen?

Nur wenn du das Recht hast, sie zu teilen, und die Datenschutzbedingungen des Produkts sowie die Vorgaben deiner Organisation gelesen hast. Wenn du unsicher bist, lade die Datei nicht hoch. Nutze öffentliches oder anonymisiertes Material, während du das Tool kennenlernst.
