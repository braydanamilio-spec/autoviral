---
id: context
title: "Warum die KI deine Anweisungen vergessen hat: Fehlersuche beim Kontextfenster"
description: "Warum ein langer Chat schlechter wird: fünf Symptome mit Ursachen und Lösungen, dazu ein Übergabe-Prompt mit 200 Wörtern und die Token-Rechnung für einen typischen Chat mit 20 Runden."
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: Kontextfenster | langer Chat | Vergessen | Übergabe-Zusammenfassung | Tokens | lange Dokumente
value: "Eine Tabelle von Symptom zu Lösung für lange Chats und große Einfügungen, ein kopierfertiger Übergabe-Prompt und eine Token-Rechnung, die zeigt, warum das meiste „Vergessen“ kein volles Fenster ist."
image: /img/resources/context-window-checklist.svg
image_alt: "Tabelle, die fünf Symptome eines langen KI-Chats, etwa eine ignorierte Regel oder eine abgebrochene Antwort, ihrer wahrscheinlichen Ursache und der Lösung zuordnet."
---

Dein Chat lief zehn Minuten lang großartig. Dann hat die KI aufgehört, dein Format einzuhalten, sich wiederholt oder die letzte Seite deines Dokuments ignoriert. Die übliche Vermutung lautet: „Das Fenster ist voll.“ Oft stimmt das nicht. Ein Chat mit 20 Runden und einem eingefügten Dokument von 6.000 Wörtern hat etwa 17.000 Tokens (die Rechnung zeigen wir unten) und liegt weit unter den Limits der meisten aktuellen Modelle. Die Ursache ist meist Unordnung, Position oder Abdriften, und jede braucht eine andere Lösung.

![Symptome eines langen Chats, ihre Ursachen und Lösungen|Fünf Symptome mit Ursache und Lösung](/img/resources/context-window-checklist.svg)

Nutze diese Seite wie ein Reparaturhandbuch: Finde das Symptom, prüfe die Ursache, wende die Lösung an und kontrolliere dann das Ergebnis. Für den Hintergrund lies [das Kontextfenster erklärt](@guide:context).

## Zuerst: Was im Fenster steckt

Das Kontextfenster ist alles, was das Modell für eine Antwort liest. Jeder der folgenden Teile zählt, und auch die Antwort, auf die du wartest, braucht Platz.

| Teil | Zählt mit? |
| --- | --- |
| Systemanweisungen | Ja |
| Alle früheren Nachrichten | Ja |
| Eingefügte oder angehängte Dateien | Ja |
| Ergebnisse von Werkzeugen und Suchen | Ja |
| Die Antwort, die gerade geschrieben wird | Ja |

Die Fenstergrößen unterscheiden sich je nach Modell und Tarif und ändern sich oft. Die [Dokumentation zum Kontextfenster](https://platform.claude.com/docs/en/build-with-claude/context-windows) von Anthropic nennt unterschiedliche Limits für unterschiedliche Modelle, also prüfe das genaue Modell, das du nutzt. Manche Apps kürzen oder fassen alte Nachrichten außerdem zusammen, ohne es dir zu sagen; wenn sich das Verhalten plötzlich ändert, verdächtige auch das.

## Symptom 1: „Es hat den letzten Teil meines Dokuments ignoriert“

**Wahrscheinliche Ursache:** Du hast weit mehr eingefügt, als die Aufgabe brauchte, sodass der nützliche Teil mitten in einer langen Eingabe steht. Liu et al. ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) fanden, dass Modelle Informationen aus der Mitte einer langen Eingabe weniger zuverlässig nutzen als vom Anfang oder Ende.

**Lösung:**

- Frage dich: Brauche ich das ganze Dokument oder einen Abschnitt? Füge den Abschnitt ein.
- Entferne Füllmaterial: Kopfzeilen, Signaturen, wiederholten Text.
- Nenne Ziel und Ausgabeformat in ein bis zwei Sätzen.
- Setze die Frage direkt neben das Material oder wiederhole sie danach. Der [Prompting-Leitfaden](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) von Anthropic empfiehlt bei langen Eingaben, lange Dokumente zuerst und die Anfrage ans Ende zu setzen, und sagt, dass das in den eigenen Tests die Qualität verbessern kann. Sieh es als Hinweis, den du an deiner Aufgabe prüfst.

**So prüfst du es:** Stelle eine Frage, deren Antwort nur im mittleren Abschnitt steht. Wenn es sie trotzdem verfehlt, teile das Dokument und frage pro Abschnitt einmal.

## Symptom 2: „Es befolgt meine frühe Anweisung nicht mehr“

**Wahrscheinliche Ursache:** Anweisungen aus Runde 1 konkurrieren mit allem, was seither gesagt wurde. Eine Regel, die einmal weit zurück gegeben wurde, geht leicht verloren.

**Lösung:** Wiederhole die Regel in einer kurzen Zeile am Anfang deiner nächsten Nachricht. Regeln, die immer gelten sollen, gehören statt in den Chat in einen System-Prompt oder eine Projektanweisung. Siehe System-Prompts erklärt.

**So prüfst du es:** Bitte nach der Wiederholung um eine Testausgabe und prüfe sie. Wenn die Regel für ein paar Runden wieder funktioniert, war Abdriften die Ursache.

## Symptom 3: „Der Chat wurde länger und die Qualität schlechter“

**Wahrscheinliche Ursache:** Themenabdrift. Der Chat enthält drei Themen, und alte Details ziehen die Antworten zur Seite.

**Lösung:**

- Ist das Thema noch dasselbe? Wenn nicht, starte einen neuen Chat.
- Mehr als etwa 20 Runden? Bitte um eine Zusammenfassung und mache in einem frischen Chat weiter. Die 20 ist unsere Faustregel, kein dokumentiertes Limit.
- Nutze den Übergabe-Prompt unten.

**So prüfst du es:** Stelle im neuen Chat eine Frage, die die alten Entscheidungen braucht. Wenn die Zusammenfassung gut ist, passt die Antwort.

### Die Übergabe-Zusammenfassung mit 200 Wörtern

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Füge das Ergebnis als erste Nachricht eines neuen Chats ein. Lies es vorher durch: Eine falsche Zusammenfassung trägt einen falschen Fakt in den neuen Chat.

## Symptom 4: „Die Antwort brach mittendrin ab“

**Wahrscheinliche Ursache:** Eingabe und Ausgabe teilen sich das Fenster. Eine riesige Einfügung lässt wenig Platz für eine lange Antwort.

**Lösung:** Lass Platz für eine lange Antwort: Kürze die Eingabe oder bitte um die Ausgabe in Teilen („schreibe zuerst die Abschnitte 1 bis 3“). **So prüfst du es:** Die Antwort endet jetzt normal, nicht mitten im Satz.

## Symptom 5: „Es wiederholt sich oder widerspricht sich“

**Wahrscheinliche Ursache:** Frühere Nachrichten enthalten beide Fassungen einer Entscheidung (Entwurf eins und Entwurf zwei), und das Modell hat keinen Grund, die neueste zu bevorzugen.

**Lösung:** Sage, welche endgültig ist: „Ignoriere Entwurf 1. Fassung 3 ist aktuell.“ Oder starte einen neuen Chat nur mit dem endgültigen Text.

## Durchgerechnetes Beispiel: Wie groß ist ein Chat mit 20 Runden?

Annahmen (unsere, zur Veranschaulichung): Deine Nachrichten haben im Schnitt 80 Wörter, Antworten im Schnitt 250 Wörter, du hast ein Dokument mit 6.000 Wörtern eingefügt, und 100 Tokens entsprechen etwa 75 englischen Wörtern (der [Hilfeartikel](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) von OpenAI). Echte Tokenizer weichen ab, also nimm es als Schätzung.

- Wörter pro Runde: 80 + 250 = 330, also sind 20 Runden 6.600 Wörter.
- Dokument dazu: 6.600 + 6.000 = 12.600 Wörter.
- Tokens: 12.600 / 0,75 = **16.800 Tokens**.

Wenn das Fenster deines Modells 200.000 Tokens hat, sind das 8,4 %. Nichts ist aus dem Fenster gefallen. „Es hat vergessen“ geht hier also um Aufmerksamkeit und Unordnung, nicht um Kapazität. Würdest du das Dokument auf den einen relevanten Abschnitt mit 1.500 Wörtern kürzen, sänke die Summe auf 8.100 Wörter, etwa 10.800 Tokens.

## Häufige Fehler

- Mit „das Fenster ist voll“ antworten, bevor du gemessen hast.
- Einen Chat weiterführen, der mehrere Aufgaben mischt.
- Einen ganzen Bericht einfügen, um eine Frage zu einer Tabelle zu stellen.
- Einer Übergabe-Zusammenfassung vertrauen, ohne sie zu lesen.
- Annehmen, dass ein großes beworbenes Fenster überall gleiche Qualität bedeutet.

## Tiefer einsteigen

**Kosten und Tempo.** Jede Runde sendet den gesamten Verlauf erneut, also kostet ein langer Chat mit jeder Runde mehr und antwortet langsamer. Wenn der Anfang über mehrere Anfragen identisch ist, kann [Prompt Caching](@guide:caching) dieses wiederholte Präfix günstiger machen.

**Werkzeuge und Suchergebnisse.** Agenten füllen das Fenster mit Werkzeugausgaben. Bitte Werkzeuge um kleine Ergebnisse und lösche oder fasse alte zusammen.

**Retrieval statt Einfügen.** Wenn du immer wieder Teile eines großen Bestands brauchst, sendet [RAG](@guide:rag) jedes Mal nur die relevanten Stücke.

**Wo unser Rat nicht gilt.** Wenn dein Tool den Kontext für dich verwaltet (automatische Zusammenfassungen, Gedächtnisfunktionen), sind einige Schritte schon erledigt. Prüfe die Dokumentation. Die 20 Runden und die Grenze von 200 Wörtern sind Gewohnheiten, die bei uns funktionieren, keine Spezifikationen.

## Häufige Fragen

### Woher weiß ich, wie viele Tokens ich verbraucht habe?

Nutze den Token-Zähler deines Anbieters oder das Feld „usage“ in der API-Antwort. Chat-Apps zeigen oft nichts an, also schätze: 100 Tokens sind etwa 75 englische Wörter.

### Sollte ich für jede Aufgabe immer einen neuen Chat starten?

Bei nicht zusammenhängenden Aufgaben ja. Bei einer zusammenhängenden Aufgabe behalte einen Chat und fasse zusammen, wenn er lang wird.

### Behebt ein größeres Fenster das Vergessen?

Es entfernt das harte Limit, nicht die Aufmerksamkeitsprobleme. Position und Unordnung zählen weiterhin, also halte Eingaben fokussiert.

### Wohin setze ich meine Frage in einem langen Prompt?

Direkt zum Material oder wiederholt danach. Prüfe an deiner eigenen Aufgabe, was besser funktioniert.

### Ist die Übergabe-Zusammenfassung für private Daten sicher?

Sie kopiert alles, was der Chat enthielt. Entferne alles, was du nicht in ein neues Tool einfügen würdest. Siehe [KI sicher nutzen](@guide:safety).

## Quellen

Zuletzt geprüft: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Die Token-Rechnung ist unsere eigene Schätzung aus den genannten Annahmen, keine Messung.

## Verwandte Themen

- [Kontextfenster erklärt](@guide:context)
- [Was sind Tokens](@guide:tokens)
- [Prompt Caching erklärt](@guide:caching)
- [RAG für Einsteiger](@guide:rag)
- [Ein kleines RAG bauen und testen](@res:rag)

## Checkliste zum Ausdrucken {#print}

### Bevor du einfügst

- [ ] Brauche ich das ganze Dokument oder nur einen Abschnitt?
- [ ] Habe ich Füllmaterial entfernt (Kopfzeilen, Signaturen, Wiederholungen)?
- [ ] Habe ich Ziel und Ausgabeformat in ein bis zwei Sätzen aufgeschrieben?
- [ ] Steht die Frage direkt beim Material oder wird sie danach wiederholt?

### Während eines langen Chats

- [ ] Ist das Thema noch dasselbe? Wenn nicht, starte einen neuen Chat.
- [ ] Hat das Modell aufgehört, eine frühe Anweisung zu befolgen? Wiederhole sie.
- [ ] Habe ich mehr als etwa 20 Runden verbraucht? Bitte um eine Zusammenfassung.
- [ ] Lasse ich Platz für eine lange Antwort?

### Wenn es lang wird

- [ ] Ich habe die Übergabe-Zusammenfassung mit 200 Wörtern genutzt und als erste Nachricht eines neuen Chats eingefügt.
- [ ] Ich weiß noch, was das Fenster füllt: Anweisungen, frühere Nachrichten, Dateien, Werkzeugergebnisse und die Antwort.
- [ ] Ich habe die Dokumentation meines Modells geprüft, weil Fenstergrößen sich unterscheiden und oft ändern.
