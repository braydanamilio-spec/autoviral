# German glossary and style rules (aistepguide.com)

Built 2026-12-07 from the real German text, not from a wish list.

**Corpus:** `site/content/de/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). Body text plus the reader-visible frontmatter fields (title, description, value, tags, anchors, glance, flow, level). Fenced code, inline code, URLs and link targets stripped; link *text* kept, so English source titles ("Context Windows") add a few English hits. Counts are raw regex matches computed with Python on that prose; rerun before relying on an exact number. German UI strings live in `site/strings.json["de"]`.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names and source titles stay as the vendor writes them. Keep established English loanwords (Token, Prompt, API, Agent, RAG, MCP, Embedding, Cache, Workflow, Checkliste, Skript, Screenshot, Chatbot, Open Source). Plural: Tokens, Prompts, Agenten, Embeddings (German plural, no apostrophe).

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **Agent**, Plural **Agenten**; **KI-Agent** on first mention and in titles | AI-Agent (1, except the n8n node name "AI-Agent-Node"); Agents (0) | Agent/Agenten 125, KI-Agent(en) 48 | Ein KI-Agent verfolgt ein Ziel über mehrere Schritte. |
| 2 | token | **Token**, Plural **Tokens**; **Eingabe-Tokens** / **Ausgabe-Tokens** | Input-/Output-Tokens (9, all in ki-agent-kosten); bare Input/Output (23; keep only in vendor price-table labels) | Tokens 242; Eingabe-/Ausgabe-Tokens 23 | 15.000 Eingabe-Tokens und 1.000 Ausgabe-Tokens pro Bericht. |
| 3 | prompt | **Prompt**, Plural **Prompts**; verb **prompten** is rare, prefer "formulieren" | Eingabeaufforderung (2) is correct only for the Windows console; Prompten (2) is fine as a noun | Prompt 531 | Bessere Prompts nennen Rolle, Aufgabe und Format. |
| 4 | system prompt | **System-Prompt** (hyphen, like Antwort-Prompt, KI-Prompt) | Systemprompt (8); System-Prompt 13 is the majority | 13 | Feste Regeln gehören in den System-Prompt. |
| 5 | context window | **Kontextfenster** (one word) | Context Window (2, in link text), Kontext-Fenster (0) | 54 | Das Kontextfenster ist ein Limit, kein Ziel. |
| 6 | context | **Kontext** | none | 66 | Gib dem Modell nur den nötigen Kontext. |
| 7 | hallucination | **Halluzination(en)**, **KI-Halluzinationen** | Fehlinformation (1) is fine as a synonym, not as a label | 65 | KI-Halluzinationen klingen oft überzeugend. |
| 8 | LLM | **LLM**; first mention "Sprachmodell (LLM)" | Large Language Model (3, only in source titles) | LLM 58, Sprachmodell(e) 31 | Ein LLM sagt das nächste Token voraus. |
| 9 | model | **Modell** | Model (19; only in "Model Context Protocol", "Model Card") | 618 | Ein kleineres Modell reicht für einfache Aufgaben. |
| 10 | AI | **KI**; "AI" only in names (NIST AI RMF, Google AI Studio, EU AI Act) | AI as a German word (0 outside names); "KI Tools" without hyphen (1) | KI very common | KI-Tools für Studenten |
| 11 | RAG | **RAG** | none | 7 files | RAG holt erst Treffer und lässt dann antworten. |
| 12 | retrieval | **Retrieval** (technical), **Suche** (plain) | Abruf (11, ambiguous) | 33 / 67 | Misst zuerst, ob das Retrieval den richtigen Chunk findet. |
| 13 | fine-tuning | **Fine-Tuning** (hyphen, both capitals) | Feinabstimmung (0), Finetuning (0), Fine-tuning (0): high-risk | 14 | Erst Prompt prüfen, dann Fine-Tuning erwägen. |
| 14 | embedding | **Embedding(s)** | Einbettung (1: "Einbettungskosten"), Vektor-Einbettung (0) | 56 | Jeder Chunk wird zu einem Embedding. |
| 15 | vector database | **Vektordatenbank** | Vector Database / Vektor-Datenbank (0) | 4 | Für große Bestände nutze eine Vektordatenbank. |
| 16 | chunk | **Chunk** (noun), **Chunking** | Textabschnitt (3) is fine in plain prose | Chunk(s) 47, Chunking 10 | Wir messen den Rang des richtigen Chunks. |
| 17 | workflow | **Workflow** for an automation object (n8n, Make, Zapier); **Ablauf** for a procedure | Arbeitsablauf (2), Arbeitsabläufe (1) | Workflow(s) 82, Ablauf 26 | In n8n startet ein Webhook den Workflow. |
| 18 | caching | **Cache** (noun), **Caching** (process), **Prompt Caching** (feature, no hyphen) | Zwischenspeicher (0, high-risk), Prompt-Caching (6); Browser-Cache is fine | Cache/Caching 99+, Prompt Caching 20 | Mit Prompt Caching sinken die Kosten für wiederholte Eingaben. |
| 19 | prompt injection | **Prompt Injection** (compounds hyphenated: Prompt-Injection-Schutz) | Prompt-Injektion (0) | 45 | Behandle fremde Texte als Daten, nicht als Anweisungen. |
| 20 | checklist | **Checkliste(n)** | Prüfliste (2), Kontrollliste (0) | 119 | Die Checkliste passt auf eine Seite. |
| 21 | API key | **API-Schlüssel** (hyphen); "Schlüssel" alone after first mention | API Key (2), API-Key (1), API Schlüssel (1: all in tags and titles) | 51 | Gib den API-Schlüssel nie in einen Chat ein. |
| 22 | rate limit | **Rate-Limit(s)** (hyphen); quota = **Kontingent** | Rate Limit (5), Rate Limiting (1), Ratenlimit (0), Quota (0) | Rate-Limit 7, Kontingent 25 | Bei 429 warte gemäß Retry-After. |
| 23 | tool | **Tool** = app or service the reader uses (**KI-Tool**, Web-Tool); **Werkzeug** = function a model calls | KI-Werkzeug(e) (13) for apps; Tool-Aufruf (4), Tool Call (0) for model calls | Tool(s) 375, Werkzeug 373 | Das Modell fragt den Werkzeugaufruf an, dein Code führt ihn aus. |
| 24 | tool call | **Werkzeugaufruf** ; the feature name **Function Calling** / **Tool Use** stays English | Tool-Aufruf (4), Funktionsaufruf (1, ok as gloss) | Function Calling 9, Werkzeugaufruf 5 | Function Calling (Tool Use) erklärt. |
| 25 | free | **kostenlos** in prose; **Gratis** only as closed compound: Gratisstufe, Gratistarif, Gratiskonto | Gratis-Stufe, Gratis-Tarif, Gratis-Limits (14, hyphenated); free-standing "Gratis" (16) only in quoted slogans | kostenlos* 243, Gratis-compounds 30 | Die Gratisstufe hat feste Limits. |
| 26 | plan / tier | **Tarif** (Gratis-, Bezahltarif); **Abo** colloquial | Free-Plan, Paket for plans (15 "Paket" = bundles, ok) | Tarif* 100 | Prüfe die Grenzen deines Tarifs. |
| 27 | open source | **Open Source** (noun), **Open-Source-Engine** (compound) | quelloffen (1, ok) | 8 | Open Source heißt nicht frei weiterverwendbar. |
| 28 | privacy | **Datenschutz** | Privatsphäre (2), Privacy (2, titles) | 132 | Prüfe die Datenschutzeinstellungen. |
| 29 | personal data | **personenbezogene Daten** (legal), **persönliche Daten** (plain) | none | 14 | |
| 30 | file / folder | **Datei**, **Ordner** | File (0), Verzeichnis (5, ok for filesystem paths) | 430 / 38 | Behalte die Originaldatei. |
| 31 | upload / download | **hochladen** / **herunterladen**; noun Upload/Download is OK | none | 59 / 19 | |
| 32 | screenshot | **Screenshot** | Bildschirmfoto (0) | 16 | |
| 33 | screen recording | **Bildschirmaufnahme** | Screen Recording (0) | 13 | |
| 34 | script | **Skript** (k), **Python-Skript** | Script (4, only "Script to Video Studio" product name) | 155 | |
| 35 | settings | **Einstellungen** | Settings (5, UI paths) | 102 | |
| 36 | transcript | **Transkript**; subtitles **Untertitel** | Mitschrift (0) | 26 / 99 | |
| 37 | user | **Nutzer** (generic masculine, see conventions) | Benutzer (6; Benutzerkonto is fine), User (3, only "User-Agent") | 29 | |
| 38 | students | **Studierende** in new text; the established title "KI-Tools für Studenten" stays | Studenten (13, mostly that title and its links) | Studierende 9 | |
| 39 | expert | **Fachperson**, **Lehrperson** (neutral nouns already used) | none | 9 / 8 | |
| 40 | email | **E-Mail** | Email (2, only the product "Cloudflare Email Routing"); bare Mail(s) (28) is colloquial: fine in running text, not in headings | 75 | |
| 41 | text-to-speech | **Text-to-Speech**; plain **Sprachausgabe** | Text-zu-Sprache (1) | 7 / 5 | |
| 42 | benchmark | **Benchmark** | Vergleichstest (0) | 9 | |
| 43 | eval | **Evaluation** / **Evals** | none | 7 / 12 | |
| 44 | automation | **Automatisierung** | Automation (1: "Automationen") | 27 | |
| 45 | template | **Vorlage** | Template (0) | 83 | |
| 46 | spreadsheet | **Tabelle**; **Tabellenkalkulation** for the software category | Spreadsheet (0) | 54 / 4 | |

## 2. Calques and stiff phrasing found

German is far less calqued than expected: no "macht Sinn", "basierend auf", "in der Lage sein" or "Lass uns eintauchen" (all 0). The real problems are the register and consistency items below.

| Found (count) | Where | Better |
|---|---|---|
| Frontmatter `value:` left in English (18 of 85 files; e.g. "Adds a quick decision framework...") | bessere-prompts-schreiben, was-sind-tokens-ki, ki-agenten-erklaert, kontextfenster-erklaert and 14 more | Translate to German ("Ergänzt ... ") |
| Bold labels with a dot vs a colon: **Lösung.** 17 / **Lösung:** 21; **Warum.** 8 / 19; **Was passiert.** 8 / 24; **Was stimmt.** 6 / 12; **Beleg.** 6 / 12 | many | Colon form: **Lösung:** |
| **Bestätigen.** (9), **So bestätigst du es.** (5), **Abhilfe.** (5) as step labels | 3 files | **So prüfst du es:** / **Lösung:** |
| "Wann das NICHT gilt/passt" in 10 variants (**Wann dieser Rat NICHT gilt.** 12, **Wann das NICHT gilt.** 9, **Wann das nicht zutrifft.** 5 ...) | 41 files | One label: **Wann dieser Rat nicht gilt:** |
| ALL-CAPS NICHT for emphasis (32 in 30 files) | many | nicht in plain text or bold; caps only inside a literal value |
| Heading **Das Wichtigste auf einen Blick** (27) vs **Das Wichtigste in Kürze** (23) vs **Das Wichtigste** (3), all translating "Key takeaways" | 53 files | **Das Wichtigste in Kürze** ("auf einen Blick" collides with the glance box) |
| Heading **FAQ** (6) vs **Häufige Fragen** (79) | 6 files | **Häufige Fragen** |
| `level:` values Fortgeschrittene Einsteiger (4) and Mittelstufe (4) for English "Intermediate" | 8 files | **Fortgeschrittene** (same as the other 9 files) |
| "Quellen (geprüft am 2026-12-02)" (14, bold line or heading); "Geprüft am ..." (2-3) | 13 files | `## Quellen` heading, then **Zuletzt geprüft: YYYY-MM-DD.** |
| Du vs Sie: legal pages datenschutz, nutzungsbedingungen, cookie-richtlinie, urheberrecht-und-entfernung, haftungsausschluss, affiliate-hinweis, ki-inhalte-hinweis, barrierefreiheit, impressum use formal Sie/Ihr (167 + 128 forms); all 85 articles, 10 resources and kontakt, ueber-uns, zusammenarbeit use du | 9 pages | Rewrite in du (voice below) |
| Currency: "2 $" (10, one file) vs US-Dollar (6) vs USD (2) | ki-agent-kosten, chatgpt-claude-gemini-vergleich | US-Dollar in prose, USD in table headers, never "$" |
| "30 Prozent" (7) vs "24,4 %" (16) | 6 files | **%** with a space |
| "5. Dezember 2026" (5) next to ISO dates (42) | 4 files | **2026-12-05** |
| Gratis-Stufe (6) vs Gratisstufe (4), Gratis-Tarif vs Gratistarif (18) | 6 files | closed compound |
| Studenten (13) vs Studierende (9) vs Lehrperson/Fachperson | 8 files | see term 38 |
| "Tool-Gate" (10) | prompt-injection-schutz | Fine as a product-neutral term; on first use gloss it: "Tool-Gate (eine Prüfstelle vor jedem Werkzeugaufruf)" |

## 3. Conventions

- **Register:** **du** (lowercase also in letters and bold: du, dein, dir, dich) for the reader (3.118 forms, 97 of 107 files); **wir** for the site (324). Never Sie/Ihr for the reader; quoted example texts may keep Sie (the e-mail opener "Ich hoffe, es geht Ihnen gut"). 3rd-person "sie/ihr" stays lowercase mid-sentence.
- **Gender:** no Gendersternchen, Doppelpunkt or Binnen-I (0 uses). Neutral nouns where one exists already (Lehrperson, Fachperson, Studierende, Fachleute); generic masculine is tolerated for Nutzer, Leser, Entwickler. Do not start mixing "Leser:innen" in.
- **Thousands separator:** dot, **1.000 / 100.000 Tokens** (71 uses); never comma-grouped (0 real uses; the "1,000.5" in dokumente-mit-ki-uebersetzen is a deliberate example of parsing).
- **Decimal separator:** comma, **0,75 / 3,4 % / 2,50 US-Dollar** (17 uses). Dots stay only in version numbers (Python 3.9, Sonnet 5.5), file or code values, and literal frame rates quoted from a UI. Stray dot-decimal in prose: "23.976" in srt-untertitel-kostenlos-erstellen (write 23,976).
- **Percent:** **24,4 %** with a space (DIN 5008). "Prozent" only in spoken-style sentences.
- **Money:** amount, space, currency: **3,00 US-Dollar**, "2 USD pro Million" in tables. No "$".
- **Dates:** ISO **YYYY-MM-DD** (42 uses), in prose too: "geprüft am 2026-12-02", "Stand 2026-12-02". Historic dates may use the long form ("26. Januar 2023" for a vendor release); a verification date never does.
- **Quotation marks:** German **„…“** (530 uses), nested **‚…‘** (4). English “…” (0) and »…« (0) are not used. Straight "..." appear only in English sample prompts and one HTML attribute: leave them.
- **Dashes:** the site uses no en/em dashes in German prose (0); use colon, comma or a new sentence. Ranges: "130 bis 140".
- **Spelling:** current Duden: dass (437), ß after long vowels (626 words with ß), no ae/oe/ue substitutes, no daß (all 0).
- **Abbreviations:** write "zum Beispiel" (29) in prose; "z. B." (1) only with a space and only in tables; no "z.B." / "d.h." (0). "bzw." (12) is fine.
- **Units:** space between number and unit: **60 Sekunden, 10 GB, 1080 x 1920, -14 LUFS**.
- **Compounds:** hyphen when an English term meets a German one: KI-Tool, KI-Agent, API-Schlüssel, System-Prompt, Rate-Limit, Open-Source-Engine, Eingabe-Tokens, Claude-Code-Spickzettel. Closed when both parts are German: Kontextfenster, Werkzeugaufruf, Gratistarif, Datenschutzerklärung. Feature names stay two words: Prompt Caching, Prompt Injection, Function Calling, Tool Use.
- **Labels:** the sources section is the heading **`## Quellen`** followed by **`Zuletzt geprüft: YYYY-MM-DD.`**. Bold step labels end with a **colon inside** the bold: **Lösung:**, **Warum:**, **Was passiert:**.
- **English inside German prose:** only the loanwords in section 1, product and plan names, source titles in link text, and quoted sample prompts. All frontmatter fields must be German (18 `value:` fields were English at the time of the count).

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`, so every pattern also compiles on Python 3.11+. Run them on prose only: strip frontmatter keys other than title, description, value, tags, anchors, glance, flow and level, plus fenced code, inline code, URLs and link targets. Hits at the time of writing (raw): KI-Werkzeug 13, Input-Tokens 9, Sie/Ihr in legal pages 167 + 128, Das Wichtigste headings 30, bold-label dot forms 45 + 19, Wann-das-NICHT labels 41, NICHT 32, Quellen line 14, Gratis- 14, Prozent 7, `$` 10, long 2026 dates 6, FAQ 6, English value 18, Systemprompt 8, Prompt-Caching 6, Rate Limit 6, Benutzer 6; 1-4 hits each for the rest. Zero-hit rules (Feinabstimmung, Zwischenspeicher, comma thousands, curly quotes, z.B., ASCII umlauts, capitalised Du) are high-risk calques that machine translation tends to produce.

```json
[
  {"discouraged": "KI-Werkzeug\\w*", "preferred": "KI-Tool / KI-Tools (Werkzeug nur für Funktionen, die ein Modell aufruft)"},
  {"discouraged": "(?<![\\w-])(?:Input|Output)-Tokens?\\b", "preferred": "Eingabe-Tokens / Ausgabe-Tokens"},
  {"discouraged": "\\b(?:der|den|dem|dein|mein|ein|im) (?:Input|Output)\\b", "preferred": "Eingabe / Ausgabe"},
  {"discouraged": "Tool-Aufruf\\w*|Tool[- ]Calls?\\b", "preferred": "Werkzeugaufruf"},
  {"discouraged": "Systemprompt\\w*", "preferred": "System-Prompt"},
  {"discouraged": "Prompt-Caching", "preferred": "Prompt Caching"},
  {"discouraged": "Rate Limit(?:s|ing)?\\b", "preferred": "Rate-Limit / Rate-Limits"},
  {"discouraged": "Feinabstimmung|Fine tuning|Finetuning|Fine-tuning", "preferred": "Fine-Tuning"},
  {"discouraged": "Zwischenspeicher\\w*", "preferred": "Cache"},
  {"discouraged": "Einbettung\\w*", "preferred": "Embedding"},
  {"discouraged": "Arbeitsablauf|Arbeitsabläufe\\w*", "preferred": "Workflow (Automatisierung) oder Ablauf (Vorgehen)"},
  {"discouraged": "Prüfliste\\w*|Kontrollliste\\w*", "preferred": "Checkliste"},
  {"discouraged": "API[ -]Keys?\\b|API Schlüssel\\w*", "preferred": "API-Schlüssel"},
  {"discouraged": "Context[- ]Windows?\\b|Kontext[- ]Fenster", "preferred": "Kontextfenster"},
  {"discouraged": "(?<![\\w-])Benutzer(?:s|n|innen)?\\b", "preferred": "Nutzer"},
  {"discouraged": "\\bKI (?:Agent|Tool|Modell|Assistent|Prompt)\\w*", "preferred": "KI-Agent, KI-Tool, KI-Modell, KI-Assistent, KI-Prompt"},
  {"discouraged": "Text-zu-Sprache", "preferred": "Text-to-Speech"},
  {"discouraged": "Gratis-(?=[A-ZÄÖÜ])", "preferred": "Gratis als geschlossene Zusammensetzung: Gratisstufe, Gratistarif, Gratiskonto, Gratislimits"},
  {"discouraged": "(?<=[a-zäöüß,;] )(?<!erreicht )(?<!haben )Sie\\b", "preferred": "du (Sie nur in zitierten Beispielen)"},
  {"discouraged": "(?<=[a-zäöüß,;] )Ihr(?:e[nmrs]?)?\\b|(?<!geht )\\bIhnen\\b", "preferred": "dein / deine / dir"},
  {"discouraged": "(?<=[a-zäöüß,;] )(?:Du|Dein(?:e[nmrs]?)?|Dir|Dich)\\b", "preferred": "du / dein / dir / dich (klein, auch in Anreden)"},
  {"discouraged": "\\d Prozent\\b|\\d%", "preferred": "N % (mit Leerzeichen, z. B. 24,4 %)"},
  {"discouraged": "\\d ?\\$|\\$ ?\\d", "preferred": "N US-Dollar im Fließtext, N USD in Tabellen (z. B. 3,00 US-Dollar)"},
  {"discouraged": "\\b\\d{1,2}\\. (?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember) 2026\\b", "preferred": "YYYY-MM-DD (z. B. 2026-12-05)"},
  {"discouraged": "(?<![\\d.,])\\d{1,3}(?:,\\d{3}){2,}(?![\\d,])", "preferred": "Punkt als Tausendertrenner (1.000.000)"},
  {"discouraged": "“[^”\\n]{1,80}”", "preferred": "„…“ (deutsche Anführungszeichen)"},
  {"discouraged": "z\\.B\\.|d\\.h\\.|u\\.a\\.|\\bdaß\\b", "preferred": "zum Beispiel / das heißt / unter anderem / dass (sonst z. B. mit Leerzeichen)"},
  {"discouraged": "\\b(?:fuer|ueber|koennen|moeglich\\w*|muessen|waehrend|natuerlich|Loesung\\w*|Schluessel\\w*|Pruefung\\w*)\\b", "preferred": "echte Umlaute ä, ö, ü"},
  {"discouraged": "Quellen \\(geprüft am|(?m:^\\*{0,2}Geprüft am \\d{4})", "preferred": "## Quellen, danach 'Zuletzt geprüft: YYYY-MM-DD.'"},
  {"discouraged": "(?m:^#+ +FAQ\\s*$)", "preferred": "Häufige Fragen"},
  {"discouraged": "(?m:^#+ +Das Wichtigste(?: auf einen Blick)?\\s*$)", "preferred": "Das Wichtigste in Kürze"},
  {"discouraged": "\\*\\*(?:Lösung|Warum|Was passiert|Was stimmt|Beleg)\\.\\*\\*", "preferred": "**Lösung:** (Doppelpunkt statt Punkt in Fettlabels)"},
  {"discouraged": "\\*\\*(?:Bestätigen\\.|So bestätigst du es\\.|Abhilfe[.:])\\*\\*", "preferred": "**So prüfst du es:** bzw. **Lösung:**"},
  {"discouraged": "\\*\\*Wann das (?:NICHT|nicht) (?:gilt|passt|zutrifft)[.:]\\*\\*|\\*\\*Wann dieser Rat (?:NICHT (?:gilt|passt)|nicht (?:passt|zutrifft))[.:]\\*\\*|\\*\\*Wann dieser Rat nicht gilt\\.\\*\\*|(?m:^#+ +(?:Wann das (?:NICHT|nicht) (?:gilt|passt)|Wann dieser Rat NICHT (?:gilt|passt))\\s*$)", "preferred": "**Wann dieser Rat nicht gilt:**"},
  {"discouraged": "\\bNICHT\\b", "preferred": "nicht (fett statt Großbuchstaben)"},
  {"discouraged": "Fortgeschrittene Einsteiger|\\bMittelstufe\\b", "preferred": "Fortgeschrittene"},
  {"discouraged": "(?m:^[ \\t]*(?:Adds|A) [a-z])", "preferred": "deutsche Fassung des Frontmatter-Felds value"}
]
```
