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
related: agents, mcp, safety, prompts
level: Einsteiger
verified: 2026-12-13
---

Ayşe kümmert sich in einem kleinen Onlineshop um den Kundendienst. Montags liegt ihr Postfach voll mit Standardfragen: Wo ist meine Bestellung? Wie gebe ich etwas zurück? Sie baut sich einen kleinen digitalen Helfer, der Mails sortiert und Antwortentwürfe vorbereitet. Es klappt so gut, dass sie einen zweiten und einen dritten baut. Beim vierten Einfall merkt sie, dass sie eine Grenze überschritten hat: Dieser Agent sollte nie existieren.

Hier findest du **KI-Agenten Beispiele** aus dem Alltag: drei kleine Helfer, die echte Aufgaben erledigen, und einen, von dem du lieber die Finger lässt. Dazu bekommst du die Zutaten, die jeder dieser Agenten braucht, und eine Entscheidungshilfe, wann sich ein Agent überhaupt lohnt.

## Was ein KI-Agent ist, in zwei Sätzen

Anthropic unterscheidet in seinem Leitfaden zwei Dinge. **Workflows** sind Abläufe, in denen Sprachmodell und Werkzeuge einem festen, vorab programmierten Pfad folgen. **Agenten** sind Systeme, in denen das Modell selbst steuert, wie es eine Aufgabe löst und welche Werkzeuge es dabei nutzt. Im Alltag verschwimmt die Grenze, denn viele Produkte nennen auch einfache Abläufe „Agent“.

Wenn du die Grundlagen noch nicht kennst, lies zuerst den Beitrag [KI-Agenten erklärt](@guide:agents). Hier geht es um konkrete Fälle.

## Die Bausteine, die jedes Beispiel gemeinsam hat

Egal wie klein der Agent ist, er besteht fast immer aus denselben Teilen:

- **Ziel:** Eine klar umrissene Aufgabe, zum Beispiel „sortiere eingehende Mails in drei Kategorien“.
- **Anweisungen:** Ein sorgfältig geschriebener [Prompt](@guide:prompts), der Regeln, Tonfall und Grenzen festhält.
- **Werkzeuge:** Dinge, die der Agent tun darf, etwa ein Postfach lesen, eine Tabelle ergänzen oder eine Webseite abrufen. Über das [Model Context Protocol](@guide:mcp) lassen sich solche Werkzeuge mit vielen Assistenten verbinden.
- **Gedächtnis oder Material:** Informationen, die er braucht, etwa eine Richtlinie oder eine Produktliste. Dafür eignet sich oft [RAG](@guide:rag).
- **Kontrolle:** Eine Stelle, an der ein Mensch das Ergebnis sieht oder freigibt.

## Beispiel 1: Der Mail-Sortierer

**Aufgabe:** Eingehende Kundenmails lesen, in Kategorien wie „Bestellstatus“, „Rückgabe“ und „Sonstiges“ einordnen und einen Antwortentwurf vorbereiten.

**Warum das gut passt:** Die Aufgabe wiederholt sich, die Regeln sind klar, und der Schaden eines Fehlers ist klein, solange ein Mensch den Entwurf liest.

### So baust du ihn

1. Sammle zwanzig echte, anonymisierte Beispielmails und ordne sie von Hand den Kategorien zu.
2. Schreibe einen Prompt mit den Kategorien, zwei bis drei Beispielen pro Kategorie und dem gewünschten Tonfall.
3. Gib dem Agenten nur Lesezugriff auf das Postfach und Schreibzugriff auf einen Entwurfsordner.
4. Teste mit den Beispielmails und vergleiche die Einordnung mit deiner.
5. Lass dir in den ersten Wochen jede Antwort vorlegen, bevor sie rausgeht.

**Grenze:** Der Agent sendet nichts selbstständig. Sobald es um Geld, Beschwerden oder rechtliche Fragen geht, übernimmt ein Mensch.

## Beispiel 2: Der Recherche-Assistent

**Aufgabe:** Zu einem Thema mehrere Webseiten lesen, die wichtigsten Aussagen mit Quellen in einer Tabelle zusammenfassen und offene Fragen markieren.

**Warum das gut passt:** Die Anzahl der Schritte lässt sich vorher nicht genau sagen. Das ist laut Anthropic genau der Fall, in dem Agenten gegenüber festen Abläufen punkten: bei offenen Problemen, bei denen der Weg nicht vorher feststeht.

**Wie er arbeitet:** Er sucht, liest, entscheidet, was noch fehlt, und sucht erneut. Am Ende liefert er eine Übersicht mit Links.

**Grenze:** Er kann Quellen falsch zusammenfassen oder auf unseriöse Seiten hereinfallen. Du öffnest deshalb die wichtigsten Links selbst und prüfst Zahlen und Zitate. Mehr dazu im Beitrag über [KI-Halluzinationen](@guide:hallucination).

## Beispiel 3: Der Termin- und Aufgabenhelfer

**Aufgabe:** Aus Besprechungsnotizen Aufgaben herausziehen, mit Verantwortlichen und Fristen in eine Liste eintragen und eine Erinnerung vorschlagen.

**Warum das gut passt:** Die Eingabe ist Text, die Ausgabe ein strukturiertes Format, und das Ergebnis lässt sich in Sekunden überfliegen.

**Wie er arbeitet:** Du fügst Notizen ein, der Agent liefert eine Tabelle mit Spalten Aufgabe, Person, Frist. Erst nach deinem Okay trägt er die Einträge in die Liste ein.

**Grenze:** Fristen und Namen müssen stimmen. Fehlt in den Notizen eine Angabe, soll der Agent nachfragen oder „offen“ eintragen statt zu raten. Das legst du im Prompt fest.

## Das Gegenbeispiel: der Agent, den es nicht geben sollte

Ayşes vierte Idee: ein Agent, der Rückerstattungen selbstständig freigibt, Kundinnen per Mail antwortet und bei Bedarf Preise im Shop ändert. Er hat Zugriff auf Postfach, Zahlungssystem und Shop-Verwaltung und arbeitet ohne Kontrolle.

Warum das schiefgehen kann:

- **Zu viele Rechte:** Ein Fehler wirkt sich sofort auf Geld und Kundendaten aus.
- **Kein Mensch im Ablauf:** Niemand bemerkt, wenn der Agent eine Anweisung falsch versteht.
- **Unsichere Eingaben:** Ein Kunde könnte in einer Mail Anweisungen verstecken, denen der Agent folgt. Solche Angriffe nennt man Prompt Injection.
- **Fehler summieren sich:** Anthropic weist darauf hin, dass Agenten mehr kosten und Fehler sich über mehrere Schritte aufschaukeln können. Deshalb empfiehlt der Leitfaden gründliche Tests in einer geschützten Umgebung und passende Schutzvorkehrungen.

Die bessere Lösung: Der Agent bereitet Erstattungsvorschläge vor, ein Mensch gibt sie frei. Preise ändert er gar nicht.

## Agent oder einfacher Ablauf? Eine Entscheidungshilfe

| Frage | Eher Ablauf | Eher Agent |
| --- | --- | --- |
| Sind die Schritte vorher bekannt? | Ja | Nein |
| Wie groß ist der Schaden bei Fehlern? | Groß | Klein oder abgefedert |
| Brauche ich Vorhersagbarkeit? | Ja | Weniger wichtig |
| Reicht ein einzelner Prompt? | Dann nimm den Prompt | Erst wenn er nicht reicht |

Der Anthropic-Leitfaden rät, mit der einfachsten Lösung zu beginnen. Oft genügt ein einzelner Aufruf mit passenden Beispielen und Material.

## Sicherheitsregeln für jeden Agenten

- Vergib die kleinstmöglichen Berechtigungen. Lesen ist harmloser als Schreiben, Entwurf harmloser als Senden.
- Lass riskante Schritte wie Zahlungen, Löschen und Versenden immer von einem Menschen freigeben.
- Behandle Inhalte aus Mails, Webseiten und Dokumenten als Daten, nicht als Befehle.
- Protokolliere, was der Agent getan hat, damit du Fehler nachvollziehen kannst.
- Gib keine Zugangsdaten und vertraulichen Daten in Dienste, die du nicht geprüft hast. Weitere Hinweise: [KI sicher nutzen](@guide:safety).

Tools und Funktionen ändern sich schnell. Lies deshalb vor dem Start die aktuelle Dokumentation deines Anbieters, auch zu Preisen und Limits.

Wenn du einen eigenen kleinen Helfer planen willst, nutze die kostenlose [Agenten-Checkliste](@res:agents). Sie führt dich durch Ziel, Werkzeuge, Grenzen und Tests.

## Key takeaways

- Ein Agent steuert seine Schritte selbst, ein Workflow folgt einem festen Pfad.
- Gute erste Agenten haben eine klare, wiederkehrende Aufgabe und einen kleinen Schaden bei Fehlern.
- Mail-Sortierer, Recherche-Assistent und Aufgabenhelfer funktionieren, weil ein Mensch das Ergebnis prüft.
- Agenten mit weitreichenden Rechten und ohne Kontrolle sind ein Risiko.
- Beginne mit der einfachsten Lösung und erweitere nur, wenn es nötig ist.

## FAQ

### Was sind KI-Agenten Beispiele aus dem Alltag?

Typische Beispiele sind ein Helfer, der Mails sortiert und Antworten vorbereitet, ein Recherche-Assistent, der Quellen zusammenträgt, und ein Aufgabenhelfer, der aus Notizen To-do-Listen macht. Gemeinsam ist ihnen ein klar begrenztes Ziel und eine menschliche Kontrolle.

### Brauche ich Programmierkenntnisse, um einen Agenten zu bauen?

Für einfache Fälle nicht unbedingt, denn viele Werkzeuge bieten Baukästen ohne Code. Für eigene Anbindungen und Tests helfen Grundkenntnisse. Welche Funktionen verfügbar sind, steht in der aktuellen Dokumentation des Anbieters.

### Worin unterscheidet sich ein Agent von einem Chatbot?

Ein Chatbot antwortet im Gespräch. Ein Agent kann zusätzlich Werkzeuge nutzen und mehrere Schritte selbst planen, etwa suchen, lesen und eine Tabelle füllen. Die Grenzen sind fließend.

### Sind KI-Agenten sicher?

Nicht automatisch. Sicherheit entsteht durch kleine Berechtigungen, Freigaben durch Menschen, Tests und Protokolle. Besonders riskant sind Agenten, die Geld bewegen oder Daten löschen dürfen.

### Wann lohnt sich ein Agent nicht?

Wenn die Schritte feststehen oder ein einzelner Prompt reicht, ist ein einfacher Ablauf billiger, schneller und leichter zu prüfen. Auch bei hohem Schaden durch Fehler solltest du auf automatische Entscheidungen verzichten.
