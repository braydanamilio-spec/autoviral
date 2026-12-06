---
id: mcp
title: Was ist MCP (Model Context Protocol)? Einfach erklärt
description: MCP ist ein offener Standard, der KI-Apps mit Tools und Daten verbindet. Clients, Server, Tools, Ressourcen, Prompts und die Sicherheitsgrundlagen im Detail.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: Ein kopierbarer, minimaler MCP-Server, eine Tabelle von Bedrohung zu Gegenmaßnahme nach den Sicherheitsprinzipien der Spezifikation und eine Checkliste vor der Installation von Servern Dritter.
verified: 2026-12-02
format: explainer-deep
opening: mistake
sources: Introducing the Model Context Protocol (Anthropic, 25 Nov 2024)|https://www.anthropic.com/news/model-context-protocol;;MCP specification|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (official quickstart)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
---

Der häufigste erste Fehler mit MCP geht so: Du findest einen Dateiserver, richtest ihn auf deinen gesamten Nutzerordner, schaltest die Freigabeabfragen „um Klicks zu sparen“ aus und sagst dem Assistenten: „Räum mal auf.“ Das Protokoll hat dich an nichts gehindert, denn MCP ist Leitungsbau und kein Sicherheitssystem. Um diesen Fehler zu vermeiden, brauchst du ein klares Bild davon, was MCP ist und wo jedes Teil sitzt. Genau das baut dieser Artikel auf, von einer Analogie bis hinunter zu den Nachrichten auf der Leitung.

**MCP** steht für **Model Context Protocol**. Es ist ein offener Standard, den Anthropic [am 25. November 2024 vorgestellt hat](https://www.anthropic.com/news/model-context-protocol), damit KI-Anwendungen einen gemeinsamen Weg haben, sich mit Toolsn und Daten zu verbinden. Seitdem haben viele weitere Unternehmen und Open-Source-Projekte Unterstützung dafür gebaut.

## Eine Analogie: die Universalbuchse

Ohne gemeinsamen Standard brauchte jede KI-App für jedes Tool eine eigene Anbindung. Bei fünf Apps und zehn Toolsn konnten das bis zu fünfzig einzelne Verbindungen sein, die jemand bauen und pflegen muss. Stell dir einen Laptop vor, der für jedes Gerät eine andere Buchse hat. MCP ist die eine Standardbuchse: Verpackst du ein Tool einmal als MCP-Server, kann jede App, die MCP spricht, sich anstecken. Laut [Spezifikation](https://modelcontextprotocol.io/specification/latest) sind die Nachrichten JSON-RPC 2.0, und der Entwurf ließ sich vom Language Server Protocol inspirieren.

Jede Beschreibung und jedes Ergebnis eines Tools landet im [Kontextfenster](@guide:context) des Modells und kostet [Tokens](@guide:tokens); wer viele Server anschließt, füllt es schneller.

Die Analogie hat eine Grenze, die du dir merken solltest: Eine Buchse transportiert Daten und sonst nichts. Ob das Gerät am anderen Ende vertrauenswürdig ist, entscheidet sie nicht.

## Das Bild in Worten

```
  DU
   |  fragst, erlaubst oder verbietest
   v
+--------------------------+        +-------------------+
| HOST (die KI-App)        |        | MODELL            |
|  +--------------------+  | <----> | entscheidet, ob   |
|  | MCP-CLIENT         |  |        | ein Tool genutzt  |
|  +---------+----------+  |        | wird              |
+------------|-------------+        +-------------------+
             |  JSON-RPC-2.0-Nachrichten
             |  (lokal: stdio  |  entfernt: Netzwerk)
             v
+--------------------------+
| MCP-SERVER               |   bietet: Tools / Ressourcen / Prompts
|  verpackt ein Dateisystem|
|  eine Datenbank, einen   |
|  Kalender ...            |
+--------------------------+
```

Der Ablauf hat fünf Schritte. Du richtest in deiner KI-App einen Server ein. Die App fragt den Server, was er anbietet. Bei einer Anfrage kann das Modell beschließen, eine Fähigkeit aufzurufen. Die App schickt den Aufruf an den Server und gibt das Ergebnis ans Modell zurück. Das Modell nutzt das Ergebnis für seine Antwort an dich. Viele Apps lassen dich einen Aufruf freigeben, bevor er läuft: Lass das eingeschaltet, bis du den Server wirklich verstehst.

## Im Inneren: die drei Dinge, die ein Server anbietet

| Konzept | Was es ist | Wer es steuert | Einfaches Beispiel |
| --- | --- | --- | --- |
| **Tools** | Aktionen, die das Modell auslösen lassen kann | Das Modell schlägt vor, du gibst frei | „Termin im Kalender anlegen“, „Datenbankabfrage ausführen“ |
| **Ressourcen** | Daten, die die App als Kontext lesen kann | Die App oder der Nutzer wählt sie aus | Eine Datei, ein Dokument, ein Datenbankeintrag |
| **Prompts** | Wiederverwendbare Prompt-Vorlagen | Der Nutzer wählt eine aus | „Fasse diesen Bericht im Standardformat zusammen“ |

Faustregel: **Tools handeln, Ressourcen liefern Information, Prompts liefern Ausgangspunkte.** Ein Server kann eines oder alle drei anbieten, und nicht jede App unterstützt jedes Konzept, lies also die Dokumentation deiner App.

Server laufen außerdem an zwei Orten. **Lokale Server** laufen auf deinem eigenen Rechner, oft von der App gestartet, und erreichen womöglich alles, was dein Benutzerkonto erreicht. **Entfernte Server** laufen im Internet, meist betrieben von einem Anbieter, du vertraust diesem Anbieter also deine Anfragen und Daten an. Keiner von beiden ist automatisch sicherer. Frage: Wer hat diesen Server geschrieben, worauf kann er zugreifen und was macht er mit meinen Daten? In der Praxis ist MCP eine Möglichkeit, wie ein [KI-Agent](@guide:agents) Hände und Augen bekommt. Tools wie [Claude Code](@guide:claude-code) können Server nutzen, um ihre Fähigkeiten zu erweitern, und ein Server kann die Brücke sein, über die ein Assistent Daten abruft, was [RAG](@guide:rag) ergänzt.

## Ein minimaler Server (Python, stdio)

Der [offizielle Quickstart](https://modelcontextprotocol.io/docs/develop/build-server) installiert `mcp[cli]` mit `uv`, verlangt Python 3.10 oder höher und sagt, dass das Python-SDK in Version 2.0.0 oder höher zu verwenden ist. Klassennamen im SDK haben sich zwischen Versionen geändert, **prüfe also die aktuelle Dokumentation**, bevor du kopierst.

```python
# Skizze nach dem offiziellen Quickstart. Namen in Anführungszeichen sind Platzhalter.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # Servername, den der Client sieht

@mcp.tool()
async def word_count(text: str) -> str:
    """Zählt die Wörter in einem Text."""   # diese Beschreibung liest das Modell
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # lokaler Server, von der KI-App gestartet
```

Zwei Details zeigen, wie die Teile zusammenhängen. Der Docstring wird zur Tool-Beschreibung, die das Modell liest, weshalb die Spezifikation Beschreibungen von nicht vertrauenswürdigen Servern als nicht vertrauenswürdige Eingabe behandelt. Und der Quickstart warnt, dass ein stdio-Server niemals nach stdout schreiben darf (also kein `print()`), weil das die JSON-RPC-Nachrichten beschädigt. Logge stattdessen nach stderr.

## Wo die Analogie bricht: Sicherheit im Detail

Die [Sicherheitsprinzipien](https://modelcontextprotocol.io/specification/latest) der Spezifikation sagen, dass Nutzer zustimmen müssen, bevor Daten weitergegeben oder ein Tool aufgerufen wird, dass Tools beliebige Codeausführung darstellen und dass Tool-Beschreibungen als nicht vertrauenswürdig gelten sollen, solange der Server nicht vertrauenswürdig ist. Das Protokoll kann das nicht erzwingen, also müssen es der Host und du tun. Die allgemeinen Gewohnheiten stehen in [KI sicher nutzen](@guide:safety).

| Risiko | Beispiel | Gegenmaßnahme |
| --- | --- | --- |
| Zu weiter Zugriff | Dateiserver zeigt auf die ganze Festplatte | Ein Ordner, nur lesend |
| Nicht vertrauenswürdiger Tool-Text | Beschreibung oder Ergebnis mit versteckten Anweisungen | Nur vertrauenswürdige Quellen, Freigaben anlassen |
| Prompt Injection über Inhalte | Eine Webseite, die der Assistent liest | Nicht fremde Eingaben, private Daten und Tools zum Versenden kombinieren |
| Zu viel Handlungsspielraum | Ein Tool, das löschen oder zahlen kann | Lese- und Schreib-Tools trennen, Bestätigung verlangen |
| Durchgesickerte Geheimnisse | Token in einer geteilten Konfiguration | Umgebungsvariablen, kurzlebige, eng begrenzte Token |

**Prompt Injection** ist Text, den das Modell liest, auf einer Webseite, in einer Mail oder einem Dokument, und der Anweisungen enthält, die es zu etwas bringen sollen, was du nicht verlangt hast. Diese Risiken entsprechen Einträgen wie Prompt Injection und Excessive Agency in den [OWASP Top 10 für LLM-Anwendungen](https://genai.owasp.org/llm-top-10/).

Bevor du einen Server von Dritten installierst, beantworte fünf Fragen: Wer pflegt ihn, und kannst du den Quellcode lesen? Welche Berechtigungen oder Scopes verlangt er genau? Läuft er lokal mit deinen Nutzerrechten oder entfernt, sodass deine Daten den Rechner verlassen? Kannst du mit einem Wegwerfkonto und reinem Lesezugriff beginnen? Und weißt du, wie du ihn entfernst und sein Token widerrufst? Dann fang klein an: ein risikoarmer Anwendungsfall wie ein Ordner mit unkritischen Notizen, nur lesend, manuelle Freigabe an, harmlose Testdaten, und erweitere Schritt für Schritt.

**Wann dieser Rat nicht gilt:** Nutzt du nur die eingebauten Konnektoren einer gehosteten App mit einer von Administratoren verwalteten Richtlinie, ist vieles davon schon für dich geregelt, wobei der Gedanke der minimalen Rechte weiter gilt. Und für eine einmalige Aufgabe kann ein einfaches Skript oder ein API-Aufruf simpler sein als MCP.

Du willst einem Assistenten Tools geben? Hol dir unsere kostenlose [Entwurfs-Checkliste für Agenten](@res:agents) und geh Ziel, Tools, Grenzen und Kontrollpunkte durch, bevor du etwas anschließt.

## Das Wichtigste in Kürze

- MCP ist ein offener Standard, im November 2024 von Anthropic vorgestellt, der KI-Apps (Clients) mit Toolsn und Daten (Servern) verbindet.
- Er ersetzt viele Einzelanbindungen durch einen gemeinsamen Weg.
- Server können Tools (Aktionen), Ressourcen (Daten) und Prompts (Vorlagen) anbieten.
- Lokale Server laufen auf deinem Rechner, entfernte Server online. Keiner ist automatisch sicher.
- Nutze minimale Rechte, vertraue nur Servern, denen du vertraust, achte auf Prompt Injection und lass die Freigaben an.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Introducing the Model Context Protocol, Anthropic, 25. November 2024](https://www.anthropic.com/news/model-context-protocol)
- [MCP-Spezifikation](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, offizieller Quickstart](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Häufige Fragen

### Ist MCP nur für Claude gedacht?

Nein. Anthropic hat es eingeführt, aber es ist ein offener Standard, und andere KI-Apps und Tools können ihn unterstützen. Schau in die Dokumentation jeder App, was sie unterstützt.

### Muss ich programmieren können, um MCP zu nutzen?

Nicht immer. Viele Apps erlauben es, fertige Server über die Einstellungen hinzuzufügen. Einen eigenen Server zu bauen erfordert dagegen Programmierkenntnisse.

### Was ist der Unterschied zwischen MCP und einer API?

Eine API ist eine konkrete Schnittstelle für einen Dienst. MCP ist ein gemeinsames Protokoll, mit dem KI-Apps Fähigkeiten vieler Server einheitlich entdecken und nutzen können, und ein Server verpackt darunter oft eine API.

### Ist MCP sicher?

Das Protokoll ist eine Art, Dinge zu verbinden, die Sicherheit hängt also von den Servern ab, die du wählst, von den Berechtigungen, die du vergibst, und von deinen Einstellungen. Wende minimale Rechte an und lass die Freigaben an.

### Was ist Prompt Injection?

Das ist der Fall, wenn Text, den die KI liest, etwa eine Webseite oder eine Mail, Anweisungen enthält, die sie dazu bringen sollen, etwas zu tun, was du nicht verlangt hast. Ein guter Grund, bei mächtigen Toolsn und fremden Inhalten vorsichtig zu sein.
