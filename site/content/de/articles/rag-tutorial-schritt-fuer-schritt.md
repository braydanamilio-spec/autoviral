---
id: rag-hands-on-tutorial
title: RAG Tutorial Schritt für Schritt: Eigene Dokumente nutzen
description: RAG Tutorial Schritt für Schritt: So bringst du einem KI-Assistenten dein eigenes Handbuch bei, mit Chunking, Embeddings, Suche und Tests.
date: 2026-12-08
publish_at: 2026-12-08T09:00
order: 111
category: agents-tools
tags: RAG|Eigene Dokumente|Tutorial
tagkeys: rag|own-documents|tutorial
flow: Dokumente sammeln>In Chunks teilen>Embeddings speichern>Passende Chunks abrufen>Antwort mit Quellen
glance: Ziel=Antworten aus deinen Dokumenten|Kernschritt=Sinnvolle Chunks und gute Suche|Test=Fragen mit bekannter Antwort stellen
anchors: RAG Tutorial|RAG Schritt für Schritt|RAG selbst bauen|Chunking|Eigene Dokumente mit KI nutzen
sources: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Introducing Contextual Retrieval (Anthropic)|https://www.anthropic.com/news/contextual-retrieval;;Building effective agents (Anthropic)|https://www.anthropic.com/engineering/building-effective-agents;;Prompt engineering (OpenAI)|https://developers.openai.com/api/docs/guides/prompt-engineering
code_test: run
code_data: handbuch.md
related: rag, context, embeddings, hallucination, prompts
level: Fortgeschrittene Einsteiger
verified: 2026-12-02
value: Ein getestetes Python-Snippet ohne Abhängigkeiten für Chunking nach Überschriften mit Titelpräfix, dazu eine Trefferquoten-Prüfung für das Retrieval und eine Entscheidungshilfe zu vollständigem Prompt, RAG oder Hybridsuche, mit sauber zugeordneten Herstellerzahlen.
format: mini-project
opening: quote-from-docs
---

Die Forschungsarbeit, die RAG benannt hat, [Lewis und Kolleginnen und Kollegen](https://arxiv.org/abs/2005.11401), koppelt ein vortrainiertes Sprachmodell mit einem durchsuchbaren Speicher aus Dokumenten, damit das Modell nachschlagen kann, statt nur auf Auswendiggelerntes zu setzen (sinngemäß aus dem Abstract). Mehr steckt nicht hinter Retrieval-Augmented Generation, und eine funktionierende Miniaturversion baust du in unter einer Stunde. Dieses **RAG Tutorial Schritt für Schritt** ist ein Mini-Projekt mit fünf Meilensteinen, und nach jedem kannst du ein Ergebnis prüfen.

Wenn du erst das Konzept brauchst, lies vorher [RAG für Einsteiger](@guide:rag).

## Was du baust und was du brauchst

Am Ende steht ein kleiner Assistent, der Fragen zu einem Mitarbeiterhandbuch beantwortet und den Abschnitt nennt, aus dem er die Antwort hat. Das System arbeitet in zwei Phasen: Beim **Indexieren** zerlegst du das Dokument in Chunks (Textabschnitte), wandelst jeden in einen Zahlen-Fingerabdruck um, ein sogenanntes Embedding, und speicherst alles. Beim **Antworten** wandelst du die Frage genauso um, suchst die nächstliegenden Chunks, legst sie in den Prompt und verlangst, dass das Modell nur daraus antwortet.

Du brauchst Python 3 (nur Standardbibliothek), einen Texteditor und optional einen Chat-Assistenten für den fertigen Prompt. Zeitaufwand: 30 bis 60 Minuten. Das Embedding in diesem Projekt ist ein simpler Wortzähler als Platzhalter, damit alles offline läuft. In Meilenstein 5 siehst du, wo ein echtes Embedding-Modell hineinpasst.

Den Code unten haben wir am 2026-12-02 mit Python 3 ausgeführt. Die gezeigten Ausgaben sind das, was wir bei dieser winzigen Beispieldatei beobachtet haben, keine Aussage über deine Dokumente.

## Die Meilensteine

### Meilenstein 1: Eine kleine, saubere Quelldatei anlegen

Speichere diesen Text als `handbuch.md`. Das Handbuch ist erfunden und nur für dieses Tutorial geschrieben:

```text
# Urlaub
Vollzeitbeschäftigte haben 28 Tage bezahlten Jahresurlaub. Beantrage Urlaub im Personalportal mindestens 14 Tage vor dem ersten freien Tag. Urlaub von mehr als 10 Tagen am Stück braucht die schriftliche Zustimmung der Abteilungsleitung.

# Homeoffice
Mitarbeitende dürfen bis zu 3 Tage pro Woche von zu Hause arbeiten. Die Kernzeit liegt von 10:00 bis 15:00 Uhr. Die Homeoffice-Tage stimmst du jedes Quartal mit deiner Führungskraft ab.

# Reisekosten
Reisekosten reichst du innerhalb von 30 Tagen mit Beleg ein. Anschaffungen über 200 Euro muss deine Führungskraft vorher genehmigen. Verpflegung auf Dienstreisen wird bis 40 Euro pro Tag erstattet.

# Sicherheit
Nutze den Passwortmanager der Firma. Melde einen verlorenen Laptop innerhalb von 2 Stunden beim IT-Support. Kundendaten gehören nie in öffentliche KI-Werkzeuge.
```

**Erwartetes Ergebnis:** eine Datei mit vier Abschnitten. Bei eigenen Dokumenten behältst du die Überschriften (sie tragen Bedeutung), entfernst Dubletten und alte Fassungen, wandelst Scans per Texterkennung in echten Text um und notierst Dateiname, Abschnitt und Datum für die Quellenangabe. Kläre vorher, ob die Dokumente überhaupt in ein solches System dürfen. Das gilt besonders bei Personaldaten und der DSGVO. Hinweise stehen in [KI sicher nutzen](@guide:safety).

### Meilenstein 2: Nach Überschriften in Chunks teilen

Speichere dies als `rag.py`. Das Skript trennt an Markdown-Überschriften, teilt lange Abschnitte in überlappende Wortfenster und behält die Überschrift als Metadatum:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # Platzhalter: hier später ein echtes Embedding-Modell einsetzen
    return [Counter(re.findall(r"[a-zäöüß0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(frage, chunks, vectors, k=3):
    q = embed([frage])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(frage, erwartete_ueberschrift), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Hänge unten diesen Block an und starte `python3 rag.py`:

```python
chunks = chunk(open("handbuch.md", encoding="utf-8").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "Chunks:", [c["heading"] for c in chunks])
```

**Erwartetes Ergebnis (so haben wir es gesehen):** `4 Chunks: ['Urlaub', 'Homeoffice', 'Reisekosten', 'Sicherheit']`. Jeder Abschnitt ist kürzer als 120 Wörter, also gibt es genau einen Chunk pro Überschrift. Bei langen Abschnitten würdest du mehrere Chunks pro Überschrift sehen.

### Meilenstein 3: Suchen und den besten Treffer lesen

Hänge am Ende der Datei an:

```python
q = "Wie viele Tage darf ich im Homeoffice arbeiten?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

**Erwartetes Ergebnis (so haben wir es gesehen):** Die erste Zeile beginnt mit `[Homeoffice]` und enthält „bis zu 3 Tage pro Woche“. Platz 2 war `[Urlaub]`. Das zeigt, dass der zweite Treffer oft Rauschen ist.

### Meilenstein 4: Wie ein Skeptiker testen

Die meisten RAG-Systeme scheitern bei der Suche, nicht beim Modell. Miss deshalb die Suche, bevor du am Prompt feilst. Ergänze Fragen mit bekanntem Quellabschnitt:

```python
tests = [
    ("Wie viele Tage Jahresurlaub bekomme ich?", "Urlaub"),
    ("Wie früh muss ich Urlaub beantragen?", "Urlaub"),
    ("Wie viele Tage darf ich im Homeoffice arbeiten?", "Homeoffice"),
    ("Was darf ich unterwegs für Essen ausgeben?", "Reisekosten"),
    ("Wem melde ich einen verlorenen Laptop?", "Sicherheit"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

**Erwartetes Ergebnis (so haben wir es gesehen):** `recall@1 0.8` und `recall@3 1.0`. Eine Frage verfehlte Platz 1: Die Essensfrage landete zuerst bei „Urlaub“. Der Wortzähler vergleicht nur gemeinsame Wörter, und „Essen“ und „unterwegs“ stehen nicht im Reisekosten-Text, dort steht „Verpflegung auf Dienstreisen“. Dieser Fehlgriff ist die eigentliche Lektion und kein Fehler in deiner Kopie. Ein echtes Embedding-Modell erfasst Bedeutung und sollte hier besser abschneiden, aber das misst du, statt es zu vermuten. Nimm für eigene Unterlagen 15 bis 30 echte Fragen, darunter einige, auf die es gar keine Antwort gibt. Prüfe außerdem Treue zur Quelle, Ablehnungen, Quellenangaben und wie du den Index aktualisierst, wenn sich eine Regel ändert.

### Meilenstein 5: Den Antwort-Prompt zusammensetzen

Füge die besten Chunks in diese Vorlage ein und schicke sie an einen beliebigen Assistenten. Warum jeder Teil drinsteht, erklären der [Prompt-Leitfaden](@guide:prompts) und die [Prompting-Empfehlungen von Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):

```text
Du bist Assistent für unser Mitarbeiterhandbuch. Beantworte die Frage nur anhand
der Textstellen unten. Steht die Antwort dort nicht, sage: "Dazu finde ich nichts
im Handbuch." Nenne nach jeder Aussage die Quelle in eckigen Klammern (Abschnitt).

Textstellen:
[Homeoffice] Mitarbeitende dürfen bis zu 3 Tage pro Woche von zu Hause arbeiten. ...

Frage: Wie viele Tage darf ich im Homeoffice arbeiten?
```

**Erwartetes Ergebnis:** eine Antwort wie „Bis zu 3 Tage pro Woche [Homeoffice]“. Stelle danach eine Frage, die das Handbuch nicht abdeckt, etwa zur Elternzeit. Erwartet wird der Ablehnungssatz. Antwortet das Modell stattdessen aus dem Gedächtnis, formuliere „nur anhand der Textstellen“ strenger. Für den nächsten Ausbauschritt ersetzt du `embed` durch den Aufruf eines echten Embedding-Modells. Nimm für Chunks und Fragen dasselbe Modell, notiere seinen Namen und indexiere alles neu, wenn du es wechselst. Eine gut lesbare Referenz ist [OpenAIs Embeddings-Anleitung](https://developers.openai.com/api/docs/guides/embeddings).

## Es hat nicht geklappt

| Symptom | Wahrscheinliche Ursache | Das probierst du |
| --- | --- | --- |
| Richtiges Dokument, falscher Absatz | Chunks zu groß | Kleinere Chunks entlang der Überschriften |
| Antwort bricht mitten im Gedanken ab | Chunks zu klein, keine Überlappung | Mehr Überlappung, Überschrift im Chunk behalten |
| Codes und exakte Begriffe werden verfehlt | Embeddings verwischen sie | Stichwortsuche ergänzen (hybrid) |
| Richtiger Chunk steht auf Platz 6 | Schwaches Ranking | Reranking oder größeres k |
| Modell ignoriert die Textstellen | Prompt ohne klare Grenze | „Nur die Textstellen“ und Ablehnungssatz ergänzen |
| `FileNotFoundError` | Falsches Verzeichnis | Skript im Ordner mit `handbuch.md` starten |
| Umlaute fehlen in der Suche | Zeichen nicht im Muster | Muster `[a-zäöüß0-9]+` aus dem Skript übernehmen |

Hybridsuche oder Reranking baust du erst ein, wenn die Grundversion läuft und du den Unterschied messen kannst.

## Vertiefung: Kontext im Chunk, Sicherheit, Kosten und Grenzen

**Verlorener Kontext.** Ein Chunk kann den Bezug zu seinem Dokument verlieren. Anthropic beschreibt in [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval), jedem Chunk vor dem Indexieren eine kurze Einordnung voranzustellen. Laut dem Beitrag senkten Kontext und die Kombination aus Stichwort- und Embedding-Suche in Anthropics eigenen Tests die Zahl der verfehlten Treffer, etwa von 5,7 % auf 2,9 % bei den besten 20 Chunks, mit Reranking noch weiter. Das sind Ergebnisse des Unternehmens auf seinen Daten. Miss selbst, wie es bei deinen Dokumenten aussieht.

**Sicherheit.** Behandle abgerufenen Text als nicht vertrauenswürdig: Ein Dokument kann Anweisungen enthalten, die sich an das Modell richten (Prompt Injection). Setze Zugriffsrechte schon bei der Suche durch, damit jede Person nur Chunks bekommt, die sie lesen darf, und protokolliere, welche Chunks in eine Antwort eingeflossen sind.

**Kosten als Rechnung.** Die Embedding-Kosten betragen grob: Gesamtzahl der Tokens aller Chunks mal Preis pro Token des Anbieters, einmalig plus bei jeder Änderung. Tokens zählst du mit einem Tokenizer (siehe [Tokens](@guide:tokens)), den aktuellen Preis liest du beim Anbieter nach. Die Kosten pro Antwort wachsen mit k mal Chunk-Größe, und die Chunks belegen das [Kontextfenster](@guide:context).

**Aktuelle Daten.** Soll der Assistent Daten aus Werkzeugen holen statt aus einem festen Ordner, ist [MCP](@guide:mcp) der passende Baustein. RAG senkt Halluzinationen, beseitigt sie aber nicht. Mehr dazu unter [KI-Halluzinationen](@guide:hallucination).

**Wann dieser Rat nicht gilt:** Passt dein ganzes Handbuch bequem ins Kontextfenster und ändert sich selten, schlägt Einfügen im Prompt oft eine Pipeline. Anthropic nennt in seinem Beitrag eine Größenordnung von rund 200.000 Tokens, unter der man RAG nicht braucht. Prüfe die Zahl vor dem Einsatz, denn Kontextgrößen ändern sich. Brauchst du exakte, strukturierte Antworten wie Summen, ist eine Datenbankabfrage das bessere Werkzeug. Ein No-Code-Weg, etwa Dateien in einen quellenbasierten Assistenten hochzuladen, genügt für private Experimente, gibt dir aber weniger Kontrolle über Chunking und Suche. Kosten und Limits unterscheiden sich je nach Anbieter.

## Mit einer Checkliste starten

Bevor du das Ganze auf echte Dokumente loslässt, geh die kostenlose [RAG-Checkliste](@res:rag) durch. Sie macht aus den Meilensteinen einen Plan auf einer Seite: Dokumente, Chunking, Tests und Sicherheit. So findest du Probleme auf dem Papier und nicht vor den Augen deiner Kolleginnen und Kollegen.

## Das Wichtigste in Kürze

- RAG sucht zuerst passende Stellen in deinen Dokumenten und lässt das Modell daraus antworten.
- Die Kette lautet: saubere Dokumente, Chunks, Embeddings, Suche, Prompt mit Quellen, Test.
- Miss die Suche mit einem Recall-Test, bevor du den Prompt änderst.
- Verlange im Prompt, nur aus den Textstellen zu antworten und Lücken zuzugeben.
- Teste auch Fragen ohne Antwort: RAG senkt Halluzinationen, beseitigt sie aber nicht.

## Häufige Fragen

### Was ist RAG einfach erklärt?

RAG steht für Retrieval-Augmented Generation. Das System sucht in deinen Dokumenten die Stellen, die zur Frage passen, und gibt sie der KI mit. So antwortet sie auf Basis dieses Materials und nicht nur aus dem, was sie im Training gelernt hat.

### Muss ich programmieren, um ein RAG-System zu bauen?

Für ein erstes Experiment nicht. Manche Assistenten erlauben Dateiupload und Fragen mit Quellenangabe. Mehr Kontrolle über Chunking, Suche und Kosten bekommst du mit einem kleinen Skript oder einem Low-Code-Workflow.

### Was unterscheidet RAG von Fine-Tuning?

RAG liefert dem Modell zum Zeitpunkt der Frage frische Informationen, und du aktualisierst es, indem du Dokumente änderst. Fine-Tuning verändert das Verhalten des Modells durch zusätzliches Training und eignet sich eher für Stil und Format als für Fakten, die sich ändern.

### Wie groß sollten Chunks sein?

Eine beste Größe gibt es nicht. Beginne mit Abschnitten, die je einen vollständigen Gedanken enthalten, etwa eine Überschrift mit ihren Absätzen, ergänze eine kleine Überlappung und teste die Suche an echten Fragen, bevor du etwas veränderst.

### Verhindert RAG Halluzinationen?

Es senkt das Risiko, weil das Modell den passenden Text vor sich hat, beseitigt es aber nicht. Schwache Suche, fehlende Dokumente oder ein lascher Prompt führen weiter zu falschen Antworten. Verlange deshalb Quellenangaben und prüfe wichtige Aussagen nach.
