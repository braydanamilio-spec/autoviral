---
id: caching
title: Experiment zu Prompt Caching: Kostenrechnung und ein Test zum Selbermachen
description: Lohnt sich Prompt Caching? Durchgerechnete Kosten für einen Prompt mit 8.000 Tokens: 10 Anfragen kosten 19.200 Einheiten statt 82.000, aber Anfragen mit großen Abständen kosten 24 % mehr.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: Prompt Caching | Kosten | Experiment | Break-even | LLM-API | Präfix
value: Eine durchgerechnete Kostenrechnung mit genannten Annahmen und symbolischen Preisen, der Break-even-Punkt, der Fall, in dem Caching verliert, und ein Test mit drei Durchläufen, mit dem du Cache-Treffer selbst überprüfst.
image: /img/resources/prompt-caching-checklist.svg
image_alt: Balkenvergleich der relativen Kosten für 10 Anfragen: 82.000 Einheiten ohne Caching, 19.200 mit Caching innerhalb von fünf Minuten, 102.000, wenn die Anfragen zu weit auseinanderliegen.
---

Caching ist kein geschenktes Geld. Mit den Faktoren, die Anthropic dokumentiert, kosten zehn Anfragen mit einem gemeinsamen Präfix von 8.000 Tokens etwa **19.200 Einheiten statt 82.000**, wenn sie innerhalb der Cache-Lebensdauer eintreffen. Dieselben zehn Anfragen kosten bei mehr als fünf Minuten Abstand **102.000**, also 24 Prozent mehr als ganz ohne Caching. Diese Seite zeigt die Rechnung und dann ein Experiment mit drei Durchläufen, um sie an deinen eigenen Prompts zu bestätigen.

![Relative Kosten von zehn Anfragen mit und ohne Caching|82.000 ohne Caching, 19.200 mit Caching im Zeitfenster, 102.000 bei zu großen Abständen zwischen den Anfragen](/img/resources/prompt-caching-checklist.svg)

## Die Frage und die Hypothese

**Frage:** Bei einem Prompt mit langem, stabilem Präfix: Bei welchem Anfragemuster senkt Caching die Rechnung, und wann erhöht es sie?

**Hypothese:** Caching gewinnt, wenn mindestens zwei Anfragen dasselbe Präfix wiederverwenden, bevor der Cache abläuft, und verliert, wenn jede Anfrage den Schreibaufschlag zahlt und nie einen Treffer erzielt.

Wir haben keine API aufgerufen, um das zu testen. Die Zahlen unten sind Rechnungen aus dokumentierten Faktoren. Der dritte Abschnitt gibt dir die Durchläufe, um es selbst zu messen.

## Annahmen (alle genannt, alle änderbar)

Aus der [Dokumentation zu Prompt Caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) von Anthropic, wie wir sie am 2026-12-02 gelesen haben:

- Das Schreiben des standardmäßigen 5-Minuten-Caches kostet das **1,25-Fache** des Basispreises für Eingabe. Die 1-Stunden-Option kostet das **2-Fache**.
- Das Lesen aus dem Cache kostet bei den meisten Modellen das **0,1-Fache** des Basispreises für Eingabe. Manche Modelle nennen einen niedrigeren Lesefaktor (0,05 oder 0,025), prüfe also deines.
- Die Standardlebensdauer beträgt 5 Minuten und wird ohne Zusatzkosten jedes Mal erneuert, wenn der zwischengespeicherte Inhalt genutzt wird.
- Prompts unter einer Mindestlänge werden nicht zwischengespeichert, und es wird kein Fehler gemeldet. Das Minimum hängt vom Modell ab (die Seite nennt 512, 1.024, 2.048 und 4.096 Tokens für verschiedene Modelle).

Unser Szenario (anschaulich, kein Benchmark):

- Stabiles Präfix: T = 8.000 Tokens (Anweisungen, Referenztext, Beispiele).
- Neuer Teil pro Anfrage: 200 Tokens (die Frage des Nutzers).
- Ausgabe-Tokens werden ignoriert, da Caching sie nicht verändert.
- Wir messen die Kosten in **Token-Einheiten** zum Basispreis für Eingabe. Multipliziere mit deinem Preis pro Token, um Geld zu erhalten. Die Preise bleiben bewusst symbolisch: Nimm sie von der aktuellen Preisseite deines Anbieters.

## Experiment 1: ohne Caching vs. Caching innerhalb des Zeitfensters

Zehn Anfragen, alle innerhalb von 5 Minuten.

| Fall | Rechnung | Token-Einheiten |
| --- | --- | --- |
| Ohne Caching | 10 x (8.000 + 200) | 82.000 |
| Caching, Lesen 0,1 | Schreiben 8.000 x 1,25 + 200, dann 9 x (8.000 x 0,1 + 200) | 10.200 + 9.000 = 19.200 |
| Caching, Lesen 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Ersparnis: 19.200 / 82.000 = 23,4 % der ursprünglichen Kosten, also **76,6 % weniger**. Bei einem Lesefaktor von 0,05 sind es 81 % weniger.

**Break-even:** Die Präfixkosten mit Caching nach N Anfragen betragen `T x (1.25 + 0.1 x (N - 1))`, ohne Caching `T x N`. Löse `1.25 + 0.1 (N - 1) < N`: N > 1,22. Also **lohnt sich schon die zweite Anfrage**, wenn sie trifft.

## Experiment 2: wo Caching verliert

Wenn Anfragen mehr als 5 Minuten auseinanderliegen, findet jede einen abgelaufenen Cache vor und zahlt das Schreiben erneut.

| Fall | Rechnung | Token-Einheiten |
| --- | --- | --- |
| Ohne Caching | 10 x 8.200 | 82.000 |
| Caching, jede Anfrage verfehlt | 10 x (8.000 x 1,25 + 200) | 102.000 |
| 1-Stunden-Cache, Abstände unter 1 Stunde | 8.000 x 2 + 200, dann 9 x (800 + 200) | 16.200 + 9.000 = 25.200 |

Verteilte Anfragen mit dem Standard-Cache: **24,4 % mehr** als ohne Caching. Die 1-Stunden-Option hat ein teureres Schreiben, gewinnt aber, wenn die Abstände zwischen 5 und 60 Minuten liegen. Ermittle deine echten Abstände aus den Logs, bevor du wählst.

**Tagessumme:** Fünf Schübe mit je zehn Anfragen pro Tag: ohne Caching 5 x 82.000 = 410.000 Einheiten; mit Caching 5 x 19.200 = 96.000 Einheiten. Das ist dieselbe Ersparnis von 76,6 %, skaliert mit deinem Preis.

## Experiment 3: selbst ausführen in drei Aufrufen

Diese Skizze nutzt die Messages API von Anthropic. Wir haben genau diesen Code hier nicht ausgeführt; prüfe die Feldnamen an der Dokumentation. Nimm ein Präfix, das länger ist als das Minimum deines Modells.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

Die drei Zahlen sind die Cache-Schreibvorgänge, die Cache-Lesevorgänge und die normalen Eingabe-Tokens. Laut Dokumentation ist die gesamte Eingabe die Summe der drei. Wenn Schreiben und Lesen beide 0 sind, wurde der Prompt nicht zwischengespeichert.

Erwartete Form der Ergebnistabelle (fülle sie mit deinen eigenen Zahlen):

| Durchlauf | Schreiben | Lesen | Normale Eingabe |
| --- | --- | --- | --- |
| 1: erster Aufruf | etwa T | 0 | etwa 200 |
| 2: zweiter Aufruf, gleiches Präfix | 0 | etwa T | etwa 200 |
| 3: zweiter Aufruf, ein Zeitstempel oben eingefügt | etwa T | 0 | etwa 200 |

Durchlauf 3 zeigt den klassischen Fehler: Jede Änderung im Präfix berechnet alles nach der ersten Abweichung neu.

## Strukturregeln und warum jede funktioniert

Caching verwendet das **Präfix** eines Prompts wieder, deshalb zählt die Reihenfolge.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Stabiler Inhalt zuerst.** Warum: Der Cache gleicht vom Anfang her ab. So prüfst du es: Deine Lesezahl entspricht der Größe des stabilen Teils.
- **Wechselnder Inhalt zuletzt.** Warum: Die Frage des Nutzers ist jedes Mal anders, also muss sie hinter dem zwischengespeicherten Teil stehen.
- **Keine Zeitstempel, Nutzernamen oder zufälligen IDs weit oben.** Warum: Ein früh geändertes Zeichen bricht den Abgleich. So prüfst du es: Vergleiche die ersten 500 Zeichen zweier Anfragen mit einem Diff.
- **Werkzeuge, Beispiele und Dokumente immer in derselben Reihenfolge.** Warum: Umsortieren ist eine Änderung.
- **Keine kleinen Umformulierungen am stabilen Teil.** Warum: Jede Änderung erzwingt ein neues Schreiben zum Aufschlagspreis.

## Häufige Fehler

- Caching für Prompts einschalten, die einmalig sind.
- Nur die Gesamtzahl der Eingabe lesen, nicht Schreiben und Lesen getrennt.
- Einen Treffer annehmen, obwohl der Prompt unter der Mindestlänge liegt.
- Das aktuelle Datum in den System-Prompt schreiben.
- Anbieter nach dem Rabatt in der Überschrift vergleichen, ohne Schreibkosten und Lebensdauern zu prüfen.

## Vertiefung

**Andere Anbieter:** Der [Leitfaden zu Prompt Caching](https://developers.openai.com/api/docs/guides/prompt-caching) von OpenAI beschreibt Caching als standardmäßig aktiv für unterstützte Modelle, wobei zwischengespeicherte Eingabe mit einem modellabhängigen Rabatt berechnet wird. Die [Gemini-Caching-Dokumentation](https://aistudio.google.com/docs/caching) von Google beschreibt implizites Caching und explizites Caching, das du selbst verwaltest. Die Break-even-Logik ist dieselbe; die Zahlen unterscheiden sich.

**Latenz:** Caching kann bei langen Präfixen auch die Zeit bis zum ersten Token verkürzen. Miss es, statt es anzunehmen.

**Parallele Schübe:** Wenn du viele identische Anfragen im selben Moment abschickst, schreibt die erste womöglich noch den Cache, wenn die anderen starten. Das haben wir nicht getestet; miss es mit dem Drei-Aufruf-Test, bevor du dich darauf verlässt.

**Wo unser Rat nicht gilt:** Kurze Prompts, einmalige Aufgaben und Prompts, die sich oben ändern, gewinnen nichts. Und Caching verändert Abrechnung und Geschwindigkeit, nicht die Antworten.

## Häufige Fragen

### Verändert Caching die Antworten des Modells?

Nein. Es verändert, wie wiederholte Eingabe verarbeitet und abgerechnet wird.

### Woran erkenne ich, dass es funktioniert hat?

Lies die Nutzungsfelder: ein Cache-Lesewert über null bei der zweiten und den folgenden Anfragen. Wenn die Lesewerte bei null bleiben, vergleiche zwei aufeinanderfolgende Prompts mit einem Diff und sieh dir die erste Abweichung an.

### Was, wenn meine Anfragen Minuten auseinanderliegen?

Vergleiche den standardmäßigen 5-Minuten-Cache mit der 1-Stunden-Option anhand deiner echten Abstände, wie in Experiment 2.

### Ist das Präfix zu kurz?

Modelle haben eine Mindestlänge zum Zwischenspeichern. Darunter wird nichts zwischengespeichert, und es erscheint kein Fehler.

### Kann ich dieselben Zahlen für andere Anbieter verwenden?

Nein. Faktoren, Mindestlängen und Lebensdauern unterscheiden sich. Rechne die Tabelle mit deren aktueller Preisliste neu.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Preise, Mindestlängen und Lebensdauern ändern sich, prüfe sie also erneut, bevor du dich auf eine Zahl hier verlässt.

## Verwandte Inhalte

- [Prompt Caching erklärt](@guide:caching)
- [Was sind Tokens](@guide:tokens)
- [Kontextfenster erklärt](@guide:context)
- [System-Prompts erklärt](@guide:system-prompts)
- [Warum die KI etwas vergessen hat: Kontext-Fehlersuche](@res:context)

## Druckbare Checkliste {#print}

### Passt Caching zu diesem Prompt?

- [ ] Derselbe lange Text (Anweisungen, Dokumente, Beispiele) wird oft gesendet.
- [ ] Anfragen kommen häufig genug, um den Cache vor dem Ablauf wiederzuverwenden.
- [ ] Der Prompt ist länger als die Mindestlänge des Anbieters für Caching.

Wenn alle drei zutreffen, hilft Caching wahrscheinlich.

### Struktur

- [ ] Stabiler Inhalt steht zuerst: Anweisungen, Referenzmaterial, Beispiele.
- [ ] Wechselnder Inhalt steht zuletzt: die aktuelle Frage des Nutzers.
- [ ] Keine Zeitstempel, Nutzernamen oder zufälligen IDs weit oben.
- [ ] Werkzeuge, Beispiele und Dokumente stehen immer in derselben Reihenfolge.
- [ ] Ich vermeide kleine Umformulierungen am stabilen Teil.

### Prüfen

- [ ] Ich habe den Nutzungsbericht gelesen: Cache-Schreibvorgänge, Cache-Lesevorgänge und normale Eingabe-Tokens.
- [ ] Die Cache-Lesewerte liegen bei der zweiten und den folgenden Anfragen über null.
- [ ] Wenn die Lesewerte null sind, vergleiche ich zwei aufeinanderfolgende Prompts mit einem Diff, um die erste Abweichung zu finden.

### Erinnerungen

- [ ] Ich habe die aktuelle Dokumentation meines Anbieters zu Preisen, Mindestlängen und Lebensdauern geprüft.
- [ ] Ich weiß, dass Caching die Antworten nicht verändert, sondern nur, wie wiederholte Eingabe verarbeitet und abgerechnet wird.
