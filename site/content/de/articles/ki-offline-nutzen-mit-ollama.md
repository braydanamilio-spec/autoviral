---
id: local-llm
title: KI offline auf deinem Computer nutzen mit Ollama
description: KI-Modell offline mit Ollama: installieren, Modell laden, Cloud-Funktionen abschalten, Speicher prüfen und die lokale API aus Python aufrufen.
order: 210
category: basics
tags: Ollama|Einsteiger|Offline-KI
tagkeys: local-llm|beginners
flow: Ollama installieren>Modell laden>Cloud abschalten>Trennen und testen>Lokale API aufrufen
glance: Lokale Adresse=127.0.0.1:11434|Internet nötig=für Downloads|Speicher prüfen=ollama ps
anchors: KI offline nutzen|lokales LLM|Ollama|KI-Modell auf dem eigenen Computer ausführen
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Einsteiger
value: Ein Python-Client nur mit Standardbibliothek, der Remote-Modelle ablehnt und die Geschwindigkeit misst, plus Speicherschätzung und Offline-Nachweistest.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T09:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um ein KI-Modell offline zu nutzen, **installiere Ollama, lade ein Modell herunter, solange du online bist, schalte die Cloud-Funktionen ab und chatte dann mit diesem Modell auf deinem eigenen Computer**. Der Download braucht Internet. Beim Ausführen eines heruntergeladenen lokalen Modells werden deine Prompts laut der [FAQ](https://docs.ollama.com/faq) nicht an Ollama gesendet. Der Rest dieser Seite zeigt dir, wie du nachweist, dass es offline funktioniert, und wo ein lokales Modell enttäuscht.

Ist dir die Idee eines Modells neu? Lies zuerst, [was ein großes Sprachmodell ist](@guide:llm-explained). Das erklärt, warum eine einzige Datei auf der Festplatte überhaupt Fragen beantworten kann.

## Wann ein lokales Modell die richtige Wahl ist

Ein lokales Modell ist ein Kompromiss. Du gewinnst Kontrolle darüber, wohin Text geht. Du gibst Bequemlichkeit auf und oft Antwortqualität.

| Deine Lage | Lokales Modell | Gehosteter Assistent |
| --- | --- | --- |
| Keine verlässliche Verbindung | Funktioniert nach der Einrichtung | Funktioniert nicht |
| Text muss auf dem Gerät bleiben | Passt gut, wenn Cloud-Funktionen aus sind | Braucht eine genehmigte Vereinbarung |
| Du brauchst die stärksten Antworten | Oft schwächer | Meist die bessere Wahl |
| Alter oder kleiner Computer | Eventuell langsam oder lädt nicht | Läuft problemlos |
| Du willst aktuelle Nachrichten | Weiß von sich aus nichts Neues | Hängt vom Produkt ab |

Gute erste Aufgaben sind einen Absatz umformulieren, kurze Notizen zusammenfassen, eine Commit-Nachricht entwerfen oder ein Code-Schnipsel erklären. Das sind Aufgaben, bei denen du das Ergebnis selbst prüfen kannst. Für einen breiteren Vergleich lies, [welches KI-Modell du nutzen solltest](@guide:choosing-an-ai-model).

## Ollama installieren und ein Modell laden

1. Lade die App für macOS, Windows oder Linux nach dem [Quickstart](https://docs.ollama.com/quickstart) herunter. Das [GitHub-Repository](https://github.com/ollama/ollama) listet auch Installationsbefehle fürs Terminal. Lies jedes Installationsskript, bevor du es per Pipe in eine Shell gibst.
2. Öffne die App oder starte sie aus dem Terminal.
3. Wähle ein Modell in der Ollama-Bibliothek. Beginne mit einem kleinen.
4. Lade es herunter und starte es. Ersetze `MODEL_NAME` durch den exakten Namen aus der Bibliothek.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Tippe `/bye`, um den Chat zu verlassen. Mit diesen Befehlen verwaltest du, was du installiert hast:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` listet installierte Modelle. `ps` zeigt die gerade im Speicher geladenen Modelle. `stop` entlädt eines, und `rm` löscht es von der Festplatte. Die vollständige Liste steht in der [CLI-Referenz](https://docs.ollama.com/cli).

Jedes Modell hat seine eigene Lizenz. Dass Ollama quelloffen ist, entscheidet nicht, was du mit der Ausgabe eines Modells tun darfst. Lies die Lizenz des Modells vor jeder beruflichen Nutzung.

## Passt es auf deinen Computer?

Eine grobe Schätzung braucht zwei Zahlen: wie viele Parameter das Modell hat und wie viele Bits jeden speichern. Die Gewichte belegen etwa `Parameter × Bits ÷ 8` Bytes.

Als Rechenbeispiel nimm 7 Milliarden Parameter, gespeichert mit je 4 Bit. Das sind 7.000.000.000 × 4 ÷ 8, also etwa 3,5 GB. Mit 8 Bit braucht dasselbe Modell etwa 7 GB. Das ist Arithmetik, keine Messung. Der reale Verbrauch liegt höher, weil auch das laufende Programm und das Gespräch Speicher brauchen.

Niedrigere Bitzahlen nennt man Quantisierung. Sie verkleinern die Datei und können etwas Genauigkeit kosten. Vergleiche die Antworten an deinen eigenen Aufgaben, bevor du wählst.

Nachdem du ein Modell geladen hast, führe `ollama ps` aus und lies die Prozessor-Spalte. Die FAQ erklärt sie: nur GPU bedeutet, das Modell liegt vollständig im Grafikspeicher, nur CPU bedeutet, es liegt im Arbeitsspeicher, und eine Aufteilung bedeutet beides. Ein geteilter oder reiner CPU-Lauf ist meist langsamer.

## Cloud-Funktionen abschalten und es dann beweisen

Ollama kann auch Cloud-Modelle ausführen. Diese sind nicht offline, und dein Prompt verlässt deinen Computer. Für den rein lokalen Modus nennt die FAQ zwei Möglichkeiten. Setze `OLLAMA_NO_CLOUD=1` oder schreibe dies in `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

Hat die Datei bereits Einstellungen, füge den Schlüssel hinzu, statt die Datei zu ersetzen. Starte Ollama danach neu. Du verlierst Cloud-Modelle und die Websuche.

Eine in einem Terminal gesetzte Variable erreicht nicht immer eine App, die über ein Menü oder als Dienst gestartet wird. Folge den Anweisungen der FAQ für dein Betriebssystem.

Jetzt überprüfst du die Behauptung selbst:

- Lade das Modell, während du online bist, und führe es einmal aus.
- Beende Ollama vollständig, schalte dann WLAN aus und zieh jedes Netzwerkkabel.
- Starte Ollama erneut und führe `ollama ls` aus. Dein Modell sollte aufgeführt sein.
- Stelle eine Frage mit `ollama run`. Eine Antwort bedeutet, dass dieses Setup ohne Netzwerk funktioniert.
- Verbinde dich erst wieder, nachdem du jede Funktion geprüft hast, die du nutzen willst.

Lokal heißt nicht geheim. Andere Software auf deinem Computer, Backups und der Shell-Verlauf können deinen Text weiterhin enthalten. Die Gewohnheiten aus [KI sicher nutzen](@guide:safety) und die [Checkliste zur sicheren KI-Nutzung](@res:safety) gelten weiterhin.

## Das lokale Modell aus Python aufrufen

Ollama stellt auf deinem Rechner eine HTTP-API bereit. Standardmäßig bindet sie an `127.0.0.1`, Port `11434`. Das folgende Skript nutzt nur die Standardbibliothek. Es listet lokale Modelle, überspringt Einträge, die auf einen entfernten Host zeigen, stellt eine Frage und meldet die Geschwindigkeit.

Speichere es als `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Führe es zuerst ohne Argumente aus. Dieser Modus verwendet erfundene Antworten und funktioniert daher ohne Ollama und ohne Netzwerk:

```bash
python3 local_llm.py
```

So sah die Ausgabe bei unserem Lauf aus:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

Die 25 stammt aus den erfundenen Zahlen im Skript. Sie sagt nichts über deine Hardware. Mit laufendem Ollama nutze die echten Befehle:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Formuliere das höflich um: Schick mir jetzt die Datei."
```

Die Geschwindigkeit ist `eval_count` geteilt durch `eval_duration`. Die [Generate-API](https://docs.ollama.com/api/generate) meldet die Dauer in Nanosekunden, also teilt das Skript durch eine Milliarde. Die API streamt standardmäßig. Das Skript setzt `stream` auf false, um eine einzige JSON-Antwort zu erhalten. Die Remote-Prüfung stützt sich auf die Felder `remote_host` und `remote_model` der [Modellliste](https://docs.ollama.com/api/tags). Sie ist ein Sicherheitsnetz, kein Ersatz für den rein lokalen Modus.

## Zur Vertiefung

**Kontextlänge.** So viel Text kann das Modell auf einmal berücksichtigen, gezählt in [Tokens](@guide:tokens). Laut der Ollama-Seite zur [Kontextlänge](https://docs.ollama.com/context-length) hängt der Standardwert vom verfügbaren Grafikspeicher ab, und ein größeres Fenster braucht mehr Speicher. Wirkt ein langes Dokument ignoriert, ist das eine wahrscheinliche Ursache. Prüfe dort den aktuellen Standardwert, denn er kann sich ändern. Unsere Anleitung zu [Kontextfenster-Problemen](@guide:context) erklärt die Symptome.

Du kannst sie beim Start des Servers setzen:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Speicher nach einer Antwort.** Laut FAQ bleibt ein Modell standardmäßig einige Minuten geladen. Die Einstellung `keep_alive` ändert das, und `ollama stop` entlädt es sofort.

**Wer die API erreicht.** Die Seite zur [Authentifizierung](https://docs.ollama.com/api/authentication) sagt, dass die lokale API keine Authentifizierung braucht. Die Standardadresse nimmt nur Verbindungen von deinem eigenen Computer an. `OLLAMA_HOST` auf `0.0.0.0` zu ändern, öffnet sie für dein Netzwerk. Tu das nur, wenn du eine Zugriffskontrolle davorgeschaltet hast.

**Speicherplatz.** Modelle sind groß. Die FAQ nennt den Standardordner für jedes System und die Variable `OLLAMA_MODELS`, um ihn zu verlegen.

**Qualität an eigenen Fällen beurteilen.** Schreibe zehn echte Eingaben auf und wie eine gute Antwort aussieht. Lass sie auf zwei Modellen laufen. Unsere Anleitung zur [LLM-Evaluation](@guide:llm-eval) zeigt, wie man das fair hält.

## Fehlerbehebung

- **Keine Antwort auf Port 11434.** Ollama läuft nicht. Öffne die App oder führe `ollama serve` aus.
- **Modell nicht gefunden.** Führe `ollama ls` aus und kopiere den Namen exakt, einschließlich des Teils nach dem Doppelpunkt.
- **Sehr langsame Antworten.** Prüfe `ollama ps`. Probiere ein kleineres Modell oder einen kürzeren Kontext.
- **Download scheitert hinter einem Firmennetz.** Vielleicht brauchst du einen Proxy. Siehe FAQ, und frag zuerst deine IT-Abteilung.
- **Selbstsichere, aber falsche Antworten.** Kleine Modelle können Fakten erfinden. Prüfe alles Wichtige anhand einer Primärquelle.

## Wann dieser Rat nicht gilt

Diese Seite behandelt eine Person an einem Computer. Ein gemeinsamer Team-Server braucht Authentifizierung, Logging, Updates und eine verantwortliche Person. In einem regulierten Arbeitsumfeld ist nicht genehmigte Software möglicherweise verboten, selbst wenn sie offline läuft. Wir haben nur den Offline-Modus des Skripts getestet. Wir haben für diese Seite weder Modelle noch Hardware vermessen, deshalb machen wir keine Aussagen zur Geschwindigkeit.

## Häufige Fragen

### Brauche ich Internet, um Ollama zu nutzen?

Du brauchst es, um Ollama und die Modelle herunterzuladen. Danach laufen lokale Modelle auf deinem Rechner. Teste mit abgeschaltetem Netzwerk, wie oben gezeigt.

### Brauche ich eine Grafikkarte?

Nein. Die FAQ beschreibt Modelle, die vollständig auf der CPU laufen. Rechne damit, dass das langsamer ist als mit GPU.

### Brauche ich ein Konto oder einen API-Schlüssel?

Nicht für die lokale API. Die Anmeldung ist für Cloud-Modelle und einige Funktionen zum Veröffentlichen oder Herunterladen gedacht.

### Kann ein lokales Modell meine Dateien lesen?

Nicht von sich aus. Ein Modell sieht nur den Text, den du ihm sendest. Ein Tool oder Agent, den du damit verbindest, kann Dateien lesen, also prüfe seine Berechtigungen.

### Wie aktualisiere oder entferne ich es?

Laut FAQ laden die Apps für macOS und Windows Updates automatisch, und Linux-Nutzer führen das Installationsskript erneut aus. Modelle löschst du mit `ollama rm`.
