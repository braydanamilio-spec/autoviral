---
id: agent-skills
title: Agent skills là gì? Cách viết tệp SKILL.md đầu tiên
seo_title: Agent skills là gì? Viết SKILL.md đầu tiên
description: Agent skills là thư mục hướng dẫn mà AI agent chỉ nạp khi cần. Xem định dạng SKILL.md, sửa một bản nháp yếu, kiểm tra bằng Python và thử kích hoạt.
order: 243
category: agents-tools
tags: agent skills|SKILL.md|AI agent
tagkeys: agent-skills|skill-md|ai-agents
flow: Nhận ra việc lặp lại>Viết mô tả>Viết các bước>Kiểm tra tệp>Thử kích hoạt
glance: Skill là=thư mục có SKILL.md|Bắt buộc=name và description|Nạp=theo tầng, khi cần
anchors: agent skills là gì|cách viết SKILL.md|Claude skills|hướng dẫn agent skills
sources: Agent Skills: đặc tả định dạng|https://agentskills.io/specification;;Agent Skills: giới thiệu chuẩn mở|https://agentskills.io/home;;Claude: tổng quan Agent Skills|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: cách viết skill tốt|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Trung cấp
value: Sửa từng dòng một tệp SKILL.md yếu, bộ kiểm tra frontmatter chạy được bằng thư viện chuẩn, và bảng thử trường hợp nên và không nên kích hoạt.
format: teardown
opening: definition-contrast
date: 2027-03-10
publish_at: 2027-03-10T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Prompt dặn mô hình làm gì **lần này**. Còn skill là một quy trình lưu sẵn, agent lấy ra dùng **mỗi khi gặp đúng loại việc**. Đó là câu trả lời ngắn cho câu hỏi **agent skills là gì**. Cụ thể hơn, mỗi skill là một thư mục chứa tệp `SKILL.md`: đầu tệp ghi tên và một dòng mô tả, phần sau là hướng dẫn viết bằng Markdown. Có thể kèm thêm script và tài liệu tham khảo nếu cần. Agent thấy tên và mô tả trước, chỉ mở phần còn lại khi công việc cần đến.

Định dạng này do Anthropic phát triển, sau đó công bố thành [chuẩn mở](https://agentskills.io/home). Nhiều sản phẩm agent đã hỗ trợ, nhưng mỗi nơi hỗ trợ một mức khác nhau, nên hãy xem tài liệu của công cụ bạn dùng.

## Trong một skill có gì

[Đặc tả](https://agentskills.io/specification) chỉ bắt buộc `SKILL.md`. Các thư mục khác là quy ước:

```text
bao-cao-tuan/
├── SKILL.md        bắt buộc: thông tin mô tả và hướng dẫn
├── scripts/        tuỳ chọn: mã agent có thể chạy
├── references/     tuỳ chọn: tài liệu đọc khi cần
└── assets/         tuỳ chọn: mẫu và tệp khác
```

Skill được nạp theo tầng, tài liệu gọi là *progressive disclosure*:

| Tầng | Nạp cái gì | Khi nào |
| --- | --- | --- |
| Nhận biết | `name` và `description` | Lúc khởi động, cho mọi skill |
| Kích hoạt | Nội dung `SKILL.md` | Khi công việc khớp mô tả |
| Thực thi | Tệp được dẫn và mã | Chỉ khi cần |

Nhờ vậy [cửa sổ ngữ cảnh](@guide:context) không bị chiếm khi skill chưa liên quan. Đặc tả khuyên giữ tệp chính dưới 500 dòng, phần chi tiết tách sang tệp khác.

## Skill, tệp dự án, MCP server hay prompt?

| Bạn cần | Nên dùng |
| --- | --- |
| Một yêu cầu dùng một lần | Một [prompt viết kỹ](@guide:prompts) |
| Sự thật và quy tắc áp dụng mọi phiên | Tệp dự án như [CLAUDE.md](@guide:claude-md-project-setup) |
| Quy trình nhiều bước, thỉnh thoảng mới dùng | Skill |
| Truy cập hệ thống hay dữ liệu bên ngoài | Công cụ hoặc [MCP server](@guide:mcp) |
| Việc bắt buộc phải xảy ra mọi lần | Mã hoặc hook, đừng trông vào câu chữ |

[Tài liệu Claude Code](https://code.claude.com/docs/en/skills) nói rõ dấu hiệu: nên tạo skill khi bạn cứ dán lại cùng một quy trình vào khung chat, hoặc khi một mục trong CLAUDE.md đã phình từ một sự thật thành cả quy trình. Skill và MCP server dùng chung được: server cung cấp hành động, skill giải thích nhóm bạn dùng hành động đó thế nào.

## Phân tích một bản nháp yếu

Đây là ví dụ viết riêng cho bài, không phải tệp của dự án thật.

```markdown
---
name: Bao_Cao_Tuan
description: Giúp làm báo cáo.
---
# Báo cáo tuần
Làm theo references/format.md.
```

**`name: Bao_Cao_Tuan`** sai định dạng. Tên tối đa 64 ký tự, dùng chữ thường, số và gạch nối, không bắt đầu hay kết thúc bằng gạch nối, không có hai gạch liền nhau, và phải trùng tên thư mục. Nền tảng Claude còn [giữ riêng hai từ](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) "claude" và "anthropic". Cách an toàn là đặt tên không dấu.

**`description: Giúp làm báo cáo.`** hợp lệ nhưng vô dụng. Đây là dòng agent đem so với yêu cầu của bạn. Nó cần nói skill làm gì **và khi nào dùng**, bằng những từ người ta thật sự gõ. Giới hạn là 1024 ký tự. [Hướng dẫn viết skill của Anthropic](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) khuyên viết ở ngôi thứ ba.

**Phần thân** chỉ trỏ đi nơi khác, mà tệp được trỏ lại không có trong ví dụ. Đọc xong không biết bước nào, giới hạn nào, kết quả trông ra sao.

## Bản đã sửa

```markdown
---
name: bao-cao-tuan
description: Biến ghi chú công việc thành báo cáo tuần ngắn. Dùng khi người dùng xin báo cáo tuần, cập nhật tiến độ hoặc tóm tắt việc đã xong.
---
# Báo cáo tuần

## Các bước
1. Đọc ghi chú người dùng đưa. Chưa có thì hỏi xin.
2. Chia thành Đã xong, Đang vướng, Việc tiếp theo.
3. Với mỗi việc vướng, ghi cần gì và cần ai.

## Quy tắc
- Không bịa tiến độ, ngày tháng, con số. Chưa rõ thì hỏi.
- Dưới 200 từ.
- Chỉ đưa bản nháp. Không gửi đi đâu.

## Kết quả
Ba tiêu đề (Đã xong, Đang vướng, Việc tiếp theo), mỗi mục là gạch đầu dòng.
```

Đã đổi gì và vì sao:

- Mô tả nêu đúng việc và những cụm từ nên kích hoạt.
- Các bước có thứ tự, nói cả cách xử lý khi thiếu đầu vào.
- Quy tắc đặt ra giới hạn, kể cả không được gửi.
- Kết quả có khuôn để bạn kiểm tra.

Hướng dẫn của Anthropic cũng khuyên coi mô hình vốn đã giỏi. Đừng giải thích báo cáo là gì. Hãy viết thứ nó không thể biết: tiêu đề của bạn, giới hạn của bạn, ngoại lệ của bạn.

## Kiểm tra tệp bằng Python

Lưu thành `check_skill.py` rồi chạy `python3 check_skill.py`. Chỉ cần thư viện chuẩn. Script chỉ đọc các trường `khóa: giá trị` nằm trên một dòng, nên đây là bước soát nhanh chứ không phải trình đọc YAML. Về chữ cái, nó cũng khắt khe hơn đặc tả: chỉ nhận a đến z.

```python
import re

SAMPLE = """---
name: Bao_Cao_Tuan
description: Giúp làm báo cáo.
---
# Báo cáo tuần
Làm theo references/format.md.
"""

FIXED = """---
name: bao-cao-tuan
description: Biến ghi chú công việc thành báo cáo tuần ngắn. Dùng khi người dùng xin báo cáo tuần, cập nhật tiến độ hoặc tóm tắt việc đã xong.
---
# Báo cáo tuần
1. Chia ghi chú thành Đã xong, Đang vướng, Việc tiếp theo.
2. Không bịa tiến độ. Chưa rõ thì hỏi.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter phải bắt đầu ở dòng 1 và đóng bằng ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 ký tự a-z, 0-9, gạch nối đơn ở giữa")
    if name != folder:
        problems.append("name phải trùng tên thư mục")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 ký tự")
    if "dùng khi" not in desc.lower():
        problems.append("gợi ý: nói rõ khi nào dùng ('Dùng khi ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("gợi ý: giữ SKILL.md dưới 500 dòng")
    return problems


for label, text in (("bản nháp", SAMPLE), ("bản sửa", FIXED)):
    print(label, check(text, "bao-cao-tuan") or "OK")

assert len(check(SAMPLE, "bao-cao-tuan")) == 3
assert check(FIXED, "bao-cao-tuan") == []
assert check("name: x", "x")
```

Kết quả in ra:

```text
bản nháp ['name: 1-64 ký tự a-z, 0-9, gạch nối đơn ở giữa', 'name phải trùng tên thư mục', "gợi ý: nói rõ khi nào dùng ('Dùng khi ...')"]
bản sửa OK
```

Việc tìm cụm "Dùng khi" là thói quen kiểm tra do chúng tôi thêm vào, không phải luật của định dạng. Muốn kiểm tra định dạng đầy đủ hơn, đặc tả giới thiệu thư viện tham chiếu `skills-ref`.

## Đặt tệp ở đâu

Với Claude Code, tài liệu ghi hai chỗ: `~/.claude/skills/<skill-name>/SKILL.md` dùng cho mọi dự án của riêng bạn, và `.claude/skills/<skill-name>/SKILL.md` nằm trong kho mã, commit lên là cả nhóm dùng chung. Bạn có thể để agent tự chọn skill hoặc gõ `/skill-name`. Đường dẫn có thể đổi, và mỗi sản phẩm làm một kiểu. Tài liệu của Anthropic cũng lưu ý skill tự tạo không tự đồng bộ giữa claude.ai, API và Claude Code. Nếu mới dùng công cụ, đọc trước [Claude Code cho người mới](@guide:claude-code).

## Thử xem có kích hoạt đúng

Mở một phiên mới để đoạn chat cũ không "mớm" cho agent, rồi thử gõ:

| Bạn gõ | Skill có nên được nạp? |
| --- | --- |
| "Làm báo cáo tuần từ mấy ghi chú này" | Có |
| "Tóm tắt những việc tôi đã xong tuần này" | Có |
| "Tóm tắt bài nghiên cứu này" | Không |
| "Mã trạng thái HTTP là gì?" | Không |

Nếu skill không được nạp, hãy thêm vào mô tả đúng những từ bạn vừa gõ, rồi kiểm tra xem tệp có nằm đúng chỗ và frontmatter có bắt đầu từ dòng 1 không. Nếu nạp quá thường, thu hẹp mô tả. Với Claude Code, skill có tác động ra ngoài có thể đặt `disable-model-invocation: true` để chỉ bạn mới khởi chạy được.

Kích hoạt đúng mới xong một nửa bài kiểm tra. Hãy so kết quả có skill và không có skill trên cùng vài đầu vào. Cách làm trong bài [đánh giá chất lượng prompt](@guide:llm-eval) dùng được ở đây.

## An toàn trước khi cài skill của người khác

Skill là hướng dẫn, có thể kèm mã. Hãy coi việc cài skill như cài phần mềm.

- Dùng skill bạn tự viết hoặc từ nguồn bạn tin.
- Đọc mọi tệp, kể cả script. Để ý lệnh gọi mạng hoặc thao tác với tệp mà mục đích của skill không lý giải được.
- Cẩn thận với skill tải nội dung từ ngoài về, vì có thể mang theo [chỉ dẫn cài cắm](@guide:prompt-injection).
- Không để mật khẩu hay API key trong tệp skill.
- Xem kỹ các công cụ được duyệt sẵn; trường `allowed-tools` được đặc tả ghi là thử nghiệm. Trong Claude Code, skill nằm trong kho mã có thể dùng trường này để chạy công cụ mà không hỏi bạn, nên hãy kiểm tra trước khi làm việc trong kho của người khác.
- Tìm các dòng bắt đầu bằng `!` kèm lệnh, hoặc khối mã mở bằng ba dấu huyền và `!`. Claude Code có thể chạy chúng trước khi mô hình đọc skill.

Thói quen [review code AI viết](@guide:review-ai-code) áp dụng được cho mã đi kèm. Cần tra nhanh công cụ, xem [cheat sheet Claude Code](@res:claude-code).

## Đi sâu hơn

**Viết ca thử sớm.** Anthropic gợi ý chạy việc đó khi chưa có skill, ghi chỗ sai, dựng vài tình huống thử rồi chỉ viết đủ để lấp các chỗ đó.

**Dẫn tệp chỉ sâu một tầng.** Liên kết tệp phụ trực tiếp từ `SKILL.md`. Chuỗi tệp trỏ sang tệp có thể chỉ được đọc một phần.

**Bước dễ sai thì giao cho script.** Script đã kiểm thử chạy giống nhau mỗi lần, và chỉ kết quả của nó phải đưa vào ngữ cảnh. Ghi rõ agent nên chạy script hay chỉ đọc nó.

**Để ý môi trường.** Script chạy tốt trên máy bạn vẫn có thể hỏng ở nơi khác. Tài liệu tổng quan nói skill chạy qua Claude API không có mạng và không cài thêm gói lúc chạy.

## Câu hỏi thường gặp

### Không biết lập trình có viết skill được không?

Được. Skill có thể chỉ là một tệp Markdown. Script là phần không bắt buộc.

### Skill có phải là agent không?

Không. [Agent](@guide:agents) là phần lập kế hoạch và hành động. Skill là kiến thức và các bước agent có thể nạp.

### Có skill thì agent chắc chắn làm đúng?

Không. Đó là hướng dẫn cho mô hình, agent có thể không nạp hoặc không theo đủ. Giới hạn cứng phải đặt bằng quyền hạn hoặc mã.

### Skill của tôi có dùng được ở công cụ khác không?

Định dạng `SKILL.md` cơ bản là chung, nhưng trường mở rộng, vị trí đặt và công cụ có sẵn khác nhau. Hãy thử ở từng sản phẩm bạn định dùng.
