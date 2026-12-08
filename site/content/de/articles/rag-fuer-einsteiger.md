---
id: rag
title: RAG für Einsteiger: Die Fragen der Skeptiker
description: RAG, erklärt anhand der Fragen einer skeptischen Kollegin: was es ist, wann du es lässt, wie es scheitert und wie du die Trefferquote selbst misst.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, settings, choose-approach, agents
value: Ergänzt eine Entscheidungstabelle, eine 15-zeilige Trefferquoten-Prüfung für das Retrieval, belegte Fehlerbilder (verwaiste Chunks, Positionsverzerrung, vergiftete Dokumente, Zugriffslecks) und einen Abschnitt zu den Grenzen.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
format: qa-interview
opening: mistake
---

Der häufigste RAG-Fehler ist, zu früh zu bauen: Ein Team setzt eine Vektordatenbank, eine Embedding-Pipeline und ein Chunking-Skript auf, für eine dreiseitige Richtlinie, die problemlos in den Prompt gepasst hätte. Der umgekehrte Fehler ist genauso verbreitet: tausend Seiten bei jeder Anfrage mitschicken und sich wundern, warum es langsam, teuer und unscharf ist. Diese Seite ist ein Frage-Antwort-Gespräch aus den Fragen, die eine skeptische Kollegin typischerweise stellt, bevor sie ein RAG-Projekt freigibt. Die Antworten sind mit Absicht kurz.

## Die Grundlagen

**F: Was ist RAG in einem Satz?**
Bevor das Modell antwortet, sucht deine Software passenden Text aus einer vertrauenswürdigen Quelle heraus und legt ihn in den Prompt, sodass das Modell aus diesem Material antwortet und nicht nur aus dem Gedächtnis. Der Name steht für Retrieval-Augmented Generation.

**F: Warum nicht einfach alle Dokumente in den Prompt kopieren?**
Wenn sie hineinpassen, mach genau das. Jedes Modell hat ein begrenztes [Kontextfenster](@guide:context), und selbst wenn eine große Sammlung hineinpasst, ist es langsam, teuer und kann die entscheidende Stelle verschütten, sie bei jeder Frage komplett mitzuschicken. RAG schickt pro Frage nur die wenigen passendsten Stücke.

**F: Aus welchen Teilen besteht das?**
Aus zwei Phasen. Vorab sammelst du die Dokumente, bereinigst sie, zerlegst sie in Chunks, erzeugst Embeddings und speicherst sie. Bei jeder Frage erzeugst du ein Embedding der Frage, holst die nächstliegenden Chunks, baust den Prompt und lässt generieren.

```
Frage -> Embedding -> Suche im Index -> beste Chunks
                                           |
   Prompt = Anweisungen + Chunks + Frage -> Modell -> Antwort + Quellen
```

**F: Was ist ein Embedding eigentlich?**
Eine Liste von Zahlen, die ein Textstück auf einer Karte der Bedeutung verortet. „Wie setze ich mein Passwort zurück?“ und „Ich habe meine Zugangsdaten vergessen“ landen nah beieinander, obwohl sie kaum Wörter teilen. Darum findet die Suche Passagen, die eine Stichwortsuche übersieht. Viele Produktivsysteme kombinieren beides, oft Hybridsuche genannt, damit auch exakte Begriffe wie Artikelnummern treffen.

## Die Einwände der Skeptiker

**F: Ist Fine-Tuning nicht der „richtige“ Weg, einem Modell unsere Daten beizubringen?**
Für Fakten meist nicht. Fine-Tuning verändert Verhalten und Stil, liefert aber kein verlässliches, belegbares und leicht aktualisierbares Wissen.

| | RAG | Fine-Tuning |
| --- | --- | --- |
| Am besten für | Fakten, Dokumente, sich ändernde Informationen | Stil, Format, spezialisiertes Verhalten |
| Wissen aktualisieren | Dokumente ersetzen oder ergänzen | Modell neu trainieren |
| Quellen anzeigbar | Ja | Nicht von Natur aus |
| Aufwand beim Aufbau | Mittel | Höher |

**F: Verhindert RAG Halluzinationen?**
Nein. Es verringert sie, weil die Antwort auf mitgelieferten Text gestützt wird. Modelle können eine Passage trotzdem falsch lesen, zwei Passagen falsch verschmelzen oder über den Text hinaus antworten. Das Gesamtbild beschreibt der Leitfaden zu [Halluzinationen](@guide:hallucination).

**F: Kann ich der Antwort trauen, wenn sie eine Quelle nennt?**
Nur, wenn du prüfst, ob die genannte Passage die Aussage stützt. Eine Quellenangabe belegt, was abgerufen wurde, nicht dass das Modell es richtig gelesen hat. Zieh Stichproben von Hand.

**F: Welche Anweisung gehört in den Generierungsschritt?**
Eine unmissverständliche:

```
Beantworte die Frage nur mit den folgenden Passagen.
Enthalten die Passagen die Antwort nicht, sag, dass du sie nicht gefunden hast.
Nenne nach jeder Aussage die Passage, zum Beispiel [2].

Passagen:
[1] ...
[2] ...

Frage: ...
```

**F: Ist das datenschutzkonform?**
Das hängt davon ab, wo Dokumente und Embeddings liegen und welche Dienste sie verarbeiten. Lies die Datenschutzbedingungen jedes beteiligten Anbieters, kläre bei personenbezogenen Daten Auftragsverarbeitung und Speicherort, und behalte Zugriffskontrollen bei. Allgemeine Hinweise findest du in unserem Leitfaden zur [sicheren Nutzung von KI](@guide:safety).

## Entscheidungen

**F: Wann lasse ich RAG weg?**
Wenn das Material bequem in den Prompt passt (eventuell mit [Prompt Caching](@guide:caching), damit wiederholtes Lesen günstig bleibt), wenn die Aufgabe eher Denken oder Schreiben als Faktensuche ist oder wenn das Wissen klein und stabil genug ist, um in den Anweisungen zu stehen.

**F: Wie wähle ich zwischen Einfügen, RAG und Fine-Tuning?**

| Deine Lage | Zuerst probieren | Preis dafür |
| --- | --- | --- |
| Wenige Dutzend Seiten, ändern sich selten | Alles einfügen und cachen | Einfach, aber die Kosten wachsen mit jeder Frage |
| Hunderte Seiten, wöchentliche Änderungen | RAG mit Hybridsuche | Du verantwortest Chunking, Indexierung und Bewertung |
| Antworten brauchen einen Hausstil, keine Fakten | Bessere Prompts, dann Fine-Tuning | Fine-Tuning ergänzt keine verlässlichen, belegbaren Fakten |

**F: Wie hängt RAG mit Agenten zusammen?**
Ein [KI-Agent](@guide:agents) kann Retrieval als ein Werkzeug nutzen und selbst entscheiden, wann er sucht, wonach und ob er bei schwachen Treffern nochmals sucht. Viele moderne Systeme mischen beides.

## Woran es scheitert

**F: Warum liefern RAG-Systeme schlechte Antworten?**
Meist aus fünf Gründen, ungefähr in der Reihenfolge, in der du sie prüfen solltest:

- Schlechte Chunks: Ein Chunk zerschneidet eine Tabelle oder verliert seine Überschrift.
- Falsches Retrieval: Die richtige Passage existiert, steht aber nicht in den Top-Treffern. Besseres Chunking, Hybridsuche und Re-Ranking helfen.
- Falsche Kontextmenge: Zehn lose verwandte Chunks lenken ab, ein einzelner kann die Antwort verfehlen.
- Das Modell ignoriert die Quellen: Sag ihm ausdrücklich, dass es nur daraus antworten soll.
- Veraltete oder widersprüchliche Dokumente: Alte Richtlinienfassungen im Index liefern alte Antworten.

**F: Wie steht es um Zugriffsrechte?**
Filtere nach den Berechtigungen der fragenden Person vor dem Retrieval, nicht nach der Generierung. Sonst kann jemand Text erhalten, den er nie sehen dürfte.

## Für Neugierige: Retrieval messbar machen

**F: Woher weiß ich, ob mein Retrieval etwas taugt?**
Miss es, bevor du am Prompt schraubst. Die Skizze setzt `pip install sentence-transformers numpy` voraus. Der Modellname ist eine gängige kleine Option, die diese Seite nicht in der Dokumentation bestätigt hat; aktuelle Alternativen findest du in der [Dokumentation von Sentence Transformers](https://www.sbert.net/).

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...Text von Chunk 0...", "...Text von Chunk 1..."]   # deine eigenen Chunks
tests = [("Wie setze ich mein Passwort zurück?", 0)]            # (Frage, Index des richtigen Chunks)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # Einheitsvektoren, Skalarprodukt = Kosinus

treffer = 0
for frage, richtig in tests:
    q = model.encode([frage], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    treffer += richtig in top3
print(f"Trefferquote@3: {treffer}/{len(tests)}")
```

Lass es mit 20 selbst geschriebenen Fragen laufen. Fehlt der richtige Chunk in den Top 3, repariere zuerst das Retrieval. Die ausgegebene Zahl gehört dir, sie ist kein Benchmark.

**F: Vor welchen Fehlerbildern warnen Fachleute?**

- **Verwaiste Chunks.** Ein Chunk mit „Der Umsatz stieg um 3 %“ nennt das Unternehmen nicht. In Anthropics Beitrag zu [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) wird jedem Chunk eine kurze Erklärung vorangestellt. Auf den eigenen Testdaten sanken laut Beitrag die Fehlschläge unter den Top 20 in Kombination mit Stichwortsuche von 5,7 % auf 2,9 % (deine Ergebnisse werden abweichen).
- **Positionsverzerrung.** Modelle nutzen Informationen in der Mitte langer Eingaben weniger zuverlässig als am Anfang oder Ende ([Liu et al.](https://arxiv.org/abs/2307.03172)). Setze die besten Chunks nach vorn und halte ihre Zahl klein.
- **Vergiftete Dokumente.** Eine abgerufene Seite kann Anweisungen enthalten, die sich an das Modell richten. Behandle abgerufenen Text als Daten und folge den [Empfehlungen von OWASP zu Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): minimale Rechte, gekennzeichnete nicht vertrauenswürdige Inhalte, menschliche Freigabe bei riskanten Aktionen.

**F: Wann trifft das alles nicht zu?**
Passt dein ganzer Bestand in einen Prompt, spar dir die Pipeline. Brauchen Fragen Schlussfolgerungen über viele Dokumente zugleich (etwa „fasse jeden Vertrag zusammen“), passt einfaches Top-k-Retrieval schlecht. Dann kommen agentische Suche oder Vorab-Zusammenfassungen in Frage. Die Ursprungsidee steht bei [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401), verstehe sie als Hintergrund, nicht als Rezept.

## Dein erster Aufbau in sieben Zeilen

1. Wähle einen kleinen echten Anwendungsfall, etwa ein FAQ mit 30 Seiten.
2. Schreibe 20 Testfragen mit korrekten Antworten und den Seiten, auf denen sie stehen.
3. Teile nach Überschriften, erzeuge Embeddings, speichere in einem leichten Index.
4. Hole die besten 3 bis 5 Chunks und nutze die obige Anweisung.
5. Markiere jede Antwort als richtig, teilweise richtig oder falsch und notiere, ob Retrieval oder Generierung versagt hat.
6. Ändere immer nur eine Sache: Chunk-Größe, Hybridsuche, Re-Ranking, Formulierung.
7. Zeige den Nutzenden die Quellen und gib ihnen einen Weg, schlechte Antworten zu melden.

Mit der kostenlosen [Starter-Checkliste für RAG](@res:rag) unten planst du dein erstes Projekt.

## Das Wichtigste in Kürze

- RAG holt zuerst passenden Text und lässt das Modell dann daraus antworten.
- Lass es weg, wenn das Material in den Prompt passt.
- Bei sich ändernden Fakten schlägt es Fine-Tuning, und es kann Quellen zeigen.
- Die Qualität hängt vor allem an Chunking, Retrieval und deutlichen Anweisungen.
- Teste mit einem festen Fragenset, bevor du dem System vertraust.

## Quellen

Zuletzt geprüft: 2026-12-06.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers documentation](https://www.sbert.net/)

## Häufige Fragen

### Wofür steht RAG?

Für Retrieval-Augmented Generation: Die Generierung des Modells wird durch abgerufene Informationen ergänzt.

### Verhindert RAG Halluzinationen vollständig?

Nein. Es verringert sie, weil Antworten auf mitgelieferten Text gestützt werden, aber Modelle können trotzdem falsch lesen oder zu stark verallgemeinern. Quellenangaben, strenge Anweisungen und Tests helfen.

### Brauche ich eine Vektordatenbank?

Für einen kleinen Prototyp nicht unbedingt. Eine einfache Datei oder ein Index im Arbeitsspeicher kann genügen. Bei großen oder oft aktualisierten Beständen ist eine Vektordatenbank oder eine Datenbank mit Vektorsuche praktisch.

### Wie groß sollten Chunks sein?

Eine allgemeingültige Zahl gibt es nicht. Viele Projekte starten mit einigen hundert Wörtern und passen nach Tests an. Halte dich an natürliche Grenzen wie Überschriften und teste mehrere Größen gegen dein Fragenset.

### Ist RAG datenschutzkonform?

Das hängt davon ab, wo deine Dokumente und Embeddings liegen und welche Dienste sie verarbeiten. Lies die Datenschutzbedingungen aller beteiligten Anbieter und behalte Zugriffskontrollen bei.
