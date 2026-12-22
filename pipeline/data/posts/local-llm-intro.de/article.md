---
id: video-local-llm-intro
title: Eine KI auf dem eigenen Rechner betreiben
description: Eine KI auf dem eigenen Rechner betreiben. Zusammenfassung pro Kapitel, belegte Zahlen und Tipps zum direkten Umsetzen.
date: 2026-12-22
order: 900
category: basics
flow: Was lokal heißt>Was Datenschutz deckt>Die Kompromisse>Ein Einsteigerweg>Tiefer eintauchen
glance: Video=5:22, 7 Kapitel|Quellen=4 Primärquellen|Geprüft=2026-12-22
sources: Quickstart - Ollama|https://docs.ollama.com/quickstart;;Ollama documentation - Ollama|https://docs.ollama.com/;;ollama/LICENSE at main · ollama/ollama · GitHub|https://github.com/ollama/ollama/blob/main/LICENSE;;GitHub - ollama/ollama: Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other mo|https://github.com/ollama/ollama
level: Einsteiger
verified: 2026-12-22
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: eine-ki-auf-dem-eigenen-rechner-betreiben
status: draft_post
---

Kann eine KI ganz ohne Internet chatten? Ja, aber nur 3 Aufgaben brauchen ein Netz, und Chatten gehört nicht dazu.

Diese Seite gehört zum Video. Zusätzlich zum Video bekommen Sie Zeitmarken pro Kapitel, eine Tabelle der Zahlen mit Quellen, einen vertiefenden Teil für Technikinteressierte und häufige Fragen.

{{video}}

Normalerweise läuft das Modell auf den Maschinen des Anbieters. Lokal liegt die Datei auf deiner Festplatte, und dein Rechner arbeitet.

LM Studios Offline-Seite nennt drei Aufgaben, die ein Netz brauchen: Suchen, Herunterladen und nach Updates fragen.

Der Plan hat fünf Stationen: was lokal heißt, Datenschutz, die Kompromisse, ein Einsteigerweg, dann Lizenz und Grenzen.

Eine Idee trägt das ganze Video. Das Modell ist eine Datei, und dein eigener Rechner führt sie aus.

## Teil 1: Was lokal heißt

*Im Video: 0:31–1:14*

Schritt eins. Laut LM Studio braucht lokales Ausführen die Gewichte, oft als eine oder mehrere Dateien geliefert.

> Du brauchst die Gewichte.

Dann muss die Datei geladen werden. Das Laden reserviert Platz im Arbeitsspeicher für die Gewichte und weitere Parameter.

1. Datei holen
2. In RAM laden
3. Chatten

*Laden braucht Speicher*

Ohne Speicher kein Modell. Darum verhalten sich ein kleiner Laptop und ein großer Desktop so verschieden.

> **RAM**: wo ein geladenes Modell lebt

Hier eine harmlose Illustration mit erfundenem Modellnamen. Nichts davon ist echte Ausgabe, und nichts wird heruntergeladen.

Der Run-Befehl tut drei Dinge: Er nennt ein Modell, holt es einmal und öffnet einen Chat auf deinem Rechner.

- Nennt ein Modell
- Holt es einmal
- Öffnet einen Chat

Ollamas Schnellstart ergänzt ein Detail: Für lokale Modelle braucht man gar keinen API-Schlüssel.

> **KEIN KEY**: für lokale Modelle, laut Doku ([Quelle](https://docs.ollama.com/quickstart))

Ein Schlüssel gehört zur Cloud-Route. Trenne beides: Cloud braucht Anmeldung und Schlüssel, lokal braucht keinen.

| Cloud-Modelle | Lokale Modelle |
| --- | --- |
| Anmeldung nötig | Kein API-Schlüssel |
| API-Schlüssel nötig | Läuft auf deinem Rechner |

{{still:1}}

## Teil 2: Was Datenschutz deckt

*Im Video: 1:14–1:55*

Schritt zwei, das Datenschutzversprechen. LM Studio sagt, nichts, was du an geladene Modelle tippst, verlässt dein Gerät.

> Bleibt auf deinem Gerät.

Das ist die Aussage des Anbieters. Wir zitieren sie, wir haben sie nicht bewiesen und keinen Netzverkehr getestet.

- Anbieter zitiert
- Nicht bewiesen
- Verkehr nicht getestet

Offline kannst du chatten, eigene Dokumente nutzen und einen lokalen Server starten. Suche, Download und Updates brauchen Internet.

| Geht offline | Braucht Internet |
| --- | --- |
| Chat mit Modell | Modelle suchen |
| Chat mit Dokumenten | Modelle laden |
| Lokaler Server | Updates prüfen |

{{still:2}}

Die Reihenfolge zählt: erst online herunterladen, dann das WLAN ausschalten, dann offline chatten.

1. Online laden
2. WLAN aus
3. Offline chatten

*Netz nur für Downloads*

Achtung, eine Falle. Ollama bietet auch Cloud-Modelle ohne lokale GPU an. Das ist nicht dein Rechner.

- Cloud: keine lokale GPU
- Lokal: dein Rechner
- Lokal bewusst wählen

Auf Ollamas Doku-Seiten fanden wir keine Datenschutzaussage, also behaupten wir dazu nichts.

> **KEINE AUSSAGE**: wo die Doku schweigt ([Quelle](https://docs.ollama.com/))

Prüfe die eigenen Dokumente jedes Werkzeugs. Das Versprechen eines Tools gilt nie für ein anderes.

> Jedes Tool, eigene Doku.

## Teil 3: Die Kompromisse

*Im Video: 1:55–3:03*

Fünf Kompromisse gilt es abzuwägen: Größe, Speicher, Qualität, Platz und Zeit, und zuletzt die Pflege.

- Größe
- Speicher
- Qualität
- Platz und Zeit
- Pflege

Kompromiss eins, Größe. Auf Rechnern mit wenig Speicher rät LM Studio zu kleineren Modellen und mäßigen Kontextgrößen.

> Kleine Modelle, kleiner Kontext.

Die Kontextgröße ist die Textmenge, die das Modell auf einmal halten kann. Mehr Kontext braucht mehr Speicher.

> **KONTEXT**: Text, den das Modell hält ([Quelle](https://docs.ollama.com/quickstart))

Kompromiss zwei, Speicher. Gewichte und Kontext brauchen ihn. Bei wenig Videospeicher hilft der RAM, aber langsamer.

1. Modellgewichte
2. Kontextfenster
3. RAM und VRAM

*Weniger Speicher, langsamer*

Kompromiss drei, Qualität. Die Download-Optionen sind dasselbe Modell in verschiedenen Quantisierungsstufen.

> Gleiches Modell, andere Kompression.

Quantisierung komprimiert die Modelldatei. Sie wird kleiner, aber die Qualität sinkt in gewissem Maß.

1. Volles Modell
2. Komprimieren
3. Kleiner, schwächer

*Quantisierung tauscht Qualität gegen Größe*

Kompromiss vier, Platz und Zeit. Ollama zeigt die Download-Größe direkt neben dem Run-Befehl.

> **GRÖSSE**: steht neben dem Run-Befehl ([Quelle](https://docs.ollama.com/quickstart))

Prüfe vor dem Start vier Dinge: die Dateigröße, deinen freien Platz, deinen Speicher und die Lizenz.

- Dateigröße prüfen
- Freien Platz prüfen
- Speicher prüfen
- Lizenz prüfen

Kompromiss fünf, Pflege. Laufzeiten sind separate Downloads, die App sucht Updates, und du hältst alles am Laufen.

> Du hältst es am Laufen.

Im Vergleich: Gehostet ist einfach und immer online. Lokal bringt Kontrolle und Offline-Nutzung, dafür mit Pflege.

| Gehostet gewinnt bei | Lokal gewinnt bei |
| --- | --- |
| Keine Hardware nötig | Offline-Nutzung |
| Nichts zu warten | Dateien auf deiner Platte |
| Funktioniert überall | Du steuerst die Pflege |

{{still:3}}

Unsere Sicht, keine Doku-Regel: Lokal passt, wenn Offline-Arbeit zählt, Dateien zuhause bleiben sollen oder du gern tüftelst.

- Offline-Arbeit zählt
- Dateien bleiben zuhause
- Du tüftelst gern

## Teil 4: Ein Einsteigerweg

*Im Video: 3:03–4:02*

Der Einsteigerweg hat vier Schritte vor jeder Installation: Doku lesen, Anforderungen prüfen, dann beide Lizenzen.

1. Doku lesen
2. Anforderungen
3. Lizenz Programm
4. Lizenz Modell

*Erst lesen, dann installieren*

Lizenzen sind zwei getrennte Dinge. Ollamas Code auf GitHub steht unter der MIT-Lizenz. Das gilt nur für das Programm.

> **MIT**: Lizenz von Ollamas Software ([Quelle](https://github.com/ollama/ollama/blob/main/LICENSE))

Das Modell hat seine eigene Lizenz. LM Studio merkt an, Modelle erscheinen unter verschiedenen Lizenzen mit unterschiedlicher Offenheit.

| Das Programm | Das Modell |
| --- | --- |
| Software, eigene Lizenz | Gewichte, eigene Lizenz |
| Ollama: MIT | Je nach Modell anders |

{{still:4}}

Lies also beide Lizenzen, jedes einzelne Mal, bevor du überhaupt irgendetwas herunterlädst.

> Beide Lizenzen, jedes Mal.

Bei Ollama lädst du die App für macOS, Windows oder Linux, startest ein Modell und tippst Slash bye zum Beenden.

1. App laden
2. Modell starten
3. Ende: /bye

*Aus dem offiziellen Schnellstart*

Im Chat tippst du eine Frage, liest die Antwort und beendest mit Slash bye. Wieder nur ein Beispiel.

Mit LM Studio sind es drei Schritte: Der Discover-Reiter lädt herunter, der Chat-Reiter lädt das Modell, dann chattest du.

- Discover-Reiter: laden
- Chat-Reiter: Modell laden
- Dann chatten

Prüfe zuerst die Systemanforderungen von LM Studio, denn sie nennen, was jedes Betriebssystem braucht.

> **JE OS**: Anforderungen, zuerst prüfen

Dein erster Test: Ist das Modell geladen, schalte das WLAN aus und frag etwas, das du schon weißt.

> Teste mit WLAN aus.

Antwortet es, läuft das Modell wirklich auf deinem Rechner. Wenn nicht, prüf noch mal, welches Modell du gewählt hast.

1. WLAN aus
2. Es antwortet
3. Läuft bei dir

*Unser eigener Check*

## Teil 5: Tiefer eintauchen

*Im Video: 4:02–4:46*

Jetzt die Expertenebene: was wir behaupten können, was nicht, und welche Fehler Einsteiger erwischen.

Dokumentiert: Chats bleiben auf dem Gerät, geladene Modelle laufen offline, lokale Ollama-Modelle brauchen keinen Schlüssel.

| Dokumentiert | Hier nicht dokumentiert |
| --- | --- |
| LM Studio: Chats bleiben lokal | Tempo auf deinem Rechner |
| Geladene Modelle: offline | Qualität gegenüber Cloud |
| Ollama lokal: kein Schlüssel | Datenschutz bei Ollama |

{{still:5}}

Nicht dokumentiert sind Tempo, Qualität gegenüber Gehostetem oder eine Ollama-Datenschutzaussage. Also nennen wir keine.

> **KEINE**: Tempo- oder Qualitätswerte von uns

Vier häufige Fehler: versehentlich die Cloud gewählt, ein zu großes Modell, die Lizenz ungelesen, Antworten ungeprüft.

- Versehentlich Cloud
- Modell zu groß
- Lizenz ungelesen
- Antworten ungeprüft

Der letzte Punkt ist unsere Sicht: Auch ein lokales Modell kann falsch liegen, also prüfe seine Antworten.

> Auch lokal kann falsch sein.

Unsere Praxis: Kenne deine Grenzen, teste ein kleines Modell an deiner echten Aufgabe, geh bei Bedarf größer.

1. Grenzen kennen
2. Kleines Modell testen
3. Bei Bedarf größer

*Unsere Meinung, keine Doku-Regel*

Modellnamen ändern sich schnell, darum nennen wir keine. Deine Hardware entscheidet, also ist dein Test die Zahl.

> Dein Test ist die Zahl.

## Teil 6: Ab heute chattest du ganz ohne Internet

*Im Video: 4:46–5:22*

Nächste Folge: ein Modell für den eigenen Rechner wählen.

> Weiter: Modell wählen

Zum Schluss: Ein Modell ist eine Datei, sie wird in den Speicher geladen, prüfe beide Lizenzen und rechne mit Pflege.

- Ein Modell ist eine Datei
- Es wird in den Speicher geladen
- Beide Lizenzen prüfen
- Mit Pflege rechnen

Der Tausch: Du gewinnst Kontrolle und Offline-Chat, zahlst mit Speicher und Pflege, also wähle lokal bewusst.

1. Kontrolle gewinnen
2. Mit Speicher zahlen
3. Bewusst wählen

*Kontrolle gewinnen, mit Pflege zahlen*

{{still:6}}

Probier das heute: Lies Doku und Lizenz eines Programms, lade ein kleines Modell und teste mit WLAN aus.

- Doku und Lizenz lesen
- Ein kleines Modell laden
- Mit WLAN aus testen

Nur drei Aufgaben brauchen das Internet; liegt die Modelldatei auf deiner Platte, braucht dein nächster Chat null.

> 3 Aufgaben online, 0 fürs Chatten.

## Für Fortgeschrittene

### So haben wir geprüft

Alle Links auf dieser Seite wurden am 2026-12-22 automatisch geprüft: Wir behalten nur Links, die auf einer offiziellen Domain HTTP 200 liefern (Primärdokumentation, GitHub-Repositorys, Fachartikel). Zahlen ohne prüfbare Quelle stehen nicht in der Tabelle. Die Stimme in diesem Video ist KI-generiert (synthetische Stimme), die Grafiken entstehen per Code. Diese deutsche Fassung wurde noch nicht von Muttersprachlern geprüft. Fakten anhand der verlinkten Quellen geprüft; als erfunden oder angenommen markierte Beispiele dienen nur zur Veranschaulichung.

## Das Wichtigste

- Du brauchst die Gewichte.
- Bleibt auf deinem Gerät.
- Kleine Modelle, kleiner Kontext.
- Erst lesen, dann installieren
- Auch lokal kann falsch sein.
- Weiter: Modell wählen

## Häufige Fragen

### Was ist der Unterschied zwischen Gehostet und Lokal?

Normalerweise läuft das Modell auf den Maschinen des Anbieters. Lokal liegt die Datei auf deiner Festplatte, und dein Rechner arbeitet.

### Was ist der Unterschied zwischen Cloud-Modelle und Lokale Modelle?

Ein Schlüssel gehört zur Cloud-Route. Trenne beides: Cloud braucht Anmeldung und Schlüssel, lokal braucht keinen.

### Was ist der Unterschied zwischen Geht offline und Braucht Internet?

Offline kannst du chatten, eigene Dokumente nutzen und einen lokalen Server starten. Suche, Download und Updates brauchen Internet.

### Was ist der Unterschied zwischen Gehostet gewinnt bei und Lokal gewinnt bei?

Im Vergleich: Gehostet ist einfach und immer online. Lokal bringt Kontrolle und Offline-Nutzung, dafür mit Pflege.

### Was ist der Unterschied zwischen Das Programm und Das Modell?

Das Modell hat seine eigene Lizenz. LM Studio merkt an, Modelle erscheinen unter verschiedenen Lizenzen mit unterschiedlicher Offenheit.
