---
id: claude-code
title: Buổi Claude Code đầu tiên: hướng dẫn có chú thích và cheat-sheet
description: Một buổi Claude Code đầu tiên có chú thích từng dòng, với lệnh và lệnh slash thật, thói quen an toàn, mẫu prompt cho việc lập trình và checklist để in.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | lệnh slash | cli | người mới | quy trình lập trình
value: Một buổi làm việc đầu tiên có chú thích từng dòng, mọi lệnh đã đối chiếu với tài liệu chính thức của Claude Code, kèm mẫu prompt và thói quen an toàn.
image: /img/resources/cheat-sheet-claude-code.svg
image_alt: Phiên terminal có chú thích gồm claude, câu hỏi tổng quan, kế hoạch, xem diff và dọn ngữ cảnh
---

Buổi làm việc đầu tiên với Claude Code chỉ mất khoảng mười phút, và phần lớn giá trị nằm ở năm động tác: bắt đầu trong một kho Git sạch, hỏi một câu chỉ đọc (chưa sửa gì), lập kế hoạch trước khi sửa, thực hiện một thay đổi nhỏ, rồi đọc diff. Trang này đi qua từng dòng của một buổi ví dụ, sau đó gom các lệnh và thói quen vào một cheat-sheet. Lệnh và tính năng hay thay đổi, nên mọi lệnh ở đây đã được đối chiếu với tài liệu chính thức ngày 2026-12-02.

![Buổi đầu có chú thích: claude, câu hỏi tổng quan, /init, kế hoạch, thay đổi nhỏ, /diff, commit|Một buổi làm việc trong sáu động tác, mỗi động tác được giải thích bên dưới.](/img/resources/cheat-sheet-claude-code.svg)

## Trước khi bắt đầu

Bạn cần một terminal, một dự án, và một gói trả phí của Claude, một tài khoản Console hoặc một nhà cung cấp đám mây được hỗ trợ. Phần quickstart trong tài liệu liệt kê lệnh cài đặt cho từng hệ điều hành. Trên macOS, Linux và WSL, trình cài đặt gốc là:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Nếu `claude --version` in ra số phiên bản kèm `(Claude Code)`, bạn đã cài xong. Nếu shell báo không tìm thấy lệnh, thư mục cài đặt chưa nằm trong PATH; tài liệu có hướng dẫn cách sửa. Hãy luôn ưu tiên hướng dẫn chính thức hiện hành hơn mọi bản chép lại, kể cả trang này.

Sau đó, hãy chắc chắn dự án là một kho Git và mọi thay đổi đã được commit. Đó là nút hoàn tác của bạn.

```bash
cd ~/projects/shop-api
git status
```

## Buổi làm việc có chú thích

Đây là một buổi **minh họa**. Các phản hồi đã được tóm lược, không phải bản ghi lại thật, và kết quả của bạn sẽ khác. Còn các lệnh thì là thật. Dòng bắt đầu bằng `>` là thứ bạn gõ trong Claude Code. Dòng bắt đầu bằng `#` là ghi chú của chúng tôi.

```text
$ claude
# Mở chế độ tương tác từ thư mục dự án. Lần đầu nó yêu cầu
# bạn đăng nhập qua trình duyệt.

> what does this project do?
> where is the main entry point?
# Hỏi chỉ-đọc trước. Claude tự đọc tệp khi cần; bạn không phải
# dán ngữ cảnh. Bạn biết nó hiểu repo chưa trước khi nó kịp
# làm hỏng gì.

> /init
# Tạo CLAUDE.md khởi đầu cho dự án. Mở ra và chỉnh: giữ cái
# đúng và ngắn, xóa phần còn lại.

> /plan fix the discount bug in checkout
# Vào chế độ lập kế hoạch kèm tác vụ. Claude đề xuất các bước
# và chưa sửa tệp. Đọc kế hoạch. Nói "bước 2 quá rộng, chỉ sửa
# discount.py" trước khi duyệt.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# Mẫu prompt ở cheat-sheet bên dưới. Claude sửa mã và chạy
# phép kiểm bạn đã nêu.

> /diff
# Hiện các thay đổi trong cây làm việc, gồm cả phần Claude đã
# sửa. Đọc như pull request từ một đồng đội mới.

> commit this with a short message
# Git bằng ngôn ngữ thường. Bạn cũng có thể tự chạy git.

> /clear
# Bắt đầu cuộc trò chuyện mới, ngữ cảnh trống, cho việc tiếp
# theo không liên quan. Gọi lại cái cũ bằng /resume.
```

Mỗi động tác mang lại gì:

1. **`claude`**. Mở một phiên trong thư mục hiện tại. Các biến thể trong tài liệu: `claude "task"` bắt đầu kèm một prompt, `claude -p "query"` chạy một lần rồi thoát, `claude -c` tiếp tục cuộc trò chuyện gần nhất trong thư mục này, `claude -r` mở lại một cuộc trò chuyện trước đó.
2. **Câu hỏi chỉ đọc.** Chính tài liệu cũng mở đầu bằng các ví dụ "what does this project do?" và "explain the folder structure". Nếu câu trả lời sai, vấn đề thật nằm ở CLAUDE.md hoặc cấu trúc thư mục của bạn.
3. **`/init`.** Theo tài liệu lệnh, lệnh này khởi tạo dự án với một tệp hướng dẫn CLAUDE.md. CLAUDE.md là chỉ dẫn bạn viết cho Claude và được nạp ở mỗi phiên. Hãy giữ nó ngắn gọn và chính xác.
4. **`/plan`.** Vào chế độ lập kế hoạch ngay từ ô nhập prompt, có thể kèm mô tả. Dùng cho việc lớn hoặc nhiều rủi ro.
5. **Mẫu prompt.** Năm dòng có nhãn giúp Claude gần như không phải đoán.
6. **`/diff` và kiểm thử.** Claude nói "xong" chưa phải là bằng chứng. Trang best practices trong tài liệu nói thẳng: hãy cho Claude một phép kiểm tra để chạy. Bộ kiểm thử của bạn chính là phép kiểm tra đó.

## Mẫu prompt

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Với việc lớn, thêm câu: "Propose a plan first. Do not edit anything yet." (Hãy đề xuất kế hoạch trước, chưa sửa gì cả.) Lời khuyên trong tài liệu cũng cùng tinh thần: hãy cụ thể. "Fix the login bug where users see a blank screen after entering wrong credentials" tốt hơn "fix the bug". Bạn có thể viết các nhãn bằng tiếng Việt; Claude hiểu cả hai.

## Bảng lệnh

| Lệnh | Tác dụng (theo tài liệu lệnh) |
| --- | --- |
| `/help` | Hiện các lệnh khả dụng |
| `/init` | Khởi tạo dự án với hướng dẫn CLAUDE.md |
| `/plan [mô tả]` | Vào chế độ lập kế hoạch, có thể kèm tác vụ |
| `/diff` | Xem thay đổi trong cây làm việc, gồm cả sửa đổi của Claude |
| `/context` | Hiện mức dùng ngữ cảnh dưới dạng lưới màu |
| `/compact [chỉ dẫn]` | Tóm tắt cuộc trò chuyện để giải phóng ngữ cảnh |
| `/clear` | Bắt đầu cuộc trò chuyện mới, ngữ cảnh trống |
| `/resume [phiên]` | Mở lại cuộc trò chuyện theo ID hoặc tên, hoặc mở bộ chọn |
| `/rewind` | Tua lại cuộc trò chuyện và/hoặc mã về một điểm trước |
| `/model [model]` | Đổi mô hình và lưu làm mặc định cho phiên mới |
| `/memory` | Sửa các tệp CLAUDE.md và cài đặt auto memory |
| `/permissions` | Quản lý quy tắc cho phép, hỏi và chặn đối với công cụ |

Gõ `/` để xem mọi lệnh bạn dùng được; danh sách tùy vào phiên bản, plugin và skill. Phím tắt theo quickstart: Tab để tự hoàn thành, mũi tên lên để gọi lại lịch sử, `Shift+Tab` để chuyển qua lại các chế độ quyền.

## Thói quen an toàn

- **Commit trước, tạo nhánh riêng khi thử nghiệm.** Khi đó, mọi chỉnh sửa hỏng chỉ cần một lệnh `git restore` là quay lại được. `/rewind` cũng có thể tua cuộc trò chuyện và mã về các điểm lưu trước đó.
- **Nắm rõ chế độ quyền của bạn.** Trang best practices cho biết phiên terminal mới bắt đầu ở chế độ auto, trong đó một bộ phân loại tự duyệt các thao tác thông thường và chặn thao tác rủi ro; tổ chức của bạn có thể thay đổi điều này. Nhấn `Shift+Tab` để xem hoặc đổi chế độ. Những điều "không bao giờ được làm" phải nằm trong quy tắc chặn, đừng chỉ trông chờ vào may mắn: hãy dùng `/permissions`.
- **Đọc lệnh trước khi duyệt** mỗi khi được hỏi, nhất là lệnh xóa, `sudo` và lệnh cài đặt.
- **Không để thông tin bí mật trong tệp mà Claude đọc được.** Dùng biến môi trường và giữ API key thật ngoài repo.
- **Cẩn thận với văn bản không đáng tin.** Issue, trang web và log bạn dán vào có thể chứa chỉ dẫn nhắm vào AI. Hãy coi chúng là dữ liệu.
- **Chạy kiểm thử và đọc `git diff` trước khi commit.**

## Lỗi thường gặp

- Bắt đầu khi repo còn thay đổi chưa commit, rồi không biết thay đổi nào là của Claude.
- Duy trì một CLAUDE.md khổng lồ mà không ai cập nhật cho đúng.
- Yêu cầu "sửa hết mọi thứ" thay vì một thay đổi nhỏ.
- Không bao giờ dọn ngữ cảnh giữa các việc không liên quan, nên chi tiết cũ lọt vào câu trả lời mới.

## Đi sâu hơn

**Ngữ cảnh là ngân sách.** Mỗi phiên bắt đầu với một cửa sổ ngữ cảnh mới. Dùng `/context` để xem mức dùng, `/compact` để tóm tắt một việc dài (có thể kèm chỉ dẫn về phần cần tập trung), và `/clear` giữa các việc không liên quan. Tài liệu cho biết cuộc trò chuyện cũng được tự động nén trước khi cửa sổ đầy, nên nén thủ công là để bạn chủ động chọn những gì được giữ lại.

**CLAUDE.md và auto memory.** CLAUDE.md là phần của bạn: chuẩn viết mã, quy trình, kiến trúc. Auto memory là ghi chú Claude tự viết ra từ những lần bạn sửa nó. Xem tài liệu memory về phạm vi và giới hạn nạp, và [hướng dẫn thiết lập CLAUDE.md](@guide:claude-md-project-setup) của chúng tôi.

**Quy tắc không được có ngoại lệ** phải nằm trong quy tắc chặn, sandbox hoặc hook, không phải trong prompt. Phán đoán của mô hình có thể sai; chính tài liệu cũng nói vậy về chế độ auto.

**Khi nào lời khuyên này không áp dụng.** Trang này nói về CLI trong terminal. Bản desktop, web và IDE có bố cục khác. Ngoài ra, gói dịch vụ, tính năng được cung cấp và cài đặt mặc định khác nhau tùy tài khoản và tổ chức.

## Câu hỏi thường gặp

### Tôi có cần biết Git trước không?
Chỉ cần đủ để commit và xem diff. Hãy commit trước khi bắt đầu để còn hoàn tác được, và nhờ Claude giải thích bất kỳ lệnh Git nào bạn chưa hiểu.

### `/clear` khác `/compact` thế nào?
`/clear` bắt đầu cuộc trò chuyện mới với ngữ cảnh trống. `/compact` giữ nguyên cuộc trò chuyện nhưng tóm tắt lại để giải phóng chỗ. Dùng `/clear` giữa các việc không liên quan, `/compact` trong một việc dài.

### Làm sao lấy lại cuộc trò chuyện đã xóa?
Dùng `/resume`, hoặc khởi động bằng `claude -r`. `claude -c` tiếp tục cuộc trò chuyện gần nhất trong thư mục hiện tại.

### Cho nó chạy lệnh có an toàn không?
Còn tùy chế độ quyền và quy tắc chặn của bạn. Đọc kỹ những gì bạn được yêu cầu duyệt, giữ thông tin bí mật ngoài tầm với của nó, và xem diff cùng kết quả kiểm thử trước khi commit.

### Vì sao danh sách lệnh của tôi khác bài này?
Lệnh thay đổi theo phiên bản, nền tảng, gói, plugin và skill. Gõ `/help` hoặc `/` trong phiên của bạn để xem danh sách thật.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Tài liệu Claude Code: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Tài liệu Claude Code: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Tài liệu Claude Code: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Tài liệu Claude Code: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Xem thêm

- [Hướng dẫn Claude Code](@guide:claude-code)
- [Thiết lập CLAUDE.md cho dự án](@guide:claude-md-project-setup)
- [Cửa sổ ngữ cảnh là gì](@guide:context)
- [Chọn mô hình AI](@guide:choosing-an-ai-model)
- [MCP là gì](@guide:mcp)

## Checklist để in {#print}

### Buổi làm việc đầu tiên

- [ ] Dự án nằm trong kho Git và đã commit.
- [ ] Tôi cài Claude Code theo hướng dẫn chính thức, hiện hành.
- [ ] Tôi khởi động nó từ thư mục dự án bằng `claude`.
- [ ] Tôi hỏi tổng quan về dự án trước, ở chế độ chỉ đọc.
- [ ] Tôi chạy `/init` và chỉnh CLAUDE.md được tạo ra.
- [ ] Tôi thực hiện một thay đổi nhỏ và xem diff.

### Lệnh (gõ `/help` để xem danh sách hiện hành)

| Lệnh | Dùng để |
| --- | --- |
| `/help` | Liệt kê lệnh |
| `/init` | Tạo CLAUDE.md khởi đầu |
| `/clear` | Bắt đầu lại từ đầu cho tác vụ mới |
| `/compact` | Tóm tắt phiên dài |
| `/model` | Chọn mô hình |

### Mẫu prompt cho mã

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Với việc lớn, thêm: "Propose a plan first. Do not edit anything yet."

### An toàn

- [ ] Commit trước khi thay đổi lớn; tạo nhánh riêng khi thử nghiệm.
- [ ] Đọc mọi lệnh trước khi duyệt, nhất là lệnh xóa, sudo và cài đặt.
- [ ] Không để thông tin bí mật trong tệp mà công cụ đọc được; dùng biến môi trường.
- [ ] Chạy kiểm thử và đọc `git diff` trước khi commit.
- [ ] Cẩn thận với văn bản không đáng tin từ issue và trang web.

### Giữ ngữ cảnh gọn

- [ ] `/clear` giữa các tác vụ không liên quan.
- [ ] `/compact` khi tác vụ dài có lịch sử cồng kềnh.
- [ ] Giữ CLAUDE.md ngắn và chính xác.

Lệnh và tính năng thay đổi. Tài liệu chính thức là nguồn đáng tin nhất.
