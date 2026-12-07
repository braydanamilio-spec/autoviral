---
id: hallucination
title: Checkliste KI-Faktencheck: So prüfst du eine KI-Antwort
description: So überprüfst du eine KI-Antwort in 20 Minuten: ein durchgespielter Fall mit sechs Behauptungen, die acht Arten von Behauptungen, die du immer prüfen solltest, und eine druckbare Checkliste.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: KI-Halluzinationen | Faktencheck | KI-Antworten prüfen | Quellenangaben | Prompts für mehr Genauigkeit
value: Ein durchgespielter Fall zeigt genau, wie sechs Behauptungen in einer KI-Antwort geprüft, korrigiert oder gestrichen wurden, dazu die Arten von Behauptungen, die du jedes Mal prüfen solltest.
image: /img/resources/ai-fact-check-checklist.svg
image_alt: Tabelle mit sechs Behauptungen aus einer KI-Antwort, jeweils mit der durchgeführten Prüfung und dem Ergebnis: zwei behalten, zwei korrigiert, zwei entfernt.
---

In einer KI-Antwort mit sechs Fakten sind oft zwei falsch oder nicht auffindbar. Das ist kein Versprechen für ein bestimmtes Modell. Es ist ein Grund, vor dem Veröffentlichen zu prüfen. Unten findest du erst einen durchgespielten Fall und dann die Checkliste dahinter.

![Sechs Behauptungen aus einer KI-Antwort und was die Prüfung ergab|Erfundenes Beispiel: ausgedachte Zahlen, echte Methode.](/img/resources/ai-fact-check-checklist.svg)

## Der Fall: ein Pitch mit sechs „Fakten“

**Klar gekennzeichnet: Das ist ein erfundenes Beispielszenario, kein reales Ereignis. Firma, Namen und Zahlen sind ausgedacht, um die Methode zu zeigen.**

Mai betreibt einen kleinen Laden, der E-Bikes verkauft. Am Freitag hat sie einen Termin bei der Bank. Am Mittwochabend bittet sie einen KI-Assistenten: „Gib mir einen kurzen Marktüberblick zu E-Bikes, mit Statistiken, einer wissenschaftlichen Quelle und einem Expertenzitat.“

Die Antwort kommt in Sekunden. Sie sieht ausgefeilt aus. Sie enthält sechs prüfbare Behauptungen:

1. Der E-Bike-Markt ist 2023 um 38 % gewachsen.
2. Eine Studie von „Chen und Ruiz“ aus dem Jahr 2022 zeigt, dass E-Bikes Autofahrten auf dem Arbeitsweg verringern.
3. Ein Zitat des CEO einer bekannten Marke: „Fahrer wollen Reichweite über alles.“
4. Ein Link zu einem Branchenbericht.
5. Die führende Marke wurde 2015 gegründet.
6. Ein typischer Akku hält 80 km.

Mai traut dem Tonfall nicht. Sie tut, was die Checkliste sagt: Sie markiert jede Behauptung, die sich prüfen lässt, und öffnet dann jede Quelle.

### Was sie herausfand (etwa 20 Minuten)

| # | Behauptung | Was sie tat | Ergebnis |
| --- | --- | --- | --- |
| 1 | 38 % Wachstum | Den ursprünglichen Marktbericht gesucht | Der Bericht nennt 12 %. **Korrigiert.** |
| 2 | Chen und Ruiz, 2022 | Titel und Autoren in einer Studiendatenbank gesucht | Diese Studie gibt es nicht. **Entfernt.** |
| 3 | CEO-Zitat | Im Interviewtranskript gesucht | Steht dort nicht. **Entfernt.** |
| 4 | Link zum Branchenbericht | Geöffnet, die passende Seite gelesen | Funktioniert und sagt, was die Antwort sagt. **Behalten.** |
| 5 | Gegründet 2015 | Offizielle Website der Marke geprüft | Stimmt. **Behalten.** |
| 6 | 80 km Akku | Datenblatt des Herstellers gelesen | 60 km bei diesem Modell. **Korrigiert.** |

Zwei behalten, zwei korrigiert, zwei entfernt. Achte auf das Muster. Die Antwort stimmte dort, wo sie *allgemein* war (ein Gründungsjahr, ein leicht auffindbarer Link). Sie lag daneben, wo sie *präzise und schwer nachzuschlagen* war: bei einem Prozentwert, einer Studie, einem Zitat.

Mai schickte ein sauberes Briefing mit drei soliden Fakten und einem Vermerk, woher jeder stammt. Die Bank fragte nach den 12 %. Sie hatte den Bericht geöffnet.

## Warum das immer wieder passiert

Ein Sprachmodell schreibt die wahrscheinlichsten nächsten Wörter. Es schlägt keine Fakten nach, es sei denn, du gibst ihm ein Suchwerkzeug oder deinen eigenen Text. Wenn es etwas nicht weiß, ist eine flüssige Vermutung genauso leicht zu erzeugen wie eine wahre Aussage. Eine falsche Antwort klingt deshalb genau wie eine richtige. Darum sagen wir: Flüssig heißt nicht wahr.

## Schritt 1: Bevor du fragst

Diese vier Gewohnheiten beseitigen viele Fehler, bevor sie entstehen.

- **Füge den Quelltext ein**, wenn die Antwort aus einem Dokument stammen muss. Dann fasst das Modell deinen Text zusammen statt seines Gedächtnisses. So prüfst du es: Frage „Welcher Satz belegt das?“ und finde ihn.
- **Sag: „Wenn du dir nicht sicher bist, sag es.“** Das gibt dem Modell einen sicheren Ausweg. So prüfst du es: Probiere es bei einer Frage, von der du weißt, dass sie keine Antwort hat; eine gute Antwort gibt das zu.
- **Bitte darum, keine Quellen, Links oder Zitate zu erfinden.** Das verhindert nicht alles, aber die Zahl der erfundenen Angaben sinkt. So prüfst du es: Kontrolliere, ob jeder Link sich öffnen lässt.
- **Halte die Aufgabe eng.** „Fasse diese Seite in fünf Stichpunkten zusammen“ ist sicherer als „Erzähl mir alles über E-Bikes.“ So prüfst du es: Zähle, wie viele Behauptungen du jetzt prüfen musst; weniger ist besser.

## Schritt 2: Die acht Arten von Behauptungen, die du immer prüfen solltest

| Art der Behauptung | Warum sie scheitert | So prüfst du sie |
| --- | --- | --- |
| Namen, Titel, Funktionen | Menschen wechseln Rollen; Namen werden vermischt | Offizielle Website oder verlässliches Verzeichnis |
| Zahlen und Statistiken | Plausible Ziffern lassen sich leicht erzeugen | Originalbericht oder Datensatz |
| Daten und aktuelle Ereignisse | Trainingsdaten haben einen Stichtag | Verlässliche Nachrichten oder offizielle Mitteilung |
| Quellenangaben und Studien | Titel können aus echten Wörtern zusammengesetzt sein | Titel und Autor in einer Bibliothek oder Datenbank suchen |
| Links | Adressen können richtig aussehen und ins Leere führen | Öffnen und den relevanten Teil lesen |
| Zitate | Das Modell umschreibt und setzt dann Anführungszeichen | Den Originaltext finden |
| Code, Befehle, Einstellungen | Optionen ändern sich je nach Version | Offizielle Dokumentation und ein Testlauf |
| Rechtliche, medizinische, finanzielle Punkte | Regeln hängen von Ort und Person ab | Fachperson oder offizielle Quelle |

## Schritt 3: Nach der Antwort

Arbeite diese Reihenfolge durch. Es ist dieselbe, die Mai benutzt hat.

1. **Markiere jede Behauptung, die sich prüfen lässt.** Wenn du nicht sagen kannst, was sie widerlegen würde, ist es eine Meinung, kein Fakt.
2. **Öffne jede Quelle und bestätige, dass sie sagt, was die Antwort behauptet.** Auch eine echte Quelle kann falsch wiedergegeben werden.
3. **Gleiche wichtige Punkte mit einer zweiten, unabhängigen Quelle ab.** Zwei Seiten, die voneinander abschreiben, sind eine Quelle.
4. **Frage bei Antworten zu Dokumenten: „Welcher Teil meines Textes belegt das?“** Finde diesen Teil dann selbst.
5. **Stelle die Frage anders noch einmal und vergleiche.** Wenn die Antworten voneinander abweichen, behandle beide als ungeprüft.
6. **Entferne oder entschärfe alles, was du nicht prüfen konntest.** „Berichten zufolge“ ist nur ehrlich, wenn es einen Bericht gibt.
7. **Notiere die Quellen, die du genutzt hast.** Nächste Woche erinnerst du dich nicht mehr.
8. **Lass Inhalte mit hohem Risiko von einer Fachperson prüfen.** Gesundheit, Recht, Geld und Sicherheit gehören dazu.

## Häufige Fehler

- **Nur die Behauptung prüfen, die seltsam aussieht.** Halluzinationen sehen oft gewöhnlich aus.
- **Dasselbe Modell fragen: „Bist du sicher?“** Es stimmt vielleicht zu oder kippt ohne neue Belege um. Nimm eine externe Quelle.
- **Einer Quelle trauen, nur weil es sie gibt.** Lies die Seite; viele falsche Behauptungen zitieren echte Dokumente.
- **Die Prüfung auslassen, weil das Tool eine Websuche hat.** Die Suche hilft, aber die Zusammenfassung dessen, was sie fand, kann trotzdem falsch sein.

## Vertiefung

Forschende beschreiben zwei grobe Arten von Halluzination: Ausgaben, die der gelieferten Quelle widersprechen, und Ausgaben, die sich durch keine Quelle belegen lassen. Deine erste Korrektur unterscheidet sich je nach Art. Bei der ersten Art schärfst du Kontext und Anweisungen. Bei der zweiten ergänzt du Retrieval oder Verifikation. Eine Übersichtsarbeit zum Forschungsfeld liefert die Systematik, und OpenAI hat eine Analyse veröffentlicht, die argumentiert, dass Training und Evaluation Raten gegenüber dem Eingeständnis von Unsicherheit belohnen, was erklären hilft, warum Modelle selbstsicher raten.

Retrieval-Augmented Generation (siehe [RAG für Einsteiger](@guide:rag)) verringert unbelegte Antworten, beseitigt sie aber nicht: Das Modell kann abgerufenen Text ignorieren, falsch lesen oder ihm zu sehr vertrauen. Protokolliere in deiner eigenen Pipeline jede Behauptung mit ihrer Quelle und teste nach jeder Änderung einen festen Fragensatz.

**Wo dieser Rat nicht gilt:** Für Brainstorming, Namensfindung oder erste Entwürfe verschwendet ein vollständiger Faktencheck Zeit. Passe den Aufwand an den Einsatz an. Ein falscher Witz kostet wenig; eine falsche Dosis nicht.

## Häufige Fragen

### Kann ich eine KI dazu bringen, nicht mehr zu halluzinieren?

Nein. Du kannst es mit Quelltext, engen Aufgaben und der Erlaubnis, „Ich weiß es nicht“ zu sagen, verringern, aber nicht beseitigen. Plane ein, alles zu prüfen, was wichtig ist.

### Gelten Quellenangaben einer KI mit Websuche als geprüft?

Nein. Öffne den Link und lies die passende Stelle. Die Quellenangabe zeigt, wo das Tool gesucht hat, nicht dass die Zusammenfassung stimmt.

### Wie lange sollte das Prüfen dauern?

Richte es nach dem Einsatz. Im Fall oben brauchten sechs Behauptungen etwa 20 Minuten. Ein lockerer Entwurf braucht vielleicht zwei Minuten Überfliegen.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Verwandte Inhalte

- [KI-Halluzinationen erklärt](@guide:hallucination)
- [KI sicher nutzen](@guide:safety)
- [RAG für Einsteiger](@guide:rag)
- [Checkliste sichere KI-Nutzung](@res:safety)
- [Bessere Prompts schreiben](@guide:prompts)

## Druckbare Checkliste {#print}

### Bevor du fragst

- [ ] Ich habe den Quelltext eingefügt, wenn die Antwort aus einem Dokument stammen muss.
- [ ] Ich habe dem Modell gesagt: „Wenn du dir nicht sicher bist, sag es.“
- [ ] Ich habe darum gebeten, keine Quellen, Links oder Zitate zu erfinden.
- [ ] Ich habe die Aufgabe eng und konkret gehalten.

### Behauptungen mit hohem Risiko: immer prüfen

| Art der Behauptung | So prüfst du sie |
| --- | --- |
| Namen, Titel, Funktionen | Offizielle Website oder verlässliches Verzeichnis |
| Zahlen und Statistiken | Originalbericht oder Datensatz |
| Daten und aktuelle Ereignisse | Verlässliche Nachrichten oder offizielle Mitteilung |
| Quellenangaben und Studien | Titel und Autor in einer Bibliothek oder Datenbank suchen |
| Links | Öffnen und den relevanten Teil lesen |
| Zitate | Den Originaltext finden |
| Code, Befehle, Einstellungen | Offizielle Dokumentation und ein Testlauf |
| Rechtliche, medizinische, finanzielle Punkte | Fachperson oder offizielle Quelle |

### Nach der Antwort

- [ ] Ich habe jede Behauptung markiert, die sich prüfen lässt.
- [ ] Ich habe jede Quelle geöffnet und bestätigt, dass sie sagt, was die Antwort behauptet.
- [ ] Ich habe wichtige Punkte mit einer zweiten, unabhängigen Quelle abgeglichen.
- [ ] Ich habe bei Antworten zu Dokumenten gefragt: „Welcher Teil meines Textes belegt das?“
- [ ] Ich habe die Frage anders noch einmal gestellt und die Antworten verglichen.
- [ ] Ich habe alles entfernt oder entschärft, was ich nicht prüfen konnte.
- [ ] Ich habe die genutzten Quellen notiert.
- [ ] Ich habe Inhalte mit hohem Risiko von einer Fachperson prüfen lassen.

### Warnsignale

- Sehr präzise Angaben zu einem abgelegenen Thema
- Quellen, die du nicht findest
- Antworten, die sich ändern, wenn du noch einmal fragst
- Selbstsicherer Ton ohne genannte Grundlage

### Merke

KI-Ausgabe ist ein Entwurf. Flüssig heißt nicht wahr.
