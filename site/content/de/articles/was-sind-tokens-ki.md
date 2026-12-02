---
id: tokens
title: Was sind Tokens in KI? Einfach erklärt
description: Was sind Tokens in KI? Sie sind die Einheiten, in denen Modelle lesen, schreiben und abrechnen. So schätzt du sie und sparst Tokens.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Adds a verified token-counting snippet, a worked cost calculation for growing chats, and a failure-mode list with primary-source links.
verified: 2026-12-02
---

Wer schon einmal mit ChatGPT, Claude oder Gemini gearbeitet hat, ist dem Wort **Token** begegnet: auf Preisseiten, in Nutzungslimits und in Fehlermeldungen wie „maximum context length exceeded“. Trotzdem überspringen die meisten Erklärungen den Begriff oder verstecken ihn hinter Mathematik. Dieser Artikel beantwortet die Frage „Was sind Tokens in KI?“ in verständlichem Deutsch, zeigt dir, wie du Tokens ohne Hilfsmittel abschätzt, und gibt dir Gewohnheiten an die Hand, mit denen du Geld und Zeit sparst.

## Was sind Tokens in KI-Sprachmodellen?

Ein Token ist das kleinste Textstück, mit dem ein KI-Sprachmodell arbeitet. Bevor ein Modell deine Nachricht liest, zerlegt ein Programm namens **Tokenizer** den Text in einzelne Teile. Diese Teile sind die Tokens. Das Modell sieht also nie Buchstaben oder ganze Sätze so wie du. Es sieht eine Folge von Token-IDs, also Zahlen, die auf Einträge in einem festen Vokabular verweisen.

Ein Token kann sein:

- ein ganzes, häufiges Wort, zum Beispiel `der` oder `Wasser`
- ein Teil eines längeren oder selteneren Wortes, etwa `Un` + `glaub` + `lich`
- ein einzelnes Zeichen oder Satzzeichen
- ein Leerzeichen zusammen mit dem darauffolgenden Wort
- ein Stück Code, etwa `def` oder `();`

Wie genau getrennt wird, hängt vom Tokenizer des jeweiligen Modells ab. Verschiedene Modellfamilien nutzen verschiedene Tokenizer, deshalb kann derselbe Satz in unterschiedlichen Produkten unterschiedlich viele Tokens ergeben.

## So schätzt du Tokens ohne Software

Für eine grobe Schätzung brauchst du kein Programm. Die [Hilfeseite von OpenAI zu Tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) nennt für normalen englischen Text eine Faustregel: **Ein Token entspricht etwa vier Zeichen oder rund drei Vierteln eines Wortes.** Daraus ergibt sich:

| Text | Grobe Größe in Tokens |
| --- | --- |
| Ein kurzer Satz | 15 bis 25 |
| Ein Absatz mit etwa 100 Wörtern | 130 bis 140 |
| Eine Seite mit etwa 500 Wörtern | 650 bis 700 |
| Ein Artikel mit 5.000 Wörtern | 6.500 bis 7.000 |

Sieh das als Richtwerte. Die tatsächliche Zahl schwankt je nach Wortschatz, Formatierung und Sprache. Für deutschen Text liegt sie oft höher als bei englischem, dazu mehr im nächsten Abschnitt. Brauchst du eine genaue Zahl, nutze den Token-Zähler deines Anbieters. Anthropic bietet einen [Endpunkt zum Token-Zählen](https://platform.claude.com/docs/en/build-with-claude/token-counting), OpenAI die Open-Source-Bibliothek [tiktoken](https://github.com/openai/tiktoken), und die Gemini-API von Google hat eine [Zählfunktion für Tokens](https://aistudio.google.com/docs/tokens).

## Warum deutsche Texte und Code oft mehr Tokens kosten

Tokenizer werden anhand riesiger Textsammlungen aufgebaut, und Englisch dominiert diese meist. Deshalb sind englische Wörter häufig ein einziges Token, während deutsche Wörter in mehr Teile zerfallen. Das gilt besonders für die langen zusammengesetzten Wörter, die das Deutsche so gern bildet: Ein Wort wie „Donaudampfschifffahrtsgesellschaft“ wird in viele Stücke zerlegt, auch Umlaute und das „ß“ können zusätzliche Tokens verursachen. Derselbe Gedanke kann in zwei Sprachen also spürbar unterschiedlich viele Tokens verbrauchen. Wie groß der Unterschied ist, hängt vom Tokenizer ab. Einen Faktor, auf den du dich verlassen könntest, gibt es nicht.

Ähnlich verhalten sich Code und strukturierte Daten. Einrückungen, Klammern, Anführungszeichen und lange Variablennamen erzeugen zusätzliche Tokens. Eine formatierte JSON-Datei mit tiefer Verschachtelung kann deutlich schwerer wiegen als dieselbe Information als kurze Liste.

Die praktische Lehre: **messen statt raten**, besonders wenn du in mehreren Sprachen arbeitest oder viel Code einfügst.

## Warum Tokens wichtig sind

### 1. Tokens bestimmen den Preis

Die meisten KI-APIs rechnen pro Token ab. Meist zahlst du einen Preis für **Eingabe-Tokens** (was du sendest) und einen anderen, oft höheren Preis für **Ausgabe-Tokens** (was das Modell zurückschreibt). Abos in Chat-Apps verstecken das hinter einem Monatspreis, begrenzen aber trotzdem, wie viel du nutzen darfst, und diese Limits hängen am Token-Verbrauch.

### 2. Tokens bestimmen die Gedächtnisgrenze

Jedes Modell hat ein **Kontextfenster**: die maximale Anzahl Tokens, die es in einer Unterhaltung verarbeiten kann. Dein Prompt, die bisherigen Nachrichten, angehängte Dateien und die Antwort des Modells zählen alle dazu. Ist das Limit erreicht, lehnt die App ab, schneidet alte Nachrichten ab oder fasst sie zusammen. Unsere Anleitung zum [Kontextfenster](@guide:context) geht darauf ausführlich ein.

### 3. Tokens beeinflussen die Geschwindigkeit

Modelle erzeugen Text Token für Token. Eine längere Antwort braucht länger, und eine längere Eingabe dauert in der Verarbeitung ebenfalls länger. Willst du schnellere Antworten, bitte um kürzere Ausgaben.

### 4. Tokens beeinflussen die Qualität

Mehr Tokens sind nicht automatisch besser. Ein riesiger, unfokussierter Prompt kann die wichtige Anweisung verschütten. Wenn du dem Modell genau das gibst, was es braucht, und nicht mehr, wird die Antwort oft besser und gleichzeitig günstiger.

## So verbrauchst du weniger Tokens

Diese Gewohnheiten funktionieren mit fast jedem Werkzeug.

1. **Starte für neue Themen einen neuen Chat.** Eine lange Unterhaltung wird bei jeder Runde erneut an das Modell geschickt, alte und irrelevante Nachrichten kosten dich also weiter.
2. **Sei konkret bei der Ausgabe.** „Fasse in fünf Stichpunkten zusammen“ ist günstiger und nützlicher als eine offene Bitte.
3. **Füge nur ein, was nötig ist** (mehr dazu in unseren [Prompt-Gewohnheiten](@guide:prompts)). Statt des ganzen Dokuments reicht oft der relevante Abschnitt, oder du lässt das Modell mit einer kurzen eigenen Zusammenfassung arbeiten.
4. **Streiche Füllmaterial.** E-Mail-Signaturen, wiederholte Kopfzeilen und lange Haftungshinweise erhöhen die Tokenzahl, ohne Bedeutung hinzuzufügen.
5. **Setze Struktur klug ein.** Eine aufgeräumte Stichpunktliste ist meist leichter als lange Kontextabsätze, tief verschachteltes JSON kann dagegen schwerer sein als Klartext.
6. **Verwende stabile Anweisungen wieder.** Schickst du jedes Mal dieselben langen Instruktionen, schau dir [Prompt Caching](@guide:caching) an. Viele Anbieter senken damit die Kosten für wiederholten Text.
7. **Wähle die passende Modellgröße.** Kleinere Modelle kosten pro Token weniger und reichen für einfache Aufgaben wie Klassifizieren oder Formatieren oft aus.

## Häufige Missverständnisse

**„Ein Token ist ein Wort.“** Stimmt nicht. Kurze, häufige Wörter sind oft ein Token, lange Wörter, Namen und Zahlen können mehrere brauchen.

**„Tokens betreffen nur, was ich tippe.“** Auch falsch. System-Anweisungen, frühere Nachrichten, hochgeladene Dateien, Tool-Ergebnisse und die Antwort des Modells zählen mit.

**„Kurze Antwort, kleine Rechnung.“** Manche Modelle verbrauchen vor der Antwort zusätzliche Tokens für internes Nachdenken, und diese Reasoning-Tokens werden womöglich als Ausgabe abgerechnet. Wie das bei deinem Modell gehandhabt wird, steht in der Dokumentation des Anbieters.

**„Alle Anbieter zählen gleich.“** Tun sie nicht. Nutze immer den Zähler für das konkrete Modell, mit dem du arbeitest.

## Ein kleines Rechenbeispiel

Du fügst einen Bericht mit 3.000 Wörtern ein und bittest um eine Zusammenfassung. Nach der Faustregel sind das etwa 4.000 Tokens. Deine Anweisung mit 50 Wörtern kommt auf etwa 70 Tokens, und die Zusammenfassung mit 200 Wörtern auf etwa 270 Tokens. In dieser einen Runde hast du rund 4.070 Eingabe-Tokens gesendet und etwa 270 Ausgabe-Tokens erhalten. Stellst du im selben Chat eine Rückfrage, schicken viele Apps den gesamten bisherigen Austausch erneut mit. Die nächste Runde beginnt dann mit mehr als 4.300 Tokens, bevor du auch nur ein Wort getippt hast. Deshalb spart ein frischer Chat oder die Arbeit mit einer kurzen Zusammenfassung so viel.

## Go deeper: für alle, die es genau wissen wollen

**Wie gezählt wird.** Die meisten Tokenizer arbeiten mit einer Form von Byte Pair Encoding: Häufige Zeichenfolgen werden zu einem einzigen Vokabulareintrag, seltene werden zerlegt. Deshalb ist `Wasser` womöglich ein Token, ein seltener Nachname dagegen mehrere. Vokabulare ändern sich von Modellgeneration zu Modellgeneration. Laut Anthropic-Dokumentation nutzen Claude 4.7 und neuere Modelle einen neueren Tokenizer, der für denselben Text etwa 30 Prozent mehr Tokens erzeugt. Zähle also neu, bevor du eine alte Schätzung für dein Budget weiterverwendest.

**Selbst zählen (nur OpenAI-Kodierungen).** Installiere mit `pip install tiktoken` und probiere dann:

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # welche Kodierung dein Modell nutzt, steht im tiktoken-README
samples = {
    "en": "Where is the nearest train station?",
    "de": "Wo ist der nächste Bahnhof?",   # ersetze das durch deinen eigenen Text
    "code": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "Zeichen ->", len(enc.encode(text)), "Tokens")
```

Das zählt keine Claude- oder Gemini-Tokens. Dafür nimmst du die oben verlinkten Endpunkte der Anbieter. Lass das Skript über deine echten Prompts laufen, nicht über unsere Beispiele.

**Kostenrechnung (mit offengelegten Annahmen).** Angenommen, ein Chat startet mit einem System-Prompt von 1.000 Tokens, und jede Runde fügt 500 Tokens hinzu (deine Nachricht plus Antwort), ganz ohne Caching. Runde *n* sendet dann rund 1.000 + 500 x (n - 1) Eingabe-Tokens. Über 10 Runden werden etwa 32.500 Eingabe-Tokens abgerechnet, obwohl der Chat am Ende nur rund 6.000 Tokens lang ist. Die Kosten ergeben sich aus `(Eingabe x Preis_ein + Ausgabe x Preis_aus) / 1.000.000`, mit den Preisen pro Million Tokens von der Preisseite deines Anbieters.

**Fehlerbilder, auf die du achten solltest:**

- Schätzen nach Wortzahl bei Deutsch, Code oder JSON, wo sich das Verhältnis verschiebt.
- Verstecktes Input vergessen: Tool-Definitionen, System-Prompts, abgerufene Dokumente.
- Vergessen, dass Reasoning-Tokens als Ausgabe zählen können.
- Ein zu knappes Ausgabelimit setzen und eine mitten im Satz abgeschnittene Antwort bekommen.
- Eine Token-Zahl für exakt halten. Anthropic bezeichnet seinen Zähler als Schätzung.

**Wann dieser Rat NICHT gilt.** Nutzt du nur eine Flatrate-Chat-App und stößt nie an Limits, lohnt sich das Zählen nicht. Die Vier-Zeichen-Regel gilt außerdem für Englisch. Bei deutschem Text gilt: messen.

## Das Wichtigste auf einen Blick

- Ein Token ist ein kleiner Textbaustein, im Englischen etwa vier Zeichen.
- Eingabe und Ausgabe werden beide gezählt und meist auch beide abgerechnet.
- Kontextfenster werden in Tokens gemessen, Tokens begrenzen also, wie viel ein Modell auf einmal „im Kopf“ behalten kann.
- Sprache, Code und Formatierung verändern die Zahl. Deutsch braucht meist mehr Tokens als Englisch, nutze bei Bedarf einen echten Zähler.
- Kurze, fokussierte Prompts, frische Chats und Caching sparen am leichtesten.

Du möchtest eine Gedächtnisstütze auf einer Seite? Lade dir unten den kostenlosen [Token-Spickzettel](@res:tokens) herunter und leg ihn neben die Tastatur.

**Quellen (geprüft am 2026-12-02)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken auf GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Häufige Fragen

### Wie viele Tokens hat ein Text mit 1.000 Wörtern?

Bei normalem englischem Text etwa 1.300 bis 1.400 Tokens, nach der Faustregel von drei Vierteln Wort pro Token. Bei deutschem Text, anderen Sprachen und Code kommen oft höhere Werte heraus. Für eine genaue Zahl nutzt du den Zähler deines Anbieters.

### Zählen Leerzeichen und Satzzeichen als Tokens?

Ja, sie gehören zum Text, den der Tokenizer verarbeitet. Leerzeichen hängen meist am folgenden Wort, Satzzeichen sind häufig eigene Tokens.

### Verbrauchen auch Bilder und Dateien Tokens?

Die meisten modernen Modelle akzeptieren Bilder, PDFs und andere Dateien, und auch sie werden in Tokens umgerechnet. Wie viele es sind, hängt von Dateityp, Größe und den Regeln des Anbieters ab. Schau dazu in die Dokumentation deines Modells.

### Warum ergibt derselbe Text in verschiedenen Tools unterschiedliche Token-Zahlen?

Jede Modellfamilie hat einen eigenen Tokenizer mit eigenem Vokabular. Unterschiedliche Vokabulare zerlegen denselben Text verschieden, daher weichen die Zahlen ab.

### Kann ich den Token-Verbrauch in einer Chat-App sehen?

Manche Apps zeigen den Verbrauch an oder warnen, wenn eine Unterhaltung zu lang wird. Falls deine App das nicht tut, schätze mit der Vier-Zeichen-Regel oder füge deinen Text in den Token-Zähler des Anbieters ein.
