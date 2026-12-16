---
id: video-automation-basics
title: Eine lästige Aufgabe sicher automatisieren
description: Eine lästige Aufgabe sicher automatisieren. Zusammenfassung pro Kapitel, belegte Zahlen und Tipps zum direkten Umsetzen.
date: 2026-12-16
order: 900
category: basics
flow: Eine Aufgabe wählen>Trigger und Aktion>Kontrolle und Log>Mit Fake-Daten testen>Ein Mensch sagt ja
glance: Video=5:55, 8 Kapitel|Quellen=7 Primärquellen|Geprüft=2026-12-16
sources: Understand workflows / Build / n8n Docs|https://docs.n8n.io/build/understand-workflows;;Key concept glossary / n8n Docs|https://docs.n8n.io/key-concept-glossary;;Understand executions / Build / n8n Docs|https://docs.n8n.io/build/understand-workflows/understand-executions;;Pin and mock data / Build / n8n Docs|https://docs.n8n.io/build/work-with-data/pin-and-mock-data;;Handle errors gracefully / Build / n8n Docs|https://docs.n8n.io/build/flow-logic/handle-errors-gracefully;;Work with nodes / Build / n8n Docs|https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes;;Human-in-the-loop for tools / Build / n8n Docs|https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools
level: Einsteiger
verified: 2026-12-16
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: eine-lastige-aufgabe-sicher-automatisieren
status: draft_post
---

Welche drei Schritte darf eine Automatisierung nie allein ausführen? Senden, bezahlen und löschen. Heute wartet alles auf das Ja eines Menschen.

Diese Seite gehört zum Video. Zusätzlich zum Video bekommen Sie Zeitmarken pro Kapitel, eine Tabelle der Zahlen mit Quellen, einen vertiefenden Teil für Technikinteressierte und häufige Fragen.

{{video}}

Von Hand denkst du daran, machst jeden Schritt selbst und hoffst. Automatisch startet ein Trigger, Aktionen arbeiten, eine Kontrolle meldet.

Darum hat jede sichere Automatisierung drei Teile: einen Auslöser, der startet, eine Aktion und eine Kontrolle.

Der Plan: eine kleine Aufgabe wählen, Trigger, Aktion und Kontrolle ergänzen, mit Fake-Daten testen, dann einen Menschen fragen.

Heute wird nur geplant, noch nichts gebaut. Ein Satz und ein Stift reichen für das ganze Video.

## Teil 1: Eine Aufgabe wählen

*Im Video: 0:33–1:17*

Schritt eins: klein anfangen. Wähle eine langweilige, wiederkehrende Aufgabe, die du in einem Satz beschreiben kannst.

> Eine Aufgabe. Ein Satz.

Eine gute erste Aufgabe hat drei Merkmale: Sie wiederholt sich oft, die Schritte bleiben gleich, und ein Fehler ist leicht rückgängig zu machen.

- Wiederholt sich oft
- Immer gleiche Schritte
- Fehler leicht rückgängig

Zwei erfundene Ideen. Formularantworten jeden Montag kopieren ist klein und sicher. Ein Bot, der Bestellungen erstattet, nicht.

| Hier starten | Vorerst zu groß |
| --- | --- |
| Neue Antworten kopieren | Kunden antworten |
| Jeden Montag laufen | Bestellungen erstatten |
| Leicht rückgängig | Schwer rückgängig |

{{still:1}}

Zeilen kopieren, einen Bericht ablegen oder eine Liste aufräumen passen alle. Jedes wiederholt sich und lässt sich leicht rückgängig machen.

- Zeilen kopieren
- Bericht ablegen
- Liste aufräumen

Schreib es jetzt mit drei Lücken: Wenn das passiert, tu das, und sag mir das Ergebnis.

1. Wenn das passiert
2. Tu das
3. Sag mir das Ergebnis

*Unsere eigene Vorlage, passe sie an*

Zum Beispiel: Jeden Montag die neuen Antworten in eine Tabelle kopieren und sagen, wie viele Zeilen bewegt wurden.

Wenn du es nicht in einem Satz sagen kannst, ist es für den ersten Versuch zu groß. Mach es kleiner.

> Zu lang? Zu groß.

## Teil 2: Trigger und Aktion

*Im Video: 1:17–2:13*

Schritt zwei: der Trigger. Laut n8n-Doku starten Trigger einen Workflow als Reaktion auf bestimmte Ereignisse.

> Was startet es?

Und eine Regel aus derselben Doku: Jeder Produktions-Workflow braucht mindestens einen Trigger. Ohne Trigger kein Lauf.

> **MINDESTENS EINER**: Trigger in jedem Produktions-Workflow ([Quelle](https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes))

Es gibt drei gängige Trigger: einen Zeitplan zu festen Zeiten, einen Webhook bei eingehender Anfrage oder Polling.

- Zeitplan: feste Zeiten
- Webhook: Anfrage kommt
- Polling: neue Daten suchen

Unser Montagsbeispiel nutzt einen Zeitplan. Der Montag kommt, der Trigger feuert, und der Workflow startet von selbst.

1. Montag kommt
2. Trigger feuert
3. Workflow startet

*Ein Zeitplan-Trigger*

Schritt drei: die Aktion. Eine Aktion erledigt eine bestimmte Aufgabe, etwa Daten holen, ändern oder senden.

> Ein Job pro Schritt.

Halte deinen ersten Workflow klein: höchstens zwei oder drei Aktionen. Weniger Schritte heißt weniger Stellen, an denen etwas bricht.

> **2 ODER 3**: Aktionen im ersten Workflow (unser Rat) ([Quelle](https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes))

Denk in einer geraden Linie: die neuen Zeilen holen, die Werte aufräumen, dann in die Tabelle schreiben.

1. Zeilen holen
2. Werte aufräumen
3. In Tabelle schreiben

*Ein Node, ein Job*

Jeder Schritt ist ein Node, und jeder Node macht einen kleinen Job. So siehst du, wo ein Problem beginnt.

> Ein Node. Ein Job.

Lesen und Kopieren sind sicher. Senden, Bezahlen und Löschen verändern die Welt und lassen sich nicht immer zurücknehmen.

| Sicher | Riskant |
| --- | --- |
| Liste lesen | Nachricht senden |
| Wert kopieren | Geld ausgeben |
| Notiz an dich selbst | Etwas löschen |

{{still:2}}

## Teil 3: Kontrolle und Log

*Im Video: 2:13–2:55*

Schritt vier: die Kontrolle. Eine Automatisierung, die du nicht siehst, ist eine, der du nicht vertrauen kannst.

> Was lief? Hat es geklappt?

In n8n heißt ein Lauf eines Workflows Execution. Die Doku definiert sie als einen einzelnen Lauf.

> **EXECUTION**: ein einzelner Lauf eines Workflows ([Quelle](https://docs.n8n.io/key-concept-glossary))

Protokolliere bei jedem Lauf vier Dinge: wann er startete, wie er endete, wie viele Einträge er berührte und was sich änderte.

- Wann er startete
- Wie er endete
- Wie viele Einträge
- Was sich änderte

Die Liste der Executions zeigt die Läufe eines Workflows oder die Läufe über alle deine Workflows hinweg.

| Ein Workflow | Alle Workflows |
| --- | --- |
| Eigene Läufe | Jeder Lauf |
| Ein Problem finden | Das große Bild |

{{still:3}}

Schlägt ein Lauf fehl, kann n8n einen Fehler-Workflow starten. Er beginnt mit einem Error Trigger und kann dich alarmieren.

1. Lauf scheitert
2. Fehler-Workflow
3. Du wirst alarmiert

*Aus der n8n-Doku*

Ein Fehler-Workflow kann mehrere Workflows bedienen, sodass ein einziges Alarm-Setup alle überwachen kann.

> **1 → VIELE**: ein Fehler-Workflow, mehrere Workflows ([Quelle](https://docs.n8n.io/build/flow-logic/handle-errors-gracefully))

Stille ist kein Erfolg. Wenn du nichts hörst, öffne die Liste der Executions und sieh selbst nach.

> Stille ist kein Erfolg.

## Teil 4: Mit Fake-Daten testen

*Im Video: 2:55–3:46*

Schritt fünf: mit Fake-Daten testen. Richte eine neue Automatisierung nie auf echte Kunden oder echtes Geld.

> Erst Fake-Zeilen.

Mach zuerst ein paar Fake-Zeilen mit drei Sonderfällen: einem leeren Wert, einem sehr langen Namen und einem Duplikat.

- Ein leerer Wert
- Ein sehr langer Name
- Eine doppelte Zeile

n8n hat dafür eine Funktion namens Data Pinning. Sie speichert die Ausgabe eines Nodes, damit spätere Testläufe sie wiederverwenden.

> **PINNEN**: gespeicherte Daten beim Bauen nutzen ([Quelle](https://docs.n8n.io/build/work-with-data/pin-and-mock-data))

Einmal abrufen, die Ausgabe pinnen, dann beim Bauen wiederverwenden. So verbrauchst du keine Limits externer Dienste.

1. Einmal abrufen
2. Ausgabe pinnen
3. Beim Bauen nutzen

*Schont externe Limits*

Hier ein Beispiel: drei Fake-Zeilen, eine davon absichtlich kaputt. Lauf starten, dann das Ergebnis lesen.

Erwartet werden zwei geschriebene und eine markierte Zeile. Weichen die Zahlen ab, behebe es, bevor du echte Daten anfasst.

> **2 + 1**: geschrieben, markiert (erfundener Test) ([Quelle](https://docs.n8n.io/build/work-with-data/pin-and-mock-data))

Ein manueller Lauf startest du selbst im Editor. Ein Produktionslauf startet, wenn der Trigger feuert.

| Manueller Lauf | Produktionslauf |
| --- | --- |
| Du drückst den Knopf | Trigger feuert |
| Gepinnte Daten erlaubt | Gepinnte Daten ignoriert |
| Sicher wiederholbar | Echte Folgen |

{{still:4}}

Teste also zuerst von Hand. Veröffentliche erst, wenn der Fake-Lauf genau das erwartete Ergebnis liefert.

> Erst Fake-Lauf. Dann live.

## Teil 5: Ein Mensch sagt ja

*Im Video: 3:46–4:26*

Schritt sechs: Ein Mensch sagt ja. Alles, was sendet, bezahlt oder löscht, wartet zunächst auf eine Person.

> Senden, bezahlen, löschen: erst fragen.

So sieht Freigabe im n8n-Leitfaden aus: Der Workflow pausiert, eine Person sieht die Aktion, dann genehmigt oder lehnt sie ab.

1. Workflow pausiert
2. Person sieht Aktion
3. Ja oder Nein

*Aus dem n8n-Leitfaden*

{{still:5}}

Lehnt die Person ab, wird die Aktion abgebrochen. Nichts geht raus, und nichts wird bezahlt.

> **NEIN = STOPP**: eine abgelehnte Aktion wird abgebrochen ([Quelle](https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools))

Welche Schritte brauchen Freigabe? Vier Arten: an andere senden, etwas bezahlen, löschen oder überschreiben und Zugriff ändern.

- An andere senden
- Etwas bezahlen
- Löschen oder überschreiben
- Zugriff ändern

Hier eine erfundene Freigabe-Anfrage. Sie sagt genau, was passiert, und wartet dann auf Genehmigen oder Ablehnen.

Der Rat des Leitfadens: mit eingeschalteter Prüfung starten, Aufsicht mit wachsendem Vertrauen verringern. Im Zweifel Freigabe ergänzen.

> Erst Prüfung an.

## Teil 6: Tiefer einsteigen

*Im Video: 4:26–5:20*

Jetzt ein tieferer Blick. Drei Fallen erwischen die meisten Anfänger: gepinnte Daten, blinde Wiederholungen und zu viel Macht.

Falle eins: Gepinnte Daten verstecken Änderungen. Laut Doku ignorieren Produktions-Workflows gepinnte Daten und holen frische.

- Test klappt mit Pin
- Produktion ignoriert ihn
- Live-Daten können abweichen

Ein Test mit gepinnten Daten kann live also scheitern. Pin lösen, dann eine kleine echte Stichprobe nur lesend testen.

1. Pin lösen
2. Kleine echte Stichprobe
3. Nur lesend testen

*Vor dem Veröffentlichen*

Falle zwei: Eine Wiederholung ist keine Lösung. Die Einstellung Retry On Fail führt einen Node erneut aus, bis er klappt.

> Retry ist keine Lösung.

Ein Lesen zu wiederholen ist okay. Ein Senden zu wiederholen kann doppelt senden. Das ist unsere Überlegung, entscheide pro Schritt.

| Retry ist okay | Retry ist riskant |
| --- | --- |
| Liste lesen | Nachricht senden |
| Seite abrufen | Eintrag anlegen |
| Status prüfen | Rechnung zahlen |

{{still:6}}

Die Einstellung On Error lässt einen Node den Workflow stoppen oder fortfahren. Unsere Sicht: Riskante Schritte sollten stoppen.

- Workflow stoppen
- Oder fortfahren
- Riskant: stoppen

Falle drei: zu viel Macht. Credentials sind gespeicherte Zugangsdaten, mit denen ein Node einen Dienst erreicht.

> Weniger Zugriff, weniger Risiko.

Gib jedem Workflow den engsten Zugriff, der den Job erledigt, und füge nie ein Passwort in eine Notiz ein.

1. Job benennen
2. Nur das erlauben
3. Keine Passwörter

*Der engste Zugriff, der klappt*

## Teil 7: Ab jetzt läuft deine erste Automatisierung sicher

*Im Video: 5:20–5:55*

Nächste Folge: wie du KI-gemachte Betrugsmaschen erkennst.

> Weiter: KI-Betrug erkennen

Zum Schluss: eine kleine Aufgabe wählen, Trigger, Aktion und Kontrolle ergänzen, mit Fake-Daten testen und einen Menschen fragen.

- Kleine Aufgabe wählen
- Trigger wählen
- Aktion und Kontrolle
- Mit Fake-Daten testen
- Mensch gibt Riskantes frei

Probier das heute: Schreib eine langweilige Aufgabe als Satz auf, markiere den riskanten Schritt und ergänze eine menschliche Kontrolle.

1. Satz schreiben
2. Riskanten Schritt markieren
3. Menschen einbauen

*Zehn Minuten reichen*

Drei riskante Schritte, senden, bezahlen und löschen, und künftig läuft keiner ohne das Ja einer Person.

> 3 riskante Schritte. 0 laufen allein.

## Für Fortgeschrittene

### Die Zahlen im Video und ihre Quellen

| Zahl | Bedeutung | Quelle |
| --- | --- | --- |
| 2 ODER 3 | Aktionen im ersten Workflow (unser Rat) | [docs.n8n.io](https://docs.n8n.io/build/understand-workflows/workflow-components/work-with-nodes) |
| 1 → VIELE | ein Fehler-Workflow, mehrere Workflows | [docs.n8n.io](https://docs.n8n.io/build/flow-logic/handle-errors-gracefully) |
| 2 + 1 | geschrieben, markiert (erfundener Test) | [docs.n8n.io](https://docs.n8n.io/build/work-with-data/pin-and-mock-data) |

### So haben wir geprüft

Alle Links auf dieser Seite wurden am 2026-12-16 automatisch geprüft: Wir behalten nur Links, die auf einer offiziellen Domain HTTP 200 liefern (Primärdokumentation, GitHub-Repositorys, Fachartikel). Zahlen ohne prüfbare Quelle stehen nicht in der Tabelle. Die Stimme in diesem Video ist KI-generiert (synthetische Stimme), die Grafiken entstehen per Code. Diese deutsche Fassung wurde noch nicht von Muttersprachlern geprüft. Fakten anhand der verlinkten Quellen geprüft; als erfunden oder angenommen markierte Beispiele und Zahlen dienen nur zur Veranschaulichung.

## Das Wichtigste

- Eine Aufgabe. Ein Satz.
- Was startet es?
- Was lief? Hat es geklappt?
- Erst Fake-Zeilen.
- Senden, bezahlen, löschen: erst fragen.
- Vor dem Veröffentlichen

## Häufige Fragen

### Was ist der Unterschied zwischen Von Hand und Automatisch?

Von Hand denkst du daran, machst jeden Schritt selbst und hoffst. Automatisch startet ein Trigger, Aktionen arbeiten, eine Kontrolle meldet.

### Was ist der Unterschied zwischen Hier starten und Vorerst zu groß?

Zwei erfundene Ideen. Formularantworten jeden Montag kopieren ist klein und sicher. Ein Bot, der Bestellungen erstattet, nicht.

### Was ist der Unterschied zwischen Sicher und Riskant?

Lesen und Kopieren sind sicher. Senden, Bezahlen und Löschen verändern die Welt und lassen sich nicht immer zurücknehmen.

### Was ist der Unterschied zwischen Ein Workflow und Alle Workflows?

Die Liste der Executions zeigt die Läufe eines Workflows oder die Läufe über alle deine Workflows hinweg.

### Was ist der Unterschied zwischen Manueller Lauf und Produktionslauf?

Ein manueller Lauf startest du selbst im Editor. Ein Produktionslauf startet, wenn der Trigger feuert.
