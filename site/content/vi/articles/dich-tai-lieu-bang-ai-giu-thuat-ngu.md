---
id: ai-translation
title: Dịch tài liệu bằng AI, giữ thuật ngữ nhất quán
description: Chốt bảng thuật ngữ trước, dịch từng phần kèm bảng đó, rồi kiểm tra thuật ngữ và con số bằng mã. Có script Python chạy offline.
order: 222
category: workflows
tags: dịch tài liệu|thuật ngữ|AI
tagkeys: ai-translation|glossary|documents
flow: Lấy văn bản>Chốt thuật ngữ>Dịch từng phần>Kiểm tra bằng mã>Người đọc duyệt
glance: Cốt lõi=bảng thuật ngữ đã duyệt|Kiểm tra=thuật ngữ, con số, biến giữ chỗ|Vẫn cần=người đọc được ngôn ngữ đích
anchors: dịch tài liệu bằng AI|dịch AI giữ thuật ngữ|bảng thuật ngữ dịch thuật|AI dịch văn bản dài
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Người mới
value: Quy trình lấy bảng thuật ngữ làm gốc, kèm script kiểm tra chỉ dùng thư viện chuẩn, đã chạy thử, xử lý được thuật ngữ lồng nhau, con số và biến giữ chỗ.
format: mistakes
opening: mistake
date: 2027-02-12
publish_at: 2027-02-12T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Lỗi thường gặp nhất là dán cả một tài liệu dài vào khung chat rồi bảo AI dịch, mà không kèm danh sách thuật ngữ nào. Muốn **dịch tài liệu bằng AI** mà thuật ngữ vẫn nhất quán, hãy làm bốn việc: chốt bảng thuật ngữ trước khi dịch, gửi phần thuật ngữ liên quan cùng mỗi đoạn, dùng mã để kiểm tra thuật ngữ và con số, rồi nhờ người đọc được ngôn ngữ đích duyệt lại. Bảng thuật ngữ là bước người ta hay bỏ qua, nhưng chính nó giữ cho một tính năng không bị gọi bằng ba tên khác nhau.

## Lỗi 1: dịch khi chưa có bảng thuật ngữ

Mỗi lần dịch, mô hình chọn một từ nghe hợp lý. Nhưng hợp lý không có nghĩa là lần nào cũng giống nhau, nhất là khi tài liệu được dịch qua nhiều lượt. Hãy ghi ra những từ không được phép thay đổi:

- tên sản phẩm, tính năng, mục trong menu, kể cả tên phải giữ nguyên tiếng gốc;
- chức danh và vai trò, ví dụ "chủ sở hữu" khác "quản trị viên";
- thuật ngữ pháp lý, y khoa, kỹ thuật đã có cách dịch thống nhất ở nơi bạn làm việc;
- từ nhiều nghĩa, kèm nghĩa bạn muốn dùng.

Chỉ cần hai cột: từ gốc và từ dịch. Lưu tệp dạng CSV để cả người lẫn chương trình đều đọc được. Bạn có thể nhờ AI gợi ý danh sách thuật ngữ từ tài liệu gốc, nhưng người hiểu chuyên môn phải duyệt từng dòng. Một dòng sai sẽ bị lặp lại y nguyên ở mọi chỗ.

| Từ tiếng Anh | Cách dịch đã chốt | Ghi chú |
| --- | --- | --- |
| workspace | không gian làm việc | Khu vực dùng chung trong phần mềm |
| billing account | tài khoản thanh toán | Không rút thành "tài khoản" |
| workspace owner | chủ không gian làm việc | Vai trò có thêm quyền |

## Lỗi 2: gửi một khối quá lớn, hoặc từng câu rời

Một khối quá lớn thì khó kiểm tra và có thể chạm giới hạn đầu ra; xem [token là gì](@guide:tokens) và [cửa sổ ngữ cảnh](@guide:context). Còn từng câu rời lại thiếu ngữ cảnh để biết "it" hay "charge" mang nghĩa gì. Hãy chia theo tiêu đề hoặc theo mục, giữ nguyên chỗ ngắt đoạn và đánh số các phần.

Prompt mẫu để bạn chỉnh theo việc của mình:

```text
<glossary>
workspace => không gian làm việc
billing account => tài khoản thanh toán
</glossary>
<document>
[một phần của tài liệu gốc]
</document>
Dịch tài liệu sang tiếng Việt cho khách hàng doanh nghiệp.
Dùng đúng từ trong bảng thuật ngữ cho mọi lần xuất hiện.
Giữ nguyên ngắt đoạn, con số, ngày tháng và phần trong {ngoặc nhọn}.
Nếu câu nào mơ hồ hoặc thiếu thuật ngữ, liệt kê sau bản dịch.
```

[Hướng dẫn viết prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) khuyên dùng thẻ kiểu XML để tách chỉ dẫn khỏi nội dung, đặt tài liệu dài ở gần đầu prompt và giải thích lý do đằng sau mỗi yêu cầu. Xem thêm [cách viết prompt tốt hơn](@guide:prompts). Nếu gọi mô hình qua API, hãy đặt quy tắc cố định vào [system prompt](@guide:system-prompts).

## Lỗi 3: cho rằng tính năng glossary của dịch vụ chạy đúng như bạn nghĩ

Các dịch vụ dịch chuyên dụng có tính năng bảng thuật ngữ (glossary), kèm những quy tắc nên đọc trước. Các điểm dưới đây có trên trang chính thức vào ngày 2026-12-05.

| Dịch vụ | Trang chính thức ghi gì |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Một glossary gồm các từ điển theo từng cặp ngôn ngữ, chọn bằng `glossary_id`. Dịch tệp tài liệu kèm glossary thì bắt buộc phải có `source_lang`. Dung lượng tối đa 10 MiB; glossary chưa hỗ trợ tiếng Thái. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Theo mặc định có phân biệt chữ hoa chữ thường, và có thể tắt. Glossary một chiều dạng CSV hoặc TSV gồm hai cột, không có dòng tiêu đề. Thuật ngữ dài hơn 1024 byte bị bỏ qua, một số từ dừng (stopword) cũng bị bỏ qua. |

Đây là API dành cho lập trình viên. Ứng dụng hay trang web dành cho người dùng phổ thông của cùng công ty có thể có tính năng khác, nên hãy xem trang trợ giúp của đúng sản phẩm bạn đang dùng. Gói cước, giá và ngôn ngữ hỗ trợ có thể thay đổi.

## Lỗi 4: chỉ kiểm tra bằng cách đọc lướt

Một bản dịch trôi chảy vẫn có thể làm mất một câu, biến 30 ngày thành 60, hoặc đổi tên một vai trò. Mã không chấm được văn phong, nhưng so được những thứ đếm được. Script dưới đây chỉ cần Python 3.9 trở lên, không cần mạng, không cần API key. Nó làm bốn việc:

1. nạp bảng thuật ngữ hai cột, từ chối dòng trùng hoặc ô trống;
2. đếm thuật ngữ dài trước, để "workspace" nằm trong "workspace owner" không bị tính hai lần;
3. so các con số và biến giữ chỗ dạng `{placeholder}`;
4. so từng đoạn một, sau khi chắc chắn số đoạn hai bên bằng nhau.

Văn bản được chuẩn hóa trước, vì một chữ tiếng Việt có dấu có thể được lưu thành một ký tự hoặc thành chữ cái cộng dấu rời. Hai cách này trông giống hệt nhau nhưng máy so sánh thì thấy khác. [Trang unicodedata của Python](https://docs.python.org/3/library/unicodedata.html) giải thích dạng NFC được dùng ở đây.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,không gian làm việc
billing account,tài khoản thanh toán
workspace owner,chủ không gian làm việc"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Mỗi không gian làm việc có một tài khoản thanh toán.

Chủ không gian làm việc có thể xuất {count} hóa đơn trong 30 ngày."""
BAD = """Mỗi không gian làm việc có một tài khoản trả phí.

Quản trị viên có thể xuất {count} hóa đơn trong 60 ngày."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

Lưu thành `kiem_thuat_ngu.py` rồi chạy `python3 kiem_thuat_ngu.py`. Kết quả chạy ngày 2026-12-05:

```text
good: []
bad: paragraph 1: term 'tài khoản thanh toán': expected 1, found 0
bad: paragraph 2: term 'chủ không gian làm việc': expected 1, found 0
bad: paragraph 2: numbers differ
```

Muốn dùng cho tệp của bạn, hãy thay ba chuỗi ví dụ bằng nội dung bảng thuật ngữ, phần gốc và phần dịch của bạn, rồi xóa hai dòng `assert` vốn chỉ dùng để thử dữ liệu mẫu.

### Những gì script không bắt được

Script chỉ khớp đúng dạng từ đã ghi. Với ngôn ngữ có biến đổi hình thái, như số nhiều trong tiếng Anh, dạng khác sẽ bị báo thiếu dù dịch đúng; vì vậy hãy liệt kê thêm các dạng bạn dự kiến, hoặc coi báo cáo là danh sách cần xem lại. Nó cũng không hiểu nghĩa: từ đúng nhưng đặt sai chỗ trong cùng đoạn vẫn lọt qua. Script không dùng được cho ngôn ngữ viết liền không có dấu cách giữa các từ, như tiếng Nhật, Trung, Thái. Khi so số, dấu chấm và dấu phẩy bị bỏ qua để 1,000.5 khớp với 1.000,5, nên 1.5 và 15 cũng bị coi là như nhau. Số viết bằng chữ, đơn vị đã quy đổi và ngày tháng đổi định dạng thì cần người kiểm tra.

## Lỗi 5: bỏ qua bước người duyệt và chuyện bảo mật

Hãy nhờ người duyệt xem kỹ những chỗ mà sai sót gây hậu quả lớn nhất: câu phủ định, số tiền, thời hạn, nghĩa vụ ("có thể" khác "phải"), tên riêng và tiêu đề. Bảo AI dịch ngược lại có thể giúp phát hiện một chữ "không" bị mất, nhưng bản dịch ngược nghe ổn không chứng minh được bản dịch đúng. Mô hình cũng có thể thêm hoặc làm mượt nội dung, đúng kiểu [AI bịa thông tin](@guide:hallucination). Bạn có thể dùng [checklist kiểm tra thông tin](@res:hallucination) cho bước này.

Trước khi tải bất cứ thứ gì lên, hãy tự hỏi tài liệu đó có được phép đưa ra khỏi tổ chức không. Hợp đồng, hồ sơ nhân sự, thông tin bệnh nhân thường là không. Xem [dùng AI an toàn](@guide:safety) và giữ [checklist an toàn](@res:safety) bên cạnh.

Nếu tài liệu là bản quét, hãy [chuyển ảnh thành chữ](@guide:ocr-text) và soát chữ trước. Nếu chỉ cần nắm ý chính chứ không cần bản dịch, [tóm tắt tài liệu](@guide:ai-summarize-documents) là một việc khác và nhẹ nhàng hơn.

## Đi sâu hơn: giữ nhất quán qua nhiều phiên bản

Hãy quản lý bảng thuật ngữ như mã nguồn. Đánh số phiên bản, ghi lại ai duyệt từng thay đổi, và lưu lại mỗi tệp dịch đã dùng phiên bản nào. Khi tài liệu gốc được sửa, chỉ cần dịch phần thay đổi, nhưng nên chạy kiểm tra trên toàn bộ tài liệu để các phần cũ cũng được so với bảng mới.

Khi có nhiều tệp, mỗi lượt chỉ gửi những dòng thuật ngữ có xuất hiện trong phần đang dịch. Prompt sẽ ngắn hơn và người duyệt dễ thấy quy tắc nào đã được áp dụng. Hãy giữ vài đoạn khó cùng bản dịch đã duyệt, rồi chạy lại mỗi khi đổi mô hình hoặc prompt, theo cách làm trong bài [kiểm thử câu trả lời của AI](@guide:llm-eval).

Khi nào cách này chưa đủ: bản dịch công chứng, bản dịch có tuyên thệ hay hồ sơ chịu quy định riêng đều có yêu cầu của chúng, và bản nháp AI tự nó không đáp ứng được. Hãy hỏi nơi nhận hồ sơ xem họ chấp nhận loại bản dịch nào.

## Câu hỏi thường gặp

### AI có dịch cả tệp PDF mà giữ nguyên bố cục không?

Một số dịch vụ dịch trực tiếp tệp tài liệu, nhưng kết quả tùy định dạng và sản phẩm. Hãy thử vài trang có bảng, chú thích và đầu trang trước khi dựa vào nó, rồi so các con số với bản gốc.

### Bảng thuật ngữ nên dài bao nhiêu?

Hãy bắt đầu với những từ mà nếu dịch không thống nhất sẽ gây hiểu nhầm thật sự. Một danh sách ngắn đã duyệt và được cập nhật đều đặn có ích hơn một danh sách dài mà không ai kiểm tra.

### Vì sao AI bỏ qua một thuật ngữ?

Có thể bảng thuật ngữ bị chìm trong một prompt dài, từ đó xuất hiện ở dạng khác, hoặc hai dòng mâu thuẫn nhau. Hãy gửi ít dòng hơn, chỉ những dòng liên quan, nói rõ là bắt buộc, rồi kiểm tra kết quả bằng mã.

### Nên dùng chatbot hay dịch vụ dịch chuyên dụng?

Còn tùy cặp ngôn ngữ và loại văn bản. Hãy dịch cùng một trang tiêu biểu bằng cả hai, rồi nhờ người đọc được ngôn ngữ đích so sánh mà không cho họ biết bản nào do công cụ nào dịch.
