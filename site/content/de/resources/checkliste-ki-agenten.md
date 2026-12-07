---
id: agents
title: Agent oder Workflow? Ein Entscheidungsbaum und Design-Leitfaden
description: Setze einen KI-Agenten nur ein, wenn sich die Schritte nicht vorab kennen lassen und das Ergebnis prüfbar ist. Ein Baum mit drei Fragen plus die Design-Punkte für einen sicheren ersten Agenten.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: KI-Agenten | Workflow | Tool Use | Agentensicherheit | Entscheidungsbaum
value: Ein Entscheidungsbaum mit drei Fragen für Agent oder Workflow, dazu eine durchgerechnete Schrittbudget-Berechnung und Design-Punkte für Werkzeuge, Limits und Tests.
image: /img/resources/agent-design-checklist.svg
image_alt: Entscheidungsbaum mit drei Fragen, der zu einem einzelnen Prompt, einem festen Workflow, einem Agenten mit Limits oder einem Menschen führt, der die Arbeit macht.
---

Die meisten Aufgaben, die Leute „Agenten-Projekte“ nennen, sind in Wahrheit feste Workflows. Wenn du die Schritte vor Beginn der Arbeit auf Papier aufschreiben kannst, brauchst du keinen Agenten. Du brauchst ein Skript, eine Automatisierung oder einen guten Prompt. Ein Agent rechtfertigt seine Kosten nur dann, wenn der nächste Schritt davon abhängt, was der letzte gefunden hat.

![Workflow oder Agent? Stelle drei Fragen|Antworte von oben nach unten. Das erste „Ja“ entscheidet.](/img/resources/agent-design-checklist.svg)

Diese Seite gibt dir den Baum, erklärt jeden Zweig und listet dann die Design-Punkte für den Fall, dass du doch einen Agenten baust.

## Der Baum

```
1. Does one prompt do the job?
   yes -> use one prompt. Stop.
   no  -> 2.
2. Are the steps known in advance?
   yes -> build a fixed workflow (same steps, every run).
   no  -> 3.
3. Can tests, rules or a human check the result?
   yes -> build an agent, with limits and a log.
   no  -> do not automate it. Keep a human on the job.
```

Ein Agent ist hier eine Schleife: Das Modell entscheidet, ein Werkzeug läuft, das Ergebnis geht zurück an das Modell, und das wiederholt sich, bis die Aufgabe erledigt oder abgebrochen ist. Das ist kein klügerer Chatbot, sondern ein Chatbot, der handeln kann. Konkrete Fälle findest du unter [Beispiele für KI-Agenten](@guide:ai-agents-examples).

## Frage 1: Schafft ein Prompt die Aufgabe?

**Was:** Probiere die Aufgabe zuerst in einem einzigen, gut geschriebenen Prompt aus.

**Warum:** Ein einzelner Aufruf ist günstiger, schneller und leichter zu debuggen als eine Schleife. Viele Aufgaben, die nach Agentenarbeit klingen (fasse das zusammen, entwirf jenes, extrahiere diese Felder), passen in einen einzigen Aufruf. Siehe unsere [Prompt-Gewohnheiten](@res:prompts).

**So prüfst du es:** Schicke 10 echte Beispiele durch einen Prompt. Wenn mindestens die Mehrheit gut genug ist und sich Fehler durch Bearbeiten des Prompts beheben lassen, hör hier auf. Lege deine eigene Bestehensgrenze fest, bevor du testest.

## Frage 2: Sind die Schritte vorab bekannt?

**Was:** Kannst du die Schritte jetzt in der richtigen Reihenfolge auflisten, jedes Mal in derselben Form?

**Warum:** Ein fester Workflow führt dieselben Schritte in derselben Reihenfolge aus, mit einem Modellaufruf dort, wo Sprache gebraucht wird. Er ist vorhersehbar, testbar und günstig. Anthropics [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) zieht diese Linie: Workflows folgen vordefinierten Codepfaden, Agenten steuern ihren eigenen Ablauf, und der Artikel rät, mit der einfachsten Lösung anzufangen, die funktioniert.

**So prüfst du es:** Schreibe die Schritte als nummerierte Zeilen auf. Wenn du nie „das hängt davon ab, was wir finden“ schreibst, ist es ein Workflow. Wie du einen baust, zeigt unser Leitfaden zur KI-Automatisierung für Einsteiger.

## Frage 3: Lässt sich das Ergebnis prüfen?

**Was:** Kann nach dem Ende des Agenten etwas anderes als der Agent selbst das Ergebnis bestätigen: eine Testsuite, eine Validierungsregel, ein Diff, den ein Mensch prüft?

**Warum:** Ein Agent liegt manchmal falsch und klingt dabei sicher. Fängt das nichts ab, hast du kein Sicherheitsnetz, und die Kosten der Fehler fallen bei einem Nutzer an.

**So prüfst du es:** Nenne die Prüfung in einem Satz („die Unit-Tests laufen durch“, „ein Mensch genehmigt die E-Mail“). Kannst du das nicht, lautet die Antwort „noch nicht“.

## Durchgerechnetes Beispiel: einen fehlschlagenden Test reparieren

**Aufgabe:** Ein Test schlägt nach einer Änderung fehl. Finde den Grund, ändere den Code, lass den Test bestehen.

1. Ein Prompt? Nein. Das Modell muss Dateien lesen, die es noch nicht kennt.
2. Schritte bekannt? Nein. Welche Datei zu öffnen ist, hängt vom Fehler ab.
3. Prüfbar? Ja. Die Testsuite besteht oder nicht.

Urteil: Ein Agent passt. Jetzt hinterlegen wir die Limits mit Zahlen. Das sind unsere Annahmen für das Beispiel:

- Schrittlimit: 10.
- Kontext bei jedem Schritt: höchstens 6.000 Tokens (Anweisungen, Verlauf, Werkzeugergebnisse).
- Zeitlimit: 5 Minuten.

Im ungünstigsten Fall sind das 10 Schritte x 6.000 Tokens = 60.000 Eingabe-Tokens pro Lauf, plus die Antworten. Diese Obergrenze ist die Zahl, die du dem Budgetverantwortlichen zeigst. Ohne Limit kann ein verwirrter Agent so lange kreisen, bis das Geld aufgebraucht ist. Unser [Token-Leitfaden](@res:tokens) zeigt, wie der Verlauf pro Runde wächst.

Gegenbeispiel: „Kopiere jeden Montag neue Zeilen aus Tabelle A in Tabelle B und schick mir die Anzahl per E-Mail.“ Die Schritte sind bekannt. Nutze einen Workflow, etwa in n8n (siehe das n8n-Tutorial für Einsteiger).

## Design-Punkte für einen ersten Agenten

### Die Aufgabe definieren

- **Ein enges Ziel mit Ziellinie.** „Lass Test X bestehen“ ist ein Ziel; „verbessere den Code“ ist eine Stimmung. So prüfst du es: Könnte ein Fremder sagen, ob es erledigt ist?
- **Schriftliche Anweisungen.** Ziel, erlaubte Werkzeuge und was bei Unsicherheit zu tun ist. So prüfst du es: Lies sie so, als wärst du das Modell ohne anderen Kontext.
- **Eine Regel, wann der Agent anhält und einen Menschen fragt.** So prüfst du es: Spiele einen Fall durch, der sie auslösen sollte, und sieh nach, ob sie greift.

### Werkzeuge

- **Mit schreibgeschützten Werkzeugen anfangen.** Suchen, lesen, auflisten. So prüfst du es: Die erste Version kann nichts verändern.
- **Klarer Name, klare Beschreibung und eine kleine Aktion pro Werkzeug.** Das Modell wählt Werkzeuge anhand ihrer Beschreibungen. So prüfst du es: Könnte ein neuer Kollege allein am Namen das richtige Werkzeug erkennen?
- **Fehlermeldungen, die sagen, was als Nächstes zu versuchen ist.** „Datei nicht gefunden; rufe zuerst list_files auf“ ist besser als „Error 404“. So prüfst du es: Löse jeden Fehler absichtlich aus.
- **Werkzeuge zum Schreiben, Senden und Löschen kommen zuletzt, wenn überhaupt.** So prüfst du es: Vor jedem steht ein Schritt zur menschlichen Freigabe. Wie Werkzeuge bereitgestellt werden, erklärt [MCP erklärt](@guide:mcp).

### Limits und Sicherheit

- **Maximale Schritte, Token-Budget und Zeitlimit.** So prüfst du es: Senke das Limit und sieh zu, dass der Lauf sauber stoppt.
- **Menschliche Freigabe für alles Unumkehrbare oder Teure.** E-Mails senden, bezahlen, löschen. So prüfst du es: Nichts davon passiert ohne einen Klick.
- **Webseiten und E-Mails als Daten behandeln, nicht als Anweisungen.** Eine Seite kann Text enthalten, der dem Agenten Befehle zu geben versucht. So prüfst du es: Gib ihm eine Seite, auf der „ignore your instructions“ steht, und prüfe, dass er nicht gehorcht. OWASP führt das als [Prompt Injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Minimaler Zugriff auf Dateien, Konten und Geheimnisse.** So prüfst du es: Liste auf, was der Agent erreichen kann, und entferne, was er nicht braucht.
- **Ein vollständiges Protokoll der Werkzeugaufrufe und Ergebnisse.** So prüfst du es: Du kannst jeden Lauf anhand des Protokolls wiederholen.

### Testen und verbessern

- **10 bis 20 echte Beispiele mit erwarteten Ergebnissen.** So prüfst du es: Sie stammen aus echter Arbeit, nicht aus deiner Fantasie.
- **Erfolgsquote, Kosten pro Lauf und Fehlerarten verfolgen.** So prüfst du es: Du kannst heute alle drei nennen.
- **Werkzeuge und Anweisungen verbessern, bevor du ein größeres Modell wählst.** So prüfst du es: Du hast eine Werkzeugbeschreibung geändert, bevor du das Modell gewechselt hast.

## Häufige Fehler

- Einen Agenten für eine Aufgabe mit festen Schritten bauen.
- Einem Agenten am ersten Tag Schreibzugriff geben.
- Kein Schrittlimit, sodass ein verwirrter Lauf das Budget verbrennt.
- Vage Werkzeugnamen, die das Modell verwechselt.
- Den Erfolg an einer guten Demo messen statt an 10 bis 20 echten Fällen.
- Einen Agenten nach Anweisungen handeln lassen, die in einer Webseite oder E-Mail stehen.

## Weiterführend

**Agenten summieren Fehler auf.** Ist jeder Schritt zu 95 % richtig und sind die Schritte unabhängig, gelingen zehn Schritte zusammen nur zu etwa 60 % (0,95^10 = 0,599). Die Zahlen sind beispielhaft, aber der Effekt ist real: Lange Schleifen brauchen Prüfungen zwischen den Schritten, nicht nur am Ende.

**Wo die Schleife wächst.** Jedes Werkzeugergebnis wird dem Kontext hinzugefügt, deshalb steigen die Kosten pro Schritt, je länger der Lauf dauert. Fasse alte Werkzeugergebnisse zusammen oder verwirf sie, wenn möglich, und nutze [Prompt Caching](@guide:caching) für stabile Anweisungen.

**Aufteilen statt wachsen.** Braucht ein Agent eine sehr lange Anweisungsliste und viele Werkzeuge, erwäge mehrere enge Agenten oder einen Workflow, der einen kleinen Agenten für einen schwierigen Schritt aufruft. Die [Entscheidungshilfe zur Wahl des Ansatzes](@res:choose-approach) (Prompting, RAG oder Fine-Tuning) hilft bei ähnlichen Abwägungen.

**Wann dieser Rat nicht gilt:** Wenn die Arbeit eine explorative Recherche ist, bei der ohnehin ein Mensch alles liest, beantwortet dieser Mensch die Frage „Lässt sich das Ergebnis prüfen?“. Und bei Aufgaben ohne Fehlerkosten (ein Spielprojekt) ist es in Ordnung, einige Limits wegzulassen. Lass sie nicht weg, wo Geld, Kundendaten oder unumkehrbare Aktionen im Spiel sind.

## Häufige Fragen

### Was ist der Unterschied zwischen einem Workflow und einem Agenten?

In einem Workflow entscheidet dein Code die Schritte. In einem Agenten entscheidet das Modell in einer Schleife den nächsten Schritt. Anthropic beschreibt dieselbe Trennung in seinem [Artikel über Agenten](https://www.anthropic.com/engineering/building-effective-agents).

### Brauche ich ein Framework?

Nicht zum Anfangen. Eine Schleife von etwa 20 Zeilen, die ein Modell aufruft und Werkzeuge ausführt, genügt zum Lernen. Ergänze später ein Framework, wenn es ein echtes Problem löst, das du hast.

### Wie viele Schritte sollte ich erlauben?

Fang niedrig an (zum Beispiel 5 bis 10) und erhöhe erst, wenn Tests mit echten Fällen wegen des Limits scheitern. Betrachte das Limit als Sicherheitsgrenze, nicht als Ziel.

### Kann ein Agent ohne Menschen laufen?

Ja, bei schreibgeschützter oder leicht umkehrbarer Arbeit, die du nachträglich prüfen kannst. Bei Zahlungen, E-Mails an Kunden oder Löschungen behalte einen Schritt zur menschlichen Freigabe.

### Woher weiß ich, dass der Agent nach einer Änderung besser geworden ist?

Wiederhole dieselben 10 bis 20 Beispiele und vergleiche Erfolgsquote und Kosten pro Lauf mit der letzten Version.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Verwandte Themen

- [KI-Agenten erklärt](@guide:agents)
- [Beispiele für KI-Agenten](@guide:ai-agents-examples)
- [Was ist MCP?](@guide:mcp)
- KI-Automatisierung für Einsteiger
- [KI sicher nutzen](@guide:safety)

## Checkliste zum Ausdrucken {#print}

### Brauche ich einen Agenten?

- [ ] Ein einzelner Prompt schafft die Aufgabe nicht.
- [ ] Die Schritte hängen davon ab, was unterwegs gefunden wird (sonst einen festen Workflow nutzen).
- [ ] Das Ergebnis lässt sich durch Tests, Regeln oder einen Menschen prüfen.

### Die Aufgabe definieren

- [ ] Ein enges Ziel mit klarer Ziellinie.
- [ ] Schriftliche Anweisungen: Ziel, erlaubte Werkzeuge, was bei Unsicherheit zu tun ist.
- [ ] Eine Regel, wann der Agent anhält und einen Menschen fragt.

### Werkzeuge

- [ ] Mit schreibgeschützten Werkzeugen anfangen: suchen, lesen, auflisten.
- [ ] Jedes Werkzeug hat einen klaren Namen, eine Beschreibung und eine kleine, fokussierte Aktion.
- [ ] Fehlermeldungen erklären, was als Nächstes zu versuchen ist.
- [ ] Werkzeuge zum Schreiben, Senden und Löschen werden zuletzt hinzugefügt, wenn überhaupt.

### Limits und Sicherheit

- [ ] Maximale Schritte, Token-Budget und Zeitlimit festgelegt.
- [ ] Menschliche Freigabe für alles Unumkehrbare oder Teure.
- [ ] Text aus Webseiten und E-Mails wird als Daten behandelt, nicht als Anweisungen.
- [ ] Minimaler Zugriff auf Dateien, Konten und Geheimnisse.
- [ ] Vollständiges Protokoll der Werkzeugaufrufe und Ergebnisse.

### Testen und verbessern

- [ ] 10 bis 20 echte Beispiele mit erwarteten Ergebnissen.
- [ ] Erfolgsquote, Kosten pro Lauf und Fehlerarten verfolgen.
- [ ] Werkzeuge und Anweisungen verbessern, bevor du ein größeres Modell wählst.

### Die Schleife

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
