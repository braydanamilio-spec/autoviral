# Spanish glossary and style rules (aistepguide.com)

Built 2026-12-07 from the real Spanish text, not from a wish list.

**Corpus:** `site/content/es/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). Body prose is what `scripts/article_qa.py lang es` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept (English source titles add a few English hits). Front matter is only checked for English sentences. Counts are raw regex matches ("hits, files") computed with Python on that prose; rerun before relying on an exact number. Spanish UI strings live in `site/strings.es.json`.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names and source titles stay as the vendor writes them. Keep established loanwords: token, prompt, API, agente, RAG, MCP, embedding, caché, chatbot, script, webhook, benchmark, fine-tuning, app (tolerated, see 36). Plural takes a Spanish -s: tokens, prompts, agentes, embeddings, scripts. Gender: **la** API, **la** caché, **el** prompt, **el** RAG, **el** LLM (0 deviations).

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **agente**, pl. **agentes**; **agente de IA** on first mention and in titles | agente IA / AI agent / agente de inteligencia artificial (0, high-risk) | agente(s) 152 (agente de IA 27 in 18 files) | Un agente de IA persigue un objetivo en varios pasos. |
| 2 | token | **token**, pl. **tokens**; **tokens de entrada** / **de salida** | tokens en entrada, fichas de entrada, token de input (0, high-risk); "ficha" only for model cards | tokens 223 in 42 files; de entrada/salida 26 | El paso n envía unos 3000 tokens de entrada. |
| 3 | prompt | **prompt**, pl. **prompts** (el prompt) | indicación / instrucción for a model prompt is fine in prose (instrucciones 124, indicaciones 5); la prompt (0) | prompt(s) 428 in 75 files | Un buen prompt nombra el rol, la tarea y el formato. |
| 4 | system prompt | **prompt del sistema** | prompt de sistema (12 in 7 files), system prompt (1), instrucciones del sistema (2) | prompt del sistema 7 in 5 files | Pon las reglas fijas en el prompt del sistema. |
| 5 | instructions | **instrucciones** (what you tell the model or steps), **indicaciones** rare | none | 124 | Repite la instrucción clave al final. |
| 6 | context window | **ventana de contexto** | ventana contextual, context window (0, high-risk) | 45 in 33 files | La ventana de contexto es un límite, no un objetivo. |
| 7 | hallucination | **alucinación(es)**, **alucinaciones de la IA** | none | 64 in 43 files | Las alucinaciones suenan seguras. |
| 8 | LLM | **LLM**; first mention **modelo de lenguaje** or **gran modelo de lenguaje (LLM)** | LLMs with -s (0) | LLM 41, modelo de lenguaje 24 | Un LLM predice el siguiente token. |
| 9 | model | **modelo**, **modelo de IA** | modelo IA (0) | modelos de IA 15 | Un modelo más pequeño basta para tareas simples. |
| 10 | AI | **IA** ("la IA", "una IA"); "AI" only in names (Google AI Studio, NIST AI RMF, AI Step Guide) | inteligencia artificial spelled out (4, fine once as gloss), el IA (0) | IA 787 in 95 files | Usar la IA con seguridad. |
| 11 | generative AI | **IA generativa** | inteligencia artificial generativa (0) | 11 | La IA generativa puede inventar fuentes. |
| 12 | RAG | **RAG**; first mention **generación aumentada por recuperación (RAG)** | la RAG (0); retrieval (3, glosario only) | RAG 52 in 13 files, generación aumentada 6 | El RAG busca pasajes antes de responder. |
| 13 | fine-tuning | **fine-tuning** (hyphen) | finetuning, fine tuning, afinamiento (0, high-risk); "ajuste fino" only as a gloss "Fine-tuning (ajuste fino)" (3) | 9 in 3 files | Prueba el prompt antes de plantear el fine-tuning. |
| 14 | embedding | **embedding(s)** | incrustación, vector de significado (0, high-risk) | 48 in 6 files | Cada fragmento se convierte en un embedding. |
| 15 | vector database | **base de datos vectorial** | almacén vectorial, vector store (1) | 4 | Para un prototipo no necesitas una base de datos vectorial. |
| 16 | chunk | **fragmento** (no "chunk" in prose) | chunk (0), trozo only for plain text (3) | fragmentos 34 | Mide si se recupera el fragmento correcto. |
| 17 | workflow | **flujo de trabajo** (workflow only as one-time gloss) | workflow as a normal noun (2, both glosses), flujo de automatización (2) | flujo(s) de trabajo 39 in 24 files | En n8n, un webhook inicia el flujo de trabajo. |
| 18 | caching | **prompt caching** (feature), **caché** (noun, la caché), **acierto de caché** | caché de prompts (2), Prompt Caching, prompt-caching, cacheo (0), el caché (0) | prompt caching 15, caché 57 | Con prompt caching, la entrada repetida sale más barata. |
| 19 | prompt injection | **inyección de prompts** (plural) | prompt injection, inyección de instrucciones (0, high-risk) | 34 in 24 files | Trata el texto externo como datos, no como órdenes. |
| 20 | checklist | **lista de verificación**; resource titles may say **Checklist** | lista de control (14), lista de comprobación (8), lista de chequeo (0) | lista de verificación 18; strings.es.json agrees | La lista de verificación cabe en una página. |
| 21 | cheat sheet | **hoja de referencia**, **guía rápida** (tokens) | chuleta (4; also in strings.es.json, align it), hoja de trucos (0) | hoja de referencia 10, guía rápida 4 | La hoja de referencia de Claude Code. |
| 22 | API key | **clave de API**, pl. **claves de API**; "la clave" after first mention | clave API, API key, llave de API (0, high-risk) | 39 in 16 files | Una clave por uso, nunca en el repositorio. |
| 23 | tool | **herramienta**, **herramienta de IA**; model-side **llamada a herramientas**, **uso de herramientas** | herramienta IA (0), tool (0) | herramientas 711, de IA 88 | Cada llamada a herramientas reenvía el historial. |
| 24 | function calling | **function calling** (no translation) | llamada a funciones (0) | 4 | El function calling deja que el modelo pida una herramienta. |
| 25 | rate limit | **límite de frecuencia** / **límite de peticiones** (API); **límites de uso** (consumer plans) | rate limit, límite de tasa, límite de velocidad (0) | frecuencia 6, peticiones 1, uso 6 | Respeta Retry-After tras un límite de frecuencia. |
| 26 | request | **petición(es)** | solicitud only in legal and form contexts (20) | peticiones 115 | Reintenta la petición con espera creciente. |
| 27 | input / output | **entrada** / **salida** | input / output (0) | 147 / 144 | La salida cuesta más que la entrada. |
| 28 | free plan | **plan gratuito**; "la versión gratuita de una herramienta" is fine | nivel gratuito (5), plan gratis (1), capa gratuita, free tier (0) | planes gratuitos 46 | Conoce el precio real del plan gratuito. |
| 29 | paid plan | **plan de pago**, **de pago** | plan pago, plan premium (0) | de pago 50 | Algunas funciones exigen un plan de pago. |
| 30 | free (adj.) | **gratuito/a** for a noun ("herramientas gratuitas"), **gratis** as adverb or in titles | herramientas gratis (0) | gratuit* 183, gratis 87 | Herramientas gratuitas para editar vídeo. |
| 31 | cost | **coste**, **costes** | costo, costos (18 in 12 files, incl. one title) | coste(s) 37 | El coste crece con cada paso. |
| 32 | computer / phone | **ordenador**, **móvil**, **teléfono** | computadora, celular, smartphone (0, regional) | ordenador 37, móvil 27 | Funciona en tu ordenador, sin conexión. |
| 33 | video | **vídeo** (with tilde) | video, videos (11 in 2 files) | vídeo(s) 163 | Comprime el vídeo sin perder calidad. |
| 34 | email | **correo**; "correo electrónico" once if needed | email, e-mail, mail (0) | correo 89, correo electrónico 5 | Redactar correos con IA. |
| 35 | privacy | **privacidad**; **datos personales** | información personal (6) is tolerated | privacidad 82, datos personales 32 | Pagar no resuelve la privacidad. |
| 36 | app | **aplicación** (formal), **app** (informal, tolerated) | none flagged: aplicación 106 / app 83, both stay | | Revisa quién publicó la aplicación. |
| 37 | settings | **ajustes** (UI), **configuración** (system), **parámetros** (API) | settings (0 in prose) | ajustes 117, configuración 47 | Abre los ajustes de la cuenta. |
| 38 | file / folder | **archivo** / **carpeta** (**directorio** for the Unix term) | fichero (0) | archivo 510, carpeta 48 | Conserva el archivo original. |
| 39 | upload / download | **subir** / **descargar** | cargar for upload (6, tolerated) | subir 38, descargar 30 | Subir el archivo lo envía a un tercero. |
| 40 | screenshot | **captura de pantalla** | screenshot, pantallazo (0) | 14 in 12 files | No pegues claves en una captura de pantalla. |
| 41 | backup | **copia de seguridad** | backup (0); respaldo means "support" (39), not backup | 5 | Haz una copia de seguridad antes de borrar. |
| 42 | offline / local | **sin conexión**; **en local** | offline, fuera de línea, sin internet (0) | sin conexión 16 | Ejecuta un modelo sin conexión con Ollama. |
| 43 | self-hosting | **autoalojado**, **autoalojamiento** | self-hosted, autohospedado (0) | 9 in 3 files | n8n autoalojado o en la nube. |
| 44 | open source | **código abierto** | open source, open-source (0) | 8 | Un modelo de código abierto no es libre de todo uso. |
| 45 | prompt engineering | **ingeniería de prompts** | prompt engineering (0 in prose) | 27 in 23 files | Los fundamentos de la ingeniería de prompts. |
| 46 | spreadsheet | **hoja de cálculo** | none | 14 | Usa una hoja de cálculo: una fila por pregunta. |
| 47 | node / trigger | **nodo**, **disparador** | trigger (only in UI names) | nodos 14, disparador 2 | El nodo Webhook actúa de disparador. |
| 48 | logs | **registro(s)**; **log(s)** tolerated in cron/server articles | none | registros 90, logs 9 | Escribe los registros en stderr. |
| 49 | level (front matter) | **Principiante**, **Intermedio** | Beginner (8), Intermediate (6) | 46 / 13 | level: Principiante |
| 50 | page names | **Política de Privacidad**, **Condiciones de Uso**, **Aviso Legal**, **Divulgación de Afiliados** (as in their titles) | Política de privacidad lowercase (2) | Política de Privacidad 14 | Consulta la Política de Privacidad. |

## 2. Calques and stiff phrasing found

The Spanish is clean: no "hace sentido", "en términos de", "de acuerdo a", "en base a", "mayormente", "sólo", "pantallazo", "chequear", "click" (all 0). The problems are label drift, typography and region mixing.

| Found (count) | Where | Better |
|---|---|---|
| Bold step labels drift: **Solución:** 28 / **Solución.** 9 / **Arreglo.** 13; **Por qué:** 19 / **Por qué.** 8; **Qué pasa:** 17 / **Qué ocurre.** 8 / **Qué ocurre:** 7; **Cómo confirmarlo.** 11 / **:** 5 / **Confirma.** 3; **Lo cierto:** 6 / **Lo que es cierto.** 6 / **La realidad:** 6; **Prueba:** 6 / **Evidencia.** 6 / **Evidencia:** 6 | about 12 articles | Colon inside the bold, no dot: **Solución:**, **Por qué:**, **Qué pasa:**, **Cómo confirmarlo:**, **Lo cierto:**, **Evidencia:** |
| "no aplica" is an English calque of "does not apply": **Cuándo esto NO aplica.** 7, **Cuándo este consejo NO aplica:** 4, **Cuándo NO aplica.** 2 next to **Cuándo esto NO se aplica.** 10, **Cuándo este consejo NO se aplica.** 8 (37 bold labels, 7 headings "Cuándo este consejo no se aplica / no encaja") | 44 places | One label: **Cuándo esto no se aplica:** |
| ALL-CAPS NO for emphasis (43 in 42 files) | most articles | no in lowercase; caps only inside a literal value ("NO INDICADO") |
| `**Fuentes (revisadas el 2026-12-02)**` bold line (10) and as heading (2), while the UI string is "Fuentes y lecturas recomendadas" and "Última verificación" | 10 articles | `## Fuentes`, then **`Última verificación: AAAA-MM-DD.`** |
| Closing headings: **Ideas clave** 38 vs **Conclusiones clave** 15 vs **Recuerda** 4; **Para ir más a fondo** 35 vs **Para profundizar** 4 vs **Más a fondo** 6 | 19 + 10 articles | Ideas clave, Para ir más a fondo |
| Quotation marks: straight "..." 338 in 58 files vs « » 213 in 36 files (6 files mix both) | 58 files | « … » (RAE standard); straight " only in code and JSON |
| Percent: "3,4 por ciento" 4, "95%" 10, "3 %" 12 | 9 files | 3,4 % with a plain space |
| Currency: "$2", "$1,29" (10, one article) vs "2 USD" (7) | costo-de-un-agente-de-ia, chatgpt-vs-claude-vs-gemini | 2 USD, 1,29 USD |
| Long dates for verification: "5 de diciembre de 2026" (5 in 4 files) next to ISO (42) | bloquear-rastreadores, costo-de-un-agente, others | 2026-12-05 |
| Thousands: 1.000.000 / 100.000 (31 in 10 files), "15 000" (4), solid "100000", "96000 Hz" (8) | costo-de-un-agente, ventana-de-contexto-ia | 4 digits solid (3000), 5 or more digits with a point (100.000) |
| Dot decimals: 23.976 (2), 0.625-style values (3) | como-hacer-subtitulos-srt | 23,976 ; 0,625 |
| Region mixing: costo 18 vs coste 37; video 11 vs vídeo 163; "nivel gratuito" 5 vs "plan gratuito" 46 | 2-12 files each | see terms 28, 31, 33 |
| Front matter `value:` left in English (18 of 85: "A minimal capped agent loop...") and `level: Beginner/Intermediate` (14 of 73) | agentes-de-ia-que-son, alucinaciones-ia..., chatgpt-vs-claude... | Translate value; Principiante / Intermedio |
| Page names: "Política de privacidad" 2 vs "Política de Privacidad" 14 | contacto, acerca-de | Política de Privacidad |

## 3. Conventions

- **Register:** **tú** for the reader in articles, resources, contacto, colaboraciones and acerca-de (puedes/tienes/tu forms about 1 500; **usted** 0 in all 85 articles). **nosotros** for the site (229 forms). **Legal pages keep usted** (accesibilidad, aviso-legal, descargo-de-responsabilidad, divulgacion-de-afiliados, divulgacion-de-contenido-ia, derechos-de-autor-y-retirada-de-contenido, politica-de-cookies, politica-de-privacidad, terminos-de-uso: usted 84, tú 0). No vosotros, vos or ustedes anywhere (0): the site is neutral, tú-based international Spanish. Imperatives are tú: haz, usa, revisa.
- **Variety:** majority forms are the international/peninsular ones that also read fine in Latin America: ordenador, móvil, vídeo, correo, coste, petición, ajustes, "haz clic" (0 computadora, 0 celular, 0 vosotros). Keep it; do not mix in computadora, celular or costo.
- **Gender and inclusive forms:** generic masculine ("los usuarios", "los estudiantes") plus epicene nouns where they exist ("las personas"). No @, -x, -e or "los/las" forms (0); do not add them.
- **Opening marks:** every question has ¿ and every exclamation ¡ (664 / 6 uses, 0 missing). Keep the pair even in headings and table cells.
- **Quotation marks:** Spanish **« … »** for quoted words, UI labels and sample phrases; nested quotes use " " inside « ». English "…" only inside code or HTML. The QA rule flags the 338 straight pairs.
- **Apostrophe and accents:** no curly quotes (0). Capitals keep accents (Él, Más). Sentence case in article titles and headings; legal page titles and the page names in links stay as in term 50. No tilde on solo, este, ese (0 "sólo", 0 "éste").
- **Thousands separator:** 4 digits solid (**3000 tokens**), 5 or more with a **point** (**100.000 tokens**, 595.000). Never comma-grouped.
- **Decimal separator:** comma, **0,75 / 3,4 % / 1,29 USD** (76 uses). Dots stay in version numbers (Sonnet 5.5, Python 3.9, JSON-RPC 2.0) and literal code values.
- **Percent:** **24,4 %** with a plain space (U+0020); no non-breaking space anywhere (0), keep it that way. Never "24,4%" or "por ciento" after digits.
- **Money:** amount, space, **USD**: **2 USD**, **3,00 USD**; never "$2" and never "$" alone because it is ambiguous across Spanish-speaking countries.
- **Dates:** ISO **AAAA-MM-DD** (42 uses), in prose too: "comprobado el 2026-12-05". A historic or legal date keeps the long form ("25 de mayo de 2018"); a verification or "publicado el" date for this site never does.
- **Units:** space between number and unit: **60 s, 5 min, 10 MB, 3,5 GB, 1080 x 1920, -14 LUFS** (MB/GB as in Spanish; never Mo/Go).
- **Dashes and ellipsis:** no em or en dashes (0); use colon, comma or a new sentence. Ranges: "de 130 a 140".
- **Abbreviations:** "por ejemplo" (46) in prose; no "p. ej.", "i.e.", "etc." (0).
- **Compounds:** one word autoalojado, multiagente; hyphen fine-tuning; two words prompt caching, prompt del sistema, inyección de prompts, function calling, sin conexión.
- **Labels:** sources section is `## Fuentes` followed by **`Última verificación: AAAA-MM-DD.`** Bold step labels end with a **colon inside the bold**: **Solución:**, **Por qué:**, **Qué pasa:**, **Cómo confirmarlo:**, **Lo cierto:**, **Evidencia:**, **Cuándo esto no se aplica:**.
- **Section headings:** **Preguntas frecuentes** (85), **Ideas clave** (38), **Para ir más a fondo** (35, may continue "...: tema").
- **English inside Spanish prose:** only the loanwords above, product and plan names, source titles in link text, quoted UI labels, and sample prompts. All front matter fields must be Spanish.

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run them on prose only: fenced code, inline code, URLs and link targets stripped. Hits at the time of writing (raw): vídeo 11, costo 18, prompt de sistema 15, caché de prompts 2, lista de control/comprobación 24, chuleta 4, label families 34 + 31 + 18, Cuándo labels 37 + 7 headings, NO 43, closing headings 19 + 10, Fuentes (revisadas 10, Política de privacidad 2, straight quotes 338, percent 14, USD 10, long dates 5, thousands 11, dot decimals 8. High-risk rules with 0 hits today: computadora/celular, la API/el caché, clave API, agente IA, fine-tuning variants, incrustación, tokens en entrada, prompt injection, nivel gratuito variants, rate limit, hace sentido/en base a, sólo, vosotros, backup/offline/open source/email/click.

```json
[
  {"discouraged": "\\bcomputadoras?\\b|\\bcomputador(?:es)?\\b|\\bcelulares?\\b|\\bsmartphones?\\b", "preferred": "ordenador / móvil"},
  {"discouraged": "\\bvideos?\\b", "preferred": "vídeo / vídeos (con tilde)"},
  {"discouraged": "\\bcostos?\\b", "preferred": "coste / costes"},
  {"discouraged": "\\bprompts? de sistema\\b|\\bsystem prompts?\\b|\\bmensajes? de sistema\\b|\\binstrucciones del sistema\\b", "preferred": "prompt del sistema"},
  {"discouraged": "\\bcaché de prompts?\\b|\\bPrompt Caching\\b|\\bprompt-caching\\b|\\bcacheo\\b", "preferred": "prompt caching"},
  {"discouraged": "\\b[Ee]l API\\b|\\b[Uu]n API\\b|\\b[Ee]l caché\\b|\\b[Uu]n caché\\b|\\b[Ll]a RAG\\b|\\b[Ll]a LLM\\b", "preferred": "la API, una API, la caché, el RAG, el LLM"},
  {"discouraged": "\\bclaves? API\\b|\\bAPI keys?\\b|\\bllaves? (?:de )?API\\b|\\bclaves? de la API\\b", "preferred": "clave de API / claves de API"},
  {"discouraged": "\\bagentes? IA\\b|\\bAI agents?\\b|\\bagentes? de inteligencia artificial\\b", "preferred": "agente de IA"},
  {"discouraged": "\\b[Ff]inetuning\\b|\\b[Ff]ine tuning\\b|\\bafinamiento\\b", "preferred": "fine-tuning"},
  {"discouraged": "\\bincrustaci(?:ón|ones)\\b|\\bvectores de significado\\b", "preferred": "embedding / embeddings"},
  {"discouraged": "\\btokens? (?:en|a la) (?:entrada|salida)\\b|\\bfichas? de (?:entrada|salida)\\b|\\btokens? de (?:input|output)\\b", "preferred": "tokens de entrada / tokens de salida"},
  {"discouraged": "\\binyecci[oó]n de instrucciones\\b|\\bprompt injection\\b|\\binyecci[oó]n de prompt\\b(?!s)", "preferred": "inyección de prompts"},
  {"discouraged": "\\blistas? de control\\b|\\blistas? de comprobaci[oó]n\\b|\\blistas? de chequeo\\b|\\blistas? de revisi[oó]n\\b", "preferred": "lista de verificación"},
  {"discouraged": "\\bchuletas?\\b|\\bhojas? de trucos\\b|\\bcheat sheets?\\b", "preferred": "hoja de referencia"},
  {"discouraged": "\\bniveles? gratuitos?\\b|\\bplanes? gratis\\b|\\bcapa gratuita\\b|\\bfree tier\\b", "preferred": "plan gratuito"},
  {"discouraged": "\\brate limit(?:s|ing)?\\b|\\blímites? de tasa\\b|\\blímites? de velocidad\\b", "preferred": "límite de frecuencia / límite de peticiones"},
  {"discouraged": "\\bhace(?:n)? sentido\\b|\\bhacer sentido\\b|\\ben términos de\\b|\\bde acuerdo a\\b|\\ben base a\\b", "preferred": "tiene sentido, respecto a, según, a partir de"},
  {"discouraged": "\\bsólo\\b", "preferred": "solo (sin tilde)"},
  {"discouraged": "\\b(?:vosotros|vuestr[oa]s?|podéis|tenéis|tenés|podés|vos|ustedes)\\b", "preferred": "tú (voz del sitio; usted solo en páginas legales)"},
  {"discouraged": "\\*\\*(?:Solución|Por qué|Qué pasa|Cómo confirmarlo|Evidencia|Lo cierto)\\.\\*\\*", "preferred": "**Solución:** (dos puntos dentro de la negrita)"},
  {"discouraged": "\\*\\*(?:Arreglo|Qué ocurre)[.:]\\*\\*|\\*\\*Confirma\\.\\*\\*", "preferred": "**Solución:** / **Qué pasa:** / **Cómo confirmarlo:**"},
  {"discouraged": "\\*\\*(?:Lo que es cierto|La realidad)[.:]\\*\\*|\\*\\*Prueba[.:]\\*\\*", "preferred": "**Lo cierto:** / **Evidencia:**"},
  {"discouraged": "\\*\\*Cuándo (?!esto no se aplica:\\*\\*)[^*\\n]{0,50}?(?:aplica|encaja)[^*\\n]{0,20}\\*\\*", "preferred": "**Cuándo esto no se aplica:**"},
  {"discouraged": "(?m:^#+ +Cuándo (?:esto|este consejo|NO)[^\\n]*$)", "preferred": "Cuándo esto no se aplica (una sola forma)"},
  {"discouraged": "(?m:^#+ +(?:Conclusiones clave|Recuerda)\\s*$)", "preferred": "## Ideas clave"},
  {"discouraged": "(?m:^#+ +(?:Para profundizar|Más a fondo)\\b[^\\n]*$)", "preferred": "## Para ir más a fondo"},
  {"discouraged": "\\*\\*Fuentes \\(revisadas el", "preferred": "## Fuentes, y debajo « Última verificación: AAAA-MM-DD. »"},
  {"discouraged": "\\bPolítica de privacidad\\b", "preferred": "Política de Privacidad (nombre de página)"},
  {"discouraged": "(?<![=\\w])\"[^\"\\n]{1,60}\"", "preferred": "« … » (comillas angulares)"},
  {"discouraged": "\\d%|\\d por ciento\\b", "preferred": "N % (espacio antes del signo, ej. 3,4 %)"},
  {"discouraged": "\\$ ?\\d|\\bUS\\$", "preferred": "N USD (importe, espacio, USD; ej. 2 USD)"},
  {"discouraged": "\\b\\d{1,2} de (?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre) de 2026\\b", "preferred": "AAAA-MM-DD (ej. 2026-12-05)"},
  {"discouraged": "(?<![\\w.,])\\d{1,2} \\d{3}(?= (?:tokens|x|millones|palabras|caracteres|parámetros|USD))|(?<![\\w.,\\d-])\\d{5,}(?![\\d.,-])", "preferred": "punto de millares desde 5 cifras (100.000); 4 cifras sin separador (3000)"},
  {"discouraged": "(?<![\\w.])0\\.\\d+(?![\\w.])|\\b23\\.976\\b", "preferred": "coma decimal (0,625 ; 23,976)"},
  {"discouraged": "\\bbackups?\\b|\\boffline\\b|\\bfuera de línea\\b|\\bopen[ -]source\\b|\\bself-?host\\w*|\\bauto-alojad\\w+|\\bscreenshots?\\b|\\bpantallazos?\\b|\\be-?mails?\\b|\\bmails?\\b|\\bhacer click\\b|\\bhaz click\\b|\\bclick\\b|\\bclickea\\w*", "preferred": "copia de seguridad, sin conexión, código abierto, autoalojado, captura de pantalla, correo, clic (anglicismos)"},
  {"discouraged": "\\bNO\\b(?! INDICADO)", "preferred": "no (minúsculas; NO solo dentro de un valor literal)"}
]
```
