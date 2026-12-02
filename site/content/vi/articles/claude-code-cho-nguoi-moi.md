---
id: claude-code
title: Claude Code cho người mới: hướng dẫn buổi đầu tiên
description: Claude Code là gì, cách cài đặt và bắt đầu, các lệnh và thói quen quan trọng nhất, cùng cách giữ an toàn khi nó chỉnh sửa tệp của bạn.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
value: A copy-paste CLAUDE.md template, a deny-rule settings snippet for secrets, and a safe first-session runbook with failure modes.
verified: 2026-12-02
---

Claude Code là trợ lý lập trình của Anthropic chạy ngay trong terminal của bạn. Khác với cửa sổ chat nơi bạn phải sao chép mã qua lại, nó có thể **đọc dự án của bạn, sửa tệp, chạy lệnh và kiểm thử**, rồi giải thích những gì đã làm, đồng thời xin phép bạn trước các hành động quan trọng. Bài viết này gồm những gì bạn cần cho một buổi làm việc đầu tiên bình tĩnh và hiệu quả. Tính năng và lệnh luôn thay đổi, nên hãy coi tài liệu chính thức là nguồn đáng tin cậy nhất, còn bài này là tấm bản đồ.

## Claude Code là gì và không phải là gì

Claude Code là một [AI agent](@guide:agents) chuyên cho công việc phần mềm. Bạn mô tả mục tiêu bằng ngôn ngữ thường ngày, và nó tự quyết định mở tệp nào, sửa gì và chạy lệnh nào, lặp lại cho đến khi cho rằng việc đã xong.

Nó làm tốt những việc như:

- giải thích một codebase xa lạ
- sửa lỗi khi bạn mô tả triệu chứng
- thêm một tính năng nhỏ hoặc viết kiểm thử
- refactor lặp đi lặp lại trên nhiều tệp
- soạn nháp thông điệp commit và tài liệu

Nó **không** đảm bảo mã luôn đúng. Hãy đối xử với kết quả của nó như sản phẩm của một đồng nghiệp junior làm rất nhanh: hữu ích, thường đúng, và luôn đáng để xem lại.

## Trước khi bắt đầu

Bạn sẽ cần:

1. **Một máy tính có terminal** (macOS, Linux, hoặc Windows với cách thiết lập được hỗ trợ).
2. **Một thư mục dự án**, tốt nhất được quản lý bằng Git, để mọi thay đổi đều dễ xem lại và hoàn tác.
3. **Tài khoản Anthropic hoặc quyền truy cập tương thích** có bao gồm Claude Code. Các gói, giới hạn và tùy chọn được hỗ trợ có thể thay đổi, nên hãy xem tài liệu hiện hành để biết có những gì.

Dùng Git là tấm lưới an toàn tốt nhất. Hãy commit trước khi bắt đầu, và bạn luôn có thể so sánh hoặc khôi phục.

## Cài đặt và khởi động

Cách cài đặt được ghi trên các trang Claude Code chính thức của Anthropic và đã thay đổi theo thời gian, với những lựa chọn như trình cài đặt gốc hoặc gói npm. Hãy làm theo [trang tổng quan chính thức](https://code.claude.com/docs/en/overview) thay vì chép lệnh từ một bài blog (tại ngày kiểm tra 2026-12-02, trang này liệt kê trình cài đặt gốc, Homebrew và WinGet). Sau khi cài xong, cách bắt đầu cơ bản là:

```
cd duong/dan/den/du-an-cua-ban
claude
```

Lần chạy đầu tiên sẽ hướng dẫn bạn đăng nhập. Sau đó bạn thấy một dấu nhắc để gõ yêu cầu bằng ngôn ngữ bình thường.

## Buổi làm việc đầu tiên, từng bước

### 1. Nhờ nó giải thích dự án

Hãy bắt đầu với thao tác chỉ đọc. Thử: "Hãy cho tôi tổng quan về dự án này: nó làm gì, được tổ chức ra sao và chạy như thế nào." Việc này cho bạn thấy cách Claude Code đọc tệp và liệu nó có hiểu codebase của bạn không.

### 2. Chạy `/init`

Lệnh `/init` phân tích dự án và tạo một tệp tên **CLAUDE.md**. Đây là bộ chỉ dẫn thường trực của dự án: cách build và kiểm thử, quy ước viết mã, các thư mục quan trọng, và những quy tắc như "không bao giờ sửa tệp được sinh tự động". Claude Code đọc tệp này ở đầu các phiên, nên nó hoạt động như ghi chú lâu dài. Hãy xem lại và chỉnh sửa. Ghi chú ngắn mà chính xác tốt hơn ghi chú dài: [tài liệu về bộ nhớ](https://code.claude.com/docs/en/memory) khuyên giữ mỗi tệp CLAUDE.md dưới khoảng 200 dòng vì tệp dài tốn ngữ cảnh và làm giảm mức tuân thủ.

### 3. Thực hiện một thay đổi nhỏ

Nhờ một việc ít rủi ro: "Thêm unit test cho hàm phân tích ngày tháng" hoặc "Đổi tên biến này trong toàn dự án." Hãy quan sát nó đề xuất gì.

### 4. Xem kỹ các yêu cầu cấp quyền

Claude Code hỏi trước khi sửa tệp hoặc chạy lệnh (trừ một số lệnh chỉ đọc có sẵn), trừ khi bạn đã cho phép sẵn; chi tiết trong [tài liệu phân quyền](https://code.claude.com/docs/en/permissions). Hãy đọc từng yêu cầu. Bạn có thể đồng ý một lần, đồng ý cho cả phiên, hoặc từ chối và giải thích điều bạn muốn. Hãy đặc biệt cẩn thận với các lệnh xóa, cài gói, thay đổi cài đặt hệ thống hoặc truy cập mạng.

### 5. Tự kiểm tra kết quả

Chạy kiểm thử. Đọc thay đổi bằng `git diff`. Nhờ Claude giải thích những gì bạn chưa hiểu. Nếu thay đổi sai, hãy nói cụ thể sai ở đâu.

## Những lệnh nên học trước

Lệnh được gõ với dấu gạch chéo ở đầu. Danh sách chính xác thay đổi giữa các phiên bản, nên hãy gõ `/help` để xem phiên bản của bạn có gì. Những lệnh sau thường hữu ích:

| Lệnh | Dùng để làm gì |
| --- | --- |
| `/help` | Hiển thị các lệnh hiện có |
| `/init` | Tạo CLAUDE.md khởi đầu cho dự án |
| `/clear` | Xóa cuộc trò chuyện để bắt đầu việc mới từ đầu |
| `/compact` | Tóm tắt cuộc trò chuyện để giải phóng dung lượng |
| `/model` | Chọn mô hình sử dụng |

Terminal của bạn cũng có thể cho phép chuyển sang **chế độ lập kế hoạch** (plan mode), trong đó Claude đề xuất kế hoạch và chờ bạn duyệt trước khi thay đổi bất cứ thứ gì. Chế độ này rất tốt cho các việc lớn. Hãy xem tài liệu để biết phím tắt và cách hoạt động hiện hành.

## Những prompt hiệu quả

Mọi điều trong [hướng dẫn viết prompt](@guide:prompts) đều áp dụng được. Với mã, hãy thêm:

- **Mục tiêu và triệu chứng**: "Đăng nhập báo lỗi 500 khi email có dấu cộng."
- **Cách xác minh**: "Chạy các kiểm thử trong `tests/auth` sau khi sửa."
- **Ranh giới**: "Không đổi API công khai" hoặc "Chỉ động vào các tệp trong `src/billing`."
- **Tệp tham chiếu**: nêu tên các tệp liên quan để nó không phải tìm mò.

Với việc lớn, hãy yêu cầu lập kế hoạch trước: "Đề xuất kế hoạch kèm các tệp bạn sẽ sửa. Chưa chỉnh sửa gì cả."

## Quản lý ngữ cảnh và chi phí

Claude Code làm việc trong một [cửa sổ ngữ cảnh](@guide:context), và các phiên dài sẽ lấp đầy nó bằng nội dung tệp, kết quả lệnh và các tin nhắn trước. Mức sử dụng cũng được tính bằng [token](@guide:tokens) trên gói của bạn hoặc hóa đơn API. Những thói quen hữu ích:

- Dùng `/clear` khi chuyển sang một việc không liên quan.
- Dùng `/compact` khi một việc dài vẫn đang tiếp diễn nhưng lịch sử đã cồng kềnh.
- Giữ CLAUDE.md ngắn gọn vì nó được nạp thường xuyên. Các hệ thống đằng sau những công cụ này dựa vào [prompt caching](@guide:caching) để giữ chi phí cho ngữ cảnh lặp lại ở mức chấp nhận được, nên ghi chú dự án ổn định sẽ có lợi.
- Yêu cầu làm việc tập trung vào những tệp cụ thể thay vì "cải thiện mọi thứ".

## Checklist an toàn

- Làm việc trong kho Git và commit trước các thay đổi lớn.
- Đừng lưu bí mật như khóa API trong tệp mà công cụ có thể đọc, trừ khi bạn thấy chấp nhận được. Hãy dùng biến môi trường và trình quản lý bí mật, rồi thêm các tệp bí mật vào danh sách bỏ qua.
- Đọc lệnh trước khi duyệt, đặc biệt là những lệnh có `rm`, `sudo`, `curl | sh` hoặc cài gói.
- Thử các thí nghiệm rủi ro trên một nhánh riêng hoặc một bản sao dùng xong bỏ của dự án.
- Cẩn thận khi công cụ đọc nội dung không đáng tin, như issue hoặc trang web, vì chúng có thể chứa văn bản cố điều khiển nó (xem prompt injection trong [OWASP Top 10 cho LLM](https://genai.owasp.org/llm-top-10/)).
- Xem lại mọi diff trước khi commit hoặc triển khai.

## Những lỗi thường gặp của người mới

1. **Yêu cầu quá nhiều cùng lúc.** Hãy chia việc thành các bước nhỏ, kiểm thử được.
2. **Bỏ qua CLAUDE.md.** Không có ghi chú, bạn sẽ lặp lại cùng chỉ dẫn mỗi phiên.
3. **Duyệt hết mà không đọc.** Các yêu cầu cấp quyền chính là điểm kiểm soát của bạn.
4. **Không chạy kiểm thử.** Trợ lý có thể nói là đã chạy được. Hãy tự xác minh.
5. **Không bao giờ bắt đầu lại.** Các phiên dài và rối dễ trôi dạt. Hãy xóa và nêu lại mục tiêu.

## Đi sâu hơn

Claude Code là một [AI agent](@guide:agents) nên mọi rủi ro agent đều áp dụng. Bài này dành cho buổi đầu; để tối ưu ghi chú dự án, xem [thiết lập CLAUDE.md](@guide:claude-md-project-setup).

**1. Mẫu CLAUDE.md ngắn (thay phần trong dấu `< >` bằng thông tin thật của bạn).**

```
# Dự án: <tên>
## Lệnh
- Cài đặt: <lệnh cài>
- Kiểm thử: <lệnh test>   # luôn chạy sau khi sửa
## Quy ước
- <ngôn ngữ/định dạng, ví dụ: dùng 2 dấu cách thụt lề>
- Không sửa tệp sinh tự động trong <thư mục>
## Ranh giới
- Không đổi API công khai nếu chưa hỏi
```

**2. Chặn đọc tệp bí mật bằng quy tắc từ chối.** Trong `.claude/settings.json` của dự án:

```
{
  "permissions": {
    "deny": ["Read(./.env)", "Read(./secrets/**)"]
  }
}
```

Cú pháp quy tắc `Read(...)` được mô tả trong [tài liệu phân quyền](https://code.claude.com/docs/en/permissions); phiên bản mới có thể đổi, hãy kiểm tra tài liệu hiện hành. Một quy tắc từ chối chỉ chặn công cụ đọc tệp của Claude, không thay thế việc không để bí mật trong kho mã.

**3. Quy trình 10 phút cho buổi đầu.** (1) `git status` sạch, tạo nhánh mới. (2) Hỏi tổng quan dự án, chỉ đọc. (3) Chạy `/init`, rút gọn kết quả. (4) Giao một việc nhỏ kèm lệnh kiểm thử. (5) Đọc `git diff`, chạy test. Cách xác minh thành công: test qua và diff chỉ chứa các tệp bạn mong đợi.

**Các kiểu hỏng thường gặp:** CLAUDE.md quá dài khiến chỉ dẫn bị bỏ sót; phiên quá dài làm lạc mục tiêu (hãy `/clear`); duyệt hàng loạt mà không đọc; để agent đọc nội dung web không đáng tin khi đang có quyền chạy lệnh.

**Khi lời khuyên này không áp dụng.** Nếu tổ chức của bạn có chính sách quản lý riêng hoặc dùng giao diện khác (IDE, ứng dụng desktop), tên lệnh và phân quyền có thể khác. Với dự án thử nghiệm dùng một lần trong thư mục cô lập, quy trình nhẹ hơn là chấp nhận được.

## Những điểm cần nhớ

- Claude Code là một agent trong terminal, đọc, sửa và chạy mã với sự cho phép của bạn.
- Dùng Git, bắt đầu với thao tác chỉ đọc, chạy `/init` và làm thay đổi nhỏ trước.
- Học `/help`, `/clear`, `/compact`, `/model`, và thử chế độ lập kế hoạch cho việc lớn hơn.
- Ngữ cảnh và token là ngân sách. Hãy giữ các phiên tập trung.
- Luôn tự xem lại diff và kết quả kiểm thử.

Hãy tải cheat-sheet miễn phí bên dưới để có những điều cốt lõi ngay cạnh terminal.

**Nguồn (đã kiểm tra 2026-12-02)**

- [Claude Code: Overview](https://code.claude.com/docs/en/overview)
- [Claude Code: How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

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
