# Italian glossary and style rules (aistepguide.com)

Built 2026-12-08 from the real Italian text, not from a wish list.

**Corpus:** `site/content/it/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). Body prose is what `scripts/article_qa.py lang it` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept (English source titles such as "What are tokens and how to count them" stay in link text and are not errors). Front matter is only checked for English sentences. Counts are raw regex matches ("hits, files") on that prose across all three folders unless "art" says articles only; rerun before relying on an exact number. UI strings live in `site/strings.it.json` (there is no `site/apps/i18n/it.json`).

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels (often quoted in English: «Add files», "Improve the model for everyone"), plan names (Free, Plus, Pro), API parameter names and source titles stay as the vendor writes them. Keep established loanwords in Latin script, unchanged: token, prompt, API, LLM, RAG, MCP, embedding, chunk, cache, chatbot, script, webhook, benchmark, fine-tuning, prompt engineering, prompt caching, prompt injection, function calling, checklist, cheat sheet, file, app, privacy, backup, log, repository, open source. **English loanwords are invariable in the plural** (i token, i prompt, gli embedding, i file, le email, le checklist, gli script): "tokens", "embeddings", "scripts" have 0 hits outside English titles. Gender and articles: **il** token, **il** prompt, **l'API / un'API / le API**, **l'LLM / un LLM / gli LLM** (elle-elle-emme), **il** RAG, **l'**MCP, **la** cache, **la** checklist, **la** prompt injection, **il** fine-tuning, **lo / gli** script, **il** workflow (0 deviations except "la API reference", a doc name).

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **agente**, **agente IA** / **agenti IA** on first mention and in titles (resource "Checklist per progettare agenti IA", slug agenti-ia) | AI agent, agente AI (0, high-risk); agente di IA (5 in 4 art) tolerated, do not add more | agente/i 150 in 28 art, agente IA 22 in 13 art | Un agente IA sceglie da sé il passo successivo. |
| 2 | token | **token**, invariable (i token); **token di input** / **token di output** | tokens (0 outside English titles), token in ingresso / in uscita (5, one article: errore-429) | token 219 in 36 art, token di input/output 23 | Il passo 5 invia circa 3.000 token di input. |
| 3 | prompt | **prompt**, invariable (il prompt, i prompt); "istruzione" for a plain instruction | la prompt (0; "la prompt injection" is the injection), prompts (1, an MCP spec gloss) | prompt 427 in 66 art | Un buon prompt indica ruolo, compito e formato. |
| 4 | system prompt | **prompt di sistema**; "istruzioni di sistema" is fine as a description | system prompt (4 in 4 art), prompt del sistema (0) | 16 in 9 art | Metti le regole fisse nel prompt di sistema. |
| 5 | context window | **finestra di contesto** | context window, finestra contestuale (0, high-risk) | 46 in 34 art | La finestra di contesto è un limite, non un obiettivo. |
| 6 | hallucination | **allucinazione / allucinazioni** | hallucination (0 in prose; glossary entry name only) | 65 in 41 art | Le allucinazioni suonano sicure di sé. |
| 7 | LLM | **LLM** (l'LLM, gli LLM); first mention **modello linguistico** or **grande modello linguistico (LLM)** | modello di linguaggio (0) | LLM 38 in 14 art, modello linguistico 24, grande modello linguistico 8 | Un LLM prevede il token successivo. |
| 8 | AI | **IA** (l'IA); "AI" only in names (Google AI Studio, AI Act, NIST AI RMF, AI Step Guide) | l'AI, strumenti AI (0 in prose); intelligenza artificiale spelled out (5, fine once as a gloss and in legal pages) | IA 766 in 81 art; AI 50, all names | Usare l'IA in sicurezza. |
| 9 | AI tool / AI model | **strumento di IA** (UI: "Strumenti di IA gratuiti"), **modello IA** tolerated | strumenti IA (25 in 21 art) tolerated in existing text, use "di IA" in new text | strumenti di IA 30, strumento/i 659 | Gli strumenti di IA gratuiti cambiano spesso limiti. |
| 10 | generative AI | **IA generativa** | AI generativa (0) | 9 | L'IA generativa può inventare fonti. |
| 11 | RAG | **RAG** (il RAG); first mention **retrieval-augmented generation (RAG)** with an Italian gloss | la RAG (0) | RAG 51 in 11 art, il RAG 10 | Il RAG recupera i passaggi prima di rispondere. |
| 12 | fine-tuning | **fine-tuning** (hyphen) | fine tuning, finetuning, addestramento fine (0, high-risk); messa a punto (1) tolerated as a gloss | 11 in 4 art | Prova il prompt prima di pensare al fine-tuning. |
| 13 | embedding | **embedding**, invariable (gli embedding) | embeddings (0), impronta numerica (1, as a gloss only) | 49 in 5 art | Ogni chunk diventa un embedding. |
| 14 | chunk | **chunk**, invariable, glossed once as **blocco** ("dividi in blocchi (chunk)") | frammento (6) and pezzo used loosely: fine in plain prose, not as the RAG term | chunk 27 in 3 files (tutorial-rag, rag-ia, checklist-rag) | Ogni chunk conserva titolo e fonte. |
| 15 | vector database | **database vettoriale** | vector database / vector store (1, a resource), banca dati vettoriale (0) | 4 in 2 art | Per un prototipo non serve un database vettoriale. |
| 16 | workflow | **flusso di lavoro** (generic, resource title "Checklist del flusso di lavoro IA gratuito"); **workflow** only for a product object (workflow n8n, file di workflow di GitHub Actions) | none flagged | flusso di lavoro 7 + slugs, workflow 7 (all n8n / GitHub Actions) | In n8n, un webhook avvia il workflow. |
| 17 | caching | **prompt caching** (the feature), **la cache** (feminine), **in cache** | caching dei prompt, il cache, Prompt Caching (0, high-risk) | prompt caching 17 in 9 art, cache 54, caching 49 | Con il prompt caching l'input ripetuto costa meno. |
| 18 | prompt injection | **prompt injection** (la prompt injection) | iniezione di prompt (0, high-risk) | 33 in 22 art | Tratta il testo esterno come dato, non come ordine. |
| 19 | checklist | **checklist**, feminine, invariable (also resource titles) | lista di controllo (1), check-list (0) | 88 in 61 art | La checklist sta in una pagina. |
| 20 | cheat sheet | **cheat sheet** (two words, as in the UI: res_sub, hero_sub, sample_cta2); resource titles stay **Guida rapida ai token**, **Scheda Claude Code**, **scheda rapida** | cheat-sheet (1, UI hero_sub2), foglio riassuntivo / foglietto as link text to the resources (3 in 2 art) | prose 4, UI 6 | Tieni il cheat sheet di una pagina accanto alla tastiera. |
| 21 | API key | **chiave API**, pl. **chiavi API** | chiave di API, API key (0) | 39 in 14 art | Una chiave per progetto, mai nel repository. |
| 22 | tool / tool use | **strumento**, **uso degli strumenti**, **chiamata a uno strumento**; MCP primitive name **tool** in bold where the spec is described | tool calling, "agente che usa tool" (1); "tool use" only as a gloss beside function calling | uso degli strumenti 6, chiamate agli strumenti 7 | A ogni chiamata a uno strumento l'agente reinvia la cronologia. |
| 23 | function calling | **function calling** (il function calling) | chiamata di funzione (0) | 6 in 3 art | Il function calling permette al modello di chiedere uno strumento. |
| 24 | rate limit | **limite di frequenza** (API); **limiti di utilizzo** (consumer plans) | limite di richieste (2: one article, privacy page), rate limit (0) | 4 + 3 | Rispetta Retry-After dopo un limite di frequenza. |
| 25 | retry / backoff | **nuovo tentativo / ritentare**, **backoff esponenziale**; "retry" only in code names and the slug | none flagged | tentativi 8, backoff 6 | Riprova con un backoff esponenziale. |
| 26 | input / output | **input** / **output** (dominant Italian tech usage, invariable) | ingresso / uscita fine for audio and signals | input 126, output 143 | L'output costa più dell'input. |
| 27 | free plan | **piano gratuito**, **piano a pagamento** | livello gratuito / a pagamento (7 in 3 art), free tier (0) | 45 in 14 art / 11 | Conosci il prezzo reale del piano gratuito. |
| 28 | free (adj.) | **gratuito/a** (233) and **gratis** (25, adverb, titles, the "Gratis" tag) both fine | none flagged | | Strumenti gratuiti per montare video. |
| 29 | provider | **fornitore** | provider (36 in 7 art, mostly token/caching articles) tolerated; use fornitore in new text | fornitore/i 130 in 39 art | Leggi le condizioni del tuo fornitore. |
| 30 | phone / computer | **telefono**, **computer**, **portatile** | smartphone, cellulare, laptop (0, high-risk) | telefono 40, computer 46, portatile 13 | Funziona sul tuo computer, offline. |
| 31 | video | **video**, invariable | videos, vídeo (0) | 181 | Comprimi il video senza perdere qualità. |
| 32 | email | **email**, invariable (le email) | e-mail (2 art + UI form label and privacy text), emails (0), posta elettronica (1, legal) | 78 in 24 art | Scrivere email con l'IA. |
| 33 | privacy | **privacy** (the Italian standard: Garante privacy, informativa sulla privacy); **riservatezza** for confidentiality of content | none flagged | privacy 85, riservatezza 15 | Controlla le impostazioni sulla privacy. |
| 34 | app | **app** (invariable); **applicazione** in legal and developer text | none flagged | app 172, applicazione 17 | Controlla chi ha pubblicato l'app. |
| 35 | settings | **impostazioni** | settings (English UI names only) | 154 | Apri le impostazioni dell'account. |
| 36 | file / folder | **file** (invariable), **cartella**; **directory** only for the Unix term | files (1, an English UI label) | file 508, cartella 58 | Conserva il file originale. |
| 37 | download / upload | **scaricare** / **caricare**; download as a noun tolerated | upload (0) | scaricare 35, caricare 133, download 10 | Caricare il file lo consegna a terzi. |
| 38 | screenshot | **screenshot** (9 art); **schermata** for a screen of an app | none flagged | 12 / 10 | Non incollare chiavi in uno screenshot. |
| 39 | open source / self-hosting | **open source**; **self-hosted** (n8n's term) | codice aperto (0) | 8 / 2 art | n8n self-hosted o in cloud. |
| 40 | prompt engineering | **prompt engineering** (loanword) | ingegneria dei prompt (0, high-risk) | 31 in 25 art | Le basi del prompt engineering. |
| 41 | spreadsheet | **foglio di calcolo**, **cartella di lavoro** (Excel workbook) | spreadsheet (0) | 2 + 4 | Un modello non vede la tua cartella di lavoro. |
| 42 | node / trigger | **nodo**, **trigger** (n8n UI) | attivatore (2) tolerated as a gloss | nodo/i 18, trigger 14 | Il nodo Webhook fa da trigger. |
| 43 | logs | **log** for servers and cron, **registro** otherwise | none | log 38, registro 35 | Scrivi i log su stderr. |
| 44 | level (front matter) | **Principiante**, **Intermedio** | Beginner (1 file: bloccare-crawler-ia-robots-txt), Intermediate (3: costo-di-un-agente-ia, prompt-injection-come-limitarla, tutorial-rag-passo-passo); 12 articles have no `level:` | 55 / 14 | level: Principiante |
| 45 | page names | **Informativa sulla privacy**, **Termini di utilizzo**, **Cookie Policy**, **Esclusione di responsabilità**, **Note legali** (as in the page titles) | UI `terms` says "Condizioni d'uso" while the page is "Termini di utilizzo" | | Consulta l'Informativa sulla privacy. |

## 2. Calques and stiff phrasing found

The Italian is clean at word level: no "fare senso" (0; "ha senso" 2), "in termini di" (0), "performance" (0), "settare" (0), "processare" (0), "randomico" (0), "è importante notare" (0); accents are right (perchè, pò, qual'è, E': 0) and there are no em or en dashes (0). The problems are label drift, ALL-CAPS emphasis, a few English leftovers and number formats.

| Found (count) | Where | Better |
|---|---|---|
| The "When this does not apply" label in eight shapes: **Quando questo NON vale.** 13, **Quando questi consigli NON valgono.** 7 / **...:** 4, **Quando questo consiglio NON vale.** 5, **Quando questo consiglio NON si applica.** 3, **Quando NON vale.** 3, **Quando NON si applica.** 2, plus headings "### Quando questo NON vale" (3) and "## Quando questi consigli non si applicano" (2) | 44 articles | One label, lowercase, colon inside the bold: **Quando questo non vale:** |
| ALL-CAPS NON for emphasis (43 in 41 files), almost all inside that label | 41 articles | non in lowercase; caps only inside a literal value ("NON INDICATO") |
| Bold step labels drift: **Perché:** 19 / **Perché.** 8; **Che cosa succede:** 17 / **Cosa succede.** 8 / **Cosa succede:** 7; **Rimedio:** 14 / **Rimedio.** 13 / **Come si corregge:** 10 / **Soluzione.** 6 / **Come si risolve:** 4 / **Correzione.** 3; **Conferma.** 9 / **Come confermare:** 5 / **Come verificare.** 5; **Che cosa è vero:** 6 / **Cosa è vero.** 6 / **Cosa è vero:** 6; **Prove:** 6 / **Prova.** 6 / **Prova:** 6 | 5 articles (symptom/myth formats) | **Perché:**, **Che cosa succede:**, **Rimedio:**, **Come verificare:**, **Che cosa è vero:**, **Prove:** |
| Closing headings: **Domande frequenti** 76 vs **FAQ** 9; **Punti chiave** 46 vs **Punti chiave da ricordare** 6 / **In sintesi** 1 (resources: **Da ricordare** 2); **Approfondimento** 31 vs **Per approfondire** 5 | 23 articles | ## Domande frequenti, ## Punti chiave, ## Approfondimento ("Approfondimento per esperti" (4) is a separate, allowed section) |
| Sources line: `**Fonti (controllate il 2026-12-02)**` bold (10) vs the same as `### Fonti (...)` heading (2) | 12 flagship articles | Keep the bold line; never a heading. The page template adds "Fonti e approfondimenti" and "Ultima verifica" from front matter |
| Quotation marks: straight "..." 395 in 64 articles vs « » 135 in 16 articles and all legal pages; curly “ ” 0. Each file is internally consistent | 80 files | « » for new text (Italian editorial norm, legal pages); nested “ ”. Straight " tolerated in existing articles until a sweep; never mix both in one file. Not linted (would flag 64 articles) |
| Verification dates in long form: "letta il 5 dicembre 2026", "consultata il 5 dicembre 2026" (4) next to ISO (41 in 30 art) | bloccare-crawler, costo-di-un-agente-ia, usare-ia-per-saggi | 2026-12-05. Historic or legal dates keep the long form ("26 gennaio 2023", "in vigore dal 9 aprile 2026") |
| Money: "$2 per milione di token" (10, one article), "5 dollari statunitensi", "2 dollari" (5) | costo-di-un-agente-ia, chatgpt-vs-claude-vs-gemini, come-ottenere-chiave-api-gemini | "2 dollari" in prose; table headers "Prezzo (USD per milione di token)" with bare numbers 0,10 / 2,00 |
| Percent in words after digits: "3,4 per cento", "60 per cento", "40 per cento" (3; accessibility page 1) vs "31,6%" (19) | ocr-gratis, simulare-colloquio | 3,4% with no space |
| Run-on thousands: "57000", "96000 Hz" (2) vs point (68 in 15 art: 1.000, 100.000) | ocr-gratis, normalizzare-volume-audio | 57.000, 96.000 Hz |
| "system prompt" left in English (4) next to "prompt di sistema" (16) | function-calling, tradurre-documenti, markdown-per-prompt, json-affidabile | prompt di sistema |
| "livello gratuito / a pagamento" (7) next to "piano gratuito" (45) | come-ottenere-chiave-api-gemini, copyright-musica, strumenti-ia-gratuiti | piano gratuito / piano a pagamento |
| Second person plural in one article: "Scegliete ... nei vostri post", "Avvisate tutti" (3) in a tu text | truffe-voce-clonata-ia | tu: "Scegli qualcosa che non si veda nei tuoi post", "Avvisa tutti" |
| UI strings: "e-mail" (form label, privacy note) vs "email" in prose (78); "cheat-sheet" (hero_sub2) vs "cheat sheet" (5 other keys); `terms` = "Condizioni d'uso" vs page title "Termini di utilizzo" | `site/strings.it.json` | email, cheat sheet, Termini di utilizzo |
| Front matter `level: Beginner` (1) and `Intermediate` (3) | see term 44 | Principiante / Intermedio |
| Front matter `value:` left in English (9 articles; `article_qa.py lang it` reports these as errors) | allucinazioni-ia-cosa-sono, chatgpt-vs-claude-vs-gemini-quale-scegliere, flusso-di-scrittura-con-ia-per-blog, guida-prompt-engineering-principianti, ia-per-articoli-scientifici-leggere-papers, ia-per-excel-formule-e-fogli-di-calcolo, ia-per-studenti-strumenti-gratuiti, strumenti-ia-gratuiti-flusso-di-lavoro, tutorial-server-mcp-per-principianti | Translate into Italian |

## 3. Conventions

- **Register:** **tu** for the reader everywhere in guides and resources (tu/ti/tuo/tua 1.260 forms in all 85 articles; voi 1 article; Lei 0 as address; the 7 "La sua" hits are "its"). Imperatives are tu: usa, controlla, incolla, prova. **noi** for the site (343 forms). **Legal pages** (cookie-policy, informativa-sulla-privacy, termini-di-utilizzo, esclusione-di-responsabilita, accessibilita, informativa-contenuti-ai, informativa-affiliazione, copyright-e-rimozione, note-legali) keep their formal-impersonal register: "l'utente" (57 uses), "il Sito", "noi", "si visita"; no tu except cookie-policy (3 stray "ti", align to "l'utente" when the page is next edited). chi-siamo, collaborazioni and contatti are friendly pages and use tu.
- **Inclusive forms:** generic masculine ("gli utenti", "gli studenti") plus epicene nouns ("le persone", "chi usa"). No schwa (ə), asterisk or "-*" forms (0); do not add them.
- **Loanwords:** Latin script, roman type (no italics), invariable in the plural, gender as in the header. Gloss once in Italian when a beginner may not know the term: "chunk (blocchi)", "embedding (impronta numerica)".
- **Quotation marks:** « » for quoted words, sample phrases and UI labels in new text; nested “ ”. Straight " only in code, HTML attributes and existing articles not yet swept. Apostrophe is straight ' (0 curly).
- **Accents and spelling:** acute on closed e (perché, poiché, né, sé), grave elsewhere (è, più, già, così, può); "po'" with apostrophe; "qual è" without apostrophe; capital È, never E'. "Cos'è" and "Che cos'è" both fine (22 / 16); "cosa" and "che cosa" both fine in prose, but labels use **Che cosa** (see section 2). Sentence case in titles and headings.
- **Thousands separator:** point from four digits (**1.000**, **100.000 token**, **1.048.576 byte**); never comma-grouped, never a bare run of 5 or more digits. Years and model numbers excepted.
- **Decimal separator:** comma (**0,75**, **31,6%**, **0,10**; 57 uses). Points stay in version numbers (Sonnet 5.5, Python 3.9, WCAG 2.2, JSON-RPC 2.0) and literal code values.
- **Percent:** **24,4%** with no space (19 uses); never "per cento" after digits.
- **Money:** prose "**2 dollari**", "**5 €**" (number, space, symbol for euro); table headers carry the unit ("USD per milione di token") so cells are bare numbers. Never "$2".
- **Dates:** ISO **AAAA-MM-GG** (41 uses) for verification, "controllate il", "consultata il", "al" dates. A historic or legal date keeps the long form without leading zero ("26 luglio 2024", "Regolamento (UE) 2024/1689").
- **Units:** space between number and unit: **60 s, 5 min, 400 ms, 10 MB, 96.000 Hz, -14 LUFS** (24 uses, 0 without space); dimensions "1080 x 1920".
- **Dashes and ellipsis:** no em or en dashes (0); use colon, comma or a new sentence. Ranges "da 130 a 140" or "130-140" in tables. "..." only inside quoted UI text (9).
- **Compounds:** hyphen in fine-tuning, few-shot, self-hosted, open-weight; two words in prompt caching, prompt injection, prompt engineering, function calling, cheat sheet; one word checklist, chatbot, webhook.
- **Labels:** **Quando questo non vale:**, **Perché:**, **Che cosa succede:**, **Rimedio:**, **Come verificare:**, **Che cosa è vero:**, **Prove:**, **Risultato atteso:** (25), **Usalo quando:** (8), **Variante:** (8) all end with a colon inside the bold. Sources line inside the article (flagship format only): **Fonti (controllate il AAAA-MM-GG)** in bold followed by a list. Site UI labels: "Ultima verifica", "Fonti e approfondimenti", "Domande frequenti", "In questa pagina", "Punti chiave" (fig3_alt), "min di lettura".
- **Section headings:** **Domande frequenti** (76), **Punti chiave** (46), **Approfondimento** (31; "Approfondimento per esperti" allowed). Q&A inside FAQ may use **D:** / **R:**.
- **English inside Italian prose:** only the loanwords above, product and plan names, source titles in link text, quoted UI labels and sample prompts. All front matter fields must be Italian (level, value, tags, glance, flow).

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. `scripts/article_qa.py lang it` runs them on article prose only (fenced code, inline code, URLs and link targets stripped) and counts one warning per rule per article. Article warnings at the time of writing: label and heading drift 49 (one merged rule: 44 "Quando" labels, 5 step-label articles, 23 heading articles, overlapping), system prompt 4, livello gratuito 3, token in ingresso 3, cheat-sheet / foglio riassuntivo link text 2, dates 3, e-mail 2, per cento 2, run-on thousands 2, and 1 each for stray NON, tool calling, limite di richieste, lista di controllo, voi, "$", calques. High-risk rules with 0 hits today: plural loanwords, fine-tuning and prompt engineering variants, iniezione di prompt, context window, caching variants, vector database, chiave di API, article/gender slips, "AI" for IA, smartphone/cellulare, Spanish/Portuguese carry-overs, Lei address, accent errors, dashes, English labels.

```json
[
  {"discouraged": "\\*\\*Quando (?!questo non vale:\\*\\*)(?:questo|questi|NON|non)[^*\\n]{0,30}?(?:vale|valgono|applica|applicano)[.:]?\\*\\*|(?m:^#{2,3} +Quando (?:questo|questi)\\b[^\\n]*(?:vale|valgono|applica|applicano)\\s*$)|\\*\\*(?:Perché|Che cosa succede|Cosa succede|Rimedio|Soluzione|Correzione|Conferma|Come verificare|Come confermare|Che cosa è vero|Cosa è vero|Prova|Prove)\\.\\*\\*|\\*\\*(?:Cosa succede|Come si corregge|Come si risolve|Soluzione|Correzione|Come confermare|Conferma|Cosa è vero|Prova):\\*\\*|(?m:^#{2,3} +(?:FAQ|Domande e risposte|Domande comuni|Punti chiave da ricordare|Da ricordare|In sintesi|Riepilogo|Per approfondire|Per saperne di più|Letture consigliate)\\s*$)|(?m:^#{2,3} +Fonti\\b)", "preferred": "etichette fisse: **Quando questo non vale:** (non minuscolo), **Perché:**, **Che cosa succede:**, **Rimedio:**, **Come verificare:**, **Che cosa è vero:**, **Prove:** (due punti dentro il grassetto); titoli ## Domande frequenti, ## Punti chiave, ## Approfondimento; **Fonti (controllate il AAAA-MM-GG)** in grassetto, non come titolo"},
  {"discouraged": "(?<!Quando )(?<!questo )(?<!questi )(?<!consiglio )(?<!consigli )\\bNON\\b(?! INDICATO)", "preferred": "non in minuscolo (maiuscolo solo dentro un valore letterale, es. NON INDICATO)"},
  {"discouraged": "\\b[Ee]-mails?\\b|\\b[Ee]mails\\b|\\bposta elettronica\\b", "preferred": "email (senza trattino, invariabile: le email)"},
  {"discouraged": "(?<!What are )\\btokens\\b|\\bembeddings\\b|\\bchatbots\\b|\\bscripts\\b|\\bwebhooks\\b|\\bbenchmarks\\b|\\bdatasets\\b", "preferred": "prestiti inglesi invariabili al plurale: i token, gli embedding, i chatbot, gli script"},
  {"discouraged": "\\bsystem prompts?\\b|\\bprompt del sistema\\b|\\bmessaggi? di sistema\\b", "preferred": "prompt di sistema (istruzioni di sistema va bene come descrizione)"},
  {"discouraged": "\\btoken (?:in|di) (?:ingresso|entrata|uscita)\\b|\\btoken in (?:input|output)\\b", "preferred": "token di input / token di output"},
  {"discouraged": "\\btool calling\\b|\\bagent[ei] che usa(?:no)? tool\\b|\\bchiamat[ae] (?:a|di) funzion[ei]\\b", "preferred": "uso degli strumenti / chiamata a uno strumento; function calling come nome della funzione"},
  {"discouraged": "\\blivell[oi] (?:gratuit[oi]|a pagamento)\\b|\\bfree tier\\b|\\bpian[oi] grati?s\\b|\\bfascia gratuita\\b", "preferred": "piano gratuito / piano a pagamento"},
  {"discouraged": "\\blimit[ei] di (?:richieste|velocità)\\b|\\brate limits?\\b|\\blimit[ei] di tasso\\b", "preferred": "limite di frequenza (API) / limite di utilizzo (piani dell'app)"},
  {"discouraged": "\\bcheat-sheets?\\b|\\[(?:il |nostro )?(?:fogli[o]? riassuntiv[oi]|foglietto)\\b[^\\]\\n]*\\]", "preferred": "cheat sheet (due parole, invariabile) o il titolo della risorsa nel testo del link: Guida rapida ai token, Scheda Claude Code"},
  {"discouraged": "\\blist[ae] di (?:controllo|verifica)\\b|\\bcheck-list\\b|\\bcheck list\\b", "preferred": "checklist (femminile: la checklist)"},
  {"discouraged": "\\b[Ff]ine tuning\\b|\\b[Ff]inetuning\\b|\\baddestramento fine\\b|\\bmessa a punto fine\\b|\\bperfezionamento del modello\\b", "preferred": "fine-tuning"},
  {"discouraged": "\\bingegneria (?:dei|del) prompts?\\b|\\bprompt-engineering\\b|\\bprogettazione dei prompt\\b", "preferred": "prompt engineering"},
  {"discouraged": "\\biniezion[ei] (?:di|dei|del) prompts?\\b|\\b[Pp]rompt-injection\\b|\\biniezione di istruzioni\\b|\\bil prompt injection\\b", "preferred": "prompt injection (femminile: la prompt injection)"},
  {"discouraged": "\\bcontext window\\b|\\bfinestr[ae] contestual[ei]\\b|\\bfinestra del contesto\\b|\\bfinestra di contesti\\b", "preferred": "finestra di contesto"},
  {"discouraged": "\\bcaching (?:dei|del) prompts?\\b|\\bcache (?:dei|del) prompts?\\b|\\bPrompt Caching\\b|\\bprompt-caching\\b|\\bil cache\\b|\\bnel cache\\b|\\bdel cache\\b", "preferred": "prompt caching (nome della funzione); la cache (femminile)"},
  {"discouraged": "\\bvector (?:database|store)s?\\b|\\bbanc(?:a|he) dati vettorial[ei]\\b|\\barchivi? vettorial[ei]\\b|\\bdatabase di vettori\\b", "preferred": "database vettoriale"},
  {"discouraged": "\\bchiavi? (?:di|della|delle) API\\b|\\bAPI[- ]keys?\\b|\\bchiavi? d'API\\b", "preferred": "chiave API / chiavi API"},
  {"discouraged": "\\b(?:la|il|lo|una) API\\b(?! reference)|\\b(?:la|il|lo) LLM\\b|\\bla RAG\\b|\\b(?:il|un) checklist\\b", "preferred": "l'API / un'API / le API; l'LLM / un LLM / gli LLM; il RAG; la checklist"},
  {"discouraged": "\\b(?:l'AI|dell'AI|all'AI|sull'AI|nell'AI|un'AI)\\b(?! Act)|\\b(?:strumenti|strumento|modelli|app|agenti|agente) AI\\b(?! Studio| Agent)", "preferred": "IA nel testo (AI solo nei nomi propri: Google AI Studio, AI Act, AI Step Guide)"},
  {"discouraged": "\\bsmartphone\\b|\\bcellular[ei]\\b|\\blaptop\\b|\\btelefonin[oi]\\b", "preferred": "telefono, portatile, computer"},
  {"discouraged": "\\bvídeos?\\b|\\bvideos\\b|\\bherramientas?\\b|\\bferramentas?\\b|\\bnão\\b|\\bvocê\\b|\\btambién\\b", "preferred": "italiano: video (invariabile), strumenti (residui di spagnolo/portoghese)"},
  {"discouraged": "\\bScegliete\\b|\\bAvvisate\\b|\\bvostr[oaie]\\b|\\b[Vv]oi\\b(?! stessi)", "preferred": "tu (registro del sito, anche per consigli rivolti alla famiglia)"},
  {"discouraged": "\\bLei (?:può|deve|vuole|ha)\\b|\\b[Ll]a preghiamo\\b|\\bSuo account\\b|\\bSua richiesta\\b", "preferred": "tu nelle guide; le pagine legali restano impersonali (l'utente, il Sito)"},
  {"discouraged": "(?<![\\w$])\\$ ?\\d|\\b\\d[\\d.,]* ?USD\\b", "preferred": "2 dollari nel testo; USD solo nell'intestazione di tabella (Prezzo, USD per milione di token)"},
  {"discouraged": "\\b\\d+(?:,\\d+)? per cento\\b|\\d %", "preferred": "N% senza spazio (3,4%)"},
  {"discouraged": "\\b\\d{1,2} (?:novembre|dicembre) 2026\\b|\\b\\d{1,2}/\\d{1,2}/2026\\b", "preferred": "AAAA-MM-GG per date di verifica e consultazione (2026-12-05); forma lunga solo per date storiche o di legge"},
  {"discouraged": "(?<![\\w.,/:-])\\d{5,}(?![\\d.,-])", "preferred": "punto delle migliaia (96.000 Hz, 57.000)"},
  {"discouraged": "\\bperchè\\b|\\bpoichè\\b|\\bbenchè\\b|\\baffinchè\\b|\\bnè\\b|\\bpò\\b|\\bqual'è\\b|\\bE' |\\bun'altro\\b", "preferred": "perché, poiché, benché, affinché, né, po', qual è, È, un altro"},
  {"discouraged": "[—–]", "preferred": "niente trattini lunghi o medi: due punti, virgola o nuova frase"},
  {"discouraged": "\\bfa(?:re)? senso\\b|\\bin termini di\\b|\\bperformance\\b|\\bsettare\\b|\\bprocessare\\b|\\bimplementare\\b|\\brandomic[oa]\\b", "preferred": "ha senso, quanto a, prestazioni, impostare, elaborare, realizzare o applicare, casuale"},
  {"discouraged": "\\b(?:Beginner|Intermediate|Advanced)\\b|\\b(?:Last checked|Key takeaways|Further reading)\\b", "preferred": "Principiante / Intermedio; Ultima verifica, Punti chiave, Approfondimento"}
]
```
