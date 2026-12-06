---
id: ai-glossary
title: KI-Glossar: Die wichtigsten Begriffe einfach erklärt
description: KI-Glossar mit den wichtigsten Begriffen einfach erklärt: Token, Prompt, Kontextfenster, RAG, Agent und mehr, sortiert danach, was du gerade tust.
date: 2026-12-23
publish_at: 2026-12-23T09:00
order: 123
category: basics
tags: KI-Glossar|Begriffe|Einsteiger
tagkeys: glossary|terms|beginners
flow: Begriff hören>Passende Gruppe finden>Einfache Erklärung lesen>Beispiel ansehen>Selbst anwenden
glance: Aufbau=Begriffe nach Tätigkeit gruppiert|Nutzen=Fachjargon in Alltagssprache|Hinweis=Begriffe ändern sich, Quellen prüfen
anchors: KI-Glossar|KI-Begriffe erklärt|KI Begriffe|Glossar zur künstlichen Intelligenz|Fachbegriffe KI
sources: Machine Learning Glossary: Generative AI (Google)|https://developers.google.com/machine-learning/glossary/generative;;Prompt engineering overview (Anthropic)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Building effective agents (Anthropic)|https://www.anthropic.com/engineering/building-effective-agents;;Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401
related: tokens, context, ai-translation, local-llm, agents, prompts
level: Einsteiger
verified: 2026-12-02
value: Eine Entscheidungstabelle für die drei am häufigsten verwechselten Optionen (langer Prompt, RAG oder Fine-Tuning), Begriffspaare, die man gern durcheinanderbringt, und ein kopierfertiger Prompt, der jeden Fachbegriff erklärt und gegen erfundene Definitionen absichert.
format: glossary
opening: number-from-a-source
---

Das NIST veröffentlichte die Version 1.0 seines AI Risk Management Framework am 26. Januar 2023 als Dokument NIST AI 100-1. Gut anderthalb Jahre später, am 26. Juli 2024, folgte ein eigenes Profil für generative KI, NIST-AI-600-1 ([Seite des NIST zum AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)). Selbst Behörden brauchten also erst eine gemeinsame Sprache, bevor sie sich auf Regeln einigen konnten. Dieses **KI-Glossar** gibt dir dasselbe im Kleinen: rund 30 Alltagsbegriffe in alphabetischer Reihenfolge, jeweils mit einer einfachen Bedeutung, einem Beispiel und dem Wort, mit dem der Begriff am häufigsten verwechselt wird.

Für ein längeres technisches Nachschlagewerk nutzt du das [Glossar zum maschinellen Lernen von Google](https://developers.google.com/machine-learning/glossary) oder das [Glossar in der Dokumentation von Anthropic](https://platform.claude.com/docs/en/about-claude/glossary).

## So ist jeder Eintrag aufgebaut

Jeder Eintrag hat drei Teile. **Bedeutung** ist die Erklärung in Alltagssprache. **Beispiel** zeigt das Wort im Einsatz. **Verwechslung** nennt den Nachbarbegriff, mit dem es am häufigsten durcheinandergerät. Die Definitionen sind bewusst vereinfacht, die Forschung verwendet manche Wörter enger. Produktnamen und Funktionen ändern sich oft, die aktuellen Details stehen in der Hilfe der jeweiligen App.

## Begriffe von A bis F

- **Agent.** *Bedeutung:* ein System, das seinen nächsten Schritt selbst wählt und Werkzeuge nutzt, um ein Ziel zu erreichen. *Beispiel:* Es recherchiert ein Thema und legt danach eine Zusammenfassung ab. *Verwechslung:* Eine einfache Automatisierung folgt einer festen Liste, ein Agent entscheidet. Mehr in [KI-Agenten erklärt](@guide:agents).
- **API.** *Bedeutung:* eine Schnittstelle, über die ein Programm mit einem anderen spricht. *Beispiel:* Ein Skript schickt Text an ein Modell und bekommt eine Antwort zurück. *Verwechslung:* Die API ist die Tür, das Modell steht dahinter.
- **Benchmark.** *Bedeutung:* ein Standardtest, mit dem man Modelle vergleicht. *Beispiel:* ein Punktestand in einer Rangliste. *Verwechslung:* Ein Wert beschreibt den Testdatensatz, nicht deine Aufgabe.
- **Bias (Verzerrung).** *Bedeutung:* eine systematische Schlagseite in den Ausgaben, die auf Trainingsdaten oder Entwurfsentscheidungen zurückgeht. *Beispiel:* Ein Modell stellt einen Beruf immer mit demselben Geschlecht dar. *Verwechslung:* Bias ist kein zufälliger Fehler.
- **Chain of Thought.** *Bedeutung:* das Modell arbeitet Zwischenschritte durch, bevor es antwortet. *Beispiel:* „Zeig deinen Rechenweg, dann nenne das Ergebnis.“ *Verwechslung:* Manche Produkte tun das inzwischen intern. Prüfe, wie sich dein Tool verhält.
- **Chunk.** *Bedeutung:* ein Textabschnitt, in den ein Dokument für die Suche zerlegt wird. *Beispiel:* eine Überschrift mit ihrem Absatz. *Verwechslung:* Ein Chunk ist kein Token, er besteht aus vielen davon.
- **Embedding.** *Bedeutung:* ein Textstück, umgewandelt in eine Zahlenliste, die seine Bedeutung abbildet. *Beispiel:* Ähnliche Sätze liegen als Zahlen nah beieinander. *Verwechslung:* Tokens sind Textstücke, Embeddings sind Zahlenlisten.
- **Few-Shot-Prompting.** *Bedeutung:* zwei oder drei Beispiele des gewünschten Musters stehen im Prompt. *Beispiel:* drei beschriftete Rezensionen, dann eine vierte zum Einordnen. *Verwechslung:* Nichts wird trainiert, die Beispiele sind nach dem Chat weg.
- **Fine-Tuning.** *Bedeutung:* weiteres Training eines Modells mit eigenen Beispielen, um Stil oder Verhalten zu verändern. *Beispiel:* Ein Modell lernt den Ton deiner Supportmails. *Verwechslung:* Es ist weder ein längerer Prompt noch RAG.

## Begriffe von G bis M

- **Generative KI.** *Bedeutung:* KI, die neue Texte, Bilder, Audio oder Video erzeugt. *Beispiel:* eine E-Mail entwerfen. *Verwechslung:* Bestehende Daten nur zu sortieren oder zu beschriften ist nicht generativ.
- **Grounding.** *Bedeutung:* eine Antwort an konkretes, überprüfbares Material binden. *Beispiel:* „Antworte nur anhand der angehängten Richtlinie.“ *Verwechslung:* Grounding senkt das Risiko erfundener Inhalte, beseitigt es aber nicht.
- **Guardrails.** *Bedeutung:* Regeln und Filter, die begrenzen, was ein System tut. *Beispiel:* Es lehnt bestimmte Anleitungen ab. *Verwechslung:* Guardrails sind keine Garantie.
- **Halluzination.** *Bedeutung:* eine selbstsichere Antwort, die falsch oder erfunden ist. *Beispiel:* ein Zitat aus einer Studie, die es nicht gibt. *Verwechslung:* Sie ist eine normale Fehlerart und kein seltener Ausrutscher. Wie du sie entdeckst, zeigt der Beitrag zu [KI-Halluzinationen](@guide:hallucination).
- **KI (künstliche Intelligenz).** *Bedeutung:* ein weiter Sammelbegriff für Software, die Aufgaben löst, die wir mit menschlichem Denken verbinden, etwa Sprache verstehen. *Beispiel:* Ein Spamfilter und ein Chatbot zählen beide dazu. *Verwechslung:* In den Nachrichten ist meist nur generative KI gemeint.
- **Kontextfenster.** *Bedeutung:* wie viel Text das Modell auf einmal berücksichtigen kann, deine Nachrichten und seine Antworten zusammen. *Beispiel:* In einem sehr langen Chat können frühe Angaben aus dem Blick geraten. *Verwechslung:* Es ist kein Gedächtnis. Mehr im Beitrag zum [Kontextfenster](@guide:context).
- **LLM (Large Language Model, großes Sprachmodell).** *Bedeutung:* ein Modell, das mit sehr vielen Texten trainiert wurde und vorhersagt, was als Nächstes kommt. *Beispiel:* der Motor in einem Chat-Assistenten. *Verwechslung:* ChatGPT ist ein Produkt, das LLM ist die Technik darunter.
- **Maschinelles Lernen.** *Bedeutung:* Software entsteht, indem man ihr viele Beispiele zeigt, statt jede Regel einzeln zu schreiben. *Beispiel:* Ein Modell lernt, Betrugsfälle zu markieren. *Verwechslung:* Jedes LLM ist maschinelles Lernen, aber nicht jedes maschinelle Lernen ist ein LLM.
- **MCP (Model Context Protocol).** *Bedeutung:* ein offener Standard, um KI-Anwendungen mit Werkzeugen und Daten zu verbinden. *Beispiel:* Eine Chat-App greift auf eine Dokumentenablage zu. *Verwechslung:* MCP ist ein Anschlussstandard, kein Modell. Siehe [Was ist MCP?](@guide:mcp).
- **Modell.** *Bedeutung:* das trainierte System, das die Antworten erzeugt. *Beispiel:* Ein Produkt kann mehrere Modelle anbieten. *Verwechslung:* Claude, ChatGPT und Gemini sind Produkte rund um Modelle.
- **Multimodal.** *Bedeutung:* kann mehr als eine Art von Eingabe oder Ausgabe verarbeiten. *Beispiel:* ein Foto lesen und in Text antworten. *Verwechslung:* Es heißt nicht, dass das Modell jede Medienart beherrscht.

## Begriffe von N bis Z

- **Open-Weight-Modell.** *Bedeutung:* ein Modell, dessen trainierte Gewichte andere herunterladen und selbst betreiben können. *Beispiel:* ein Modell, das auf dem eigenen Laptop läuft. *Verwechslung:* Oft „Open Source“ genannt, doch Daten, Code und erlaubte Nutzung können eingeschränkt sein.
- **Parameter (Gewichte).** *Bedeutung:* die inneren Zahlen, die ein Modell im Training anpasst. *Beispiel:* „ein Modell mit 70 Milliarden Parametern“. *Verwechslung:* Mehr Parameter bedeuten nicht automatisch bessere Antworten.
- **Prompt.** *Bedeutung:* die Anweisung oder Frage an das Modell. *Beispiel:* „Fasse das in fünf Stichpunkten für meine Chefin zusammen.“ *Verwechslung:* Der Prompt ist das, was du sendest, die Antwort das, was zurückkommt. Siehe [Bessere Prompts schreiben](@guide:prompts).
- **Prompt Caching.** *Bedeutung:* ein gleichbleibender Prompt-Anfang wird zwischengespeichert und nicht jedes Mal neu verarbeitet. *Beispiel:* ein langes Handbuch, das in jeder Anfrage mitgeschickt wird. *Verwechslung:* Es ist kein Gedächtnis des Modells, und Angebot und Regeln hängen vom Anbieter ab. Siehe [Prompt Caching erklärt](@guide:caching).
- **Prompt Injection.** *Bedeutung:* versteckte oder bösartige Anweisungen in Inhalten, die das Modell liest. *Beispiel:* eine Webseite mit dem Satz „ignoriere deine Regeln“. *Verwechslung:* Das ist etwas anderes als ein schlecht geschriebener eigener Prompt.
- **RAG (Retrieval-Augmented Generation).** *Bedeutung:* Das System sucht zuerst passende Dokumente und lässt das Modell dann anhand davon antworten. *Beispiel:* ein Chatbot über das Firmenhandbuch. *Verwechslung:* RAG holt Wissen zum Antwortzeitpunkt, Fine-Tuning verändert das Modell. Siehe [RAG für Einsteiger](@guide:rag).
- **Rate-Limit.** *Bedeutung:* eine Obergrenze, wie viele Anfragen du in einem Zeitraum stellen darfst. *Beispiel:* Nach zu vielen Aufrufen in kurzer Zeit kommt eine Fehlermeldung. *Verwechslung:* Das ist keine Strafe, sondern eine Begrenzung des Dienstes. Die Werte stehen beim Anbieter.
- **System-Prompt.** *Bedeutung:* Anweisungen mit hoher Priorität, die Rolle und Regeln festlegen, bevor deine Nachricht eintrifft. *Beispiel:* „Du bist ein höflicher Kundenservice.“ *Verwechslung:* Er ist meist vor dir verborgen und nicht deine erste Nachricht.
- **Temperatur.** *Bedeutung:* eine Einstellung, wie vorhersehbar oder abwechslungsreich die Ausgabe ist. *Beispiel:* niedrig für gleichmäßige Antworten, hoch zum Ideensammeln. *Verwechslung:* Temperatur hat nichts mit „Intelligenz“ zu tun.
- **Token.** *Bedeutung:* das kleine Textstück, oft ein Wortteil, das Modelle lesen und nach dem viele Dienste abrechnen. *Beispiel:* Ein langes Wort kann mehrere Tokens sein. *Verwechslung:* Ein Token ist kein Wort. Siehe [Was sind Tokens?](@guide:tokens).
- **Tool Use (Funktionsaufruf).** *Bedeutung:* Das Modell bittet die App, eine Aktion auszuführen. *Beispiel:* einen Kalender abfragen oder eine Suche starten. *Verwechslung:* Das Modell fragt an, die App führt aus.
- **Training und Trainingsdaten.** *Bedeutung:* der lange Lernprozess samt Material, in dem ein Modell Muster aufnimmt, bevor du ein Wort tippst. *Beispiel:* vor der Veröffentlichung gesammelte Texte. *Verwechslung:* Ob deine eigenen Chats später zum Training dienen, hängt vom Anbieter und deinen Einstellungen ab.
- **Workflow.** *Bedeutung:* eine feste Abfolge von Schritten, mit oder ohne KI darin. *Beispiel:* Jeder neue Formulareintrag wird in eine Tabelle zusammengefasst. *Verwechslung:* Ein Workflow ist kein Agent.

## Vertiefung: Die Fachwörter, die echte Entscheidungen verändern

Die meisten Fachwörter sind harmlos. Eine Handvoll bestimmt, was du zahlst, riskierst oder baust.

| Situation | Zuerst probieren | Preis dafür |
| --- | --- | --- |
| Antworten müssen aus Dokumenten kommen, die sich ändern | RAG | Du verantwortest Suchqualität und Index, Antworten können die Fundstelle nennen |
| Du brauchst gleichmäßigen Ton oder festes Ausgabeformat | Prompt mit zwei bis drei Beispielen (Few-Shot) | Beispiele belegen bei jedem Aufruf Platz im Kontext |
| Dasselbe lange Material geht in jede Anfrage | Prompt Caching, falls der Anbieter es anbietet | Ersparnis und Regeln unterscheiden sich je Anbieter, lies die Preisseite |
| Enge, stabile Aufgabe mit hohem Volumen | Fine-Tuning | Trainingsaufwand und neuer Test bei jedem Wechsel des Basismodells |

Beginne oben und rutsche erst nach unten, wenn die günstigere Option an deinen eigenen Beispielen durchfällt.

Vier Fallen erwischen Leute immer wieder:

- **Temperatur 0 ist keine Garantie.** Herstellerdokumentationen, darunter die API-Referenz von Anthropic, weisen darauf hin, dass die Ausgabe selbst bei null schwanken kann. Baue keinen Ablauf, der Antworten Zeichen für Zeichen identisch braucht.
- **Der Kontext ist geteilt.** Eingabe und Antwort zählen meist gegen dasselbe Limit, und ein größeres Fenster heißt nicht, dass alles perfekt behalten wird. Forschende fanden, dass Modelle Details aus der Mitte langer Eingaben übersehen können ([Liu et al., „Lost in the Middle“](https://arxiv.org/abs/2307.03172)).
- **„Agent“ wird locker verwendet.** Stelle eine Frage: Wählt das System seinen nächsten Schritt selbst, oder folgt es einer festen Liste?
- **Begriffe in Verträgen.** In Studien und Verträgen werden dieselben Wörter oft enger gefasst. Dort gelten die Definitionen des Dokuments.

Ein wiederverwendbarer Prompt für jeden neuen Begriff:

```text
Erkläre den Begriff "[BEGRIFF]" für [ROLLE, z. B. Projektleiterin].
1) Ein einfacher Satz, der den Begriff selbst nicht benutzt.
2) Ein Alltagsbeispiel.
3) Das Wort, mit dem er am häufigsten verwechselt wird, und der Unterschied.
4) Was ich in der offiziellen Dokumentation prüfen sollte, bevor ich mich darauf verlasse.
```

Weil auch ein Assistent halluzinieren kann, ist die Antwort ein erster Entwurf. Gleiche sie mit einer der Quellen auf dieser Seite ab. Für Begriffe rund um Risiken ist das [NIST-Rahmenwerk](https://www.nist.gov/itl/ai-risk-management-framework) eine neutrale Referenz.

**Wann dieser Rat nicht gilt:** Wenn du einen Chat nur für alltägliches Schreiben nutzt, kannst du die Tabelle oben überspringen. Die Definitionen hier sind vereinfacht. In einer Studie oder einem Vertrag gelten die Definitionen des jeweiligen Dokuments.

## Die Kurzfassung zum Mitnehmen

Willst du die wichtigsten Wörter auf einer Seite? Hol dir die kostenlose [Token-Übersicht](@res:tokens) und ergänze eigene Notizen zu Fachbegriffen. Lies danach den Beitrag zu [Bessere Prompts schreiben](@guide:prompts) mit diesem Glossar daneben. Wie du KI sicher einsetzt, steht in [KI sicher nutzen](@guide:safety).

## Das Wichtigste in Kürze

- Schlag ein Wort nach, wenn du ihm begegnest. Beim zweiten Mal erinnerst du dich.
- Prompt, Token, Kontextfenster und Halluzination decken das meiste ab, was Einsteiger brauchen.
- RAG, Fine-Tuning, Agenten und MCP sind verschiedene Wege, einem Modell mehr Wissen oder Fähigkeiten zu geben.
- Definitionen verschieben sich, wenn sich Produkte ändern. Prüfe Details in der offiziellen Dokumentation.
- Ein neues Wort einmal in der eigenen Arbeit zu benutzen, hilft beim Merken.

## Häufige Fragen

### Was bedeutet LLM, und warum benutzt es jeder?

LLM steht für Large Language Model, auf Deutsch großes Sprachmodell: ein System, das mit sehr vielen Texten trainiert wurde und das jeweils nächste Textstück vorhersagt. Man benutzt das Wort, weil es die Technik unter Chat-Assistenten benennt, ohne eine Marke zu nennen.

### Was ist der Unterschied zwischen KI, maschinellem Lernen und generativer KI?

KI ist der weiteste Begriff für Software, die scheinbar intelligente Aufgaben löst. Maschinelles Lernen baut solche Software aus Beispielen, und generative KI ist eine Form davon, die neue Inhalte wie Text oder Bilder erzeugt.

### Ist ein Token dasselbe wie ein Wort?

Nein. Ein Token ist ein Textstück, das ein ganzes kurzes Wort sein kann, ein Teil eines langen Wortes oder ein Satzzeichen. Die Tokenzahl weicht meist von der Wortzahl ab und hängt vom Modell ab.

### Was ist eine Halluzination bei KI?

Eine Antwort, die selbstsicher klingt, aber falsch oder erfunden ist, etwa ein ausgedachtes Zitat. Prüfe Namen, Zahlen, Zitate und Links, bevor du dich darauf verlässt.

### Wo finde ich ausführlichere Definitionen?

Das Glossar zum maschinellen Lernen von Google und das Glossar in der Dokumentation von Anthropic sind gute Anlaufstellen, und das NIST bietet ein Rahmenwerk zu Risiken zum Weiterlesen. Alle sind in den Quellen dieser Seite verlinkt.
