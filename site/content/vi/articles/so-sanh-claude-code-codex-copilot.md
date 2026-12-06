---
id: claude-code-vs-codex-copilot
title: So sánh Claude Code, Codex và GitHub Copilot theo tài liệu gốc
seo_title: So sánh Claude Code, Codex và Copilot: chọn cái nào?
description: So sánh Claude Code, OpenAI Codex và GitHub Copilot chỉ dựa trên tài liệu và trang giá của chính hãng (xem ngày 2026-12-06), kèm script Python giúp chọn.
order: 248
category: agents-tools
tags: Claude Code|code với AI|so sánh
tagkeys: claude-code|coding|comparison
flow: Liệt kê gói đang trả tiền>Đọc bảng quyết định>Chạy script chọn>Thử trên một nhánh>Xem lại giá
glance: Vào cửa rẻ nhất=Copilot Free hoặc ChatGPT Free|Claude Code cần=gói trả phí hoặc tài khoản API|Benchmark dùng=không có
anchors: so sánh Claude Code|Claude Code hay Codex|Claude Code hay GitHub Copilot|so sánh trợ lý lập trình AI
sources: Claude Code - Overview|https://code.claude.com/docs/en/overview;;Claude - Bảng giá|https://claude.com/pricing;;Claude Code - Quản lý chi phí|https://code.claude.com/docs/en/costs;;OpenAI Codex - Tài liệu|https://learn.chatgpt.com/docs;;OpenAI Codex - Bảng giá|https://learn.chatgpt.com/docs/pricing;;Codex CLI|https://learn.chatgpt.com/docs/codex/cli;;GitHub Copilot - Các gói|https://github.com/features/copilot/plans;;GitHub Docs - Các gói Copilot|https://docs.github.com/en/copilot/get-started/plans;;GitHub Docs - Copilot cloud agent|https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent;;GitHub Docs - Cài Copilot CLI|https://docs.github.com/en/copilot/how-tos/set-up/install-copilot-cli
related: chatgpt-vs-claude-coding, claude-code, ai-changelog-2026-12, claude-code-best-practices, review-ai-code
level: Trung cấp
value: Bảng so sánh chỉ lấy từ tài liệu và trang giá của ba hãng (truy cập ngày 2026-12-06) và một script Python sửa được để xếp hạng theo hoàn cảnh của bạn.
format: decision-tree
opening: question
date: 2027-03-19
publish_at: 2027-03-19T01:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; new original guide reviewed by a separate AI agent (original piece, independently reviewed by a separate AI agent with sources re-fetched)
---
Nhóm bạn ba người, đang trả tiền ChatGPT, sếp hỏi: "Có nên chuyển sang Claude Code hay mua GitHub Copilot không?" Tìm trên mạng, bạn gặp toàn bảng xếp hạng, video demo và cảm nhận cá nhân. Bài này không dùng thứ nào trong số đó. Mọi thông tin bên dưới lấy từ tài liệu và trang giá của chính ba hãng, chúng tôi truy cập ngày 2026-12-06. Cuối bài có một script ngắn để bạn tự xếp hạng theo hoàn cảnh của mình.

Chúng tôi không chấm chất lượng mã do từng công cụ viết. Chuyện đó phụ thuộc ngôn ngữ, dự án của bạn và phiên bản mô hình đang chạy tháng này. Muốn tự thử chất lượng trên lỗi thật, xem bài [ChatGPT hay Claude để lập trình](@guide:chatgpt-vs-claude-coding). Bài này lo nửa còn lại của quyết định: giá, gói, công cụ chạy ở đâu và được phép đụng vào những gì.

## Mỗi công cụ trong một câu

- **Claude Code** là công cụ lập trình dạng agent của Anthropic. Trang [tổng quan](https://code.claude.com/docs/en/overview) mô tả nó đọc mã nguồn, sửa tệp, chạy lệnh, và có mặt ở terminal, VS Code, Cursor, JetBrains, ứng dụng desktop lẫn trình duyệt.
- **OpenAI Codex** giờ nằm trong ChatGPT. [Tài liệu Codex](https://learn.chatgpt.com/docs) liệt kê ứng dụng ChatGPT trên desktop, điện thoại, web, cùng Codex CLI, tiện ích cho IDE và Codex Cloud.
- **GitHub Copilot** gồm gợi ý mã trong trình soạn thảo, agent mode trong IDE, Copilot CLI, ứng dụng Copilot và "Copilot in the cloud", theo [tài liệu các gói của GitHub](https://docs.github.com/en/copilot/get-started/plans).

Cả ba đều có thể làm việc như một [AI agent](@guide:agents): đọc tệp, chạy lệnh, lặp lại cho tới khi việc trông như đã xong. Khác biệt quan trọng với người mua nằm trong bảng dưới.

## Bảng quyết định (chỉ từ trang của hãng, xem ngày 2026-12-06)

Giá tính bằng USD mỗi người mỗi tháng, chưa gồm thuế. Cả ba hãng đều nói giá và gói có thể đổi, nên hãy xem lại trang của hãng trước khi mua. Thanh toán bằng thẻ quốc tế có thể phát sinh phí từ ngân hàng của bạn; phần đó nằm ngoài bảng.

| | Claude Code | OpenAI Codex | GitHub Copilot |
| --- | --- | --- | --- |
| Gói miễn phí có kèm không? | Không. Claude Free không liệt kê Claude Code | Có, ChatGPT Free (0 USD), không ghi con số giới hạn | Có, Copilot Free: 2.000 lượt gợi ý mã mỗi tháng, chat và agent "giới hạn" |
| Gói trả phí rẻ nhất | Pro: 20 USD trả tháng, hoặc 17 USD/tháng khi trả năm (200 USD một lần) | ChatGPT Go: 8 USD | Copilot Pro: 10 USD |
| Gói cá nhân lớn hơn | Max 100 USD ("5x Pro usage"), Ultra 200 USD | Plus 20 USD; Pro từ 100 USD (các mức 100, 200, 500) | Pro+ 39 USD, Max 100 USD |
| Ghế cho nhóm | Team Standard 20 USD trả năm / 25 USD trả tháng; Premium 100 / 125 USD | Business 20 USD/người trả năm (từ 2 người), 25 USD trả tháng | Business 19 USD mỗi ghế được cấp |
| Doanh nghiệp | 20 USD/ghế cộng phí dùng theo giá API, trả năm, tối thiểu 20 ghế | Liên hệ bộ phận bán hàng | 39 USD mỗi ghế, thiết kế cho GitHub Enterprise Cloud |
| Cách giới hạn lượt dùng | Giới hạn theo 5 giờ và theo tuần trên gói trả phí | Plus, Business: ước tính theo mỗi 5 giờ, có thể thêm giới hạn tuần; Pro: không giới hạn 5 giờ | AI credits mỗi tháng (1 credit = 0,01 USD): Pro 1.500, Pro+ 7.000, Max 20.000, Business 1.900, Enterprise 3.900 |
| Trả theo token thay vì gói | Tài khoản Claude Console (API), hoặc Amazon Bedrock, Google Cloud, Microsoft Foundry | Khóa API: tính giá API riêng, không trừ vào hạn mức ChatGPT | CLI dùng được nhà cung cấp mô hình của riêng bạn |
| Agent chạy trên đám mây | Phiên trên web, GitHub Actions, tác vụ hẹn giờ trên cloud | Codex Cloud | Copilot in the cloud; không có ở gói Free |
| Tệp chỉ dẫn dự án | `CLAUDE.md` (đọc được `AGENTS.md`) | `AGENTS.md` (lệnh `/init` của CLI tạo ra) | Tệp custom instructions cấp kho mã và cấp cá nhân |

Nguồn cho từng ô: [bảng giá Claude](https://claude.com/pricing), [tổng quan Claude Code](https://code.claude.com/docs/en/overview), [bảng giá Codex](https://learn.chatgpt.com/docs/pricing), [Codex CLI](https://learn.chatgpt.com/docs/codex/cli), [các gói Copilot](https://github.com/features/copilot/plans), [tài liệu gói của GitHub](https://docs.github.com/en/copilot/get-started/plans) và trang [Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli).

Ba ô cần đọc kỹ hơn:

1. **Đơn vị đo không quy đổi được.** "5x Pro usage", "ước tính theo 5 giờ" và "1.500 AI credits" là ba thước đo khác nhau. Không thể đặt cạnh nhau rồi kết luận gói nào "hào phóng" hơn. Bài [token là gì](@guide:tokens) giải thích vì sao cùng một việc có thể tốn rất khác nhau.
2. **Copilot chứa được agent của hãng khác, nhưng phải xem kỹ gói.** Bảng so sánh trên [trang các gói](https://github.com/features/copilot/plans) đánh dấu việc giao việc cho agent bên thứ ba (Claude của Anthropic, OpenAI Codex, đang ở bản Preview) là có trong Pro+ và Max. Nhưng danh sách tính năng của gói Pro trên chính trang đó cũng nhắc tới agent bên thứ ba, và tài liệu gói của GitHub đánh dấu dòng này là có trong Pro. Các trang đang mâu thuẫn ở gói Pro, nên hỏi lại cho chắc trước khi mua Pro vì tính năng này.
3. **Agent đám mây của Copilot chỉ dùng với GitHub.** [Trang về cloud agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) nói nó chỉ làm việc với kho mã đặt trên GitHub, mở một pull request cho mỗi việc, và phiên chạy trên GitHub Actions dừng sau tối đa 59 phút.

## Chọn cái nào, khi nào

Đây là ý kiến của chúng tôi, dựa trên bảng trên. Nó là điểm xuất phát, không phải phán quyết.

- **Bạn đã trả tiền cho ChatGPT, Claude hoặc Copilot.** Bắt đầu từ cái đó. Codex có trong mọi gói ChatGPT từ Free trở lên. Claude Code có từ Pro trở lên. Copilot Free đã có agent mode và CLI. Một tháng tự dùng đáng giá hơn mọi bài so sánh.
- **Bạn muốn thử không tốn tiền.** Claude Code bị loại, trừ khi bạn dùng tài khoản API và trả theo token. ChatGPT Free và Copilot Free là hai cửa 0 đồng. Không trang nào hứa mức dùng miễn phí đi được bao xa.
- **Bạn sống trong terminal và muốn cấu hình dự án kỹ.** Claude Code có tài liệu chi tiết nhất về phần này: `CLAUDE.md`, hook, quy tắc quyền, skill và subagent. Thử trong 45 phút với bài [Claude Code cho người mới](@guide:claude-code).
- **Mã của nhóm nằm trên GitHub và việc bắt đầu từ issue.** Cloud agent của Copilot làm việc ngay trên github.com và mở pull request ở đó. Nếu mã nằm trên GitLab hay máy chủ riêng của công ty, agent đó không dùng được.
- **Bạn muốn đổi qua lại giữa agent của nhiều hãng.** Copilot là công cụ duy nhất trong bảng có ghi agent của hãng khác, chắc chắn ở Pro+ và Max (gói Pro chưa rõ, xem ở trên). Tính năng này vẫn đang ở bản Preview.
- **Bạn cần kiểm soát chi tiêu cho cả nhóm.** Chọn gói có giá ghế cố định và giới hạn chi tiêu được ghi rõ, và đọc trang quản trị của hãng trước khi triển khai.

## Chạy script chọn theo hoàn cảnh của bạn

Script dưới đây giữ mức giá rẻ nhất trong bảng và sáu câu hỏi về bạn. Nó chấm điểm từng công cụ và in lý do. Trọng số là ý kiến của chúng tôi, không đồng ý thì sửa. Chỉ cần Python 3, không cài thêm gói. Phần chú thích và chữ in ra để tiếng Anh cho khớp với bản gốc.

```python
# Which coding assistant to try first? Facts come from the vendors' own
# pricing pages and docs, checked 2026-12-06. Prices: USD per person per month,
# before tax. Edit PLANS when the pages change, and edit ME for your situation.
PLANS = {
    "Claude Code":    {"cheapest_paid": 20, "team_seat": 25, "free_tier": False},
    "OpenAI Codex":   {"cheapest_paid": 8,  "team_seat": 25, "free_tier": True},
    "GitHub Copilot": {"cheapest_paid": 10, "team_seat": 19, "free_tier": True},
}

ME = {
    "already_pay_for": "chatgpt",   # "claude", "chatgpt", "copilot" or "none"
    "budget_per_person": 20,        # USD per month you can spend
    "people": 3,                    # 1 = just you
    "want_free_trial": False,       # must try at no cost first?
    "want_other_vendors_agents": False,  # Claude and Codex agents inside one tool
    "code_outside_github": True,    # GitLab, Bitbucket, self-hosted git...
}

def pick(me):
    owned = {"claude": "Claude Code", "chatgpt": "OpenAI Codex", "copilot": "GitHub Copilot"}
    scores, why = {}, {}
    for name, p in PLANS.items():
        s, r = 0, []
        price = p["team_seat"] if me["people"] > 1 else p["cheapest_paid"]
        if owned.get(me["already_pay_for"]) == name:
            s += 3; r.append("included in a plan you already pay for")
        if price <= me["budget_per_person"]:
            s += 1; r.append("list price $%d fits your budget" % price)
        else:
            s -= 2; r.append("list price $%d is over budget" % price)
        if me["want_free_trial"]:
            s += 2 if p["free_tier"] else -2
            r.append("has a free plan" if p["free_tier"] else "no free plan includes it")
        if me["want_other_vendors_agents"] and name == "GitHub Copilot":
            s += 2; r.append("Pro+ and Max list third-party agents")
        if me["code_outside_github"] and name == "GitHub Copilot":
            s -= 1; r.append("cloud agent works only with GitHub repos")
        scores[name], why[name] = s, r
    return sorted(scores.items(), key=lambda kv: -kv[1]), why

ranking, why = pick(ME)
for name, s in ranking:
    print("%-15s score %+d  (%s)" % (name, s, "; ".join(why[name])))
seat = PLANS[ranking[0][0]]["team_seat"] if ME["people"] > 1 else PLANS[ranking[0][0]]["cheapest_paid"]
print("First year for %d people at list price: $%d" % (ME["people"], seat * ME["people"] * 12))
```

Kết quả trong lần chạy này (macOS 26.5, Python 3.15.2). Đổi `ME` thì kết quả của bạn sẽ khác:

```text
OpenAI Codex    score +1  (included in a plan you already pay for; list price $25 is over budget)
GitHub Copilot  score +0  (list price $19 fits your budget; cloud agent works only with GitHub repos)
Claude Code     score -2  (list price $25 is over budget)
First year for 3 people at list price: $900
```

Hãy đọc lý do, đừng chỉ nhìn điểm. Ở ví dụ này nhóm đã trả tiền ChatGPT, nên Codex đứng đầu dù ghế 25 USD trả tháng vượt ngân sách 20 USD. Trả theo năm thì ghế còn 20 USD. Script không biết bạn còn coi trọng điều gì khác, chẳng hạn công cụ mà cả nhóm đã quen tay.

## Đi sâu hơn: những gì giá niêm yết không nói

**Gói thuê bao và tính tiền theo API.** Claude Code chạy được bằng gói thuê bao hoặc bằng API trả theo token. [Trang chi phí](https://code.claude.com/docs/en/costs) của Anthropic cho biết ở các doanh nghiệp, trung bình khoảng 13 USD mỗi lập trình viên mỗi ngày làm việc và 150 đến 250 USD mỗi tháng, với 90% người dùng dưới 30 USD mỗi ngày. Đó là số của hãng về khách hàng của hãng, không phải cam kết cho bạn. Muốn tự ước tính hóa đơn API, dùng bài [chi phí chạy AI agent](@guide:agent-cost).

**Codex dùng API key là một hóa đơn riêng.** [Bảng giá Codex](https://learn.chatgpt.com/docs/pricing) ghi phiên dùng API key tính theo giá API, không trừ vào hạn mức ChatGPT. Gói ChatGPT rẻ và API key là hai ngân sách khác nhau.

**Credit của Copilot là tiền thật.** Một AI credit bằng 0,01 USD, và trang CLI nói credit bị trừ theo số token được xử lý. Cửa sổ ngữ cảnh lớn hơn và mức suy luận cao hơn tốn nhiều hơn. Tài nguyên tính toán của cloud agent lấy từ hạn mức GitHub Actions riêng.

**Đổi công cụ trên giấy thì rẻ.** Lệnh `/init` của Claude Code đề nghị chuyển cấu hình Codex sẵn có sang, và cả Claude Code lẫn Codex đều đọc `AGENTS.md`. Chi phí đổi thật nằm ở prompt, hook và thói quen của nhóm.

**An toàn không phải một cột trong bảng.** Công cụ nào cũng chạy được lệnh trên máy bạn. Làm trên một nhánh riêng, đọc diff, và đừng để bí mật trong tệp công cụ đọc được. Các bài [kiểm tra code AI viết](@guide:review-ai-code) và [lưu API key an toàn](@guide:api-key-safety) áp dụng cho cả ba.

## Bẫy thường gặp và khi nào bài này không áp dụng

- **Đọc bảng như bảng xếp hạng chất lượng.** Không phải. Bảng không nói gì về công cụ nào viết mã tốt hơn cho bạn.
- **So sánh các thước đo lượt dùng.** "5x" ở trang này và "7.000 credits" ở trang kia không cùng đơn vị.
- **Quên thuế và chu kỳ thanh toán.** Mọi giá trên chưa gồm thuế, và trả năm làm thay đổi vài mức giá.
- **Tin vào khuyến mãi.** Trang giá có các ưu đãi và thay đổi theo ngày. Giá bạn thấy hôm nay có thể khác tháng sau.
- **Bỏ qua bộ phận IT.** Ở công ty, công cụ được duyệt và quy định dữ liệu có thể quyết định thay bạn. Khi đó bài này không áp dụng.
- **Còn công cụ khác.** Chúng tôi chỉ so ba cái mà người đọc hỏi nhiều. Cursor, Gemini CLI và các công cụ khác nằm ngoài phạm vi bài.

## Câu hỏi thường gặp

### Claude Code có miễn phí không?

Không có trong gói Claude Free. Trang giá liệt kê Claude Code từ gói Pro trở lên. Bạn cũng có thể dùng nó với tài khoản Claude Console trả theo token hoặc qua nhà cung cấp đám mây được hỗ trợ.

### ChatGPT Plus có kèm Codex không?

Có. Bảng giá Codex ghi Codex có trong ChatGPT Free, Go, Plus, Pro, Business, Edu và Enterprise. Gói Plus có mức ước tính theo mỗi 5 giờ, và có thể thêm giới hạn theo tuần.

### GitHub Copilot có dùng được Claude hay Codex không?

Trang các gói của GitHub ghi agent bên thứ ba, nêu tên Claude và Codex, là tính năng Preview có trong Copilot Pro+ và Max. Với gói Pro, các trang của GitHub nói ngược nhau (xem ngày 2026-12-06), nên hãy kiểm tra trang hiện tại trước khi trông vào nó.

### Người mới nên chọn cái nào?

Cái bạn thử được miễn phí hoặc đã trả tiền sẵn. Sau đó làm theo một buổi đầu an toàn: nhánh riêng, việc nhỏ, tự chạy kiểm thử. Bài [Claude Code cho người mới](@guide:claude-code) và [cheat sheet miễn phí](@res:claude-code) chỉ cách làm.

### Giá này bao lâu thì đổi?

Chúng tôi không biết. Cả ba hãng đều ghi giá và gói có thể đổi. Hãy xem lại các trang đã dẫn trước khi mua và ghi lại ngày bạn xem.
