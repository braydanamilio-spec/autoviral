---
id: agents
title: KI-Agenten erklärt: Was sie sind und wie sie arbeiten
description: Was sind KI-Agenten? Wie die Tool-Schleife funktioniert, wo Agenten helfen, wo sie scheitern und wie du sicher mit einem ersten Agenten startest.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
---

„KI-Agent“ gehört derzeit zu den am meisten überstrapazierten Begriffen der Technik. Anbieter verwenden ihn für alles Mögliche, vom Chatbot mit schickem Namen bis zur Software, die im Web surft, Dateien bearbeitet und Programme ausführt. Dieser Artikel räumt auf: mit einer praxistauglichen Definition, einem klaren Bild davon, wie KI-Agenten funktionieren, einem ehrlichen Blick auf ihre Grenzen und einem sicheren Einstieg.

## Eine praktische Definition

Ein Chatbot beantwortet eine Nachricht. Ein **KI-Agent** verfolgt über mehrere Schritte ein Ziel. Er entscheidet, was als Nächstes zu tun ist, nutzt **Tools**, um in der Welt zu handeln, wertet die Ergebnisse aus und macht weiter, bis er das Ziel für erreicht hält oder Hilfe braucht.

Die wichtigsten Zutaten:

1. **Ein Modell**, das überlegt und entscheidet, etwa ein großes Sprachmodell.
2. **Tools**, die das Modell aufrufen kann: Websuche, Taschenrechner, Datenbankabfrage, Dateieditor, Code-Ausführung, eine Funktion zum Entwerfen von E-Mails.
3. **Eine Schleife**, die Tool-Ergebnisse an das Modell zurückgibt, damit es den nächsten Schritt wählen kann.
4. **Ein Ziel und Anweisungen**, die definieren, wie Erfolg aussieht und was tabu ist.

Mystisches passiert hier nicht. Die viel gelesene Engineering-Anleitung von Anthropic zum Thema zieht eine nützliche Linie zwischen **Workflows**, bei denen der Code die Schritte festlegt, und **Agenten**, bei denen das Modell seine Schritte selbst lenkt. Viele echte Produkte sind Workflows, und oft ist das die bessere Wahl.

## Die Agenten-Schleife

```
Ziel -> Modell überlegt -> wählt ein Tool -> Tool läuft -> Ergebnis zurück
          ^                                                    |
          +--------------- wiederholen, bis fertig ------------+
```

Ein konkretes Beispiel: Du bittest einen Agenten: „Finde die drei günstigsten Druckerpatronen, die zu Modell X passen, und trage sie in eine Tabelle ein.“

1. Das Modell beschließt, im Web zu suchen.
2. Es liest die Ergebnisse und erkennt, dass es eine Kompatibilitätsseite braucht.
3. Es öffnet die Seite, zieht Teilenummern heraus und sucht Preise.
4. Es ruft ein Tabellen-Tool auf, um Zeilen zu schreiben.
5. Es prüft seine Arbeit und berichtet mit den Quellen zurück.

In jedem Schritt sieht das Modell den gesamten Verlauf. Deshalb verbrauchen Agenten viele [Tokens](/de/guides/was-sind-tokens-ki/) und brauchen ein sorgfältiges [Kontextmanagement](/de/guides/kontextfenster-erklaert/).

## Wie Tools funktionieren

Ein Tool ist eine Funktion, die das Modell anfordern kann. Du beschreibst sie mit einem Namen, einer kurzen Beschreibung und den Eingaben, die sie akzeptiert. Das Modell führt das Tool nicht selbst aus. Es gibt eine strukturierte Anfrage aus, deine Software führt das Tool aus, und das Ergebnis geht als Text an das Modell zurück. Gutes Tool-Design ist ein großer Teil der Agentenqualität: klare Namen, klare Beschreibungen, kleine fokussierte Aktionen und hilfreiche Fehlermeldungen.

Viele Tools lassen sich über offene Standards wie das **Model Context Protocol (MCP)** anbinden, das eine gemeinsame Art definiert, wie KI-Anwendungen mit externen Tools und Datenquellen sprechen. Die Details musst du nicht kennen, um von Tools zu profitieren, die es unterstützen.

## Wo Agenten helfen

Agenten glänzen, wenn eine Aufgabe **mehrstufig, im Ablauf nicht vorhersehbar und überprüfbar** ist:

- Programmieraufgaben: Codebasis lesen, eine Änderung vornehmen, Tests ausführen, Fehler beheben.
- Recherche: Quellen sammeln, vergleichen und eine Zusammenfassung mit Links entwerfen.
- Datenarbeit: Dateien bereinigen, Tabellen zusammenführen, Berichte erstellen.
- Betrieb: Tickets sortieren, Antworten zur Freigabe durch Menschen entwerfen.

Am besten funktionieren sie, wenn sich das Ergebnis durch Tests, Regeln oder eine menschliche Prüfung verifizieren lässt.

## Wo Agenten Schwierigkeiten haben

- **Sich aufschaukelnde Fehler.** Ein kleiner Fehler am Anfang kann spätere Schritte in die falsche Richtung lenken. Längere Ketten bieten mehr Gelegenheiten abzudriften.
- **Kosten und Zeit.** Viele Schritte und Tool-Aufrufe bedeuten viele Tokens und langsamere Ergebnisse als eine einzelne Antwort.
- **Übermäßiges Selbstvertrauen.** Modelle melden womöglich Erfolg, ohne sauber zu prüfen.
- **Unklare Ziele.** „Verbessere unser Marketing“ ist keine Aufgabe, die ein Agent abschließen kann. „Entwirf drei Betreffzeilen unter 50 Zeichen für diese Ankündigung“ schon.
- **Riskante Aktionen.** Daten löschen, Nachrichten senden oder Geld ausgeben sollte nicht ohne Freigabe geschehen.
- **Prompt Injection.** Liest ein Agent Webseiten oder E-Mails, kann versteckter Text darin versuchen, ihm neue Anweisungen zu geben. Behandle Inhalte von außen als Daten, nicht als Befehle, und begrenze, was der Agent tun darf.

## Workflow oder Agent? Eine einfache Entscheidungshilfe

| Situation | Einsatz |
| --- | --- |
| Die Schritte sind immer gleich | Ein fester Workflow, eventuell mit einem Modellaufruf pro Schritt |
| Die Schritte hängen davon ab, was unterwegs gefunden wird | Ein Agent |
| Eine Frage, eine Antwort | Ein einfacher Prompt, kein Agent |
| Antworten müssen aus deinen Dokumenten stammen | [RAG](/de/guides/rag-fuer-einsteiger/), gegebenenfalls als Agenten-Tool |
| Aktionen mit hohem Risiko | Menschliche Freigabe bei jedem riskanten Schritt |

Beginne mit dem einfachsten Design, das funktioniert. Füge Autonomie erst hinzu, wenn sie ihre Kosten wert ist.

## Einen sicheren ersten Agenten entwerfen

1. **Wähle eine enge Aufgabe** mit klarem Ende: „Neue Support-Tickets jeden Morgen in einer Tabelle zusammenfassen.“
2. **Gib ihm zuerst nur lesende Tools.** Suchen, lesen und auflisten, bevor schreiben, senden oder löschen dazukommt.
3. **Schreibe ausdrückliche Anweisungen**: das Ziel, die erlaubten Tools, was bei Unsicherheit zu tun ist und wann er anhalten und einen Menschen fragen soll.
4. **Setze Grenzen**: eine maximale Schrittzahl, ein Token-Budget und ein Zeitlimit.
5. **Verlange eine Freigabe** für alles Unumkehrbare.
6. **Protokolliere alles**, damit du nachvollziehen kannst, was der Agent getan hat und warum.
7. **Teste mit echten Beispielen** und führe ein kleines Evaluationsset. Verfolge Erfolg, Kosten und Fehlerarten.
8. **Verbessere Tools und Anweisungen**, bevor du zu einem größeren Modell greifst.

## Multi-Agenten-Systeme

Manche Systeme setzen mehrere Agenten ein, etwa einen, der plant, einen, der recherchiert, und einen, der prüft. Das kann bei großen Aufgaben helfen, erhöht aber Kosten und Komplexität, und Abstimmungsfehler werden zu neuen Fehlerquellen. Versuche es zuerst mit einem einzelnen, gut entworfenen Agenten.

## Alltagsbeispiele, die du vielleicht schon nutzt

Coding-Assistenten, die Dateien bearbeiten und Tests ausführen, Recherche-Modi in Chat-Apps, die browsen und Berichte zusammenstellen, und Workflow-Tools, die Modelle in Automatisierungen aufrufen, sind alle agentenartig. Wenn du einen Coding-Agenten praktisch ausprobieren möchtest, lies unsere [Claude-Code-Anleitung für Einsteiger](/de/guides/claude-code-anleitung-fuer-anfaenger/).

## Woran du einen guten Agenten erkennst

Ein guter Agent ist nicht der, der am meisten selbstständig tut, sondern der, dessen Verhalten du nachvollziehen und begrenzen kannst. Er hält sich an seine Anweisungen, meldet Unsicherheit, statt zu raten, und bricht ab, wenn ihm etwas nicht geheuer ist. Du erkennst ihn daran, dass seine Protokolle verständlich sind, seine Kosten pro Aufgabe vorhersehbar bleiben und Fehler früh auffallen. Fehlt dir diese Transparenz, ist ein einfacherer Workflow meist die bessere Wahl.

## Das Wichtigste auf einen Blick

- Ein Agent ist ein Modell plus Tools plus eine Schleife, ausgerichtet auf ein Ziel.
- Feste Workflows sind oft einfacher und verlässlicher als offene Agenten.
- Agenten sind bei mehrstufigen, überprüfbaren Aufgaben am besten.
- Risiken: sich aufschaukelnde Fehler, Kosten, riskante Aktionen und Prompt Injection.
- Starte eng, nur lesend, mit Protokollen, Limits und menschlicher Freigabe.

Nutze unten die kostenlose [Checkliste für KI-Agenten](/de/resources/checkliste-ki-agenten/), bevor du einen Agenten baust oder einführst.

## Häufige Fragen

### Ist ein KI-Agent dasselbe wie ein Chatbot?

Nein. Ein Chatbot antwortet auf Nachrichten. Ein Agent verfolgt ein Ziel über mehrere Schritte und nutzt Tools, um zu handeln. Manche Chatbots enthalten Agenten-Funktionen.

### Denken Agenten selbstständig?

Sie wählen Schritte anhand der Überlegungen des Modells zu Ziel und Ergebnissen, innerhalb der Tools und Regeln, die du vorgibst. Eigene Ziele jenseits dieser Anweisungen haben sie nicht.

### Ist es sicher, Agenten Zugriff auf meine Dateien oder E-Mails zu geben?

Nur mit Vorsicht. Gib den minimal nötigen Zugriff, bevorzuge anfangs nur lesende Rechte, verlange Freigaben fürs Senden oder Löschen und sei vorsichtig bei nicht vertrauenswürdigen Inhalten wie Webseiten.

### Muss ich programmieren können, um einen Agenten zu nutzen?

Nicht immer. Viele Produkte enthalten Agenten mit Chat-Oberfläche. Ein eigener Agent erfordert meist Code oder ein visuelles Automatisierungstool.

### Was ist MCP?

Das Model Context Protocol ist ein offener Standard, um KI-Anwendungen einheitlich mit Tools und Datenquellen zu verbinden.
