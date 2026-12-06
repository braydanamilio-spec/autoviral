---
id: claude-code-best-practices
title: Thói quen tốt khi dùng Claude Code: bỏ gì, giữ gì
seo_title: Thói quen tốt với Claude Code: lệnh, token, ngữ cảnh
description: Những thói quen Claude Code mà tài liệu chính thức nay bỏ, script Python soát CLAUDE.md, danh sách lệnh đã đối chiếu và cách xem token, ngữ cảnh đã dùng.
order: 249
category: agents-tools
tags: Claude Code|code với AI|chi phí API
tagkeys: claude-code|coding|cost
flow: Bỏ thói quen cũ>Soát CLAUDE.md bằng script>Cho Claude một phép kiểm tra>Ép luật cứng bằng cấu hình>Theo dõi /usage và /context
glance: Xem token=/usage (tên khác /cost)|Xem ngữ cảnh=/context|Luật cứng=hook và deny rule, không phải CLAUDE.md
anchors: thói quen tốt khi dùng Claude Code|Claude Code best practice|cách xem token Claude Code|lệnh Claude Code
sources: Claude Code - Best practices|https://code.claude.com/docs/en/best-practices;;Claude Code - Quản lý chi phí|https://code.claude.com/docs/en/costs;;Claude Code - Commands|https://code.claude.com/docs/en/commands;;Claude Code - CLI reference|https://code.claude.com/docs/en/cli-reference;;Claude Code - Overview|https://code.claude.com/docs/en/overview
related: claude-code, claude-md-project-setup, claude-api-errors-and-cost, claude-code-vs-codex-copilot, context, agent-cost
level: Trung cấp
value: Đối chiếu từng phần trang best practices chính thức với các bài sẵn có, thêm script soát CLAUDE.md bằng thư viện chuẩn có kết quả chạy thật, và bảng lệnh đã so với tài liệu CLI ngày 2026-12-06.
format: myth-vs-fact
opening: quote-from-docs
date: 2027-03-18
publish_at: 2027-03-18T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---
Trang [best practices](https://code.claude.com/docs/en/best-practices) của Anthropic mở đầu bằng một ý đáng để bạn đọc lại mọi mẹo cũ: trong đa số trường hợp, câu lệnh đơn giản đầu tiên ở một phiên mới "already does the right thing", tức là đã làm đúng. Vậy mà nhiều người vẫn gõ "think hard", viết IMPORTANT in hoa, và dán nguyên cây thư mục vào `CLAUDE.md`. Những thói quen đó từng hợp lý. Tài liệu hiện nay nói vài cái trong số đó tốn token mà ít tác dụng.

Bài này chia thói quen thành hai nhóm giữ và bỏ, chỉ dựa trên tài liệu chính thức xem ngày 2026-12-06. Bài không nhắc lại phần cơ bản. Cài đặt và buổi đầu tiên có trong [Claude Code cho người mới](@guide:claude-code). Sửa từng dòng `CLAUDE.md` có trong bài [mổ xẻ CLAUDE.md](@guide:claude-md-project-setup). Ở đây là lớp phía trên: thói quen, lệnh và cách xem token đi đâu.

## Huyền thoại và sự thật: bảy thói quen nên bỏ

Cuối trang best practices có một bảng các lời khuyên mà mô hình hiện tại đã khiến không còn cần thiết. Dưới đây là bản rút gọn của chúng tôi, kèm việc nên làm thay.

| Thói quen cũ (huyền thoại) | Tài liệu nói gì bây giờ (sự thật) | Làm thay thế nào |
| --- | --- | --- |
| Phải canh cửa sổ ngữ cảnh thật chặt | Đa số mô hình hiện có cửa sổ 1 triệu token và tự nén hội thoại | Vẫn `/clear` khi chuyển việc không liên quan, cho gọn và rẻ |
| Viết IMPORTANT hay IN HOA cho luật | Câu viết bình thường vẫn được theo; nhấn mạnh quá khiến Claude áp luật quá tay | Rút ngắn tệp, hoặc biến luật không có ngoại lệ thành hook hay deny rule |
| Dùng subagent để tiết kiệm ngữ cảnh | Hết ngữ cảnh giờ hiếm khi là vấn đề, mà subagent nào cũng tốn thêm token | Dùng cho việc song song, đầu ra ồn ào, hoặc người review mới |
| Giao cho subagent để có câu trả lời hay hơn | Chuyển nguyên việc đó cho subagent không làm câu trả lời tốt hơn | Nhờ một người review chưa thấy cách bạn lập luận |
| Gõ "think hard" hay "be thorough" | Đó chỉ là chữ bình thường; mức effort mới là nút điều khiển | `/effort high` cho việc khó, hoặc `ultrathink` cho đúng một lượt |
| Dặn Claude "cứ làm tiếp", "lặp tới khi xong", "đừng lười" | Mô hình hiện tại tự làm hết việc đã thống nhất; dặn kiểu đó dễ khiến nó làm quá tay | Cho nó một phép kiểm tra phải qua; nếu dừng sớm thì gõ `continue`, hoặc dùng `/goal` hay `Stop` hook khi không ai trông |
| Mô tả kiến trúc dự án trong `CLAUDE.md` | Claude tự đọc kho mã | Chỉ ghi điều không có trong mã |

Ý chung khá đơn giản. Lời khuyên cũ là để lách điểm yếu của mô hình đời trước. Lời khuyên mới là đưa cho Claude thông tin nó không tự thấy, một phép kiểm tra nó tự chạy được, và giới hạn cứng không phụ thuộc vào mô hình.

## Trang chính thức, đối chiếu với các bài đã có

Tài liệu chia lời khuyên thành vài phần. Bảng dưới cho biết phần nào đã có bài trên trang này, để bạn nhảy thẳng tới chỗ cần.

| Phần trong tài liệu | Ý chính | Đọc ở đâu |
| --- | --- | --- |
| Chỉ dẫn tất định và không tất định | Prompt, `CLAUDE.md`, skill là gợi ý; hook, deny rule, managed settings thì bị ép chạy | Bảng quyết định trong [mổ xẻ CLAUDE.md](@guide:claude-md-project-setup) |
| Nói cho Claude điều nó không thấy | Prompt cụ thể, `CLAUDE.md` ngắn, luật theo thư mục, skill, kết nối công cụ | [CLAUDE.md](@guide:claude-md-project-setup), [agent skills](@guide:agent-skills), [MCP](@guide:mcp) |
| Cho Claude một phép kiểm tra | Test, build, linter; đòi bằng chứng chứ không chỉ "test đã qua" | Cột mốc 5 trong [bài cho người mới](@guide:claude-code), [kiểm tra code AI viết](@guide:review-ai-code) |
| Ép những luật không có ngoại lệ | Hook, quy tắc quyền và sandbox | Cột mốc 6 trong [bài cho người mới](@guide:claude-code), [lưu API key an toàn](@guide:api-key-safety) |
| Đổi mặc định | Chế độ quyền, mô hình và effort, chi phí subagent và ngữ cảnh | Bài này, các phần bên dưới |
| Lái phiên làm việc | `Esc`, `/rewind`, `/clear` sau hai lần sửa không được | Bài này; checkpoint không thay được [git](@guide:git-for-ai-coding) |
| Để Claude chạy một mình | `claude -p`, giới hạn lượt và ngân sách, lịch chạy, worktree | Bài này; mô hình chi phí ở [chi phí chạy AI agent](@guide:agent-cost) |
| Những việc có thể thôi làm | Các thói quen nên bỏ | Bảng huyền thoại và sự thật ở trên |

Một thay đổi cần biết nếu bạn đọc các bài cũ của chúng tôi: tài liệu nay nói phiên mới trên terminal và VS Code bắt đầu ở auto mode, nơi một mô hình phân loại riêng kiểm tra các hành động rủi ro. `Shift+Tab` vẫn chuyển vòng qua các chế độ quyền, có cả Manual.

## Soát CLAUDE.md tìm thói quen cũ

Script này quét `CLAUDE.md` tìm các thói quen trên: chữ nhấn mạnh, câu kiểu "think hard", luật cứng viết thành chữ, danh sách công nghệ hay tệp, và chuỗi trông giống bí mật. Nó cũng nhắc nếu tệp không có lệnh test hay lint, vì tài liệu gọi lệnh đó là dòng hữu ích nhất. Chỉ dùng thư viện chuẩn của Python. Không truyền tham số thì nó soát mẫu có sẵn.

```python
# Habit check for a CLAUDE.md, based on the Claude Code best-practices page
# (checked 2026-12-06). Run: python3 lint.py path/to/CLAUDE.md
# With no path it checks the SAMPLE below so you can see the output.
import re, sys

SAMPLE = """# My app
This repo uses React and a Node backend. Files: src/index.ts, src/app.tsx
IMPORTANT: ALWAYS run the tests!!!
Think hard and be thorough on every task.
Never read .env
Staging token: sk-EXAMPLE-not-a-real-key
"""

CHECKS = [
    (r"\b(IMPORTANT|ALWAYS|NEVER|MUST)\b|!!!",
     "emphasis: plain wording works; a rule that cannot bend belongs in a hook or deny rule"),
    (r"(?i)think (hard|harder)|be thorough",
     "effort phrase: use /effort instead of prompt wording"),
    (r"(?i)\bnever (read|edit|touch|push)\b",
     "hard rule as text: enforce it with permissions.deny or a hook"),
    (r"(?i)(uses|built with) (react|node|python|django|typescript)|files?:\s*\S+\.\w+",
     "layout/stack: Claude reads the repo itself; cut it"),
    (r"(?i)(sk-[a-z0-9-]{8,}|password\s*[:=]|token\s*:)",
     "possible secret: remove it from a file the model reads"),
]

def lint(text):
    lines = text.splitlines()
    found = []
    for n, line in enumerate(lines, 1):
        for pattern, advice in CHECKS:
            if re.search(pattern, line):
                found.append((n, advice))
    if len(lines) > 200:
        found.append((0, "%d lines: the memory guide suggests under 200" % len(lines)))
    if not re.search(r"(?i)\b(test|pytest|lint|typecheck|tsc)\b.*[`:]", text):
        found.append((0, "no test/lint command found: the most useful line is the check Claude can run"))
    return found

text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else SAMPLE
results = lint(text)
for n, advice in results:
    print(("line %d: " % n if n else "file:   ") + advice)
print("%d findings" % len(results))
```

Kết quả trong lần chạy này (macOS 26.5, Python 3.15.2):

```text
line 2: layout/stack: Claude reads the repo itself; cut it
line 3: emphasis: plain wording works; a rule that cannot bend belongs in a hook or deny rule
line 4: effort phrase: use /effort instead of prompt wording
line 5: hard rule as text: enforce it with permissions.deny or a hook
line 6: possible secret: remove it from a file the model reads
file:   no test/lint command found: the most useful line is the check Claude can run
6 findings
```

Soát tệp của bạn bằng `python3 lint.py CLAUDE.md`. Các mẫu tìm kiếm là kinh nghiệm của chúng tôi, không phải quy định của Anthropic, nên sẽ có báo động nhầm. Một dòng như "never push to main" có thể vẫn ổn nếu đã có deny rule ép kèm. Hãy coi mỗi kết quả là một câu hỏi, không phải mệnh lệnh.

## Cách xem token và ngữ cảnh đã dùng

Đây là phần nhiều người tìm nhất. Tất cả lấy từ [trang chi phí](https://code.claude.com/docs/en/costs) và [trang lệnh](https://code.claude.com/docs/en/commands).

- **`/usage`** (tên khác `/cost` và `/stats`). Khối Session hiện số token và chi phí ước tính bằng USD, tính ngay trên máy theo giá niêm yết. Tài liệu nói phần này dành cho người dùng API. Với gói Pro, Max, Ultra, Team, Enterprise, bạn thấy thêm thanh hạn mức của gói và bảng phân bổ theo skill, subagent, plugin, MCP server. Bấm `d` hoặc `w` để đổi giữa 24 giờ và 7 ngày. Số liệu về 0 khi `/clear` mở phiên mới.
- **Gợi ý trong `/usage`.** Mỗi dòng ứng với một hành vi chiếm từ 10% lượt dùng gần đây, như `CLAUDE.md` quá dài hay cache bị trượt nhiều. Con số phần trăm cho biết dòng đó liên quan bao nhiêu lượt dùng, không phải sửa xong tiết kiệm bao nhiêu.
- **`/context`**. Vẽ mức dùng ngữ cảnh hiện tại thành lưới màu, kèm gợi ý cho công cụ và tệp memory nặng. `/context all` giúp bạn xác nhận `CLAUDE.md` đã được nạp.
- **Con số cạnh vòng quay.** Số như `↓ 5.5k tokens` chỉ đếm đầu ra của lượt hiện tại, không gồm ngữ cảnh của bạn.
- **Status line.** Có thể cấu hình để luôn hiện mức dùng cửa sổ ngữ cảnh (`/statusline`).
- **`/insights`**. Tạo báo cáo HTML về cách bạn làm việc qua các phiên gần đây trên máy này. Lệnh này cũng tốn token.
- **Cấp tổ chức.** Người dùng API xem chi tiêu ở trang Cost trong Console; quản trị viên Team và Enterprise dùng báo cáo chi tiêu trong org analytics.

Có hai giới hạn. Số liệu theo gói là ước lượng từ lịch sử trên máy, nên lượt dùng ở máy khác hay trên claude.ai không được tính. Và con số USD là ước tính, không phải hóa đơn.

## Danh sách lệnh, đã đối chiếu tài liệu

Chúng tôi muốn kiểm tra từng lệnh bằng `claude --help`. Nhưng CLI không được cài trong sandbox nơi viết bài này:

```sh
command -v claude || echo "claude: not installed in this sandbox"
```

```text
claude: not installed in this sandbox
```

Vì vậy mỗi dòng dưới đây được đối chiếu với [CLI reference](https://code.claude.com/docs/en/cli-reference) và [trang lệnh](https://code.claude.com/docs/en/commands) chính thức ngày 2026-12-06. Hãy chạy `claude --help` trên máy bạn để xác nhận, vì mỗi phiên bản có thể khác.

| Lệnh | Tác dụng (theo tài liệu) |
| --- | --- |
| `claude -c` / `claude -r <tên>` | Tiếp tục hội thoại gần nhất ở thư mục này / mở lại một phiên theo ID hoặc tên |
| `claude -p "câu hỏi"` | Chạy một lần không có giao diện tương tác rồi thoát |
| `claude -n <tên>` | Đặt tên phiên để `claude --resume <tên>` tìm lại |
| `claude -w <tên>` | Bắt đầu trong một git worktree riêng |
| `claude doctor` | Chẩn đoán cài đặt và settings, chỉ đọc, ngoài phiên |
| `--max-turns`, `--max-budget-usd` | Giới hạn số lượt hoặc chi phí ước tính (chỉ ở chế độ print) |
| `--permission-mode`, `--model`, `--effort` | Mở phiên với chế độ quyền, mô hình hay mức effort đã chọn |
| `/clear [tên]` | Mở hội thoại mới với ngữ cảnh trống |
| `/compact [chỉ dẫn]` | Tóm tắt hội thoại để giải phóng ngữ cảnh, có thể nêu trọng tâm |
| `/rewind` | Quay mã và/hoặc hội thoại về một checkpoint |
| `/init`, `/memory` | Tạo `CLAUDE.md`; sửa tệp memory và auto memory |
| `/doctor`, `/doctor prompt-audit` | Kiểm tra thiết lập; soát chỉ dẫn cũ hoặc mâu thuẫn |
| `/model`, `/effort` | Đổi mô hình; đặt effort từ `low` đến `max` |
| `/permissions`, `/hooks`, `/mcp` | Quản lý quy tắc quyền, xem hook, quản lý MCP server |
| `/btw` | Hỏi một câu bên lề mà không thêm vào lịch sử |

## Đi sâu hơn: mặc định, chi phí và chạy không người trông

**Mặc định.** Theo tài liệu, phiên mới chạy Claude Opus 5.5 ở effort medium trên đa số gói, tự giao việc cho subagent khi thấy cần, và tự nén khi hội thoại dài ra. Tăng effort khi sửa lỗi trong mã bạn không viết hoặc test chập chờn. Giảm khi trao đổi nhanh qua lại. Tài liệu cảnh báo mức `max` hay nghĩ quá nhiều với việc thường.

**Vì sao phiên dài tốn hơn.** Mỗi yêu cầu gửi lại cả hội thoại, nên một phiên còn giữ ba việc cũ sẽ đọc lại chúng ở mọi lượt của việc thứ tư. Phần đọc lại được giảm giá khi [prompt cache](@guide:caching) còn ấm. Tài liệu ghi cache sống khoảng một giờ với gói thuê bao và năm phút với API key. `/clear` không tốn gì, còn `/compact` tự nó là một yêu cầu lớn. Cơ chế chi tiết có trong bài [cửa sổ ngữ cảnh](@guide:context).

**Giới hạn cứng hơn lời nói mạnh.** Nếu một dòng trong `CLAUDE.md` vẫn bị bỏ qua sau khi đã nhấn mạnh, tài liệu nói nó nên chuyển thành hook. Deny rule giữ hiệu lực ở mọi chế độ quyền, kể cả auto. Quy tắc khớp với lệnh gọi công cụ chứ không khớp ý định: chặn đọc `.env` không ngăn được một script tự mở tệp đó. Bật sandbox nếu cần giới hạn ở cấp hệ điều hành.

**Trước khi để Claude chạy một mình**, tài liệu đặt năm câu hỏi: nó có biết thế nào là xong, có tự kiểm tra được không, được đụng vào đâu, cái gì dừng nó, và ai duyệt kết quả. Ý kiến của chúng tôi: nếu câu thứ tư bạn không trả lời bằng một con số (`--max-turns 20`, một giới hạn chi tiêu), đừng để nó chạy qua đêm.

## Bẫy thường gặp và khi nào bài này không áp dụng

- **Chép mẹo cũ.** Lời khuyên từ thời mô hình trước có thể giờ chỉ phí token. Xem ngày của mọi mẹo, kể cả mẹo của chúng tôi.
- **Ép luật quá nhiều.** Tài liệu cảnh báo hook và deny rule nào cũng có lúc chặn nhầm. Có tới bốn mươi luật thì phần lớn chỉ là sở thích.
- **Tin chữ "xong".** Đòi lệnh đã chạy và kết quả. Checkpoint không theo dõi tệp chỉ bị lệnh Bash sửa, nên vẫn cần git.
- **Đọc `/usage` như hóa đơn.** Đó là ước tính trên máy. Trang gói hoặc Console mới là số chính thức.
- **Managed settings.** Ở công ty, chính sách của quản trị viên có thể ghi đè cài đặt của bạn, và auto mode có thể bị tắt. Khi đó một phần bài này không áp dụng.
- **Giao diện khác.** Ứng dụng desktop, web và IDE dùng chung lõi, nhưng vài lệnh khác nhau. Xem tài liệu cho giao diện bạn dùng.

## Câu hỏi thường gặp

### Xem token đã dùng trong Claude Code thế nào?

Gõ `/usage` (hoặc tên khác `/cost`). Người dùng API thấy token của phiên và chi phí ước tính. Người dùng gói thuê bao thấy thêm thanh hạn mức và bảng phân bổ cái gì tốn nhiều nhất. Dùng `/context` để xem thứ gì đang chiếm cửa sổ ngữ cảnh.

### Nên dùng /clear hay /compact?

Dùng `/clear` khi chuyển sang việc không liên quan; nó miễn phí. Dùng `/compact` kèm trọng tâm khi cần làm tiếp cùng việc nhưng lịch sử đã dài. Nhớ rằng nén hội thoại phải đọc lại toàn bộ.

### Viết IMPORTANT trong CLAUDE.md còn tác dụng không?

Tài liệu nói nhiều khả năng là không. Nếu một dòng bị bỏ qua, có thể tệp quá dài, hoặc luật đó cần hook hay deny rule.

### Gõ "think hard" bây giờ có tác dụng gì?

Đó là chữ bình thường trong prompt. Tài liệu nêu effort là nút điều khiển: `/effort high` cho cả phiên, hoặc `ultrathink` cho một lượt.

### Bài này có trùng với bài CLAUDE.md không?

Không. Bài [mổ xẻ CLAUDE.md](@guide:claude-md-project-setup) sửa một tệp từng dòng. Bài này nói về thói quen, lệnh và cách xem lượt dùng trong cả phiên. Giữ [cheat sheet miễn phí](@res:claude-code) cạnh terminal để tra nhanh.
