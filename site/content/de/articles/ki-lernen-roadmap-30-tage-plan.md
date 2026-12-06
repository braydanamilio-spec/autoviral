---
id: ai-learning-roadmap
title: KI lernen: Dein 30-Tage-Plan, gebaut in 1 Stunde
description: Eine KI-Lern-Roadmap, die du in unter einer Stunde selbst baust: sechs Meilensteine ergeben einen 30-Tage-Plan, ein Lerntagebuch und einen ersten Schritt.
date: 2027-01-25
publish_at: 2027-01-25T09:00
order: 130
category: basics
tags: Roadmap|Lernen|Einsteiger
tagkeys: roadmap|learning|beginners
flow: Woche 1 Grundlagen>Woche 2 Prompting>Woche 3 Tools>Woche 4 Workflow>Weiter üben
glance: Dauer=30 Tage, etwa 20 Minuten täglich|Ergebnis=Ein eigener, funktionierender Workflow|Niveau=Ohne Programmieren
anchors: KI Lern-Roadmap|KI-Roadmap für Einsteiger|KI Schritt für Schritt lernen|wie lernt man KI von Grund auf
sources: Google Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, prompts, agents, free-workflow
level: Einsteiger
verified: 2026-12-02
value: Eine Zeitbudget-Rechnung, ein kopierfertiges Lerntagebuch mit Spalte „wie ich es geprüft habe“ und eine Entscheidungstabelle für die nächsten 30 Tage (nutzen, automatisieren oder bauen).
format: mini-project
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Warum weißt du nach sechs offenen Tabs, drei halb gesehenen Kursen und einem Stapel Newslettern weniger über KI als vorher? Weil Information noch kein Weg ist. Was hilft, ist ein kurzer Plan mit einer Reihenfolge, ein Ort zum Notieren des Gelernten und eine Methode, um zu belegen, dass es funktioniert hat.

Dieses Mini-Projekt baut genau das, in 45 bis 60 Minuten. Am Ende hast du eine einseitige **KI-Lern-Roadmap** für die nächsten 30 Tage (etwa zwanzig Minuten am Tag, ohne Programmieren), ein Lerntagebuch und Tag 1 schon erledigt. Du wirst nach dem Monat kein Experte sein, aber du verstehst die zentralen Ideen, schreibst nützliche Prompts, nutzt Tools sicher und hast einen eigenen Workflow.

## Was du baust

Du brauchst eine Notiz-App oder eine Textdatei, einen Kalender und ein kostenloses Assistenten-Konto. Die fertige Roadmap ist eine Notiz mit vier Teilen: ein Zeitbudget, eine Vier-Wochen-Tabelle, ein Tagebuch, das du täglich ausfüllst, und eine gewählte Richtung für die Zeit nach Tag 30.

Das passt zu dir, wenn du schon ein paar Mal einen Chat-Assistenten benutzt hast und ihn besser nutzen willst, das Vokabular ohne Informatikstudium lernen möchtest und kleine praktische Projekte langen Vorlesungen vorziehst. Wenn du Modelle für maschinelles Lernen von Grund auf bauen willst, brauchst du einen tieferen Weg in Mathematik und Programmierung, und Googles [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) ist dafür später ein angesehener Einstieg. Diese Roadmap dreht sich darum, KI gut zu **nutzen**.

## Der Bau: sechs Meilensteine

### Meilenstein 1 (5 Minuten): Zeitbudget festlegen

Zwanzig Minuten über 30 Tage sind 600 Minuten, also 10 Stunden. Schreib diese Zahl oben in deine Notiz. Wenn du vier Tage verpasst, sind es 26 Einheiten, etwa 8,7 Stunden, immer noch genug, weil die Projekte klein sind. Wenn dein Kalender nur zwei 20-Minuten-Termine pro Woche zulässt, strecke den Plan auf rund 15 Wochen, statt zu hetzen, denn die Reihenfolge der Themen zählt mehr als das Tempo.

**Erwartetes Ergebnis:** eine Zeile in deiner Notiz, etwa „20 Min. x 30 Tage = 600 Min.“, und eine Zahl von Einheiten, die du ehrlich für machbar hältst.

### Meilenstein 2 (10 Minuten): Lerntagebuch anlegen

Lege eine zweite Notiz an und füge diese Kopfzeile ein:

```
Datum | was ich getan habe (Anleitung / Übung) | eine Sache, die ich jetzt erklären kann | wie ich geprüft habe, dass es stimmt
[DATUM] | [z. B. Tag 5, Halluzinations-Übung] | [ein Satz] | [z. B. die 3 Quellen gesucht, 1 existierte nicht]
```

Auf die letzte Spalte kommt es an. „Ich habe es geprüft“ macht aus Lesen einen Beleg und gewöhnt dich daran, Ausgaben zu verifizieren.

**Erwartetes Ergebnis:** ein leeres Tagebuch mit den vier Spalten, dort gespeichert, wo du es täglich siehst.

### Meilenstein 3 (20 Minuten): Die vier Wochen ausfüllen

Kopiere diese Tabelle in deine Roadmap-Notiz, öffne jede Anleitung einmal, um zu prüfen, ob es die richtige ist, und lösche alles, was du lieber auslässt. Mach dir keine Sorgen um lückenlose Teilnahme: Wenn du drei Tage verpasst, mach dort weiter, wo du aufgehört hast.

| Woche | Thema und tägliche Schritte | Wochenprojekt |
| --- | --- | --- |
| 1 (Tage 1 bis 7) | Grundlagen. Überflieg das [KI-Glossar](@guide:ai-glossary) und markiere zehn unbekannte Begriffe; lies, [was Tokens sind](@guide:tokens), und schätze die Tokens einer E-Mail; lies, [wie ein LLM funktioniert](@guide:llm-explained); lies über das [Kontextfenster](@guide:context) und teste es in einem langen Chat; lies den [Leitfaden zu Halluzinationen](@guide:hallucination) und prüfe drei Quellen, die ein Assistent dir nennt; erkläre einen Chatbot in einem Absatz; wiederhole | Ein einseitiger Spickzettel mit deinen zehn Begriffen |
| 2 (Tage 8 bis 14) | Prompting. Lies die [Anleitung zum Prompt Engineering](@guide:prompt-engineering-guide) und notiere Ziel, Kontext, Einschränkungen, Format; schreibe einen vagen Prompt mit allen vieren neu; stelle eine Frage auf drei Arten; probiere die [Prompt-Anleitung für Einsteiger](@guide:prompts); baue ein Gerüst aus [Prompt-Vorlagen für die Arbeit](@guide:prompt-templates-for-work); bitte den Assistenten, deinen Plan zu hinterfragen; behalte deine fünf besten | Fünf wiederverwendbare Prompts für Aufgaben, die du wirklich erledigst (OpenAIs [Leitfaden zum Prompt Engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) hilft, wenn einer schwach abschneidet) |
| 3 (Tage 15 bis 21) | Tools und Vertrauen. Lies über die besten kostenlosen KI-Tools und wähle zwei; erledige eine Aufgabe in beiden (unsere [Anleitung zur Modellwahl](@guide:choosing-an-ai-model) liefert eine Methode); prüfe die Datenschutzeinstellungen mit der [KI-Datenschutz-Checkliste](@guide:ai-privacy-checklist); lies [KI sicher nutzen](@guide:safety) und schreibe deine Liste „niemals einfügen“; kombiniere Tools in einer Aufgabe; lies über [KI-Agenten](@guide:agents); räume deine Notizen auf | Ein einseitiges Blatt „Tools und Vertrauen“: Tools, Stärken, geprüfte Einstellungen, Daten, die du nie einfügst |
| 4 (Tage 22 bis 28) | Workflow. Wähle eine wöchentliche Aufgabe, etwa Besprechungsnotizen in To-dos zu verwandeln; skizziere Eingabe, Prompt, Prüfung, Ausgabe und wo ein Mensch kontrolliert; führe sie von Hand aus; verbessere den schwächsten Schritt; schreibe eine Anleitung; sieh dir optional an, wie n8n für Einsteiger einen Schritt automatisieren könnte; miss die Zeit im Vergleich zum alten Weg | Ein dokumentierter Workflow |

Die Tage 29 und 30 sind der Rückblick (siehe Meilenstein 6).

**Erwartetes Ergebnis:** eine Roadmap-Notiz mit vier Wochen, jede mit Thema und Projekt, und anklickbaren Links.

### Meilenstein 4 (5 Minuten): In den Kalender eintragen

Plane 30 Termine zu je zwanzig Minuten ein, oder die Zahl aus Meilenstein 1, jeden Tag zur selben Zeit. Benenne jeden Termin mit seiner Tagesnummer. Kurze, wiederholte Einheiten schlagen den Wochenend-Marathon, und an echten Aufgaben zu üben (E-Mails, Notizen, Pläne, die du schon hast) schlägt Spielbeispiele.

**Erwartetes Ergebnis:** Kalendereinträge „KI Tag 1“ bis „KI Tag 30“, der erste für morgen.

### Meilenstein 5 (15 Minuten): Tag 1 jetzt erledigen

Öffne das Glossar, markiere zehn Begriffe, die du nicht kanntest, und trage die erste Zeile ins Tagebuch ein, samt der Art, wie du geprüft hast (zum Beispiel „drei Begriffe ohne Nachsehen laut neu erklärt“).

**Erwartetes Ergebnis:** eine ausgefüllte Tagebuchzeile und eine Liste mit zehn Begriffen. Wenn das länger als zwanzig Minuten gedauert hat, sind deine Tagesschritte zu groß: Teile sie.

### Meilenstein 6 (5 Minuten): Entscheiden, was nach Tag 30 kommt

An den Tagen 29 und 30 blickst du zurück und fragst: Welche Ideen kann ich jetzt erklären, welche Prompts und Tools habe ich wiederverwendet, wo hat mich die KI im Stich gelassen und wie habe ich es bemerkt, was würde ich als Nächstes automatisieren, und was verstehe ich noch nicht? Wähle die Richtung jetzt, damit du sie später anpassen kannst:

| Dein Ziel | Nächste 30 Tage | Abwägung |
| --- | --- | --- |
| KI im Job besser nutzen | Prompting vertiefen, zwei weitere Workflows bauen | Schnellster Nutzen, wenig technische Tiefe |
| Inhalte erstellen | [KI für YouTuber](@guide:ai-for-youtube-creators) oder ein [KI-Schreibworkflow](@guide:ai-content-writing-workflow) | Praktisch, braucht aber Gewohnheiten beim Faktencheck |
| Wiederkehrende Aufgaben automatisieren | Ein No-Code-Tool wie n8n, eine Automatisierung nach der anderen | Verlangt Sorgfalt bei Berechtigungen und Daten |
| Produkte oder Modelle bauen | Programmieren und der Google Machine Learning Crash Course | Viel länger; echte Mathematik und echter Code |
| KI-Einsatz leiten oder regeln | Lektüre zu Risiko und Richtlinien, etwa das [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | Weniger praktisch, mehr Urteilsvermögen |

**Erwartetes Ergebnis:** eine gewählte Zeile, unten in deiner Roadmap-Notiz notiert.

## Wenn es nicht geklappt hat

- **Du hast drei Tage ausgelassen und fühlst dich im Rückstand.** Mach bei der nächsten Tagesnummer weiter. Der Plan bestraft keine Lücken, und die Reihenfolge zählt mehr als das Datum.
- **Zwanzig Minuten reichen nicht für die Schritte eines Tages.** Verteile den Tag auf zwei Einheiten und strecke den Plan auf rund 15 Wochen, wie in Meilenstein 1.
- **Du fügst ständig neue Videos und Tools hinzu.** Schließe zuerst das Projekt dieser Woche ab und vergleiche Tools nur einmal, in Woche 3. Unsere [Anleitung zur Modellwahl](@guide:choosing-an-ai-model) erklärt, warum ständiges Wechseln mehr kostet, als es bringt.
- **Du kannst nicht sagen, wie du etwas geprüft hast.** Trag es noch nicht ein. Eine flüssige Antwort ist keine verifizierte, also geh zurück und prüfe.
- **Du bist unsicher, was man gefahrlos einfügen kann.** Lege die Liste „niemals einfügen“ früh an und übe mit erfundenem oder öffentlichem Material.

## Zur Vertiefung: warum dieser Aufbau

Die Reihenfolge ist Absicht: zuerst Vokabular, damit Tokens, Kontextfenster und Halluzinationen die meisten späteren Überraschungen erklären; dann Prompting, die Fähigkeit mit der größten Hebelwirkung, weil sie jeden anderen Schritt verbessert; dann Tools und Datenschutz; dann ein Workflow, den du dokumentierst. Googles [Machine Learning Glossary](https://developers.google.com/machine-learning/glossary) ist ein gutes Nachschlagewerk, wenn ein Begriff in einer Anleitung unbekannt ist.

### Wann dieser Rat nicht gilt

Wenn du beruflich ins Machine-Learning-Engineering wechselst, sind 30 Tage Tool-Nutzung nur der erste Schritt, und du brauchst Mathematik und Programmierung. Wenn dein Arbeitgeber KI-Tools einschränkt, befolge die Richtlinie und übe nur mit öffentlichem Material. Wenn du schon gut promptest, überspring Woche 2 und nutze die Zeit für Woche 4.

## Starte heute deine erste Woche

Öffne die kostenlose [Workflow-Vorlage](@res:free-workflow), kopiere sie in eine Notiz-App neben dein Tagebuch und plane deinen ersten 20-Minuten-Termin für morgen.

## Das Wichtigste in Kürze

- Ein kurzer, strukturierter Plan schlägt einen endlosen Strom von Inhalten.
- Zuerst Grundlagen, dann Prompting, dann Tools und Vertrauen, dann ein dokumentierter Workflow.
- Führe ein Tagebuch mit der Spalte „wie ich geprüft habe“ und verifiziere, bevor du vertraust.
- Lege früh Datenschutzgewohnheiten fest und vergleiche Tools einmal, nicht wöchentlich.
- Wähle deine nächste Richtung, bevor Tag 30 endet.

## Häufige Fragen

### Wie lange dauert es als Einsteiger, KI zu lernen?

Den guten Umgang mit KI-Tools kannst du in etwa einem Monat mit kurzen täglichen Einheiten lernen. KI-Ingenieur oder Forscher zu werden, dauert viel länger und verlangt mehr Mathematik und Programmierung.

### Muss ich programmieren können, um KI zu lernen?

Nicht, um Assistenten zu nutzen, Prompts zu schreiben oder einfache Workflows zu bauen. Programmieren wird wichtig, wenn du Modelle oder eigene Anwendungen bauen willst.

### Was sollte ich über KI zuerst lernen?

Beginne mit dem Grundvokabular: Tokens, Kontextfenster und Halluzinationen. Geh dann zum Prompting über, das fast jede andere Aufgabe verbessert.

### Mit welchem KI-Tool sollten Einsteiger anfangen?

Jeder große Assistent mit kostenlosem Tarif ist ein guter Ausgangspunkt. Probiere zwei aus, vergleiche sie an einer Aufgabe, die dir wichtig ist, und prüfe aktuelle Tarifgrenzen und Datenschutzeinstellungen, bevor du dich festlegst.

### Wie halte ich mit den schnellen KI-Neuigkeiten Schritt?

Du musst sie nicht täglich verfolgen. Lerne die Grundlagen, überprüfe deine Tools monatlich und nutze die offizielle Dokumentation der Anbieter für aktuelle Funktionen und Preise.
