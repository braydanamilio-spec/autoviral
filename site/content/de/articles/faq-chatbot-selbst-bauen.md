---
title: Einfachen FAQ-Chatbot für einen Shop bauen, mit Übergabe
seo_title: FAQ-Chatbot selbst bauen: einfach für deinen Shop
description: Baue einen einfachen FAQ-Chatbot in reinem Python für Shop oder Website: freigegebene Antworten, klare Übergabe an Menschen, Tests und ehrliche Grenzen.
tags: Chatbot|Kleinunternehmen|Python
tagkeys: chatbot|small-business|python
flow: Fragen sammeln>Übergabe festlegen>Code ausführen>Absichtlich brechen>Veröffentlichen
glance: Braucht=nur die Python-Standardbibliothek|Antwortet=nur mit freigegebenem Text|Bei Unsicherheit=nachfragen oder übergeben
anchors: FAQ Chatbot|einfacher Chatbot für Website|Kundenservice-Chatbot für kleine Läden|Chatbot Übergabe an Mensch
level: Einsteiger
value: Ein lauffähiger Matcher mit Tests, inklusive Gleichstand- und Übergabefällen, plus eine ehrliche Darstellung, wo das Keyword-Matching versagt.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T09:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Eine Kundin schreibt nachts und fragt, ob du versendest, und bis zum Morgen antwortet niemand. Für einen kleinen Shop kann ein einfacher **FAQ-Chatbot** das abdecken: Er hält eine kurze Liste freigegebener Antworten, ordnet die Frage einer davon zu und reicht alles andere an einen Menschen weiter. Er braucht kein Sprachmodell, und er kann keine Rückgaberegel erfinden, weil er nur Text wiederholt, den du geschrieben hast.

Unten baust du einen in reinem Python, testest ihn und entscheidest, wie du ihn vor Kunden stellst.

## Wähle die Art von Bot

| Art | So antwortet er | Hauptrisiko |
| --- | --- | --- |
| Menü-Buttons | Kunde tippt eine Auswahl an | Kann keinen Freitext verarbeiten |
| Keyword-Matcher (dieses Projekt) | Findet die nächstliegende freigegebene Antwort | Missversteht ungewöhnliche Formulierungen |
| Sprachmodell über deine Dokumente | Schreibt einen neuen Satz | Kann Dinge behaupten, die nicht stimmen |

Beginne mit der einfachsten Art, die deine häufigen Fragen abdeckt. Fügst du später ein Modell hinzu, lies zuerst, [warum KI Dinge erfindet](@guide:hallucination).

## Schritt 1: echte Fragen sammeln

Sieh dir Nachrichten an, die du verwenden darfst, und gruppiere sie. Entferne Namen, Telefonnummern und Adressen. Öffnungszeiten, Lieferung, Rückgabe und Zahlung sind typische Gruppen, aber nimm, was deine eigenen Kunden fragen.

Schreib für jede Gruppe eine Antwort, die der Inhaber freigibt. Halte sie kurz und nenne die Fakten darin. Alles, was sich oft ändert, wie Lagerbestand oder Bestellstatus, sollte keine feste Antwort sein.

## Schritt 2: entscheiden, was an einen Menschen geht

Schreib diese Liste vor jedem Code:

- Streit um Geld und Erstattungen;
- beschädigte oder fehlende Ware;
- Ärger oder Beschwerden;
- alles rund um Gesundheit, Sicherheit oder Rechtliches;
- ein Kunde, der nach einem Menschen fragt;
- jede Frage, die der Bot nicht eindeutig zuordnen kann.

Die Übergabe muss jemanden erreichen. Sag, wann mit einer Antwort zu rechnen ist, und kontrolliere die Warteschlange.

## Schritt 3: den Code ausführen

Speichere dies als `faq_bot.py` und führe `python3 faq_bot.py` aus. Es nutzt nur die Standardbibliothek. Der Shop und seine Regeln sind erfunden.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

Die Funktion `words` wandelt die Nachricht in Kleinbuchstaben um und entfernt Akzentzeichen mit Pythons Modul [`unicodedata`](https://docs.python.org/3/library/unicodedata.html). `reply` sucht zuerst nach Übergabewörtern. Andernfalls zählt es gemeinsame Keywords und antwortet nur, wenn ein Thema gewinnt. Ein Gleichstand oder null Treffer ergibt „unsure“. In diesem Skript sendet „unsure“ nur eine Nachricht, deine echte Version sollte das Gespräch also zusätzlich in die Warteschlange des Personals stellen. Übergabewörter passen nur exakt: „refunds“ passt nicht zu „refund“, bis du es ergänzt.

## Schritt 4: absichtlich zum Scheitern bringen

Die acht Tests zeigen nur, dass sich diese acht Nachrichten wie erwartet verhalten. Sie sagen nichts darüber, wie oft der Bot bei echten Kunden richtig liegt. Probiere Tippfehler, zwei Fragen in einer Nachricht, Umgangssprache und Verneinungen wie „I do not want to return it“. Letztere bekommt trotzdem die Rückgabe-Antwort, weil das Zählen von Wörtern die Bedeutung ignoriert.

Jedes Mal, wenn du einen Fehlgriff findest, füge die Nachricht zu `TESTS` hinzu und ändere dann die Keywords, bis wieder alle Tests bestehen. Das ist dieselbe Gewohnheit wie bei [einem kleinen Evaluationsset](@guide:llm-eval). Sieh dir nicht zugeordnete Nachrichten regelmäßig an: Sie zeigen, welche Antworten fehlen.

Widerstehe der Versuchung, sehr häufige Wörter wie „the“ oder „you“ als Keywords aufzunehmen. Sie erhöhen die Punktzahl für das falsche Thema.

## Schritt 5: vor Kunden stellen

Das Skript hat kein Chatfenster. Übliche Wege sind die Funktionen für automatische Antworten der Plattform, auf der Kunden dir ohnehin schreiben, ein Chat-Widget-Dienst oder ein eigener kleiner Webdienst, der `reply` aufruft. Prüfe vor dem Anbinden, was deine Plattform erlaubt und was ihre Regeln sagen. Wenn du es selbst verdrahtest, solltest du als Nächstes lernen, [was eine API ist](@guide:what-is-api) und wie man [Webhooks prüft](@guide:webhook).

Welchen Weg du auch wählst:

- sag zu Beginn, dass dies ein automatischer Assistent ist;
- biete einen sichtbaren Weg zu einem Menschen;
- frag im Chat nicht nach Passwörtern, Kartennummern oder Ausweisdokumenten;
- speichere nur die Nachrichten, die du brauchst, und begrenze, wer sie lesen kann.

Zur Offenlegung sagt [Artikel 50 des EU AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50), dass Anbieter KI-Systeme, die direkt mit Menschen interagieren, so gestalten müssen, dass diese Personen darüber informiert werden, dass sie es mit einem KI-System zu tun haben, es sei denn, das ist offensichtlich. Ob ein regelbasierter Matcher als KI-System gilt und welche Regeln dort gelten, wo du verkaufst, sind Fragen, die dieser Leitfaden nicht beantwortet. Kunden zu sagen, dass er automatisiert ist, ist ohnehin eine vernünftige Voreinstellung, und dies ist keine Rechtsberatung.

## Falls du später ein Sprachmodell hinzufügst

Ein Modell geht besser mit unterschiedlichen Formulierungen um, bringt aber neue Fehlerarten mit. Anthropics Leitfaden zum [Reduzieren von Halluzinationen](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) schlägt vor, dem Modell ausdrücklich zu erlauben zu sagen, dass es etwas nicht weiß. OWASP beschreibt [Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), bei der Eingaben das Verhalten des Modells auf unbeabsichtigte Weise ändern, und sagt, es sei unklar, ob es eine narrensichere Vorbeugung gibt. Zu den Gegenmaßnahmen gehören, die Rechte des Modells zu begrenzen und bei riskanten Aktionen eine menschliche Freigabe zu verlangen.

Ein vorsichtiger Entwurf behält deine freigegebenen Antworten als einzige Quelle, lässt das Modell zwischen ihnen wählen statt frei zu schreiben und erlaubt ihm nie, Erstattungen auszulösen oder Bestellungen zu ändern. Mehr dazu unter [Prompt Injection begrenzen](@guide:prompt-injection).

## Zur Vertiefung

Ein Abgleich nach Bedeutung statt nach exakten Wörtern ist mit [Embeddings](@guide:embeddings) möglich. Das Antworten aus längeren Dokumenten führt zu [Retrieval, Schritt für Schritt gebaut](@guide:rag-hands-on-tutorial). Prüfe vor beidem, ob die einfache Version wirklich versagt: Das Protokoll der nicht zugeordneten Nachrichten sagt es dir. Wo KI einem Shop sonst helfen kann, steht in [KI-Tools für kleine Unternehmen](@guide:ai-for-small-business).

## Halte ihn korrekt

Mach eine Person für die Antworten verantwortlich. Wenn sich eine Preisregel, ein Lieferpartner oder ein Feiertagsplan ändert, aktualisiere den Bot am selben Tag und führe die Tests erneut aus. Eine falsche automatische Antwort kann teurer sein als eine späte. Halte einen einfachen Weg bereit, den Bot abzuschalten.

## Häufige Fragen

### Muss ich für ein KI-Modell bezahlen?

Für diese Version nicht. Der Matcher läuft ohne Modell und ohne Netzwerk. Hosting- und Chatplattformen haben eigene Bedingungen.

### Kann er den Bestellstatus prüfen?

So wie geschrieben nicht. Dafür braucht es eine Verbindung zu deinem Bestellsystem und eine Möglichkeit zu bestätigen, wer fragt, übergib das also zunächst an einen Menschen.

### Mit wie vielen Antworten sollte er starten?

Nur mit den Fragen, die du oft bekommst und jedes Mal gleich beantworten kannst. Eine kurze, richtige Liste ist leichter zu pflegen.

### Was, wenn zwei Themen passen?

Der Code antwortet, dass er unsicher ist, und nennt die Themen. Zwischen zwei Antworten zu raten ist schlechter, als nachzufragen.
