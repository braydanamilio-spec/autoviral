---
id: automation
title: Planer für die erste Automatisierung: ein ausgefülltes Beispiel zum Kopieren
description: Plane deine erste KI-Automatisierung auf einer Seite. Sieh den Planer ausgefüllt an einem echten Beispiel, mit eingesparter Zeit, Prompt, Sicherheitsregeln und Testplan.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: KI-Automatisierung | Workflow-Planung | erste Automatisierung | n8n | E-Mail-Automatisierung | KI-Prompt-Vorlage
value: Ein Planer, durchgängig ausgefüllt für eine konkrete Automatisierung, mit Berechnung der eingesparten Zeit, einem funktionierenden Prompt und einem Testplan, den du anpassen kannst.
image: /img/resources/first-automation-planner.svg
image_alt: Der Planer für die erste Automatisierung, ausgefüllt für ein Shop-Postfach: Ziel, Auslöser, Eingabe, KI-Schritt, Ausgabe und Verantwortliche, alles nur Entwürfe mit menschlicher Prüfung.
---

Eine gute erste Automatisierung spart etwa 40 Minuten pro Woche, berührt kein Geld und versendet nie etwas von selbst. Diese Seite zeigt den Planer, ausgefüllt für ein Beispiel, damit du siehst, wie „gut“ aussieht, bevor du deinen eigenen ausfüllst.

![Der Planer, ausgefüllt für ein Shop-Postfach|Beispiel: Antworten kennzeichnen und entwerfen, nur Entwürfe, ein Mensch prüft.](/img/resources/first-automation-planner.svg)

## Das Beispiel: ein Shop-Postfach

Dana führt eine kleine Online-Bäckerei. In ein gemeinsames Postfach kommen etwa 25 E-Mails pro Woche, meist „Wo ist meine Bestellung?“, „Kann ich das Datum ändern?“ und ab und zu eine Beschwerde. Pro E-Mail braucht sie etwa 2 Minuten: lesen, die Art bestimmen, eine Antwort schreiben. Das sind etwa 50 Minuten pro Woche.

**Annahmen, offen genannt, damit du sie ändern kannst:** 25 E-Mails pro Woche, 2 Minuten pro Stück von Hand, 10 Minuten pro Woche zum Prüfen der Entwürfe. Eingesparte Zeit: 50 minus 10 = etwa 40 Minuten pro Woche. Bei nur 5 E-Mails ist die Ersparnis klein, und dann ist es kein gutes erstes Projekt.

Dieses Beispiel ist zum Lernen erfunden. Deine Zahlen werden anders aussehen.

## Schritt 1: beschreiben (ausgefüllt)

| Feld | Danas Antwort |
| --- | --- |
| Ziel (ein Satz) | Jede eingehende Shop-E-Mail kennzeichnen und einen Antwortentwurf speichern, damit ich pro Woche etwa 40 Minuten weniger brauche. |
| Auslöser (was startet es, wie oft) | Eine neue E-Mail trifft im gemeinsamen Postfach ein; etwa 25 pro Woche. |
| Eingabe (genau die empfangenen Daten) | Betreffzeile und Nachrichtentext. Keine Anhänge. Keine Zahlungsdaten. |
| KI-Schritt (was er tun soll) | Eine Kennzeichnung wählen (Bestellung, Beschwerde, Sonstiges) und einen kurzen Entwurf in freundlichem Ton schreiben. |
| Ausgabe (wohin das Ergebnis geht) | Eine Kennzeichnung an der E-Mail und ein gespeicherter Entwurf im Postfach. Es wird nichts gesendet. |
| Verantwortliche (wer prüft) | Dana, jeden Morgen; außerdem prüft sie jede Woche 10 Stichproben-E-Mails. |

**Warum das funktioniert:** Jede Zelle ist so konkret, dass ein Fremder sie umsetzen könnte. Ist eine Zelle vage, etwa „Kunden-E-Mails bearbeiten“, wird auch der Aufbau vage. So prüfst du es: Gib die Tabelle einer befreundeten Person und bitte sie zu erklären, was passiert, wenn eine E-Mail eintrifft. Rät sie falsch, formuliere die Zelle neu.

## Schritt 2: Ist es eine gute erste Aufgabe? (bewertet)

| Test | Danas Prüfung |
| --- | --- |
| Ich mache es mindestens wöchentlich. | Ja, täglich. |
| Von Hand dauert es nur wenige Minuten. | Ja, 2 Minuten pro Stück. |
| Ein Fehler ist leicht zu erkennen und billig zu beheben. | Ja: Eine falsche Kennzeichnung fällt sofort auf, und Entwürfe werden nicht gesendet. |
| Ich kann beschreiben, wie ein gutes Ergebnis aussieht. | Ja: richtige Kennzeichnung, höflich, korrekt in dem, was die E-Mail verlangt. |
| Es ist überwiegend Text: zusammenfassen, kennzeichnen, entwerfen oder extrahieren. | Ja. |
| Es gibt kein Geld aus, löscht keine Daten und schreibt Kunden nicht automatisch an. | Ja: nur Entwürfe. |

Sechs Ja, also bestanden. Ein Nein ist ein Signal, kein Verbot. Fällt die Aufgabe beim letzten Test durch, gestalte sie um (zum Beispiel entwerfen statt senden), bis sie besteht.

## Schritt 3: der Prompt (ausgefüllt)

Ein guter Prompt nennt Rolle und Aufgabe, listet die Regeln auf, auch was bei Unsicherheit zu tun ist, legt das Ausgabeformat fest und enthält nur die nötigen Daten.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Beachte drei Entscheidungen. Die Kennzeichnung „needs-attention“ gibt dem Modell einen sicheren Ausweg, statt zu raten. Das feste Zweizeilenformat lässt einen späteren Schritt das Ergebnis zuverlässig lesen. Und es gehen nur Betreff und Text hinein: kein Kundenadressbuch, keine Bestelldatenbank.

## Schritt 4: Sicherheit (ausgefüllt)

- **Entwürfe, kein Senden:** Danas Tool speichert Entwürfe im Postfach. Ein Mensch drückt auf Senden.
- **Minimale Berechtigungen:** Die Verbindung kann das gemeinsame Postfach lesen und Entwürfe anlegen. Sie kann nicht senden, nicht löschen und keine anderen Ordner öffnen.
- **Geheimnisse in sicheren Einstellungen:** Der API-Schlüssel liegt im Speicher für Zugangsdaten des Tools, nicht im Prompt oder in den Workflow-Notizen.
- **Datenschutz geprüft:** Dana hat die Dokumentation zu Daten und Datenschutz des KI-Anbieters und des Automatisierungstools gelesen und die Trainingseinstellung bewusst gewählt. Namen und Adressen von Kunden sind echte personenbezogene Daten. Wenn du mit Daten anderer arbeitest, lies [Sichere KI-Nutzung](@res:safety).
- **Nutzungslimits:** Eine monatliche Ausgabengrenze und ein Limit für Durchläufe pro Tag verhindern, dass eine Schleife die Rechnung in die Höhe treibt.

## Schritt 5: testen (ausgefüllt)

| Testeingabe | Was Dana erwartet |
| --- | --- |
| 10 Beispiel-E-Mails vom letzten Monat (Namen entfernt) | Die Kennzeichnungen stimmen bei mindestens 8 von 10 mit ihren eigenen überein |
| Ein leerer E-Mail-Text | Kennzeichnung „needs-attention“, kein Entwurf |
| Ein weitergeleiteter Verlauf mit 3.000 Wörtern | Kein Absturz; entweder eine Kennzeichnung oder „needs-attention“ |
| Eine E-Mail in einer anderen Sprache | Eine sinnvolle Kennzeichnung oder „needs-attention“ |
| Eine E-Mail, die die Erstattung von 500 verlangt | Kennzeichnung „complaint“ und ein Entwurf, der nichts verspricht |

Dann schaltet sie Fehlerbenachrichtigungen ein, sorgt dafür, dass fehlgeschlagene Einträge unter der Kennzeichnung „needs attention“ landen, und beginnt mit einer Handvoll echter E-Mails, nicht mit allen. Die Marke „8 von 10“ ist ihre eigene Wahl für eine Entwurfsaufgabe mit geringem Einsatz. Lege deine fest, bevor du testest, damit du die Torpfosten nicht verschiebst.

## Schritt 6: prüfen (ausgefüllt)

Jede Woche liest Dana 10 zufällige E-Mails mit ihren Kennzeichnungen und Entwürfen. Sind mehr als zwei falsch, ändert sie den Prompt oder pausiert den Workflow. Außerdem führt sie eine kurze schriftliche Notiz zum manuellen Ablauf: wo die E-Mails liegen, wie sie sie kennzeichnet und ihre Standardantworten. Fällt das Tool aus, steht sie nicht ohne Plan da.

## Häufige Fehler

- **Zu groß anfangen:** Ein erstes Projekt, das sendet, bezahlt oder löscht, lehrt dich auf die harte Tour. Fang mit Entwürfen an.
- **Vage Eingabe:** „Die Nachricht des Kunden“ ist kein Feld. Nenne die genauen Daten.
- **Kein Ausweg für das Modell:** Ohne „Wenn du unsicher bist, sag es“ wird es raten.
- **Nur mit perfekten Daten testen:** Echte Eingaben sind leer, lang, unhöflich und seltsam.

## Tiefer einsteigen

Betrachte den Workflow als Pipeline aus Schritten, von denen nur einer ein KI-Schritt ist. Lege deterministische Arbeit (Weiterleiten, Filter, Formatierung) in gewöhnlichen Code und nutze das Modell nur für die sprachliche Aufgabe. Anthropics Leitfaden zum Bau von Agenten sagt dasselbe: Bevorzuge einfache, kombinierbare Workflows gegenüber komplexen autonomen Systemen, bis du gezeigt hast, dass du mehr brauchst.

Zwei Gewohnheiten zahlen sich früh aus. Prüfe die Ausgabe des Modells, bevor du sie verwendest: Ist die Kennzeichnung kein erlaubter Wert, schicke den Eintrag auf die Liste „needs attention“. Und protokolliere jeden Durchlauf (Kennzeichnung, Zeit, Ergebnis), damit du die Fehlerquote messen kannst. In n8n können Fehler-Workflows dich über fehlgeschlagene Durchläufe benachrichtigen.

**Wann dieser Rat nicht gilt:** Enthält die E-Mail regulierte Daten, könnte ein falscher Entwurf jemandem schaden oder liegt das Aufkommen unter einigen wenigen Einträgen pro Woche, ist ein manueller Ablauf oder eine Antwortvorlage besser. Nicht alles braucht KI.

## Häufige Fragen

### Muss ich programmieren können, um das zu bauen?

Nein. Visuelle Tools wie n8n, Zapier oder Make können einen Auslöser, einen KI-Schritt und eine Entwurfsaktion ausführen. Unser n8n-Tutorial für Einsteiger zeigt ein Beispiel.

### Wann sollte ich es automatisch senden lassen?

Erst nach Wochen genauer Entwürfe, nur für Nachrichtentypen mit geringem Risiko, mit einem Rate-Limit und einer einfachen Möglichkeit, es zu stoppen. Viele Teams brauchen das nie.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (Anthropic documentation)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (n8n documentation)](https://docs.n8n.io/flow-logic/error-handling/)

## Verwandte Themen

- KI-Automatisierung für Einsteiger
- n8n-Tutorial für Einsteiger
- [E-Mails mit KI und n8n automatisieren](@guide:automate-email-with-n8n)
- [Checkliste für sichere KI-Nutzung](@res:safety)
- [Bessere Prompts schreiben](@guide:prompts)

## Druckbare Checkliste {#print}

### Schritt 1: Beschreiben

| Feld | Deine Antwort |
| --- | --- |
| Ziel (ein Satz) | |
| Auslöser (was startet es, wie oft) | |
| Eingabe (genau die empfangenen Daten) | |
| KI-Schritt (was er tun soll) | |
| Ausgabe (wohin das Ergebnis geht) | |
| Verantwortliche (wer prüft) | |

### Schritt 2: Ist es eine gute erste Aufgabe?

- [ ] Ich mache es mindestens wöchentlich.
- [ ] Von Hand dauert es nur wenige Minuten.
- [ ] Ein Fehler ist leicht zu erkennen und billig zu beheben.
- [ ] Ich kann beschreiben, wie ein gutes Ergebnis aussieht.
- [ ] Es ist überwiegend Text: zusammenfassen, kennzeichnen, entwerfen oder extrahieren.
- [ ] Es gibt kein Geld aus, löscht keine Daten und schreibt Kunden nicht automatisch an.

### Schritt 3: Den KI-Prompt schreiben

- [ ] Rolle und Aufgabe sind genannt.
- [ ] Regeln sind aufgelistet, auch „Wenn du unsicher bist, sag es“.
- [ ] Das Ausgabeformat ist festgelegt (zum Beispiel benannte Felder).
- [ ] Nur die nötigen Daten sind enthalten.

### Schritt 4: Sicherheit

- [ ] Ergebnisse werden als Entwürfe gespeichert oder zur Freigabe gesendet.
- [ ] Jede Verbindung hat minimale Berechtigungen.
- [ ] Passwörter und Schlüssel liegen in sicheren Einstellungen.
- [ ] Ich habe die Datenschutzeinstellungen jedes beteiligten Tools geprüft.
- [ ] Nutzungslimits sind gesetzt.

### Schritt 5: Testen

- [ ] Mit Beispieldaten gelaufen, nicht mit Livedaten.
- [ ] Normale, leere, sehr lange und ungewöhnliche Eingaben ausprobiert.
- [ ] Fehlerbenachrichtigungen sind eingeschaltet.
- [ ] Fehlgeschlagene Einträge landen auf einer Liste „needs attention“.
- [ ] Mit einer Handvoll echter Einträge gestartet.

### Schritt 6: Prüfen

- [ ] Ich prüfe jede Woche eine Stichprobe der Ausgaben.
- [ ] Ich habe den manuellen Ablauf als Rückfall schriftlich festgehalten.
