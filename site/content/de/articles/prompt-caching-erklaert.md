---
id: caching
title: Prompt Caching: Cache-Treffer in 45 Minuten sehen
description: Baue ein kleines Python-Skript, das Prompt Caching belegt: Cache schreiben, lesen, absichtlich brechen und deinen eigenen Break-even-Punkt ausrechnen.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Ergänzt eine Break-even-Rechnung aus veröffentlichten Preisfaktoren, ein korrektes cache_control-Snippet und eine Anleitung zur Fehlersuche bei der Trefferquote.
verified: 2026-12-06
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Die Dokumentation von Anthropic zu Prompt Caching sagt sinngemäß (unsere Paraphrase): Der Anbieter kann einen gespeicherten Anfangsteil deines Prompts wiederverwenden, statt ihn erneut zu verarbeiten, und der Verbrauchsbericht verrät dir, wie viel geschrieben und wie viel gelesen wurde. OpenAI und Google beschreiben dieselbe Idee mit eigenen Details. Dazu zu nicken ist leicht. Die Zahlen auf dem eigenen Bildschirm kippen zu sehen ist besser.

In diesem Mini-Projekt baust du ein kleines Python-Skript, führst es viermal aus und beobachtest, wie der Cache geschrieben wird, trifft, bricht und sich erholt. Plane 30 bis 45 Minuten und ein paar Cent API-Kosten ein. Du brauchst einen Anthropic-API-Schlüssel in der Umgebungsvariable und Python 3. Wenn du nur Chat-Apps nutzt, kannst du Caching nicht selbst steuern (manche Werkzeuge tun es im Hintergrund), das Denkmodell unten hilft dir aber trotzdem beim Aufbau langer Prompts.

## Warum der Aufwand: das Problem in einem Absatz

Ein Sprachmodell liest bei jeder Anfrage die gesamte Eingabe. Stell dir einen Support-Bot mit 6.000 Tokens Anweisungen und einer Kundenfrage von 50 Tokens vor. Ohne Caching verarbeitet das Modell bei jeder von tausend täglichen Fragen rund 6.050 Tokens, und 99 % davon sind identisch. Die Eingabe wird pro [Token](@guide:tokens) abgerechnet, und lange Eingaben brauchen auch länger. Mit Caching speichert der Anbieter den verarbeiteten Zustand des **Anfangs** deines Prompts für begrenzte Zeit. Beginnt die nächste Anfrage mit exakt demselben Text, lädt er diesen Zustand und verarbeitet nur den neuen Teil. Die Antwort bleibt von derselben Art: Caching ändert, wie die Eingabe verarbeitet und berechnet wird, nicht das Verhalten des Modells.

## Die Meilensteine

### Meilenstein 0: Einrichtung (5 Minuten)

```
pip install anthropic
export ANTHROPIC_API_KEY="dein Schlüssel"   # nie in Code oder Chat einfügen
```

Such dir in der Modellliste von Anthropic einen aktuellen Modellnamen heraus und halte ihn bereit. Unten steht bewusst ein Platzhalter, weil sich Modellnamen ändern.

**Erwartetes Ergebnis:** `python -c "import anthropic"` gibt nichts aus und endet ohne Fehler.

### Meilenstein 1: ein ausreichend langes Präfix bauen (5 Minuten)

Anbieter verlangen eine Mindestlänge, bevor Caching greift. Anthropic nennt je nach Modell Minima von 512 bis 4.096 Tokens. Kürzere Prompts werden ohne Caching und ohne Fehlermeldung verarbeitet. Mach den stabilen Teil also deutlich länger. Speichere das Skript als `cache_test.py`:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # liest ANTHROPIC_API_KEY aus der Umgebung
MODEL = "MODEL_ID_HERE"         # Platzhalter: aktuelles Modell eintragen

SATZ = "Erstattungen prüft das Support-Team innerhalb der in Abschnitt vier beschriebenen Frist. "
STABIL = "Du bist ein Support-Assistent. Befolge diese Richtlinie.\n" + SATZ * 400   # lang, ändert sich nie

def frage(text, prefix=STABIL):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefix,
            "cache_control": {"type": "ephemeral"},   # Haltepunkt nach diesem Block
        }],
        messages=[{"role": "user", "content": text}],
    )
    u = resp.usage
    print("geschrieben:", u.cache_creation_input_tokens or 0,
          "| gelesen:", u.cache_read_input_tokens or 0,
          "| ungecacht:", u.input_tokens)

modus = sys.argv[1]
if modus == "a":
    frage("Fasse die Richtlinie in einem Satz zusammen.")
elif modus == "b":
    frage("Wie heißt die Prüffrist?")
elif modus == "c":   # bricht das Präfix absichtlich
    frage("Fasse die Richtlinie in einem Satz zusammen.", prefix=f"Zeit: {time.time()}\n" + STABIL)
```

**Erwartetes Ergebnis:** Die Datei läuft ohne Syntaxfehler. Ersetze `MODEL_ID_HERE`, bevor du weitermachst.

### Meilenstein 2: den Cache schreiben (5 Minuten)

Starte `python cache_test.py a`.

**Erwartetes Ergebnis:** `geschrieben` ist eine große Zahl (die Größe deines Präfixes), `gelesen` ist 0, `ungecacht` ist klein (nur deine Frage). Laut Dokumentation ergibt sich die gesamte Eingabe aus gelesenen, geschriebenen und ungecachten Tokens. Das Schreiben kann etwas mehr kosten als normale Eingabe. Das ist der Eintrittspreis.

### Meilenstein 3: den Cache treffen (5 Minuten)

Starte innerhalb von fünf Minuten `python cache_test.py b`. Die Frage ist anders, das Präfix identisch.

**Erwartetes Ergebnis:** `gelesen` entspricht nun ungefähr dem früheren Wert von `geschrieben`, `geschrieben` ist 0, `ungecacht` bleibt klein. Das ist ein Cache-Treffer: Für den langen Teil hast du nur den niedrigen Lesepreis bezahlt.

### Meilenstein 4: absichtlich brechen (5 Minuten)

Starte `python cache_test.py c`. Das setzt einen wechselnden Zeitstempel ganz nach oben.

**Erwartetes Ergebnis:** `gelesen` fällt auf 0 zurück, `geschrieben` ist wieder groß. Eine winzige Änderung am Anfang macht alles danach ungültig, weil die Übereinstimmung am Anfang liegen und zeichengenau sein muss (Präfix-Abgleich).

Die Reihenfolge entscheidet, also so baust du echte Projekte auf:

```
[ stabil ]      Systemanweisungen
[ stabil ]      Referenzdokumente
[ stabil ]      Beispiele
[ veränderlich ] die aktuelle Frage der Nutzerin oder des Nutzers
```

Weitere typische Cache-Killer: ein Name oder eine Zufalls-ID weit oben, umsortierte Beispiele oder Werkzeuge zwischen zwei Anfragen, kleine Änderungen an den Anweisungen und ein wechselnder Eintrag in der Mitte (alles nach dem ersten Unterschied wird neu berechnet).

### Meilenstein 5: den Break-even ausrechnen (5 bis 10 Minuten)

Mit den veröffentlichten Faktoren von Anthropic, Stand 2026-12-06 (Schreiben 1,25-fach bei der Standarddauer von 5 Minuten, 2-fach bei der Ein-Stunden-Option, Lesen bei den meisten Modellen 0,1-fach; die Dokumentation nennt für einige neuere Modelle niedrigere Lesefaktoren, 0,05-fach für Opus 5.5 und Sonnet 5.5, nimm also die Zeile deines Modells), ergeben sich die Kosten in Einheiten von Präfixgröße mal Basispreis der Eingabe:

| Anfragen innerhalb der Cache-Dauer (N) | Ohne Caching | Mit Caching |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

Die Formel lautet `1,25 + 0,1 x (N - 1)` unter der Annahme, dass jede Anfrage trifft. Bei einmaligen Prompts verliert Caching. Liegen Anfragen mehr als 5 Minuten auseinander, zahlt jede erneut das Schreiben, und die Ein-Stunden-Option passt womöglich besser. Rechne das mit der aktuellen Preisliste deines Anbieters nach. Andere Anbieter unterscheiden sich: Laut [OpenAI-Leitfaden zu Prompt Caching](https://developers.openai.com/api/docs/guides/prompt-caching) ist Caching für unterstützte Modelle standardmäßig aktiv und verbilligt gecachte Eingaben je nach Modell um bis zu 95 %. Googles [Gemini-Dokumentation zu Caching](https://aistudio.google.com/docs/caching) beschreibt implizites Caching (ohne Schreibaufschlag) und explizites Caching, das du selbst verwaltest.

**Erwartetes Ergebnis:** eine Zahl N, ab der sich Caching für deinen eigenen Datenverkehr lohnt.

## Es hat nicht geklappt: Checkliste

Bleibt `gelesen` bei 0, obwohl du Treffer erwartest, gehe in dieser Reihenfolge vor:

1. Liegt das Präfix über der Mindestlänge des Modells? Kurze Prompts werden stillschweigend nicht gecacht. Hänge mehr Wiederholungssätze an und probiere es erneut.
2. Vergleiche die ersten 500 Zeichen zweier Anfragen. Zeitstempel und IDs sind die üblichen Verdächtigen.
3. Ändern sich Werkzeugdefinitionen oder deren Reihenfolge zwischen den Aufrufen?
4. Ist zwischen den Aufrufen mehr als die Cache-Dauer vergangen? Führe a und b direkt nacheinander aus.
5. Sitzt der `cache_control`-Block am letzten stabilen Block, und ist der Modellname bei beiden Aufrufen gleich?
6. Bei OpenAI liest du `cached_tokens` in den Nutzungsdetails und prüfst einen stabilen `prompt_cache_key`. Schlüssel beeinflussen das Routing, garantieren aber keinen Treffer.

## Für Neugierige: Einordnung, Grenzen, Datenschutz

**Wo Caching hineinpasst.** Caching ist ein Kostenhebel unter mehreren. Kürzere Prompts sparen Tokens jeder Art, kleinere Modelle senken den Preis pro Token, [RAG](@guide:rag) vermeidet das Senden ganzer Dokumente, und Zusammenfassungen kürzen lange Chats. Ein verbreiteter Aufbau kombiniert einen gecachten System-Prompt, Retrieval für passende Dokumente und eine kurze Zusammenfassung früherer Runden. Gecachte Tokens belegen weiter das Fenster: Caching ändert, was du zahlst, nicht ob sie zählen. Mehr dazu im Leitfaden zum [Kontextfenster](@guide:context).

**Dauer und Grenzen.** Der gespeicherte Zustand ist temporär, oft nur Minuten, und wird bei Wiederverwendung aufgefrischt. Außerdem begrenzen Anbieter, wie viele Cache-Punkte du setzen darfst. Dauer und Mindestlängen ändern sich oft, lies also die aktuelle Dokumentation für dein Modell.

**Caching, das du schon nutzt.** Viele Coding-Assistenten cachen im Hintergrund, damit lange Sitzungen bezahlbar bleiben. Eine stabile Projektbeschreibung am Anfang des Kontexts hilft ihnen bei der Wiederverwendung. Wie Projektdateien und Sitzungen zusammenspielen, erklärt unser [Claude-Code-Leitfaden](@guide:claude-code).

**Sicherheit und Datenschutz.** Gecachte Inhalte sind weiterhin deine Daten. Lies die Aufbewahrungsbedingungen des Anbieters und setze nie nutzerspezifische Geheimnisse in ein gemeinsames Präfix. Gerade bei personenbezogenen Daten lohnt ein Blick in den Auftragsverarbeitungsvertrag.

**Wann dieser Rat nicht gilt:** Apps mit wenig Verkehr, Prompts unter der Mindestlänge und Anfragen, die sich über Stunden verteilen, profitieren kaum. Wer nur Chat-Apps nutzt, kann nichts davon steuern. Außerdem stammen unsere Zahlen aus veröffentlichten Faktoren und einem anschaulichen Skript. Wir haben keine Latenz gemessen, miss also selbst.

## Das Wichtigste in Kürze

- Prompt Caching verwendet die verarbeitete Form eines identischen Prompt-Anfangs wieder.
- Es senkt Kosten und Wartezeit bei wiederholten Inhalten, nicht bei einmaligen Prompts.
- Stabiles gehört nach vorn, Veränderliches ans Ende.
- Verlass dich nicht auf Preise oder Zeitlimits aus einem Artikel. Prüfe die aktuelle Dokumentation des Anbieters.
- Belege Cache-Treffer mit den Verbrauchszahlen, wie in den Meilensteinen 2 bis 4.

Mit der kostenlosen [Checkliste zu Prompt Caching](@res:caching) unten prüfst du deine eigenen Prompts, bevor du sie in Betrieb nimmst.

## Quellen

Zuletzt geprüft: 2026-12-06.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Häufige Fragen

### Verändert Prompt Caching die Antworten?

Nein. Es ändert, wie die Eingabe verarbeitet und berechnet wird, nicht, was das Modell gefragt wird. Die Qualität der Ausgabe soll davon nicht berührt werden.

### Wie lange bleibt ein gecachter Prompt erhalten?

Das hängt von Anbieter und Einstellungen ab. Viele Caches halten einige Minuten und werden bei jeder Nutzung aufgefrischt, manche Anbieter bieten längere Optionen. Genaue Werte stehen in der Dokumentation.

### Muss ich Entwicklerin oder Entwickler sein, um das zu nutzen?

Direkte Kontrolle braucht API-Zugang. Alle anderen profitieren indirekt, weil viele KI-Produkte intern cachen.

### Ist Caching dasselbe wie ein Gedächtnis des Modells?

Nein. Caching ist eine vorübergehende Leistungsoptimierung für identischen Text. Es ist keine Erinnerung an dich oder an frühere Chats.

### Was verhindert einen Cache-Treffer?

Jede Änderung im Präfix: andere Formulierung, umsortierte Inhalte, ein neuer Zeitstempel, ein anderes Modell oder eine andere Werkzeugliste. Halte den Anfang des Prompts stabil.
