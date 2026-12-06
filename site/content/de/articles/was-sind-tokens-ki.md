---
id: tokens
title: Tokens in KI: 6 Irrtümer, die dich Geld kosten
description: Sechs verbreitete Irrtümer über KI-Tokens, was wirklich stimmt und welche Quellen es belegen. Mit Zähl-Skript und Rechenbeispiel für wachsende Chats.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Ergänzt ein geprüftes Skript zum Token-Zählen, eine durchgerechnete Kostenrechnung für wachsende Chats und eine Liste typischer Fehlerbilder mit Links zu Primärquellen.
verified: 2026-12-02
format: myth-fact
opening: generic-you-situation
---

Du kopierst einen langen Bericht in einen Chat, bittest um eine Zusammenfassung, bekommst eine kurze Antwort und gehst davon aus, dass das wenig gekostet hat. Dann erscheint eine Nutzungswarnung, die API-Rechnung fällt höher aus als gedacht, oder eine Fehlermeldung sagt, die maximale Kontextlänge sei überschritten. Kaputt ist nichts. Du hast in Wörtern gerechnet, das Modell rechnet in **Tokens**.

Ein Token ist ein kleines Textstück, das ein Modell liest und schreibt. Zerlegt wird der Text von einem Programm namens Tokenizer. Unten findest du sechs Annahmen, die uns am häufigsten begegnen. Zu jeder steht, was stimmt, und wo du es nachprüfen kannst.

## Sechs Irrtümer über Tokens

### Irrtum 1: „Ein Token ist ein Wort“

**Was stimmt:** Kurze, häufige Wörter sind oft ein einziges Token. Lange Wörter, seltene Namen, Zahlen und Satzzeichen brauchen dagegen mehrere. Als Faustregel für normalen englischen Text nennt OpenAI etwa vier Zeichen oder rund drei Viertel eines Wortes pro Token.

**Beleg:** Die Hilfeseite [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) nennt die Regel und weist darauf hin, dass die Zahlen schwanken. Nimm sie nur für Überschlagsrechnungen:

| Text | Grobe Größe in Tokens |
| --- | --- |
| Ein kurzer Satz | 15 bis 25 |
| Ein Absatz mit etwa 100 Wörtern | 130 bis 140 |
| Eine Seite mit etwa 500 Wörtern | 650 bis 700 |
| Ein Artikel mit 5.000 Wörtern | 6.500 bis 7.000 |

Die Werte gelten für Englisch. Bei deutschem Text rechne mit mehr, wie Irrtum 5 zeigt.

### Irrtum 2: „Tokens sind nur das, was ich tippe“

**Was stimmt:** Mitgezählt werden Systemanweisungen, frühere Nachrichten, angehängte Dateien, Ergebnisse von Werkzeugen und die Antwort selbst. Die meisten APIs rechnen Eingabe und Ausgabe getrennt ab, und die Ausgabe kostet pro Token meist mehr.

**Beleg:** Die Dokumentation von Anthropic zum [Kontextfenster](https://platform.claude.com/docs/en/build-with-claude/context-windows) listet auf, was das Fenster füllt. Die Preisseite deines Anbieters zeigt getrennte Sätze für Ein- und Ausgabe. Deshalb ist das [Kontextfenster](@guide:context) schneller voll, als man denkt.

### Irrtum 3: „Eine kurze Antwort heißt eine kleine Rechnung“

**Was stimmt:** Manche Modelle verbrauchen vor der Antwort zusätzliche Tokens für internes Nachdenken. Diese „Thinking“-Tokens können auf die Ausgabe und auf das Fenster angerechnet werden. Hinter einer zweizeiligen Antwort kann also viel unsichtbare Arbeit stecken.

**Beleg:** Die oben verlinkte Anthropic-Seite beschreibt, wie Thinking-Tokens beim Fenster behandelt werden. Die Abrechnung unterscheidet sich je nach Anbieter und Modell. Lies deshalb die Preishinweise des Modells, das du nutzt, statt etwas zu unterstellen.

### Irrtum 4: „Alle Anbieter zählen gleich“

**Was stimmt:** Jede Modellfamilie hat einen eigenen Tokenizer mit eigenem Vokabular, derselbe Text ergibt also unterschiedliche Zahlen. Auch zwischen Generationen derselben Familie kann sich das Vokabular ändern.

**Beleg:** Anthropic erklärt das Zählen für Claude in der [Dokumentation zum Token-Zählen](https://platform.claude.com/docs/en/build-with-claude/token-counting). OpenAIs Open-Source-Bibliothek [tiktoken](https://github.com/openai/tiktoken) deckt die OpenAI-Kodierungen ab, und Google beschreibt [Gemini-Tokens](https://aistudio.google.com/docs/tokens) separat. Laut Anthropic nutzen Claude 4.7 und neuere Modelle einen neuen Tokenizer, der für denselben Text grob 30 % mehr Tokens erzeugt. Eine alte Schätzung kann nach einem Modellwechsel also falsch sein.

### Irrtum 5: „Deutsch und Code kosten genauso viel wie Englisch“

**Was stimmt:** Tokenizer entstehen aus riesigen Textsammlungen, in denen meist Englisch überwiegt. Deutsche Wörter zerfallen deshalb häufiger in mehrere Teile, vor allem die langen Komposita. Ein Wort wie „Donaudampfschifffahrtsgesellschaft“ wird in viele Stücke zerlegt, und auch Umlaute und das „ß“ können zusätzliche Tokens kosten. Code und eingerücktes JSON verteuern sich durch Einrückung, Klammern, Anführungszeichen und lange Namen. Einen Faktor, dem du blind trauen könntest, gibt es nicht.

**Beleg:** Die OpenAI-Hilfeseite oben vermerkt, dass die Zahlen je nach Sprache variieren. Eine eigene Messreihe haben wir hier nicht gefahren. Die sichere Gewohnheit lautet: den eigenen Text messen (nächster Abschnitt).

### Irrtum 6: „Die Token-Zahl ist exakt“

**Was stimmt:** Zähler sind sehr nützlich, taugen aber nicht als Garantie für die Abrechnung. Anthropic bezeichnet die eigene Zählung als Schätzung, die tatsächliche Zahl kann leicht abweichen.

**Beleg:** Die Seite zum [Token-Zählen bei Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) sagt das ausdrücklich. Plane mit dem Zähler und verlass dich im Betrieb auf die Verbrauchsangaben, die jede Antwort mitliefert.

## In fünf Minuten selbst nachmessen

Installiere die Bibliothek mit `pip install tiktoken` und lass dieses Skript über deinen eigenen Text laufen. Es zählt nur OpenAI-Kodierungen.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # Kodierung deines Modells im tiktoken-README prüfen
samples = {
    "en": "Where is the nearest train station?",
    "de": "Wo ist der nächstgelegene Hauptbahnhof?",   # durch eigenen Text ersetzen
    "code": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "Zeichen ->", len(enc.encode(text)), "Tokens")
```

So liest du das Ergebnis: Vergleiche die Zeichen pro Token zwischen deinen Proben. Liefert die deutsche oder die Code-Zeile weniger Zeichen pro Token als die englische, bestätigt dir das für diese Kodierung Irrtum 5. Für Claude oder Gemini nutzt du die oben verlinkten Endpunkte der Anbieter. Lass das Skript über deine echten Prompts laufen, nicht über unsere Beispiele.

## Was ein wachsender Chat wirklich kostet

Ein Rechenbeispiel mit offengelegten Annahmen. Du fügst einen Bericht mit 3.000 Wörtern ein, nach der Faustregel etwa 4.000 Tokens. Deine Anweisung mit 50 Wörtern hat rund 70 Tokens, die Zusammenfassung mit 200 Wörtern rund 270. Die erste Runde sendet also etwa 4.070 Eingabe-Tokens und erhält etwa 270 Ausgabe-Tokens.

Stellst du im selben Chat eine Folgefrage, schicken viele Apps den gesamten bisherigen Verlauf erneut mit. Die nächste Runde beginnt dann bei über 4.300 Tokens, bevor du ein Wort getippt hast. Ein frischer Chat oder eine kurze, selbst geschriebene Zusammenfassung vermeidet diese Wiederholung. Schickst du bei jeder Anfrage dieselben langen Anweisungen, kann [Prompt Caching](@guide:caching) den wiederholten Teil verbilligen. Knappe, präzise Anfragen (siehe unsere [Prompt-Gewohnheiten](@guide:prompts)) halten beide Seiten kurz, und [Retrieval (RAG)](@guide:rag) schickt nur die passenden Absätze statt des ganzen Berichts.

## Für Neugierige: Zählen, Kosten, Fehlerbilder

**Wie das Zählen funktioniert.** Die meisten Tokenizer arbeiten mit einer Variante von Byte Pair Encoding: Häufige Zeichenfolgen werden zu einem Eintrag im Vokabular, seltene werden zerlegt. Darum kann `Wasser` ein Token sein und ein ungewöhnlicher Nachname mehrere.

**Kosten eines langen Chats (Annahmen genannt).** Angenommen, ein Chat beginnt mit einem System-Prompt von 1.000 Tokens, jede Runde fügt 500 Tokens hinzu (deine Nachricht plus Antwort), und es gibt kein Caching. Runde *n* sendet dann etwa 1.000 + 500 x (n - 1) Eingabe-Tokens. Über 10 Runden werden rund 32.500 Eingabe-Tokens berechnet, obwohl der Chat am Ende nur etwa 6.000 Tokens lang ist. Die Kosten ergeben sich aus `(Eingabe x Preis_ein + Ausgabe x Preis_aus) / 1.000.000`, mit den Preisen pro Million Tokens von der Preisseite deines Anbieters.

**Fehlerbilder, auf die du achten solltest:**

- Schätzungen aus Wortzahlen bei deutschem Text, Code oder JSON.
- Vergessene versteckte Eingaben wie Werkzeugdefinitionen, System-Prompts und abgerufene Dokumente.
- Ein zu niedriges Ausgabelimit, das die Antwort mitten im Satz abschneidet.
- Eine alte Schätzung, die nach einem Tokenizer-Wechsel des Anbieters weiterverwendet wird.

**Wann dieser Rat nicht gilt:** Wenn du nur eine Flatrate-Chat-App nutzt und nie an Limits stößt, lohnt sich das Zählen nicht. Auch die Vier-Zeichen-Regel ist auf Englisch zugeschnitten. Für andere Sprachen gilt: messen.

## Das Wichtigste in Kürze

- Ein Token ist ein Textstück, im Englischen grob vier Zeichen, nie exakt ein Wort.
- Eingabe und Ausgabe werden beide gezählt und in der Regel beide berechnet.
- Sprache, Code, Formatierung und der Tokenizer des Modells verändern die Zahl. Nimm einen echten Zähler, wenn es darauf ankommt.
- Frische Chats, gezielte Prompts und Caching sind die einfachsten Sparhebel.

Eine Seite zum Aufhängen gefällig? Lade dir das kostenlose [Token-Spickzettel-PDF](@res:tokens) weiter unten herunter und leg es neben die Tastatur.

## Quellen

Zuletzt geprüft: 2026-12-02.

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken auf GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Häufige Fragen

### Wie viele Tokens hat ein Text mit 1.000 Wörtern?

Bei normalem englischem Text etwa 1.300 bis 1.400, nach der Faustregel von drei Vierteln eines Wortes pro Token. Deutsch und Code ergeben oft höhere Zahlen. Für einen genauen Wert nutzt du den Zähler deines Anbieters.

### Zählen Leerzeichen und Satzzeichen als Tokens?

Ja, sie gehören zum Text, den der Tokenizer verarbeitet. Leerzeichen hängen meist am folgenden Wort, Satzzeichen sind oft eigene Tokens.

### Verbrauchen auch Bilder und Dateien Tokens?

Die meisten modernen Modelle nehmen Bilder, PDFs und andere Dateien an und wandeln sie ebenfalls in Tokens um. Wie viele es sind, hängt von Dateityp, Größe und den Regeln des Anbieters ab. Schau in die Dokumentation deines Modells.

### Warum ergibt derselbe Text in verschiedenen Tools unterschiedliche Token-Zahlen?

Jede Modellfamilie hat einen eigenen Tokenizer mit eigenem Vokabular. Unterschiedliche Vokabulare zerlegen denselben Text verschieden, daher weichen die Zahlen ab.

### Kann ich den Token-Verbrauch in einer Chat-App sehen?

Manche Apps zeigen den Verbrauch an oder warnen, wenn ein Gespräch lang wird. Fehlt das, schätze mit der Vier-Zeichen-Regel oder füge den Text in einen Token-Zähler des Anbieters ein.
