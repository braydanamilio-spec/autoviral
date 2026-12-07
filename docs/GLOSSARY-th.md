# Thai glossary and style rules (aistepguide.com)

Built 2026-12-08 from the real Thai text, not from a wish list.

**Corpus:** `site/content/th/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). The language code is `th`. Body prose is what `scripts/article_qa.py lang th` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept (English source titles add some Latin hits). Front matter is only checked for English sentences: 18 of 85 articles still have an all-English `value:` line, and `level:` mixes ผู้เริ่มต้น 55 / ระดับกลาง 16 / ปานกลาง 1 / เริ่มต้น 1 (the UI says ระดับเริ่มต้น / ระดับกลาง). Counts are raw regex matches ("hits / files") computed with Python on that prose across all 107 files unless marked "articles"; rerun before relying on an exact number. UI strings live in `site/strings.th.json` (no `site/apps/i18n/th.json` exists).

**Thai has no spaces between words, no plural and no case.** So word counts, plural slips and gender rules mean nothing here. The decisions below come from counting each competing *form* (Thai transliteration vs Latin loanword vs Thai calque). Note that Python `\b` does not fire between two Thai letters (both are `\w`), so Thai-script rules never use `\b`.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names, model names and source titles stay as the vendor writes them. The Thai is already clean on spelling: every loanword follows the Royal Institute (ราชบัณฑิตยสภา) transliteration (แชต, อัปโหลด, โปรเจกต์, ลิงก์, เว็บไซต์, เบราว์เซอร์, เวอร์ชัน: 0 wrong variants). The real problems are three-way splits on core AI terms (token, prompt, hallucination), label drift, and a few typography details.

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | token | **token** in Latin, lower case, no plural -s; **token ขาเข้า / token ขาออก** for pricing | โทเคน (89 / 18), โทเค็น (19 / 6, also `strings.th.json` demo_tokens and vm_ph), Tokens in prose (0 outside source titles) | token 138 / 21, plus 30 UI strings | สมมติการเรียกแรกมี input 3,000 token |
| 2 | prompt | **พรอมต์** | bare Latin prompt (85 / 22; 67 in 13 articles after excluding the fixed compounds), พร้อมต์ / พรอมท์ (0) | 285 / 53, all UI strings | เขียนพรอมต์ให้ดีขึ้น |
| 3 | prompt compounds | **prompt caching**, **prompt injection**, **prompt engineering**, **system prompt** stay Latin as fixed terms | การแคชพรอมต์ / แคชพรอมต์ (2 / 2), การฉีดพรอมต์, วิศวกรรมพรอมต์ (0) | 18 / 10, 40 / 26, 24 / 22, 19 / 11 | Prompt caching ลดราคาของส่วนต้นที่ซ้ำได้ |
| 4 | system prompt | **system prompt**; คำสั่งระบบ (8 / 6) tolerated as the Thai gloss "ช่องคำสั่งระบบ (system prompt)" | พรอมต์ระบบ (0) | 19 / 11 | ใส่กฎถาวรไว้ใน system prompt |
| 5 | agent | **เอเจนต์**; **AI เอเจนต์** on first mention and in titles (AI first) | เอเจนต์ AI (6 / 6, all in link text), AI agent in prose (1, about page; 4 in UI strings), เอเจนท์ (0), ตัวแทน for agent (0; ตัวแทน is used for code placeholders) | เอเจนต์ 152 / 30, AI เอเจนต์ 22 / 13 | AI เอเจนต์ไล่ตามเป้าหมายหลายขั้น |
| 6 | context window | **context window** (Latin, lower case mid-sentence) | หน้าต่างบริบท (15 / 11) tolerated as a gloss or as the short form "หน้าต่าง"; คอนเท็กซ์ (0) | 43 / 31 | ดู[คู่มือ context window] |
| 7 | hallucination | **อาการหลอน**, **อาการหลอนของ AI** | ภาพหลอน (18 / 8, literally "visual hallucination"), bare Latin hallucination inside a Thai sentence (2: "เรียกว่า hallucination", "ตรวจ hallucination"); the link text "[AI hallucination]" is the article title and stays | อาการหลอน 13 / 13 | ดู[อาการหลอนของ AI] |
| 8 | LLM | **LLM**; first mention **โมเดลภาษาขนาดใหญ่ (LLM)** | none | LLM 44 / 18, gloss 7 / 4 | LLM ทำนาย token ถัดไป |
| 9 | AI | **AI**; ปัญญาประดิษฐ์ only as a gloss or in legal text | none flagged (4 / 4) | AI everywhere | ใช้ AI อย่างปลอดภัย |
| 10 | model | **โมเดล** | model in prose (14 / 9, all in names or source titles) | 620 / 79 | เลือกโมเดลตามงาน |
| 11 | RAG | **RAG** | none | 54 / 14 | RAG ดึงชิ้นข้อความก่อนตอบ |
| 12 | fine-tuning | **fine-tuning** (Latin, hyphen) | ไฟน์จูน, ปรับจูน, fine tuning (0) | 14 / 4 | ลองแก้พรอมต์ก่อนคิดถึง fine-tuning |
| 13 | embedding | **embedding**; **เวกเตอร์** for the vector itself | เอ็มเบดดิ้ง, การฝังตัว (0) | 45 / 6, เวกเตอร์ 22 / 3 | แต่ละชิ้นข้อความกลายเป็น embedding |
| 14 | chunk | **ชิ้นข้อความ**; "หั่นเป็นท่อน (chunk)" as a one-time gloss | chunk as a plain noun (7 / 2, only in the RAG checklist resource) | 11 / 5 | วัดว่าดึงชิ้นข้อความที่ถูกมาได้ไหม |
| 15 | vector database | **ฐานข้อมูลเวกเตอร์** | vector database (0) | 4 / 2 | ต้นแบบไม่จำเป็นต้องมีฐานข้อมูลเวกเตอร์ |
| 16 | workflow | **เวิร์กโฟลว์** | workflow in Thai prose (3 / 3), เวิร์คโฟลว์ (0) | 68 / 27 | ใน n8n webhook เริ่มเวิร์กโฟลว์ |
| 17 | cache | **แคช** (noun and verb), **การแคช** | แคชชิ่ง, แคช์ (0) | 80 / 12 | แคชนำข้อความที่ประมวลผลแล้วมาใช้ซ้ำ |
| 18 | MCP | **MCP**, **MCP server** | none | 65 / 18 | MCP เปิดเส้นทางโค้ดใหม่ |
| 19 | API / API key | **API**, **API key** | คีย์ API (1, contact page), เอพีไอ (0) | API 172 / 38, API key 41 / 16; **คีย์** alone afterwards (162 / 28) | เก็บ API key ไว้นอกโค้ด |
| 20 | tool / tool use | **เครื่องมือ**, **การเรียกเครื่องมือ**; **function calling** / **tool use** Latin as feature names | none | 768 / 99, 8 / 6 | ทุกการเรียกเครื่องมือส่งประวัติไปซ้ำ |
| 21 | request | **คำขอ** | request in prose (7 / 6, mostly HTTP terms), รีเควสต์ (0) | 140 / 48 | ส่งคำขอใหม่หลังรอ |
| 22 | rate limit | **rate limit** (as in the title of the 429 guide), **ขีดจำกัด** for generic limits | ขีดจำกัดอัตรา (3 / 3) tolerated as gloss | 6 / 5, ขีดจำกัด 103 / 44 | เมื่อโดน rate limit ให้รอตาม Retry-After |
| 23 | retry / backoff | **ลองใหม่**; **backoff** Latin | retry in prose (7 / 2, title and code terms), ลองซ้ำ (3 / 2) tolerated | 39 / 15, backoff 8 / 5 | ลองใหม่ด้วยการรอที่นานขึ้นเรื่อย ๆ |
| 24 | input / output | **อินพุต**, **ผลลัพธ์**; **ขาเข้า / ขาออก** with token prices | Latin input / output (23 / 7, 18 / 6; ok in "structured output" and formulas), เอาต์พุต (6 / 4) tolerated | อินพุต 41 / 18, ผลลัพธ์ 216 / 72, ขาเข้า 27 / 7 | อินพุตยาวใช้ token มากกว่า |
| 25 | checklist | **เช็กลิสต์** | เช็คลิสต์, รายการตรวจสอบ (0) | 93 / 68 | ใช้เช็กลิสต์ออกแบบเอเจนต์ |
| 26 | cheat sheet | **ชีตสรุป** (UI too) | ชีทสรุป, โพย (0) | 9 / 8 | ชีตสรุปเรื่อง token |
| 27 | free tier / paid plan | **แพ็กเกจฟรี**, **แบบเสียเงิน** / **แพ็กเกจเสียเงิน**; **โควตาฟรี** for a free quota | แผนฟรี (11 / 3), ระดับฟรี (7 / 4), รุ่นฟรี (2 / 2) tolerated when quoting a vendor plan; free tier, ฟรีเทียร์, แพ็คเกจ (0) | 37 / 16, แบบเสียเงิน 13 / 9 | เน้นแพ็กเกจฟรีเท่าที่ทำได้ |
| 28 | free / cost | **ฟรี**; **ค่าใช้จ่าย** (what you pay), **ต้นทุน** (cost of running), **ราคา** (vendor price) | none | 290 / 66; 36 / 19; 44 / 24; 121 / 41 | ต้นทุนโตตามทุกขั้น |
| 29 | privacy | **ความเป็นส่วนตัว**; **ข้อมูลส่วนบุคคล** (legal and PDPA), **ข้อมูลส่วนตัว** (plain) | privacy in prose (9 / 6, UI names only) | 104 / 48; 54 / 21; 22 / 19 | ตั้งค่าความเป็นส่วนตัวใน 10 นาที |
| 30 | crawler / bot | **บอต**, **บอต AI**; **robots.txt** as is | ครอว์เลอร์ (1), บอท (0) | 62 / 25 | บล็อกบอต AI ด้วย robots.txt |
| 31 | chat / chatbot | **แชต**, **แชตบอต** | แชท, แชทบอท (0) | 268 / 58, 32 / 18 | แชตบอตตอบข้อความ |
| 32 | app | **แอป**; **แอปพลิเคชัน** (formal) | แอพ, แอปพลิเคชั่น (0) | 197 / 47, 4 / 3 | ดูว่าใครเผยแพร่แอป |
| 33 | email | **อีเมล** | อีเมล์, e-mail (0) | 82 / 31 | ใช้ AI เขียนอีเมลที่ทำงาน |
| 34 | upload / download / update | **อัปโหลด**, **ดาวน์โหลด**, **อัปเดต** | อัพโหลด, อัพเดต, อัพเดท (0) | 113 / 34, 62 / 32, 28 / 18 | ไม่ต้องอัปโหลดสิ่งที่คุณพิมพ์ |
| 35 | project / template | **โปรเจกต์**; **แม่แบบ** (เทมเพลต tolerated) | โปรเจค, โปรเจ็กต์, เทมเพลท (0) | 105 / 31; แม่แบบ 53 / 16, เทมเพลต 10 / 5 | แม่แบบพรอมต์ใช้ซ้ำได้ |
| 36 | software words | **ซอฟต์แวร์**, **สคริปต์**, **เซิร์ฟเวอร์**, **เบราว์เซอร์**, **แพลตฟอร์ม**, **ไลบรารี**, **ฟังก์ชัน**, **เซสชัน**, **เวอร์ชัน**, **อินเทอร์เน็ต**, **ลิงก์**, **คลิก**, **โค้ด**, **ล็อก** | ซอฟท์แวร์, สคริปท์, เซิฟเวอร์, บราวเซอร์, แพลทฟอร์ม, ไลบรารี่, ฟังก์ชั่น, เซสชั่น, เวอร์ชั่น, อินเตอร์เน็ต, ลิงค์, คลิ๊ก, โค๊ด, ล็อค (all 0) | 22 / 16, 184 / 60, 129 / 25, 95 / 20, 58 / 26, 58 / 36, 48 / 15, 41 / 17, 77 / 35, 7 / 6, 120 / 47, 28 / 18, 212 / 51, 128 / 45 | รันสคริปต์ในเบราว์เซอร์ |
| 37 | screenshot | **ภาพหน้าจอ** | สกรีนช็อต, แคปหน้าจอ (0) | 19 / 14 | อย่าวางคีย์ในภาพหน้าจอ |
| 38 | test / bug / review (coding) | **ทดสอบ** (general), **เทสต์** for unit tests in coding guides, **บั๊ก**, **รีวิว** | none | 255 / 78, 55 / 8, 15 / 8, 15 / 8 | แก้บั๊ก รันเทสต์ วนจนผ่าน |
| 39 | open source / offline | **โอเพนซอร์ส**, **ออฟไลน์** | โอเพ่นซอร์ส (0) | 8 / 8, 16 / 10 | รันโมเดลแบบออฟไลน์ด้วย Ollama |
| 40 | beginner (prose) / level | **มือใหม่** in prose and titles; front matter `level:` **ผู้เริ่มต้น** / **ระดับกลาง** | level: ปานกลาง (1), เริ่มต้น (1) | มือใหม่ 44 / 30 | Claude Code มือใหม่ |
| 41 | question words | **เมื่อไร**, **เท่าไร**, **อย่างไร** (written standard) | เมื่อไหร่ (4 / 4), เท่าไหร่, ยังไง (0 in prose; ยังไง 1 in a title is tolerated) | 44 / 33, 24 / 19, 177 / 83 | ควรจ่ายเมื่อไร |
| 42 | page names | **นโยบายความเป็นส่วนตัว**, **ข้อกำหนดการใช้งาน**, **การเปิดเผยข้อมูลแอฟฟิลิเอต** (as in UI strings) | other wordings | | อ่านนโยบายความเป็นส่วนตัว |

## 2. Calques and stiff phrasing found

The Thai reads as natural written Thai: no ครับ/ค่ะ in narration, no ท่าน, almost no อย่างไรก็ตาม (1), นอกจากนี้ (2), ในแง่ของ (0), ทำให้แน่ใจว่า (0). The problems are label drift copied from English section templates, English-shaped passives and pronouns, and a few typography splits.

| Found (count) | Where | Better |
|---|---|---|
| "When this does not apply" label in 13 wordings, 36 bold lines: **เมื่อคำแนะนำนี้ไม่เหมาะ** 9 + with colon 4, **เมื่อไรคำแนะนำนี้ใช้ไม่ได้** 5, **เมื่อไหร่คำแนะนำนี้ใช้ไม่ได้** 4, **เมื่อเรื่องนี้ไม่เกี่ยวกับคุณ** 4, **เมื่อไรที่คำแนะนำนี้ใช้ไม่ได้** 2, **เมื่อไรที่ไม่ควรใช้วิธีนี้** 2, **เมื่อไรที่วิธีนี้ใช้ไม่ได้** 2, plus 5 one-offs; also ### กรณีที่ใช้ไม่ได้ 2 | 36 articles | **เมื่อคำแนะนำนี้ไม่เหมาะ:** (bold, colon inside). Documented, not linted (it would add 32 warnings) |
| Step labels with and without colon, and synonyms: **วิธีแก้:** 24 / **วิธีแก้** 9 / **แก้** 17; **เกิดอะไรขึ้น:** 14 / **สิ่งที่เกิด:** 10 / **เกิดอะไร** 8; **ผลที่ควรได้:** 12 / **ผลที่คาดหวัง:** 7 / **ผลที่ควรเห็น** 6; **หลักฐาน:** 12 / **หลักฐาน** 6; **ความจริง:** 12 / **ความจริง** 5; **ทำไม:** 7 / **ทำไม** 8 / **ทำไมจึงเกิด:** 7; **ยืนยัน** 9 / **วิธียืนยัน** 5 / **วิธีตรวจ** 5. Colon inside bold 110 hits in 8 articles vs bare bold label 78 in 7 | about 15 articles | Colon inside the bold: **วิธีแก้:**, **เกิดอะไรขึ้น:**, **ผลที่ควรได้:**, **หลักฐาน:**, **ความจริง:**, **ทำไม:**, **วิธียืนยัน:**, **สาเหตุ:** |
| Closing heading in five names: **สรุปประเด็นสำคัญ** 32, **ประเด็นสำคัญ** 16, **จำไว้** 4 (resources), **สรุปสำคัญ** 3, **สรุปสาระสำคัญ** 2 | 57 files | ## สรุปประเด็นสำคัญ (resources may keep ## จำไว้) |
| Deep-dive heading: **เจาะลึก** 35 bare + 42 with subtitle, **เจาะลึกสำหรับสายเทคนิค** 4 | 81 articles | ## เจาะลึก or ## เจาะลึก: หัวข้อ |
| FAQ heading is consistent (**คำถามที่พบบ่อย** 85 / 85), but question headings end in **?** in 4 articles (16 headings) while 285 headings in 81 articles end with ไหม / อย่างไร / อะไร and no mark | api-khue-arai, markdown-phuenthan-samrap-prompt, python-venv-rot-script-ai, tham-flashcard-duay-ai | ### ใช้ API ต้องเขียนโค้ดเป็นไหม |
| Sources: **\*\*แหล่งอ้างอิง (ตรวจเมื่อ 2026-12-02)\*\*** bold line 10, as ### heading 2; "ตรวจเมื่อ" 21 / 17 vs "ตรวจสอบเมื่อ" 3 / 2; UI strings use แหล่งอ้างอิงและแหล่งอ่านเพิ่มเติม and ตรวจสอบล่าสุด (template labels, keep) | 14 articles | keep the bold line; inline "(ตรวจเมื่อ 2026-12-02)" |
| Verification dates in long Thai form: "ตรวจเมื่อ 5 ธันวาคม 2026", "ณ วันที่ 2 ธันวาคม 2026", "อ่านเมื่อวันที่ 5 ธันวาคม 2026" (6 / 5) next to ISO (39 / 28) | ai-agent-running-cost, ai-email-writer, best-free-ai-tools, block-ai-crawlers-robots-txt, chai-ai-khian-riang-khwam-tam-kot-rongrian | 2026-12-05; historic and legal dates keep the long form ("เมื่อวันที่ 26 มกราคม 2023", "มีผลบังคับ 9 เมษายน 2026") |
| "ทำการ + verb", a nominal calque of "perform a test": ทำการทดสอบ, ทำการตรวจ, ทำการทดลอง, ทำการแทน (13 / 10, excluding ทำการบ้าน) | ai-sarup-ekkasan-pdf, context-window-khue-arai, prap-radap-siang-video-lufs-fri and 7 more | drop ทำการ: ทดสอบ, ตรวจ, ทดลอง |
| "ได้รับการ + verb" passive copied from English "has been verified": ได้รับการยืนยัน, ได้รับการทบทวน, ได้รับการประเมิน, ได้รับการยอมรับ (18 / 11) | ai-plom-siang-lork-kroopkrua, thot-siang-pen-khokhwam-fri, youtube-sub-mai-khuen and 8 more | active voice or adjective: ยังไม่มีใครยืนยัน, ผ่านการตรวจแล้ว |
| Neutral-passive **ถูก + verb** for things that are not harmful (ถูกโหลด, ถูกอ่าน, ถูกเรียกใช้, จะถูกทำตาม; จะถูก 48 / 32) | agent-skills-khue-arai and most technical guides | keep ถูก for adverse events (ถูกขโมย, ถูกบล็อก); otherwise use an active verb: "skill โหลดขึ้นมาไหม", "Claude อ่านไฟล์" |
| **มัน** as a literal "it" for a model, tool or file at sentence start (151 / 62) | most articles | name the subject (โมเดล, เครื่องมือ) or drop it; มัน is fine in casual asides |
| Over-use of **คุณ / ของคุณ** as literal "you / your" (คุณ 2,006 / 100; ของคุณ 742 / 94; ของคุณเอง 136 / 68) | everywhere | drop the pronoun where context is clear: "วางข้อความลงในช่อง" not "วางข้อความของคุณลงในช่องของคุณ" |
| Bare Latin **prompt** inside Thai sentences (67 / 13 articles) next to พรอมต์ 285 | ai-sang-phap-fri, likkhasit-phleng-ai, lueak-ai-model-tam-ngan, tham-email-attanomat-duay-ai-n8n and 9 more | พรอมต์ |
| Three spellings of token: token 138, โทเคน 89, โทเค็น 19 (two forms can occur in one article, e.g. chatgpt-vs-claude-vs-gemini-guide) | 24 articles use a Thai form | token |
| Hallucination in three forms: อาการหลอน 13, ภาพหลอน 18, "AI hallucination" as link text about 10 | 25 articles | อาการหลอน |
| Mai yamok **ๆ** attached to the word (สั้นๆ, เร็วๆ, ซ้ำๆ: 94 / 24) vs spaced (เล็ก ๆ: 341 / 73, and the UI strings) | 24 articles, one title ("ง่ายๆ") | Royal Institute rule: a space before and after ๆ (สั้น ๆ). Documented, not linted (24 warnings) |
| Currency: "$2", "$1.29" (10, one article) vs "2 ดอลลาร์สหรัฐ" (6 / 2) | ai-agent-running-cost | 2 ดอลลาร์; first mention 2 ดอลลาร์สหรัฐ |
| Percent: "26%" (16 / 6) vs "60 เปอร์เซ็นต์" (8 / 5) | 11 articles | both acceptable: % in tables and figures, เปอร์เซ็นต์ in running prose |

## 3. Conventions

- **Register:** polite written standard Thai (ภาษาเขียนสุภาพ) without sentence-final particles. The reader is **คุณ** (2,006 in 100 files), the site is **เรา** (606 / 77). No **ครับ / ค่ะ** in narration (only quoted as email examples in ai-email-writer), no **ท่าน** as a pronoun (0), no slang beyond mild conversational words in FAQ answers (นะ, เลย). Instructions are plain imperatives or **ให้ + verb** ("เปิดการตั้งค่า", "ให้ตรวจทุกตัวเลข"); **โปรด** only in UI and error messages. Question words use the written standard (เมื่อไร, เท่าไร, อย่างไร); ไหม is the normal yes/no question (369 / 89), หรือไม่ in formal or legal sentences (123 / 69).
- **Legal pages** (privacy-policy, terms-of-use, cookie-policy, copyright-and-takedown, disclaimer, affiliate-disclosure, ai-content-disclosure, imprint, accessibility) keep their existing formal register: still **คุณ** (8 to 99 per page) and **เรา**, ข้อมูลส่วนบุคคล, ดำเนินการ, ในกรณีที่, หรือไม่, full law names with **พ.ศ.** ("พระราชบัญญัติคุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 (PDPA)"). Do not casualize them.
- **Script choice (Thai vs Latin):** Latin for abbreviations, product names and the AI terms where Latin dominates the corpus: AI, API, API key, LLM, RAG, MCP, token, context window, fine-tuning, embedding, system prompt, prompt caching, prompt injection, prompt engineering, function calling, rate limit, backoff, robots.txt. Thai transliteration where it dominates: **พรอมต์, เอเจนต์, เวิร์กโฟลว์, แคช, เช็กลิสต์, ชีตสรุป, แชต, แชตบอต, บอต, แอป, อีเมล, โปรเจกต์, สคริปต์, เซิร์ฟเวอร์, เบราว์เซอร์, ไลบรารี, ฟีเจอร์, แพ็กเกจ**. Thai words: เครื่องมือ, ความเป็นส่วนตัว, ชิ้นข้อความ, ฐานข้อมูลเวกเตอร์, อาการหลอน, คำขอ, ลองใหม่, ภาพหน้าจอ. Transliterations follow the Royal Institute (no ท/ค for final t/k sounds: แชต, อัปโหลด, ลิงก์, เช็กลิสต์; no tone marks on loanwords: เวอร์ชัน, ฟังก์ชัน, เซสชัน).
- **Latin loanwords in Thai prose:** lower case mid-sentence (token, context window, fine-tuning), capitalized only at the start of a title or heading ("Token ใน AI", "Context window มีปัญหา"). Never add an English plural -s to a loanword in Thai prose ("3,000 token", not "3,000 tokens").
- **Spacing:** Thai has no spaces between words; a **space separates sentences and clauses** (the Thai equivalent of a full stop or comma). **One space between Thai and Latin letters or digits** on both sides: "ใช้ token มากกว่า", "ราว 4 เท่า" (4,762 + 4,338 such pairs, 1 without space, in privacy-policy). A space before and after **ๆ** (เล็ก ๆ). No space before a colon, one space after it ("หลักฐาน: ...").
- **Punctuation:** no full stop at the end of a Thai sentence (0 in prose; the dot only appears in abbreviations such as พ.ศ.). No comma between Thai clauses: use a space; the comma is fine in lists of Latin items and in numbers. No question mark in Thai headings or questions (ไหม carries the question); ? is tolerated only after Latin text and in short UI prompts. Exclamation mark only inside quoted examples. No em or en dash (0 and 2): use a space, colon or a new sentence. **Quotation marks: straight double quotes "..."** (1,124 in 89 files, curly “ ” 0): that is the house style for Thai; single quotes only inside code.
- **Numerals:** Arabic digits 0-9 only (Thai digits ๐-๙: 0). Thousands with a comma from four digits (**1,000**, **75,000 token**: 67 / 16); a bare 5-digit number only for literal values (port 11434, OCR sample 57000). Decimal point (**3.4**, **1.25 เท่า**). Ranges with **ถึง** or a hyphen in tables ("3 ถึง 5", "130-140 token"). Multiplication in worked examples: **x** with spaces ("3,000 x 10": 16 / 4), not × (1).
- **Percent:** **26%** with no space in tables and figures; เปอร์เซ็นต์ is fine in running prose.
- **Money:** **2 ดอลลาร์** (number, space, ดอลลาร์), first mention in an article **ดอลลาร์สหรัฐ**; Thai prices **100 บาท**. Never "$2" in prose; "$" only inside code and vendor price tables quoted verbatim.
- **Dates:** ISO **YYYY-MM-DD** for every checked, verified, published or "as of" date (39 / 28): "(ตรวจเมื่อ 2026-12-02)". Use the Gregorian year (ค.ศ.) everywhere; **พ.ศ.** only inside the official name of a Thai law. A historic or legal date may stay in the long Thai form with a Gregorian year ("เมื่อวันที่ 25 พฤศจิกายน 2024", "ประกาศในเดือนกรกฎาคม 2026").
- **Units:** space between number and unit: **60 วินาที**, **5 นาที**, **10 MB**, **96,000 Hz**, **-14 LUFS**, **1080 x 1920**.
- **Labels:** sources block is the bold line **`**แหล่งอ้างอิง (ตรวจเมื่อ YYYY-MM-DD)**`** followed by a list (UI template label: แหล่งอ้างอิงและแหล่งอ่านเพิ่มเติม, ตรวจสอบล่าสุด). Bold step labels take a **colon inside the bold**: **วิธีแก้:**, **เกิดอะไรขึ้น:**, **ผลที่ควรได้:**, **หลักฐาน:**, **ความจริง:**, **ทำไม:**, **วิธียืนยัน:**, **สาเหตุ:**, **ใช้เมื่อ:**, and **เมื่อคำแนะนำนี้ไม่เหมาะ:**.
- **Section headings:** **## คำถามที่พบบ่อย** (85), **## สรุปประเด็นสำคัญ** (32), **## เจาะลึก** (81, may continue "เจาะลึก: หัวข้อ"). FAQ question headings end with the Thai question word, no "?".
- **English inside Thai prose:** only the Latin terms above, product and plan names, source titles in link text, quoted UI labels and sample prompts. All front matter fields should be Thai (18 articles still have an English `value:`).

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run on prose only: fenced code, inline code, URLs and link targets stripped. Hits at the time of writing (articles only, counted as `article_qa.py` counts them, one warning per article and rule): token Thai forms 24 articles (108 hits), ภาพหลอน 8 (18), bare prompt 13 (67), แคชพรอมต์ 1, เมื่อไหร่ 4, "$" 1 (10), long verification dates 5 (6), sources label variants 4 (5), "?" in FAQ headings 4 (16): **64 warnings**. The other 25 rules guard high-risk misspellings and English leftovers with 0 hits today. Label drift, the closing-heading split, ๆ spacing, ทำการ and ได้รับการ are documented above but not linted, to keep the warning count useful.

```json
[
  {"discouraged": "โทเค็น|โทเคน|โทเค่น|ทูเคน", "preferred": "token (อักษรละติน ตัวพิมพ์เล็ก ไม่มีรูปพหูพจน์)"},
  {"discouraged": "ภาพหลอน", "preferred": "อาการหลอน (อาการหลอนของ AI)"},
  {"discouraged": "(?<![Ss]ystem )(?<![A-Za-z] )\\bprompt\\b(?! ?[Cc]aching| [Ii]njection| [Ee]ngineering)", "preferred": "พรอมต์ (prompt ละตินเฉพาะใน prompt caching / prompt injection / prompt engineering / system prompt)"},
  {"discouraged": "พร้อมต์|พรอมท์|พรอมพ์|พร้อมท์|พรอมป์|พรอมต(?!์)", "preferred": "พรอมต์"},
  {"discouraged": "เอเจนท์|เอเย่นต์|เอเจ้นท์|เอเจ้นต์|เอเจน(?!ต์|ซี)", "preferred": "เอเจนต์ / AI เอเจนต์"},
  {"discouraged": "คอนเท็กซ์|คอนเทกซ์|ช่วงบริบท|บริบทวินโดว์", "preferred": "context window (หน้าต่างบริบท ใช้เป็นคำอธิบายได้)"},
  {"discouraged": "ไฟน์จูน|ไฟน์ทูน|ปรับจูน|\\b[Ff]ine tuning\\b|\\b[Ff]inetuning\\b", "preferred": "fine-tuning"},
  {"discouraged": "เอ็มเบดดิ้ง|เอ็มเบดดิง|เอมเบดดิ้ง|เอมเบดดิง|การฝังตัว", "preferred": "embedding"},
  {"discouraged": "(?<!\\()\\bchunks?\\b(?!\\))", "preferred": "ชิ้นข้อความ (chunk ในวงเล็บเมื่ออธิบายครั้งแรกเท่านั้น)"},
  {"discouraged": "เวิร์คโฟลว์|เวิร์คโฟล|เวิร์กโฟล(?!ว์)|(?<=[ก-๙] )workflows?\\b", "preferred": "เวิร์กโฟลว์"},
  {"discouraged": "การแคชพรอมต์|แคชพรอมต์|แคชชิ่ง|แคชชิง|แคช์", "preferred": "prompt caching (ฟีเจอร์) / แคช (คำนาม)"},
  {"discouraged": "เช็คลิสต์|เช็คลิส|เช็กลิส(?!ต์)|รายการตรวจสอบ|(?<=[ก-๙] )checklists?\\b", "preferred": "เช็กลิสต์"},
  {"discouraged": "ชีทสรุป|ชีทโกง|โพยสรุป|(?<=[ก-๙] )cheat sheets?\\b", "preferred": "ชีตสรุป"},
  {"discouraged": "ฟรีเทียร์|เทียร์ฟรี|แพ็คเกจ|แพคเกจ|(?<=[ก-๙] )free tier\\b", "preferred": "แพ็กเกจฟรี / แพ็กเกจ"},
  {"discouraged": "แชท|แช็ต|แชตบอท", "preferred": "แชต / แชตบอต"},
  {"discouraged": "บอท", "preferred": "บอต"},
  {"discouraged": "อัพโหลด|อัพเดต|อัพเดท|อัปเดท|อัพเกรด|ดาวน์โหลท", "preferred": "อัปโหลด / อัปเดต / อัปเกรด / ดาวน์โหลด"},
  {"discouraged": "โปรเจค|โปรเจ็กต์|โปรเจ็ค|โปรเจกท์", "preferred": "โปรเจกต์"},
  {"discouraged": "ลิงค์|คลิ๊ก|คลิ้ก", "preferred": "ลิงก์ / คลิก"},
  {"discouraged": "ฟังก์ชั่น|ฟังชั่น|ฟังก์ชั้น|เซสชั่น|เวอร์ชั่น|ออปชั่น|ออฟชั่น", "preferred": "ฟังก์ชัน / เซสชัน / เวอร์ชัน / ตัวเลือก"},
  {"discouraged": "แอพ|แอ็ป|แอปพลิเคชั่น", "preferred": "แอป / แอปพลิเคชัน"},
  {"discouraged": "อีเมล์|อี-เมล|อีเมลล์|(?<=[ก-๙] )e-?mails?\\b", "preferred": "อีเมล"},
  {"discouraged": "เซิฟเวอร์|เซิร์ฟเวอร์์|บราวเซอร์|เบราเซอร์|ซอฟท์แวร์|ซอฟแวร์|สคริปท์|สคริป(?!ต์)|แพลทฟอร์ม|แพลตฟอม", "preferred": "เซิร์ฟเวอร์ / เบราว์เซอร์ / ซอฟต์แวร์ / สคริปต์ / แพลตฟอร์ม"},
  {"discouraged": "อินเตอร์เน็ต|ไลบรารี่|อัลกอริธึม|เทมเพลท|โค๊ด|ล็อค(?!เกอร์)", "preferred": "อินเทอร์เน็ต / ไลบรารี / อัลกอริทึม / แม่แบบ / โค้ด / ล็อก"},
  {"discouraged": "เมื่อไหร่|เท่าไหร่", "preferred": "เมื่อไร / เท่าไร"},
  {"discouraged": "\\$ ?\\d|US\\$|USD ?\\d|\\d ?USD", "preferred": "2 ดอลลาร์ (ครั้งแรกในบทความ: 2 ดอลลาร์สหรัฐ)"},
  {"discouraged": "(?<!มีผลบังคับ )(?<!\\d)\\d{1,2} (?:มกราคม|กุมภาพันธ์|มีนาคม|เมษายน|พฤษภาคม|มิถุนายน|กรกฎาคม|สิงหาคม|กันยายน|ตุลาคม|พฤศจิกายน|ธันวาคม) 2026", "preferred": "2026-12-05 (วันที่ตรวจหรืออ่านแหล่งข้อมูลใช้รูปแบบ ISO)"},
  {"discouraged": "(?m:^#{2,3} แหล่งอ้างอิง)|ตรวจสอบเมื่อ", "preferred": "บรรทัดตัวหนา **แหล่งอ้างอิง (ตรวจเมื่อ AAAA-MM-DD)** และคำว่า ตรวจเมื่อ"},
  {"discouraged": "(?m:^### [^\\n]*\\?\\s*$)", "preferred": "หัวข้อคำถามใน FAQ ไม่มี ? (ลงท้ายด้วย ไหม / อย่างไร / เท่าไร)"},
  {"discouraged": "[๐-๙]", "preferred": "ตัวเลขอารบิก 0-9"},
  {"discouraged": "[ก-๙][A-Za-z0-9]|[A-Za-z0-9][ก-๙]", "preferred": "เว้นวรรคหนึ่งช่องระหว่างอักษรไทยกับอักษรละตินหรือตัวเลข"},
  {"discouraged": "(?<![ก-๙]\\.[ก-๙])(?<=[ก-๙])\\.(?=\\s|$)", "preferred": "ไม่ใส่จุดท้ายประโยคภาษาไทย ใช้การเว้นวรรค (จุดใช้เฉพาะคำย่อ เช่น พ.ศ.)"},
  {"discouraged": "Key takeaways|Deep dive|Last checked|When this (?:advice )?(?:does not|doesn't) apply|(?m:^#{2,3} +(?:FAQ|Sources|References|Summary)\\s*$)", "preferred": "สรุปประเด็นสำคัญ / เจาะลึก / ตรวจเมื่อ / เมื่อคำแนะนำนี้ไม่เหมาะ / คำถามที่พบบ่อย / แหล่งอ้างอิง"},
  {"discouraged": "(?<=[ก-๙] )(?:the|and|of|with|your|you|is|are|for)(?= [ก-๙])", "preferred": "ประโยคภาษาอังกฤษหลงเหลือ: แปลเป็นไทย"}
]
```
