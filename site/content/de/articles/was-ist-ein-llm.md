---
id: llm-explained
title: Was ist ein LLM? Große Sprachmodelle einfach erklärt
description: Was ist ein LLM? Verständlich erklärt, wie ein großes Sprachmodell das nächste Token vorhersagt, aus Text lernt und trotzdem Aufsätze und Code schreibt.
date: 2026-12-31
publish_at: 2026-12-31T09:00
order: 113
category: basics
tags: Was ist ein LLM|große Sprachmodelle|Wie KI funktioniert
tagkeys: llm|language-models|how-ai-works
flow: Text wird zu Tokens>Modell sagt nächstes Token voraus>Viele Male wiederholen>Training formt die Vermutungen>Werkzeuge und Prüfungen
glance: Kerntrick=Das nächste Token vorhersagen|Gelernt aus=Riesigen Textmengen|Hauptgrenze=Flüssig ist nicht gleich wahr
anchors: was ist ein LLM|großes Sprachmodell|LLM erklärt|wie funktionieren LLMs|große Sprachmodelle
sources: Vaswani et al., Attention Is All You Need (arXiv)|https://arxiv.org/abs/1706.03762;;Ouyang et al., Training language models to follow instructions with human feedback (arXiv)|https://arxiv.org/abs/2203.02155;;Google for Developers: Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Anthropic: Best Practices für Prompts|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: tokens, context, hallucination, prompts
level: Einsteiger
verified: 2026-12-02
value: Eine lauffähige Demo zu Temperatur und Softmax in 15 Zeilen, die das Sampling des nächsten Tokens greifbar macht, plus eine Entscheidungstabelle, wann LLM, Suchmaschine oder normaler Code das richtige Werkzeug ist.
format: explainer-deep
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Wenn ein großes Sprachmodell nur das nächste Wort rät, wie kann es dann einen ganzen Aufsatz schreiben? Die ehrliche Antwort: „Das nächste Wort raten“ ist eine viel reichhaltigere Aufgabe, als es klingt. Diese Anleitung erklärt, **was ein LLM ist**, indem sie die Maschine Schicht für Schicht zerlegt. Ein LLM (Large Language Model, großes Sprachmodell) ist die Technik hinter ChatGPT, Claude, Gemini und vielen anderen Assistenten. Mathe brauchst du nicht, aber wir gehen bis hinunter zu einer lauffähigen Demo.

## Eine Analogie: Autovervollständigung, die eine Bibliothek gelesen hat

Stell dir die Vorschlagsleiste über der Tastatur deines Handys vor. Nach „see you“ bietet sie drei Wörter an. Nun stell dir eine Version vor, die nicht an deinen Nachrichten trainiert wurde, sondern an einer enormen Sammlung von Büchern, Artikeln, Code und Gesprächen, und die darauf trainiert ist, Anweisungen zu befolgen, statt nur Sätze fortzusetzen. Gibst du ihr „The cat sat on the“, bevorzugt sie „mat“ oder „floor“. Gibst du ihr einen Absatz und bittest sie weiterzumachen, wählt sie immer wieder das nächste Stück.

Die Analogie hat Grenzen, und wir markieren sie unterwegs. Eine Handytastatur schaut auf die letzten ein oder zwei Wörter. Ein LLM schaut auf alles, was bisher im Gespräch steht. Aus diesem Unterschied entsteht der Aufsatz.

## Die ganze Maschine in einem Diagramm

```text
dein Text
   |
   v
[ 1. Tokenizer ]    "The cat sat" -> [The][ cat][ sat]  -> Zahlen
   |
   v
[ 2. Transformer ]  viele Schichten; Attention entscheidet, welche
   |                früheren Tokens für das nächste zählen
   v
[ 3. Scores ]       ein Wert je möglichem nächsten Token
   |
   v
[ 4. Sampling ]     Softmax -> Wahrscheinlichkeiten -> eines wählen (Temperatur)
   |
   v
neues Token --> an den Text anhängen --> zurück zu Schritt 1 (wiederholen)
```

Jede Antwort ist diese Schleife, viele Male durchlaufen. Das Training legt die Zahlen in Schritt 2 fest. Alles andere ist Buchhaltung.

## Zur Vertiefung: das Innenleben, Schicht für Schicht

### Tokens: Was das Modell tatsächlich liest

Modelle lesen Wörter nicht so wie du. Text wird in **Tokens** zerschnitten: mal ein ganzes Wort, mal ein Wortteil, ein Satzzeichen oder ein Leerzeichen. Jedes Token wird zu einer Liste von Zahlen. Limits, Geschwindigkeit und Abrechnung werden meist in Tokens gezählt, nicht in Wörtern. Unsere Anleitung dazu, [was Tokens sind](@guide:tokens), enthält Beispiele, und der kostenlose [Token-Spickzettel](@res:tokens) hilft dir, Kosten und Limits abzuschätzen.

### Attention: Wie „er“ sein Nomen findet

Die zentrale Erfindung ist der **Transformer**, vorgestellt 2017 in der Arbeit [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Sein Attention-Mechanismus lässt das Modell gewichten, welche früheren Tokens für das nächste am wichtigsten sind. In „Der Pokal passte nicht in den Koffer, weil er zu groß war“ hilft Attention, „er“ mit „Pokal“ zu verbinden und nicht mit „Koffer“. Viele solcher Schichten übereinander lassen das Modell den Faden eines Aufsatzes über Absätze hinweg halten. Genau diesen Teil kann die Analogie mit der Handytastatur nicht erklären.

### Training: Woher die Zahlen kommen

Das Training läuft in Stufen, und die Details unterscheiden sich von Firma zu Firma.

| Stufe | Was passiert | Wirkung |
| --- | --- | --- |
| Vortraining | Liest eine sehr große Textmenge und lernt, nächste Tokens vorherzusagen | Sprachfertigkeit, breites Wissen |
| Instruction Tuning | Training an Beispielen aus Fragen und guten Antworten | Befolgt Bitten, statt nur Text fortzusetzen |
| Feedback-Training | Menschliches oder automatisches Feedback ordnet Antworten; das Modell wird zu den bevorzugten gelenkt | Hilfreicher, sicherer, besser formatiert |
| Bewertung | Teams testen auf Fehler, Verzerrungen und Missbrauch | Korrekturen und neue Versionen |

Die Arbeit über [das Training von Sprachmodellen, Anweisungen mit menschlichem Feedback zu befolgen](https://arxiv.org/abs/2203.02155), beschreibt einen einflussreichen Weg für die Feedback-Stufe. Googles kostenloser [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) ist ein strukturierter nächster Schritt.

### Warum ein Aufsatz entsteht

Um über Milliarden Sätze hinweg das nächste Token gut vorherzusagen, muss ein Modell Grammatik und Stil aufschnappen, außerdem gängige Fakten, den Aufbau von Argumenten und die Formatierung von Code. Ein Aufsatz wird nicht geplant wie ein menschlicher Entwurf. Er entsteht aus Tausenden gut informierten Entscheidungen für das nächste Token, jede abhängig von allem davor. Das erklärt auch, warum ein Modell einen Satz selbstsicher beginnen und sich dann in eine Ecke argumentieren kann: Beim Schreiben des Anfangs kennt es nicht immer das Ende.

## Sieh dir das Sampling selbst an

Das Modell gibt für jedes mögliche nächste Token einen Wert (ein Logit) aus. Eine Softmax-Funktion macht aus den Werten Wahrscheinlichkeiten, und die Temperatur skaliert sie um, bevor ein Token gewählt wird. Das Folgende läuft mit jedem Python 3. Die Werte sind zur Veranschaulichung erfunden und stammen nicht aus einem echten Modell:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # Maximum abziehen für numerische Stabilität
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["mat", "floor", "sofa", "democracy"]
logits = [4.0, 3.0, 2.5, -2.0]          # erfundene Werte
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

Bei Temperatur 0,2 bekommt „mat“ etwa 0,99; bei 2,0 fällt der Wert auf etwa 0,47, und unwahrscheinliche Wörter gewinnen Anteile. Niedrige Temperatur macht die Ausgabe gleichmäßiger, hohe Temperatur abwechslungsreicher. Selbst bei sehr niedrigen Einstellungen sind gehostete Modelle oft nicht perfekt reproduzierbar, baue also keinen Test, der zweimal identischen Text braucht. Unsere [Anleitung zu Prompts](@guide:prompts) zeigt, wie du mit diesen Einstellungen experimentierst, und [Anthropics Best Practices für Prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) behandeln die Seite der Anweisungen.

## Wo die Analogie bricht: Grenzen und das richtige Werkzeug

**Was ein LLM nicht ist.** Es ist keine Suchmaschine: Ohne Anbindung an eine Such- oder Dokumentenfunktion erzeugt es Text aus Mustern, statt nachzuschlagen. Es ist keine Faktendatenbank: Es speichert statistische Muster und kann daher Details vermischen oder erfinden. Und seine Sprachgewandtheit ist eine Eigenschaft des Schreibens, keine Garantie für Richtigkeit.

**Warum es Dinge erfindet.** Das Ziel ist eine plausible Fortsetzung. Fehlt verlässliche Information, kann der plausibelste Text falsch sein. Das passiert eher bei wenig bekannten Fakten, jüngsten Ereignissen, wörtlichen Zitaten, Zahlen und Quellenangaben. Siehe [KI-Halluzinationen](@guide:hallucination).

**Das Gedächtnis ist das Kontextfenster.** Das Modell „sieht“ nur die Tokens in seinem Fenster: deine Nachrichten, seine Antworten und alle Dateien oder Werkzeugergebnisse. Es trägt keine verborgene Erinnerung an frühere Chats mit sich, sofern keine Gedächtnisfunktion eingeschaltet ist. Siehe die [Anleitung zum Kontextfenster](@guide:context).

**Kosten und Wissensgrenzen.** Im üblichen Transformer-Aufbau wächst der Aufwand für Attention schneller als linear mit der Eingabelänge. Das ist ein Grund, warum lange Eingaben mehr kosten und langsamer laufen. Anbieter rechnen nach Tokens ab und veröffentlichen aktuelle Preise. Außerdem weiß das Modell nichts nach dem Ende seiner Trainingsdaten, sofern kein Werkzeug es liefert.

| Aufgabe | Am besten geeignet | Warum |
| --- | --- | --- |
| Gelieferten Text entwerfen, umformulieren, zusammenfassen | LLM | Sprache ist seine Stärke |
| Eine aktuelle Tatsache nachschlagen | Suchmaschine oder LLM mit Suche | Braucht frische, zitierfähige Quellen |
| Exakte Rechnung, Datumsangaben, Zählungen | Code oder Taschenrechner | Deterministisch und prüfbar |
| Antworten aus deinen Dokumenten | LLM plus Retrieval | Gibt ihm den richtigen Text zum Lesen |

Aus dem Mechanismus folgen praktische Gewohnheiten: Sei konkret (siehe [bessere Prompts schreiben](@guide:prompts) und die [Prompt-Engineering-Anleitung](@guide:prompt-engineering-guide)), liefere Quelltext mit, wenn Fakten zählen, prüfe Namen, Zahlen, Daten und Zitate, und behandle die erste Antwort als Entwurf. Unsere Liste der besten kostenlosen KI-Tools zeigt, wie sich Assistenten unterscheiden.

**Wann das NICHT gilt.** Das Bild vom „Vorhersagen des nächsten Tokens“ trifft den Kernmechanismus, aber echte Produkte ergänzen Trainingsstufen, Werkzeuge, Suche und manchmal zusätzliche Denkschritte. Für solche Systeme untertreibt „es rät nur das nächste Wort“, was das ganze Produkt leistet, während „es versteht“ übertreibt. Modellgrößen werden oft nicht veröffentlicht, sei also skeptisch gegenüber jeder einzelnen Parameterzahl, die zitiert wird.

## Mit Tokens üben

Am schnellsten spürst du, wie ein LLM arbeitet, wenn du dir Tokens und Kontext in der Praxis ansiehst. Öffne unseren kostenlosen [Token-Spickzettel](@res:tokens), probiere einen eigenen Prompt aus und beobachte, wie eine längere Nachricht mehr vom Fenster belegt. Hast du das einmal gesehen, ist die Vorhersage des nächsten Tokens keine Abstraktion mehr.

## Das Wichtigste in Kürze

- Ein LLM ist ein großes Sprachmodell, das darauf trainiert ist, das nächste Token in Text vorherzusagen.
- Attention über frühere Tokens, in einer Schleife wiederholt, macht aus Vorhersage Aufsätze, Code und Gespräche.
- Das Training verbindet das Lesen großer Textmengen mit Anweisungsbeispielen und Feedback.
- Es ist weder Suchmaschine noch Datenbank, und flüssiger Text kann trotzdem falsch sein.
- Gib Kontext und Quelltext mit und prüfe wichtige Details.

## Häufige Fragen

### Was ist ein LLM, einfach gesagt?

Ein LLM ist ein Computerprogramm, das an einer riesigen Textmenge trainiert wurde, vorherzusagen, was in einem Satz als Nächstes kommt. Indem es das viele Male tut, kann es Fragen beantworten, zusammenfassen, übersetzen und schreiben. Es schlägt keine Antworten nach, sofern es nicht mit Werkzeugen verbunden ist.

### Ist ChatGPT ein LLM?

ChatGPT ist ein Chat-Produkt, das auf großen Sprachmodellen aufbaut. Das Modell ist der Motor; die App ergänzt die Chat-Oberfläche, Sicherheitsregeln und manchmal Werkzeuge wie Suche oder das Lesen von Dateien. Claude und Gemini funktionieren ähnlich.

### Wie lernen LLMs?

Zuerst lernen sie Sprachmuster, indem sie Text aus sehr großen Datensätzen vorhersagen. Danach werden sie mit Beispielen guter Antworten und mit Feedback abgestimmt, damit sie Anweisungen folgen und sich hilfreicher verhalten. Die Firmen unterscheiden sich in den Methoden und veröffentlichen selten alle Details.

### Warum liegen LLMs bei Fakten falsch?

Sie erzeugen plausiblen Text, statt geprüfte Fakten abzurufen. Ist Information selten, fehlend oder mehrdeutig, kann die plausibelste Fortsetzung falsch sein. Gib dem Modell Quellmaterial und prüfe alles Wichtige.

### Denkt oder versteht ein LLM?

Darüber wird gestritten. Es kann Aufgaben erledigen, die wie logisches Denken aussehen, arbeitet aber, indem es aus Text gelernte Zahlen verarbeitet, und kann auf überraschende Weise scheitern. Am sichersten behandelst du es als mächtiges Textwerkzeug, dessen Ausgabe du prüfst, nicht als unfehlbaren Verstand.
