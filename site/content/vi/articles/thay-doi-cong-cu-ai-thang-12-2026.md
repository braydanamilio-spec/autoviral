---
id: ai-changelog-2026-12
title: Công cụ AI thay đổi gì trong tháng 12/2026: nhật ký có ngày cụ thể
seo_title: Công cụ AI thay đổi gì tháng 12/2026: việc cần làm tuần này
description: 12 thay đổi có ngày từ changelog chính thức của Claude, OpenAI, Gemini, GitHub Copilot và n8n: ai bị ảnh hưởng, tuần này cần làm gì.
order: 254
category: agents-tools
tags: Claude API|code với AI|n8n
tagkeys: claude-api|coding|n8n
flow: Đọc ba xu hướng chính>Lướt các mục có ngày>Chạy script kiểm tra hạn>Sửa chỗ bị ảnh hưởng>Kiểm tra lại các trang gốc
glance: Số mục=12, từ 2026-11-09 đến 2026-12-04|Phạm vi=khoảng 45 ngày gần nhất|Hạn gần nhất=2026-12-15 (gemini-4-argon)
anchors: công cụ AI thay đổi gì tháng 12 2026|changelog AI tháng 12|Claude API ngừng mô hình|Gemini 2.5 ngừng hỗ trợ
sources: Claude API - ghi chú phát hành|https://platform.claude.com/docs/en/release-notes/overview;;Claude API - bảng giá|https://platform.claude.com/docs/en/about-claude/pricing;;Claude Code - các bản phát hành (GitHub)|https://github.com/anthropics/claude-code/releases;;OpenAI API - changelog|https://developers.openai.com/changelog;;Gemini API - changelog|https://aistudio.google.com/docs/changelog;;GitHub changelog - Copilot code review quét phụ thuộc|https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/;;GitHub changelog - chặn pull_request_target mặc định|https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/;;GitHub changelog - ngừng quy tắc mô hình theo tổ chức|https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/;;n8n - ghi chú phát hành|https://docs.n8n.io/release-notes/
related: claude-code, caching, mcp, n8n-tutorial-beginners
level: Trung cấp
value: 12 thay đổi có ngày, lọc theo việc cần làm, xếp theo mức dễ gây hỏng, kèm script chạy được để in các mốc hạn và quét repo tìm tên mô hình đã khai tử.
format: changelog
opening: situation
date: 2026-12-06
publish_at: 2099-01-01T00:00
verified: 2026-12-06
code_test: run
---

Sáng thứ Hai, con bot tóm tắt email chạy mỗi đêm của bạn báo lỗi. Bạn không sửa dòng code nào. Chỉ là cái tên mô hình bạn gõ cứng từ đầu năm đã bị khai tử hôm Chủ nhật, và log lỗi là nơi đầu tiên bạn biết chuyện. Phần lớn thay đổi của công cụ AI đến với ta đúng kiểu đó: vài dòng nhỏ trong changelog mà chẳng ai đọc cho tới khi bị cắn.

Bài này đọc giúp bạn những dòng đó. Chúng tôi chọn ra 12 thay đổi từ changelog chính thức của Anthropic (Claude API và Claude Code), OpenAI, Google Gemini, GitHub Copilot và n8n, có ngày từ 2026-11-09 đến 2026-12-04. Mỗi mục ghi ngày, đổi gì, ai bị ảnh hưởng và một việc nên làm ngay tuần này. Những bản ra mắt không bắt bạn làm gì, hoặc không lần ra được trang chính thức, đều bị loại.

## Tóm gọn: tháng này có ba chuyện đáng lo

Mười hai mục gom lại thành ba nhóm. Đây là cách chúng tôi xếp chúng, từ rủi ro cao xuống thấp.

1. **Tên mô hình cũ đang bị dọn, và chúng "chết" theo hai kiểu.** Claude Sonnet 4.5 giờ trả về lỗi. Gemini 2.5 Pro và 2.5 Flash thì không lỗi; Google lặng lẽ chuyển yêu cầu sang mô hình khác. Kiểu lặng lẽ nguy hiểm hơn: ứng dụng vẫn chạy, nhưng chất lượng, tốc độ và chi phí đã đổi mà bạn không hay.
2. **Giá tăng khi hết thời gian khuyến mãi.** Giá giới thiệu của Gemini 4 Carbon hết hạn ngày 30/11. Nếu bạn lập ngân sách theo giá lúc ra mắt, hóa đơn tháng 12 sẽ cao hơn.
3. **Chuỗi công cụ lập trình đổi sang mặc định an toàn hơn.** GitHub chặn mặc định một trigger Actions rủi ro trong các repo công khai bị ảnh hưởng, còn Copilot code review đã biết quét gói phụ thuộc mới. Thay đổi tốt, nhưng đổi mặc định có thể làm hỏng con bot hôm qua còn chạy ngon.

Nếu chỉ có mười phút, hãy chạy script ở phần sau trên repo của bạn rồi đọc những mục nó chỉ ra.

## Nhật ký thay đổi, mới nhất trước

### 2026-12-04 · Gemini API: bộ nhớ đệm ngầm giữ lâu hơn

- **Đổi gì:** Với các mô hình Gemini 4, phần đầu prompt bị đẩy khỏi bộ nhớ đệm ngầm (implicit cache) được giữ trên SSD tới 12 giờ, không tính thêm phí lưu trữ. Dự án bật lưu trữ dữ liệu bằng 0 (ZDR) vẫn chỉ dùng bộ nhớ đệm trong RAM.
- **Ai bị ảnh hưởng:** Ứng dụng gửi lại cùng một system prompt hay tài liệu dài, cách nhau vài phút đến vài giờ.
- **Tuần này làm gì:** So tỷ lệ token được lấy từ cache trước và sau ngày này. Dùng ZDR thì đừng mong thay đổi. Vì sao cache giúp rẻ hơn: xem bài [prompt caching](@guide:caching).
- **Nguồn:** [Gemini API changelog](https://aistudio.google.com/docs/changelog)

### 2026-12-04 · Claude Code v2.1.337: cài plugin từ git, chạy skill ở chế độ nền

- **Đổi gì:** Lệnh `/plugin install <git address>` nhận địa chỉ `git@`, `https://` hoặc `owner/repo` ngay trong terminal. Skill đang chạy có thêm nút "Run in background" trong phiên Desktop, cloud và Remote Control. Lỗi `/loop` chạy hai lần sau khi fork phiên đã được sửa.
- **Ai bị ảnh hưởng:** Nhóm chia sẻ plugin Claude Code qua repo riêng; ai đang dùng `/loop`.
- **Tuần này làm gì:** Cập nhật, rồi chỉ cài plugin từ repo bạn kiểm soát. Cài từ địa chỉ git nghĩa là chạy code của repo đó, hãy coi nó như một gói phụ thuộc. Mới làm quen công cụ? Bắt đầu từ [Claude Code cho người mới](@guide:claude-code).
- **Nguồn:** [Claude Code releases](https://github.com/anthropics/claude-code/releases)

### 2026-12-03 · Copilot code review: quét lỗ hổng và giấy phép gói phụ thuộc (bản xem trước)

- **Đổi gì:** Khi một pull request thêm hoặc nâng cấp gói, Copilot code review có thể đối chiếu với GitHub Advisory Database và gắn cờ giấy phép nằm ngoài một danh sách dựng sẵn. Cảnh báo mức thấp không được báo. Cả hai kiểu quét mặc định tắt và đang ở dạng public preview.
- **Ai bị ảnh hưởng:** Người dùng Copilot Pro, Pro+, Max, Business và Enterprise. Bật quét sẽ tốn thêm AI credit cho mỗi lần review.
- **Tuần này làm gì:** Bật "Dependency vulnerabilities" trong Settings, Copilot, Code review cho một repo nhiều PR và theo dõi credit trong một tuần. Lưu ý: quét giấy phép không dùng chính sách giấy phép của doanh nghiệp bạn, nên không thay được bước kiểm tra giấy phép thật.
- **Nguồn:** [GitHub changelog, 3/12](https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/)

### 2026-12-03 · Claude Code v2.1.335: thêm MCP từ xa làm connector, hook Interrupt

- **Đổi gì:** `claude mcp add --web` thêm một MCP server từ xa thành connector của claude.ai ngay từ terminal (gói trả phí). Có hook mới `Interrupt`, chạy khi một lượt bị ngắt. Thêm Tab để gợi ý tham số cho `/model`, `/effort`, `/mcp` và vài lệnh khác.
- **Ai bị ảnh hưởng:** Người dựng [MCP server](@guide:mcp) cho cả nhóm, và ai dùng hook để ghi log hay dọn dẹp.
- **Tuần này làm gì:** Nếu bạn có hook dọn file tạm khi hết lượt, hãy thêm xử lý cho `Interrupt`, nếu không thì mỗi lần ai đó bấm dừng, phần dọn dẹp sẽ không chạy.
- **Nguồn:** [Claude Code releases](https://github.com/anthropics/claude-code/releases)

### 2026-12-02 · GitHub Actions: chặn `pull_request_target` mặc định

- **Đổi gì:** Ở các repo công khai bị ảnh hưởng trên GitHub Free, Team và Enterprise Cloud, workflow kích hoạt bằng `pull_request_target` bị chặn trừ khi có event policy cho phép. Repo private và internal không bị ảnh hưởng.
- **Ai bị ảnh hưởng:** Người duy trì repo công khai có bot review bằng AI, bot gắn nhãn hay bot bình luận chạy bằng trigger này, vì nó cho PR từ fork chạm tới secret của repo gốc.
- **Tuần này làm gì:** Mở Policy insights xem lượt chạy bị chặn. Chuyển workflow sang `pull_request` nếu không cần secret. Chỉ cho phép trigger cũ, giới hạn đúng một file workflow, sau khi chắc chắn nó không chạy code PR lạ cùng secret. Lỡ lộ khóa rồi thì xem [hướng dẫn giữ an toàn API key](@guide:api-key-safety).
- **Nguồn:** [GitHub changelog, 2/12](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)

### 2026-12-01 · Gemini API: 2.5 Pro và 2.5 Flash bị chuyển hướng, Carbon về giá chuẩn

- **Đổi gì:** `gemini-2.5-pro` ngừng hỗ trợ và được chuyển sang `gemini-3.8-flash`; `gemini-2.5-flash` ngừng hỗ trợ và chuyển sang `gemini-3.5-flash-lite`. `gemini-2.5-flash-lite` thì **không** bị ngừng. `gemini-4-argon` ngừng hỗ trợ, rời AI Studio ngày 15/12 và chuyển sang `gemini-4-carbon`. Carbon và Argon áp giá chuẩn (4,00 USD đầu vào, 20,00 USD đầu ra mỗi triệu token) sau khi giá giới thiệu hết hạn ngày 30/11.
- **Ai bị ảnh hưởng:** Bất kỳ ai gọi các tên này, kể cả script và công cụ bạn đã quên mất.
- **Tuần này làm gì:** Tìm các tên đó trong code (script bên dưới làm việc này và bỏ qua bản `-lite`). Chạy lại bài kiểm tra chất lượng trên mô hình đích mới; một yêu cầu "Pro" được một mô hình Flash trả lời là thay đổi thật. Sửa bảng tính chi phí theo giá 4/20 USD.
- **Nguồn:** [Gemini API changelog](https://aistudio.google.com/docs/changelog)

### 2026-12-01 · Copilot: ngừng quy tắc mô hình nhắm theo tổ chức

- **Đổi gì:** GitHub đóng bản xem trước "targeted organization model rules" của Copilot Business và Enterprise; doanh nghiệp chưa dùng thì không thể bắt đầu dùng nữa. Ngày 2027-01-12, GitHub tự chuyển đổi các quy tắc còn lại rồi gỡ tính năng.
- **Ai bị ảnh hưởng:** Quản trị viên doanh nghiệp đã dùng quy tắc này để chỉ bật một mô hình ở vài tổ chức.
- **Tuần này làm gì:** Ghi lại mô hình nào đang bật ở tổ chức nào, rồi tự đặt trong phần model settings của từng tổ chức và xóa quy tắc. Nếu chờ GitHub chuyển tự động, một mô hình mà doanh nghiệp đã tắt có thể bị đặt về "Let organizations decide", và rồi được bật ở nhiều tổ chức hơn bạn muốn.
- **Nguồn:** [GitHub changelog, 1/12](https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/)

### 2026-11-30 · Claude API: khai tử Sonnet 4.5, bỏ fast mode của Opus 4.8

- **Đổi gì:** `claude-sonnet-4-5-20250929` và `claude-sonnet-4-5` giờ trả về lỗi; Anthropic khuyên chuyển sang Claude Sonnet 5.5. `speed: "fast"` trên `claude-opus-4-8` giờ báo lỗi; muốn fast mode phải dùng Claude Opus 5.5.
- **Ai bị ảnh hưởng:** Mọi ứng dụng, agent hay cấu hình Managed Agents còn ghim các tên này. Nếu yêu cầu fast mode của bạn có thể dự phòng (fallback) về `claude-opus-4-8`, hãy xem cả mục fallback của mô hình đó.
- **Tuần này làm gì:** Chuyển sang Sonnet 5.5 và kiểm tra lại. Về giá, [trang giá](https://platform.claude.com/docs/en/about-claude/pricing) ghi Sonnet 4.5 là 3/15 USD và Sonnet 5.5 là 2/10 USD mỗi triệu token, nhưng cũng ghi rằng từ Claude 4.7 trở đi, bộ tách token mới tạo ra nhiều hơn khoảng 30% token cho cùng một đoạn văn. Hãy đo số token của chính bạn trước khi mừng vì giá thấp hơn. Gặp lỗi khi gọi lại? Xem [lỗi 429 và giới hạn tốc độ](@guide:rate-limit-429).
- **Nguồn:** [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)

### 2026-11-23 · Claude API: Opus 4.5 ngừng hỗ trợ, khai tử ngày 2027-01-22

- **Đổi gì:** `claude-opus-4-5-20251101` và `claude-opus-4-5` ngừng hỗ trợ, sẽ bị khai tử trên API ngày 2027-01-22. Mô hình thay thế được khuyên dùng là Claude Opus 5.5.
- **Ai bị ảnh hưởng:** Tác vụ đang ghim Opus 4.5.
- **Tuần này làm gì:** Chưa có gì hỏng, nên đây là lúc chuyển rẻ nhất. Opus 5.5 có giá niêm yết 4/20 USD mỗi triệu token, so với 5/25 USD của Opus 4.5, kèm cùng lưu ý về bộ tách token như trên.
- **Nguồn:** [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)

### 2026-11-17 · OpenAI: mô hình GPT-6.2 và cửa sổ chạy nền rẻ hơn

- **Đổi gì:** `gpt-6.2-astra` và `gpt-6.2-sol` ra mắt trên Responses API và Chat Completions API; gọi tool với hai mô hình này bắt buộc dùng Responses API. Một bản beta của Responses API thêm cửa sổ hoàn tất chạy nền 2 giờ và 8 giờ, giá token thấp hơn mức Standard 30% và 40%. Changelog cũng ghi các mô hình mới sẽ không hỗ trợ Flex processing.
- **Ai bị ảnh hưởng:** Nhóm đang dùng Chat Completions có gọi tool, và các tác vụ kiểu lô có thể chờ.
- **Tuần này làm gì:** Nếu định dùng GPT-6.2 với tool, hãy dành thời gian chuyển luồng đó sang Responses API. Với tác vụ chạy qua đêm, thử cửa sổ 8 giờ thay cho Flex.
- **Nguồn:** [OpenAI API changelog](https://developers.openai.com/changelog)

### 2026-11-17 · n8n 3.3: lưu trữ agent, đổi tên cờ xuất

- **Đổi gì:** Agent giờ có thể được lưu trữ (archive) thay vì xóa, và khôi phục lại sau. Cần để ý: trên MCP server của n8n, tool `delete_agent` được thay bằng `archive_agent`, và cờ xuất gói `includeArchivedWorkflows` đổi tên thành `includeArchived`.
- **Ai bị ảnh hưởng:** Ai có script xuất gói hoặc điều khiển n8n qua tool của MCP server. Tính năng agent vẫn đang ở dạng Preview.
- **Tuần này làm gì:** Trước khi nâng cấp, tìm hai tên cũ trong script. Nếu mới bắt đầu, [bài n8n cho người mới](@guide:n8n-tutorial-beginners) dễ vào hơn.
- **Nguồn:** [n8n release notes](https://docs.n8n.io/release-notes/)

### 2026-11-09 · Claude API: Fable 5.2 và Mythos 5.2, kèm thay đổi gây vỡ

- **Đổi gì:** `claude-fable-5-2` và `claude-mythos-5-2` ra mắt với giá 8 USD đầu vào và 40 USD đầu ra mỗi triệu token; Mythos 5.2 chỉ dành cho tổ chức đã qua chương trình xác minh của Anthropic. Anthropic liệt kê bốn thay đổi so với Fable 5.1 có thể làm vỡ code: khi không đặt `prefix_mismatch_behavior`, yêu cầu trượt bước kiểm tra prefix bị trả lỗi 400; thinking block chỉ dùng được trong tài khoản đã tạo ra nó (hoặc tài khoản liên kết); mô hình khác không đọc được các block này nên chúng bị bỏ đi mà không báo lỗi khi bạn đổi mô hình; và tool `computer_20251124` trả lỗi 400 ở mọi nơi trừ Amazon Bedrock. Cả hai mô hình yêu cầu lưu dữ liệu 30 ngày, không dùng được với chế độ lưu trữ dữ liệu bằng 0 nếu Anthropic không cho phép riêng.
- **Ai bị ảnh hưởng:** Người dùng Fable 5.1 đang tính nâng cấp, và agent computer use.
- **Tuần này làm gì:** Đừng chỉ thay tên mô hình. Chạy bộ test trên 5.2 trước, để ý hai trường hợp lỗi 400 và những thinking block lặng lẽ biến mất.
- **Nguồn:** [Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)

## Chạy script kiểm tra hạn trên repo của bạn

Script làm hai việc: in mọi mốc hạn trong các mục trên kèm số ngày còn lại, và quét một thư mục tìm chuỗi cần xử lý. Để ý phần `(?!-lite)`: thiếu nó, tìm `gemini-2.5-flash` kiểu ngây thơ sẽ dính cả `gemini-2.5-flash-lite`, mô hình mà Google nói không bị ngừng.

```python
import os, re, tempfile
from datetime import date

TODAY = date(2026, 12, 6)  # use date.today() when you re-run this

# Dates copied from the official changelogs listed in this article (checked 2026-12-06).
DEADLINES = [
    ("2026-11-30", "Claude API: claude-sonnet-4-5 retired (requests error)"),
    ("2026-12-01", "Gemini API: gemini-2.5-pro and gemini-2.5-flash rerouted"),
    ("2026-12-02", "GitHub Actions: pull_request_target blocked in affected public repos"),
    ("2026-12-15", "Gemini: gemini-4-argon leaves AI Studio"),
    ("2027-01-12", "Copilot: targeted organization model rules removed"),
    ("2027-01-22", "Claude API: claude-opus-4-5 retired"),
]

def days_left(today=TODAY):
    for d, what in DEADLINES:
        n = (date.fromisoformat(d) - today).days
        state = "PAST" if n < 0 else "%3d days left" % n
        print("%s  %-14s %s" % (d, state, what))

# Strings that need action. The lookahead keeps gemini-2.5-flash-lite out:
# Google says that model is NOT deprecated.
PATTERNS = {
    r"claude-sonnet-4-5": "retired 2026-11-30, move to Claude Sonnet 5.5",
    r"claude-opus-4-5": "deprecated, retires 2027-01-22",
    r"gemini-2\.5-pro": "deprecated 2026-12-01, now routed to gemini-3.8-flash",
    r"gemini-2\.5-flash(?!-lite)": "deprecated 2026-12-01, now routed to gemini-3.5-flash-lite",
    r"gemini-4-argon": "leaves AI Studio 2026-12-15",
    r"pull_request_target": "check GitHub Policy insights",
    r"includeArchivedWorkflows": "n8n 3.3 renamed it to includeArchived",
}

def scan(root):
    hits = []
    for folder, _, files in os.walk(root):
        for name in files:
            path = os.path.join(folder, name)
            try:
                lines = open(path, encoding="utf-8").read().splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for no, line in enumerate(lines, 1):
                for pat, why in PATTERNS.items():
                    if re.search(pat, line):
                        hits.append((os.path.relpath(path, root), no, pat, why))
    return hits

days_left()

# Demo on a throwaway folder; point scan() at your own repo instead.
with tempfile.TemporaryDirectory() as demo:
    os.makedirs(os.path.join(demo, ".github", "workflows"))
    open(os.path.join(demo, "app.py"), "w").write(
        'MAIN = "claude-sonnet-4-5"\nCHEAP = "gemini-2.5-flash-lite"\nOLD = "gemini-2.5-flash"\n')
    open(os.path.join(demo, ".github", "workflows", "bot.yml"), "w").write(
        "on:\n  pull_request_target:\n")
    print()
    for f, no, pat, why in scan(demo):
        label = pat.split("(?")[0].replace("\\", "")
        print("%s:%d  %s  -> %s" % (f, no, label, why))
```

Kết quả trong lần chạy này (macOS, Python 3.15.2, ngày 2026-12-06):

```text
2026-11-30  PAST           Claude API: claude-sonnet-4-5 retired (requests error)
2026-12-01  PAST           Gemini API: gemini-2.5-pro and gemini-2.5-flash rerouted
2026-12-02  PAST           GitHub Actions: pull_request_target blocked in affected public repos
2026-12-15    9 days left  Gemini: gemini-4-argon leaves AI Studio
2027-01-12   37 days left  Copilot: targeted organization model rules removed
2027-01-22   47 days left  Claude API: claude-opus-4-5 retired

app.py:1  claude-sonnet-4-5  -> retired 2026-11-30, move to Claude Sonnet 5.5
app.py:3  gemini-2.5-flash  -> deprecated 2026-12-01, now routed to gemini-3.5-flash-lite
.github/workflows/bot.yml:2  pull_request_target  -> check GitHub Policy insights
```

Dòng 2 của `app.py` (mô hình `-lite`) đúng là không bị gắn cờ. Để quét dự án của bạn, thay khối demo bằng `for hit in scan("/duong/dan/repo"): print(hit)`. Một kết quả khớp chỉ là lời nhắc xem lại, chưa chắc là lỗi: chuỗi nằm trong ghi chú hay dữ liệu test thì không sao.

## Đi sâu hơn: những điều changelog không nói

**Chuyển hướng lặng lẽ là thay đổi chất lượng mà bạn không hề duyệt.** Tên mô hình báo lỗi thì bạn biết ngay. Bị chuyển hướng thì không. Google ghi rằng yêu cầu gửi tới `gemini-2.5-pro` sẽ đi sang `gemini-3.8-flash`. Mô hình đó tốt hơn hay tệ hơn cho việc của bạn, changelog không trả lời được. Ý kiến của chúng tôi: hãy coi mô hình bị chuyển hướng như một mô hình mới. Chạy lại bộ đánh giá nhỏ bạn tin (dù chỉ 20 prompt đã lưu kèm đáp án mong đợi) và ghi lại tên mô hình mà API báo về, chứ không phải tên bạn gửi đi.

**Giá niêm yết thấp hơn chưa chắc tốn ít hơn.** Có hai ví dụ ngay trong danh sách. Claude Sonnet 5.5 có giá mỗi token thấp hơn 4.5, nhưng trang giá của Anthropic ghi bộ tách token mới cho ra khoảng 30% token nhiều hơn với cùng văn bản. Gemini 4 Carbon giữ nguyên tên nhưng đã hết giá giới thiệu. Trong cả hai trường hợp, con số duy nhất đáng tin là chi phí đo được cho mỗi việc hoàn thành. Cách tính có trong bài [ước tính chi phí AI agent](@guide:agent-cost).

**Đổi mặc định đánh vào tự động hóa trước tiên.** Việc chặn `pull_request_target` và việc GitHub tự chuyển quy tắc mô hình của Copilot đều đổi điều xảy ra khi không ai nhìn. Con người thấy banner cảnh báo; bot thì chỉ âm thầm hỏng, hoặc tệ hơn, được cấp thêm quyền. Vì vậy bài này xếp chúng trên các bản ra mắt hào nhoáng.

**Những gì còn chưa rõ.** Changelog không nói các tên Gemini bị chuyển hướng sẽ còn được chuyển trong bao lâu trước khi báo lỗi, các mô hình OpenAI hiện có có giữ Flex processing không khi mô hình mới thì không, và quét phụ thuộc của Copilot tốn thêm bao nhiêu credit trên thực tế. Chúng tôi để đây là câu hỏi mở, không phải dữ kiện.

## Chúng tôi tổng hợp thế nào (ghi chú phương pháp)

- **Trang đã đọc ngày 2026-12-06:** ghi chú phát hành và trang giá của Claude API, trang releases của Claude Code trên GitHub (ngày lấy từ đây, vì tệp CHANGELOG.md chỉ ghi số phiên bản), changelog của OpenAI API, changelog của Gemini API, changelog GitHub lọc theo Copilot cùng ba bài riêng lẻ, và ghi chú phát hành của n8n. Mục mới nhất ở mọi nguồn đều đề ngày 2026-12-04 hoặc sớm hơn.
- **Cách lọc:** bỏ các mục cũ hơn khoảng 45 ngày (ví dụ thay đổi bộ lập lịch của n8n 2.45 ngày 20/10) và các bản ra mắt không bắt người dùng hiện tại làm gì. Mọi dữ kiện còn lại đều được đối chiếu với nội dung trang; chúng tôi không dùng báo chí hay mạng xã hội.
- **Những gì không làm:** chúng tôi không gọi API nào trong số này và không đo chất lượng mô hình. Thứ duy nhất chúng tôi chạy là script thư viện chuẩn ở trên, trên một thư mục demo.
- **Để kiểm tra lại:** mở năm trang changelog trong danh sách nguồn và tìm các tên trong script. Với Claude Code, `claude --version` cho biết bạn đang cài bản nào; trang releases cho biết bản mới nhất. Với việc Gemini chuyển hướng, metadata trong phản hồi của chính bạn cho biết mô hình nào thật sự trả lời.

## Bẫy thường gặp, và khi nào bài này không áp dụng

- **Đọc bài sau giữa tháng 1/2027.** Hai mốc hạn rơi vào 2027-01-12 và 2027-01-22. Sau đó danh sách thành lịch sử; hãy dùng ghi chú phương pháp để tự lập danh sách mới.
- **Dùng qua nền tảng đám mây đối tác thay vì API của hãng.** Trang giá của Anthropic ghi mô hình Claude đã khai tử có thể vẫn còn trên một số nền tảng đám mây như Amazon Bedrock. Nếu gọi Claude qua đối tác, hãy xem trang ngừng hỗ trợ của chính đối tác đó.
- **Tưởng mọi mô hình Gemini 2.5 đều bị ảnh hưởng.** Không phải; `gemini-2.5-flash-lite` vẫn còn.
- **Coi quét giấy phép của Copilot là đủ tuân thủ.** Nó dùng danh sách dựng sẵn, không phải chính sách của công ty bạn.
- **So ứng dụng chat chứ không phải API.** Phần lớn mục ở đây là thay đổi của API và công cụ lập trình. Nếu bạn chỉ dùng ứng dụng chat, bài [ChatGPT, Claude hay Gemini](@guide:compare) hợp hơn.

## Nguồn

Kiểm tra lần cuối: 2026-12-06.

- [Claude API - ghi chú phát hành](https://platform.claude.com/docs/en/release-notes/overview)
- [Claude API - bảng giá](https://platform.claude.com/docs/en/about-claude/pricing)
- [Claude Code - các bản phát hành trên GitHub](https://github.com/anthropics/claude-code/releases)
- [OpenAI API - changelog](https://developers.openai.com/changelog)
- [Gemini API - changelog](https://aistudio.google.com/docs/changelog)
- [GitHub changelog - Copilot code review quét phụ thuộc](https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/)
- [GitHub changelog - chặn pull_request_target mặc định](https://blog.github.com/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)
- [GitHub changelog - ngừng quy tắc mô hình theo tổ chức](https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview/)
- [n8n - ghi chú phát hành](https://docs.n8n.io/release-notes/)

## Câu hỏi thường gặp

### Thay đổi nào dễ làm hỏng ứng dụng của tôi nhất lúc này?

Việc khai tử Claude Sonnet 4.5, vì gọi tới nó giờ đã báo lỗi. Kế đến là việc chuyển hướng Gemini 2.5 Pro và Flash: không báo lỗi, nhưng mô hình trả lời đã khác.

### gemini-2.5-flash-lite có bị ngừng không?

Không. Changelog của Google ghi `gemini-2.5-flash-lite` không bị ngừng. Chỉ `gemini-2.5-pro` và `gemini-2.5-flash` ngừng hỗ trợ từ 2026-12-01.

### Chuyển từ Sonnet 4.5 sang Sonnet 5.5 có giảm hóa đơn không?

Có thể. Giá niêm yết thấp hơn (2/10 so với 3/15 USD mỗi triệu token), nhưng Anthropic ghi mô hình mới tạo ra khoảng 30% token nhiều hơn cho cùng văn bản. Hãy đo token trên prompt của bạn trước và sau khi chuyển.

### Sao nhật ký tháng 12 lại có mục từ tháng 11?

Bài gom những thay đổi bạn vẫn phải xử lý trong tháng 12. Mục cũ tới khoảng 45 ngày được giữ nếu có hạn chót hoặc thay đổi gây vỡ.

### Bài này có được cập nhật thường xuyên không?

Đây là ảnh chụp có ngày cho tháng 12/2026. Mỗi mục có ngày và đường dẫn nguồn riêng, nên bạn tự kiểm tra được xem có gì thay đổi chưa.
