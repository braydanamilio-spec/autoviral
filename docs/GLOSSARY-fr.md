# French glossary and style rules (aistepguide.com)

Built 2026-12-07 from the real French text, not from a wish list.

**Corpus:** `site/content/fr/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10), about 1.0 M characters. Body text plus the reader-visible frontmatter fields (title, description, value, tags, anchors, glance, flow, level). Fenced code, inline code, URLs and link targets stripped; link *text* kept, so English source titles ("Prompt engineering guide") add a few English hits. Counts are raw regex matches (hits, files) computed with Python on that prose; rerun before relying on an exact number. French UI strings live in `site/strings.fr.json`.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names and source titles stay as the vendor writes them. Keep established English loanwords (token, prompt, API, agent, RAG, MCP, embedding, cache, workflow, chatbot, checklist, script, webhook, benchmark, fine-tuning, chunk). Plural takes a French -s, no apostrophe: tokens, prompts, agents, embeddings, workflows, chunks.

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **agent**, pl. **agents**; **agent IA** on first mention and in titles | agent d'IA / AI agent / agent AI (0, high-risk); Agents capitalised (1, a table label) | agent(s) 196 (agent IA 53) | Un agent IA poursuit un objectif sur plusieurs étapes. |
| 2 | token | **token**, pl. **tokens**; **tokens d'entrée** / **tokens de sortie** | tokens en entrée / en sortie (15 in 5 files; d'entrée 10, de sortie 4); jeton only for auth tokens (jeton d'accès, jeton secret, 12) or as a one-time gloss "(« jeton »)" | tokens 228 | Le tour n envoie environ 1 000 tokens d'entrée. |
| 3 | prompt | **prompt**, pl. **prompts** (masculine: un prompt) | invite / invite de commande for a model prompt (0, high-risk); keep « invite de commandes » for a terminal | 480 | Un bon prompt nomme le rôle, la tâche et le format. |
| 4 | system prompt | **prompt système** | instructions système (3 in 3 files), system prompt (1), prompt de système (0) | 20 in 12 files | Mets les règles fixes dans le prompt système. |
| 5 | instructions | **consigne(s)** (what the user tells the model), **instructions** (documentation, steps) | none, both are used about equally (61 / 82) | | Répète la consigne clé à la fin du message. |
| 6 | context window | **fenêtre de contexte** | fenêtre contextuelle (0), context window (0 in prose) | 47 in 33 files | La fenêtre de contexte est une limite, pas un objectif. |
| 7 | hallucination | **hallucination(s)**, **hallucinations de l'IA** | hallucinations IA (2) | 64 | Les hallucinations de l'IA sonnent souvent juste. |
| 8 | LLM | **LLM**; first mention « grand modèle de langage (LLM) » | LLMs with -s (0) | LLM 60, grand modèle de langage 13 | Un LLM prédit le token suivant. |
| 9 | model | **modèle**, pl. **modèles**; **modèle d'IA** | modèle IA (0), models (7, only in "Model Context Protocol") | 705 | Un modèle plus petit suffit pour les tâches simples. |
| 10 | AI | **IA** ("l'IA", "une IA"); "AI" only in names (Google AI Studio, NIST AI RMF, AI Step Guide) | intelligence artificielle spelled out (4, fine once as gloss), un IA (0) | IA 1 082 | Utiliser l'IA en sécurité. |
| 11 | RAG | **RAG**; first mention « génération augmentée par récupération (RAG) » | none | 64 | Le RAG cherche d'abord des passages, puis répond. |
| 12 | retrieval | **récupération** (the RAG step), **recherche** (plain) | retrieval (3, only titles and glosses) | 46 | Mesure d'abord si la récupération trouve le bon chunk. |
| 13 | fine-tuning | **fine-tuning** (hyphen, lower case) | finetuning / fine tuning (0, high-risk); affinage only as a gloss: "Fine-tuning (affinage)" (1) | 16 | Essaie le prompt avant d'envisager le fine-tuning. |
| 14 | embedding | **embedding(s)** | plongement (0, high-risk) | 52 in 6 files | Chaque chunk devient un embedding. |
| 15 | vector database | **base de données vectorielle**; short form "base vectorielle" (3) after first mention | magasin vectoriel (1, calque of "vector store") | 1 / 3 | Pour de gros corpus, utilise une base de données vectorielle. |
| 16 | chunk | **chunk** (noun), **découpage en chunks** | morceau (23) is fine in plain, non-technical prose | chunk(s) 9, découpage 10 | On note le rang du bon chunk. |
| 17 | workflow | **workflow** for an automation object (n8n, Make, Zapier); **procédure** or **démarche** for a human procedure | flux de travail (4, only in the glossary gloss), flux d'automatisation (1) | workflow(s) 105 in 28 files | Dans n8n, un webhook démarre le workflow. |
| 18 | caching | **cache** (noun), **mise en cache** (process), **prompt caching** (feature, no hyphen) | cache de prompt(s) (4 in cout-agent-ia), mise en cache des prompts (1), Prompt Caching capitalised (0), prompt-caching (0) | cache 119, prompt caching 16 | Avec le prompt caching, les entrées répétées coûtent moins cher. |
| 19 | prompt injection | **injection de prompt** (singular after "de") | prompt injection (0 in prose), injection d'invite (0) | 40 in 24 files | Traite les textes extérieurs comme des données, pas des consignes. |
| 20 | checklist | **checklist** (as in the resource titles) | liste de contrôle (4), liste de vérification (0), Checkliste (0) | 106 in 70 files | La checklist tient sur une page. |
| 21 | cheat sheet | **aide-mémoire** (hyphen) | pense-bête (0), antisèche (0) | 17 | L'aide-mémoire des tokens. |
| 22 | API key | **clé d'API**, pl. **clés d'API**; "clé" alone after first mention | clé API / clés API (15, all in comment-obtenir-cle-api-gemini), API key (0) | 39 in 17 files | Une clé par usage, jamais dans le dépôt. |
| 23 | tool | **outil**, pl. **outils**; **outil d'IA**; model-side: **appel d'outil(s)**, **utilisation d'outils** | outil IA (27 in 15 files, incl. two titles; d'IA 58), tool (1) | 771 | Chaque appel d'outil renvoie tout l'historique. |
| 24 | function calling | **function calling** (product term, no translation) | appel de fonctions (0) | 9 | Le function calling laisse le modèle demander un outil. |
| 25 | rate limit | **limite de débit** (API); **limites d'usage** (consumer plans) | rate limit (1), limite de requêtes (0) | 5 / 6 | Respecte l'en-tête Retry-After après une limite de débit. |
| 26 | input / output | **entrée** / **sortie** | input / output (0) | 167 / 160 | La sortie coûte plus cher que l'entrée. |
| 27 | free plan | **offre gratuite**; "version gratuite" is fine as "la version gratuite d'un outil" | formule / niveau / palier gratuit (11 in 5 files), free tier (0) | offre(s) gratuite(s) 40 | Connais le vrai prix de l'offre gratuite. |
| 28 | paid plan | **offre payante** ("abonnement payant" for a literal subscription) | forfait payant (2), version payante (1), formule payante (1), plan payant (0) | 11 | Certaines fonctions exigent une offre payante. |
| 29 | open source | **open source** (invariable, no hyphen) | open-source (0), code source ouvert (0), source ouverte (1) | 9 | Un modèle open source n'est pas libre de tout usage. |
| 30 | privacy | **confidentialité** (also "vie privée" for personal life) | privacy (0) | 116 | Payer ne règle pas la confidentialité. |
| 31 | personal data | **données personnelles** | informations personnelles (rare) | 49 | Vérifie les conditions avant d'envoyer des données personnelles. |
| 32 | file / folder | **fichier** / **dossier** (**répertoire** only for the Unix term) | file (12, in code or UI labels) | fichier 548, dossier 63 | Garde le fichier d'origine. |
| 33 | upload / download | **importer** or **envoyer** / **téléverser** (UI), **télécharger** | upload, download (0) | télécharger 43 | Ton audio n'est pas téléversé. |
| 34 | screenshot | **capture d'écran** | screenshot (0) | 21 in 14 files | Ne colle jamais une clé dans une capture d'écran. |
| 35 | settings | **réglages** (UI), **paramètres** (API and code parameters) | settings (0 in prose) | réglages 128, paramètres 26 | Ouvre les réglages du compte. |
| 36 | app | **application**, pl. **applications** | appli / applis (34 in 4 files, mostly applications-ia-sur-telephone-securite) | application(s) 162 | Vérifie qui a publié l'application. |
| 37 | email | **e-mail** (hyphen), pl. **e-mails** | mail / mails alone (5; "boîte mail" 3), email (0), courriel (0) | 94 in 30 files | Rédiger des e-mails avec l'IA. |
| 38 | script | **script** | none | 198 | Le script tient en 40 lignes. |
| 39 | test | **test** (noun), **tester** (verb); **essai** (informal try) | none | test 226, tester 104 | Fais un test sur ton propre fichier. |
| 40 | debug | **débogage**, **déboguer** | debug (0) | 5 | Un appel unique est plus simple à déboguer. |
| 41 | log | **journal / journaux** in prose; **log(s)** accepted in the cron article | none | journal(aux) 55, log(s) 13 | Écris tes journaux sur stderr. |
| 42 | transcript / subtitles | **transcription**, **sous-titres** (hyphen) | sous titres (0), soustitres (0), transcript (0) | 54 / 107 | Fais une transcription, puis résume-la. |
| 43 | watermark | **filigrane** | watermark (0) | 20 | Un détecteur de filigrane a une portée limitée. |
| 44 | metadata | **métadonnées** | metadata (0) | 11 | Les métadonnées peuvent partir à la publication. |
| 45 | backup | **sauvegarde** | backup (0) | 11 | Fais une sauvegarde avant d'annuler. |
| 46 | offline / local | **hors ligne** (no hyphen); **sur ton ordinateur** / **en local** | hors-ligne, offline (0, high-risk) | hors ligne 34 | Fais tourner un modèle hors ligne avec Ollama. |
| 47 | self-hosting | **auto-hébergement**, **auto-hébergé** | self-host (0) | 16 | L'auto-hébergement ou le cloud, premier choix avec n8n. |
| 48 | webhook | **webhook** | none | 20 | Un webhook prévient un service quand un événement arrive. |
| 49 | automation | **automatisation** | none | 61 | Planifie ta première automatisation sur une page. |
| 50 | spreadsheet | **tableur** (software), **feuille de calcul** (a file) | spreadsheet (0) | 27 | Utilise un tableur : une ligne par question. |
| 51 | template | **modèle de prompt** (prompt), **gabarit** (document structure) | template (6 in 6 files), modèle d'invite (0) | 13 / 6 | Un modèle de prompt prêt à copier. |
| 52 | node / trigger | **nœud** (with œ), **déclencheur** | noeud (0), node (1), trigger (1) | 47 / 21 | Le nœud Webhook sert de déclencheur. |
| 53 | prompt engineering | **ingénierie de prompts** (plural after "de") | prompt engineering (8 in 7 files; also source titles) | 9 | Les bases de l'ingénierie de prompts. |
| 54 | level (frontmatter) | **Débutant**, **Intermédiaire**, **Avancé** | Beginner (7), Intermediate (7) | 57 / 10 | level: Débutant |

## 2. Calques and stiff phrasing found

The French is far less calqued than expected: no "faire sens", "au sein de", "en termes de", "n'hésite pas", "mettre en place", "plongeons", "sans plus tarder" (all 0). The real problems are register and consistency.

| Found (count) | Where | Better |
|---|---|---|
| Voice drift: vous/votre/vos (340 forms) in 11 articles that otherwise follow the tu voice: automatiser-ses-emails-avec-ia-et-n8n, checklist-confidentialite-ia, claude-md-configurer-projet, evaluation-llm-pour-debutants, generateur-image-ia-gratuit, glossaire-ia-termes-expliques, ia-pour-petite-entreprise, outils-video-ia-gratuits, prompts-chatgpt-pour-le-travail, tutoriel-n8n-debutants, tutoriel-notebooklm | 11 of 85 articles | Rewrite in tu (see voice below). Not in the JSON rules, because the same forms are correct on legal pages |
| Frontmatter `value:` left in English (17-18 of 95 files: "A minimal capped agent loop, a worked token-cost calculation...", "Adds a context-budget formula...") | agents-ia-expliques, quest-ce-que-mcp, rag-pour-debutants, tutoriel-notebooklm and 13 more | Translate to French |
| `level:` Beginner (7) / Intermediate (7) next to Débutant (49) / Intermédiaire (10) | 14 files | Débutant / Intermédiaire |
| Bold labels with a dot vs a colon: **Solution.** 8 / **Solution :** 10, **Pourquoi.** 8 / **Pourquoi :** 19, **Ce qui se passe.** 8 / **...:** 24, **Ce qui est vrai.** 6 / 12, **Preuve.** 6 / 12 | 3 articles use the dot form | Colon form with a space inside the bold: **Solution :** |
| Step label synonyms: **Remède** (16), **La correction :** (7), **Corriger.** (9) for "fix"; **Confirmer.** (9), **Pour confirmer.** (5), **Comment confirmer :** (5) for "check" | 6 articles | **Solution :** and **Pour confirmer :** |
| "Quand cela ne s'applique PAS." (10), "Quand ce conseil ne s'applique PAS." (15), "Quand ces conseils ne s'appliquent PAS :" (7), plus the headings "Quand ce conseil ne convient pas" (2), "Quand cela ne s'applique PAS" (3), "Quand ceci ne s'applique pas" (1) | 46 labels | One label: **Quand ce conseil ne s'applique pas :** |
| ALL-CAPS PAS for emphasis (37 in 36 files) | many | pas in plain text; caps only inside a literal value the reader types ("NON PRÉCISÉ") |
| "Sources (vérifiées le 2026-12-02)" as bold line or heading (12); "**Vérifié le ...**" (1) | 12 articles | `## Sources`, then **`Dernière vérification : YYYY-MM-DD.`** (UI string `verified`) |
| Heading **Aller plus loin** (4) vs **Pour aller plus loin** (35) | 4 articles | Pour aller plus loin |
| Straight quotes "non précisé", "Acme " around French text (14 in 6 files) | ia-pour-excel, gemini-guide-pour-debutants, tutoriel-rag-pas-a-pas... | « non précisé » (the straight " stays only in code) |
| Verification dates in the long form: "consultée le 5 décembre 2026" (6 in 5 files); "26/12/2026" (1) | cout-agent-ia, bloquer-robots-ia-robots-txt, tutoriel-notebooklm... | 2026-12-05 |
| Dot decimals in prose: p = 0.625, 0.05, 0.031 (4), "23.976" (2) | evaluation-llm-pour-debutants, creer-des-sous-titres-srt-gratuits | p = 0,625 ; 23,976 |
| Guillemets without inner spaces: « l'», « qu'» (1) | quest-ce-quun-token-ia | « l' », « qu' » |
| Long forms of one idea: "mail" (5), "appli(s)" (34), "outil IA" (27), "formule/niveau/palier gratuit" (11) | 3-15 files each | see terms 36, 37, 23, 27 |

## 3. Conventions

- **Register:** **tu** for the reader in articles, resources, contact, a-propos and partenariats (tu/ton/ta/tes about 2 180 forms); **nous** for the site (260). Never capital Tu or Vous mid-sentence (0). **Legal pages keep vous** (accessibilite, avertissement, conditions-utilisation, confidentialite, contenu-genere-par-ia, droit-dauteur-et-retrait, liens-affilies, mentions-legales, politique-cookies: about 290 forms, all vous, 0 tu). Quoted sample prompts may use either. "on" is fine for the generic subject (79).
- **Gender:** no point médian (0 uses). "(e)" appears only in {{country}} template text (établi(e)). Use epicene wording where one exists ("les personnes", "les lecteurs" is tolerated).
- **Typography before punctuation:** the site uses a plain space (U+0020) before : ; ! ? (about 2 600 uses) and inside « » (537). No no-break or narrow no-break space anywhere (0 in 107 files), so keep the plain space. No space before , and . Straight apostrophe ' (7 966 uses, curly ’ 0), never ’.
- **Quotation marks:** French « … » (564 uses). English "…" or “…” only inside code or HTML attributes (rel="sponsored"). Nested quotes: use « » inside the sample prompt and plain text, not ‹ ›.
- **Thousands separator:** space, **1 000 / 100 000 tokens** (69 uses); never comma-grouped (0 real uses; the "1,000.5" in traduire-des-documents-avec-ia is a parsing example).
- **Decimal separator:** comma, **0,75 / 3,4 % / 1,29 $** (78). Dots stay in version numbers (Python 3.9, Sonnet 5.5, JSON-RPC 2.0), section numbers (2.4) and literal code values.
- **Percent:** **24,4 %** with a plain space (24 uses); never "24,4%" (0) or "pour cent" in digits (3).
- **Money:** amount, space, symbol: **2 $**, **3,00 $** (15 uses); table headers may use USD (2). No "$2" (0).
- **Dates:** ISO **YYYY-MM-DD** (41 uses), in prose too: "consultée le 2026-12-05". A historic or legal date keeps the long form ("le 26 janvier 2023", "loi du 21 juin 2004"); a verification or "published on" date for this site never does.
- **Units:** space between number and unit: **60 secondes, 5 min, 10 Mo, 3,5 Go, 1080 x 1920, -14 LUFS** (Mo/Go as in French, never MB/GB).
- **Dashes and ellipsis:** no em or en dashes (0); use colon, comma or a new sentence. Ranges: "130 à 140".
- **Capitals and accents:** capitals keep accents (À, Étape, Ça). Sentence case in titles and headings. Ligatures: **œ** (71 uses: nœud, cœur, œuvre), never oe.
- **Abbreviations:** "par exemple" (62) in prose; no "p. ex.", "i.e.", "etc." (0). "c'est-à-dire" (2) is fine.
- **Compounds:** hyphen: e-mail, aide-mémoire, sous-titres, auto-hébergement, fine-tuning; two words: prompt système, prompt caching, injection de prompt, function calling, hors ligne.
- **Labels:** the sources section is the heading **`## Sources`** followed by **`Dernière vérification : YYYY-MM-DD.`** Bold step labels end with a **colon preceded by a space, inside the bold**: **Solution :**, **Pourquoi :**, **Ce qui se passe :**.
- **Section headings:** **Questions fréquentes** (85), **À retenir** (52 in articles; resources use **À garder en tête**), **Pour aller plus loin** (35).
- **English inside French prose:** only the loanwords in section 1, product and plan names, source titles in link text, and quoted sample prompts. All frontmatter fields must be French.

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`, so every pattern compiles on Python 3.11+. Run them on prose only: strip frontmatter keys other than title, description, value, tags, anchors, glance, flow and level, plus fenced code, inline code, URLs and link targets. Hits at the time of writing (raw): clé API 15, instructions système 3, tokens en entrée/sortie 15, cache de prompt 5, prompt engineering 8, outil IA 27, appli 34, mail 5, formule/niveau gratuit 11, forfait/version payante 4, dates 2026 long 6, straight quotes 14, **Solution.** family 36, Corriger/Remède 32, Confirmer 19, Quand-labels 38 + 8, PAS 37, Sources (vérifiées 13, level 14, English value 17, others 0-5. High-risk rules with 0 hits today: finetuning, hors-ligne/offline, agent d'IA, modèle IA, screenshot, comma thousands, no-break spaces.

```json
[
  {"discouraged": "\\bclés? API\\b", "preferred": "clé d'API / clés d'API"},
  {"discouraged": "\\binstructions? système\\b|\\bsystem prompts?\\b|\\bprompts? de système\\b", "preferred": "prompt système"},
  {"discouraged": "\\btokens? en (?:entrée|sortie)\\b", "preferred": "tokens d'entrée / tokens de sortie"},
  {"discouraged": "\\b[Ff]inetun\\w+|\\b[Ff]ine tuning\\b", "preferred": "fine-tuning"},
  {"discouraged": "\\bcache de prompts?\\b|\\bmise en cache des prompts?\\b|\\bPrompt Caching\\b|\\bprompt-caching\\b", "preferred": "prompt caching"},
  {"discouraged": "\\bprompt engineering\\b", "preferred": "ingénierie de prompts"},
  {"discouraged": "\\bmagasins? vectoriels?\\b", "preferred": "base de données vectorielle"},
  {"discouraged": "\\bhors-ligne\\b|\\boffline\\b", "preferred": "hors ligne"},
  {"discouraged": "\\bagents? d'IA\\b|\\bAI agents?\\b|\\bagents? AI\\b|\\bIA agents?\\b", "preferred": "agent IA"},
  {"discouraged": "\\bmodèles? IA\\b", "preferred": "modèle d'IA"},
  {"discouraged": "\\boutils? IA\\b", "preferred": "outil d'IA / outils d'IA"},
  {"discouraged": "\\bapplis?\\b", "preferred": "application / applications"},
  {"discouraged": "(?<![-\\w])mails?\\b|\\bemails?\\b|\\bcourriels?\\b", "preferred": "e-mail"},
  {"discouraged": "\\b(?:niveaux?|paliers?|formules?) gratuit(?:e|s|es)?\\b|\\bfree tier\\b", "preferred": "offre gratuite"},
  {"discouraged": "\\bforfaits? payants?\\b|\\bversions? payantes?\\b|\\bformules? payantes?\\b|\\bplans? payants?\\b", "preferred": "offre payante"},
  {"discouraged": "\\brate limit(?:s|ing)?\\b", "preferred": "limite de débit"},
  {"discouraged": "\\bscreenshots?\\b", "preferred": "capture d'écran"},
  {"discouraged": "\\d pour ?cent\\b|\\d%", "preferred": "N % (espace avant le signe, ex. 24,4 %)"},
  {"discouraged": "\\$ ?\\d|\\b\\d+ dollars?\\b", "preferred": "N $ (montant, espace, $ ; ex. 2 $)"},
  {"discouraged": "\\b\\d{1,2}(?:er)? (?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre) 2026\\b", "preferred": "AAAA-MM-JJ (ex. 2026-12-05)"},
  {"discouraged": "(?<![\\d/])\\d{1,2}/\\d{1,2}/20\\d{2}(?![\\d/])", "preferred": "AAAA-MM-JJ (ex. 2026-12-05)"},
  {"discouraged": "(?<![\\d.,])\\d{1,3}(?:,\\d{3}){2,}(?![\\d,])", "preferred": "espace comme séparateur de milliers (1 000 000)"},
  {"discouraged": "(?<![\\w.])0\\.\\d+(?![\\w.])|\\b23\\.976\\b", "preferred": "virgule décimale (0,625 ; 23,976)"},
  {"discouraged": "[\u00a0\u202f]", "preferred": "espace simple (U+0020) avant : ; ! ? et à l'intérieur des guillemets"},
  {"discouraged": "«[^\\s»]|[^\\s«]»", "preferred": "« texte » (espace simple à l'intérieur des guillemets)"},
  {"discouraged": "(?<![=\\w])\"[^\"\\n]{1,60}\"", "preferred": "« … » (guillemets français ; \" seulement dans le code)"},
  {"discouraged": "\\*\\*(?:Solution|Pourquoi|Ce qui se passe|Ce qui est vrai|Preuve|Résultat attendu)\\.\\*\\*", "preferred": "**Solution :** (deux-points avec espace, dans le gras)"},
  {"discouraged": "\\*\\*(?:Corriger|Remède|La correction) ?[.:]\\*\\*", "preferred": "**Solution :**"},
  {"discouraged": "\\*\\*(?:Confirmer\\.|Pour confirmer\\.|Comment confirmer :)\\*\\*", "preferred": "**Pour confirmer :**"},
  {"discouraged": "\\*\\*Quand (?:ce conseil|cela|ces conseils|ceci)(?! ne s'applique pas :\\*\\*)[^*\\n]{0,40}\\*\\*", "preferred": "**Quand ce conseil ne s'applique pas :**"},
  {"discouraged": "(?m:^#+ +Quand (?:ce conseil|cela|ceci|ces conseils)[^\\n]*$)", "preferred": "Quand ce conseil ne s'applique pas (titre ou libellé gras, une seule forme)"},
  {"discouraged": "\\bPAS\\b", "preferred": "pas (en gras, pas en majuscules)"},
  {"discouraged": "(?m:^#+ +Aller plus loin\\s*$)", "preferred": "Pour aller plus loin"},
  {"discouraged": "Sources \\(vérifiées le|\\*\\*Vérifié le", "preferred": "## Sources, puis « Dernière vérification : AAAA-MM-JJ. »"},
  {"discouraged": "\\b(?:Beginner|Intermediate|Advanced)\\b", "preferred": "Débutant / Intermédiaire / Avancé (champ level)"},
  {"discouraged": "(?m:^[ \\t]*(?:Adds|A) [a-z])", "preferred": "version française du champ value"}
]
```
