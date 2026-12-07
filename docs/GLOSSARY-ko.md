# Korean (ko) glossary and style rules (aistepguide.com)

Built 2026-12-07 from the real Korean text, not from a wish list.

**Corpus:** `site/content/ko/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). The language code is `ko`. Body prose is what `scripts/article_qa.py lang ko` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept; front matter is only checked for English sentences. Counts are raw regex matches ("hits, files") on body prose of articles and resources (pages are counted separately where stated); rerun before relying on an exact number. UI strings live in `site/strings.ko.json` (there is no `site/apps/i18n/ko.json`). The QA runner counts one warning per rule per article, not per hit.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names, source titles in link text and brand names (Claude, ChatGPT, Gemini, OpenAI, Anthropic, GitHub, YouTube) stay as the vendor writes them, in Latin script. The corpus is Hangul-first for loanwords: 토큰, 프롬프트, 에이전트, 컨텍스트 윈도우, 환각, 임베딩, 청크, 워크플로, 캐싱, 체크리스트, 치트시트 (the Latin forms are 0 in prose outside link titles and the A-Z glossary article). Only abbreviations stay Latin: AI, LLM, RAG, MCP, API, JSON, OCR, SRT, CSV, LUFS. A Korean particle attaches directly to a Latin word or number with no space: "AI를", "RAG는", "API로", "Claude의", "100토큰을".

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | AI | **AI** (Latin, particle attached: "AI를") | 에이아이, 인공 지능 (0); 인공지능 only as a one-time gloss "AI(인공지능)" (1) | AI in nearly every file | AI를 안전하게 쓰는 법. |
| 2 | agent | **에이전트**, **AI 에이전트** on first mention and in titles | 에이젼트, AI에이전트, 에이전트 AI, 인공지능 에이전트 (0); Agent in Latin (8 in 5 files, link titles and the A-Z entry only) | 에이전트 162 in 30 files, AI 에이전트 28 in 19 files | AI 에이전트는 목표를 향해 여러 단계를 스스로 골라요. |
| 3 | token | **토큰** (attached to a number: **100토큰**, **100만 토큰당**) | 토큰들, token (9 in 4 files, link titles only) | 토큰 239 in 41 files; "N토큰" attached 33 vs "N 토큰" 1 | 이 글은 약 650토큰이에요. |
| 4 | prompt | **프롬프트** | 프롬프트들, Prompt (12 in 8 files, link titles only) | 474 in 77 files | 좋은 프롬프트는 역할, 작업, 형식을 말해요. |
| 5 | system prompt | **시스템 프롬프트** | 시스템 지시 (3 in 3 files), 시스템 메시지, 시스템 명령, 시스템프롬프트 | 22 in 13 files | 고정 규칙은 시스템 프롬프트에 넣으세요. |
| 6 | context window | **컨텍스트 윈도우** | 컨텍스트 창 (1), 컨텍스트윈도우, 문맥 창, 맥락 창 (0); context window (4, link titles) | 50 in 31 files; 컨텍스트 alone 81 | 컨텍스트 윈도우는 한도이지 목표가 아니에요. |
| 7 | hallucination | **환각**; "지어내다" for the verb | 할루시네이션, 환영 현상 (0) | 환각 69 in 42 files, 지어내- 34 | 환각은 자신 있는 말투로 나와요. |
| 8 | LLM | **LLM**; first mention **대규모 언어 모델(LLM)** or **언어 모델** | 거대, 대형, 큰 언어 모델 (0) | LLM 44 in 17 files, 언어 모델 24, 대규모 언어 모델 8 | LLM은 다음 토큰을 예측해요. |
| 9 | RAG | **RAG**; first mention **검색 증강 생성(RAG)** | 리트리벌 (0) | RAG 53 in 14 files, 검색 증강 생성 11 in 8 | RAG는 답하기 전에 문서를 찾아와요. |
| 10 | fine-tuning | **파인튜닝** (one word) | 파인 튜닝, 파인-튜닝, 미세 조정 (0); Fine-tuning in Latin only in the A-Z entry "Fine-tuning(파인튜닝)" (1) | 14 in 4 files | 파인튜닝 전에 프롬프트부터 고쳐 보세요. |
| 11 | embedding | **임베딩** | 엠베딩, 임배딩, embedding (0) | 53 in 6 files | 문서 조각마다 임베딩이 하나씩 생겨요. |
| 12 | chunk | **청크** (also **조각** when the idea is generic) | chunk in Latin (0 in prose), 덩어리 (2) | 청크 46 in 3 files, 조각 22 in 13 | 청크 크기는 검색 결과로 확인하세요. |
| 13 | vector database | **벡터 데이터베이스** | 벡터 DB, 벡터DB, 벡터 저장소, 벡터 디비 (0) | 5 in 3 files | 프로토타입에는 벡터 데이터베이스가 필요 없어요. |
| 14 | workflow | **워크플로** (no final 우) | 워크플로우 (0), 워크 플로 (0); 작업 흐름 as a plain noun (6 in 5 files, tolerated as ordinary Korean for "flow of work") | 워크플로 75 in 31 files | n8n에서는 웹훅이 워크플로를 시작해요. |
| 15 | caching | **프롬프트 캐싱** (feature), **캐싱** (process), **캐시** (noun) | 프롬프트 캐시 (0), 캐쉬, 캐슁 (0) | 프롬프트 캐싱 17 in 11 files, 캐싱 55 in 12, 캐시 43 in 7 | 프롬프트 캐싱을 켜면 반복 입력이 싸져요. |
| 16 | prompt injection | **프롬프트 인젝션** (majority, 23 files) | 프롬프트 주입 (10 in 2 files) | 프롬프트 인젝션 28 in 23 files, 인젝션 29 | 외부 텍스트는 명령이 아니라 데이터로 다루세요. |
| 17 | prompt engineering | **프롬프트 엔지니어링** | 프롬프트 공학 (0) | 31 in 24 files | 프롬프트 엔지니어링의 기본기. |
| 18 | checklist | **체크리스트** (resource titles too) | 체크 리스트, 점검표, 체크 목록 (3 in 3 files) | 87 in 64 files | 체크리스트는 한 장에 들어가요. |
| 19 | cheat sheet | **치트시트** (one word) | 치트 시트 (3 in 3 files, in link text of resource titles), 컨닝 페이퍼, cheat sheet (0) | 16 in 13 files | Claude Code 치트시트. |
| 20 | API key | **API 키** (space between API and 키), "키" afterwards | API키, API 열쇠, API key, API Key (0) | 40 in 16 files | 키는 프로젝트마다 하나씩, 저장소에는 절대 넣지 마세요. |
| 21 | rate limit | **속도 제한** (API, HTTP 429); **사용 한도** (consumer plans); **한도** alone is fine | 레이트 리밋, rate limit, 요청 한도, 호출 한도, 요청 제한 (0) | 속도 제한 9 in 6 files, 사용 한도 9 in 5, 한도 141 | 429가 오면 속도 제한이니 백오프로 재시도하세요. |
| 22 | retry / backoff | **재시도**, **백오프**, **지수 백오프** | 리트라이 (0) | 재시도 46 in 13 files, 백오프 8 | 재시도 사이 간격을 지수 백오프로 늘리세요. |
| 23 | tool | **도구**; **도구 사용**, **도구 호출** | 툴 (0) | 도구 741 in 90 files | 도구를 호출할 때마다 기록이 다시 전송돼요. |
| 24 | function calling | **function calling** in the one article that names it; **함수 호출** in running text (1) | 펑션 콜링 (0) | function calling 4 in 1 file | 도구 사용(tool use)이라고도 하는 function calling. |
| 25 | free plan | **무료 요금제**, **유료 요금제**; "요금제" for any subscription plan; **등급** only for an API tier named by a vendor (Gemini 무료 등급 / 유료 등급, 9 in 4 files) | 무료 플랜, 유료 플랜, 무료 티어, 프리 티어, free tier (0) | 요금제 143 in 35 files, 무료 요금제 30 in 13 | 무료 요금제의 실제 한도를 확인하세요. |
| 26 | cost / price | **비용** (cost), **가격** (list price), **요금** (what is charged) | none | 비용 89, 가격 66, 요금 187 | 단계마다 비용이 늘어요. |
| 27 | phone | **휴대폰** | 스마트폰, 핸드폰, 휴대 전화, 셀폰 (0); 모바일 (6, only as an adjective) | 휴대폰 28 in 10 files | 휴대폰에서도 오프라인으로 돼요. |
| 28 | video | **영상** (also **동영상**, 5 in 3 files, tolerated) | 비디오 (0) | 영상 166 in 21 files | 화질 손실 없이 영상을 압축해요. |
| 29 | email | **이메일**; **메일** as a casual short form (50 in 9 files, "메일을 보내다") | e-mail, E-mail, email in Latin (0) | 이메일 42 in 25 files | 이메일을 AI로 쓰기. |
| 30 | app | **앱** (181 in 48 files); **애플리케이션** (19 in 12 files) tolerated in formal or developer contexts | 어플, 어플리케이션 (0) | 앱 181 | 앱 게시자를 확인하세요. |
| 31 | chatbot | **챗봇** | 챗 봇, 채팅봇 (0) | 38 in 19 files | 챗봇 FAQ를 만드는 법. |
| 32 | website | **웹사이트** | 웹 사이트, 홈페이지 (0) | 10 in 8 files | 공식 웹사이트에서 확인하세요. |
| 33 | webhook | **웹훅** (Latin "webhook" when quoting a node or endpoint name, 13 total) | 웹 훅 (0) | 웹훅 | 웹훅 서명을 먼저 검증하세요. |
| 34 | screenshot | **스크린샷** or **화면 캡처** (16 together) | 캡쳐, 스크린 샷 (0) | 스크린샷 | 스크린샷에 키가 찍히지 않게 하세요. |
| 35 | download / upload | **내려받다** (verb, 45 in 25 files), **다운로드** (noun and button, 13), **업로드** (70) | 다운받-, 다운 받-, 내려 받- (spaced), 다운 로드 (0) | 내려받 45, 다운로드 13 | 파일을 내려받으세요. |
| 36 | settings | **설정** | 세팅 (0) | 224 in 62 files | 계정 설정을 여세요. |
| 37 | file / folder | **파일** / **폴더**, **디렉터리** for the Unix term (standard spelling) | 디렉토리 (0) | 파일 545, 폴더 51, 디렉터리 4 | 원본 파일을 보관하세요. |
| 38 | privacy | **개인정보** | 프라이버시, 사생활 (0) | 100 in 44 files | 개인정보는 붙여 넣지 마세요. |
| 39 | user | **사용자** | 유저 (0), 이용자 (0 in articles) | 67 in 29 files | 사용자 동의가 먼저예요. |
| 40 | open source | **오픈 소스** (spaced, 8 of 9; 오픈소스 1) | none | 9 in 8 files | 오픈 소스 모델은 내 컴퓨터에서 돌려요. |
| 41 | self-hosting | **셀프 호스팅** | 자체 호스팅, 셀프호스팅 (0) | 11 in 1 file | 셀프 호스팅한 n8n. |
| 42 | node / trigger | **노드**, **트리거** | 방아쇠 (0) | 노드 18 in 2 files, 트리거 16 in 4 | 웹훅 노드가 트리거 역할을 해요. |
| 43 | level (front matter) | **초급**, **중급** | 입문 (8 files), 초보자 (2), 중급자 (2); Beginner / Intermediate (0) | 초급 46 / 중급 15 | level: 초급 |
| 44 | page names | **개인정보 처리방침**, **이용약관**, **제휴 및 수익 고지** (as in `strings.ko.json`) | variants such as 개인정보 정책 | | 개인정보 처리방침을 읽어 보세요. |
| 45 | benchmark | **벤치마크** | 벤치 마크 (0) | 13 in 11 files | 벤치마크 점수는 내 업무를 말해 주지 않아요. |
| 46 | Python / script | **Python** (language name next to code) and 파이썬 both occur (40 vs 37 in 22 and 16 files): both tolerated, not flagged; **스크립트** for a script | none flagged | 스크립트 150 in 53 files | Python 스크립트를 실행하세요. |

## 2. Calques and stiff phrasing found

The Korean is natural overall: no "에 의해", "에 있어서", "로 하여금", "할 필요가 있", "하는 것이 중요" (all 0), "되어지" / "보여지" (0), only 4 "이 필요합니다". The real problems are register drift between articles, label drift copied from the English source, and typography.

| Found (count) | Where | Better |
|---|---|---|
| Register split: 해요체 6,834 sentence endings in 85 articles vs 합니다체 496 in 21 articles; 10 of those mix them near 1:1 (ai-anjeonhage-sayonghagi 29 vs 53, ai-hwangak-hyeonsang 24 vs 41, gemini-chobo-gaideu 43 vs 48, llm-json-chullyeok 33 vs 50, mcp-ran 14 vs 45, muryo-ai-dogu-workflow 21 vs 42, claude-code-sayongbeop 39 vs 39, chatgpt-claude-gemini-bigyo 33 vs 34, youtube-keurieiteo-ai 33 vs 38, ai-pdf-yoyak 40 vs 35) | about 21 articles | 해요체 throughout an article (see Conventions); not a QA rule because the existing text has about 500 hits, fix when an article is next edited |
| Plain 한다체 inside bullet or numbered lists (7: script-muryo-yeyak-silhaeng "실행된다.", "기다리지 않는다."; webhook-seomyeong-geomjeung "거절한다.") | 2 articles | 해요체: "실행돼요.", "기다리지 않아요.", "거절해요." |
| Label wording copied from the English "When this does NOT apply": 이 조언이 맞지 않는 경우 (16 bold + 3 H2) vs 이 조언이 적용되지 않는 경우 (8 + 1 H2 + 2 "적용되지 않는 경우" H3) vs 이 조언이 해당하지 않는 경우 (5 + 1) vs 이 방법이 맞지 않는 경우 (2) vs "통하지 않는 경우" (H2) | 38+ places | one wording, 이 조언이 맞지 않는 경우 |
| Step labels end with a dot in some articles and a colon in others, mirroring the English drift: **해결.** 22 / **해결:** 21; **무슨 일이.** 8 / **무슨 일이 생기나:** 14; **근거.** 6 / **근거:** 12; **확인 방법.** 5 / **확인 방법:** 5; **확인.** 9; **실제로는.** 6 / **사실은:** 6 | about 12 articles | Colon inside the bold: **해결:**, **무슨 일이 생기나:**, **근거:**, **확인 방법:**, **사실은:** |
| Closing headings: **핵심 정리** 44 vs **핵심 요약** 9 vs **기억하세요** 4 (resources); **자주 묻는 질문 (FAQ)** 73 vs **FAQ** 6 vs **자주 묻는 질문** 6 (the last is tolerated, only the bare FAQ is flagged); **더 깊이 알아보기** 38 | 20+ articles | ## 핵심 정리, ## 자주 묻는 질문 (FAQ), ## 더 깊이 알아보기 |
| Sources block: bold line **출처 (2026-12-02 확인)** 8 vs heading ### 출처 (2026-12-02 확인) 4 | 12 articles | both accepted by QA; prefer the ### heading in new articles |
| Currency written three ways: "$2", "$0.50" (10, one article), "2달러" and "3.00달러" (6, chatgpt-claude-gemini-bigyo), "USD" as a column unit (2) | 3 articles | $2, $3.00 (symbol, no space) |
| Percent: "3.4퍼센트", "99퍼센트" (6 in 4 files) next to "9%" (22) | 4 files | 3.4%, 99% |
| Dates: "2026년 12월 5일 확인/기준/에 읽은" (4) next to ISO (41) | 3 files | 2026-12-05 for a check or access date; the Korean long form stays for history and law ("2024년 7월 26일 시행") |
| Digits: bare "57000", "51000", "96000 Hz" (4 in 2 files) next to comma-grouped (63) | 2 articles | 57,000, 51,000, 96,000 Hz |
| 시스템 지시 for "system prompt" (3 in 3 files) and 작업 흐름 for "workflow" (6) | 5 files | 시스템 프롬프트; 워크플로 |
| 프롬프트 주입 (10 in 2 files) vs 프롬프트 인젝션 (28 in 23 files) | 2 vs 23 | 프롬프트 인젝션 |
| 점검표 / 치트 시트 (3 + 3) in link text of resource titles | 5 files | 체크리스트, 치트시트 |
| 에 대해 (39 in 26 files) and 를 통해 (8) are common but not wrong | | no rule |
| Front matter `value:` left in English (18 of 85, "A minimal capped agent loop...") | 18 articles | translate; the QA runner reports these as errors |
| UI badge `level_b` is "입문" while 46 articles say `level: 초급` | strings vs front matter | align one to the other (not a prose rule) |

## 3. Conventions

- **Register:** **해요체** (polite, soft) for the reader in articles and resources: "해요", "이에요/예요", "하세요", "~죠", "~네요" (6,834 sentence-final forms in articles, 87 in resources) against 합니다체 496. Imperatives are **~하세요** (1,219 forms). Do not mix 해요체 and 합니다체 inside one article, and never use plain 한다체, 해라체 or 반말. **Legal and policy pages keep 합니다체** (accessibility, affiliate-disclosure, ai-content-disclosure, cookie-policy, copyright-and-takedown, disclaimer, imprint, privacy-policy, terms-of-use: 합니다 forms 21-144 per page, 해요 0); about, contact and partnerships mix both (합니다 6-25 vs 해요 2-7) and should lean 합니다체 like the other site pages. **UI strings in `strings.ko.json` use 합니다체 and polite requests** ("~해 보세요", "~합니다", "~해 주세요"); do not switch the UI to 해요체. Address the reader without a pronoun; "여러분" appears only where needed. The site speaks as "우리", rarely "저희".
- **Loanwords:** Hangul for everything in the term table, Latin for abbreviations and brand names. A Latin gloss goes in parentheses on first mention when helpful: "컨텍스트 윈도우(context window)", "대규모 언어 모델(LLM)"; the reverse form "Agent(에이전트)" is only for the A-Z glossary article entries. Link text that is a vendor page title stays in English.
- **Spacing (띄어쓰기):** particles attach to Latin words and numbers without a space ("AI를", "API로", "RAG는", "3개를"); a Latin word before a Hangul noun takes a space ("AI 도구" 137, "AI도구" 0; "API 키", "Claude Code 치트시트"); counters attach to numerals ("5분", "3개", "2단계", "100토큰": 314 attached, 0 spaced); a unit symbol takes a space ("10 MB", "100 MB", "44.1 kHz", "-14 LUFS": 32 spaced, 0 attached) but "%" does not ("3.4%", 22, never "3.4 %"). Auxiliary verbs stay spaced: "해 보세요" (76; "해보" 0), "해 주세요" (13; "해주" 0), "수 있어요" (1,104; "수있" 0), "알려 드려요" / "보여 드려요" (11 spaced). "-는지" attaches ("하는지" 83; "하는 지" 0). UI strings sometimes attach "드립니다" ("알려드립니다", "답변드립니다") next to the spaced "보여 드립니다"; use the spaced form.
- **Quotation marks:** straight double quotes **"…"** for quoted words, UI labels and sample phrases (532 in 84 files, curly 0); straight single quotes **'…'** for a nested or scare quote (5). Never curly quotes, 「」, 『』, 《》 or 〈〉. Parentheses for glosses, no space before the bracket when attached to a Hangul term ("컨텍스트 윈도우(context window)") but a space in the fixed H2 "자주 묻는 질문 (FAQ)" and in "출처 (2026-12-05 확인)".
- **Dashes and ellipsis:** no em or en dashes (0 found); use comma, colon or a new sentence. Ranges use "~" with no spaces ("4~6", 52 uses) or "A부터 B까지". Ellipsis is rare; use "..." only in sample text.
- **Numerals:** Arabic digits with a comma every three digits from four digits up (**1,000**, **100,000토큰**, 63 uses); a decimal point (**0.75**, **3.4%**, 120 uses); never European "1.000,5" (only inside the one article that explains separators); no bare run of five or more digits. Large round numbers use Korean units where natural: "100만 토큰", "700억 파라미터", "10만" (19 + 3 uses): digit first, then 만 / 억, then a space.
- **Percent:** **24.4%** attached, never "24.4 %" and never "퍼센트" after digits.
- **Money:** **$2**, **$3.00**, **$0.50** (symbol directly before the digits, as in the price tables); write the currency name only when no figure follows ("달러 환율").
- **Dates:** ISO **YYYY-MM-DD** for check and publication dates (41 uses), also in prose: "2026-12-05 확인". Keep the Korean long form "2024년 7월 26일" for history and legal dates.
- **Units and symbols:** space between a number and a unit symbol (10 MB, 44.1 kHz); Hangul counters stay attached (60초, 5분, 3개).
- **Compounds:** one word 파인튜닝, 워크플로, 치트시트, 체크리스트, 챗봇, 웹사이트, 웹훅, 임베딩; two words 프롬프트 엔지니어링, 프롬프트 캐싱, 컨텍스트 윈도우, 시스템 프롬프트, 프롬프트 인젝션, 벡터 데이터베이스, 무료 요금제, 오픈 소스, 셀프 호스팅 (all counted spaced in the corpus).
- **Labels:** bold step labels end with a **colon inside the bold**: **해결:**, **무슨 일이 생기나:**, **근거:**, **확인 방법:**, **이유:**, **사실은:**, **기대 결과:**, **언제 쓰나:**, **변형:**. The exception label is **이 조언이 맞지 않는 경우:** as a bold lead-in; as a heading it is **`## 이 조언이 맞지 않는 경우`** (H2, preferred wording; H3 only inside a longer section). The English source also uses a dot after the bold; Korean standardises the colon and the single wording "이 조언이 맞지 않는 경우" (never 적용되지 않는 / 해당하지 않는).
- **Section headings:** **## 자주 묻는 질문 (FAQ)** (73), **## 핵심 정리** (44), **## 더 깊이 알아보기** (38, may continue ": 주제"), sources as **출처 (YYYY-MM-DD 확인)** in bold or `###`. FAQ questions are H3s ending in "나요?" or "요?".
- **English inside Korean prose:** only abbreviations, brand and plan names, source titles in link text, quoted UI labels and sample prompts. Every front matter field must be Korean (level, value, tags, flow, glance).
- **Endings to avoid in articles:** 한다체 and 반말 in lists, formal "~하십시오" and "~하시기 바랍니다" (both 0 found today).

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run them on prose only: fenced code, inline code, URLs and link targets stripped. Any hit in an article gives one warning for that rule. High-risk rules with 0 hits today, kept as guards: 할루시네이션, 에이아이, 거대 언어 모델, 에이젼트, 파인 튜닝, 엠베딩, 벡터 DB, 레이트 리밋, 무료 플랜, API키, e-mail, 캡쳐, 스마트폰, 어플, 챗 봇, 다운받, curly quotes and dashes, 하십시오.

```json
[
  {"discouraged": "프롬프트 주입", "preferred": "프롬프트 인젝션"},
  {"discouraged": "프롬프트 캐시(?!싱)|프롬프트캐싱|프롬프트 캐슁|캐쉬|캐슁", "preferred": "프롬프트 캐싱 (기능), 캐시 (명사)"},
  {"discouraged": "시스템 지시|시스템 메시지|시스템 명령|시스템프롬프트|시스템 프롬프터", "preferred": "시스템 프롬프트"},
  {"discouraged": "컨텍스트 창|컨텍스트창|컨텍스트윈도우|콘텍스트|문맥 창|문맥 윈도우|맥락 창|맥락 윈도우", "preferred": "컨텍스트 윈도우"},
  {"discouraged": "할루시네이션|환영 현상|환상 현상|거짓말 현상", "preferred": "환각"},
  {"discouraged": "에이아이|인공 지능", "preferred": "AI (처음 한 번만 AI(인공지능)로 풀어 써도 됨)"},
  {"discouraged": "거대 언어 모델|큰 언어 모델|대형 언어 모델|대용량 언어 모델|대규모언어모델", "preferred": "대규모 언어 모델(LLM)"},
  {"discouraged": "에이젼트|에이전트 AI|에이전트AI|AI에이전트|인공지능 에이전트|AI 에이젼트", "preferred": "AI 에이전트"},
  {"discouraged": "워크플로우|워크 플로|워크플러", "preferred": "워크플로"},
  {"discouraged": "파인 튜닝|파인-튜닝|파인튜닝하|미세 ?조정|(?<!\\*\\*)Fine[- ]tuning|fine[- ]tuning", "preferred": "파인튜닝"},
  {"discouraged": "엠베딩|임배딩|임베딩 모델링|(?<=[가-힣] )[Ee]mbeddings?", "preferred": "임베딩"},
  {"discouraged": "(?<=[가-힣] )chunks?\\b|덩어리 나누기|청킹 방식", "preferred": "청크"},
  {"discouraged": "벡터 ?DB|벡터 디비|벡터 저장소|벡터 데이터 베이스", "preferred": "벡터 데이터베이스"},
  {"discouraged": "체크 리스트|점검표|체크 ?목록", "preferred": "체크리스트"},
  {"discouraged": "치트 시트|컨닝 ?페이퍼|(?<=[가-힣] )[Cc]heat ?sheets?", "preferred": "치트시트"},
  {"discouraged": "레이트 ?리밋|(?<=[가-힣] )[Rr]ate limit(?:s|ing)?|요청 한도|호출 한도|요청 제한|호출 제한", "preferred": "속도 제한 (API), 사용 한도 (소비자 요금제)"},
  {"discouraged": "무료 플랜|유료 플랜|무료 티어|프리 티어|무료 버전 요금", "preferred": "무료 요금제 / 유료 요금제"},
  {"discouraged": "API키|API 열쇠|에이피아이|API Keys?|api 키|API 키값|(?<=[가-힣] )[Aa][Pp][Ii] key", "preferred": "API 키"},
  {"discouraged": "\\b[Ee]-?mails?\\b|이 메일(?=[을를이가은는의로])", "preferred": "이메일 (메일은 구어체 줄임말로 허용)"},
  {"discouraged": "스크린 샷|캡쳐|화면 캡쳐|스크린캡처", "preferred": "스크린샷 (또는 화면 캡처)"},
  {"discouraged": "스마트폰|핸드폰|휴대 전화|모바일 폰|셀폰", "preferred": "휴대폰"},
  {"discouraged": "어플|어플리케이션|웹 사이트|웹 훅", "preferred": "앱, 웹사이트, 웹훅"},
  {"discouraged": "챗 봇|채팅봇|채팅 봇|챗봇들", "preferred": "챗봇"},
  {"discouraged": "다운받|다운 받|내려 받|다운 로드|업 로드", "preferred": "내려받다 (동사), 다운로드 (명사, 단추 이름), 업로드"},
  {"discouraged": "(?m:^(?:[-*]|\\d+\\.) [^\\n|]*[가-힣](?:한다|된다|않는다|있다|없다|읽는다)\\.\\s*$)", "preferred": "해요체: 한다. 대신 해요."},
  {"discouraged": "하십시오|하시기 바랍니다|바랍니다\\.|드리겠습니다", "preferred": "해요체: 하세요 / 해요 (법적 고지 페이지는 합니다체 유지)"},
  {"discouraged": "[“”‘’「」『』《》〈〉—–]", "preferred": "큰따옴표 \"…\", 작은따옴표 '…', 쉼표나 새 문장 (줄표 쓰지 않음)"},
  {"discouraged": "\\d ?퍼센트|\\d ?프로(?![가-힣])|\\d %", "preferred": "N% (띄어쓰기 없음, 3.4%)"},
  {"discouraged": "(?<![\\w.,/:-])\\d{5,}(?![\\d.,-])(?! 포트)", "preferred": "쉼표 천 단위 구분 (57,000, 96,000 Hz)"},
  {"discouraged": "\\d{1,3}\\.\\d{3}(?=\\s?(?:토큰|개|명|원|건|회|단어|글자|Hz|MB))", "preferred": "쉼표 천 단위 구분 (1,000토큰), 소수점은 마침표"},
  {"discouraged": "\\d{4}년 \\d{1,2}월 \\d{1,2}일(?= ?(?:확인|기준|에 읽|에 확인|에 접속|에 열|게시|수정|업데이트))|\\b\\d{4}[./]\\d{1,2}[./]\\d{1,2}\\b|\\b\\d{1,2}/\\d{1,2}/\\d{4}\\b", "preferred": "ISO 2026-12-05 (이 사이트의 확인 날짜); 역사적·법적 날짜는 2024년 7월 26일 형식"},
  {"discouraged": "\\d[\\d,.]*달러|\\bUSD\\b|미화 \\d|US\\$", "preferred": "$2, $1.29 ($ 바로 뒤에 숫자)"},
  {"discouraged": "\\*\\*(?:해결|근거|확인 방법|무슨 일이|실제로는|이유|확인)\\.\\*\\*", "preferred": "굵게 안에 쌍점: **해결:**, **근거:**, **확인 방법:**, **무슨 일이 생기나:**, **사실은:**, **이유:**"},
  {"discouraged": "\\*\\*이 (?:조언|방법)이 (?:적용되지|해당하지) 않는 경우[.:]?\\*\\*|\\*\\*(?:적용되지|해당하지) 않는 경우[.:]?\\*\\*|(?m:^#{2,3} (?:이 (?:조언|방법)이 )?(?:적용되지|해당하지) 않는 경우\\s*$)", "preferred": "이 조언이 맞지 않는 경우 (굵은 머리말 또는 ## 제목)"},
  {"discouraged": "(?m:^#{2,3} (?:핵심 요약|핵심 요점|요점 정리|기억하세요|꼭 기억하세요|한눈에 보기)\\s*$)", "preferred": "## 핵심 정리"},
  {"discouraged": "(?m:^#{2,3} (?:FAQ|자주하는 질문|자주 하는 질문|Q&A)\\s*$)", "preferred": "## 자주 묻는 질문 (FAQ)"},
  {"discouraged": "(?m:^#{2,3} (?:더 읽어 보기|더 읽어보기|더 알아보기|더 깊게 알아보기|심화 학습)\\s*$)", "preferred": "## 더 깊이 알아보기 (뒤에 \": 주제\" 가능)"},
  {"discouraged": "(?<=[가-힣] )(?:token|prompt|agent|context window|hallucination|system prompt|workflow|caching|checklist|privacy|crawler|webhook)s?\\b", "preferred": "한글 표기: 토큰, 프롬프트, 에이전트, 컨텍스트 윈도우, 환각, 시스템 프롬프트, 워크플로, 캐싱, 체크리스트, 개인정보, 크롤러, 웹훅"}
]
```
