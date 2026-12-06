---
id: ai-regex
title: Viết regex bằng AI và kiểm thử trước khi dùng
seo_title: Viết regex bằng AI và kiểm thử trước khi dùng
description: Cách nhờ AI viết regex, rồi kiểm thử bằng mã Python chạy được: ca phải khớp, ca phải từ chối, bẫy ẩn và mẫu chạy quá chậm.
order: 224
category: prompting
tags: regex|lập trình với AI|kiểm thử
tagkeys: regex|ai-coding|ai-testing
flow: Mô tả định dạng>Liệt kê ví dụ>Nhờ AI viết mẫu>Chạy kiểm thử>Đo ca xấu nhất
glance: Hỏi kèm=ví dụ khớp và không khớp|Kiểm tra bằng=re.fullmatch|Đề phòng=quay lui quá chậm
anchors: viết regex bằng AI|kiểm thử regex|biểu thức chính quy cho người mới|nhờ AI viết regex
sources: Tài liệu Python: module re|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Người mới
value: Bộ kiểm thử thư viện chuẩn cho thấy một regex trông đúng vẫn nhận hai chuỗi đáng bị từ chối, và phép thử thời gian bắt mẫu chạy mãi không xong.
format: mini-project
opening: command-or-code
date: 2027-02-16
publish_at: 2027-02-16T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

```text
^ORD-\d{4}-\d{4}$
```

Dòng trên trông như mẫu đúng cho mã đơn hàng kiểu `ORD-2026-0042`. Nhưng trong Python, dùng với `re.match`, nó còn nhận cả mã có thêm dấu xuống dòng ở cuối, và mã gõ bằng chữ số Ả Rập - Ấn Độ. Vì vậy, muốn **viết regex bằng AI** cho chắc, hãy đưa cho AI định dạng chính xác kèm ví dụ phải khớp và không được khớp, nói rõ ngôn ngữ sẽ chạy, rồi chạy các ví dụ đó như bài kiểm thử trước khi cho mẫu đụng vào dữ liệu thật. Ngoài ra, đo thời gian chạy với một chuỗi dài gần khớp.

Bài này dựng bộ kiểm thử đó trong một tệp Python, chỉ dùng thư viện chuẩn, không cần mạng.

## Vì sao regex do AI viết cần kiểm thử

Biểu thức chính quy rất cô đặc. Chỉ đổi một ký tự là tập chuỗi được nhận đã khác, và mẫu sai thường không báo lỗi gì. Nó chỉ lặng lẽ cho dữ liệu xấu đi qua hoặc loại dữ liệu tốt. Trợ lý AI có thể đưa ra mẫu đọc rất hợp lý mà vẫn thiếu quy tắc của bạn, giống như khi nó [nói sai một cách tự tin](@guide:hallucination). Nó cũng không thể biết quy tắc bạn chưa nói.

Tin tốt là regex thuộc loại dễ kiểm tra nhất. Với mỗi đầu vào, kết quả chỉ là có hoặc không. Bạn không cần tin lời giải thích đi kèm, bạn cần ca thử.

## Bước 1: viết quy tắc trước khi viết prompt

Dành một phút ghi lại định dạng bằng câu thường. Với mã đơn hàng:

- Bắt đầu bằng ba chữ hoa `ORD`.
- Tiếp theo là dấu gạch, bốn chữ số, dấu gạch, bốn chữ số.
- Chữ số chỉ gồm 0 đến 9.
- Trước và sau không được có gì, kể cả dấu cách và xuống dòng.

Sau đó liệt kê ví dụ ở cả hai phía. Ca phải từ chối quan trọng hơn cả, vì một mẫu nhận mọi thứ vẫn qua được mọi ví dụ phải khớp.

| Đầu vào | Phải khớp | Quy tắc được thử |
| --- | --- | --- |
| `ORD-2026-0042` | Có | Ca bình thường |
| chuỗi rỗng | Không | Chưa nhập gì |
| `ORD-2026-42` | Không | Thiếu chữ số |
| `ORD-2026-00421` | Không | Thừa chữ số |
| `ord-2026-0042` | Không | Chữ thường |
| mã có thêm dấu cách | Không | Ký tự thừa ở cuối |
| mã có thêm xuống dòng | Không | Ngắt dòng ở cuối |
| chữ số Ả Rập - Ấn Độ | Không | "Chữ số" rộng hơn 0-9 |

## Bước 2: hỏi AI

Nói rõ ngôn ngữ hoặc công cụ sẽ chạy mẫu, vì các "phương ngữ" regex khác nhau. Mẫu viết cho JavaScript có thể chạy khác trong Python, trong cơ sở dữ liệu hay trong trình soạn thảo.

```text
Viết biểu thức chính quy cho Python 3, dùng với re.fullmatch.
Định dạng: ORD, gạch nối, 4 chữ số, gạch nối, 4 chữ số. Chỉ nhận số ASCII 0-9.
Phải khớp: ORD-2026-0042, ORD-1999-0000
KHÔNG được khớp: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (thừa dấu cách)
Tránh lặp lồng nhau. Giải thích mỗi phần bằng một dòng.
Sau đó nêu thêm năm đầu vào có thể làm mẫu của bạn sai.
```

[Hướng dẫn viết prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) coi ví dụ là một trong những cách đáng tin cậy nhất để định hướng đầu ra, và gợi ý nhờ mô hình tự soát theo tiêu chí kiểm thử. Việc đó có ích, nhưng mô hình tự soát không phải là kiểm thử. Dòng cuối của prompt chỉ để lấy thêm ý tưởng ca thử. Kết quả mong đợi của từng ca phải do bạn tự quyết. Xem thêm [cách viết prompt tốt hơn](@guide:prompts), hoặc soạn bằng [công cụ dựng prompt](/vi/apps/prompt-builder/).

Đừng dán dữ liệu khách hàng thật làm ví dụ. Hãy bịa giá trị có cùng hình dạng, như [checklist dùng AI an toàn](@res:safety) khuyên với dữ liệu riêng tư nói chung.

## Bước 3: chạy kiểm thử

Trong tệp dưới đây, `DRAFT` là mẫu **được viết tay để minh họa một câu trả lời đầu tiên trông hợp lý**. Không mô hình nào sinh ra nó và nó không đánh giá sản phẩm nào. Hãy thay bằng mẫu mà trợ lý của bạn trả về. Lưu thành `regex_test.py` rồi chạy `python3 regex_test.py`.

```python
import re
import subprocess
import sys

# DRAFT là mẫu viết tay, giống một câu trả lời đầu tiên; không phải đầu ra của mô hình.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Chạy khớp trong tiến trình con để có thể dừng mẫu chạy quá lâu."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Kết quả in ra:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

Lần chạy mất khoảng hai giây vì mẫu nguy hiểm bị dừng khi hết thời gian chờ.

## Bước 4: đọc hai ca trượt

**Dấu xuống dòng.** [Tài liệu Python](https://docs.python.org/3/library/re.html) ghi rằng `$` khớp ở cuối chuỗi, hoặc ngay trước ký tự xuống dòng nằm cuối chuỗi. Vì vậy `^...$` với `re.match` nhận cả mã còn dính ngắt dòng. `re.fullmatch` đòi cả chuỗi phải khớp, đúng thứ một bộ kiểm tra đầu vào cần.

**Chữ số.** Cũng tài liệu đó cho biết với mẫu dạng chuỗi văn bản, `\d` khớp mọi chữ số thập phân Unicode, không chỉ 0 đến 9. Khi hệ thống phía sau chỉ hiểu số thường, hãy viết `[0-9]` hoặc dùng cờ `re.ASCII`.

Nếu chỉ thử ca bình thường, bạn sẽ không thấy lỗi nào. Hai lỗi lộ ra vì danh sách ca thử được viết từ quy tắc, chứ không suy ngược từ mẫu.

Nếu bạn thật sự muốn nhận chữ số Unicode, hãy đổi giá trị mong đợi trong danh sách. Bộ thử ghi lại quyết định của bạn, nó không quyết thay bạn.

## Bước 5: đo ca xấu nhất

Có mẫu đúng mà vẫn nguy hiểm. Nhiều bộ máy regex làm việc theo kiểu quay lui (backtracking): khi khớp thất bại, chúng thử cách chia chuỗi khác. [Trang của OWASP về ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) giải thích rằng với một số mẫu, số đường phải thử tăng theo hàm mũ khi chuỗi dài ra. Dấu hiệu là một nhóm được lặp mà bên trong còn lặp tiếp, hoặc các nhánh chọn chồng lấn, ví dụ `(a+)+$`.

`(\w+\s?)+` mang đúng hình dạng đó. Dấu cách là tùy chọn nên một dãy chữ có thể chia cho các vòng lặp theo vô số cách. Với 40 chữ rồi một dấu `!`, phép khớp không xong trong hai giây cho phép. Bản viết lại `\w+(?:\s\w+)*` bắt buộc có dấu phân cách trước mỗi từ mới, nhờ đó không còn mơ hồ.

Hai mẫu không giống hệt nhau: mẫu nguy hiểm nhận dấu cách ở cuối, mẫu an toàn hơn thì không. Mỗi lần đổi mẫu vì tốc độ, hãy chạy lại các ca phải khớp và phải từ chối để biết còn điều gì khác đã thay đổi.

Phép thử thời gian chỉ là bằng chứng với những đầu vào bạn đã thử, không phải chứng minh tuyệt đối. Hãy thử chuỗi dài của từng nhóm ký tự mà mẫu lặp lại, kết thúc bằng một ký tự buộc khớp thất bại.

## Nhờ sửa, đừng nhờ đoán lại

Khi một ca trượt, hãy gửi lại mẫu, đầu vào gây lỗi, điều đã xảy ra và điều bạn mong đợi:

```text
Mẫu: ^ORD-\d{4}-\d{4}$  dùng với re.match
Đầu vào: "ORD-2026-0042\n"  kết quả: khớp  mong đợi: không khớp
Chỉ sửa lỗi này và chỉ ra phần nào gây ra.
```

Sửa xong, hãy chạy lại **toàn bộ** ca. Sửa chỗ này có thể làm hỏng chỗ khác. Đây cũng là thói quen [kiểm thử trước khi đổi prompt](@guide:llm-eval), chỉ rẻ hơn, vì việc chấm đúng sai ở đây là tuyệt đối.

Hãy để tệp ca thử ngay cạnh mã nguồn. Sau này ai sửa mẫu thì các quy tắc cũ vẫn được kiểm tra. Nếu bạn dùng trợ lý lập trình ngay trong dự án, bài [Claude Code cho người mới](@guide:claude-code) cho biết cách để nó tự chạy tệp; hãy đọc các chỗ nó sửa ca thử kỹ như đọc chỗ nó sửa mẫu.

## Khi nào không nên dùng regex

Dùng trình phân tích hoặc thư viện khi dữ liệu lồng nhiều tầng hoặc có ngữ pháp công bố, như HTML, JSON hay CSV có trường trong ngoặc kép. Với ngày tháng, regex kiểm tra được hình dạng chứ không biết không có ngày 30 tháng 2; hãy phân tích bằng `datetime`. Với địa chỉ email, một phép kiểm tra hình dạng đơn giản cộng với thư xác nhận cho bạn biết nhiều hơn một mẫu rất dài.

## Đi sâu hơn

**Ký tự thoát.** Viết mẫu Python dưới dạng chuỗi thô `r"..."` để dấu gạch chéo ngược tới được bộ máy regex nguyên vẹn. Nếu ghép mẫu từ chữ người dùng nhập, cho phần đó qua `re.escape`.

**Giới hạn độ dài.** Kiểm tra độ dài trước khi khớp. Đó là cách rẻ để hạn chế thiệt hại khi mẫu chạy chậm, nhưng mẫu hàm mũ vẫn có thể treo với chuỗi ngắn, như ca 40 chữ ở trên.

**Đầu vào ngẫu nhiên.** Ngoài ca chọn tay, hãy sinh nhiều chuỗi từ các ký tự của định dạng và so regex với một phép kiểm tra thứ hai, đơn giản hơn, viết bằng `split` và `isdigit`. Nhớ rằng `isdigit` cũng nhận số ngoài ASCII, nên kiểm tra thêm `isascii`.

**Dấu tiếng Việt.** Chữ có dấu có thể được mã hóa theo hai cách (dựng sẵn hoặc tổ hợp). Nếu mẫu của bạn khớp tên người, hãy chuẩn hóa bằng `unicodedata.normalize("NFC", text)` và thêm cả hai dạng vào ca thử.

**Bộ máy khác.** Tệp này chỉ kiểm tra hành vi của Python. Mẫu chạy trên trình duyệt hay cơ sở dữ liệu thì phải chạy ca thử ngay ở đó.

## Những điều cần nhớ
- Viết quy tắc và ca từ chối trước khi đọc mẫu AI đưa ra.
- Kiểm tra đầu vào bằng `re.fullmatch`, dùng `[0-9]` khi chỉ muốn số ASCII.
- Thấy lặp lồng nhau hoặc chồng lấn thì phải đo thời gian.
- Sau mỗi thay đổi, dù nhỏ, hãy chạy lại mọi ca.
- Giữ tệp ca thử cạnh đoạn mã dùng mẫu.

## Câu hỏi thường gặp

### AI giải thích rõ ràng thì tin được chưa?

Không thể chỉ dựa vào lời giải thích. Một lời giải thích rõ ràng có thể chỉ mô tả ý định của người viết, chứ không phải điều bộ máy thực sự làm. Hãy chạy ca thử.

### Cần bao nhiêu ca thử?

Không có con số cố định. Mỗi quy tắc cần ít nhất một đầu vào chỉ vi phạm riêng quy tắc đó, cộng thêm chuỗi rỗng, ký tự thừa ở hai đầu và một chuỗi dài gần khớp.

### Dán dữ liệu của mình vào prompt có an toàn không?

Nên dùng giá trị bịa cùng hình dạng. Đọc điều khoản dữ liệu của dịch vụ trước khi chia sẻ thứ thật. Cách trang này dùng AI nằm ở [trang công khai nội dung AI](@page:ai).

### Không dùng Python thì sao?

Cách làm không đổi: danh sách đầu vào kèm kết quả mong đợi, chạy trên chính bộ máy sẽ dùng mẫu.

Việc tiếp theo: chọn một định dạng trong công việc của bạn và làm thử. Bạn làm xong khi nói được mỗi ca từ chối đang bảo vệ quy tắc nào.
