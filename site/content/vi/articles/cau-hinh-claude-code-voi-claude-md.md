---
id: claude-md-project-setup
title: Cấu hình Claude Code cho dự án với CLAUDE.md từng bước
description: Cấu hình Claude Code cho dự án với CLAUDE.md: tạo bằng /init, nên viết gì, giữ gọn dưới 200 dòng, import tệp và tách quy tắc để khỏi lặp lại mỗi phiên.
date: 2026-12-22
publish_at: 2026-12-22T01:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|cấu hình dự án
tagkeys: claude-code|claude-md|project-setup
flow: Chạy /init>Giữ lại điều cần thiết>Thêm lệnh và quy ước>Tách quy tắc riêng>Rà soát định kỳ
glance: CLAUDE.md là gì=Tệp ghi chú dự án Claude đọc mỗi phiên|Nên viết=Lệnh build, test, quy ước, kiến trúc|Giữ gọn=Mục tiêu dưới khoảng 200 dòng mỗi tệp
anchors: Cấu hình Claude Code cho dự án|CLAUDE.md là gì|tệp CLAUDE.md|cấu hình Claude Code|viết CLAUDE.md
sources: Claude Code - How Claude remembers your project|https://code.claude.com/docs/en/memory;;Claude Code - Hooks guide|https://code.claude.com/docs/en/hooks-guide;;Claude Code - Skills|https://code.claude.com/docs/en/skills;;Anthropic - Building effective agents|https://www.anthropic.com/engineering/building-effective-agents
related: claude-code, context, ai-agents-examples, mcp-server-tutorial
level: Trung cấp
verified: 2026-12-22
value: A decision table for what belongs in CLAUDE.md vs path-scoped rules vs skills vs hooks, plus a copy-paste protect-files hook that actually enforces what CLAUDE.md can only request.
---

Phiên thứ mười hai trong tuần, bạn Dũng lại gõ cùng một đoạn: "Dự án này dùng pnpm, không dùng npm. Chạy kiểm thử bằng lệnh này. Đừng sửa thư mục generated. Nhớ viết thông báo lỗi bằng tiếng Việt." Mỗi phiên Claude Code bắt đầu với một cửa sổ ngữ cảnh trống, nên những điều đó phải được nhắc lại. Rồi một đồng nghiệp chỉ cho Dũng một tệp có tên CLAUDE.md, và đoạn lặp đi lặp lại ấy chỉ còn phải viết đúng một lần.

Bài này hướng dẫn **cấu hình Claude Code cho dự án với CLAUDE.md**: tệp đó là gì, nằm ở đâu, nên viết gì và đừng viết gì, cách giữ nó gọn, và khi nào nên tách thành các quy tắc riêng. Nội dung dựa trên tài liệu chính thức của Claude Code; tính năng có thể đổi, nên hãy đối chiếu trang tài liệu hiện hành.

## CLAUDE.md là gì và vì sao nó hữu ích

Theo [tài liệu về cách Claude Code ghi nhớ dự án](https://code.claude.com/docs/en/memory), mỗi phiên làm việc bắt đầu với cửa sổ ngữ cảnh mới, và tệp CLAUDE.md là cách bạn trao cho Claude những chỉ dẫn bền vững qua các phiên. Có thêm cơ chế "auto memory", nơi Claude tự ghi lại những điều học được từ chỉnh sửa của bạn; hai thứ này khác nhau: CLAUDE.md do **bạn** viết, auto memory do **Claude** viết.

Một điểm cần hiểu đúng: CLAUDE.md là **ngữ cảnh**, không phải cấu hình cưỡng chế. Tài liệu nói rõ rằng Claude xem nội dung này như bối cảnh, còn nếu muốn chặn hẳn một hành động thì hãy dùng cơ chế khác như [hooks](https://code.claude.com/docs/en/hooks-guide). Chỉ dẫn càng cụ thể và ngắn gọn thì Claude càng tuân thủ ổn định. Nếu bạn chưa quen công cụ này, hãy đọc [Claude Code cho người mới](@guide:claude-code) trước, và để hiểu vì sao ngữ cảnh có giới hạn, xem bài [cửa sổ ngữ cảnh](@guide:context).

## Đặt tệp ở đâu?

Theo tài liệu, có ba vị trí chính, với phạm vi khác nhau:

| Loại | Vị trí | Dùng cho |
| --- | --- | --- |
| Người dùng | `~/.claude/CLAUDE.md` | Sở thích cá nhân áp dụng cho mọi dự án |
| Dự án | `./CLAUDE.md` hoặc `./.claude/CLAUDE.md` | Quy ước chung cả nhóm, chia sẻ qua kho mã |
| Cục bộ | `./CLAUDE.local.md` | Sở thích riêng của bạn trong dự án này, nên thêm vào `.gitignore` |

Claude Code nạp các tệp CLAUDE.md ở thư mục bạn đang làm việc và các thư mục cha phía trên khi khởi động; tệp trong thư mục con được nạp khi Claude đọc hoặc sửa tệp ở thư mục đó. Các tệp được nối lại với nhau chứ không ghi đè nhau, và nếu hai chỉ dẫn mâu thuẫn, Claude có thể chọn một cách tùy ý, nên hãy rà soát để loại bỏ chỉ dẫn cũ hoặc xung đột.

## Tạo tệp đầu tiên trong năm bước

Cách nhanh và ít lỗi nhất:

1. Mở Claude Code trong thư mục gốc của dự án.
2. Chạy lệnh `/init`. Theo tài liệu, Claude phân tích mã nguồn và tạo CLAUDE.md với lệnh build, hướng dẫn kiểm thử và quy ước nó phát hiện; nếu tệp đã có, nó gợi ý cải thiện thay vì ghi đè.
3. **Đọc từng dòng** và xóa những gì hiển nhiên hoặc sai.
4. Thêm những điều Claude không thể tự suy ra từ mã (xem phần tiếp theo).
5. Dùng thử vài phiên: chỗ nào Claude vẫn làm sai, hãy thêm đúng một dòng chỉ dẫn cụ thể.

Đừng cố viết bản hoàn hảo ngay từ đầu. Một CLAUDE.md tốt lớn lên từ những lần bạn phải sửa Claude.

## Nên viết gì trong CLAUDE.md?

Tài liệu gợi ý nội dung như lệnh build và kiểm thử, tiêu chuẩn mã, quyết định kiến trúc, quy ước đặt tên và quy trình thường dùng. Từ kinh nghiệm thực tế, bạn có thể chia như sau:

### Nên có

- **Lệnh cụ thể**: cách chạy dự án, kiểm thử, kiểm tra kiểu, định dạng mã. Ví dụ: "Chạy kiểm thử bằng `pnpm test`".
- **Quy ước không hiển nhiên**: "Thông báo cho người dùng viết bằng tiếng Việt, tên biến bằng tiếng Anh".
- **Cấu trúc dự án ở mức tổng quan**: thư mục nào chứa gì, thư mục nào không được sửa.
- **Quy trình làm việc**: "Trước khi báo hoàn thành, chạy kiểm thử và liệt kê tệp đã đổi".
- **Cạm bẫy đã gặp**: "Cổng 3000 do dịch vụ khác chiếm, dùng 3100".

### Không nên có

- Những điều Claude tự thấy khi đọc mã, như "ngôn ngữ chính là TypeScript".
- Văn bản dài mô tả mọi tệp: tốn ngữ cảnh mà ít giúp ích.
- Bí mật như khóa API hay mật khẩu. Đừng bao giờ ghi vào tệp được chia sẻ.
- Chỉ dẫn mơ hồ như "viết mã sạch". Hãy thay bằng điều kiểm chứng được: "Hàm không dài quá một màn hình; có kiểm thử cho mỗi hàm xuất ra ngoài".

Ví dụ một khung ngắn bạn có thể bắt đầu:

```
Dự án cửa hàng
Lệnh:
- Cài đặt: pnpm install
- Kiểm thử: pnpm test
Quy ước:
- Thông báo cho người dùng viết bằng tiếng Việt
- Không sửa thư mục generated/
Quy trình:
- Trước khi báo xong, chạy kiểm thử và tóm tắt tệp đã đổi
```

## Giữ gọn và tổ chức khi dự án lớn dần

Theo tài liệu, bạn nên đặt mục tiêu dưới khoảng 200 dòng cho mỗi tệp CLAUDE.md, vì tệp dài tốn nhiều ngữ cảnh hơn và làm giảm mức tuân thủ. Khi tệp phình ra, có ba cách xử lý.

1. **Import tệp khác** bằng cú pháp `@đường/dẫn`. Tài liệu lưu ý rằng import giúp bạn tổ chức nhưng không giảm chi phí ngữ cảnh, vì tệp được nạp cùng tệp import nó, và chuỗi import có độ sâu tối đa bốn bước.
2. **Tách thành quy tắc riêng** trong thư mục `.claude/rules/`, mỗi tệp một chủ đề, và có thể giới hạn theo đường dẫn để chỉ nạp khi Claude làm việc với các tệp phù hợp.
3. **Chuyển quy trình theo tình huống sang skills**, nạp khi cần thay vì mỗi phiên. Xem [tài liệu về skills](https://code.claude.com/docs/en/skills).

Nếu nhóm bạn dùng công cụ khác có tệp AGENTS.md, tài liệu mô tả cách Claude Code đọc hoặc import tệp này; hãy xem bảng trong trang chính thức vì hành vi phụ thuộc vào việc bạn đã có CLAUDE.md hay chưa.

## Rà soát định kỳ và liên hệ với bức tranh lớn

CLAUDE.md là tài liệu sống. Mỗi vài tuần, hãy đọc lại: dòng nào đã lỗi thời, dòng nào mâu thuẫn, dòng nào Claude luôn làm đúng dù không cần nhắc. Xóa bớt thường hiệu quả hơn thêm mới. Nếu bạn dùng Claude Code như một agent làm nhiều bước, hãy xem các ví dụ trong bài [AI agent là gì và ví dụ thực tế](@guide:ai-agents-examples), và khi muốn nối nó với dữ liệu hoặc công cụ ngoài, bài [hướng dẫn tạo MCP server](@guide:mcp-server-tutorial) là bước tiếp theo. Với những dự án có kho tri thức lớn, [RAG thực hành](@guide:rag-hands-on-tutorial) cho thấy một hướng khác để cung cấp thông tin mà không nhồi hết vào một tệp. Anthropic cũng khuyên, trong [bài về cách xây dựng agent hiệu quả](https://www.anthropic.com/engineering/building-effective-agents), nên giữ thiết kế đơn giản, một nguyên tắc rất hợp với việc viết CLAUDE.md ngắn gọn.

## Đi sâu: chọn đúng nơi cho từng chỉ dẫn

Một lỗi hay gặp là nhét mọi thứ vào CLAUDE.md. Hãy hỏi: chỉ dẫn này cần có mặt ở **mọi** phiên, chỉ ở **một số tệp**, chỉ khi **làm một việc cụ thể**, hay phải **được cưỡng chế**?

| Nhu cầu | Nơi đặt | Đánh đổi |
| --- | --- | --- |
| Luôn đúng, ngắn (lệnh build, quy ước chung) | CLAUDE.md | Nạp mỗi phiên, tốn ngữ cảnh |
| Chỉ đúng cho một loại tệp hoặc thư mục | `.claude/rules/` có `paths` | Chỉ nạp khi Claude đụng tới tệp khớp |
| Quy trình dài, chỉ dùng thỉnh thoảng | Skill | Nạp khi cần, phải đặt mô tả tốt |
| Tuyệt đối không được vi phạm | Hook `PreToolUse` hoặc quyền | Cần viết và kiểm thử script |

Ví dụ một quy tắc theo đường dẫn, lưu ở `.claude/rules/api.md` (đổi `src/api/**` cho khớp dự án của bạn):

```
---
paths:
  - "src/api/**"
---
# Quy tắc cho lớp API
- Mọi endpoint phải kiểm tra dữ liệu đầu vào trước khi xử lý.
- Lỗi trả về theo định dạng chung của dự án, không lộ chi tiết nội bộ.
```

Khi cần **chặn thật**, dùng hook. Đây là script theo mẫu trong [hướng dẫn hooks](https://code.claude.com/docs/en/hooks-guide), lưu ở `.claude/hooks/protect-files.sh` và chạy `chmod +x` cho nó:

```
#!/bin/bash
# Chặn Claude sửa các tệp nhạy cảm (mã thoát 2 = chặn)
INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')
for p in ".env" "package-lock.json" ".git/"; do   # sửa danh sách theo dự án
  if [[ "$FILE_PATH" == *"$p"* ]]; then
    echo "Blocked: $FILE_PATH khớp mẫu bảo vệ '$p'" >&2
    exit 2
  fi
done
exit 0
```

Đăng ký trong `.claude/settings.json`: một mục `PreToolUse` với `matcher` là `Edit|Write` và lệnh `"$CLAUDE_PROJECT_DIR"/.claude/hooks/protect-files.sh`. Lưu ý chính tài liệu cũng cảnh báo Claude vẫn có thể đổi tệp bằng lệnh shell, nên hãy bổ sung quy tắc từ chối trong `permissions.deny`.

Các lỗi thường gặp:

- **Chỉ dẫn mâu thuẫn** giữa CLAUDE.md gốc, tệp trong thư mục con và rules: Claude có thể chọn tùy ý.
- **Tệp phình thành "nhật ký"**: ghi cả lịch sử quyết định thay vì quy ước hiện hành.
- **Dùng import để "giảm" chi phí**: import không làm giảm ngữ cảnh nạp vào.
- **Ghi bí mật** vào tệp được commit.

Cách kiểm tra bạn đã viết đủ tốt: mở phiên mới, giao một việc điển hình mà không nhắc gì thêm, và xem Claude có theo đúng quy ước không. Chỗ nào sai thì sửa đúng một dòng.

**Khi lời khuyên này không áp dụng:** với dự án rất nhỏ hoặc việc làm một lần, chạy `/init` rồi dừng là đủ; viết quy tắc phân tầng chỉ đáng khi nhiều người cùng dùng hoặc tệp đã vượt khoảng 200 dòng. Hook cũng không thay thế phân quyền ở cấp hệ thống nếu bạn cần bảo mật nghiêm ngặt.

Để có sẵn một tờ tham khảo cạnh bàn làm việc, hãy tải [cheat sheet Claude Code](@res:claude-code) và đối chiếu với tệp CLAUDE.md đầu tiên của bạn.

## Tóm tắt nhanh

- CLAUDE.md là tệp chỉ dẫn do bạn viết, được nạp vào ngữ cảnh mỗi phiên, giúp khỏi lặp lại cùng một lời dặn.
- Có ba phạm vi: người dùng, dự án và cục bộ; `/init` giúp tạo bản đầu tiên.
- Viết lệnh cụ thể và quy ước không hiển nhiên; bỏ những gì Claude tự thấy trong mã; không ghi bí mật.
- Giữ dưới khoảng 200 dòng mỗi tệp; tách quy tắc sang `.claude/rules/` hoặc skills khi dự án lớn.
- CLAUDE.md là ngữ cảnh chứ không phải cưỡng chế; muốn chặn hành động hãy dùng hooks hoặc cấu hình quyền.

## Câu hỏi thường gặp

### CLAUDE.md là gì và nằm ở đâu?

Là tệp Markdown chứa chỉ dẫn cho Claude Code. Tệp dự án thường nằm ở `./CLAUDE.md` hoặc `./.claude/CLAUDE.md`, tệp cá nhân cho mọi dự án ở `~/.claude/CLAUDE.md`.

### Lệnh /init làm gì?

Lệnh này yêu cầu Claude phân tích dự án và tạo CLAUDE.md khởi đầu với các lệnh build, kiểm thử và quy ước phát hiện được. Nếu tệp đã tồn tại, nó đề xuất cải thiện thay vì ghi đè. Bạn vẫn cần đọc và chỉnh lại kết quả.

### CLAUDE.md nên dài bao nhiêu?

Tài liệu chính thức đề xuất dưới khoảng 200 dòng mỗi tệp. Tệp dài hơn tốn ngữ cảnh và có thể làm giảm mức tuân thủ, nên hãy tách bớt sang quy tắc riêng hoặc skills.

### Claude có luôn làm đúng mọi điều trong CLAUDE.md không?

Không đảm bảo. Nội dung được xem là ngữ cảnh chứ không phải quy tắc cưỡng chế. Chỉ dẫn càng cụ thể, ngắn gọn thì càng ổn định; hành động cần chặn tuyệt đối nên dùng hooks hoặc quyền.

### Có nên đưa CLAUDE.md vào kho mã chung không?

Tệp dự án được thiết kế để chia sẻ qua kiểm soát phiên bản nên thường nên có, miễn là không chứa bí mật. Sở thích cá nhân nên để trong CLAUDE.local.md và thêm vào `.gitignore`.
