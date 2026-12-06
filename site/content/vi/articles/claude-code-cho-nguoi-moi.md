---
id: claude-code
title: Claude Code: dự án nhỏ cho buổi làm việc đầu tiên
description: Dự án nhỏ khoảng 45 phút đưa bạn từ cài đặt đến một thay đổi đã kiểm thử và tự xem lại với Claude Code, kèm các cột mốc, phân quyền và phần xử lý khi lỗi.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
value: Mẫu CLAUDE.md chép dùng ngay, đoạn cấu hình quy tắc deny bảo vệ bí mật, và quy trình chạy an toàn cho phiên đầu tiên kèm các kiểu lỗi.
verified: 2026-12-02
format: mini-project
opening: generic-you-situation
---

Bạn đang mở một cửa sổ terminal trước một thư mục mã nguồn mà bạn mới hiểu một nửa. Bạn nghe nói có trợ lý lập trình đọc được cả dự án, sửa tệp và chạy kiểm thử thay mình, và bạn muốn thử mà không đặt công sức của mình vào rủi ro. Dự án nhỏ này dành cho đúng khoảnh khắc đó. Trong khoảng 45 phút, bạn sẽ cài Claude Code, để nó giải thích một dự án, thêm một thay đổi nhỏ có kiểm thử và tự xem lại kết quả. Tính năng và lệnh luôn thay đổi, nên hãy coi tài liệu chính thức là nguồn đáng tin nhất, còn bài này là tấm bản đồ.

**Bạn sẽ làm ra:** một thay đổi nhỏ đã kiểm thử trong một kho Git dùng thử, cùng một CLAUDE.md ngắn và hai quy tắc phân quyền.

**Thời gian:** 30 đến 60 phút. **Bạn cần:** một terminal (macOS, Linux, hoặc Windows với cách thiết lập được hỗ trợ), Git và một tài khoản có bao gồm Claude Code. Theo [trang quickstart](https://code.claude.com/docs/en/quickstart), đó là gói trả phí Claude (Pro, Max, Ultra, Team hoặc Enterprise), tài khoản Claude Console hoặc một nhà cung cấp đám mây được hỗ trợ. Gói và giới hạn có thể đổi, hãy xem trang hiện hành.

## Từng cột mốc một

### Cột mốc 0: dựng chỗ thử an toàn (5 phút)

Dùng một dự án nhỏ mà bạn không tiếc nếu hỏng: bản sao của một dự án phụ, hoặc thư mục mới với một hàm và một kiểm thử. Đặt nó dưới Git và commit, để mọi thay đổi đều dễ xem lại và hoàn tác.

```
git status          # kỳ vọng: nothing to commit, working tree clean
git switch -c claude-trial
```

**Kết quả mong đợi:** cây làm việc sạch trên một nhánh mới. Nếu `git status` báo có thay đổi, hãy commit hoặc stash trước.

### Cột mốc 1: cài đặt và khởi động (10 phút)

Tại ngày 2026-12-02, [quickstart](https://code.claude.com/docs/en/quickstart) khuyến nghị trình cài đặt gốc cho macOS, Linux và WSL (`curl -fsSL https://claude.ai/install.sh | bash`), cùng Homebrew, WinGet và các biến thể cho Windows. Lệnh thay đổi theo thời gian, hãy đối chiếu trang đó trước khi chép. Lưu ý `curl | bash` chạy một script từ xa, nếu quy định của bạn đòi hỏi thì hãy đọc script trước.

```
claude --version
cd duong/dan/den/du-an-cua-ban
claude
```

**Kết quả mong đợi:** in ra số phiên bản; lần chạy đầu hướng dẫn bạn đăng nhập, rồi hiện dấu nhắc để gõ yêu cầu bằng ngôn ngữ bình thường.

### Cột mốc 2: tham quan chỉ đọc (5 phút)

Hãy hỏi: "Cho tôi tổng quan về dự án này: nó làm gì, được tổ chức ra sao và chạy như thế nào." Bạn đang kiểm tra xem nó có hiểu mã nguồn của dự án không, đồng thời xem nó đọc tệp thế nào. Không có gì trên đĩa được thay đổi.

**Kết quả mong đợi:** một bản tóm tắt dễ hiểu. Chạy `git status` để chắc cây vẫn sạch.

### Cột mốc 3: tạo CLAUDE.md (5 phút)

Chạy `/init`. Lệnh này phân tích dự án và viết một tệp **CLAUDE.md** gồm lệnh build, kiểm thử, quy ước và các thư mục quan trọng. Hãy mở ra và cắt phần sai hoặc mơ hồ. [Tài liệu về bộ nhớ](https://code.claude.com/docs/en/memory) của Anthropic nói tệp này được nạp như ngữ cảnh chứ không phải quy tắc bắt buộc, và khuyên giữ mỗi tệp dưới khoảng 200 dòng. Một bản khởi đầu (phần trong ngoặc vuông là chỗ bạn thay bằng thông tin thật):

```markdown
# Ghi chú dự án
## Lệnh
- Kiểm thử: [lệnh test của bạn]
- Lint: [lệnh lint của bạn]
## Quy tắc
- Không sửa [thư mục sinh tự động]/
- Hỏi trước khi thêm thư viện phụ thuộc
```

**Kết quả mong đợi:** một CLAUDE.md ngắn ở thư mục gốc, có một lệnh thật sự chạy được kiểm thử của bạn.

### Cột mốc 4: một thay đổi nhỏ, có kế hoạch (10 phút)

Chọn việc ít rủi ro: "Thêm unit test cho hàm phân tích ngày tháng." Bắt đầu bằng yêu cầu lập kế hoạch: "Đề xuất kế hoạch kèm các tệp bạn sẽ sửa. Chưa chỉnh sửa gì cả." Terminal của bạn có thể có chế độ lập kế hoạch, trong đó Claude đề xuất rồi chờ duyệt; theo quickstart, nhấn `Shift+Tab` để chuyển giữa các chế độ phân quyền. Sau đó mới duyệt.

Một prompt tốt có bốn phần: mục tiêu và triệu chứng ("Đăng nhập báo lỗi 500 khi email có dấu cộng"), cách xác minh ("Chạy các kiểm thử trong `tests/auth`"), ranh giới ("Chỉ động vào các tệp trong `src/billing`") và tên các tệp liên quan. Xem thêm [hướng dẫn viết prompt](@guide:prompts).

Với mỗi yêu cầu cấp quyền, hãy đọc kỹ. Bạn có thể đồng ý một lần, đồng ý cho cả phiên, hoặc từ chối và nói điều bạn muốn. Đặc biệt cẩn thận với lệnh xóa, cài gói, đổi cài đặt hệ thống hoặc truy cập mạng.

**Kết quả mong đợi:** một kế hoạch bạn hiểu, rồi một diff nhỏ chỉ chạm các tệp bạn dự kiến.

### Cột mốc 5: tự xác minh (5 phút)

```
git diff
[lệnh test của bạn]
```

Đọc diff. Tự chạy kiểm thử thay vì tin câu "kiểm thử đã qua". Nhờ Claude giải thích chỗ bạn chưa hiểu. Nếu sai, nói cụ thể sai ở đâu.

**Kết quả mong đợi:** kiểm thử qua trong terminal của chính bạn và bạn giải thích được từng dòng đã đổi. Sau đó `git commit` trên nhánh thử.

### Cột mốc 6: chốt hai quy tắc (5 phút)

[Tài liệu phân quyền](https://code.claude.com/docs/en/permissions) mô tả quy tắc allow, ask và deny, được xét theo thứ tự deny, ask, allow, nên deny luôn thắng. Ví dụ theo cú pháp của chính tài liệu (vị trí tệp và khóa có thể đổi, hãy kiểm tra):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Đặt dấu `*` sau lệnh con: tài liệu cảnh báo `Bash(git * main)` cũng khớp cả những tùy chọn git bạn không định cho phép.

**Kết quả mong đợi:** lệnh thường ngày không còn hỏi, trong khi push và đọc `.env` vẫn bị chặn.

## Không chạy được? Cách xử lý nhanh

- **Không tìm thấy lệnh `claude` sau khi cài.** Mở terminal mới để đường dẫn được cập nhật, rồi kiểm tra lại `claude --version` theo quickstart.
- **Nó sửa nhiều tệp hơn bạn yêu cầu.** Từ chối, nhắc lại ranh giới ("chỉ động vào `src/billing`") và yêu cầu kế hoạch trước.
- **Nó nói kiểm thử đã qua nhưng bạn chạy thì hỏng.** Tin terminal của bạn. Dán lỗi lại và nhờ sửa.
- **Câu trả lời lạc hướng dần trong phiên dài.** Dùng `/clear` cho việc mới hoặc `/compact` để tóm tắt việc dài, theo thói quen về [cửa sổ ngữ cảnh](@guide:context).
- **Yêu cầu cấp quyền không dứt.** Đừng vì thế mà đặt quy tắc quá rộng như `Bash(git *)`: nó cho phép mọi lệnh con của git.

## Đi sâu hơn: bộ nhớ, chi phí và giới hạn

Claude Code làm việc trong một cửa sổ ngữ cảnh mà các phiên dài lấp đầy bằng nội dung tệp và kết quả lệnh, và mức dùng được tính bằng [token](@guide:tokens) trên gói hoặc hóa đơn API của bạn. Hãy giữ CLAUDE.md gọn vì nó được nạp thường xuyên; các hệ thống phía sau những công cụ này dựa vào [prompt caching](@guide:caching) để giữ chi phí ngữ cảnh lặp lại ở mức chấp nhận được. Tài liệu nói mỗi phiên bắt đầu với một cửa sổ ngữ cảnh mới, nên quy tắc lâu dài phải nằm trong CLAUDE.md chứ không phải trong cuộc chat. Claude Code là một [AI agent](@guide:agents) chuyên cho phần mềm; muốn đi hết chuyện CLAUDE.md, xem [thiết lập CLAUDE.md](@guide:claude-md-project-setup), còn để nối công cụ ngoài, xem [bài về MCP](@guide:mcp).

**Thói quen an toàn:** đừng để bí mật trong tệp mà công cụ đọc được; dùng biến môi trường và danh sách bỏ qua. Cẩn thận với nội dung không đáng tin như issue hoặc trang web, vì chúng có thể chứa văn bản tìm cách điều khiển công cụ. Thử nghiệm rủi ro trên một nhánh riêng.

**Khi nào lời khuyên này không áp dụng.** Nếu bạn không dùng terminal, Claude Code cũng có trong ứng dụng desktop, web và các tích hợp IDE, nơi các bước sẽ khác. Nếu nhóm của bạn có cài đặt được quản lý tập trung, quy tắc của quản trị viên có thể ghi đè quy tắc của bạn. Hãy đối xử với kết quả như việc của một đồng nghiệp mới vào nghề nhưng làm rất nhanh: hữu ích, thường đúng, luôn đáng xem lại.

Hãy tải [cheat sheet miễn phí](@res:claude-code) để luôn có những điều cốt lõi ngay cạnh terminal.

## Những điều cần nhớ

- Làm trên một nhánh Git, bắt đầu chỉ đọc, chạy `/init`, rồi mới thực hiện một thay đổi nhỏ.
- Yêu cầu kế hoạch trước khi sửa và đọc mọi yêu cầu cấp quyền.
- Xác minh bằng `git diff` và lần chạy kiểm thử của chính bạn.
- Quy tắc deny thắng; đừng đặt quy tắc allow quá rộng chỉ để đỡ bị hỏi.
- Giữ phiên tập trung: `/clear` giữa các việc, `/compact` cho việc dài.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Claude Code: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code: How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

## Câu hỏi thường gặp

### Tôi có cần biết lập trình để dùng Claude Code không?

Có kiến thức cơ bản sẽ giúp ích rất nhiều, vì bạn phải đánh giá được thay đổi có đúng và an toàn không. Người mới có thể dùng nó để học bằng cách nhờ giải thích, nhưng nên giữ thay đổi nhỏ và luôn xem lại.

### Claude Code có miễn phí không?

Việc truy cập phụ thuộc vào các gói và giá API hiện hành của Anthropic, vốn có thể thay đổi. Hãy xem trang chính thức để biết những gì được bao gồm và các giới hạn sử dụng.

### Claude Code có thể làm hỏng dự án của tôi không?

Nó có thể mắc lỗi như mọi công cụ khác. Kiểm soát phiên bản, các yêu cầu cấp quyền và việc chạy kiểm thử là lớp bảo vệ của bạn. Hãy commit trước các thay đổi lớn để có thể hoàn tác.

### CLAUDE.md là gì?

Một tệp văn bản thuần trong dự án chứa chỉ dẫn và ghi chú cho Claude Code, chẳng hạn cách chạy kiểm thử và quy ước cần theo. Bạn có thể sửa nó như mọi tài liệu khác.

### Nó khác chatbot viết mã ở chỗ nào?

Chatbot đưa cho bạn văn bản để sao chép. Claude Code hoạt động bên trong dự án của bạn: đọc tệp, chỉnh sửa, chạy lệnh và kiểm tra kết quả theo vòng lặp, đồng thời xin phép trong suốt quá trình.
