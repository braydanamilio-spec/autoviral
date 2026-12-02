---
id: prompt-engineering-guide
title: Prompt Engineering für Anfänger: Anleitung mit Beispielen
description: Prompt Engineering für Anfänger: So schreibst du Prompts für ChatGPT, Claude und Gemini, die klare Antworten liefern. Mit Vorlage und Checkliste.
date: 2026-12-03
publish_at: 2026-12-03T09:00
order: 101
category: prompting
tags: Prompt Engineering|Prompts schreiben|Einsteiger
tagkeys: prompt-engineering|writing-prompts|beginners
flow: Ziel klären>Kontext geben>Format festlegen>Beispiel ergänzen>Prüfen und verfeinern
glance: Kernidee=Klare Aufgabe plus Kontext plus Format|Hilfreich=Beispiele und eine feste Rolle|Pflicht=Antwort immer selbst prüfen
anchors: Prompt Engineering|Prompt Engineering für Anfänger|Prompts schreiben|gute Prompts|Prompt-Vorlage
sources: Prompt engineering overview (Anthropic)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview;;Prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering;;Prompting best practices (Anthropic)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Glossar Generative KI (Google)|https://developers.google.com/machine-learning/glossary/generative
related: prompts, tokens, hallucination, context
level: Einsteiger
verified: 2026-12-02
value: A decision table for choosing between zero-shot, few-shot, chaining and clarifying questions, plus a copy-paste XML-tagged prompt template and a small test routine to compare prompt versions honestly.
---

Lena sitzt vor einem leeren Chatfenster. Sie will wissen, wie sie ihrem Team eine neue Urlaubsregel erklärt. Sie probiert fünf Varianten derselben Frage aus. „Erkläre Urlaubsregeln.“ liefert einen Lexikoneintrag. „Schreib eine Mail zu Urlaubsregeln.“ liefert eine steife Mail. Erst der fünfte Versuch trifft: Er nennt Zielgruppe, Ton, Länge und ein Beispiel. Dieselbe Frage, fünf Prompts, fünf völlig verschiedene Antworten.

Genau das ist **Prompt Engineering**: die Kunst, einer KI so zu schreiben, dass sie dein Ziel versteht. Dieser Leitfaden zu Prompt Engineering für Anfänger zeigt dir Schritt für Schritt, wie du aus vagen Wünschen brauchbare Prompts machst, ganz ohne Programmierkenntnisse und mit jedem Assistenten, ob ChatGPT, Claude oder Gemini.

## Was Prompt Engineering wirklich bedeutet

Ein Prompt ist die Eingabe, die du an ein Sprachmodell schickst. Prompt Engineering beschreibt das gezielte Formulieren und Verbessern dieser Eingabe, damit die Antworten besser zu deinem Ziel passen. Das [Google-Glossar für generative KI](https://developers.google.com/machine-learning/glossary/generative) beschreibt es ähnlich: Man gestaltet Prompts so, dass das Modell die gewünschte Art von Antwort liefert.

Wichtig zu verstehen: Ein Sprachmodell liest nicht deine Gedanken. Es sieht nur den Text, den du ihm gibst, und sagt daraus wahrscheinlich passende Fortsetzungen voraus. Was du nicht schreibst, muss es raten. Jede Lücke im Prompt ist eine Einladung zum Raten, und manchmal rät das Modell daneben.

Du brauchst dafür keine geheimen Zaubersprüche. Die Anbieter selbst ([Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering)) betonen in ihren Anleitungen immer wieder dieselben Grundlagen: klare Anweisungen, ausreichend Kontext, Beispiele und ein Weg, das Ergebnis zu prüfen. Ein Teil davon hängt auch damit zusammen, wie viel Text ein Modell auf einmal verarbeiten kann. Mehr dazu findest du im Beitrag über das [Kontextfenster](@guide:context).

## Die vier Bausteine eines guten Prompts

Gute Prompts bestehen fast immer aus denselben vier Zutaten. Du musst nicht jede in jeder Anfrage nutzen, aber je wichtiger die Aufgabe, desto mehr lohnt sich der Aufwand.

- **Aufgabe:** Was genau soll passieren? Verwende ein klares Verb wie „fasse zusammen“, „vergleiche“ oder „formuliere um“.
- **Kontext:** Wer liest das Ergebnis? Wofür brauchst du es? Welche Informationen soll die KI berücksichtigen?
- **Format:** Liste, Tabelle, E-Mail, drei Absätze? Gib Länge und Gliederung an.
- **Ton und Rolle:** Sachlich, freundlich, locker? Eine Rolle wie „Du bist eine erfahrene Personalreferentin“ gibt dem Modell eine Richtung.

### Eine einfache Vorlage

Diese Struktur funktioniert für viele Alltagsaufgaben:

```
Rolle: Du bist [Rolle].
Aufgabe: [Was soll getan werden?]
Kontext: [Zielgruppe, Zweck, wichtige Fakten]
Format: [Gliederung, Länge, Sprache]
Regeln: [Was soll vermieden werden?]
```

Kopiere sie, fülle sie aus und passe sie an. Eine fertige Sammlung findest du in der kostenlosen Prompt-Checkliste, die ich am Ende dieses Artikels verlinke.

## Fünf Prompts, fünf Ergebnisse: ein Beispiel

Bleiben wir bei Lenas Urlaubsregel. So entwickelt sich ihr Prompt:

| Versuch | Prompt | Typisches Ergebnis |
| --- | --- | --- |
| 1 | „Erkläre Urlaubsregeln.“ | Allgemeiner Text, nicht auf die Firma bezogen |
| 2 | „Schreib eine Mail zu Urlaubsregeln.“ | Mail ohne Bezug zur konkreten Regel |
| 3 | Mail plus Regel im Wortlaut | Inhalt stimmt, Ton unpassend |
| 4 | Dazu Zielgruppe und Ton | Passender Ton, aber zu lang |
| 5 | Dazu Länge, Format und ein Beispielsatz | Brauchbarer Entwurf |

Die Tabelle zeigt keine gemessenen Werte, sondern das typische Muster: Mit jeder Information, die du ergänzt, muss das Modell weniger raten. Der letzte Prompt könnte so aussehen:

> Du bist Personalreferentin in einem kleinen Softwareunternehmen. Schreibe eine freundliche Mail an das Team, die die neue Regel erklärt: Urlaub muss vier Wochen im Voraus im Kalender eingetragen werden. Maximal 120 Wörter, du-Form, ein Satz mit einem konkreten Beispiel. Keine Floskeln wie „Wir freuen uns, mitteilen zu dürfen“.

## Schritt für Schritt: So gehst du vor

Prompt Engineering ist ein Kreislauf, kein einmaliger Wurf. Diese Schritte helfen dir beim Einstieg.

1. **Ziel in einem Satz notieren.** Was soll am Ende fertig sein? Wenn du das nicht in einem Satz sagen kannst, kann es die KI auch nicht.
2. **Kontext sammeln.** Welche Fakten, Zahlen und Texte braucht die Antwort? Füge sie in den Prompt ein, statt zu hoffen, dass das Modell sie kennt.
3. **Format bestimmen.** Lege Länge, Struktur und Ton fest.
4. **Ein Beispiel ergänzen.** Zeige, wie ein gutes Ergebnis aussieht. Beide großen Anbieter-Anleitungen empfehlen solche Beispiele ausdrücklich.
5. **Ausprobieren und gezielt nachbessern.** Ändere nur eine Sache pro Durchgang, damit du siehst, was geholfen hat.
6. **Prüfen.** Lies die Antwort kritisch, bevor du sie weiterverwendest.

## Techniken, die sich lohnen

Wenn die Grundlagen sitzen, helfen dir ein paar bewährte Techniken weiter. Sie stehen in der Dokumentation der großen Anbieter.

### Beispiele geben (Few-Shot)

Statt lange zu beschreiben, wie die Antwort aussehen soll, zeigst du ein bis drei Beispiele. Wähle sie unterschiedlich genug, damit das Modell nicht nur ein einziges Muster kopiert.

### Struktur im Prompt

Trenne Anweisung, Material und Beispiele sichtbar voneinander, zum Beispiel mit Überschriften oder Tags wie `<text>` und `</text>`. Anthropic und OpenAI empfehlen beide, Prompts mit Markdown oder XML zu gliedern, damit das Modell die Teile auseinanderhalten kann.

### In Schritten arbeiten

Zerlege große Aufgaben in eine Kette kleiner Aufträge: erst Stichpunkte sammeln, dann gliedern, dann ausformulieren. Jeder Schritt lässt sich einzeln prüfen und korrigieren.

### Die KI nachfragen lassen

Ein einfacher Zusatz: „Wenn dir Informationen fehlen, stelle mir zuerst bis zu drei Rückfragen.“ Das verhindert, dass das Modell Lücken stillschweigend mit Vermutungen füllt.

## Häufige Fehler und wie du sie vermeidest

- **Zu vage:** „Mach das besser“ sagt nichts darüber, was besser heißt. Nenne Kriterien.
- **Zu viel auf einmal:** Zehn Aufgaben in einem Prompt führen oft zu schwachen Ergebnissen. Teile sie auf.
- **Fehlender Kontext:** Das Modell kennt deine Firma, deine Leser und dein Vorwissen nicht.
- **Negative Anweisungen allein:** „Schreib nicht so förmlich“ hilft weniger als „Schreib im Ton einer freundlichen Kollegin“.
- **Blindes Vertrauen:** Auch ein perfekt formulierter Prompt schützt nicht vor Fehlern. Mehr dazu im Beitrag über [KI-Halluzinationen](@guide:hallucination).

## Grenzen: Was Prompting nicht kann

Ehrlich gesagt ist Prompt Engineering kein Allheilmittel. Die Anthropic-Dokumentation weist selbst darauf hin, dass nicht jedes Problem durch bessere Prompts gelöst wird. Manchmal ist ein anderes Modell die einfachere Lösung, etwa wenn es um Geschwindigkeit oder Kosten geht. Und wenn die KI Fakten braucht, die sie nicht kennt, hilft ein besserer Satz wenig. Dann musst du das Material liefern, entweder von Hand im Prompt oder über Verfahren wie [RAG](@guide:rag).

Auch der Preis spielt eine Rolle: Lange Prompts verbrauchen mehr [Tokens](@guide:tokens), und die meisten Dienste rechnen darüber ab. Wie viel das konkret kostet, steht auf der aktuellen Preisseite des Anbieters, denn Preise ändern sich. Wer regelmäßig dieselben Anweisungen verwendet, findet bei [Prompt Caching](@guide:caching) einen Ansatz, Kosten zu senken, sofern der Dienst ihn anbietet.

Außerdem gilt: Sensible Daten gehören nicht in jeden Prompt. Lies vorher, wie dein Anbieter Eingaben verwendet, und beachte unsere Hinweise zum [sicheren Umgang mit KI](@guide:safety).

## Vertiefung: Welche Technik wann? Und wie testest du sie?

Wer Prompts regelmäßig nutzt, stellt irgendwann die Frage: Reicht ein Satz, oder lohnt sich mehr Aufwand? Diese Faustregel hilft bei der Entscheidung:

| Situation | Sinnvoll | Preis dafür |
| --- | --- | --- |
| Einfache, einmalige Frage | Ein klarer Satz (Zero-Shot) | Kaum Aufwand, Stil bleibt dem Modell überlassen |
| Fester Stil oder festes Ausgabeformat | Zwei bis drei unterschiedliche Beispiele (Few-Shot) | Mehr Tokens, Gefahr, dass das Modell ein Beispiel zu eng kopiert |
| Große Aufgabe mit mehreren Teilen | Kette aus Einzelschritten | Mehr Durchläufe, dafür prüfbare Zwischenergebnisse |
| Unklare Aufgabe, viele Annahmen | Rückfragen erlauben | Ein Hin und Her mehr, dafür weniger Raten |

Diese Vorlage mit Tags kannst du kopieren. Alles in eckigen Klammern ist ein Platzhalter:

```
<aufgabe>[Was soll entstehen? Ein Verb, ein Ziel.]</aufgabe>
<kontext>[Zielgruppe, Zweck, Rahmenbedingungen]</kontext>
<material>[Text, Zahlen oder Notizen, mit denen gearbeitet werden soll]</material>
<beispiel>[Ein guter Beispielausschnitt, optional]</beispiel>
<format>[Länge, Gliederung, Sprache, du-Form oder Sie-Form]</format>
<regeln>
- Nutze nur Fakten aus <material>.
- Fehlt etwas, stelle zuerst bis zu drei Rückfragen.
- Markiere Unsicheres mit [prüfen].
</regeln>
```

Die Tags sind keine Pflichtsyntax. Sie sorgen nur dafür, dass Material und Anweisung nicht ineinanderlaufen. Die Regel „Nutze nur Fakten aus dem Material“ senkt das Risiko erfundener Details, schließt es aber nicht aus.

**Prompts ehrlich vergleichen:** Nimm drei echte Beispielaufgaben, lass jede Prompt-Version darüber laufen und bewerte die Ergebnisse mit festen Kriterien, etwa „Fakten korrekt“, „Länge eingehalten“, „Ton passt“. Ein einzelnes gutes Ergebnis beweist wenig, weil Modelle bei gleicher Eingabe unterschiedlich antworten können. OpenAI rät in seiner [Prompt-Anleitung](https://developers.openai.com/api/docs/guides/prompt-engineering) ebenfalls zu Tests und Auswertungen, wenn Prompts in Produkten laufen.

**Typische Stolperfallen aus der Praxis:**

- Du änderst Prompt und Material gleichzeitig und weißt danach nicht, was gewirkt hat.
- Ein Beispiel ist so speziell, dass alle Antworten es nachahmen.
- Widersprüchliche Regeln („kurz“ und „ausführlich“) stehen im selben Prompt.
- Vertrauliche Daten landen im Prompt, obwohl ein anonymisierter Auszug gereicht hätte.

**Wann dieser Rat nicht passt:** Für Gelegenheitsfragen ist die Vorlage übertrieben, da genügt ein guter Satz. Und wenn die Antworten trotz sauberer Prompts schlecht bleiben, liegt es oft am Modell oder am fehlenden Material, nicht am Wortlaut. Dann bringt ein weiterer Feinschliff wenig.

## Dein Prompt-Workflow für die Woche

Wenn du heute anfangen willst, wähle eine wiederkehrende Aufgabe, etwa Zusammenfassungen von Meetings oder Antworten auf Standardmails. Schreibe einen Prompt nach der Vorlage, teste ihn dreimal mit unterschiedlichem Material und speichere die beste Version in einer Textdatei. Nach ein paar Wochen hast du eine kleine Bibliothek, die dir jedes Mal Zeit spart. Wie du solche Bausteine zu einem kompletten Ablauf verbindest, zeigt der Beitrag zu [kostenlosen KI-Tools im Workflow](@guide:free-workflow).

Wer tiefer einsteigen möchte, liest auch die Beschreibung von [KI-Agenten](@guide:agents): Dort sind Prompts nur noch ein Teil eines größeren Systems.

Hol dir jetzt die kostenlose [Prompt-Checkliste mit Vorlagen](@res:prompts) und probiere sie gleich an deiner nächsten Aufgabe aus. Mehr über uns erfährst du auf der Seite [Über uns](@page:about).

## Das Wichtigste auf einen Blick

- Prompt Engineering heißt, dem Modell Aufgabe, Kontext, Format und Ton klar mitzugeben.
- Je weniger das Modell raten muss, desto besser passt die Antwort.
- Beispiele und eine sichtbare Struktur im Prompt gehören zu den Techniken, die die Anbieter selbst empfehlen.
- Verändere pro Durchgang nur eine Sache, damit du erkennst, was wirkt.
- Prompting ersetzt weder Fakten noch Prüfung: Kontrolliere wichtige Aussagen immer selbst.

## FAQ

### Was ist Prompt Engineering einfach erklärt?

Prompt Engineering ist das gezielte Formulieren von Eingaben an eine KI, damit die Antwort zu deinem Ziel passt. Du gibst Aufgabe, Kontext, Format und Ton an und verbesserst den Prompt in mehreren Runden. Programmieren musst du dafür nicht.

### Brauche ich Prompt Engineering für ChatGPT, Claude und Gemini unterschiedlich?

Die Grundlagen sind bei allen Assistenten gleich: klare Aufgabe, Kontext, Beispiele, Format. Einzelne Modelle reagieren aber unterschiedlich auf Details, etwa auf Struktur oder Länge. Schau in die Dokumentation deines Anbieters und teste mit deinen eigenen Aufgaben.

### Wie lang sollte ein guter Prompt sein?

So lang wie nötig und so kurz wie möglich. Für einfache Fragen reicht ein Satz, für wichtige Aufgaben dürfen es mehrere Absätze mit Kontext und Beispiel sein. Beachte, dass sehr lange Prompts mehr Tokens verbrauchen.

### Garantiert ein guter Prompt, dass die Antwort stimmt?

Nein. Ein guter Prompt verbessert die Chance auf eine passende Antwort, verhindert aber keine erfundenen Fakten. Prüfe Zahlen, Namen und Quellen immer anhand verlässlicher Quellen nach.

### Lohnt es sich, Prompts zu speichern?

Ja. Wiederkehrende Aufgaben profitieren von einer gepflegten Vorlage, die du nur anpasst. So sparst du Zeit und bekommst gleichmäßigere Ergebnisse, weil du bewährte Formulierungen wiederverwendest.
