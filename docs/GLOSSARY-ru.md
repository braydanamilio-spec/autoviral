# Russian glossary and style rules (aistepguide.com)

Built 2026-12-07 from the real Russian text, not from a wish list.

**Corpus:** `site/content/ru/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). The language code is `ru`. Body prose is what `scripts/article_qa.py lang ru` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept (English source titles in links therefore add a few Latin hits); front matter is only checked for English sentences. Counts are raw regex matches ("hits, files") on body prose with the front matter removed; rerun before relying on an exact number. Russian UI strings live in `site/strings.ru.json` (there is no `site/apps/i18n/ru.json`).

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names, channel names (AI Step by Step) and source titles stay as the vendor writes them. Russian takes Cyrillic transliteration for settled everyday loanwords and keeps Latin only for acronyms, product names and terms that have no stable Russian form. Keep as Cyrillic: токен, промпт, агент, эмбеддинг, вебхук, чат-бот, скрипт, чек-лист, бенчмарк, триггер, кеш, офлайн, скриншот. Keep as Latin: LLM, RAG, MCP, API, JSON, prompt injection, prompt caching, function calling, n8n, robots.txt. Latin acronyms and names **never take case endings**: write «в RAG», «с MCP», «по API»; to attach a Russian noun use a hyphen, Latin part first: **API-ключ**, **MCP-сервер**, **RAG-система** (0 forms like «RAGе» or «API’шка»). Cyrillic loanwords decline normally: токены, токенов, токенам, о промптах. Gender: **промпт**, **токен**, **агент**, **чек-лист** masculine; Latin acronyms never decline, so «ключ API» is written as «API-ключ» (term 19).

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | token | **токен**, pl. **токены** | token in Latin, токены input (0 in prose, high-risk), токенайзер / токенизер (0) | токен* 216 in 42 files | Токен — небольшой фрагмент текста. |
| 2 | input / output tokens | **входные токены** / **выходные токены**; «на входе» / «на выходе» | input tokens (0, high-risk) | входн* 16 / выходн* 9 | 15 000 входных и 1 000 выходных токенов. |
| 3 | tokenizer | **токенизатор** | токенайзер (0) | 9 in 2 files | Точный подсчёт даёт токенизатор провайдера. |
| 4 | prompt | **промпт**, pl. **промпты** (Cyrillic, declines) | промт, prompt in running text (0 Latin outside prose titles), «подсказка» is used for a UI hint or a short instruction (22 in 15 files), tolerated | промпт* 328 in 66 files | Хороший промпт называет роль, задачу и формат. |
| 5 | system prompt | **системный промпт** | system prompt, системное сообщение, системная подсказка (0, high-risk); «системные инструкции» (3) tolerated | 20 in 13 files | Постоянные правила держите в системном промпте. |
| 6 | prompt engineering | **промпт-инжиниринг** (hyphen), «руководство по промпт-инжинирингу» | prompt engineering in Latin (6 in 4 files), промпт-инженерия (0), инженерия промптов (0) | 18 in 17 files | Держите рядом руководство по промпт-инжинирингу. |
| 7 | prompt injection | **prompt injection** (Latin, indeclinable; «Prompt injection:» at sentence start) | внедрение промптов (10 in 3 files, incl. one heading), промпт-инъекция (0), инъекция промпта (0) | prompt injection 32 in 21 files | Prompt injection: в письме были инструкции для вашей модели. |
| 8 | agent | **агент**; **ИИ-агент** on first mention and in titles (hyphen, Cyrillic ИИ) | AI-агент, ИИ агент (no hyphen), агент ИИ (0, high-risk) | агент* 150 in 35 files, ИИ-агент* 33 in 22 | Нужен ли вам ИИ-агент: дерево решений. |
| 9 | context window | **контекстное окно** | окно контекста, контекстовое окно, context window (0 outside link text) | 44 in 32 files | Контекстное окно — это лимит, а не цель. |
| 10 | hallucination | **галлюцинация**, **галлюцинации ИИ**; verb **выдумывать** for the plain sense | hallucination (0 in prose), confabulation (0) | галлюцинац* 61 in 39 files, выдумыва* 29 | Галлюцинации звучат уверенно. |
| 11 | LLM | **LLM** (Latin, indeclinable); first mention **большая языковая модель (LLM)** | ЛЛМ, ЛЛМ-модель (0, high-risk); LLMs with -s (0) | LLM 38 in 14 files, языковая модель 18 in 12 | LLM предсказывает следующий токен. |
| 12 | model | **модель**, **ИИ-модель** | none | ИИ-модел* 20 | Для простых задач хватит модели поменьше. |
| 13 | AI | **ИИ** ("ИИ-инструменты", "ИИ-агент", hyphen before the noun); AI only inside names (Google AI Studio, NIST AI Risk Management Framework) | искусственный интеллект spelled out (4 in 4 files, fine once as a gloss), AI-инструменты / AI-агент (0, high-risk), ИИ инструменты without hyphen (0) | ИИ 762 in 95 files, ИИ-инструмент* 81 in 52 | Безопасное использование ИИ. |
| 14 | RAG | **RAG**; first mention **RAG (генерация, дополненная поиском)** | РАГ, раг (0, high-risk) | RAG 53 in 13 files, full gloss 4 | RAG сначала ищет фрагменты, потом отвечает. |
| 15 | embedding | **эмбеддинг**, pl. **эмбеддинги** | эмбединг (0), векторное вложение (0), embedding Latin (0 in prose) | эмбеддинг* 40 in 6 files | Каждый фрагмент превращается в эмбеддинг. |
| 16 | vector DB | **векторная база данных**, **векторное хранилище** | none | 7 in 3 files | Для прототипа векторная база не нужна. |
| 17 | chunk | **фрагмент**; **чанк** only in the two RAG articles where it is the technical term | чанк* 28 in 2 files (tolerated there, not elsewhere) | фрагмент* 67 in 27 files | Измерьте, находится ли нужный фрагмент. |
| 18 | fine-tuning | **дообучение** | файнтюнинг, тонкая настройка, fine-tuning (Latin only as a gloss, 2) | дообучен* 9 in 4 files | Сначала проверьте промпт, потом думайте о дообучении. |
| 19 | API key | **API-ключ** (hyphen), pl. **API-ключи**, **API-ключей** | ключ API / ключи API / ключей API (9 in 4 files), API key Latin (5 in link text only) | API-ключ* 28 in 11 files | Один API-ключ на задачу, никогда в репозитории. |
| 20 | workflow | **рабочий процесс** in prose; **workflow** (Latin) only for the n8n object in n8n articles | рабочий поток, воркфлоу (0); generic workflow outside n8n (see calques) | рабочий процесс 28 in 18 files, workflow 38 in 9 (27 of them in two n8n articles) | Фиксированный рабочий процесс с одним ИИ-шагом. |
| 21 | caching | **кеш**, **кеширование** (spelled with е); **prompt caching** (Latin) for the vendor feature | кэш, кэширование, кэша (36 in 7 files), кеширование промптов (10 in 8 files, tolerated as a generic phrase) | кеш* 50 in 8 files, кэш* 33 in 6 (UI string «кеширование» agrees), prompt caching 8 in 3 | Повторяющийся ввод с prompt caching стоит дешевле. |
| 22 | MCP | **MCP**, **MCP-сервер**, **MCP-серверы** | МЦП, МСР (0, high-risk) | MCP 67 in 19 files | MCP-сервер не подключается: что проверить. |
| 23 | function calling / tool use | **function calling** (Latin, no translation); **вызов инструментов** | вызов функций (0) | function calling 3 in 3 files, вызов инструментов 12 in 8 | Function calling позволяет модели запросить инструмент. |
| 24 | structured output | **структурированный вывод** | none | 5 in 4 files | Структурированный вывод держит JSON в рамках схемы. |
| 25 | rate limit | **лимит частоты запросов**, **лимиты** (consumer plans, quotas); **квота** for billing | rate limit, рейт-лимит, ограничение частоты (3 in 3 files), лимит скорости (0) | лимит* 142 in 49 files, квот* 17 | Соблюдайте Retry-After после лимита частоты. |
| 26 | retry with backoff | **повтор с паузой**, **экспоненциальная задержка** | retry, backoff, ретрай, бэкофф (1 Latin retry in link text) | повтор с паузой 3 | Добавьте повтор с паузой. |
| 27 | request | **запрос**, pl. **запросы** | none | 205 in 62 files | Повторите запрос с растущей паузой. |
| 28 | free plan | **бесплатный тариф**, pl. **бесплатные тарифы** | бесплатный уровень, бесплатный план, free tier (3 in 3 files); «бесплатная версия» is fine for a tool | бесплатн* тариф* 35 in 15 files | Узнайте реальную цену бесплатного тарифа. |
| 29 | paid plan | **платный тариф** | платная подписка is fine for a subscription | платн* тариф* 18 in 10 files | Платный тариф может ответить на первый вопрос. |
| 30 | checklist | **чек-лист** (hyphen), pl. **чек-листы**; resource titles use «Чек-лист» | чеклист, чек лист (0, high-risk) | 91 in 64 files, UI strings agree | Чек-лист помещается на одну страницу. |
| 31 | cheat sheet | **шпаргалка**; **памятка** only for a one-page reminder | cheat sheet (0) | шпаргалк* 16 in 14 files, памятка 3 | Шпаргалка по Claude Code. |
| 32 | privacy | **конфиденциальность**, **конфиденциальные данные**; **приватность** only in «настройки приватности» | none flagged (приватн* 47 in 26 files is real drift, see calques) | конфиденциальн* 100 in 48 files, UI/legal pages use it | Платный тариф не решает конфиденциальность. |
| 33 | webhook | **вебхук**, pl. **вебхуки** | webhook in Latin (2 in 2 files), веб-хук (0) | вебхук* 10 in 5 files | Вебхук запускает рабочий процесс в n8n. |
| 34 | trigger / node | **триггер**, **узел** | trigger / node in Latin outside UI names (4 Latin = UI names like Gmail Trigger) | триггер* 18 in 5, узел 41 in 3 | Узел Webhook служит триггером. |
| 35 | crawler / bot | **краулер**, **бот**, **ИИ-бот** | поисковый паук (0) | бот* 61, краулер* 3 | Что делает каждый бот. |
| 36 | chatbot | **чат-бот** (hyphen), «ИИ-помощник» | чатбот, chatbot (0, high-risk) | чат-бот* 25 in 17 files | Простой FAQ-чат-бот. |
| 37 | assistant | **ассистент** for a product, **помощник** for a role | none | ассистент* 134, помощник* 32 | Попросите ассистента сократить текст. |
| 38 | script / log | **скрипт**; **журнал** or **логи** (both used, no preference) | none | скрипт* 109 in 46 files; журнал 37 in 20, логи 29 in 10 | Запишите ошибки в журнал. |
| 39 | email | **почта** (service), **письмо** (message), **электронная почта** once if needed | email, e-mail, имейл (0 in prose; Latin only in a few link texts and one source title) | письмо/письма 70, почта 20 | Автоматизация почты в n8n. |
| 40 | screenshot | **скриншот** (10 in 10 files); «снимок экрана» is also correct Russian (2) | скрин (colloquial), pantallazo n/a | скриншот* 10 | Не вставляйте ключи в скриншот. |
| 41 | click | **нажмите**, **выберите** | кликните, щёлкните, кликать (4 in 3 files; «кликабельный» is fine) | нажмите 27 in 10 files | Нажмите **Экспортировать клип**. |
| 42 | offline / local | **офлайн** (one ф), **локально**, **локальный** | оффлайн, offline (0, high-risk) | офлайн 13 in 9, локальн* 50 in 18 | Запуск ИИ-модели офлайн через Ollama. |
| 43 | backup | **резервная копия** | бэкап, бекап (0, high-risk) | 5 in 4 files | Сделайте резервную копию перед удалением. |
| 44 | open source | **открытый исходный код**, **с открытым кодом** | open source (1 in 1 file), опенсорс (0) | 6 in 5 files | Программа с открытым кодом. |
| 45 | self-hosting | **self-hosted** or **самостоятельное размещение**; **самохостинг** used in one article (4) | none flagged: both forms real, pick one per article | self-hosted 6 in 2 files | n8n self-hosted или в облаке. |
| 46 | video | **видео** (indeclinable), **ролик** for a short clip | видеоролик (0) | видео 181 in 31 files | Сожмите видео без потери качества. |
| 47 | subtitles | **субтитры** | титры (0) | 91 in 11 files | Как сделать субтитры SRT бесплатно. |
| 48 | spreadsheet | **таблица** | none | n/a | Используйте таблицу: одна строка на вопрос. |
| 49 | level (front matter) | **Начинающий**, **Средний** | Начальный (3 files), Beginner, Intermediate (0) | Начинающий 53 / Средний 17 | level: Начинающий |
| 50 | page names | **Политика конфиденциальности**, **Условия использования**, **Раскрытие партнёрских ссылок** (as in strings.ru.json) | other page titles in footers | 3 | См. Политику конфиденциальности. |

## 2. Calques and stiff phrasing found

The Russian is natural and clean on the whole: no «имеет место быть», «делает смысл», «в конце дня», «в то время как», «посредством», «фактически», «консистентный», «релевантный» (all 0 or 1). ё is used consistently (ещё 86, её 149, всё 184, идёт 29, объём 39, учёт 29, отчёт 44, партнёр 31, 0 misses such as «еще» or «партнер»). The problems are label drift, a few English patterns and typography.

| Found (count) | Where | Better |
|---|---|---|
| ALL-CAPS НЕ for emphasis in the "when this does not apply" label: **Когда это НЕ применимо.** 7, **Когда этот совет НЕ подходит.** 9, **Когда это НЕ подходит.** 3, **Когда этот совет НЕ применим.** 2 (26 caps НЕ in 24 files; 21 bold labels) plus two headings «Когда это НЕ применимо / НЕ подходит» | 21 articles | one label, lowercase: **Когда это не подходит.** (9 as written); «не» never in caps |
| "применимо" is an English calque of "applicable" in that label (**Когда это НЕ применимо.** 7, **НЕ применим** 2) next to **Когда это не про вас.** 5 | 12 places | **Когда это не подходит.** |
| Bold step labels drift between dot and colon: **Что происходит:** 24 / **Что происходит.** 8; **Почему:** 19 / **Почему.** 8; **Как исправить:** 21 / **Как исправить.** 8; **Как проверить:** 5 / **Как проверить.** 5 | about 12 articles | colon inside the bold: **Что происходит:**, **Почему:**, **Как исправить:**, **Как проверить:** |
| Synonym labels for one slot: **Исправление.** 14 / **Решение:** 7 for the fix; **Подтверждение.** 6, **Доказательство:** 6, **Свидетельство:** 6, **Чем подтверждается.** 6, **Подтвердите.** 3 for the check or evidence; **Как на самом деле.** 6 next to **Что верно:** 12 | 15-20 articles | fix: **Как исправить:**; check: **Как проверить:**; evidence in myth blocks: **Подтверждение:**; truth: **Что верно:** |
| English Q/A markers «**В:** … О:» (60 in 4 files, e.g. bezopasen-li-chatgpt, ii-dlya-malogo-biznesa) | 4 articles | a `###` question heading and a normal answer paragraph, as in the other 81 articles |
| Closing headings: **Главное** 51 vs «Главные выводы» 2, «Помните» 2, «Запомните» 2; deeper reading **Для тех, кто хочет глубже** 35 vs «Копнуть глубже» 4 | 14 articles | ## Главное, ## Для тех, кто хочет глубже |
| FAQ heading: «Частые вопросы» in 85 of 85 articles, but the UI string `faq` says «Вопросы и ответы» | strings.ru.json | align the UI string to «Частые вопросы» |
| Sources: `**Источники (проверено 2026-12-02)**` bold line 6 and `### Источники (проверено …)` 6, while the UI strings say «Источники и что почитать дальше» and «Проверено» | 12 articles | `## Источники`, then **`Проверено: ГГГГ-ММ-ДД.`** |
| Stiff copula «является / являются» (27 in 21 files): «блокировка не является защитой», «сортировка не является генерацией» | 21 articles | dash or «это»: «Блокировка — не защита» |
| «хорошая отправная точка» (9 in 9 files) and «выход ИИ-узла / выход классификатора» for output (2) | 9 + 1 | «с чего начать»; «ответ / результат ИИ-узла» |
| Possessive overload copied from English «your»: «ваши заголовки, ваши ограничения, ваши исключения», «ваш случай… вашего инструмента… ваш инструмент» (ваш* 624 in 96 files) | most articles | drop «ваш» where the owner is obvious: «свои заголовки», «если это ваш случай, проверьте, какие проверки подписи выполняет инструмент» |
| «workflow» as a normal noun outside n8n («Для простого workflow», «два workflow», 38 in 9 files) next to «рабочий процесс» 28 in 18 | 9 articles | рабочий процесс; keep Latin only for the n8n object name |
| Latin and Cyrillic split: кэш 33 vs кеш 50; кеширование промптов 10 vs prompt caching 8; приватность 47 vs конфиденциальность 100 | 6 to 26 files each | see terms 21 and 32 |
| Latin leftovers: prompt engineering 6, open source 1, webhook 2, self-hosted 6 beside самохостинг 4, retry 1 | 1 to 4 files each | terms 6, 44, 33, 45 |
| «Путаница:» as a glossary label (3 in 1 file) for English "Confusion" | glossariy-ii-terminy | «Частая ошибка:» |
| Front matter `value:` still English in 18 of 85 articles ("A routing table, a worked token-cost calculation…") | 18 articles | translate; lint reports it as an error |

## 3. Conventions

- **Register:** **вы** (lowercase) for the reader in all 85 articles, 10 resources, kontakty, o-proekte and sotrudnichestvo (вы/ваш 1 280 forms; **ты** 10 forms in 7 files, all inside quoted sample prompts written for the model: «Ты редактор», «Ты уверен?», or quotes of a user speaking, so keep that). **мы** for the site (496 forms). **Legal pages also use вы** (вы/ваш 197 in 12 pages, ты 0), formal and impersonal («следует», «необходимо» 25 in 20 files). Imperatives are the polite plural: **откройте, проверьте, запустите, нажмите** (339 in 80 files; 15 «открой»-type forms all inside quoted prompts). «Вы» is capitalised only at the start of a sentence (0 mid-sentence «Вам», «Ваш»); no capital for politeness.
- **Letter ё:** write **ё** wherever the word has it (всё, её, ещё, идёт, объём, учёт, отчёт, партнёр, чёткий, свёрнутый). 0 misses in 107 files; keep it.
- **Script and loanwords:** see the header and the term table. Cyrillic for settled loanwords that decline, Latin for acronyms, vendor names and API terms (Claude Code, n8n, Ollama, Python, JSON). Never transliterate product names (not «Клод», «Эн-восемь-эн», «Пайтон»: 0).
- **Quotation marks:** **«ёлочки»** for quoted words, UI labels and sample prompts (631 in 90 files); a nested quote uses „лапки“ («пиши „не указано“, если…»). Straight "…" appears 44 times in 10 files (sample prompts in agent-skills, Live Text article) and is a drift; keep it only in code and JSON. Curly “…” 0.
- **Dashes:** the **spaced em dash « — »** is standard Russian and used everywhere (619 in 89 files, 0 unspaced); it replaces «это», the copula and a pause. Do not remove them. Ranges use the **en dash without spaces**: **130–140, 15–25, дни 15–21** (23 in 13 files, plus «от 130 до 150» 15); a hyphen range «60-90» (7 in 5 files) is a drift. A hyphen stays inside compounds: ИИ-агент, чат-бот, API-ключ, MCP-сервер, промпт-инжиниринг, веб-сайт.
- **Non-breaking space:** the corpus has **0** nbsp (U+00A0), narrow nbsp or thin spaces; the plain space is the working rule here. Do not introduce nbsp or invisible characters in new text (the QA and the build do not need them).
- **Thousands separator:** a **space** between groups from four digits: **3 000, 15 000, 100 000, 4 070 токенов** (66 in 13 files). Not a comma («1,000»: 0 in running text) and not solid for five or more digits («57000», «96000 Гц»: 2 files, fix). Years, ports (11434), resolutions (1080), RFC and ГОСТ numbers stay solid.
- **Decimal separator:** **comma**: **0,75, 3,4, 1,29, 31,6 %** (82 in 18 files). Dots only in version numbers (Python 3.9, Sonnet 5.5, JSON-RPC 2.0) and literal code values; «23.976» in the subtitles article (1) should be «23,976».
- **Percent:** **26 %**, **31,6 %**, a plain space before the sign (3 uses). «26%» solid is a drift (17 in 6 files) and «3,4 процента» spelled (7 in 5 files) is acceptable in prose, not in tables.
- **Currency:** amount plus word: **2 доллара, 10 долларов, 1,29 доллара** (6 in 2 files); «$2», «$1,29» (10 in 1 file, stoimost-ii-agenta) is a drift. Plan prices follow the vendor («$20 в месяц» only inside a quoted vendor price).
- **Dates:** ISO **ГГГГ-ММ-ДД** (41 in 30 files), in prose too: «проверено 2026-12-05». A historic or legal date keeps the long form («25 ноября 2024 года», «26 января 2023 года»); a site verification date never does (5 «5 декабря 2026 года» in 4 files are drift).
- **Units:** space between number and unit: **60 с, 5 мин, 10 МБ, 2 ГБ, 96 000 Гц, -14 LUFS**; Cyrillic units (МБ, ГБ, Гц, мин) per the existing text (0 MB, GB). Sizes with ×: **1080 × 1920** (the Latin x appears 13 times in 2 files, fix to ×).
- **Abbreviations:** write «например» (125 in 68 files) and «то есть» (14); no «т. е.», «и т. д.», «и др.» (0).
- **Compounds:** one hyphenated word ИИ-инструмент, API-ключ, чат-бот, промпт-инжиниринг, веб-запрос; two words контекстное окно, системный промпт, рабочий процесс, prompt injection, prompt caching, function calling.
- **Labels:** the sources section is `## Источники` followed by **`Проверено: ГГГГ-ММ-ДД.`**. Bold step labels end with a **colon inside the bold**: **Что происходит:**, **Почему:**, **Как исправить:**, **Как проверить:**, **Что верно:**, **Ожидаемый результат:** (25), **Вариация:** (8), **Когда использовать:** (8). The one label that keeps a **dot** because it is a whole short sentence: **Когда это не подходит.**
- **"When this does not apply":** body label **Когда это не подходит.** (paragraph, bold) or, when it needs a section, the H2 **## Когда это не подходит**. Never «НЕ» in capitals, never «применимо» (calque), never «не про вас».
- **Section headings:** **Частые вопросы** (85), **Главное** (51), **Для тех, кто хочет глубже** (35), **Источники**; troubleshooting articles also use **Если не получилось** (3). H2 and H3 use sentence case: only the first word and proper names capitalised.
- **Navigation and UI strings:** «Гайды», «Бесплатные материалы», «О проекте», «Сотрудничество», «Источники и что почитать дальше», «Проверено», «Последнее обновление», «Обновлено», «Для начинающих» / «Средний уровень». The UI says **Эл. почта** for the form field and **почта** in prose. UI `faq` must read «Частые вопросы».
- **English inside Russian prose:** only the loanwords above, product and plan names, source titles in link text, quoted UI labels of English products («Improve the model for everyone», «Language & Region») and sample prompts. All front matter fields must be Russian.
- **Spacing between Latin and Cyrillic:** one ordinary space, no hyphen except in the compounds above; no space before Russian suffixes on Latin names (0 «n8n’а»); rephrase instead («в n8n», «у Ollama»).
- **Apostrophe and ellipsis:** straight apostrophe in code only; ellipsis is three dots «...» (8 in 4 files) or «…» (2); do not mix inside one file.

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run them on prose only: fenced code, inline code, URLs and link targets stripped (link text stays). Hits at the time of writing are in terms 1 to 50 and section 2; zero-hit high-risk rules (regression guards): рабочий поток, retry/backoff, оффлайн/бэкап, чатбот, input/output tokens, FAQ heading, ещё/её misspellings, Начальный/Beginner, AI-агент, промт, эмбединг, файнтюн, чеклист, окно контекста, ЛЛМ/РАГ/МЦП, capital Вы/Ваш mid-sentence, e-mail, нейронка.

```json
[
  {
    "discouraged": "\\b[Кк]эш\\w*",
    "preferred": "кеш, кеширование (через «е»)"
  },
  {
    "discouraged": "[Вв]недрени\\w+ (?:в )?промпт\\w*|\\b[Пп]ромпт-инъекц\\w+|\\b[Ии]нъекци\\w+ промпт\\w*",
    "preferred": "prompt injection (латиницей, не склоняется)"
  },
  {
    "discouraged": "\\b[Рр]абоч\\w+ поток\\w*|\\b[Вв]оркфло\\w+|\\b[Вв]ёрк?флоу\\w*",
    "preferred": "рабочий процесс (в n8n допустим workflow)"
  },
  {
    "discouraged": "\\b[Ww]ebhooks?\\b",
    "preferred": "вебхук / вебхуки"
  },
  {
    "discouraged": "\\bрейт-?лимит\\w*|\\brate[ -]limit\\w*|\\b[Оо]граничени\\w+ (?:частоты|скорости)|\\bлимит\\w* скорости",
    "preferred": "лимит частоты запросов"
  },
  {
    "discouraged": "\\bretry\\b|\\bback-?off\\b|\\b[Рр]етра\\w+|\\b[Бб]экофф\\w*",
    "preferred": "повтор с паузой / экспоненциальная задержка"
  },
  {
    "discouraged": "\\bбесплатн\\w+ (?:уровн\\w+|план(?!ировщ)\\w*)|\\bfree tier\\b",
    "preferred": "бесплатный тариф"
  },
  {
    "discouraged": "\\b[Кк]лю[чч]\\w* API\\b|\\bAPI [Кк]лю[чч]\\w*",
    "preferred": "API-ключ (латиница, дефис, затем «ключ»)"
  },
  {
    "discouraged": "\\b[Оо]ффлайн\\w*|\\b[Бб]экап\\w*|\\b[Бб]еккап\\w*|\\b[Бб]екап\\w*",
    "preferred": "офлайн; резервная копия"
  },
  {
    "discouraged": "\\bopen[ -]source\\b|\\b[Оо]пен-?сорс\\w*",
    "preferred": "открытый исходный код / с открытым кодом"
  },
  {
    "discouraged": "\\b[Чч]атбот\\w*|\\b[Сс]истемн\\w+ сообщени\\w+|\\b[Сс]истемн\\w+ подсказк\\w+",
    "preferred": "чат-бот; системный промпт"
  },
  {
    "discouraged": "\\b[Тт]окен\\w* (?:input|output)\\b|\\b[Тт]окенайзер\\w*|\\b[Тт]окенизер\\w*",
    "preferred": "входные токены / выходные токены; токенизатор"
  },
  {
    "discouraged": "\\*\\*Когда[^*\\n]*\\bНЕ\\b[^*\\n]*\\*\\*",
    "preferred": "**Когда это не подходит.** (строчное «не», без КАПСА)"
  },
  {
    "discouraged": "(?m:^#{2,3} Когда[^\\n]*(?:\\bНЕ\\b|применим)[^\\n]*$)",
    "preferred": "## Когда это не подходит"
  },
  {
    "discouraged": "\\*\\*(?:Что происходит|Почему|Как исправить|Как проверить|Что верно|Вероятные причины)\\.\\*\\*",
    "preferred": "**Что происходит:** (двоеточие внутри жирного)"
  },
  {
    "discouraged": "(?m:^#{2,3} (?:FAQ|Вопросы и ответы|Вопросы)\\s*$)",
    "preferred": "## Частые вопросы"
  },
  {
    "discouraged": "\\*\\*В: |(?m:^О: )",
    "preferred": "вопрос заголовком ###, ответ обычным абзацем"
  },
  {
    "discouraged": "\\b\\d{1,2} (?:января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря) 202[67] года\\b",
    "preferred": "ГГГГ-ММ-ДД (ISO), например 2026-12-05"
  },
  {
    "discouraged": "(?<![\\w.,-])(?!11434\\b)\\d{5,}(?![\\d.,-])",
    "preferred": "разряды через пробел: 57 000, 96 000"
  },
  {
    "discouraged": "\\b\\d{1,2}\\.\\d{3}(?![\\d.])(?= →| |\\))",
    "preferred": "десятичная запятая: 23,976"
  },
  {
    "discouraged": "\\b[Ее]ще\\b|\\b[Нн]есмотря\\b|\\b[Ее]е\\b|\\b[Чч]етк\\w+|\\b[Чч]ерн(?:ый|ая|ое|ые)\\b",
    "preferred": "ё: ещё, её, чётко (ё последовательно)"
  },
  {
    "discouraged": "\\b[Нн]ачальный\\b|\\bBeginner\\b|\\bIntermediate\\b",
    "preferred": "Начинающий / Средний"
  },
  {
    "discouraged": "\\bAI-(?:агент|инструмент|модел)\\w*|\\bИИ агент\\w*|\\bАИ\\b",
    "preferred": "ИИ (AI остаётся латиницей только в названиях); ИИ-агент через дефис"
  },
  {
    "discouraged": "\\b[Пп]ромт\\w*|\\b[Пп]ромпт[ыаи]?-?[Пп]ромпт\\w*",
    "preferred": "промпт"
  },
  {
    "discouraged": "\\b[Ээ]мбедин\\w*|\\b[Вв]екторн\\w+ вложени\\w+",
    "preferred": "эмбеддинг"
  },
  {
    "discouraged": "\\b[Фф]айн-?тюн\\w*|\\b[Тт]онк\\w+ настройк\\w+",
    "preferred": "дообучение (или fine-tuning как термин)"
  },
  {
    "discouraged": "\\b[Чч]ек лист\\w*|\\b[Чч]еклист\\w*|\\b[Чч]ек-лис\\b|\\b[Чч]екл-?лист\\w*",
    "preferred": "чек-лист"
  },
  {
    "discouraged": "\\b[Оо]кн\\w+ контекст\\w+|\\b[Кк]онтекстов\\w+ окн\\w+|\\b[Кк]онтекстн\\w+ окошк\\w+",
    "preferred": "контекстное окно"
  },
  {
    "discouraged": "\\b[Лл]лм\\b|\\bЛЛМ\\b|\\b[Рр]аг\\b|\\bРАГ\\b|\\bМЦП\\b|\\bМСР\\b",
    "preferred": "LLM, RAG, MCP (латиницей)"
  },
  {
    "discouraged": "(?<=[а-яё,] )(?:Вы|Ваш\\w*|Вам|Вас|Вами)\\b",
    "preferred": "вы, ваш (строчными, кроме начала предложения)"
  },
  {
    "discouraged": "\\b[Вв]ыход(?:а|у|ом|е)? (?:ИИ|модел\\w+|класс\\w+|узл\\w+)",
    "preferred": "ответ / результат (не «выход ИИ»)"
  },
  {
    "discouraged": "\\be-?mail\\w*|\\bимейл\\w*|\\b[Ии]мэйл\\w*",
    "preferred": "почта, письмо"
  },
  {
    "discouraged": "\\b[Пп]ромпт-инженер\\w*|\\b[Пп]ромпт инжиниринг\\w*|\\b[Ии]нженери\\w+ промпт\\w+|\\bprompt engineering\\b",
    "preferred": "промпт-инжиниринг"
  },
  {
    "discouraged": "\\b[Нн]ейронк\\w+|\\b[Нн]ейросетк\\w+",
    "preferred": "ИИ, модель (не «нейронка»)"
  }
]
```
