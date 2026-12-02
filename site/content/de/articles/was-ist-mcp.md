---
id: mcp
title: Was ist MCP (Model Context Protocol)? Einsteiger-Guide
description: Was ist MCP bei KI? Der offene Standard verbindet KI-Apps mit Tools und Daten. Clients, Server, Tools, Ressourcen, Prompts und Sicherheitsgrundlagen.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
---

Wenn du KI-Nachrichten verfolgst, sind dir bestimmt die drei Buchstaben **MCP** neben Begriffen wie „Konnektoren“, „Integrationen“ und „Agenten“ begegnet. MCP steht für **Model Context Protocol**. Es ist ein offener Standard, den Anthropic Ende 2024 vorgestellt hat, damit KI-Anwendungen einen gemeinsamen Weg haben, sich mit Werkzeugen und Daten zu verbinden. Seitdem haben viele weitere Unternehmen und Open-Source-Projekte Unterstützung dafür gebaut.

Wenn du dich fragst, was MCP bei KI überhaupt bedeutet, bekommst du hier die Antwort ohne Fachchinesisch: welches Problem MCP löst, wie die Bausteine zusammenspielen, die drei Kernkonzepte, den Unterschied zwischen lokalen und entfernten Servern und die Sicherheitsgewohnheiten, die du brauchst, bevor du irgendetwas anschließt.

## Das Problem, das MCP löst

Ein Sprachmodell kann für sich allein nur mit dem Text arbeiten, den du ihm gibst. Für echte Arbeit muss es oft nach außen greifen: eine Datei lesen, eine Datenbank durchsuchen, einen Kalender prüfen, ein Ticket anlegen. Ohne gemeinsamen Standard brauchte jede KI-App für jedes Werkzeug eine eigene Anbindung. Bei fünf Apps und zehn Werkzeugen wären das bis zu fünfzig einzelne Verbindungen, die jemand bauen und pflegen muss.

MCP bietet eine gemeinsame „Steckerform“. Ein Werkzeug wird einmal als MCP-**Server** verpackt, und jede KI-App, die MCP spricht, kann es nutzen. Ein beliebter Vergleich ist der Universalanschluss: Statt eines anderen Kabels für jedes Gerät nutzt du einen einheitlichen Stecker.

## Die grundlegende Architektur

MCP kennt drei Rollen:

- **Host oder Client-App**: die KI-Anwendung, die du nutzt, etwa ein Chat-Assistent, ein Coding-Werkzeug oder ein Agent-Framework. Sie enthält einen MCP-**Client**, der mit Servern spricht.
- **Server**: ein kleines Programm, das Fähigkeiten eines Werkzeugs oder einer Datenquelle bereitstellt, zum Beispiel ein Dateisystem, eine Datenbank, einen Kalender oder ein Projektverwaltungswerkzeug.
- **Das Modell**: Es entscheidet anhand deiner Anfrage, ob es nutzt, was die Server anbieten.

Der Ablauf sieht so aus:

1. Du verbindest (konfigurierst) einen Server in deiner KI-App.
2. Die App fragt den Server, was er anbietet.
3. Bei einer Anfrage kann das Modell beschließen, eine Fähigkeit aufzurufen.
4. Die App schickt den Aufruf an den Server und gibt das Ergebnis ans Modell zurück.
5. Das Modell nutzt das Ergebnis, um dir zu antworten.

Viele Apps lassen dich einen Aufruf freigeben, bevor er ausgeführt wird. Lass diese Freigabe eingeschaltet, bis du genau verstehst, was ein Server tut.

## Die drei Kernkonzepte

MCP-Server können drei Arten von Dingen anbieten:

| Konzept | Was es ist | Einfaches Beispiel |
| --- | --- | --- |
| **Tools** | Aktionen, die das Modell ausführen lassen kann | „Kalendertermin anlegen“, „Datenbankabfrage ausführen“ |
| **Ressourcen** | Daten, die die App als Kontext lesen kann | Eine Datei, ein Dokument, ein Datenbankeintrag |
| **Prompts** | Wiederverwendbare Prompt-Vorlagen, die der Nutzer auswählen kann | „Fasse diesen Bericht im Standardformat zusammen“ |

Als Faustregel gilt: **Tools erledigen etwas, Ressourcen liefern Informationen, Prompts liefern Ausgangspunkte.** Ein einzelner Server kann nur eines davon anbieten oder alle drei. Nicht jede KI-App unterstützt jedes Konzept, also schau in die Dokumentation der App, die du nutzt.

## Lokale und entfernte Server

Server können an zwei Orten laufen:

- **Lokale Server** laufen auf deinem eigenen Rechner und werden oft von deiner KI-App gestartet. Sie sind praktisch für die Arbeit mit deinen Dateien oder lokalen Werkzeugen. Möglicherweise haben sie Zugriff auf alles, was dein Benutzerkonto erreicht, sei also vorsichtig damit, was sie anfassen dürfen.
- **Entfernte Server** laufen im Internet und werden meist von einem Dienstanbieter betrieben. Du verbindest dich über das Netzwerk, häufig mit Anmeldung oder Berechtigungsabfrage. Sie sind bequem für Online-Dienste, aber du vertraust diesem Anbieter deine Anfragen und Daten an.

Keiner von beiden ist automatisch sicherer. Die richtige Frage lautet: Wer hat diesen Server geschrieben, worauf kann er zugreifen, und was macht er mit meinen Daten?

## Was kannst du mit MCP machen?

Einige alltägliche Beispiele dafür, was ein MCP-fähiger Assistent tun könnte, je nachdem, welche Server du verbindest:

- Dateien aus einem ausgewählten Ordner lesen und zusammenfassen
- Informationen auf einer Dokumentationsseite nachschlagen
- eine Datenbank im reinen Lesemodus abfragen
- Aufgaben in einem Projektwerkzeug anlegen oder aktualisieren
- einem Coding-Assistenten helfen, ein Repository zu untersuchen

MCP ist eine Möglichkeit, wie ein [KI-Agent](/de/guides/ki-agenten-erklaert/) Hände und Augen bekommt. Werkzeuge wie [Claude Code](/de/guides/claude-code-anleitung-fuer-anfaenger/) können MCP-Server nutzen, um ihre Möglichkeiten zu erweitern. Außerdem ergänzt MCP das Thema [RAG](/de/guides/rag-fuer-einsteiger/): Ein Server kann die Brücke sein, über die ein Assistent passende Daten abruft.

## Sicherheit: der Teil, den du nicht überspringen solltest

Wenn du einer KI Zugriff auf Werkzeuge gibst, gibst du ihr die Macht zu handeln. Wende dieselbe Vorsicht an wie bei jeder Software mit Zugriff auf deine Konten.

### Prinzip der minimalen Rechte

Gib jedem Server nur den kleinsten Zugriff, den er braucht. Bevorzuge, wo möglich, reine Leserechte. Beschränke einen Dateiserver auf einen Ordner statt auf deine gesamte Festplatte. Nutze Konten oder Tokens mit eng gefassten Berechtigungen und verbinde möglichst kein Hauptadministratorkonto.

### Vertraue nur Servern, denen du vertraust

Ein Server ist Code, der auf deinem Rechner laufen oder deine Daten verarbeiten kann. Installiere Server nur aus Quellen, die du kennst, lies, welche Berechtigungen sie anfordern, und prüfe die aktuelle Dokumentation des Projekts. Sei misstrauisch bei unbekannten Paketen mit auffälligem Namen.

### Vorsicht vor Prompt Injection

Text, den das Modell liest, kann versteckte Anweisungen enthalten, zum Beispiel auf einer Webseite, in einer E-Mail oder in einem Dokument. Das nennt man **Prompt Injection**. Liest ein Assistent nicht vertrauenswürdige Inhalte und hat zugleich mächtige Werkzeuge, könnte ein Angreifer versuchen, ihn zum Missbrauch zu verleiten. So senkst du das Risiko:

- Lass die Freigabeabfragen bei sensiblen Aktionen eingeschaltet.
- Verbinde fremde, ungeprüfte Inhalte nicht gleichzeitig mit dem Zugriff auf private Daten und der Möglichkeit, sie nach außen zu senden.
- Sieh dir an, was der Assistent vorhat, bevor du es erlaubst.

### Schütze deine Geheimnisse

Halte Schlüssel und Tokens aus Prompts und geteilten Dokumenten heraus. Nutze die sicheren Konfigurationsoptionen der App oder des Servers und widerrufe Zugriffe, die du nicht mehr brauchst.

### Halte Ordnung

Deaktiviere Server, die du nicht nutzt, sieh deine Liste verbundener Server gelegentlich durch und prüfe die aktuelle Dokumentation des Anbieters auf Aktualisierungen und Sicherheitshinweise.

## So startest du sicher

1. Wähle einen Anwendungsfall mit geringem Risiko, etwa das Lesen eines Ordners mit unkritischen Notizen.
2. Nimm einen Server aus einer Quelle, die du kennst, und lies seine Dokumentation.
3. Erteile reinen Lesezugriff mit eng begrenztem Umfang.
4. Lass die manuelle Freigabe eingeschaltet.
5. Teste mit harmlosen Daten und beobachte, was der Assistent tun möchte.
6. Erweitere Schritt für Schritt, und nur, wenn du dich damit wohlfühlst.

## Das Wichtigste auf einen Blick

- MCP ist ein offener Standard, den Anthropic Ende 2024 vorgestellt hat, um KI-Apps (Clients) mit Werkzeugen und Daten (Servern) zu verbinden.
- Er ersetzt viele individuelle Anbindungen durch einen gemeinsamen Weg.
- Server können Tools (Aktionen), Ressourcen (Daten) und Prompts (Vorlagen) anbieten.
- Lokale Server laufen auf deinem Rechner, entfernte im Netz. Keine Variante ist automatisch sicher.
- Arbeite mit minimalen Rechten, vertraue nur vertrauenswürdigen Servern, achte auf Prompt Injection und lass die Freigaben eingeschaltet.

## Häufige Fragen

### Ist MCP nur für Claude gedacht?

Nein. Anthropic hat es vorgestellt, aber es ist ein offener Standard, den auch andere KI-Apps und Werkzeuge unterstützen können. Ob und was unterstützt wird, steht in der Dokumentation der jeweiligen App.

### Muss ich programmieren können, um MCP zu nutzen?

Nicht immer. Viele Apps lassen dich fertige Server über die Einstellungen hinzufügen. Einen eigenen Server zu bauen, erfordert dagegen Programmierkenntnisse.

### Was ist der Unterschied zwischen MCP und einer API?

Eine API ist eine konkrete Schnittstelle für einen einzelnen Dienst. MCP ist ein gemeinsames Protokoll, mit dem KI-Apps Fähigkeiten vieler Server einheitlich entdecken und nutzen können. Ein Server verpackt dabei oft eine API im Hintergrund.

### Ist MCP sicher?

Das Protokoll ist eine Art, Dinge zu verbinden, die Sicherheit hängt also von den Servern ab, die du auswählst, den Berechtigungen, die du vergibst, und deinen Einstellungen. Arbeite mit minimalen Rechten und lass Freigaben eingeschaltet.

### Was ist Prompt Injection?

Dabei enthält Text, den die KI liest, etwa eine Webseite oder E-Mail, Anweisungen, die die KI zu etwas bringen wollen, das du nicht verlangt hast. Das ist ein guter Grund für Vorsicht bei mächtigen Werkzeugen und nicht vertrauenswürdigen Inhalten.
