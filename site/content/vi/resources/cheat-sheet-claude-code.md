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

Buổi Claude Code đầu tiên làm được trong khoảng mười phút, và phần lớn giá trị đến từ năm động tác: bắt đầu trong kho Git sạch, hỏi một câu chỉ-đọc, lập kế hoạch trước khi sửa, thực hiện một thay đổi nhỏ, rồi đọc diff. Bài này đi qua một buổi ví dụ từng dòng, sau đó gom lệnh và thói quen vào cheat-sheet. Lệnh và tính năng hay đổi, nên mọi lệnh ở đây đã được đối chiếu với tài liệu chính thức ngày 2026-12-02.

![Buổi đầu có chú thích: claude, câu hỏi tổng quan, /init, kế hoạch, thay đổi nhỏ, /diff, commit|Một buổi làm việc trong sáu động tác, mỗi động tác được giải thích bên dưới.](/img/resources/cheat-sheet-claude-code.svg)

## Trước khi bắt đầu

Bạn cần một terminal, một dự án, và một gói đăng ký Claude, tài khoản Console hoặc nhà cung cấp đám mây được hỗ trợ. Phần quickstart trong tài liệu liệt kê lệnh cài đặt cho từng hệ điều hành. Trên macOS, Linux và WSL, trình cài đặt gốc là:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Nếu `claude --version` in ra số phiên bản và `(Claude Code)`, bạn đã cài xong. Nếu shell báo không tìm thấy lệnh, thư mục cài chưa nằm trong PATH; tài liệu có hướng dẫn sửa. Luôn ưu tiên hướng dẫn chính thức hiện hành hơn mọi bản sao, kể cả bài này.

Sau đó hãy chắc dự án là kho Git và đã commit sạch. Đó là nút hoàn tác của bạn.

```bash
cd ~/projects/shop-api
git status
```

## Buổi làm việc có chú thích

Đây là buổi **minh họa**. Phản hồi được tóm lược, không phải bản ghi thật, và kết quả của bạn sẽ khác. Còn các lệnh thì là thật. Dòng bắt đầu bằng `>` là thứ bạn gõ trong Claude Code. Dòng bắt đầu bằng `#` là ghi chú của chúng tôi.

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

1. **`claude`**. Mở phiên trong thư mục hiện tại. Biến thể trong tài liệu: `claude "task"` bắt đầu kèm một prompt, `claude -p "query"` chạy một lần rồi thoát, `claude -c` tiếp tục cuộc trò chuyện gần nhất trong thư mục này, `claude -r` mở lại một cuộc trò chuyện cũ.
2. **Câu hỏi chỉ-đọc.** Các ví dụ đầu tiên của tài liệu là "what does this project do?" và "explain the folder structure". Nếu trả lời sai, vấn đề thật nằm ở CLAUDE.md hoặc cấu trúc thư mục của bạn.
3. **`/init`.** Theo tài liệu lệnh, nó khởi tạo dự án với một hướng dẫn CLAUDE.md. CLAUDE.md là chỉ dẫn bạn viết cho Claude và được nạp mỗi phiên. Giữ nó ngắn và chính xác.
4. **`/plan`.** Vào chế độ lập kế hoạch từ dòng nhắc, có thể kèm mô tả. Dùng cho việc lớn hoặc rủi ro.
5. **Mẫu prompt.** Năm dòng có nhãn loại bỏ phần lớn chuyện phải đoán.
6. **`/diff` và test.** Claude nói "xong" chưa phải bằng chứng. Trang best practices của tài liệu nói thẳng: hãy cho Claude một phép kiểm để chạy. Test của bạn chính là phép kiểm đó.

## Mẫu prompt

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Với việc lớn, thêm: "Propose a plan first. Do not edit anything yet." (Hãy đề xuất kế hoạch trước, chưa sửa gì.) Lời khuyên của tài liệu cùng tinh thần: hãy cụ thể. "Fix the login bug where users see a blank screen after entering wrong credentials" tốt hơn "fix the bug". Bạn có thể viết các nhãn bằng tiếng Việt; Claude hiểu cả hai.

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

Gõ `/` để xem mọi thứ bạn có; danh sách tùy phiên bản, plugin và skill. Phím tắt từ quickstart: Tab để hoàn thành, mũi tên lên gọi lại lịch sử, `Shift+Tab` chuyển chế độ quyền.

## Thói quen an toàn

- **Commit trước, tạo nhánh cho thử nghiệm.** Khi đó sửa sai chỉ cách một lệnh `git restore`. `/rewind` cũng có thể tua lại cuộc trò chuyện và mã theo các điểm lưu.
- **Biết chế độ quyền của bạn.** Trang best practices nói phiên terminal mới bắt đầu ở chế độ auto, nơi một bộ phân loại tự duyệt các hành động thường lệ và chặn hành động rủi ro; tổ chức của bạn có thể đổi điều này. Nhấn `Shift+Tab` để xem hoặc đổi chế độ. Đặt quy tắc "không bao giờ" vào quy tắc chặn, đừng chỉ hy vọng: dùng `/permissions`.
- **Đọc lệnh trước khi duyệt**, nhất là xóa, `sudo` và cài đặt, khi bạn được hỏi.
- **Không để bí mật trong tệp Claude đọc được.** Dùng biến môi trường và giữ khóa thật ngoài repo.
- **Cẩn thận với văn bản không đáng tin.** Issue, trang web và log dán vào có thể chứa chỉ dẫn nhắm vào AI. Hãy coi chúng là dữ liệu.
- **Chạy test và đọc `git diff` trước khi commit.**

## Lỗi thường gặp

- Bắt đầu trong repo đang bẩn, rồi không biết thay đổi nào của Claude.
- Chỉnh một CLAUDE.md khổng lồ mà không ai giữ cho chính xác.
- Yêu cầu "sửa hết" thay vì một thay đổi nhỏ.
- Không bao giờ xóa ngữ cảnh giữa các việc không liên quan, nên chi tiết cũ lọt vào câu trả lời mới.

## Đào sâu cho người có kinh nghiệm

**Ngữ cảnh là ngân sách.** Mỗi phiên bắt đầu với cửa sổ ngữ cảnh mới. Dùng `/context` để xem mức dùng, `/compact` để tóm tắt việc dài (có thể truyền chỉ dẫn về trọng tâm), và `/clear` giữa các việc không liên quan. Tài liệu nói cuộc trò chuyện cũng được tự động nén trước khi cửa sổ đầy, nên nén thủ công là để điều hướng thứ được giữ lại.

**CLAUDE.md và auto memory.** CLAUDE.md là của bạn: chuẩn mã, quy trình, kiến trúc. Auto memory là ghi chú Claude tự viết từ những lần bạn chỉnh. Xem tài liệu memory về phạm vi và giới hạn nạp, và [hướng dẫn thiết lập CLAUDE.md](@guide:claude-md-project-setup) của chúng tôi.

**Quy tắc không được phép có ngoại lệ** thuộc về quy tắc chặn, sandbox hoặc hook, không phải prompt. Phán đoán của mô hình có thể sai; tài liệu nói điều đó về chính chế độ auto.

**Khi lời khuyên này không áp dụng.** Bài này nói về CLI trong terminal. Bản desktop, web và IDE khác bố cục. Ngoài ra gói, khả năng cung cấp và mặc định khác nhau theo tài khoản và tổ chức.

## Câu hỏi thường gặp

### Tôi có cần biết Git trước không?
Đủ để commit và xem diff. Hãy commit trước khi bắt đầu để hoàn tác được, và nhờ Claude giải thích mọi lệnh Git bạn chưa hiểu.

### `/clear` khác `/compact` thế nào?
`/clear` bắt đầu cuộc trò chuyện mới với ngữ cảnh trống. `/compact` giữ cùng cuộc trò chuyện nhưng tóm tắt để giải phóng chỗ. Dùng `/clear` giữa các việc không liên quan, `/compact` trong một việc dài.

### Làm sao lấy lại cuộc trò chuyện đã xóa?
Dùng `/resume`, hoặc khởi động bằng `claude -r`. `claude -c` tiếp tục cuộc trò chuyện gần nhất trong thư mục hiện tại.

### Cho nó chạy lệnh có an toàn không?
Tùy chế độ quyền và quy tắc chặn của bạn. Đọc thứ bạn được hỏi duyệt, giữ bí mật ngoài tầm với, và xem diff cùng test trước khi commit.

### Vì sao danh sách lệnh của tôi khác bài này?
Lệnh thay đổi theo phiên bản, nền tảng, gói, plugin và skill. Gõ `/help` hoặc `/` trong phiên của bạn để xem danh sách thật.

## Nguồn

Kiểm chứng lần cuối: 2026-12-02.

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

## Checklist in được {#print}

### Buổi làm việc đầu tiên

- [ ] Dự án nằm trong kho Git và đã commit.
- [ ] Tôi cài Claude Code theo hướng dẫn chính thức, hiện hành.
- [ ] Tôi khởi động nó từ thư mục dự án bằng `claude`.
- [ ] Tôi hỏi một bản tổng quan chỉ-đọc về dự án trước.
- [ ] Tôi chạy `/init` và chỉnh CLAUDE.md được tạo ra.
- [ ] Tôi thực hiện một thay đổi nhỏ và xem diff.

### Lệnh (gõ `/help` để xem danh sách hiện hành)

| Lệnh | Dùng để |
| --- | --- |
| `/help` | Liệt kê lệnh |
| `/init` | Tạo CLAUDE.md khởi đầu |
| `/clear` | Bắt đầu mới cho tác vụ mới |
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

- [ ] Commit trước khi thay đổi lớn; dùng nhánh cho thử nghiệm.
- [ ] Đọc mọi lệnh trước khi duyệt, nhất là xóa, sudo và cài đặt.
- [ ] Không để bí mật trong tệp công cụ đọc được; dùng biến môi trường.
- [ ] Chạy test và đọc `git diff` trước khi commit.
- [ ] Cẩn thận với văn bản không đáng tin từ issue và trang web.

### Giữ ngữ cảnh gọn

- [ ] `/clear` giữa các tác vụ không liên quan.
- [ ] `/compact` khi tác vụ dài có lịch sử cồng kềnh.
- [ ] Giữ CLAUDE.md ngắn và chính xác.

Lệnh và tính năng thay đổi. Tài liệu chính thức là nguồn đáng tin nhất.
