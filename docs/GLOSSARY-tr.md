# Turkish glossary and style rules (aistepguide.com)

Built 2026-12-08 from the real Turkish text, not from a wish list.

**Corpus:** `site/content/tr/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). Body prose is what `scripts/article_qa.py lang tr` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept (English source titles in link text add a few English hits, and several rules skip text inside `[...]`). Front matter is only checked for English sentences. Counts below are raw regex matches ("hits, files") over that prose for all 107 files, computed with Python; rerun before relying on an exact number. Turkish UI strings live in `site/strings.tr.json` (there is no `site/apps/i18n/tr.json`).

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels (often quoted in English with a Turkish gloss, e.g. **Otomatik çevir** (Auto-translate)), plan names (Free, Plus, Pro), API parameter names and source titles stay as the vendor writes them. Established loanwords stay in Latin script, unchanged: token, API, RAG, LLM, MCP, embedding, webhook, prompt caching, prompt injection, function calling, commit, diff, backoff, tokenizer. Turkish suffixes go after an **apostrophe** and follow the **pronunciation** of the loanword or of the letter names of an abbreviation (TDK rule): token'ı, token'lar (said "tokın"), embedding'i, embedding'ler, webhook'lar, Claude'un ("klod"), OpenAI'ın ("-ay"), API'nin / API'yi (a-pe-i), LLM'nin / LLM'ler (le-le-me), PDF'yi / PDF'de (pe-de-fe), CV'yi, URL'yi, JSON'u, RAG'ın / RAG'a (said "rag").

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **ajan**, pl. **ajanlar**; **yapay zeka ajanı** on first mention and in titles | agent, agent'lar as a Turkish noun (0 in prose; "agent" survives only in English source titles and "user agent" in the robots.txt guide); AI ajanı (1, link text) | ajan(lar) 141 in 29 files; yapay zeka ajanı 26 in 16 | Yapay zeka ajanı bir hedefe birkaç adımda ilerler. |
| 2 | token | **token**, pl. **token'lar**; suffixes with apostrophe and back vowels: token'ı, token'ın, token'a, token'lık | tokenı, tokenlar, tokena (no apostrophe: 19 hits in 8 files, 12 in yapay-zeka-ajan-maliyeti); tokeni / tokenler (front vowels: 2 in 1); tokens in Turkish prose (0 outside source titles) | token'+suffix 44 in 14 files | 6.000 token'lık talimat her istekte yeniden gider. |
| 3 | prompt | **istem**, pl. **istemler**; first mention may gloss **istem (prompt)** (UI strings do this) | bare *prompt* / promptlar as a common noun (8 in 6 files, e.g. "[daha iyi prompt yazma]", "ChatGPT promptları"); Günün prompt'u (UI string `potd_title`) | istem forms 378 in 72 files | İyi bir istem rolü, görevi ve biçimi söyler. |
| 4 | prompt engineering | **prompt mühendisliği** (fixed field name, as in the hub article) | prompt engineering in Turkish prose (6 in 5 files); istem mühendisliği (8 in 6, tolerated but do not add more) | 14 in 13 files | Prompt mühendisliği rehberi daha ileri gider. |
| 5 | system prompt | **sistem istemi** | system prompt (1, glossary headword with gloss), sistem prompt'u (0) | 20 in 13 files | Sabit kuralları sistem istemine koyun. |
| 6 | prompt injection | **prompt injection** (hub article title "Prompt injection nedir..."); first mention may add **(istem enjeksiyonu)** | istem enjeksiyonu alone (16 in 8 files, tolerated as a gloss; do not make it the main term) | prompt injection 26 in 21 files (20 bare, 6 glossed) | Getirilen metin prompt injection taşıyabilir. |
| 7 | context window | **bağlam penceresi** | context window (0 in prose; only source titles and the glossary headword) | 51 in 35 files | Bağlam penceresi bir sınırdır, hedef değil. |
| 8 | hallucination | **halüsinasyon**; plain-language **uydurma** is fine | halusinasyon, halüsünasyon, hallucination (0) | halüsinasyon 67 in 42; uydurma 77 in 37 | Halüsinasyonlar kendinden emin görünür. |
| 9 | LLM | **LLM** (LLM'ler, LLM'nin); first mention **büyük dil modeli (LLM)** | LLMs, LLM'in, LLM'lar (0) | LLM 45 in 16; büyük dil modeli 4 | Bir LLM sonraki token'ı tahmin eder. |
| 10 | AI | **yapay zeka** (no circumflex, no abbreviation); "AI" only in names (AI Step Guide, Google AI Studio, NIST AI RMF, Voyage AI) | AI ile / AI botu / AI ajanları / AI gizlilik in prose (12 hits in 4 files, incl. headings "AI ile CV hazırlama"); YZ (2 in 1); yapay zekâ (0) | yapay zeka 730 in 95 files | Yapay zekayı güvenle kullanın. |
| 11 | generative AI | **üretken yapay zeka** | üretici yapay zeka (0) | 10 in 5 | Üretken yapay zeka kaynak uydurabilir. |
| 12 | RAG | **RAG**; first mention **RAG (retrieval-augmented generation)**, optional Turkish gloss **getirmeyle desteklenen üretim** | three different Turkish expansions (erişimle desteklenen üretim 1, getirmeyle zenginleştirilmiş üretim 1, geri getirme 2): pick one | RAG 56 in 16 | RAG önce ilgili pasajları bulur, sonra yanıtlar. |
| 13 | fine-tuning | **ince ayar**; first mention **ince ayar (fine-tuning)** | fine tuning, finetuning (0) | ince ayar 15 in 5; fine-tuning 3 (glosses) | İnce ayardan önce istemi test edin. |
| 14 | embedding | **embedding** (embedding'i, embedding'ler); **gömme** as verb/noun in pipelines (gömmek, gömme hattı) | embeddingı, embeddinglar (0) | embedding 30 in 6; gömme 22 in 7 | Her parça bir embedding'e dönüşür. |
| 15 | vector database | **vektör veritabanı** | vector store (0) | 4 in 2 | Prototip için vektör veritabanı gerekmez. |
| 16 | chunk | **parça**, **parçalara bölmek** (gloss once: "parçalara (chunk)") | chunk in prose (1, gloss only) | parça 166 in 49; parçalara böl- 59 | Doğru parçanın getirildiğini ölçün. |
| 17 | workflow | **iş akışı**; **akış** for an n8n/Zapier flow | workflow (2, both glossary/gloss) | iş akışı 70 in 34; akış 31 | n8n'de bir webhook iş akışını başlatır. |
| 18 | caching | **prompt caching** (feature name), **önbellek** (noun), **önbellekleme**, **önbellek isabeti** | caching / cache alone (0) | prompt caching 13 in 6; önbellek 72 in 15 | Prompt caching ile tekrar eden girdi ucuzlar. |
| 19 | MCP | **MCP**; **MCP sunucusu**, **MCP istemcisi**; Model Context Protocol (Model Bağlam Protokolü) | MCP server (12 in 4 files, nearly all in mcp-server-yapimi where it is the target keyword; tolerated there, not linted) | MCP 68 in 19; MCP sunucusu 9 in 6 | MCP sunucusu araçları istemciye sunar. |
| 20 | API | **API** (API'nin, API'yi, API'ler); first mention **uygulama programlama arayüzü (API)** | API'nın, API'yı (0) | 170 in 37 | API anahtarını koda yazmayın. |
| 21 | function calling | **function calling (araç çağırma)**; **araç çağrısı** for one call | tool call in prose (1) | function calling 6; araç çağırma/çağrısı 12 | Model bir araç çağrısı ister, uygulama çalıştırır. |
| 22 | input / output tokens | **girdi token'ı**, **çıktı token'ı** | giriş token'ı, input token (0) | girdi token 17; çıktı token 12 | Milyon girdi token'ı başına 2 dolar. |
| 23 | request / response | **istek** / **yanıt** (**cevap** also natural) | none | istek 78; yanıt 362; cevap 109 | API isteği bir yanıt döndürür. |
| 24 | rate limit | **hız sınırı**; general **sınır** (also **limit** in plan contexts, tolerated) | rate limit, hız limiti (0) | hız sınırı 6; sınır 310; limit 41 | 429 hız sınırına çarptığınızı söyler. |
| 25 | retry / backoff | **yeniden deneme**; **backoff** stays (gloss once: **üstel bekleme (backoff)**) | retry (0) | yeniden dene- 49 in 16; backoff 7 in 4 | 429'da backoff ile yeniden deneyin. |
| 26 | checklist | **kontrol listesi** | checklist (0) | 67 in 52 | Yazdırılabilir kontrol listesini indirin. |
| 27 | cheat sheet | **kopya kağıdı** (resource title "Prompt Şablonu Kopya Kağıdı") | cheat sheet (0); kopya kâğıdı (3 prose + UI `hero_sub2`) see conventions | kopya kağıdı 5 prose, 4 UI | Tek sayfalık kopya kağıdını saklayın. |
| 28 | free tier | **ücretsiz plan** (UI strings: "ücretsiz planlarla") | ücretsiz katman (30 in 13 files, a free-tier calque; replace on edit, not linted); free tier (0) | 23 in 11 | Ücretsiz plan sınırları sık değişir. |
| 29 | privacy | **gizlilik**; **kişisel veri** | privacy (2, both quoted UI labels) | gizlilik 106 in 50 | Ödeme yapmak gizliliği çözmez. |
| 30 | crawler | **tarayıcı bot** / **yapay zeka botu**; **arama motoru tarayıcısı** | crawler in prose (0; only user-agent tables and source titles) | bot forms 76 in 28 | robots.txt bir yapay zeka botunu durdurmaz, rica eder. |
| 31 | robots.txt | **robots.txt** (lowercase, in code or plain) | Robots.txt at sentence start (0) | 7 | robots.txt bir güvenlik önlemi değildir. |
| 32 | email | **e-posta** | e-mail, email (2, both the product name "Email Routing") | 90 in 31 | Yapay zekayla e-posta yazmak. |
| 33 | chatbot | **sohbet botu**; **sohbet asistanı** for ChatGPT-style apps | chatbot (0) | sohbet botu 27; sohbet asistanı 22 | SSS sohbet botu kurmak. |
| 34 | script | **betik** | script (0 in prose) | 100 in 47 | Betiği yalnızca Python 3.9 ile çalıştırın. |
| 35 | app | **uygulama** | app (1) | 239 in 68 | Uygulamayı kimin yayımladığına bakın. |
| 36 | offline / local | **çevrimdışı**; **yerel** (yerel model) | offline (0) | çevrimdışı 16 in 10 | Ollama ile çevrimdışı yapay zeka. |
| 37 | open source | **açık kaynak**; **açık ağırlıklı model** for open-weight | open source (0) | 8 | Açık ağırlıklı model her kullanıma açık değildir. |
| 38 | screenshot / backup | **ekran görüntüsü** / **yedek** | screenshot, backup (0) | 10 / 11 | Ekran görüntüsüne anahtar koymayın. |
| 39 | document / docs | **belge**, **belgeler** (vendor docs: **resmi belgeler**) | doküman (29 in 12), dokümantasyon (14 in 8): replace on edit, not linted | belge 311 in 81 | Güncel ayrıntıyı resmi belgelerden doğrulayın. |
| 40 | word | **sözcük** or **kelime** (both natural; keep one per article) | none | sözcük 101; kelime 67 | Token sözcük değildir. |
| 41 | trade-off | **ödünleşim** | takas (4 in 4 files, incl. two table headers "Takas") | 6 in 5 | Ödünleşim: kalite karşılığında gizlilik. |
| 42 | node / trigger | **düğüm**, **tetikleyici** | node, trigger (only inside UI names: "Gmail Trigger düğümü") | 22 / 16 | Webhook düğümü tetikleyici görevi görür. |
| 43 | log | **günlük(ler)**, **kayıt** | log (3) tolerated in cron context | günlük 64 | Sunucu günlüklerinizi okuyun. |
| 44 | settings / sign in | **ayarlar**; **oturum açmak** | giriş yapmak (1), tolerated | ayarlar 108; oturum aç- 26 | Ayarlar'ı, sonra Altyazılar'ı açın. |
| 45 | publish | **yayımlamak** (text, page, release, model version) vs **yayınlamak** (broadcast, stream, upload a video to a channel) | yayınlamak for releasing a model or text (llm-degerlendirme "yayınlamayın", blog "Yayınla düğmesi", 5 hits) | yayımla- 93 in 39 | Testi geçmeyen sürümü yayımlamayın. |
| 46 | level (front matter) | **Başlangıç**, **Orta düzey** (UI `level_b`, `level_i`) | none (56 / 17, all consistent) | 73 | level: Başlangıç |
| 47 | page names | **Gizlilik Politikası**, **Kullanım Koşulları**, **Çerez Politikası** (title case, as the page titles) | Gizlilik politikası (1 prose + UI `privacy`), gizlilik politikası (3, fine when it means a vendor's policy) | 16 / 9 / 8 | Ayrıntılar için Gizlilik Politikası'na bakın. |

## 2. Calques and stiff phrasing found

The Turkish reads naturally overall: the reader is addressed as **siz** almost everywhere, there are 0 "sadece"-heavy passages (yalnızca 462 vs sadece 1), 0 "vs.", 0 em dashes, 0 curly apostrophes. The problems are label drift, ALL-CAPS emphasis, a few English and Vietnamese leftovers, suffix spelling on loanwords, and number formats in two technical articles.

| Found (count) | Where | Better |
|---|---|---|
| ALL-CAPS emphasis in the "does not apply" label: **Bunun GEÇERLİ OLMADIĞI durumlar** 3 (heading), **Bu tavsiyenin geçerli OLMADIĞI durumlar.** 4, **Ne zaman geçerli DEĞİL.** 4, **Bu tavsiye ne zaman GEÇERLİ DEĞİL.** 3 ... (OLMADIĞI 11, DEĞİL 10, GEÇERLİ 9; 21 files) | 21 articles | lower case, one label |
| The same label in 11 shapes: **Bu ne zaman geçerli değil?** 8, **Bu öneriler ne zaman geçerli değil?** 6, **Bu öneri ne zaman geçerli değil?** 5, **Bu tavsiyenin geçerli olmadığı durumlar** 1, **Bu plan ne zaman geçerli değil?** 1, plus the caps forms above (about 45 places in 34 files) | 34 articles | **Bu ne zaman geçerli değil?** (question mark inside the bold) |
| Bold step labels end with a period or a colon at random: **Çözüm:** 28 / **Çözüm.** 23; **Ne olur:** 24 / **Ne olur.** 8; **Neden:** 19 / **Neden.** 8; **Doğrusu:** 12 / **Doğrusu.** 6; **Kanıt:** 6 / **Kanıt.** 6; verification label in four forms: **Nasıl doğrulanır:** 5, **Nasıl doğrularsınız.** 5, **Doğrulama.** 7, **Doğrulayın.** 3 | about 10 articles | Colon inside the bold: **Çözüm:**, **Ne olur:**, **Neden:**, **Doğrusu:**, **Kanıt:**, **Nasıl doğrulanır:** |
| Closing headings drift: **Önemli çıkarımlar** 32 vs **Önemli noktalar** 7, **Temel çıkarımlar** 7, **Öne çıkanlar** 6; **Derine inin** 34 vs **Derine inelim** 4, **Derinlemesine: ...** 5 | 20 + 9 articles | ## Önemli çıkarımlar; ## Derine inin (may continue ": konu") |
| `**Kaynaklar (kontrol: 2026-12-02)**` bold line (12 in 12 files), while the UI renders "Kaynaklar ve ileri okuma" and "Son doğrulama" from front matter | 12 articles | `## Kaynaklar`, then **Son doğrulama: YYYY-AA-GG.** (or drop the line when front matter `sources:` already renders it) |
| English left in Turkish prose: "AI ile CV hazırlama" (heading, H2 and bullet), "Her AI botunu", "AI gizlilik", "AI halüsinasyonları", "[AI ajanları]" (12 hits in 4 files); "prompt engineering rehberi" (6 in 5) | yapay-zeka-ile-cv-hazirlama, yapay-zeka-botlarini-engelleme-robots-txt, others | yapay zeka ile, yapay zeka botu, prompt mühendisliği rehberi |
| Vietnamese localisation leftovers: "Sen misin, Minh?", "Lan'a sorun"; Vietnam police / ministry advice as the only national example in the voice-cloning guide (Vietnam 4 hits) | yapay-zeka-ses-klonlama-dolandiriciligi, ses-kaydini-ucretsiz-yaziya-dokme | Turkish names (Ayşe, Mehmet); add or prefer Turkish sources (e.g. Emniyet / USOM advice) next to the Vietnamese ones |
| "sahip olmak" as a calque of *have*: "Sahip olduğunuz her cihaz için ayrı bir soket", "zaten sahip olduğunuz hesaplar", "kitaplık sürümlerine sahip olabilir", "bağlayıcılara sahip olup olmadığını" (21 in 17 files) | mcp-nedir, yapay-zeka-gizlilik-ayarlari, python-sanal-ortam-venv, n8n-zapier-make | Possessive or var/yok: "her cihazınız için", "kullandığınız hesaplar", "kendi kitaplık sürümleri olabilir", "bağlayıcısı var mı" |
| "takas" for *trade-off*: "Yerel model bir takastır.", table headers "Takas" (4 in 4) while 5 files use ödünleşim | ollama-ile-cevrimdisi, yapay-zeka-halusinasyon, chatgpt-claude-gemini, ucretsiz-yapay-zeka-araclari | **ödünleşim**, or rephrase: "Yerel modelin bir bedeli var." |
| "... ihtiyacınız var" for *you need* (17 in 17 files): "bir Anthropic API anahtarına ve Python 3'e ihtiyacınız var" | many | Often lighter: "... gerekir", "Gerekenler: ..." (tolerated, not linted) |
| Missing apostrophe / wrong harmony on loanwords: "milyon girdi tokenı başına", "[tokenlar]", "100.000 tokena kadar" (19 in 8), "girdi tokeni x girdi fiyatı" (2); PDF'i / PDF'in / PDF'te (10 in 4) next to PDF'yi / PDF'nin / PDF'de | yapay-zeka-ajan-maliyeti, hangi-yapay-zeka-modeli, yapay-zeka-ile-pdf-ozetleme | token'ı, token'lar, token'a; PDF'yi, PDF'nin, PDF'de |
| Suffix drift on brands: OpenAI'ın 22 vs OpenAI'nin 9 / OpenAI'ye 2; RAG'ın 2 / RAG'a 1 vs RAG'i 1 / RAG'de 1 | 5 + 2 files | OpenAI'ın, OpenAI'a, OpenAI'da; RAG'ın, RAG'a, RAG'da (convention; not linted, both readings exist) |
| Number format: "2 $", "**1,29 $**", "10 $" (10 hits, one article) vs "5 dolar" elsewhere; dot decimals "0.96", "p = 0.0625", "-21.57 LUFS", "23.976" (19 in 4); solid "57000", "96000 Hz" (3 in 2) | yapay-zeka-ajan-maliyeti, gomme-vektorleri, llm-degerlendirme, video-ses-yuksekligi-lufs, ucretsiz-srt-altyazi, ucretsiz-ocr | 2 dolar, 1,29 dolar; 0,96; -21,57 LUFS; 23,976; 57.000; 96.000 Hz |
| Verification dates written long: "5 Aralık 2026'da kontrol edildi", "5 Aralık 2026 tarihli", "5 Aralık 2026 tarihinde okunan" (4 in 3) next to ISO (46 in 33) | yapay-zeka-ajan-maliyeti, yapay-zeka-botlarini-engelleme, odevde-yapay-zeka | 2026-12-05'te kontrol edildi |
| Front matter `value:` left in English (18 of 85; `article_qa.py lang tr` reports only 7 of them as errors because its heuristic needs three English function words; e.g. "A two-pass chunked extraction prompt ...", "A tested-pattern redaction script ..."); title "robots.txt ile AI botlarını engelle, AI araması kalsın" uses AI and the sen imperative | yapay-zeka-toplanti-notlari, n8n-ile-e-posta-otomasyonu, yapay-zeka-guvenli-kullanim, yapay-zeka-botlarini-engelleme | Translate `value`; title in siz form: "robots.txt ile yapay zeka botlarını engelleyin, yapay zeka aramasında kalın" |
| Circumflex drift: resmi 52 / resmî 31; kağıt 11 / kâğıt 6 (UI 4 / 1); hikaye 16 / hikâye 2 (UI "hikâyeler") | many | See conventions (majority form; not linted) |
| UI strings out of line: `potd_title` "Günün prompt'u", `demo_hint` "Kendi metnini yaz" (sen), `pt_cta_send` / `pt_cta_ways` "gönder" / "gör" in a siz interface, `hero_sub2` "kâğıtları" vs four "kağıtları", `ch_note` "yayınlanıyor" | site/strings.tr.json | "Günün istemi", "Kendi metninizi yazın", "İş birliği teklifi gönderin", "İş birliği yollarını görün", "kağıtları" |

## 3. Conventions

- **Register:** **siz** for the reader everywhere: articles, resources, UI and legal pages (siz/sizin/size 297 forms and -yorsunuz/-abilirsiniz 161 in 73 files; imperatives in -in/-ın/-un: kontrol edin, deneyin, okuyun, kullanın 716 in 100 files; second-person singular towards the reader 0). Legal pages keep their formal siz plus impersonal passive ("işlenir", "saklanır"); do not make them chattier. **Sen** appears only inside sample prompts addressed to the model ("Bana [durum] konusunda yardım ediyorsun.", "Yalnızca verdiğim bilgileri kullan."), where it is correct and stays. Short UI buttons may use the bare stem (Ara, Gönder, İndir, Kabul et, Reddet), but sentences and CTAs with an object use siz ("Rehberleri okuyun"). The site speaks as **biz** ("Ne yapıyoruz?", "İstatistik uydurmuyoruz").
- **Loanwords:** keep Latin script and English spelling for the terms in the intro; no Turkified spellings (tokın, prompt'ı) and no Turkish letters inside them. Gloss once in parentheses where a Turkish term exists: istem (prompt), ince ayar (fine-tuning), RAG (retrieval-augmented generation), prompt injection (istem enjeksiyonu). After that use one form per article.
- **Apostrophe with suffixes:** always before a suffix on a proper noun, abbreviation, number or Latin loanword: Claude'un, API'yi, n8n'in, 429'u, token'lar, webhook'lar, `.srt` dosyası. Harmony follows how the word is *said*: token (tokın) → token'ı, token'lar; embedding → embedding'i; Markdown → Markdown'u; OpenAI → OpenAI'ın; abbreviations by Turkish letter names: API'nin, LLM'nin, PDF'nin, CV'yi, URL'yi, SRT'yi, CSV'yi; MCP → MCP'nin (me-ce-pe). Do not put an apostrophe before a suffix on a common Turkish word.
- **Dotted and dotless I:** capital of i is **İ**, of ı is **I** (İstem, İndir, İçerik, İş akışı; Işık). Never write ASCII-only Turkish in prose (icin, degil, kullanim); slugs and anchors are the only ASCII places. Watch automatic capitalisation in headings and ALL-CAPS: "İPUCU", not "IPUCU". Lowercasing in code (`.lower()`) is not Turkish-aware; mention it if a code sample sorts or compares Turkish words.
- **Circumflex:** use the majority form, which is the plain spelling except where the hat changes meaning: **hâlâ** (24, 0 "hala"; hala means aunt), **kâr** (profit). Otherwise plain: **resmi** (52 vs resmî 31), **kağıt** (11 vs 6 in prose; UI 4 vs 1; resource title "Kopya Kağıdı"), **hikaye** (16 vs 2), **yapay zeka** (730 vs yapay zekâ 0). Normalise when you edit a paragraph; these are not linted because the gain does not justify mass edits.
- **Quotation marks:** straight double quotes **" "** for quoted words, UI strings and sample phrases (560 pairs in 88 files; curly 1, «» 0). Inside a quote use single straight quotes. The apostrophe is the straight **'**.
- **Thousands separator:** **point** from four digits for quantities: **1.000 arama**, **6.000 token**, **100.000 token**, **1.000.000** (70 in 17 files). Technical identifiers stay solid: ports (11434), RFC numbers (RFC 9309), law numbers (6698 sayılı KVKK), resolutions (1080 x 1920), byte or character limits copied from a spec (1024 karakter), years. Never comma-grouped (the only "1,000.5" is a deliberate example).
- **Decimal separator:** **comma**: 0,75; 1,29 dolar; 2,67 kat; -21,57 LUFS (64 uses). Dots stay only in version numbers (Python 3.9, Sonnet 5.5, WCAG 2.2, JSON-RPC 2.0, FFmpeg 8.1.2), legal section numbers (12.5) and code.
- **Percent:** Turkish order, sign first with no space: **%26**, **%99** (17 uses), or in words **yüzde 30** (8). Suffix after an apostrophe: %26'sı. Never "26%" (0).
- **Money:** **N dolar** (2 dolar, 1,29 dolar, milyon girdi token'ı başına 2 dolar); "ABD doları" once if the currency could be unclear; TL as **TL** after the number. Never "$2" or "2 $" (the cost article is the only offender). Table column headers may say "(dolar)" once instead of repeating the unit.
- **Dates:** ISO **YYYY-AA-GG** for every verification, check or publication date in prose: "2026-12-02'de kontrol edildi" (46 uses in 33 files). Historic events and legal effective dates keep the long Turkish form: "26 Ocak 2023'te", "25 Kasım 2024'te duyurduğu". Month names are capitalised only in full dates.
- **Units and spacing:** space between number and unit: **60 saniye**, **5 dk**, **10 MB**, **96.000 Hz**, **-14 LUFS**, **1080 x 1920**. No space before : ; ? ! (0 found). One space between Latin and Turkish words as usual; no extra spacing around inline code.
- **Dashes and ellipsis:** no em dashes (0); en dash only in ranges inside headings like "A–F arası" (3, fine). Prefer colon, comma or a new sentence. Use "..." only in quoted UI or truncated table cells (7).
- **Abbreviations:** **örneğin** in prose (71); "ör." only inside tight table cells or placeholders ("[ROL, ör. proje yöneticisi]"); **bkz.** is fine in the glossary and cross-references (32). No "vs.", "i.e.", "e.g.", "vb." in prose. No "YZ" for yapay zeka. "SSS" only as a short name for an FAQ page or bot ("SSS sohbet botu"); the heading is always **Sık sorulan sorular** (85 / 85).
- **Labels:** step labels in bold end with a **colon inside the bold**: **Çözüm:**, **Ne olur:**, **Neden:**, **Doğrusu:**, **Kanıt:**, **Nasıl doğrulanır:**, **Beklenen sonuç:** (25, already uniform), **Varyasyon:**. The "when this does not apply" label is **Bu ne zaman geçerli değil?** with no caps. Sources: `## Kaynaklar` (UI heading "Kaynaklar ve ileri okuma") with **Son doğrulama: YYYY-AA-GG.** (UI `verified`). Q&A format uses **S:** for the question in bold and a plain answer paragraph (rag-nedir, gemini, chatgpt-guvenli-mi); keep "C:" only where already used consistently in one article.
- **Section headings:** **Sık sorulan sorular** (85), **Önemli çıkarımlar** (32; UI figure caption `fig3_alt` "Temel çıkarımlar" should follow), **Derine inin** (34, may continue ": konu"). Headings are sentence case; article titles may keep their SEO title case. Front matter `level` is **Başlangıç** or **Orta düzey**.
- **Names in examples:** Turkish sample names (Ayşe, Mehmet, Zeynep, Can), Turkish places and Turkish institutions where an example needs a country. Keep foreign names only when quoting a real source.
- **English inside Turkish prose:** only the loanwords above, product and plan names, quoted UI labels with a Turkish gloss, source titles in link text and sample prompts. All front matter text fields (`title`, `description`, `value`, `glance`, `flow`) must be Turkish.

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped. Run them on prose only: fenced code, inline code, URLs and link targets stripped. Several rules skip text inside `[...]` link text so English source titles do not fire. Rules 1 to 10 flag current problems; rules 11 to 34 are guards for English leftovers, wrong suffix harmony and wrong-script spelling that are at 0 today. Hits at the time of writing (articles, raw): bare prompt 8 in 6 files, token suffix 21 in 8, PDF suffix 10 in 4, AI / prompt engineering 17 in 9, caps label 30 in 21, number format 32 in 6, long verification date 4 in 3, Vietnamese names 2 in 2, YZ 2 in 1, curly quotes 2 in 1; 61 article/rule warnings in total. Label punctuation, closing headings, `**Kaynaklar (kontrol: ...)**`, ücretsiz katman, doküman, takas and circumflex spelling are documented above but not linted, to keep the warning list short and actionable.

```json
[
  {"discouraged": "(?<![(\\[\\w])(?<!System )(?<!system )\\b[Pp]rompt(?:lar\\w*|'\\w+|u|un|a|ta|ı|ın)?\\b(?! (?:[Cc]aching|[Ii]njection|mühendisliği|[Ee]ngineering|Nasıl|[Şş]ablon\\w*|\\(istem)\\b)(?!\\)|-| \\(istem)", "preferred": "istem / istemler (ilk geçişte \"istem (prompt)\" olabilir)"},
  {"discouraged": "\\b[Tt]oken(?:ı|ın|a|da|dan|lar|ları|ların|larını|lara|la|lı|ıdır|ını)\\b|\\b[Tt]oken'?(?:i|in|e|de|den|ler|leri|lerin|li|ini)\\b", "preferred": "token'ı, token'ın, token'a, token'lar (kesme işareti + kalın ünlü)"},
  {"discouraged": "\\bPDF'(?:i|in|im|imi|te|ten)\\b", "preferred": "PDF'yi, PDF'nin, PDF'de, PDF'den (harf okunuşu: pe-de-fe)"},
  {"discouraged": "\\bAI (?:ile|bot\\w*|eğitim\\w*|gizlilik\\w*|halüsinasyon\\w*|ajan\\w*|arama\\w*|araç\\w*|model\\w*)\\b|\\b[Pp]rompt [Ee]ngineering\\b(?! guide)", "preferred": "yapay zeka ile / yapay zeka botu / prompt mühendisliği"},
  {"discouraged": "\\b(?:DEĞİL|OLMADIĞI|GEÇERLİ)\\b", "preferred": "**Bu ne zaman geçerli değil?** (büyük harfle vurgu yok)"},
  {"discouraged": "\\d\\s?\\$|\\$\\s?\\d|(?<![\\w.])-?0\\.\\d+(?![\\w.])|(?<![\\w.])-\\d+\\.\\d+(?= ?(?:LUFS|dBTP|sınır))|\\b23\\.976\\b|(?<![\\w.,\\d-])\\d{5,}(?![\\d.,-])(?! port)", "preferred": "N dolar; ondalık virgül (0,96; -21,57 LUFS); binlik nokta (57.000)"},
  {"discouraged": "\\b\\d{1,2} (?:Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık) 2026(?:'da|'de)? (?:kontrol|okun|tarihli|tarihinde)", "preferred": "YYYY-AA-GG (ör. 2026-12-05'te kontrol edildi)"},
  {"discouraged": "\\bMinh\\b|\\bLan'a\\b", "preferred": "Türkçe örnek ad (Ayşe, Mehmet, Zeynep)"},
  {"discouraged": "\\bYZ\\b", "preferred": "yapay zeka (kısaltma yok)"},
  {"discouraged": "[“”‘’]", "preferred": "düz tırnak \" \" ve düz kesme işareti '"},
  {"discouraged": "(?<!\\[)\\b[Tt]okens\\b(?![^\\[\\n]*\\])", "preferred": "token'lar"},
  {"discouraged": "\\b[Aa]gent(?:lar\\w*|ler\\w*|'\\w+)|\\b(?:AI|yapay zeka|[Yy]apay [Zz]eka) [Aa]gent\\w*", "preferred": "ajan, yapay zeka ajanı, ajanlar"},
  {"discouraged": "(?<!\\*\\*)\\b[Cc]ontext window\\w*\\b(?! \\()(?![^\\[\\n]*\\])", "preferred": "bağlam penceresi"},
  {"discouraged": "\\b[Hh]allucination\\w*(?! \\()(?![^\\[\\n]*\\])|\\b[Hh]alusinasyon\\w*|\\b[Hh]alüsünasyon\\w*", "preferred": "halüsinasyon"},
  {"discouraged": "\\b[Ff]ine tuning\\b|\\b[Ff]inetuning\\b", "preferred": "ince ayar (ilk geçişte \"ince ayar (fine-tuning)\")"},
  {"discouraged": "\\b[Ee]mbedding'?(?:ı|ın|a|da|dan|lar\\w*)\\b|\\b[Ee]mbeddingler\\w*", "preferred": "embedding'i, embedding'ler (ince ünlü)"},
  {"discouraged": "(?<!\\()\\b[Cc]hunk(?:s|lar\\w*|'\\w+)?\\b(?!\\))", "preferred": "parça, parçalara bölmek"},
  {"discouraged": "(?<!\\*\\*)\\b[Ww]orkflow\\w*\\b(?! \\()(?!\\))", "preferred": "iş akışı"},
  {"discouraged": "(?<![Pp]rompt )(?<!Context )\\b[Cc]aching\\b|\\b[Cc]ache\\b", "preferred": "önbellekleme, önbellek (özellik adı: prompt caching)"},
  {"discouraged": "(?<!\\*\\*)\\b[Ss]ystem prompt\\w*(?! \\()|\\b[Ss]istem prompt\\w*", "preferred": "sistem istemi"},
  {"discouraged": "\\b[Rr]ate limit\\w*|\\b[Hh]ız limit\\w*", "preferred": "hız sınırı"},
  {"discouraged": "\\b[Cc]heck ?list\\w*|\\b[Cc]heat ?sheet\\w*", "preferred": "kontrol listesi / kopya kağıdı"},
  {"discouraged": "\\b[Ff]ree tier\\b|\\b[Ff]ree plan\\b", "preferred": "ücretsiz plan"},
  {"discouraged": "\\b[Pp]rivacy\\b(?! &| Hub)(?![^\\[\\n]*\\])", "preferred": "gizlilik"},
  {"discouraged": "\\b[Cc]rawler\\w*", "preferred": "tarayıcı bot, yapay zeka tarayıcısı"},
  {"discouraged": "\\b[Rr]etr(?:y|ies)\\b(?![^\\[\\n]*\\])", "preferred": "yeniden deneme"},
  {"discouraged": "\\b[Ee]-?mail\\w*(?! Routing)|\\b[Cc]hatbot\\w*|\\b[Ss]creenshot\\w*|\\b[Oo]ffline\\b|\\b[Bb]ackup\\w*|\\b[Oo]pen[- ]source\\b", "preferred": "e-posta, sohbet botu, ekran görüntüsü, çevrimdışı, yedek, açık kaynak"},
  {"discouraged": "\\bLLMs\\b|\\bLLM'(?:in|i|e|a|ı|ın|lar\\w*)\\b", "preferred": "LLM'ler, LLM'nin, LLM'yi (harf okunuşu: le-le-me)"},
  {"discouraged": "\\bAPI'(?:nın|yı|ya|sı|lar\\w*)\\b", "preferred": "API'nin, API'yi, API'ye, API'si, API'ler (ince ünlü)"},
  {"discouraged": "\\b[Yy]apay zekâ\\w*", "preferred": "yapay zeka (şapkasız)"},
  {"discouraged": "\\bI(?:çerik|ş|lk|ndir|stem|yi|ki|çin|zin|nsan|şlem|leri)\\w*|\\b(?:icin|degil|kullanim|gore|ozet|sozluk)\\b", "preferred": "İçerik, İş, İlk, İndir; için, değil, kullanım (Türkçe harf)"},
  {"discouraged": "\\d\\s?%|\\d+ ?yüzde\\b", "preferred": "%N (ör. %26) ya da \"yüzde N\""},
  {"discouraged": "\\bvs\\.|\\bvb\\.\\)|\\bi\\.e\\.|\\be\\.g\\.", "preferred": "\"ile\", \"örneğin\", \"yani\""},
  {"discouraged": "\\b[Ss]ohbet ?GPT\\b|\\bChat GPT\\b|\\bChatGpt\\b", "preferred": "ChatGPT"}
]
```
