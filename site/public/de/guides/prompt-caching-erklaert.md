# Prompt Caching erklärt: Weniger zahlen für Wiederholtes

> Prompt Caching erklärt: Wie Anbieter wiederholte Eingaben wiederverwenden, warum das Kosten und Wartezeit senkt und wie du Prompts dafür aufbaust.

Wenn du mit KI-APIs arbeitest oder Werkzeuge nutzt, die darauf aufbauen, ist dir vielleicht aufgefallen, dass fast jede Anfrage denselben großen Textblock wiederholt: lange Anweisungen, einen Styleguide, eine Codebase-Zusammenfassung, ein Referenzdokument. Diesen identischen Text zahlst du immer wieder neu. **Prompt Caching** ist eine Funktion, die mehrere Anbieter bieten: Der wiederkehrende Teil wird wiederverwendet statt neu berechnet, was Kosten und Wartezeit senken kann.

Dieser Artikel erklärt die Idee, ohne dass du Entwickler sein musst, und zeigt dann, was sich ändert, wenn du es bist.

## Das Problem, das Caching löst

Ein Sprachmodell liest bei jeder Anfrage seine gesamte Eingabe. Stell dir einen Support-Bot vor, dessen Anweisungen 6.000 Tokens lang sind, gefolgt von einer Kundenfrage mit 50 Tokens. Ohne Caching verarbeitet das Modell bei jeder der tausend täglichen Fragen rund 6.050 Tokens, und 99 Prozent davon sind jedes Mal identisch.

Diese Wiederholung kostet Geld, weil die Eingabe pro [Token](https://aistepguide.com/de/guides/was-sind-tokens-ki/) abgerechnet wird, und sie kostet Zeit, weil lange Eingaben länger zur Verarbeitung brauchen als kurze.

## Was Prompt Caching wirklich macht

Wenn der Anbieter deinen Prompt verarbeitet, baut er eine interne Repräsentation dieses Textes auf. Mit Caching kann er diesen **verarbeiteten Zustand für den Anfang deines Prompts** für kurze Zeit speichern. Beginnt deine nächste Anfrage mit exakt demselben Text, lädt der Anbieter den gespeicherten Zustand, statt ihn neu zu berechnen, und verarbeitet nur den neuen Teil.

Die wichtigsten Punkte:

- Die Übereinstimmung muss am **Anfang** des Prompts liegen und **identisch** sein, Zeichen für Zeichen. Man nennt das einen Präfix-Treffer.
- Der gespeicherte Zustand ist temporär. Anbieter halten ihn begrenzte Zeit vor, oft einige Minuten, und verlängern diese Zeit bei erneuter Nutzung. Die genauen Zeiten unterscheiden sich und sind teils konfigurierbar, lies also die Dokumentation.
- Du bekommst dieselbe Art von Antwort wie ohne Caching. Caching optimiert nur, wie die Eingabe verarbeitet wird, am Verhalten des Modells ändert es nichts.

## Wie die Preise typischerweise funktionieren

Preisdetails ändern sich, verstehe das hier also als Muster und prüfe Zahlen auf der Preisseite deines Anbieters.

- Die [Prompt-Caching-Dokumentation von Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) beschreibt einen **Aufschlag fürs Schreiben** eines Präfixes (das 1,25-Fache des Basis-Eingabepreises bei der Standardlebensdauer von 5 Minuten, das 2-Fache bei der Option mit 1 Stunde) und einen **deutlich niedrigeren Preis fürs Lesen** (standardmäßig das 0,1-Fache, bei manchen Modellen weniger). Stand der Prüfung: 2026-12-02.
- Der [Prompt-Caching-Leitfaden von OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) nennt Caching bei unterstützten Modellen standardmäßig aktiv und rabattiert gecachte Eingabe je nach Modell um bis zu 95 Prozent.
- Die [Caching-Dokumentation zu Gemini](https://aistudio.google.com/docs/caching) unterscheidet implizites Caching (standardmäßig an, ohne Schreibaufschlag) und explizites Caching, das du selbst verwaltest, jeweils mit vergünstigten Preisen für Treffer.

Weil das Schreiben etwas mehr kosten kann, lohnt sich Caching, wenn dasselbe Präfix innerhalb der Cache-Lebensdauer mehrfach genutzt wird. Für einen Prompt, den du nur einmal sendest, bringt es nichts.

## Wann sich Caching lohnt

Gute Kandidaten:

1. **Lange System-Prompts**, die für alle Nutzer gelten, etwa Richtlinien, Tonalitätsvorgaben und Tool-Beschreibungen.
2. **Referenzdokumente**, zu denen viele Fragen gestellt werden: ein Handbuch, ein Vertrag, eine Studie.
3. **Few-Shot-Beispiele**, also Beispieleingaben und -ausgaben, die ein Format vermitteln.
4. **Mehrstufige Unterhaltungen und Agenten**, bei denen der frühere Teil der Unterhaltung in jeder Runde wiederholt wird.
5. **Große Codebasen oder Wissensdatenbanken**, die einem Coding-Assistenten als Kontext dienen.

Schlechte Kandidaten: kurze Prompts, Prompts, die sich bei jeder Anfrage komplett ändern, und einmalige Aufgaben.

## So baust du Prompts fürs Caching auf

Da nur ein identisches **Präfix** wiederverwendet werden kann, kommt es auf die Reihenfolge an.

**Stabiler Inhalt zuerst, veränderlicher Inhalt zuletzt.**

```
[ stabil ] System-Anweisungen
[ stabil ] Referenzdokumente
[ stabil ] Beispiele
[ veränderlich ] die aktuelle Frage des Nutzers
```

Typische Fehler, die den Cache zerstören:

- Ein Zeitstempel, Nutzername oder eine Zufalls-ID ganz oben im Prompt.
- Beispiele oder Tools werden zwischen Anfragen umsortiert.
- Winzige Änderungen an den Anweisungen verändern das Präfix und erzeugen einen neuen Cache-Eintrag.
- Ein sich änderndes Element mitten im Text, in der Erwartung, dass der Rest danach wiederverwendet wird. Alles nach dem ersten Unterschied wird neu berechnet.

## Mindestlänge und weitere Grenzen

Anbieter verlangen meist eine Mindestlänge, bevor Caching greift, und diese unterscheidet sich je nach Anbieter und Modell. Sehr kurze Prompts werden schlicht nicht gecacht. Außerdem begrenzen Anbieter, wie viele getrennte Cache-Punkte du markieren darfst und wie lange Einträge leben. Prüfe immer die aktuelle Dokumentation für dein Modell, denn diese Details werden oft aktualisiert.

## Caching in Tools, die du schon nutzt

Um zu profitieren, musst du keine API aufrufen. Viele Coding-Assistenten und chatbasierte Tools nutzen Caching im Hintergrund, damit lange Unterhaltungen und große Projektkontexte bezahlbar und flott bleiben. Auch dann zählen deine Gewohnheiten: Eine stabile Projektbeschreibung am Anfang deines Kontexts und möglichst wenige unnötige Änderungen daran helfen diesen Systemen, schon Verarbeitetes wiederzuverwenden. Wenn du einen Assistenten wie Claude Code nutzt, erklärt unsere [Anleitung für Einsteiger](https://aistepguide.com/de/guides/claude-code-anleitung-fuer-anfaenger/), wie Projektdateien und Sitzungen dazu passen.

## Caching im Vergleich zu anderen Sparmaßnahmen

| Technik | Was sie spart | Nachteil |
| --- | --- | --- |
| Prompt Caching | Kosten und Zeit bei wiederholter Eingabe | Braucht stabile Präfixe, temporärer Speicher |
| Kürzere Prompts | Tokens jeder Art | Weniger Details für das Modell |
| Kleinere Modelle | Preis pro Token | Kann bei schweren Aufgaben die Qualität senken |
| [RAG](https://aistepguide.com/de/guides/rag-fuer-einsteiger/) | Ganze Dokumente müssen nicht gesendet werden | Braucht ein Retrieval-Setup |
| Verlauf zusammenfassen | Tokens in langen Chats | Einige Details gehen verloren |

Diese Ansätze lassen sich gut kombinieren. Ein verbreitetes Design besteht aus einem gecachten System-Prompt (wie du ihn sauber formulierst, steht in unseren [Prompt-Gewohnheiten](https://aistepguide.com/de/guides/bessere-prompts-schreiben/)), Retrieval für die passenden Dokumente und einer kurzen Zusammenfassung früherer Runden.

## So prüfst du, ob es funktioniert

Bei API-Nutzung liest du die Nutzungsangaben, die mit jeder Antwort zurückkommen. Die Anbieter melden, wie viele Eingabe-Tokens in den Cache geschrieben, aus dem Cache gelesen und normal verarbeitet wurden. Bleibt die Zahl der Lesezugriffe bei null, obwohl du Treffer erwartest, ändert sich dein Präfix wahrscheinlich zwischen den Anfragen, oder der Prompt ist kürzer als das Minimum.

## Ein Rechenbeispiel zum Einstieg

Bleiben wir beim Support-Bot aus dem ersten Abschnitt. Seine Anweisungen und Referenztexte umfassen 6.000 Tokens, jede Kundenfrage kommt mit 50 Tokens dazu. Ohne Caching rechnest du bei tausend Fragen pro Tag mit rund sechs Millionen verarbeiteten Eingabe-Tokens. Mit Caching wird das Präfix von 6.000 Tokens nur gelegentlich neu geschrieben und ansonsten aus dem Cache gelesen, zu einem Bruchteil des normalen Eingabepreises. Wie groß die Ersparnis tatsächlich ausfällt, hängt von Anbieter, Modell, Cache-Lebensdauer und der Häufigkeit deiner Anfragen ab, rechne deshalb mit den aktuellen Preisen deines Anbieters nach.

Wichtig ist auch das Nutzungsmuster. Kommen die Anfragen über den Tag verteilt in großem Abstand, kann der Cache zwischendurch ablaufen, und du zahlst öfter den Schreibpreis. Bei einem stetigen Strom von Anfragen dagegen bleibt der Eintrag warm. Wer das Verhalten verstehen will, beobachtet die Nutzungsangaben über einige Stunden und vergleicht, wie viele Tokens gelesen und wie viele neu geschrieben wurden.

## Go deeper: Break-even, Beispielcode und Fehlersuche

**Break-even-Rechnung.** Annahmen: Anthropic-Standardcache mit 5 Minuten, Schreiben 1,25-fach, Lesen 0,1-fach des Basis-Eingabepreises (manche Modelle lesen günstiger), ein Präfix von P Tokens, N Anfragen innerhalb der Cache-Lebensdauer, jede Anfrage trifft. Kosten in Einheiten von P x Basispreis: ohne Caching N, mit Caching 1,25 + 0,1 x (N - 1). Bei N = 2 sind das 1,35 gegen 2. Bei N = 10 sind es 2,15 gegen 10. Bei N = 1 kostet Caching 1,25 statt 1, verliert also. Kommen die Anfragen mehr als 5 Minuten auseinander, zahlt jede erneut den Schreibaufschlag, dann passt eher die 1-Stunden-Option (Schreiben 2-fach). Rechne das mit der aktuellen Preisliste deines Anbieters nach.

**Beispiel zum Kopieren (Anthropic Messages API, Python-SDK; Modellnamen und Versionen in der aktuellen Doku prüfen).**

```python
import anthropic

client = anthropic.Anthropic()  # liest ANTHROPIC_API_KEY aus der Umgebung
resp = client.messages.create(
    model="MODEL_ID_HERE",  # Platzhalter: nimm ein aktuelles Modell
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STABLE_INSTRUCTIONS,           # dein stabiles Präfix
        "cache_control": {"type": "ephemeral"},     # Breakpoint nach diesem Block
    }],
    messages=[{"role": "user", "content": "Hier steht die wechselnde Frage"}],
)
print(resp.usage.cache_creation_input_tokens, resp.usage.cache_read_input_tokens, resp.usage.input_tokens)
```

Führe das zweimal innerhalb von fünf Minuten aus. Der erste Aufruf sollte Tokens für das Anlegen des Caches melden, der zweite Tokens für das Lesen. Laut Dokumentation ergibt sich die gesamte Eingabe aus gelesenen, angelegten und nicht gecachten Tokens.

**Checkliste, wenn die Treffer bei null bleiben:**

1. Liegt das Präfix über der Mindestlänge des Modells? Anthropic nennt je nach Modell Minima zwischen 512 und 4.096 Tokens, kürzere Prompts werden stillschweigend ohne Caching verarbeitet.
2. Vergleiche die ersten 500 Zeichen zweier Anfragen. Zeitstempel und IDs sind der übliche Verdächtige.
3. Ändern sich Tool-Definitionen oder ihre Reihenfolge?
4. Ist zwischen den Aufrufen mehr als die Cache-Lebensdauer vergangen?
5. Bei OpenAI liest du `cached_tokens` in den Nutzungsdetails und kannst einen stabilen `prompt_cache_key` erwägen. Der Key beeinflusst das Routing, garantiert aber keinen Treffer.

**Sicherheit und Datenschutz.** Gecachte Inhalte bleiben deine Daten, in Deutschland also auch ein Thema für die DSGVO. Lies die Aufbewahrungsbedingungen des Anbieters und lege nie nutzerspezifische Geheimnisse in ein gemeinsames Präfix.

**Wann dieser Rat NICHT gilt.** Apps mit wenig Verkehr, Prompts unter dem Minimum und Anfragen, die sich über viele Stunden dünn verteilen, profitieren kaum. Wer nur eine Chat-App nutzt, hat darauf ohnehin keinen Einfluss. Wo gecachte Tokens im Verhältnis zum Fenster stehen, erklärt unser Artikel zum [Kontextfenster](https://aistepguide.com/de/guides/kontextfenster-erklaert/).

## Das Wichtigste auf einen Blick

- Prompt Caching verwendet die verarbeitete Form eines identischen Prompt-Präfixes wieder.
- Es senkt Kosten und Latenz bei wiederholten Inhalten, nicht bei einmaligen Prompts.
- Stabiler Inhalt kommt zuerst, veränderlicher zuletzt.
- Verlass dich nicht auf Preise oder Zeitlimits aus einem Artikel. Prüfe die aktuelle Dokumentation des Anbieters.
- Kontrolliere in den Nutzungsberichten, ob Cache-Treffer wirklich zustande kommen.

Hol dir unten die kostenlose [Checkliste zum Prompt Caching](https://aistepguide.com/de/resources/checkliste-prompt-caching/), um deine eigenen Prompts vor dem Start zu prüfen.

**Quellen (geprüft am 2026-12-02)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Häufige Fragen

### Verändert Prompt Caching die Antworten, die ich bekomme?

Nein. Es ändert, wie die Eingabe verarbeitet und abgerechnet wird, nicht, was das Modell gefragt wird. Die Antwortqualität soll nicht beeinflusst werden.

### Wie lange bleibt ein gecachter Prompt erhalten?

Das hängt vom Anbieter und den Einstellungen ab. Viele Caches halten einige Minuten und werden bei jeder Nutzung verlängert, manche Anbieter bieten längere Optionen. Genaue Werte stehen in der Dokumentation.

### Muss ich Entwickler sein, um es zu nutzen?

Direkte Kontrolle setzt API-Zugang voraus. Auch Nicht-Entwickler profitieren indirekt, weil viele KI-Produkte intern Caching einsetzen.

### Ist Caching dasselbe wie „das Modell erinnert sich an mich“?

Nein. Caching ist eine temporäre Leistungsoptimierung für identischen Text. Es ist kein Gedächtnis über dich oder deine früheren Chats.

### Was verhindert einen Cache-Treffer?

Jede Änderung im Präfix: andere Formulierung, umsortierte Inhalte, ein neuer Zeitstempel oder ein anderes Modell oder eine andere Tool-Liste. Halte den Anfang des Prompts stabil.

---
AI Step Guide · https://aistepguide.com/de/guides/prompt-caching-erklaert/
