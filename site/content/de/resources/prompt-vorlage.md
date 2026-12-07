---
id: prompts
title: "Prompt-Vorlage und Analyse: Vom schwachen zum starken Prompt"
description: "Zerlege einen schwachen Prompt, baue ihn mit einer Vorlage aus sechs Zeilen und sieben Gewohnheiten neu auf und lerne, schwache KI-Antworten mit einer Tabelle aus Symptomen und Lösungen zu diagnostizieren."
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: Prompts | Prompt-Vorlage | Prompt Engineering | KI-Schreiben | Fehlersuche
value: "Eine echte Vorher-nachher-Analyse eines Prompts zeigt, welche Änderung welches Symptom behebt, dazu eine wiederverwendbare Vorlage aus sechs Zeilen."
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: "Gegenüberstellung eines schwachen Ein-Zeilen-Prompts und eines verbesserten Prompts mit den vier wichtigsten Änderungen."
---

Die meisten schwachen KI-Antworten kommen von einem dünnen Prompt, nicht von einem schwachen Modell. „Write a post about our new app“ besteht aus sieben Wörtern, und das Modell muss Zielgruppe, Länge, Ton und Funktionen erraten. Diese Seite zerlegt genau diesen einen Prompt, baut ihn in vier Schritten neu auf und zeigt, was jeder Schritt behebt.

![Ein Ein-Zeilen-Prompt, in vier Schritten neu aufgebaut|Vorher und nachher. Der Prompt rechts liefert Fakten, Zielgruppe, Format und einen Ausweg für fehlende Informationen.](/img/resources/prompt-template-cheat-sheet.svg)

## Die Analyse

### Vorher

```
Write a post about our new app.
```

Was das Modell erraten muss: wer es liest, was die App kann, wie lang der Beitrag ist, welchen Ton er hat, welche Aussagen erlaubt sind. Ein Modell, das raten muss, erzeugt oft einen langen, allgemeinen Beitrag mit Funktionen, die du nie gebaut hast. Das ist ein Prompt-Problem, und du kannst es beheben, ohne das Tool zu wechseln.

### Nachher

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

Das ist unser eigenes Beispiel, für diese Seite geschrieben. Der Prompt hat etwa 100 Wörter und kostet damit ein paar hundert Tokens mehr als der Einzeiler. Wie du das zählst, steht in unserem [Token-Leitfaden](@res:tokens).

### Was sich geändert hat und warum

| Änderung | Wo sie sichtbar ist | Warum sie hilft |
| --- | --- | --- |
| Fakten geliefert | der Block „Facts“ | Das Modell kann dein Produkt nicht kennen. Ohne Fakten erfindet es welche. |
| Zielgruppe benannt | „small shops, not technical“ | Wortwahl, Länge und Detailgrad richten sich nach den Lesenden. |
| Format und Limit | „90 words, three bullets“ | Du bekommst etwas, das du in Sekunden prüfen kannst. |
| Ein Ausweg bei fehlenden Fakten | „write UNKNOWN“ | Das Modell hat eine sichere Option außer dem Erfinden. |

Die Rollenzeile ist die kleinste Änderung in der Liste. Sie hilft dem Ton ein wenig. Die Fakten und der Ausweg leisten die Hauptarbeit.

## Die Vorlage, Zeile für Zeile

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Rolle:** Was es ist: eine kurze Beschreibung, als wer das Modell auftreten soll. Warum: Sie legt Wortschatz und Niveau fest. So prüfst du es: Lies die ersten zwei Sätze der Antwort; klingen sie wie diese Person?
- **Ziel:** Was es ist: der Zweck des Ergebnisses. Warum: „Ankündigen“ und „Überzeugen“ führen zu verschiedenen Entwürfen. So prüfst du es: Kannst du in einem Satz sagen, wofür die Ausgabe gedacht ist?
- **Kontext:** Was es ist: die Fakten und das Material, die das Modell nicht kennen kann. Warum: Er ersetzt Vermutungen durch deine Daten. So prüfst du es: Markiere jede Aussage in der Antwort und finde sie in deinem Kontext.
- **Aufgabe:** Was es ist: die eine Sache, die zu tun ist. Warum: Gemischte Aufgaben führen zu gemischten Ergebnissen. So prüfst du es: Erledigt die Antwort genau eine Aufgabe?
- **Format:** Was es ist: Struktur, Länge, Ton. Warum: Es macht die Ausgabe prüfbar und wiederverwendbar. So prüfst du es: Zähle Wörter und Aufzählungspunkte.
- **Qualitätsmaßstab:** Was es ist: Regeln, plus die Erlaubnis, „unbekannt“ zu sagen. Warum: Er verringert erfundene Fakten. So prüfst du es: Teste mit einem bewusst entfernten Fakt und prüfe, ob die Antwort UNKNOWN sagt.

## Die sieben Gewohnheiten

1. **Nenne Ziel und Zielgruppe.** Ohne sie schreibt das Modell für niemanden im Besonderen.
2. **Ergänze den Kontext, den das Modell nicht kennen kann.** Namen, Zahlen, Richtlinien, den eingefügten Quelltext.
3. **Beschreibe Ausgabeformat und Länge genau.** „Tabelle mit drei Spalten“, „150 Wörter“.
4. **Nimm ein oder zwei Beispiele auf, wenn der Stil zählt.** Ein Beispielsatz vermittelt den Ton schneller als Adjektive.
5. **Teile die große Aufgabe in Schritte.** Erst Gliederung, dann Entwurf, dann Überarbeitung. Prüfe jeden Schritt, bevor der nächste folgt.
6. **Definiere, wie gut aussieht.** Nimm „sag Bescheid, wenn du unsicher bist“ auf.
7. **Iteriere mit konkretem Feedback.** „Kürze den zweiten Punkt und streiche das Wort ‚revolutionär‘“ schlägt „versuch es nochmal“. Unser [Leitfaden zum Prompt Engineering](@guide:prompt-engineering-guide) geht tiefer.

## Eine schwache Antwort diagnostizieren

| Symptom | Lösung |
| --- | --- |
| Zu allgemein | Zielgruppe und ein konkretes Szenario ergänzen |
| Falsches Format | Struktur und Länge festlegen |
| Zu lang | Wortzahl oder Anzahl der Punkte vorgeben |
| Erfundene Fakten | Quelltext liefern; „unbekannt“ erlauben |
| Ignoriert eine Regel | Ans Ende setzen, kurz und ausdrücklich |
| Uneinheitlich | Ein Beispiel und eine Checkliste ergänzen |

## Häufige Fehler

- Ein langes Dokument einfügen und etwas Vages dazu fragen.
- Fünf Ziele in einen Prompt packen.
- Den Stil nur mit Adjektiven beschreiben („professionell, aber locker“) und kein Beispiel geben.
- Nach Fakten fragen, die das Modell nicht kennen kann, und der Antwort dann trauen.
- Denselben Prompt immer wieder neu senden, statt ihn zu ändern.
- Eine einzelne glückliche Antwort als Beweis nehmen. Lass einen Prompt ein paar Mal laufen, bevor du dich darauf verlässt.

## Tiefer einsteigen

**Die Reihenfolge zählt.** Einen langen Quelltext zuerst und die Frage danach zu setzen, funktioniert oft besser als umgekehrt. Die [Übersicht zum Prompt Engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) von Anthropic ist die Hauptreferenz für Muster wie klare Anweisungen, Beispiele und strukturierte Tags.

**Wiederverwendbare Anweisungen gehören in einen System-Prompt.** Wenn du jedes Mal dieselbe Rolle und dieselben Regeln einfügst, verschiebe sie in einen System-Prompt. Stabile Texte lassen sich außerdem im Cache halten; siehe [Prompt Caching](@guide:caching).

**Teste Prompts wie Code.** Behalte fünf echte Eingaben und die erwartete Ausgabe. Lass sie nach jeder Prompt-Änderung erneut laufen. Eine Änderung, die einen Fall behebt, kann einen anderen kaputt machen, und das siehst du nur mit einem festen Testset.

**Wann dieser Rat nicht gilt:** Kurze Faktenfragen brauchen keine Vorlage. Für ein schnelles „Was bedeutet dieser Fehler?“ genügt ein einfacher Satz. Übermäßig genaue Vorgaben können die Ausgabe auch steif machen, also streiche Zeilen, die nichts bringen.

## Häufige Fragen

### Brauche ich jedes Mal eine Rollenzeile?

Nein. Sie hilft oft dem Ton, aber Fakten, Format und der Ausweg bei fehlenden Informationen sind meistens wichtiger.

### Wie lang sollte ein Prompt sein?

So lang, wie er für Fakten und Vorgaben sein muss, und nicht länger. Das Beispiel oben hat etwa 100 Wörter.

### Warum ergänzt das Modell trotzdem Fakten, die ich nicht genannt habe?

Modelle füllen Lücken standardmäßig. Schreibe „use only the facts above“ und erlaube UNKNOWN. Prüfe dann wichtige Aussagen selbst. Unser [Leitfaden zu KI-Halluzinationen](@guide:hallucination) erklärt, warum das passiert.

### Kann ich dieselbe Vorlage in jedem KI-Tool nutzen?

Ja, sie ist reiner Text. Verschiedene Tools behandeln lange Eingaben und Anweisungen etwas unterschiedlich, also teste mit einem echten Beispiel.

### Ist es sicher, Firmendaten in einen Prompt einzufügen?

Nicht immer. Prüfe, wie dein Tool deine Unterhaltungen verwendet, bevor du etwas Privates einfügst. Unser [Sicherheitsleitfaden](@guide:safety) behandelt die Grundlagen.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## Verwandte Themen

- [Bessere Prompts schreiben](@guide:prompts)
- [Leitfaden zum Prompt Engineering](@guide:prompt-engineering-guide)
- System-Prompts erklärt
- [Token-Mythen und Zählen](@res:tokens)
- [KI-Halluzinationen erklärt](@guide:hallucination)

## Checkliste zum Ausdrucken {#print}

### Vorlage zum Ausfüllen

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Sieben Gewohnheiten

- [ ] Ich habe Ziel und Zielgruppe genannt.
- [ ] Ich habe den Kontext ergänzt, den das Modell nicht kennen kann.
- [ ] Ich habe Ausgabeformat und Länge genau beschrieben.
- [ ] Ich habe ein oder zwei Beispiele aufgenommen, wenn der Stil zählt.
- [ ] Ich habe die große Aufgabe in Schritte geteilt.
- [ ] Ich habe definiert, wie gut aussieht, einschließlich „sag Bescheid, wenn du unsicher bist“.
- [ ] Ich werde mit konkretem Feedback iterieren, nicht nur mit „versuch es nochmal“.

### Eine schwache Antwort diagnostizieren

- [ ] Zu allgemein: Ich habe Zielgruppe und ein konkretes Szenario ergänzt.
- [ ] Falsches Format: Ich habe Struktur und Länge festgelegt.
- [ ] Zu lang: Ich habe eine Wortzahl oder Anzahl von Punkten vorgegeben.
- [ ] Erfundene Fakten: Ich habe Quelltext geliefert und „unbekannt“ erlaubt.
- [ ] Ignoriert eine Regel: Ich habe sie ans Ende gesetzt, kurz und ausdrücklich.
- [ ] Uneinheitlich: Ich habe ein Beispiel und eine Checkliste ergänzt.

### Bevor du sendest

- [ ] Keine Passwörter, privaten Kundendaten oder vertraulichen Dateien.
- [ ] Ich weiß, wie dieses Tool meine Unterhaltungen verwendet.
- [ ] Ich werde wichtige Fakten selbst prüfen.
