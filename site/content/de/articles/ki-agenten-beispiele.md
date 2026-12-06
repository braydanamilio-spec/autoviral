---
id: ai-agents-examples
title: KI-Agenten Beispiele: 3 Alltagshelfer und 1 Warnfall
description: KI-Agenten Beispiele aus dem Alltag: drei kleine Helfer für echte Aufgaben und ein Agent, den du besser nicht baust. Mit Schritten und Grenzen.
date: 2026-12-13
publish_at: 2026-12-13T09:00
order: 115
category: agents-tools
tags: KI-Agenten|Beispiele|Automatisierung
tagkeys: ai-agents|examples|automation
flow: Aufgabe wählen>Werkzeuge festlegen>Grenzen setzen>Testlauf>Mensch prüft
glance: Gut geeignet=Wiederkehrende Aufgaben mit klaren Regeln|Wichtig=Berechtigungen klein halten|Grenze=Mensch gibt riskante Schritte frei
anchors: KI-Agenten Beispiele|Beispiele für KI-Agenten|KI-Agent Beispiel|Agenten im Alltag|Agent bauen
sources: Building effective agents (Anthropic)|https://www.anthropic.com/engineering/building-effective-agents;;Writing effective tools for agents (Anthropic)|https://www.anthropic.com/engineering/writing-tools-for-agents;;Model Context Protocol Dokumentation|https://modelcontextprotocol.io;;Prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering
related: agents, mcp, agent-skills, safety, prompts
level: Einsteiger
verified: 2026-12-02
value: Eine kopierfertige Vorlage mit System-Prompt und Berechtigungsrichtlinie samt Freigabeschritt, eine Risikostufen-Tabelle, die festlegt, welche Agentenschritte allein laufen dürfen, und eine Checkliste vor dem Start, gestützt auf Leitlinien von Anthropic und OWASP.
format: story-case
opening: question
---

Welche deiner wöchentlichen Aufgaben könnte ein KI-Agent heute übernehmen, und welche würdest du bereuen, aus der Hand gegeben zu haben? Die meisten **KI-Agenten Beispiele** im Netz beantworten nur die erste Hälfte. Dieser Beitrag beantwortet beide, anhand eines einzigen Szenarios und einer nüchternen Analyse, warum es so ausgeht.

Brauchst du erst die Grundlagen, lies [KI-Agenten erklärt](@guide:agents) und komm zurück. Kurzfassung nach Anthropics Ingenieurbeitrag zu [effektiven Agenten](https://www.anthropic.com/engineering/building-effective-agents): Workflows folgen Pfaden, die du vorab festlegst, Agenten bestimmen ihre Schritte selbst. Derselbe Beitrag rät, mit der einfachsten funktionierenden Lösung zu beginnen und Autonomie nur zu ergänzen, wenn sie klar etwas bringt.

## Das Szenario (illustrativ)

Das ist ein ausgedachter Fall, nichts, was wir gemessen hätten. Die Inhaberin eines kleinen Designstudios hat vier Ideen für einen Agenten:

1. Die Belege der Woche in eine Tabelle sortieren.
2. Verstreute Besprechungsnotizen in eine Aufgabenliste verwandeln.
3. Einen Ordner mit Entwürfen auf kaputte Links prüfen.
4. Jede eingehende Kundenmail selbstständig beantworten.

Drei davon ergeben brauchbare kleine Agenten. Eine sollte so, wie sie sich das vorstellt, nie gebaut werden. Alles Weitere ist Analyse dieser Trennlinie, plus Material zum Kopieren.

## Analyse 1: Was die drei guten Ideen gemeinsam haben

Legst du die vier Ideen nebeneinander, ist das Muster schnell zu sehen.

| Idee | Eingabe | Risiko bei Fehlern | Urteil |
| --- | --- | --- | --- |
| Beleg-Sortierer | Dateien, die du kontrollierst | Falsche Zahl in einer Tabelle | Guter erster Agent |
| Notizen zu Aufgaben | Dein eigener Text | Verpasste oder erfundene Aufgabe | Gut, mit Quellenzitat |
| Link-Prüfer | Deine Entwürfe | Verlorene Zeit | Gut, nur lesend |
| Automatische Antwort an Kunden | Nachrichten von außen | Vertrauensverlust, Datenleck | Lieber nicht, nur Entwürfe |

Jeder Agent, der besteht, hat dieselben vier Teile: ein Ziel in einem klaren Satz, eine kurze Werkzeugliste, Grenzen dafür, was er anfassen darf, und eine menschliche Kontrolle vor allem, was sich nicht rückgängig machen lässt. Die drei sicheren Ideen lesen außerdem dein eigenes Material und schreiben dorthin, wo du hinsiehst, bevor es jemand anderes tut.

## Analyse 2: Wie jeder der sicheren Agenten gebaut ist

**Beleg-Sortierer.** Er liest jede Datei in einem eigenen Ordner, entnimmt Datum, Händler, Betrag und eine vorgeschlagene Kategorie und schreibt pro Beleg eine Zeile. Gib ihm nur Zugriff auf diesen Ordner, feste Spalten und eine Spalte „Prüfen“, die er füllt, sobald ein Feld unklar ist. Schwierig werden unscharfe Fotos, ungewohnte Währungen und Summen inklusive Trinkgeld, weil ein Modell dann gern rät, statt Zweifel zuzugeben. Die Lösung ist eine Regel: Ist ein Wert nicht lesbar, schreibt er UNBEKANNT und schätzt nie. Warum das wichtig ist, erklärt der Beitrag zu [KI-Halluzinationen](@guide:hallucination).

**Notizen zu Aufgaben.** Er macht aus einem Protokoll Aufgaben, mit Verantwortlichen und Frist nur dort, wo beides tatsächlich gesagt wurde. Als erster Agent eignet er sich, weil die Eingabe ein Text ist, den du schon hast, und die Ausgabe sich leicht mit der Quelle abgleichen lässt. Lass ihn den Satz zitieren, aus dem jede Aufgabe stammt, nicht genannte Zuständige mit „nicht genannt“ markieren und gib die Aufgaben anfangs selbst an dein Team weiter. Bei langen Protokollen erklärt das [Kontextfenster](@guide:context), wann du die Eingabe aufteilen solltest.

**Link- und Dateiprüfer.** Er öffnet einen Ordner mit Entwürfen, findet jeden Link, testet, ob er antwortet, und meldet die kaputten. Werkzeuge wie [Claude Code](@guide:claude-code) sind für diese Schleife aus Lesen, Ausführen und Berichten gebaut, und die offizielle [Übersicht zu Claude Code](https://code.claude.com/docs/en/overview) beschreibt, wie es mit Dateien und Befehlen auf deinem Rechner arbeitet. Dieser Agent lehrt die wichtigste Sicherheitsidee: erst nur lesen. Er soll zuerst berichten, dann Änderungen vorschlagen, und du prüfst einen Diff, bevor du etwas übernimmst.

## Analyse 3: Warum die vierte Idee scheitert

Ein Agent, der jede Kundennachricht liest und selbst antwortet, vereint die drei riskantesten Eigenschaften auf einmal:

Erstens sind die Aktionen **nicht umkehrbar**: Eine versendete Mail lässt sich nicht zurückholen. Zweitens ist die Eingabe **offen**: Kundinnen und Kunden können alles schreiben, auch Text, der das Modell lenken will. Drittens steht **viel auf dem Spiel**: Ein falscher Preis, ein falsches Versprechen oder ein falscher Ton kann eine Beziehung beschädigen.

Prompt Injection ist ein reales Problem, sobald ein Agent fremden Text liest und darauf handeln darf. Die [OWASP-Liste der Risiken für LLM-Anwendungen](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) führt sie als eigene Kategorie, und der Beitrag [KI sicher nutzen](@guide:safety) behandelt sie. Das bessere Design legt Antworten als Entwurf ab, markiert Dringendes und wartet, bis du auf „Senden“ drückst. Die n8n-Dokumentation beschreibt dieses Muster als [Freigabe durch Menschen bei Werkzeugaufrufen von KI](https://docs.n8n.io/advanced-ai/human-in-the-loop-tools): Eine Person genehmigt oder lehnt einen bestimmten Aufruf ab, über Kanäle wie Slack, Gmail oder Telegram, bevor er läuft.

## Vertiefung: Workflow oder Agent, und ein Vertrag zum Einfügen

Die meisten Aufgaben brauchen keinen frei laufenden Agenten. Diese Faustregel folgt der Unterscheidung in Anthropics Beitrag.

| Wenn die Schritte … | Baue einen … | Warum |
| --- | --- | --- |
| immer in gleicher Reihenfolge laufen (Datei lesen, auslesen, Zeile schreiben) | festen Workflow mit einem Modellaufruf darin | Billiger, wiederholbar, leicht zu debuggen |
| bei gleichem Ziel vom Fund abhängen | Agenten mit kurzer Werkzeugliste und Schrittlimit | Flexibilität ist den Mehraufwand und die Streuung wert |
| Geld, Kundschaft oder Löschen berühren | Workflow oder Agent, der nur Entwürfe macht, plus Freigabe | Eine falsche Aktion lässt sich nicht zurücknehmen |

Hier ein wiederverwendbarer Vertrag für den Beleg-Sortierer. Füge ihn als System-Prompt ein und ändere die Teile in spitzen Klammern.

```text
Ziel: Lies jeden Beleg in <ORDNER> und gib eine CSV-Zeile aus.
Spalten: datum (JJJJ-MM-TT), haendler, summe, waehrung, kategorie, pruefen.
Regeln:
- Nutze nur den Dateiinhalt. Schätze oder folgere nie.
- Ist ein Wert unlesbar oder fehlt, schreibe UNBEKANNT und setze pruefen=ja.
- Verschiebe, benenne oder lösche keine Datei.
- Stoppe nach <20> Dateien und melde, wie viele Zeilen du geschrieben hast.
```

Fallen, die immer wiederkehren:

**Kein Schrittlimit:** Ein Agent, der mit einem fehlerhaften Werkzeug im Kreis läuft, kostet Zeit und bezahlte Nutzung, also lege eine Höchstzahl an Schritten fest. **Breite Werkzeuge „für alle Fälle“** sind zusätzliche Angriffsfläche. **Der Erfolgsmeldung zu glauben** ist ein Fehler, denn „alles erledigt“ ist eine Behauptung und kein Beweis, gleiche Stichproben mit den Originalen ab. Und **fremder Text neben mächtigen Werkzeugen** ist gefährlich: Mails, Webseiten und geteilte Dokumente können Anweisungen an das Modell enthalten, deshalb gehören Inhalte, die du nicht kontrollierst, nie in denselben Agenten wie ein Werkzeug zum Senden, Löschen oder Bezahlen.

**Wann dieser Rat nicht gilt:** Ist eine Aufgabe rein deterministisch, etwa Dateien nach festem Muster umzubenennen, ist ein normales Skript sicherer als jeder Agent. Und in streng geregelten Bereichen wie Lohnabrechnung oder Patientenakten gehen die Vorgaben deiner Organisation jedem Tipp hier vor.

## Dem Agenten Werkzeuge geben

Agenten werden nützlicher, wenn sie echte Systeme erreichen, und Standards helfen dabei. Das [Model Context Protocol](https://modelcontextprotocol.io) ist ein offener Standard, um KI-Anwendungen mit Werkzeugen und Daten zu verbinden. Der Beitrag [Was ist MCP?](@guide:mcp) zeigt, wie Server Aktionen anbieten. Welchen Weg du auch gehst:

1. Vergib nur den nötigen Zugriff, am besten lesend.
2. Nimm ein eigenes Konto oder Token mit engen Rechten.
3. Protokolliere jede Aktion, damit du siehst, was passiert ist.
4. Baue eine menschliche Freigabe vor alles ein, was sendet, löscht oder bezahlt.

Auch Anthropics Beitrag zu [Werkzeugen für Agenten](https://www.anthropic.com/engineering/writing-tools-for-agents) lohnt sich: Jedes Werkzeug bekommt einen klaren eigenen Zweck und eindeutige Parameternamen, und Fehlermeldungen sind so geschrieben, dass der Agent sie korrigieren kann. Werkzeuglisten und Funktionen ändern sich oft, lies deshalb vor dem Start die aktuelle Dokumentation deines Anbieters, auch zu Preisen und Limits.

## Teste, bevor du vertraust

Lass den Agenten zehnmal an echten Beispielen laufen, deren Antwort du kennst. Zähle, wie oft er richtig lag, wie oft er „unsicher“ sagte und wie oft er selbstsicher falsch lag. Die letzte Zahl zählt: Eine selbstsichere falsche Summe schadet mehr als zehn ehrliche UNBEKANNT-Zellen. Notiere auch, was die Kontrolle dich kostet. Ein Agent, der zehn Minuten spart und zehn Minuten Prüfung braucht, ist noch kein Gewinn. Um aus einem vagen Ziel präzise Anweisungen zu machen, hilft der [Prompt-Leitfaden](@guide:prompts), denn das ist der größte Teil der Arbeit an einem guten Agenten.

Du willst deinen eigenen entwerfen? Nimm die kostenlose [Agenten-Checkliste](@res:agents) und gehe Ziel, Werkzeuge, Grenzen und Prüfpunkte durch, bevor du irgendetwas baust.

## Das Wichtigste in Kürze
- Gute kleine Agenten haben ein klares Ziel, wenige Werkzeuge und feste Grenzen.
- Erst nur lesen, dann Entwürfe erlauben, dann Aktionen, in dieser Reihenfolge.
- Vor Senden, Löschen und Bezahlen gehört eine menschliche Freigabe.
- Bitte den Agenten, „unbekannt“ zu sagen statt zu raten, und prüfe gegen die Quellen.
- Verzichte auf vollautomatische Antworten an Außenstehende: Entwürfe schreiben, dann prüfen.
- Miss selbstsichere Fehler, nicht nur die durchschnittliche Trefferquote.

## Häufige Fragen
### Was sind einfache Beispiele für KI-Agenten?

Zum Beispiel ein Beleg-Sortierer, der eine Tabelle füllt, ein Helfer, der Besprechungsnotizen mit zitierter Quelle in Aufgaben verwandelt, und ein Prüfer, der kaputte Links in einem Ordner mit Entwürfen findet. Jeder hat ein Ziel, begrenzten Zugriff und eine einfache Möglichkeit, das Ergebnis zu prüfen.

### Ist ein Chatbot dasselbe wie ein KI-Agent?

Nicht ganz. Ein Chatbot antwortet auf eine Eingabe, ein Agent kann mehrere Schritte auf ein Ziel hin gehen, Werkzeuge nutzen und auf Ergebnisse reagieren. Viele Produkte mischen beides. Achte darauf, ob das System selbst handeln kann, nicht nur reden.

### Kann ich einen KI-Agenten ohne Programmieren bauen?

Oft ja. Visuelle Automatisierungs-Tools wie n8n verbinden ein Modell mit Apps und erlauben Freigabeschritte mit wenig oder keinem Code. Für flexiblere Aufgaben lohnt sich irgendwann etwas Skripten, aber mit No-Code-Tools lernst du schon viel.

### Sind KI-Agenten mit meinen Konten sicher?

Das können sie sein, wenn du begrenzt, was sie erreichen. Nutze enge Berechtigungen, getrennte Tokens, nach Möglichkeit nur Lesezugriff und menschliche Freigabe für sensible Aktionen. Gib einem Agenten nie dein Haupt-Administratorkonto.

### Welchen Agenten sollte ein Einsteiger zuerst bauen?

Wähle eine lesende Aufgabe an Dateien, die du kontrollierst, etwa Notizen in Aufgaben verwandeln oder kaputte Links auflisten. Die Eingabe gehört dir, die Ausgabe ist leicht zu prüfen, und ein Fehler kostet wenig. Mehr Macht gibst du erst, wenn er sich bewährt hat.
