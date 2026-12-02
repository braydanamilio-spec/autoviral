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
related: tokens, context, agents, prompts
level: Einsteiger
verified: 2026-12-02
value: A decision table for the three most confused options (long prompt vs RAG vs fine-tuning), a list of look-alike term pairs that people mix up, and a copy-paste prompt that makes an assistant explain any jargon at three levels with a built-in check against invented definitions.
---

Beim Mittagessen fallen Sätze wie: „Das Modell halluziniert, wenn der Prompt zu lang ist und das Kontextfenster überläuft.“ Oder: „Wir bauen einen Agenten mit RAG.“ Du nickst, aber im Kopf läuft eine Suche. Wer so etwas schon einmal erlebt hat, braucht ein **KI-Glossar**, das Fachbegriffe nicht alphabetisch abarbeitet, sondern so sortiert, wie du ihnen begegnest: nach dem, was du gerade tust.

Hier sind die wichtigsten Begriffe einfach erklärt, mit je einem kurzen Beispiel. Die Erklärungen bleiben bewusst allgemein und nennen keine Zahlen, die sich schnell ändern. Wo ein eigener Beitrag existiert, verlinke ich ihn zum Vertiefen.

## Grundlagen: Woraus KI-Assistenten bestehen

**Künstliche Intelligenz (KI)** ist ein Sammelbegriff für Computersysteme, die Aufgaben lösen, für die man sonst menschliches Denken braucht, zum Beispiel Texte verstehen oder Bilder erkennen.

**Maschinelles Lernen** bedeutet, dass ein System Muster aus Daten lernt, statt dass jemand jede Regel von Hand programmiert.

**Sprachmodell (LLM)** steht für „Large Language Model“. Es ist ein Modell, das mit sehr vielen Texten trainiert wurde und Sprache erzeugen und verarbeiten kann. ChatGPT, Claude und Gemini sind Assistenten, die auf solchen Modellen aufbauen.

**Generative KI** nennt man Systeme, die neue Inhalte erzeugen, etwa Text, Bilder oder Code, statt nur bestehende Daten zu sortieren.

**Training** ist die Lernphase, in der das Modell aus Daten seine Fähigkeiten erwirbt. Danach ist sein Wissen auf einen bestimmten Stichtag begrenzt.

**Parameter** sind die inneren Stellschrauben eines Modells, die beim Training angepasst werden. Du siehst sie nie, hörst aber oft, ein Modell sei „groß“, weil es viele davon hat.

## Wenn du mit dem Assistenten schreibst

**Prompt** ist deine Eingabe an die KI: Frage, Auftrag, Beispiel oder alles zusammen. Das [Google-Glossar zu generativer KI](https://developers.google.com/machine-learning/glossary/generative) beschreibt Prompt Engineering als das Gestalten von Prompts, damit ein Modell die gewünschte Antwort liefert. Praktische Tipps findest du in der Anleitung [Bessere Prompts schreiben](@guide:prompts).

**System-Prompt** sind Grundregeln, die vor deiner Eingabe stehen, zum Beispiel Rolle und Tonfall des Assistenten. Du siehst sie in vielen Apps nicht, aber sie prägen die Antworten.

**Few-Shot-Prompting** heißt, dem Modell ein paar Beispiele im Prompt zu zeigen. Es soll das Muster erkennen und fortsetzen.

**Temperatur** ist ein Einstellwert, der steuert, wie zufällig die Antworten sind. Niedrige Werte machen sie gleichmäßiger, höhere abwechslungsreicher. Ob du ihn ändern kannst, hängt vom Werkzeug ab.

**Antwortformat** meint die Form, die du vorgibst: Liste, Tabelle, JSON, E-Mail.

## Wenn du über Kosten und Grenzen stolperst

**Token** sind die kleinen Textstücke, in die ein Modell Sprache zerlegt. Ein Token ist oft ein Wortteil oder ein kurzes Wort. Abgerechnet wird bei vielen Diensten nach Tokens. Wie das genau funktioniert, erklärt der Beitrag [Was sind Tokens?](@guide:tokens).

**Kontextfenster** ist die Textmenge, die ein Modell bei einer Anfrage gleichzeitig berücksichtigen kann: Anweisungen, Verlauf, Dateien und Antwort zusammen. Ist das Fenster voll, geht Material verloren oder der Dienst lehnt die Anfrage ab. Mehr dazu im Beitrag zum [Kontextfenster](@guide:context).

**Latenz** ist die Wartezeit bis zur Antwort.

**Prompt Caching** bedeutet, einen gleichbleibenden Anfang des Prompts zwischenzuspeichern, damit er nicht jedes Mal neu verarbeitet werden muss. Ob und wie das angeboten wird, hängt vom Anbieter ab. Siehe [Prompt Caching erklärt](@guide:caching).

**Rate Limit** ist eine Obergrenze, wie viele Anfragen du in einem Zeitraum stellen darfst. Die konkreten Werte stehen auf der Seite deines Anbieters.

## Wenn die Antworten nicht stimmen

**Halluzination** nennt man es, wenn ein Modell Aussagen erfindet, die plausibel klingen, aber falsch sind. Das Google-Glossar beschreibt sie als plausibel wirkende, aber sachlich falsche Ausgabe. Gegenmittel sind Quellen, Rückfragen und eigenes Prüfen. Der Beitrag [KI-Halluzinationen erklärt](@guide:hallucination) geht darauf ein.

**Bias** (Verzerrung) entsteht, wenn Trainingsdaten oder Methoden bestimmte Gruppen oder Sichtweisen bevorzugen, was sich in Antworten zeigen kann.

**Grounding** bedeutet, Antworten an überprüfbare Quellen zu binden, etwa an deine Dokumente.

**Fine-Tuning** ist ein zusätzlicher, aufgabenspezifischer Trainingsdurchgang auf ein bereits trainiertes Modell. Du nutzt es eher für Stil und Verhalten als für schnell wechselnde Fakten.

## Wenn du dem Assistenten eigenes Wissen geben willst

**Embedding** ist die Umwandlung eines Textstücks in eine Zahlenliste, die seine Bedeutung abbildet. Ähnliche Texte liegen dadurch nah beieinander.

**Vektordatenbank** speichert Embeddings und findet die ähnlichsten schnell.

**Chunk** ist ein Textabschnitt, in den ein Dokument für die Suche zerlegt wird.

**RAG (Retrieval-Augmented Generation)** kombiniert eine Suche in Dokumenten mit einem Sprachmodell. Der Begriff geht auf eine [Arbeit von 2020](https://arxiv.org/abs/2005.11401) zurück. Du findest sie in der Quellenliste unten. Eine Einführung bietet [RAG für Einsteiger](@guide:rag).

## Wenn die KI selbst handeln soll

**Agent** ist ein System, in dem das Sprachmodell selbst steuert, wie es eine Aufgabe löst und welche Werkzeuge es nutzt. [Anthropic](https://www.anthropic.com/engineering/building-effective-agents) grenzt Agenten von **Workflows** ab, die festen, vorab programmierten Pfaden folgen. Siehe [KI-Agenten erklärt](@guide:agents).

**Tool (Werkzeug)** ist eine Funktion, die ein Modell aufrufen darf, etwa eine Websuche oder das Lesen einer Datei.

**MCP (Model Context Protocol)** ist ein offener Standard, um Assistenten mit Werkzeugen und Datenquellen zu verbinden. Details im Beitrag [Was ist MCP?](@guide:mcp).

**Prompt Injection** ist ein Angriff, bei dem versteckte Anweisungen in Texten oder Webseiten das Verhalten eines Assistenten umlenken sollen. Deshalb sollten Agenten nur kleine Berechtigungen haben. Mehr dazu bei [OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/).

## Kleine Übersicht zum Nachschlagen

| Du willst … | Dann brauchst du … |
| --- | --- |
| bessere Antworten | Prompt, Beispiele, Format |
| Kosten verstehen | Token, Kontextfenster, Caching |
| Fehler vermeiden | Quellen, Prüfung, Grounding |
| eigene Dokumente nutzen | Embedding, Chunk, RAG |
| Aufgaben automatisieren | Agent, Tool, MCP |

## Vertiefung: Begriffe, die oft verwechselt werden

Das größte Missverständnis in Gesprächen über KI ist nicht ein fehlendes Wort, sondern ein falsch zugeordnetes. Diese Paare solltest du auseinanderhalten:

- **Kontextfenster und Gedächtnis:** Das Fenster gilt pro Anfrage. Ein „Gedächtnis“ über Gespräche hinweg ist eine zusätzliche Funktion des jeweiligen Produkts, kein Teil des Modells selbst.
- **Training und Fine-Tuning:** Training baut das Modell auf, Fine-Tuning ist ein zweiter, aufgabenspezifischer Durchgang. Beides passiert vor deiner Nutzung, nicht während du chattest.
- **Halluzination und Bias:** Die erste ist ein erfundener Inhalt, die zweite eine systematische Schlagseite. Beides kann zusammen auftreten, hat aber verschiedene Gegenmittel.
- **Agent und Workflow:** Beim Workflow gibt der Mensch den Pfad vor, beim Agenten steuert das Modell. Marketing nennt oft beides „Agent“.
- **Embedding und Token:** Tokens sind Textstücke, Embeddings sind Zahlenlisten, die Bedeutung abbilden.

**Entscheidungshilfe: Wie bekommt die KI mein Wissen?**

| Situation | Sinnvoll | Warum |
| --- | --- | --- |
| Kurzer Text, einmalige Frage | Direkt in den Prompt | Kein Aufbau nötig |
| Viele Dokumente, wechselnde Inhalte | RAG | Aktuelles Material, Quellenangabe möglich |
| Fester Stil oder festes Verhalten | Fine-Tuning (oder gute Beispiele im Prompt) | Prägt Verhalten, ist für schnell wechselnde Fakten ungeeignet |
| Mehrere Schritte mit Werkzeugen | Agent oder Workflow | Nur wenn der einfachere Weg nicht reicht |

**Prompt zum Nachfragen, wenn dir ein Begriff begegnet.** Kopiere ihn und ersetze den Platzhalter:

```
Erkläre mir den Begriff "[BEGRIFF]" in drei Stufen:
1. Ein Satz für ein Kind.
2. Ein Absatz für jemanden im Beruf ohne IT-Kenntnisse.
3. Ein Absatz mit den technischen Eckpunkten.
Nenne danach zwei Begriffe, mit denen er oft verwechselt wird, und den Unterschied.
Wenn du dir bei einer Angabe unsicher bist, schreibe "unsicher" davor.
```

Auch Erklärungen von Assistenten können falsch sein. Gleiche wichtige Definitionen deshalb mit einer Herstellerseite oder dem Google-Glossar ab, besonders bei neuen Begriffen.

**Typische Stolperfallen:** Manche Begriffe bedeuten bei verschiedenen Anbietern leicht Unterschiedliches, etwa „Agent“, „Gedächtnis“ oder „Projekt“. Zahlen zu Fenstergrößen oder Preisen veralten schnell, daher stehen sie hier bewusst nicht.

**Wann das nicht passt:** Dieses Glossar ist ein Einstieg, kein Nachschlagewerk für Fachleute. Für Forschung oder Verträge brauchst du die Originalquellen und genaue Definitionen.

## So lernst du die Begriffe wirklich

1. Suche dir einen Begriff aus der Gruppe, die dir gerade am nächsten ist.
2. Erkläre ihn dir in einem eigenen Satz, ohne nachzuschlagen.
3. Probiere ihn aus: Stelle zum Beispiel zweimal dieselbe Frage mit unterschiedlichem Prompt.
4. Schreibe den Begriff in eine eigene Liste, mit einem Beispiel aus deinem Alltag.
5. Gehe nach einer Woche zurück und prüfe, ob du ihn noch erklären kannst.

Behalte im Kopf, dass die Branche neue Begriffe schnell erfindet und dass Hersteller dasselbe manchmal unterschiedlich nennen. Wenn dir ein Wort begegnet, das hier fehlt, schau in die Dokumentation des Anbieters. Bei Begriffen rund um Datenschutz und Sicherheit gilt: Lieber zweimal nachlesen, bevor du vertrauliche Daten eingibst. Hilfreiche Hinweise gibt der Beitrag [KI sicher nutzen](@guide:safety).

Möchtest du mit dem Begriff anfangen, der in der Praxis am meisten Verwirrung stiftet? Dann nimm dir die kostenlose [Token-Übersicht](@res:tokens) und rechne selbst nach, wie viel ein Prompt umfasst.

## Das Wichtigste auf einen Blick

- Fachbegriffe werden einfacher, wenn du sie nach deiner Tätigkeit sortierst.
- Token und Kontextfenster erklären viele Kosten- und Längenfragen.
- Halluzinationen sind plausibel klingende Fehler, die du nur durch Prüfen bemerkst.
- RAG bringt eigenes Wissen in die Antwort, Agenten lassen Modelle Werkzeuge nutzen.
- Begriffe und Produktnamen ändern sich: im Zweifel die aktuelle Anbieter-Dokumentation lesen.

## FAQ

### Was ist der Unterschied zwischen KI, maschinellem Lernen und generativer KI?

KI ist der Oberbegriff. Maschinelles Lernen ist ein Teilgebiet, in dem Systeme aus Daten lernen. Generative KI ist eine Anwendung davon, die neue Inhalte wie Text oder Bilder erzeugt.

### Was bedeutet LLM?

LLM steht für „Large Language Model“, auf Deutsch großes Sprachmodell. Es wurde mit sehr vielen Texten trainiert und erzeugt Sprache. Assistenten wie ChatGPT, Claude und Gemini nutzen solche Modelle.

### Was ist ein Token in der KI?

Ein Token ist ein kleines Textstück, in das ein Modell Sprache zerlegt, zum Beispiel ein Wort oder ein Wortteil. Viele Dienste rechnen danach ab. Wie viele Tokens ein Text hat, hängt vom jeweiligen Modell ab.

### Was heißt „halluzinieren“ bei KI?

Das Modell erzeugt Aussagen, die überzeugend klingen, aber nicht stimmen, etwa erfundene Quellen oder Zahlen. Es handelt sich nicht um Absicht, sondern um ein Merkmal der Funktionsweise. Prüfe wichtige Angaben immer.

### Was ist der Unterschied zwischen Agent und Chatbot?

Ein Chatbot beantwortet Fragen im Gespräch. Ein Agent kann darüber hinaus Werkzeuge nutzen und mehrere Schritte selbst steuern. Die Grenzen sind in der Praxis fließend, und Anbieter benutzen die Begriffe unterschiedlich.
