# Vietnamese glossary and style rules (aistepguide.com)

Built 2026-12-06 from the real Vietnamese text, not from a wish list.

**Corpus:** `site/content/vi/articles/*.md` (94), `pages/*.md` (12), `resources/*.md` (12), `site/strings.json["vi"]` (there is no `site/strings.vi.json`; the vi UI strings live in `strings.json`), `site/apps/i18n/vi.json`, `site/account_i18n/vi.json`. About 1.03 M characters. Body text plus the reader-visible frontmatter fields (title, seo_title, description, flow, glance, value, tags, anchors, level). Fenced code, inline code, URLs and link targets were stripped. Link *text* was kept, so English source titles ("Anthropic: Context windows") add a few English hits.

**Counts** are raw regex matches (word-bounded, case-insensitive unless noted), computed with Python. Other sessions were editing vi articles in this worktree while the counts ran, so treat them as a snapshot. Rerun a count before you rely on an exact number.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. On first mention in an article, an English gloss in parentheses is fine, for example `cửa sổ ngữ cảnh (context window)`. Product UI labels, plan names (ChatGPT **Free**, **Plus**), API parameter names (`max output tokens`) and source titles stay as the vendor writes them.

---

## 1. Terms

Rule of thumb: keep the English loanword when Vietnamese tech readers use it as-is (token, prompt, API, agent, RAG, MCP, embedding, fine-tuning, cache, benchmark, checklist, webhook, script). Use the Vietnamese word when a natural one is already standard (mô hình, tệp, thư mục, công cụ, quy trình, mẫu, quyền riêng tư, cửa sổ ngữ cảnh). Vietnamese has no plural -s, so write "10.000 token", "ba agent", not "tokens"/"agents".

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **agent** | tác tử (15, in 3 files, including the app nav label "Tác tử & MCP" in `site/apps/i18n/vi.json`) **forbidden**; tác nhân (0); "trợ lý tự động" (1) is fine only for a chatbot disclosure, not as a word for agent | agent 265 | Agent thấy tên và mô tả trước, chỉ mở phần còn lại khi công việc cần đến. |
| 2 | AI agent | **AI agent** | agent AI (0), tác tử AI (1) | 62 | AI agent là mô hình cộng công cụ, chạy theo vòng lặp tới khi xong việc. |
| 3 | token | **token** | mã thông báo (0) | 454 | Lượt thứ *n* gửi khoảng 1.000 + 500 x (n - 1) token đầu vào. |
| 4 | prompt | **prompt** | câu lệnh (12; keep "câu lệnh" for terminal or shell commands only), lời nhắc (4; keep for "reminder" only), câu nhắc (0) | 857 | Hành vi không nhất quán thì xét prompt rồi mới đến fine-tuning. |
| 5 | system prompt | **system prompt** | chỉ dẫn hệ thống (7; OK only as a gloss in parentheses), lời nhắc hệ thống (0) | 52 | Hãy giữ system prompt ổn định và đặt chi tiết riêng của từng người dùng phía sau nó. |
| 6 | context window | **cửa sổ ngữ cảnh** | context window in Vietnamese prose (12 total, most in source titles or glosses) | 79 | Cửa sổ ngữ cảnh là mức tối đa mô hình xử lý được, không phải mục tiêu cần lấp đầy. |
| 7 | context | **ngữ cảnh** | bare "context" in prose (19, mostly "Model Context Protocol" or titles) | 185 | Trong ứng dụng chat, hãy tìm chỉ báo mức dùng ngữ cảnh nếu có. |
| 8 | hallucination | **bịa thông tin** ("AI bịa thông tin", "hiện tượng bịa thông tin") | ảo giác / ảo giác AI (21; link labels say "Ảo giác AI là gì" but the target article's title uses "bịa thông tin"); English "hallucination" in prose (22, OK once as a gloss) | 62 | Bắt đầu với thuật ngữ cơ bản: token, cửa sổ ngữ cảnh và hiện tượng bịa thông tin. |
| 9 | LLM | **LLM**; on first mention "mô hình ngôn ngữ lớn (LLM)" | none | LLM 54, mô hình ngôn ngữ lớn 10 | LLM chỉ dự đoán token tiếp theo, nên câu trả lời trôi chảy chưa chắc đã đúng. |
| 10 | model | **mô hình** | "model" in prose (37, mostly product or source names) | 881 | Chi phí và bộ nhớ quyết định bạn chạy được mô hình nào trên máy. |
| 11 | RAG | **RAG** | none | 164 | Truy xuất là chỗ phần lớn hệ thống RAG hỏng, nên hãy đo nó trước khi đụng đến prompt. |
| 12 | retrieval | **truy xuất** | retrieval (14, mostly titles) | 80 | Với nhóm câu hỏi thứ hai, thêm bước truy xuất hoặc bước xác minh. |
| 13 | fine-tuning | **fine-tuning** (verb: fine-tune) | tinh chỉnh (3; fine for tuning a setting or preset, not for model training) | 76 | Fine-tuning để giữ định dạng nhất quán ở quy mô lớn, không phải để nhồi dữ kiện. |
| 14 | embedding | **embedding** | vector nhúng (0) | 67 | Mỗi đoạn được đổi thành một embedding rồi so độ tương đồng cosine. |
| 15 | vector database | **cơ sở dữ liệu vector** | vector database/store (1) | 6 | Với bộ tài liệu lớn, cơ sở dữ liệu vector là lựa chọn thực tế. |
| 16 | chunk / chunking | **chunk** (noun, technical sections); **chia đoạn** (verb) | none | chunk 52, chia đoạn 14 | Với mỗi câu hỏi, chúng tôi ghi thứ hạng của chunk đúng. |
| 17 | workflow | **quy trình**; keep **workflow** only for the n8n, Make or Zapier object | luồng / luồng công việc as "workflow" (0 meaning workflow); "workflow cố định" in general prose, write "quy trình cố định" | quy trình 167; workflow 105 (concentrated in 15 n8n/automation files) | Trong n8n, webhook thường là trigger khởi động workflow. |
| 18 | template | **mẫu** ("mẫu prompt", "prompt mẫu") | template (2 in Vietnamese prose) | 344 | Prompt mẫu cho công việc văn phòng: 8 khung dùng lại. |
| 19 | checklist | **checklist** | danh sách kiểm tra (24; acceptable in legal pages, avoid mixing both in one article) | 114 | Dưới đây là cả quy trình dưới dạng checklist để bạn đánh dấu. |
| 20 | API | **API** | none | 267 | Gói chat thường không gồm quyền dùng API. |
| 21 | API key | **API key** (short form: "key") | khóa API (14), khoá API (1), mã API (0) | 60 | Bạn sắp đẩy dự án lên thì thấy một API key nằm ngay trong mã. |
| 22 | caching | **cache** (noun), **prompt caching** (feature) | bộ nhớ đệm (5; keep for the browser cache in the cookie policy), lưu đệm (6) | cache/caching 210, prompt caching 52 | Nếu khoảng cách giữa hai bước vượt thời gian sống của cache, bạn trả tiền ghi lại. |
| 23 | rate limit | **giới hạn tốc độ**; first mention "giới hạn tốc độ (rate limit)"; titles about HTTP 429 may keep "rate limit" | giới hạn tần suất (3), bare "rate limit" in prose (4) | 10 | Chạm giới hạn tốc độ của nhà cung cấp thì chờ theo Retry-After rồi thử lại. |
| 24 | quota | **hạn mức** | quota (4) | 52 | Đừng thử lại khi lỗi là do chi tiêu hay hạn mức. |
| 25 | MCP / MCP server | **MCP**, **MCP server** | máy chủ MCP (1) | MCP 100, MCP server 32 | Bạn có thể dựng một MCP server chạy được trong chưa đầy một giờ. |
| 26 | server (generic) | **máy chủ** | server outside "MCP server" or a product name | 76 | Thông tin này không được gửi tới bất kỳ máy chủ nào. |
| 27 | benchmark | **benchmark** | điểm chuẩn / bài đo (2) | 10 | Kịch bản của chúng tôi là minh họa, không phải benchmark. |
| 28 | free tier | **gói miễn phí** | gói free / bản free (17, lowercase), bản miễn phí (8; OK for "phiên bản") | 49 | Biết cái giá thật của gói miễn phí trước khi gắn bó. |
| 29 | paid plan | **gói trả phí** | gói đăng ký (5) | 21 | Một số tính năng cần gói trả phí hoặc tài khoản tổ chức. |
| 30 | open source | **mã nguồn mở** | open source (0), bare "nguồn mở" (0) | 10 | Ollama là mã nguồn mở không có nghĩa bạn được dùng mọi mô hình theo ý mình. |
| 31 | privacy | **quyền riêng tư** | privacy (5, titles only) | 80 | Đừng cho rằng trả tiền là tự đổi quyền riêng tư. |
| 32 | personal data | **dữ liệu cá nhân** (thông tin cá nhân also OK) | none | 41 / 14 | Nếu bạn xử lý dữ liệu cá nhân bằng công cụ AI, hãy kiểm tra điều khoản của công cụ. |
| 33 | file | **tệp** | file (199; tolerated only in a quoted UI label or a fixed format name like "file SRT"), tập tin (0) | 513 | Hãy giữ tệp gốc, vì phần tiếng đã bị mã hóa lại. |
| 34 | folder | **thư mục** | folder (1) | 73 | Mỗi skill là một thư mục có tệp SKILL.md. |
| 35 | upload / download | **tải lên** / **tải xuống** (tải về also OK) | upload (0), download (1) | 63 / 32 | Bản ghi của bạn không bị tải lên. |
| 36 | screenshot | **ảnh chụp màn hình** | screenshot (1) | 16 | Không bao giờ dán key vào prompt, ảnh chụp màn hình hay kho mã công khai. |
| 37 | settings | **cài đặt** | settings (7, UI paths) | 152 | Độ an toàn phụ thuộc vào quyền bạn cấp và cài đặt của bạn. |
| 38 | code | **mã** ("mã nguồn", "đoạn mã") | "code" (174) is accepted in fixed compounds already used on the site (review code, code AI viết, chạy code); don't mix both in one paragraph | 463 | Đoạn mã dưới đây chỉ dùng thư viện chuẩn và chạy không cần mạng. |
| 39 | script | **script** | none | 142 | Script cần Python 3.9 trở lên và không cần key thật. |
| 40 | test | **kiểm thử** (automated tests); **chạy thử / thử** (informal try-out) | test (40) | 116 | Số liệu kiểm thử là kết quả chạy script của chúng tôi ngày 2026-12-02. |
| 41 | debug | **gỡ lỗi** | debug (0) | 6 | Một lời gọi rẻ hơn, nhanh hơn và dễ gỡ lỗi hơn một vòng lặp. |
| 42 | tool | **công cụ** | tool (54; OK in protocol or code terms) | 1072 | Chi phí tăng theo từng lần gọi công cụ, vì mỗi bước gửi lại toàn bộ lịch sử. |
| 43 | tool call | **lời gọi công cụ**; **lời gọi API** | tool call/use in prose (10), lệnh gọi (13; acceptable for "lệnh gọi API") | 3 + gọi công cụ 14 | Nguyên nhân hay gặp là thiếu kết quả cho một lời gọi công cụ. |
| 44 | instructions (to a model) | **chỉ dẫn**; keep **hướng dẫn** for guides and tutorials | none (two different meanings) | 149 / 271 | Quy tắc cần luôn đúng thì đặt vào system prompt thay vì trong chat. |
| 45 | task | **tác vụ** (computing task), **việc** (plain); **nhiệm vụ** = mission or assignment | none | 65 / 29 | Hãy chạy bài thử 3 tác vụ với công việc thật. |
| 46 | input / output | **đầu vào** / **đầu ra** | input (0), output (12, mostly parameter names) | 204 / 154 | Mọi bước khác hoạt động như hàm: cùng đầu vào, cùng đầu ra. |
| 47 | prompt injection | **prompt injection** | chèn lệnh / tiêm lệnh (0) | 54 | Coi trang web và email là dữ liệu, không phải mệnh lệnh, để giảm rủi ro prompt injection. |
| 48 | temperature | **temperature** | nhiệt độ (0) | 34 | Hàm softmax đổi điểm thành xác suất, và temperature co giãn chúng trước khi chọn token. |
| 49 | eval | **đánh giá**, **bộ đánh giá (eval)** | bare "eval" (7) | 82 | Lập bộ đánh giá nhỏ trước khi bắt đầu fine-tuning. |
| 50 | reasoning | **suy luận**, **mô hình suy luận** | reasoning (3) | 32 | Mô hình suy luận có thể cần ít hướng dẫn từng bước hơn. |
| 51 | chat / conversation | **chat** (khung chat, ứng dụng chat); **cuộc trò chuyện** (a conversation) | ô chat (also used, prefer khung chat) | 238 / 80 | Khung chat không phải két sắt. |
| 52 | chatbot | **chatbot** | none | 63 | Hãy nói ngay đầu cuộc trò chuyện rằng đây là chatbot. |
| 53 | AI assistant | **trợ lý AI** | none | 21 | Bạn mở kho ứng dụng, gõ tên một trợ lý AI và thấy cả loạt biểu tượng giống nhau. |
| 54 | transcript / subtitles | **bản chép lời** / **phụ đề** | bản ghi (56; ambiguous with "recording", so use it only for "bản ghi âm"), transcript (0) | 18 / 123 | Ghi âm hoặc lấy bản chép lời rồi tóm tắt có cấu trúc. |
| 55 | watermark | **watermark** (gloss: hình mờ) | none | 10 | Hãy chuẩn bị gặp giới hạn về thời lượng, độ phân giải hoặc watermark. |
| 56 | metadata | **metadata** (gloss: siêu dữ liệu) | none | 7 / 2 | Metadata có thể bị xóa khi ảnh được tải lên mạng xã hội. |
| 57 | log | **nhật ký** in prose; "log" OK for technical logs | none | 34 / 45 | Ghi nhật ký mọi lời gọi công cụ. |
| 58 | backup | **sao lưu** | backup (0) | 20 | Volume lưu dữ liệu, khóa mã hóa và sao lưu là việc cần làm trước khi lên Internet. |
| 59 | local / offline | **trên máy** (prose), **cục bộ** (technical), **offline** (accepted) | local (7), ngoại tuyến (4) | 85 / 44 / 16 | Muốn chạy mô hình AI offline, bạn cài Ollama rồi tải mô hình về máy. |
| 60 | self-hosting | **tự lưu trữ** | self-host (0) | 18 | Tự lưu trữ hay dùng cloud là quyết định đầu tiên khi cài n8n. |
| 61 | webhook | **webhook** | none | 25 | Webhook là cách một dịch vụ báo cho dịch vụ khác khi có sự kiện. |
| 62 | automation | **tự động hóa** | tự động hoá (1), automation (2) | 95 | Lên kế hoạch tự động hóa AI đầu tiên trên một trang. |
| 63 | spreadsheet | **bảng tính** | none | 28 | Dùng bảng tính: mỗi hàng một câu, cột tiêu chí, cột đạt hay trượt. |

## 2. Calques and stiff phrasing found, with a better wording

| Found (count) | Where | Better |
|---|---|---|
| người giữ ngân sách (1) | checklist-thiet-ke-agent | **người duyệt ngân sách** |
| một cú bấm (2) | checklist-thiet-ke-agent, quay-man-hinh-co-tieng | **một lần xác nhận** / "phải do bạn bấm xác nhận" |
| vạch đích (2) | checklist-thiet-ke-agent | **tiêu chí hoàn thành** ("Một mục tiêu hẹp, có tiêu chí hoàn thành rõ ràng") |
| Đầu vào tệ nhất là... (1) | checklist-thiet-ke-agent | **Trong trường hợp xấu nhất, đầu vào là...** |
| [Công cụ] chọn hướng tiếp cận (2) | checklist-thiet-ke-agent, rag-cho-nguoi-moi | **bảng chọn prompt, RAG hay fine-tuning** (name what it compares) |
| Rigid bold openers **Là gì.** (7) / **Vì sao.** (11) / **Cách kiểm tra.** (10) repeated under every item | checklist-thiet-ke-agent, ai-cho-nguoi-lam-youtube | Fold into prose ("Câu hỏi ở đây là..., vì..."). If labels stay, use one style per article, with a colon: **Vì sao:** (colon form is already the majority, 34 vs 11) |
| **Cách sửa.** (36) vs **Cách sửa:** (34) | many | Pick the colon form: **Cách sửa:** |
| **Chuyện gì xảy ra.** / **Chuyện xảy ra:** (41) | 9 files | **Biểu hiện:**, or start the sentence directly |
| **Sự thật.** / **Sự thật:** (18) in myth/fact lists | cheat-sheet-token, cong-cu-ai-cho-sinh-vien... | **Thực tế:** |
| **Phán quyết:** (8, "verdict") | chatgpt-claude-gemini-chon-cai | **Kết luận:** (keep idiom "không phải phán quyết") |
| Nguyên nhân khả dĩ / thứ tự khả dĩ (12) | cua-so-ngu-canh, ai-lam-viec-voi-excel, mcp-server | **Nguyên nhân có thể, thường gặp nhất trước** |
| Khi lời khuyên này KHÔNG áp dụng / ...không phù hợp / Khi nào KHÔNG áp dụng (≈37 non-standard of 59) | many | One label: **Khi nào lời khuyên này không áp dụng** |
| ALL-CAPS **KHÔNG** for emphasis (31 in 25 files) | many | **không** in bold. Keep caps only inside a literal output value the reader must type (e.g. `KHÔNG RÕ`) |
| Truncated verb **kiểm** (115: "kiểm bằng Python", "Kiểm tệp", "Cách kiểm.", "kiểm ngày 02/12/2026") | many | **kiểm tra** ("kiểm tra bằng Python", "Kiểm tra tệp", "kiểm tra ngày 2026-12-02") |
| Đào sâu cho người có kinh nghiệm (12) | 12 files | **Đi sâu hơn** (already used 40 times) |
| Mổ xẻ từng dòng (37 uses of "mổ xẻ") | mau-prompt-cheat-sheet, ai-ghi-chep... | OK once as a verb. As a heading use **Phân tích từng dòng** |
| Cạm bẫy từ thực tế (4) | ai-tao-anh-mien-phi... | **Lỗi hay gặp khi làm thật** |
| xoay key (5) | luu-api-key-an-toan | **xoay vòng key** (rotate) on first use, then "thay key" |
| prompt mỏng (5 uses of "mỏng") | mau-prompt-cheat-sheet | **prompt sơ sài** |
| Mixed section headings | | **Những điều cần nhớ** (not Điểm cần nhớ 8 / Điểm chính cần nhớ 6 / Những điểm cần nhớ 4 / Những điểm chính 2 / Ghi nhớ 2); **Checklist để in** (not Checklist in được, 6-7); **Lỗi thường gặp** (10; not Lỗi hay gặp 2); **Câu hỏi thường gặp** (104; not FAQ 2) |
| App nav label "Tác tử & MCP" | site/apps/i18n/vi.json | **Agent & MCP** |

## 3. Conventions

- **Register:** **bạn** for the reader (2.317 uses, 120 of 121 files); **chúng tôi** for the site (463). Never anh/chị or quý vị (0). "mình" is fine only reflexively ("của mình"). Avoid "chúng ta" (3).
- **Tone-mark style:** old style, mark on the first vowel in open syllables: **hóa, xóa, khóa, hòa, họa, tùy, hủy, ủy, khỏe, thủy** (703 uses) vs new style hoá/xoá/khoá/tuỳ/huỷ... (168). Don't mix within an article.
- **Thousands separator:** dot, **1.000 / 100.000 token** (162 uses). Comma-grouped thousands: 0 real uses (every `0,867`-type hit is a decimal).
- **Decimal separator:** comma, **0,75 / 3,4% / 2,50 USD** (104). Dots stay only in version numbers (Python 3.9, WCAG 2.2, Sonnet 5.5) and literal UI or code values. One stray dot-decimal in prose: "23.976" in tao-phu-de-srt-mien-phi.
- **Percent:** **24,4%** (31) instead of "24,4 phần trăm" (12 digit-attached uses; 20 total).
- **Money:** amount then currency: **3,00 USD**, "2 USD mỗi tháng" (16). No `$5` (0). Write "đô la" only in quoted speech.
- **Dates:** ISO **YYYY-MM-DD** (69 uses vs 16 of dd/mm/yyyy), in prose too: "kiểm tra ngày 2026-12-02". Never mm/dd. A legal citation keeps its official form (Nghị định 134/2026/NĐ-CP), but its effective date is written ISO.
- **Units:** space between number and unit: **60 giây, 5 phút, 10 GB, 1080 x 1920** (use "x" with spaces for dimensions, 28 uses).
- **Labels:** the sources section is the heading **`## Nguồn`** (12) followed by the line **`Kiểm tra lần cuối: YYYY-MM-DD.`**. Don't use "**Nguồn (đã kiểm tra 2026-12-02)**" (16). UI strings already use `verified` = "Kiểm tra lần cuối", `sources` = "Nguồn và tài liệu tham khảo", `last_updated` = "Cập nhật lần cuối".
- **English inside Vietnamese prose:** only for the loanwords in section 1, proper names, quoted UI labels and source titles. The frontmatter `value:` of some articles was English at the time of the count (e.g. ai-agent-la-gi-vi-du-thuc-te, ai-tao-anh-mien-phi, prompt-mau-cho-cong-viec-van-phong); translate it.

## 4. Machine-readable rules for QA

Python `re` syntax. Case-sensitive unless the pattern says otherwise. `(?m)` patterns are line-anchored headings. Run them on prose only: strip frontmatter keys other than title, description and value, plus fenced code, inline code, URLs and link targets. Match counts below are from this snapshot.

Low false-positive by design. Hits at the time of writing: tác tử 15, ảo giác AI 6, chỉ dẫn hệ thống 5, context window 2, khóa API 14, giới hạn tần suất 3 (privacy policy), gói free 14, tone marks 168, KHÔNG 23, Đào sâu 12, Checklist in được 7, heading variants 2+2+22, Nguồn (đã kiểm tra 16, calques 1-2 each, Phán quyết 8, Sự thật 18, khả dĩ 12, Chuyện xảy ra 41, Khi lời khuyên... 37, kiểm 115, phần trăm 12, dd/mm/yyyy 16, others 0-1.

```json
[
  {"discouraged": "(?<![\\wÀ-ỹ])[Tt]ác tử(?![\\wÀ-ỹ])", "preferred": "agent"},
  {"discouraged": "(?<![\\wÀ-ỹ])agent AI(?![\\wÀ-ỹ])", "preferred": "AI agent"},
  {"discouraged": "[Ảả]o giác AI|AI (?:bị )?ảo giác", "preferred": "AI bịa thông tin"},
  {"discouraged": "mã thông báo", "preferred": "token"},
  {"discouraged": "(?:lời nhắc|câu lệnh|câu nhắc) hệ thống", "preferred": "system prompt"},
  {"discouraged": "(?<!\\()chỉ dẫn hệ thống", "preferred": "system prompt"},
  {"discouraged": "(?<![(\\[A-Za-z])context windows?(?!\\))", "preferred": "cửa sổ ngữ cảnh"},
  {"discouraged": "(?<![\\wÀ-ỹ])(?:kh[oó]a|khoá|mã) API(?![\\wÀ-ỹ])", "preferred": "API key"},
  {"discouraged": "giới hạn tần suất", "preferred": "giới hạn tốc độ"},
  {"discouraged": "(?<![\\wÀ-ỹ])(?:gói|bản) free(?![\\wÀ-ỹ])", "preferred": "gói miễn phí"},
  {"discouraged": "(?<![\\wÀ-ỹ])tập tin(?![\\wÀ-ỹ])", "preferred": "tệp"},
  {"discouraged": "(?<![\\wÀ-ỹ])(?:luồng công việc|quy trình làm việc tự động)(?![\\wÀ-ỹ])", "preferred": "quy trình"},
  {"discouraged": "(?<![\\wÀ-ỹ])(?:[hH]oá|[xX]oá|[kK]hoá|[hH]oà|[tT]oà|[hH]oạ|[tT]uỳ|[hH]uỷ|[uU]ỷ|[lL]uỹ|[kK]hoẻ|[tT]huỷ)(?![\\wÀ-ỹ])", "preferred": "dấu kiểu cũ: hóa, xóa, khóa, hòa, tòa, họa, tùy, hủy, ủy, lũy, khỏe, thủy"},
  {"discouraged": "KHÔNG(?! [A-ZĐÀ-Ỹ]{2})", "preferred": "**không** (in đậm, không viết hoa cả từ)"},
  {"discouraged": "Đào sâu cho người có kinh nghiệm", "preferred": "Đi sâu hơn"},
  {"discouraged": "Checklist in được", "preferred": "Checklist để in"},
  {"discouraged": "(?m)^#+ +(?:Lỗi hay gặp|Các lỗi hay gặp)\\s*$", "preferred": "Lỗi thường gặp"},
  {"discouraged": "(?m)^#+ +FAQ\\s*$", "preferred": "Câu hỏi thường gặp"},
  {"discouraged": "(?m)^#+ +(?:Điểm cần nhớ|Điểm chính cần nhớ|Những điểm cần nhớ|Những điểm chính|Ghi nhớ)\\s*$", "preferred": "Những điều cần nhớ"},
  {"discouraged": "Nguồn \\(đã kiểm tra", "preferred": "## Nguồn, rồi dòng 'Kiểm tra lần cuối: YYYY-MM-DD.'"},
  {"discouraged": "người giữ ngân sách", "preferred": "người duyệt ngân sách"},
  {"discouraged": "một cú (?:bấm|nhấp|click)", "preferred": "một lần xác nhận"},
  {"discouraged": "vạch đích", "preferred": "tiêu chí hoàn thành"},
  {"discouraged": "[Đđ]ầu vào tệ nhất", "preferred": "trong trường hợp xấu nhất, đầu vào"},
  {"discouraged": "chọn hướng tiếp cận", "preferred": "bảng chọn prompt, RAG hay fine-tuning"},
  {"discouraged": "(?m)Phán quyết(?: theo từng tiêu chí)?:|^#+ +Phán quyết", "preferred": "Kết luận"},
  {"discouraged": "\\*\\*Sự thật[.:]", "preferred": "**Thực tế:**"},
  {"discouraged": "[Nn]guyên nhân khả dĩ|khả dĩ nhất|thứ tự khả dĩ", "preferred": "nguyên nhân có thể / thường gặp nhất"},
  {"discouraged": "\\*\\*Chuyện (?:gì )?xảy ra[.:]", "preferred": "**Biểu hiện:**"},
  {"discouraged": "Khi lời khuyên này (?:KHÔNG|không) (?:áp dụng|phù hợp)|Khi nào lời khuyên này (?:KHÔNG|không) (?:phù hợp|hợp)|Khi nào lời khuyên này KHÔNG|Khi nào (?:điều này )?KHÔNG áp dụng|Khi điều này (?:KHÔNG|không) áp dụng", "preferred": "Khi nào lời khuyên này không áp dụng"},
  {"discouraged": "(?<![\\wÀ-ỹ])[Kk]iểm(?! (?:tra|chứng|soát|thử|định|duyệt|kê|toán|nghiệm|điểm))(?![\\wÀ-ỹ])", "preferred": "kiểm tra"},
  {"discouraged": "\\d phần trăm", "preferred": "N% (ví dụ 24,4%)"},
  {"discouraged": "(?<![\\d/])\\d{1,2}/\\d{1,2}/20\\d{2}(?![\\d/])", "preferred": "YYYY-MM-DD (ví dụ 2026-12-02)"},
  {"discouraged": "(?<![\\d.,])\\d{1,3}(?:,\\d{3}){2,}(?![\\d,])", "preferred": "dấu chấm phân cách hàng nghìn (1.000.000)"},
  {"discouraged": "(?<![A-Za-z$\\\\])\\$ ?\\d", "preferred": "N USD (ví dụ 3,00 USD)"},
  {"discouraged": "anh/chị|[Qq]uý vị", "preferred": "bạn"},
  {"discouraged": "(?<![\\wÀ-ỹ])(?:screenshot|upload|download|folder)s?(?![\\wÀ-ỹ])", "preferred": "ảnh chụp màn hình / tải lên / tải xuống / thư mục"}
]
```
