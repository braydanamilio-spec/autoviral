---
id: claude-md-project-setup
title: Cấu hình CLAUDE.md trong Claude Code: hướng dẫn thực hành
description: Thiết lập CLAUDE.md trong Claude Code để công cụ nhớ quy tắc dự án ở mọi phiên. Tệp đặt ở đâu, nên viết gì và cần tránh gì.
date: 2027-01-05
publish_at: 2027-01-05T01:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|cấu hình dự án
tagkeys: claude-code|claude-md|project-setup
flow: Chạy /init>Cắt gọn bản nháp>Thêm quy tắc>Import tệp>Rà soát thường xuyên
glance: Hợp nhất cho=Chỉ dẫn dự án lặp lại|Nên hướng tới=Ngắn và cụ thể|Cần nhớ=Đây là ngữ cảnh, không phải cưỡng chế
anchors: CLAUDE.md|cấu hình CLAUDE.md trong Claude Code|tệp CLAUDE.md|cấu hình Claude Code cho dự án
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Trung cấp
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Mẫu CLAUDE.md gồm các quy tắc kiểm chứng được, một tệp quy tắc theo đường dẫn, và bảng quyết định điều gì đặt trong CLAUDE.md, trong rules hay trong quyền và hook, kèm một bài thử để chứng minh tệp thực sự được làm theo.
---

Tài liệu Claude Code khuyên giữ mỗi tệp CLAUDE.md dưới khoảng 200 dòng, vì tệp dài tốn nhiều ngữ cảnh hơn và có thể làm giảm mức tuân thủ chỉ dẫn ([tài liệu về memory](https://code.claude.com/docs/en/memory)). Phần lớn tệp vượt ngưỡng đó không hỏng vì một lỗi lớn. Chúng hỏng vì hàng chục dòng nhỏ, dòng nào nhìn qua cũng có lý.

Vì vậy, thay vì viết thêm một bài tổng quan, bài này phân tích một tệp cụ thể. Bên dưới là một tệp giống thực tế, gắn nhãn **ví dụ** (chúng tôi tự viết cho bài này, không lấy từ dự án thật). Chúng tôi phân tích từng dòng, rồi đưa ra bản đã sửa. Nếu bạn mới dùng công cụ này, hãy đọc [Claude Code cho người mới](@guide:claude-code) và [trang tổng quan](https://code.claude.com/docs/en/overview) chính thức trước.

## Ví dụ: một tệp CLAUDE.md nhìn ổn nhưng không ổn

```markdown
# My App
This is a web app. It uses TypeScript and React and a Node backend.
We love clean code. Write good code and be careful.
The project has these files: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 more lines)
Always use tabs. Never use tabs. (see style guide)
Tests: npm test
The db password is hunter2 for staging.
Please don't touch the generated folder, it is really important!!!
For auth, see the long essay below.
(180 lines of pasted auth design essay)
```

Không dòng nào có ý xấu. Mỗi dòng đều do ai đó thêm vào với lý do chính đáng. Giờ đến phần phân tích.

## Từng dòng: sai ở đâu và vì sao

| Dòng trong ví dụ | Vấn đề | Tác hại |
| --- | --- | --- |
| "It uses TypeScript and React and a Node backend." | Claude đọc được điều này từ mã | Tốn ngữ cảnh, không thêm thông tin |
| "Write good code and be careful." | Không kiểm chứng được | Không ai, kể cả Claude, biết đã làm theo hay chưa |
| Danh sách mọi tệp | Lặp lại những gì kho mã đã có | Nhanh lỗi thời; tài liệu nói bước cắt gọn của `/doctor` loại bỏ cấu trúc thư mục và những nội dung khác Claude tự suy ra được từ kho mã |
| "Always use tabs. Never use tabs." | Mâu thuẫn | Tài liệu cảnh báo Claude có thể chọn bên nào cũng được |
| "db password is hunter2" | Bí mật nằm trong tệp được commit | Lọt vào hệ thống quản lý phiên bản; hãy dùng biến môi trường hoặc quy tắc quyền |
| "Please don't touch the generated folder!!!" | Quy tắc cứng viết bằng chữ | Tài liệu coi CLAUDE.md là ngữ cảnh, không phải cưỡng chế |
| "(180 lines of essay)" | Giải thích dài nằm ngay trong tệp | Đẩy tệp vượt mốc 200 dòng; hãy liên kết hoặc import |

Hai điều trong tài liệu giải thích gần hết bảng trên. Thứ nhất, CLAUDE.md là **ngữ cảnh, không phải cấu hình cưỡng chế**; với hành động tuyệt đối không được xảy ra, tài liệu chỉ sang hook và quyền. Thứ hai, **cụ thể và ngắn gọn thì hiệu quả nhất**: chỉ dẫn càng chính xác thì càng được tuân thủ ổn định. Bài [cửa sổ ngữ cảnh](@guide:context) cho thấy vì sao mỗi dòng thừa đều có giá, và [bài về token](@guide:tokens) giải thích vì sao cái giá đó lặp lại ở mọi phiên.

### Sau khi sửa

```markdown
# <Project name>
<!-- Maintainer note: block-level HTML comments are stripped before loading, so they cost no context -->

## Commands
- Install: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Rules
- Run tests and lint before saying a task is done.
- Do not edit `<src/generated/>`; regenerate with `<npm run codegen>`.
- Ask before adding a new dependency.
- Use TypeScript strict mode; API handlers live in `src/api/`.

## More detail
@docs/architecture.md
```

Mỗi dòng còn lại hoặc kiểm chứng được ("đã chạy kiểm thử chưa?"), hoặc là điều Claude không thể tự đoán, hoặc trỏ sang một tệp dài hơn. Hãy thay phần trong dấu ngoặc nhọn, rồi xóa mọi dòng bạn không kiểm chứng được.

Import không phải lối thoát miễn phí. Cú pháp `@path/to/file` nạp tệp được import vào ngữ cảnh cùng với tệp gọi nó, nên như tài liệu nói rõ, import giúp sắp xếp gọn gàng chứ không giảm chi phí ngữ cảnh. Nếu chỉ muốn nhắc tên một đường dẫn, hãy bọc nó trong dấu backtick.

### Mỗi dòng đã sửa nên nằm ở đâu

Vài dòng trong ví dụ thật ra đặt sai chỗ. Bảng sau dựa theo tài liệu về memory.

| Bạn muốn... | Dùng | Vì sao |
| --- | --- | --- |
| Chia sẻ lệnh và quy ước với nhóm | `CLAUDE.md` của dự án (`./CLAUDE.md` hoặc `./.claude/CLAUDE.md`) | Nạp mỗi phiên, có phiên bản trong git |
| Giữ sở thích cá nhân cho mọi dự án | `~/.claude/CLAUDE.md` | Áp dụng ở mọi nơi |
| Giữ URL sandbox hoặc dữ liệu thử riêng của bạn | `CLAUDE.local.md`, đưa vào gitignore | Riêng tư, nạp giống CLAUDE.md |
| Đặt chuẩn chung cho cả công ty | Một tệp chính sách được quản lý | Do bộ phận IT thiết lập |
| Áp dụng quy tắc cho một số tệp | `.claude/rules/*.md` có trường `paths` | Chỉ nạp khi Claude đụng tới tệp khớp mẫu |
| Bảo đảm một điều không bao giờ xảy ra | Quy tắc quyền hoặc hook | Do client cưỡng chế, không dựa vào phán đoán của mô hình |

Tệp ở thư mục làm việc và các thư mục cha được nạp khi khởi động phiên, còn tệp ở thư mục con được nạp khi cần. Các tệp được ghép lại với nhau chứ không ghi đè nhau, nên tệp ở thư mục cha, tệp người dùng và tệp ở thư mục con có thể mâu thuẫn mà không ai hay biết.

Một quy tắc theo đường dẫn, lưu ở `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Every endpoint validates input and returns the standard error shape.
```

Còn đây là quy tắc quyền thay cho "please don't touch it!!!". Quy tắc này chặn việc đọc một tệp bí mật; hãy xem phần quyền trong tài liệu chính thức, mở từ [trang tổng quan](https://code.claude.com/docs/en/overview), để biết cú pháp hiện hành trước khi dựa vào nó.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Làm trên tệp của bạn

1. Mở dự án trong terminal và khởi động Claude Code.
2. Chạy `/init`. Theo tài liệu, lệnh này phân tích kho mã rồi soạn danh sách lệnh và quy ước; nếu đã có CLAUDE.md, nó gợi ý cải thiện thay vì ghi đè.
3. Áp dụng bảng phân tích ở trên vào bản nháp: xóa điều hiển nhiên, giải quyết mâu thuẫn, gỡ bí mật.
4. Thêm những điều Claude không tự đoán được: thói quen của nhóm, bẫy ẩn, những chỗ cố ý làm khác thường.
5. Kiểm tra. Mở phiên mới, hỏi "Bạn biết những lệnh nào cho dự án này?". Rồi giao một việc đáng lẽ kích hoạt một quy tắc, ví dụ sửa thư mục generated, và xem Claude từ chối hay hỏi lại. Nếu quy tắc bị bỏ qua, hãy viết lại ngắn và cụ thể hơn trước khi thêm chữ nhấn mạnh.
6. Commit tệp; ghi chú riêng để trong tệp local và thêm tệp đó vào `.gitignore`.

Để tệp luôn gọn và đúng: khi bạn phải nhắc Claude hai lần về cùng một việc, hãy thêm một dòng; mỗi tháng xóa các quy tắc không còn đúng; mở `/memory` để quản lý cài đặt memory. CLAUDE.md cũng khác với auto memory: CLAUDE.md do bạn viết, auto memory là những gì Claude tự học được. Hãy kết hợp tệp này với thói quen viết prompt tốt trong bài [viết prompt tốt hơn](@guide:prompts) và [hướng dẫn prompt engineering](@guide:prompt-engineering-guide).

## Đi sâu hơn: agent, AGENTS.md và giới hạn

Claude Code có thể hoạt động như một agent: đọc tệp, chạy lệnh và dùng các công cụ được kết nối. Bài [xây dựng agent hiệu quả](https://www.anthropic.com/research/building-effective-agents) của Anthropic khuyên dùng chỉ dẫn rõ ràng và giới hạn hợp lý, đúng là điều một tệp ghi chú dự án mang lại. Muốn mở rộng phạm vi công cụ chạm tới được, hãy đọc về [Model Context Protocol](https://modelcontextprotocol.io) và [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial) của chúng tôi; các agent nhỏ trong thực tế có ở bài [AI agent: ví dụ thực tế](@guide:ai-agents-examples). Nếu kho mã của bạn đã có `AGENTS.md`, tài liệu cho biết Claude có thể đọc tệp đó khi chưa có CLAUDE.md, và CLAUDE.md có thể import nó để tránh lặp quy tắc. Chi tiết phụ thuộc vào phiên bản, nên hãy xem tài liệu.

**Khi nào lời khuyên này không áp dụng.** Với script chạy một lần hay thư mục làm thử rồi bỏ, tệp ghi chú là thừa; chỉ cần nói rõ việc cần làm. Tệp ghi chú không bao giờ thay thế kiểm thử, review mã hay phân quyền cho bất cứ việc gì rủi ro.

Muốn có sẵn một tờ tra cứu nhanh khi dọn tệp? Hãy tải [cheat sheet Claude Code](@res:claude-code) miễn phí và đặt các lệnh cùng bước thiết lập ngay cạnh terminal.

## Những điều cần nhớ

- CLAUDE.md lưu các chỉ dẫn mà Claude đọc lúc bắt đầu mỗi phiên.
- Chạy `/init` để tạo bản nháp, rồi cắt gọn và thêm những điều không hiển nhiên.
- Giữ tệp ngắn và cụ thể, hướng tới dưới khoảng 200 dòng.
- Tệp định hướng hành vi chứ không cưỡng chế; dùng hook hoặc quyền cho quy tắc cứng.
- Dùng tệp người dùng, tệp dự án và tệp local cho các phạm vi khác nhau, và không để bí mật trong đó.
- Rà soát tệp thường xuyên để bỏ các quy tắc lỗi thời hoặc mâu thuẫn.

## Câu hỏi thường gặp

### CLAUDE.md trong Claude Code là gì?

Là tệp Markdown chứa chỉ dẫn mà Claude Code đọc lúc bắt đầu mỗi phiên, để bạn không phải nhắc lại quy tắc, lệnh và quy ước của dự án. Tệp có thể tồn tại ở cấp dự án, người dùng, local và tổ chức.

### Nên đặt tệp CLAUDE.md ở đâu?

Với tệp dùng chung cho dự án, đặt ở `./CLAUDE.md` hoặc `./.claude/CLAUDE.md` tại thư mục gốc rồi commit. Với sở thích cá nhân cho mọi dự án, dùng `~/.claude/CLAUDE.md`. Với ghi chú riêng cho từng dự án, dùng tệp local và thêm nó vào `.gitignore`.

### Tệp CLAUDE.md nên dài bao nhiêu?

Tài liệu chính thức đề xuất dưới khoảng 200 dòng mỗi tệp, vì tệp dài hơn tốn nhiều ngữ cảnh và có thể làm giảm mức tuân thủ chỉ dẫn. Hãy chuyển các chi tiết ít khi cần sang quy tắc theo đường dẫn hoặc tệp được liên kết.

### Claude có luôn làm theo CLAUDE.md không?

Không có gì bảo đảm. Tệp được xem là ngữ cảnh chứ không phải cấu hình cưỡng chế, nên chỉ dẫn cụ thể, ngắn gọn là hiệu quả nhất. Với hành động tuyệt đối không được xảy ra, hãy dùng quyền hoặc hook thay vì dựa vào chữ.

### Có thể tạo CLAUDE.md tự động không?

Có. Chạy `/init` để Claude phân tích kho mã và soạn một tệp khởi đầu với các lệnh và quy ước nó tìm thấy. Hãy đọc và sửa bản nháp đó, vì nó không thể biết những quy tắc bất thành văn của nhóm bạn.
