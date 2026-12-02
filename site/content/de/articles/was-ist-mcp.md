---
id: mcp
title: Was ist MCP (Model Context Protocol)? Einsteiger-Guide
description: Was ist MCP bei KI? Der offene Standard verbindet KI-Apps mit Tools und Daten. Clients, Server, Tools, Ressourcen, Prompts und Sicherheitsgrundlagen.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: A copy-paste minimal MCP server, a threat-to-mitigation table based on the spec's own security principles and a pre-install checklist for third-party servers.
verified: 2026-12-02
sources: Introducing the Model Context Protocol (Anthropic, 25 Nov 2024)|https://www.anthropic.com/news/model-context-protocol;;MCP specification|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (official quickstart)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
---

Wenn du KI-Nachrichten verfolgst, sind dir bestimmt die drei Buchstaben **MCP** neben Begriffen wie „Konnektoren“, „Integrationen“ und „Agenten“ begegnet. MCP steht für **Model Context Protocol**. Es ist ein offener Standard, den Anthropic [am 25. November 2024 vorgestellt hat](https://www.anthropic.com/news/model-context-protocol), damit KI-Anwendungen einen gemeinsamen Weg haben, sich mit Werkzeugen und Daten zu verbinden. Seitdem haben viele weitere Unternehmen und Open-Source-Projekte Unterstützung dafür gebaut.

Wenn du dich fragst, was MCP bei KI überhaupt bedeutet, bekommst du hier die Antwort ohne Fachchinesisch: welches Problem MCP löst, wie die Bausteine zusammenspielen, die drei Kernkonzepte, den Unterschied zwischen lokalen und entfernten Servern und die Sicherheitsgewohnheiten, die du brauchst, bevor du irgendetwas anschließt.

## Das Problem, das MCP löst

Ein Sprachmodell kann für sich allein nur mit dem Text arbeiten, den du ihm gibst. Für echte Arbeit muss es oft nach außen greifen: eine Datei lesen, eine Datenbank durchsuchen, einen Kalender prüfen, ein Ticket anlegen. Ohne gemeinsamen Standard brauchte jede KI-App für jedes Werkzeug eine eigene Anbindung. Bei fünf Apps und zehn Werkzeugen wären das bis zu fünfzig einzelne Verbindungen, die jemand bauen und pflegen muss.

MCP bietet eine gemeinsame „Steckerform“. Ein Werkzeug wird einmal als MCP-**Server** verpackt, und jede KI-App, die MCP spricht, kann es nutzen. Die [Spezifikation](https://modelcontextprotocol.io/specification/latest) beschreibt Nachrichten in JSON-RPC 2.0 zwischen Hosts, Clients und Servern und nennt das Language Server Protocol als Inspiration. Ein beliebter Vergleich ist der Universalanschluss: Statt eines anderen Kabels für jedes Gerät nutzt du einen einheitlichen Stecker.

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

Als Faustregel gilt: **Tools erledigen etwas, Ressourcen liefern Informationen, Prompts liefern Ausgangspunkte.** Ein einzelner Server kann nur eines davon anbieten oder alle drei. Nicht jede KI-App unterstützt jedes Konzept, also schau in die Dokumentation der App, die du nutzt. Wenn du selbst einen Server bauen willst, findest du unten in der Vertiefung ein kleines Grundgerüst.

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

MCP ist eine Möglichkeit, wie ein [KI-Agent](@guide:agents) Hände und Augen bekommt. Werkzeuge wie [Claude Code](@guide:claude-code) können MCP-Server nutzen, um ihre Möglichkeiten zu erweitern. Außerdem ergänzt MCP das Thema [RAG](@guide:rag): Ein Server kann die Brücke sein, über die ein Assistent passende Daten abruft.

## Sicherheit: der Teil, den du nicht überspringen solltest

Wenn du einer KI Zugriff auf Werkzeuge gibst, gibst du ihr die Macht zu handeln. Wende dieselbe Vorsicht an wie bei jeder Software mit Zugriff auf deine Konten. Die allgemeinen Gewohnheiten dazu stehen in der Anleitung zum [sicheren Umgang mit KI](@guide:safety).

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

## Vertiefung: ein minimaler Server, das Bedrohungsmodell und eine Checkliste

MCP ist die Verrohrung, [KI-Agenten](@guide:agents) sind ihre Nutzer. Hier ist die kürzeste brauchbare Form eines eigenen Servers.

### Ein minimaler Server (Python, stdio)

Die [offizielle Schnellstartanleitung](https://modelcontextprotocol.io/docs/develop/build-server) installiert `mcp[cli]` mit `uv`, verlangt Python 3.10 oder höher und nennt das Python-SDK in Version 2.0.0 oder höher. Die Klassennamen im SDK haben sich zwischen Versionen geändert, **prüfe also die aktuelle Doku**, bevor du etwas kopierst.

```python
# Skizze nach dem offiziellen Quickstart. Namen in Anführungszeichen sind Platzhalter.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # Servername, den der Client anzeigt

@mcp.tool()
async def word_count(text: str) -> str:
    """Zählt die Wörter in einem Text."""   # diese Beschreibung liest das Modell
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # lokaler Server, gestartet von der KI-App
```

Der Quickstart warnt: Ein stdio-Server darf nie auf stdout schreiben (also kein `print()`), weil das die JSON-RPC-Nachrichten zerstört. Schreibe Logs stattdessen nach stderr.

### Bedrohungen und Gegenmaßnahmen

Die [Sicherheitsprinzipien der Spezifikation](https://modelcontextprotocol.io/specification/latest) verlangen, dass Nutzer zustimmen, bevor Daten geteilt oder ein Tool aufgerufen wird. Tools gelten als beliebige Codeausführung, und Tool-Beschreibungen sind als nicht vertrauenswürdig zu behandeln, solange man dem Server nicht vertraut. Das Protokoll kann das nicht erzwingen, also müssen es der Host und du tun.

| Risiko | Beispiel | Gegenmaßnahme |
| --- | --- | --- |
| Zu weiter Zugriff | Dateiserver zeigt auf die ganze Festplatte | Ein Ordner, nur lesen |
| Nicht vertrauenswürdiger Tool-Text | Beschreibung oder Ergebnis mit versteckten Anweisungen | Nur vertrauenswürdige Quellen, Freigaben eingeschaltet lassen |
| Prompt Injection über Inhalte | Eine Webseite, die der Assistent liest | Fremde Eingaben, private Daten und Sende-Tools nicht kombinieren |
| Zu viel Handlungsfreiheit | Ein Tool, das löschen oder bezahlen kann | Lese- und Schreib-Tools trennen, Bestätigung verlangen |
| Durchgesickerte Geheimnisse | Token in einer Konfiguration, die du teilst | Umgebungsvariablen, kurzlebige Tokens mit engen Rechten |

Das entspricht Einträgen wie Prompt Injection und Excessive Agency in den [OWASP Top 10 für LLM-Anwendungen](https://genai.owasp.org/llm-top-10/).

### Checkliste vor der Installation

1. Wer pflegt den Server, und kannst du den Quellcode lesen?
2. Welche genauen Berechtigungen oder Scopes verlangt er?
3. Läuft er lokal mit deinen Benutzerrechten oder entfernt, sodass deine Daten den Rechner verlassen?
4. Kannst du mit einem Wegwerfkonto und reinem Lesezugriff beginnen?
5. Weißt du, wie du ihn entfernst und sein Token widerrufst?

**Wann dieser Rat nicht passt:** Nutzt du nur die eingebauten Konnektoren einer gehosteten App mit einer von Administratoren verwalteten Richtlinie, ist vieles davon schon für dich geregelt. Der Gedanke der minimalen Rechte gilt trotzdem. Und für eine einmalige Aufgabe ist ein einfaches Skript oder ein API-Aufruf unter Umständen simpler als MCP.

## Das Wichtigste auf einen Blick

- MCP ist ein offener Standard, den Anthropic im November 2024 vorgestellt hat, um KI-Apps (Clients) mit Werkzeugen und Daten (Servern) zu verbinden.
- Er ersetzt viele individuelle Anbindungen durch einen gemeinsamen Weg.
- Server können Tools (Aktionen), Ressourcen (Daten) und Prompts (Vorlagen) anbieten.
- Lokale Server laufen auf deinem Rechner, entfernte im Netz. Keine Variante ist automatisch sicher.
- Arbeite mit minimalen Rechten, vertraue nur vertrauenswürdigen Servern, achte auf Prompt Injection und lass die Freigaben eingeschaltet.

**Quellen (geprüft am 2026-12-02)**

- [Introducing the Model Context Protocol, Anthropic, 25. November 2024](https://www.anthropic.com/news/model-context-protocol)
- [MCP-Spezifikation](https://modelcontextprotocol.io/specification/latest)
- [Einen MCP-Server bauen, offizieller Quickstart](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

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
