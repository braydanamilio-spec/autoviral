---
id: claude-md-project-setup
title: Phân tích một tệp CLAUDE.md: sửa từng dòng
description: Cấu hình Claude Code cho dự án với CLAUDE.md: tạo bằng /init, nên viết gì, giữ gọn dưới 200 dòng, import tệp và tách quy tắc để khỏi lặp lại mỗi phiên.
date: 2027-01-05
publish_at: 2027-01-05T01:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|cấu hình dự án
tagkeys: claude-code|claude-md|project-setup
flow: Chạy /init>Giữ lại điều cần thiết>Thêm lệnh và quy ước>Tách quy tắc riêng>Rà soát định kỳ
glance: CLAUDE.md là gì=Tệp ghi chú dự án Claude đọc mỗi phiên|Nên viết=Lệnh build, test, quy ước, kiến trúc|Giữ gọn=Mục tiêu dưới khoảng 200 dòng mỗi tệp
anchors: Cấu hình Claude Code cho dự án|CLAUDE.md là gì|tệp CLAUDE.md|cấu hình Claude Code|viết CLAUDE.md
sources: Claude Code - How Claude remembers your project|https://code.claude.com/docs/en/memory;;Claude Code - Hooks guide|https://code.claude.com/docs/en/hooks-guide;;Claude Code - Skills|https://code.claude.com/docs/en/skills;;Anthropic - Building effective agents|https://www.anthropic.com/engineering/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, ai-agents-examples, mcp-server-tutorial
level: Trung cấp
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Bảng giúp quyết định điều gì nên đặt trong CLAUDE.md, quy tắc theo đường dẫn, skill hay hook, kèm một hook bảo vệ tệp chép về dùng ngay, chặn thật điều mà CLAUDE.md chỉ có thể dặn.
---

Tài liệu Claude Code khuyên giữ mỗi tệp CLAUDE.md dưới khoảng 200 dòng, vì tệp dài tốn nhiều ngữ cảnh hơn và làm giảm mức tuân thủ chỉ dẫn ([tài liệu về memory](https://code.claude.com/docs/en/memory)). Phần lớn tệp vượt ngưỡng đó không hỏng vì một lỗi lớn. Chúng hỏng vì hàng chục dòng nhỏ, dòng nào nhìn qua cũng có lý.

Vì vậy, thay vì viết thêm một bài tổng quan, bài này mổ xẻ một tệp cụ thể. Bên dưới là một tệp giống thực tế, gắn nhãn **ví dụ** (chúng tôi tự viết cho bài này, không lấy từ dự án thật). Chúng tôi phân tích từng dòng, rồi đưa ra bản đã sửa. Nếu bạn mới dùng công cụ, hãy đọc [Claude Code cho người mới](@guide:claude-code) trước. Bài này giúp bạn **cấu hình Claude Code cho dự án bằng CLAUDE.md** theo cách kiểm chứng được. Tính năng có thể thay đổi, nên hãy đối chiếu với tài liệu hiện hành.

## Ví dụ: một tệp nhìn ổn nhưng không ổn

```markdown
# Cửa hàng ABC
Đây là ứng dụng web. Dùng TypeScript, React và backend Node.
Hãy viết mã sạch. Viết code tốt và cẩn thận.
Dự án có các tệp: src/index.ts, src/app.tsx, src/api/users.ts, ... (thêm 40 dòng)
Luôn dùng tab. Không bao giờ dùng tab. (xem hướng dẫn phong cách)
Kiểm thử: npm test
Mật khẩu db staging là hunter2.
Xin đừng đụng vào thư mục generated, nó rất quan trọng!!!
Về xác thực, xem bài luận bên dưới.
(180 dòng bài luận thiết kế xác thực dán nguyên văn)
```

Không dòng nào có ý xấu. Mỗi dòng đều do ai đó thêm vào với lý do chính đáng. Giờ đến phần phân tích.

## Từng dòng: sai ở đâu và vì sao

| Dòng trong ví dụ | Vấn đề | Tác hại |
| --- | --- | --- |
| "Dùng TypeScript, React và backend Node." | Claude đọc được điều này từ mã | Tốn ngữ cảnh, không thêm thông tin |
| "Viết code tốt và cẩn thận." | Không kiểm chứng được | Không ai, kể cả Claude, biết đã làm theo hay chưa |
| Danh sách mọi tệp | Lặp lại những gì kho mã đã có | Nhanh lỗi thời; tài liệu nói bước cắt gọn của `/doctor` loại bỏ cấu trúc thư mục và những nội dung khác mà Claude tự suy ra được từ kho mã |
| "Luôn dùng tab. Không bao giờ dùng tab." | Mâu thuẫn | Tài liệu cảnh báo Claude có thể chọn bên nào cũng được |
| "Mật khẩu db là hunter2" | Bí mật nằm trong tệp được commit | Lọt vào lịch sử Git; hãy dùng biến môi trường hoặc quy tắc quyền |
| "Xin đừng đụng vào thư mục generated!!!" | Quy tắc cứng viết bằng chữ | Tài liệu coi CLAUDE.md là ngữ cảnh, không phải cưỡng chế |
| "(180 dòng bài luận)" | Giải thích dài nằm ngay trong tệp | Đẩy tệp vượt mốc 200 dòng; hãy liên kết hoặc import |

Hai điều trong tài liệu giải thích gần hết bảng trên. Thứ nhất, CLAUDE.md là **ngữ cảnh, không phải cấu hình cưỡng chế**; với hành động tuyệt đối không được xảy ra, tài liệu chỉ sang [hooks](https://code.claude.com/docs/en/hooks-guide) và quyền. Thứ hai, **cụ thể và ngắn gọn thì hiệu quả nhất**: chỉ dẫn càng chính xác thì càng được tuân thủ ổn định. Bài [cửa sổ ngữ cảnh](@guide:context) cho thấy vì sao mỗi dòng thừa đều có giá.

### Sau khi sửa

```markdown
# <Tên dự án>
<!-- Ghi chú cho người bảo trì: chú thích HTML cấp khối bị gỡ trước khi nạp, nên không tốn ngữ cảnh -->

## Lệnh
- Cài đặt: `<npm ci>`   Kiểm thử: `<npm test>`   Lint: `<npm run lint>`

## Quy tắc
- Chạy kiểm thử và lint trước khi báo xong việc.
- Không sửa `<src/generated/>`; tạo lại bằng `<npm run codegen>`.
- Hỏi trước khi thêm thư viện mới.
- Thông báo cho người dùng viết bằng tiếng Việt; tên biến bằng tiếng Anh.
- Dùng TypeScript chế độ strict; xử lý API nằm ở `src/api/`.

## Chi tiết thêm
@docs/architecture.md
```

Mỗi dòng còn lại hoặc kiểm chứng được ("đã chạy kiểm thử chưa?"), hoặc là điều Claude không thể tự đoán, hoặc trỏ sang một tệp dài hơn. Hãy thay phần trong dấu ngoặc nhọn, rồi xóa mọi dòng bạn không kiểm chứng được.

Import không phải lối thoát miễn phí. Cú pháp `@đường/dẫn` khiến tệp được import nạp vào ngữ cảnh cùng với tệp gọi nó. Tài liệu nói rõ import giúp sắp xếp gọn gàng chứ không giảm chi phí ngữ cảnh, và chuỗi import sâu tối đa bốn cấp. Nếu chỉ muốn nhắc tên một đường dẫn, hãy bọc nó trong dấu backtick.

## Mỗi dòng nên nằm ở đâu

Vài dòng trong ví dụ thật ra đặt sai chỗ. Bảng sau dựa theo tài liệu memory và [hooks](https://code.claude.com/docs/en/hooks-guide).

| Bạn muốn | Dùng | Đánh đổi |
| --- | --- | --- |
| Chia sẻ lệnh và quy ước với nhóm | `./CLAUDE.md` hoặc `./.claude/CLAUDE.md` | Nạp mỗi phiên, tốn ngữ cảnh, có lịch sử trong git |
| Sở thích cá nhân cho mọi dự án | `~/.claude/CLAUDE.md` | Áp dụng ở mọi nơi |
| Ghi chú riêng của bạn trong dự án này | `./CLAUDE.local.md`, đưa vào `.gitignore` | Riêng tư, nạp giống CLAUDE.md |
| Quy tắc chỉ áp dụng cho một số tệp | `.claude/rules/*.md` có trường `paths` | Chỉ nạp khi Claude đụng tới tệp khớp mẫu |
| Quy trình dài, thỉnh thoảng mới cần | Skill ([tài liệu skills](https://code.claude.com/docs/en/skills)) | Nạp khi cần, phải viết mô tả tốt |
| Tuyệt đối không được xảy ra | Hook `PreToolUse` hoặc `permissions.deny` | Phải viết và kiểm thử script |

Tệp ở thư mục làm việc và các thư mục cha được nạp khi khởi động phiên. Tệp ở thư mục con chỉ được nạp khi Claude đọc hoặc sửa tệp trong thư mục đó. Các tệp được ghép lại với nhau chứ không ghi đè nhau, nên tệp ở thư mục cha, tệp người dùng và tệp ở thư mục con có thể mâu thuẫn mà không ai hay biết.

Một quy tắc theo đường dẫn, lưu ở `.claude/rules/api.md` (đổi `src/api/**` cho khớp dự án):

```markdown
---
paths:
  - "src/api/**"
---
- Mọi endpoint phải kiểm tra dữ liệu đầu vào và trả lỗi theo định dạng chung.
```

Còn đây là thứ thay cho "xin đừng đụng vào!!!": một hook chặn thật sự, theo mẫu trong hướng dẫn hooks, lưu ở `.claude/hooks/protect-files.sh` rồi chạy `chmod +x`:

```bash
#!/bin/bash
# Mã thoát 2 = chặn hành động
INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')
for p in ".env" "package-lock.json" ".git/" "src/generated/"; do   # sửa theo dự án
  if [[ "$FILE_PATH" == *"$p"* ]]; then
    echo "Blocked: $FILE_PATH khớp mẫu bảo vệ '$p'" >&2
    exit 2
  fi
done
exit 0
```

Đăng ký trong `.claude/settings.json`: một mục `PreToolUse` với `matcher` là `Edit|Write` và lệnh `"$CLAUDE_PROJECT_DIR"/.claude/hooks/protect-files.sh`. Chính tài liệu cũng lưu ý Claude vẫn có thể sửa tệp bằng lệnh shell, nên hãy thêm quy tắc từ chối trong `permissions.deny`. Cú pháp hiện hành có trong phần quyền của tài liệu chính thức.

## Làm trên tệp của bạn

1. Mở dự án trong terminal và khởi động Claude Code.
2. Chạy `/init`. Theo tài liệu, Claude sẽ phân tích mã nguồn rồi soạn danh sách lệnh và quy ước. Nếu đã có CLAUDE.md, Claude gợi ý cải thiện thay vì ghi đè.
3. Áp dụng bảng phân tích ở trên vào bản nháp: xóa điều hiển nhiên, giải quyết mâu thuẫn, gỡ bí mật.
4. Thêm những điều Claude không tự đoán được: thói quen của nhóm, bẫy ẩn, những chỗ cố ý làm khác thường.
5. Kiểm tra. Mở phiên mới, hỏi "Bạn biết những lệnh nào cho dự án này?". Rồi giao một việc đáng lẽ kích hoạt một quy tắc, ví dụ sửa thư mục generated, và xem Claude từ chối hay hỏi lại. Nếu quy tắc bị bỏ qua, hãy viết lại ngắn và cụ thể hơn trước khi nghĩ đến việc thêm chữ nhấn mạnh.
6. Commit tệp; ghi chú riêng để trong tệp cục bộ và thêm vào `.gitignore`.

Để tệp luôn gọn và đúng: khi bạn phải nhắc Claude hai lần về cùng một việc, hãy thêm một dòng; mỗi tháng xóa các quy tắc không còn đúng. CLAUDE.md khác với auto memory: CLAUDE.md do bạn viết, auto memory do Claude tự ghi lại. Hãy kết hợp tệp này với thói quen viết yêu cầu tốt trong bài [viết prompt tốt hơn](@guide:prompts).

## Đi sâu hơn: agent, giới hạn và khi nào không cần

Claude Code hoạt động như một agent: đọc tệp, chạy lệnh, dùng các công cụ được kết nối. Trong [bài về xây dựng agent hiệu quả](https://www.anthropic.com/engineering/building-effective-agents), Anthropic khuyên giữ thiết kế đơn giản, và một tệp ghi chú ngắn đúng với tinh thần đó. Muốn nối Claude với dữ liệu hoặc công cụ ngoài, đọc [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial); các agent nhỏ trong thực tế có ở bài [AI agent: ví dụ thực tế](@guide:ai-agents-examples). Với kho tri thức lớn, [RAG thực hành](@guide:rag-hands-on-tutorial) là một hướng khác để cung cấp thông tin mà không phải nhồi hết vào một tệp. Nếu kho mã của bạn đã có tệp AGENTS.md, tài liệu mô tả cách Claude Code đọc hoặc import tệp đó. Cách xử lý phụ thuộc vào việc đã có CLAUDE.md hay chưa và vào phiên bản, nên hãy xem bảng trong trang chính thức.

Các lỗi thường gặp khi tệp lớn dần: chỉ dẫn mâu thuẫn giữa tệp gốc, tệp ở thư mục con và các tệp rules; tệp phình thành một cuốn "nhật ký" ghi cả lịch sử quyết định thay vì quy ước hiện hành; dùng import với hy vọng giảm chi phí.

**Khi nào lời khuyên này không áp dụng.** Với script chạy một lần hay thư mục làm thử rồi bỏ, tệp ghi chú là thừa; chỉ cần nói rõ việc cần làm. Với dự án rất nhỏ, chạy `/init` rồi dừng là đủ; chia quy tắc thành nhiều tầng chỉ đáng công khi nhiều người cùng dùng hoặc tệp đã vượt khoảng 200 dòng. Tệp ghi chú không bao giờ thay thế kiểm thử, review mã hay phân quyền cho việc rủi ro, và hook cũng không thay thế phân quyền ở cấp hệ thống nếu bạn cần bảo mật nghiêm ngặt.

Muốn có sẵn một tờ tra cứu nhanh khi dọn tệp? Hãy tải [cheat sheet Claude Code](@res:claude-code) miễn phí và đặt nó cạnh terminal.

## Những điều cần nhớ

- CLAUDE.md là tệp chỉ dẫn do bạn viết, được nạp vào ngữ cảnh mỗi phiên; `/init` giúp tạo bản đầu tiên.
- Giữ dưới khoảng 200 dòng; mỗi dòng phải kiểm chứng được hoặc là điều Claude không thể tự đoán.
- Gỡ bí mật, mâu thuẫn và những gì Claude tự đọc được từ mã.
- Tách quy tắc sang `.claude/rules/` hoặc skills khi dự án lớn; import không giảm chi phí ngữ cảnh.
- CLAUDE.md chỉ là ngữ cảnh; muốn chặn thật hãy dùng hooks hoặc `permissions.deny`.

## Câu hỏi thường gặp

### CLAUDE.md là gì và nằm ở đâu?

Là tệp Markdown chứa chỉ dẫn cho Claude Code. Tệp dự án thường nằm ở `./CLAUDE.md` hoặc `./.claude/CLAUDE.md`, tệp cá nhân cho mọi dự án ở `~/.claude/CLAUDE.md`.

### Lệnh /init làm gì?

Lệnh này yêu cầu Claude phân tích dự án và tạo CLAUDE.md khởi đầu với các lệnh build, kiểm thử và quy ước phát hiện được. Nếu tệp đã tồn tại, nó đề xuất cải thiện thay vì ghi đè. Bạn vẫn cần đọc và chỉnh lại kết quả.

### CLAUDE.md nên dài bao nhiêu?

Tài liệu chính thức đề xuất dưới khoảng 200 dòng mỗi tệp. Tệp dài hơn tốn ngữ cảnh và có thể làm giảm mức tuân thủ, nên hãy tách bớt sang quy tắc riêng hoặc skills.

### Claude có luôn làm đúng mọi điều trong CLAUDE.md không?

Không có gì bảo đảm. Nội dung tệp được xem là ngữ cảnh chứ không phải quy tắc bắt buộc. Chỉ dẫn càng cụ thể, ngắn gọn thì càng ổn định; hành động cần chặn tuyệt đối nên dùng hooks hoặc quyền.

### Có nên đưa CLAUDE.md vào kho mã chung không?

Thường là nên. Tệp dự án được thiết kế để chia sẻ qua hệ thống quản lý phiên bản, miễn là không chứa bí mật. Sở thích cá nhân nên để trong CLAUDE.local.md và thêm vào `.gitignore`.
