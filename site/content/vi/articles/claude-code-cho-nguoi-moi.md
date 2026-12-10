---
id: claude-code
title: Claude Code: dự án nhỏ cho buổi làm việc đầu tiên
description: Dự án nhỏ dưới một giờ đưa bạn từ cài đặt đến một thay đổi đã kiểm thử và tự xem lại với Claude Code, kèm các cột mốc, phân quyền và phần xử lý khi lỗi.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
format: mini-project
opening: generic-you-situation
value: Bài tập chia tiền có đáp án kiểm tra được (kèm một bản sửa giả qua được ví dụ), mẫu CLAUDE.md, quy tắc phân quyền và những lệnh mà quy tắc đó không chặn.
verified: 2026-12-04
updated: 2026-12-10
code_test: run
sources: Claude Code: Quickstart|https://code.claude.com/docs/en/quickstart;;Claude Code: Memory (CLAUDE.md)|https://code.claude.com/docs/en/memory;;Claude Code: Configure permissions|https://code.claude.com/docs/en/permissions;;Claude Code: Commands|https://code.claude.com/docs/en/commands
ai_review: 3a4153bc4ef8b63a 2026-12-05 AI reviewer (not the author)
auto_published: 2026-12-10
---

Bạn đang mở một cửa sổ terminal trước một thư mục mã nguồn mà bạn mới hiểu một nửa. Bạn nghe nói có trợ lý lập trình đọc được cả dự án, sửa tệp và chạy kiểm thử thay mình, và bạn muốn thử mà không đặt công sức của mình vào rủi ro. Dự án nhỏ này dành cho đúng khoảnh khắc đó. Trong khoảng 30 đến 60 phút, bạn sẽ cài Claude Code, để nó giải thích một dự án, thêm một thay đổi nhỏ có kiểm thử và tự xem lại kết quả. Tính năng và lệnh luôn thay đổi, nên hãy coi tài liệu chính thức là nguồn đáng tin nhất, còn bài này là tấm bản đồ.

**Bạn sẽ làm ra:** một thay đổi nhỏ đã kiểm thử trong một kho Git dùng thử, cùng một CLAUDE.md ngắn và hai quy tắc phân quyền.

**Thời gian:** 30 đến 60 phút. **Bạn cần:** một terminal (macOS, Linux, hoặc Windows với cách thiết lập được hỗ trợ), Git và một tài khoản có bao gồm Claude Code. Theo [trang quickstart](https://code.claude.com/docs/en/quickstart), đó là gói đăng ký Claude (Pro, Max, Ultra, Team hoặc Enterprise), tài khoản Claude Console hoặc một nhà cung cấp đám mây được hỗ trợ. Gói và giới hạn có thể đổi, hãy xem trang hiện hành.

## Từng cột mốc một

### Cột mốc 0: dựng chỗ thử an toàn (5 phút)

Dùng một dự án nhỏ mà bạn không tiếc nếu hỏng: bản sao của một dự án phụ, hoặc thư mục mới với một hàm và một kiểm thử. Đặt nó dưới Git và commit, để mọi thay đổi đều dễ xem lại và hoàn tác.

```
git status          # kỳ vọng: nothing to commit, working tree clean
git switch -c claude-trial
```

**Kết quả mong đợi:** cây làm việc sạch trên một nhánh mới. Nếu `git status` báo có thay đổi, hãy commit hoặc stash trước.

### Cột mốc 1: cài đặt và khởi động (10 phút)

Tại ngày 2026-12-04, [quickstart](https://code.claude.com/docs/en/quickstart) khuyến nghị trình cài đặt gốc cho macOS, Linux và WSL (`curl -fsSL https://claude.ai/install.sh | bash`), cùng Homebrew, WinGet và các biến thể cho Windows. Lệnh thay đổi theo thời gian, hãy đối chiếu trang đó trước khi chép. Lưu ý `curl | bash` chạy một script từ xa, nếu quy định của bạn đòi hỏi thì hãy đọc script trước.

```
claude --version
cd duong/dan/den/du-an-cua-ban
claude
```

**Kết quả mong đợi:** in ra số phiên bản; lần chạy đầu hướng dẫn bạn đăng nhập, rồi hiện dấu nhắc để gõ yêu cầu bằng ngôn ngữ bình thường.

### Cột mốc 2: tham quan chỉ đọc (5 phút)

Hãy hỏi: "Cho tôi tổng quan về dự án này: nó làm gì, được tổ chức ra sao và chạy như thế nào." Bạn đang kiểm tra xem nó có hiểu codebase không, đồng thời xem nó đọc tệp thế nào. Không có gì trên đĩa được thay đổi.

**Kết quả mong đợi:** một bản tóm tắt dễ hiểu. Chạy `git status` để chắc cây vẫn sạch.

### Cột mốc 3: tạo CLAUDE.md (5 phút)

Chạy `/init`. Lệnh này phân tích dự án và viết một tệp **CLAUDE.md** gồm lệnh build, kiểm thử, quy ước và các thư mục quan trọng. Hãy mở ra và cắt phần sai hoặc mơ hồ. [Tài liệu về bộ nhớ](https://code.claude.com/docs/en/memory) của Anthropic nói tệp này được coi là ngữ cảnh chứ không phải cưỡng chế, và khuyên giữ mỗi tệp dưới khoảng 200 dòng. Dáng khởi đầu (phần trong ngoặc vuông là chỗ giữ chỗ):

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

Với mỗi yêu cầu cấp quyền, hãy đọc kỹ. Bạn có thể đồng ý một lần, đồng ý và bảo đừng hỏi lại, hoặc từ chối và nói điều bạn muốn. Cẩn thận với lựa chọn "đừng hỏi lại": theo [tài liệu phân quyền](https://code.claude.com/docs/en/permissions), với việc sửa tệp nó có hiệu lực đến hết phiên, còn với lệnh Bash nó được lưu lâu dài cho kho mã đó. Đặc biệt cẩn thận với lệnh xóa, cài gói, đổi cài đặt hệ thống hoặc truy cập mạng.

**Kết quả mong đợi:** một kế hoạch bạn hiểu, rồi một diff nhỏ chỉ chạm các tệp bạn dự kiến.

### Cột mốc 5: tự xác minh (5 phút)

```
git diff
[lệnh test của bạn]
```

Đọc diff. Tự chạy kiểm thử thay vì tin câu "test đã qua". Nhờ Claude giải thích chỗ bạn chưa hiểu. Nếu sai, nói cụ thể sai ở đâu.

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

**Kết quả mong đợi:** lệnh thường ngày không còn hỏi; `git push origin main` và việc đọc `.env` bằng công cụ đọc tệp bị chặn.

**Đừng coi đây là tường lửa.** Tài liệu phân quyền nói quy tắc Bash so khớp văn bản lệnh: `Bash(git push *)` không chặn `git -C . push origin main`. Quy tắc `Read` cũng không ngăn được một script Python hay Node tự mở tệp. Muốn chặn ở mức hệ điều hành, tài liệu hướng tới sandbox.

## Bài tập có đáp án: bắt một bản sửa "cho qua"

Chưa có dự án để thử? Dùng bài này. Hàm chia một số tiền (số nguyên đồng) cho nhiều người đang làm thất thoát tiền lẻ: 100 chia 3 ra ba phần 33. Hãy lưu `chia_v1` vào tệp, commit, rồi yêu cầu Claude Code:

```
Hàm chia_v1 phải trả về mỗi người một phần, tổng bằng số tiền gốc, các phần lệch nhau tối đa 1.
Viết kiểm thử cho nhiều tổng và nhiều số người, không viết riêng cho từng ví dụ. Chỉ sửa tệp này.
```

Đoạn dưới đây chúng tôi đã chạy. Cả ba phiên bản đều viết tay, **không phải đầu ra của Claude**: bản gốc, một bản "sửa" chỉ đắp cho ví dụ, và một bản đúng.

```python
def chia_v1(tong, nguoi):            # bản gốc, có lỗi
    return [round(tong / nguoi)] * nguoi

def chia_v2(tong, nguoi):            # "sửa" chỉ để qua ví dụ
    if (tong, nguoi) == (100, 3):
        return [34, 33, 33]
    return [round(tong / nguoi)] * nguoi

def chia_v3(tong, nguoi):            # sửa đúng
    phan, du = divmod(tong, nguoi)
    return [phan + 1] * du + [phan] * (nguoi - du)

def dung(ham, tong, nguoi):
    kq = ham(tong, nguoi)
    return len(kq) == nguoi and sum(kq) == tong and max(kq) - min(kq) <= 1

for ten, ham in [("v1", chia_v1), ("v2", chia_v2), ("v3", chia_v3)]:
    vi_du = dung(ham, 100, 4) and dung(ham, 100, 3)
    sai = sum(not dung(ham, t, n) for t in range(501) for n in range(1, 13))
    print(ten, "| 2 ví dụ:", "đạt" if vi_du else "trượt", "| trường hợp sai:", sai, "/", 501 * 12)
```

```
v1 | 2 ví dụ: trượt | trường hợp sai: 4452 / 6012
v2 | 2 ví dụ: đạt | trường hợp sai: 4451 / 6012
v3 | 2 ví dụ: đạt | trường hợp sai: 0 / 6012
```

Bài học nằm ở dòng `v2`: nó đạt cả hai ví dụ mà vẫn sai ở rất nhiều đầu vào. Nếu bạn chỉ đưa ví dụ rồi hỏi "test qua chưa", bạn không phân biệt được `v2` với `v3`. Hãy đưa **tính chất** (tổng không đổi, lệch tối đa 1), dán hàm Claude viết vào chỗ `chia_v3` và tự chạy lại.

## Không chạy được? Cách xử lý nhanh

- **Không tìm thấy lệnh `claude` sau khi cài.** Mở terminal mới để đường dẫn được cập nhật, rồi kiểm tra lại `claude --version` theo quickstart.
- **Nó sửa nhiều tệp hơn bạn yêu cầu.** Từ chối, nhắc lại ranh giới ("chỉ động vào `src/billing`") và yêu cầu kế hoạch trước.
- **Nó nói test đã qua nhưng bạn chạy thì hỏng.** Tin terminal của bạn. Dán lỗi lại và nhờ sửa.
- **Câu trả lời trôi dạt trong phiên dài.** Dùng `/clear` cho việc mới hoặc `/compact` để tóm tắt việc dài, theo thói quen về [cửa sổ ngữ cảnh](@guide:context).
- **Yêu cầu cấp quyền không dứt.** Đừng vì thế mà đặt quy tắc quá rộng như `Bash(git *)`: nó cho phép mọi lệnh con của git.

## Đi sâu: bộ nhớ, chi phí và giới hạn

Claude Code làm việc trong một cửa sổ ngữ cảnh mà các phiên dài lấp đầy bằng nội dung tệp và kết quả lệnh, và mức dùng được tính bằng [token](@guide:tokens) trên gói hoặc hóa đơn API của bạn. Hãy giữ CLAUDE.md gọn vì nó được nạp thường xuyên; các hệ thống phía sau những công cụ này dựa vào [prompt caching](@guide:caching) để giữ chi phí ngữ cảnh lặp lại ở mức chấp nhận được. Tài liệu nói mỗi phiên bắt đầu với một cửa sổ ngữ cảnh mới, nên quy tắc lâu dài phải nằm trong CLAUDE.md chứ không phải trong cuộc chat. Claude Code là một [AI agent](@guide:agents) chuyên cho phần mềm; muốn đi hết chuyện CLAUDE.md, xem [thiết lập CLAUDE.md](@guide:claude-md-project-setup), còn để nối công cụ ngoài, xem [bài về MCP](@guide:mcp).

**Thói quen an toàn:** đừng để bí mật trong tệp mà công cụ đọc được; dùng biến môi trường và danh sách bỏ qua. Cẩn thận với nội dung không đáng tin như issue hoặc trang web, vì chúng có thể chứa văn bản cố điều khiển công cụ. Thử nghiệm rủi ro trên một nhánh riêng.

**Khi nào KHÔNG áp dụng.** Nếu bạn không dùng terminal, Claude Code cũng có trong ứng dụng desktop, web và các tích hợp IDE, nơi các bước sẽ khác. Nếu nhóm của bạn có cài đặt được quản lý tập trung, quy tắc của quản trị viên có thể ghi đè quy tắc của bạn. Hãy đối xử với kết quả như việc của một đồng nghiệp junior làm rất nhanh: hữu ích, thường đúng, luôn đáng xem lại.

Hãy tải cheat-sheet miễn phí bên dưới (@res:claude-code) để có những điều cốt lõi ngay cạnh terminal.

## Những điểm cần nhớ

- Làm trên một nhánh Git, bắt đầu chỉ đọc, chạy `/init`, rồi mới thực hiện một thay đổi nhỏ.
- Yêu cầu kế hoạch trước khi sửa và đọc mọi yêu cầu cấp quyền.
- Xác minh bằng `git diff` và lần chạy kiểm thử của chính bạn.
- Quy tắc deny thắng; đừng đặt quy tắc allow quá rộng chỉ để đỡ bị hỏi.
- Giữ phiên tập trung: `/clear` giữa các việc, `/compact` cho việc dài.

**Nguồn (đã kiểm tra 2026-12-04)**

- [Claude Code: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code: Memory (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Claude Code: Configure permissions](https://code.claude.com/docs/en/permissions)
- [Claude Code: Commands](https://code.claude.com/docs/en/commands)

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
