---
id: ai-flashcards
title: Tạo flashcard và kế hoạch ôn tập bằng AI
seo_title: Tạo flashcard và kế hoạch ôn tập bằng AI
description: Biến ghi chép thành flashcard AI đã được soát, xuất sang Anki và xếp lịch ôn ngắt quãng bằng một tệp Python ngắn chạy không cần mạng.
order: 225
category: workflows
tags: Flashcard|Kế hoạch ôn tập|Học tập
tagkeys: flashcards|study|students
flow: Chọn ghi chép>Xin thẻ kèm trích dẫn>Soát từng thẻ>Nhập vào ứng dụng>Xếp lịch ôn
glance: Mỗi thẻ cần=trích dẫn từ ghi chép|Định dạng=văn bản ngăn bằng tab|Lịch=rải đều, tự nhớ lại
anchors: tạo flashcard bằng AI|làm thẻ ghi nhớ bằng AI|lập kế hoạch ôn tập bằng AI|chuyển ghi chép thành thẻ Anki
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Người mới
value: Tệp chạy được: loại thẻ AI không có chỗ dựa trong ghi chép, xuất tệp văn bản cho Anki và xếp các vòng ôn trước ngày thi.
format: checklist
opening: question
date: 2027-02-22
publish_at: 2027-02-22T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

AI có biến được xấp ghi chép thành bộ flashcard đáng tin không? Được, nếu bạn coi đầu ra là bản nháp. Cách ngắn gọn để **tạo flashcard bằng AI**: chỉ đưa cho nó ghi chép của bạn, xin mỗi thẻ một ý kèm nguyên văn câu làm chỗ dựa, loại mọi thẻ có câu trích không nằm trong ghi chép, tự đọc phần còn lại, rồi rải lịch ôn ra nhiều ngày trước kỳ thi. AI giúp bạn đỡ phải gõ. Còn việc nhớ thì vẫn là của bạn.

Bài này chỉ nói về thẻ và lịch ôn. Muốn biết trường cho phép những gì và phần nào không nên để AI nghĩ thay, hãy đọc [công cụ AI cho sinh viên](@guide:ai-tools-for-students) trước.

## Nghiên cứu nói gì về việc học bằng thẻ

Flashcard có ích vì nó bắt bạn tự lôi đáp án ra thay vì đọc lại. Trong [bài trên American Educator tóm lược một tổng quan nghiên cứu](https://www.aft.org/ae/fall2013/dunlosky), John Dunlosky xếp tự kiểm tra và luyện tập rải theo thời gian vào nhóm chiến lược hiệu quả nhất, và cho biết việc đọc lại có tác dụng không ổn định. [Sổ tay Anki](https://docs.ankiweb.net/background.html) cũng dựa trên hai ý đó, gọi là chủ động nhớ lại và lặp lại ngắt quãng.

Các nghiên cứu này nói về cách con người học. Chúng không nói về thẻ do AI viết và không hứa điểm số nào.

## Bước 1: chọn nguồn nhỏ

Lấy một buổi giảng hoặc một mục trong chương. Nguồn ngắn thì dễ soát, mà soát lại chính là phần tốn thời gian nhất. Dùng ghi chép của bạn hoặc tài liệu bạn được phép tải lên. Xóa tên, mã sinh viên và thông tin của người khác, theo [checklist dùng AI an toàn](@res:safety). Mỗi trang web xử lý dữ liệu cá nhân theo chính sách riêng. Chính sách của chúng tôi nằm ở trang [quyền riêng tư](@page:privacy).

Nếu nguồn là một tệp PDF dài, [tóm tắt tài liệu bằng AI](@guide:ai-summarize-documents) giúp bạn chọn phần đáng học. Nhưng hãy làm thẻ từ văn bản gốc, đừng từ bản tóm tắt, để lỗi không chồng lên nhau.

## Bước 2: xin những thẻ soát được

```text
Tạo flashcard từ phần ghi chép giữa hai dấu mốc. Không dùng gì khác.
Quy tắc:
- Mỗi thẻ một ý. Đáp án tối đa 20 từ.
- Thêm trường thứ ba: trích nguyên văn câu trong ghi chép làm chỗ dựa.
- Ghi chép không nói thì bỏ qua. Không tự lấp chỗ trống.
- Mỗi dòng theo dạng: câu hỏi | đáp án | trích dẫn
BẮT ĐẦU GHI CHÉP
(dán ghi chép vào đây)
HẾT GHI CHÉP
```

Câu trích là phần quan trọng nhất. Nhờ nó, câu hỏi "cái này có đúng không?" trở thành "câu này có trong ghi chép không, và nó có nói đúng như vậy không?". Nửa đầu thì script kiểm tra được. Nửa sau phải do bạn.

Một cách khác là dùng công cụ chỉ trả lời dựa trên nguồn bạn đưa. Theo [trang trợ giúp của Google](https://support.google.com/gemininotebook/answer/16958963?hl=en), Gemini Notebook (trước đây là NotebookLM) tạo được flashcard từ nguồn bạn tải lên, cho chỉnh độ khó, xóa thẻ và tải về dạng CSV. Một số nguồn bị hạn chế có thể không cho tải. Xem [hướng dẫn NotebookLM](@guide:notebooklm-guide). Bám nguồn giúp giảm nguy cơ [AI bịa thông tin](@guide:hallucination), nhưng không thay được việc bạn tự soát.

## Bước 3: soát thẻ, xuất tệp, lập lịch

Lưu thành `cards.py`, chạy `python3 cards.py`. Chỉ dùng thư viện chuẩn. Ghi chép và sáu thẻ nháp là **dữ liệu mẫu do chúng tôi viết tay**, không mô hình nào sinh ra. Hãy chép câu trả lời của AI vào `DRAFT` dưới dạng các bộ ba câu hỏi, đáp án, trích dẫn.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Ghi chép của bạn. Ba dòng này là dữ liệu mẫu.
NOTES = """Token là một mẩu văn bản mà mô hình đọc và viết.
Cửa sổ ngữ cảnh là giới hạn lượng nội dung mô hình xử lý được trong một lần.
Embedding là một dãy số biểu diễn một đoạn văn bản."""

# Mẫu viết tay giả làm câu trả lời của AI: (câu hỏi, đáp án, trích dẫn).
DRAFT = [
    ("Token là gì?", "Mẩu văn bản mô hình đọc và viết",
     "Token là một mẩu văn bản"),
    ("Cửa sổ ngữ cảnh giới hạn điều gì?", "Lượng nội dung xử lý được một lần",
     "giới hạn lượng nội dung mô hình xử lý được"),
    ("Embedding là gì?", "Dãy số biểu diễn đoạn văn bản",
     "Embedding là một dãy số"),
    ("Một token gồm mấy chữ cái?", "Luôn là bốn", "một token gồm bốn chữ cái"),
    ("Token là gì?", "Một đơn vị văn bản", "Token là một mẩu văn bản"),
    ("Hãy mô tả embedding.", "Embedding là một dãy số biểu diễn một đoạn văn bản và được dùng cho rất nhiều việc khác nhau như tìm kiếm",
     "Embedding là một dãy số"),
]
MAX_ANSWER_WORDS = 20


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Xếp mỗi vòng ôn vào ngày còn chỗ sớm nhất, trước ngày thi."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["token", "ngữ cảnh", "embedding", "prompt"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Kết quả in ra (ký tự tab giữa câu hỏi và đáp án hiện thành khoảng trắng):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
Token là gì?    Mẩu văn bản mô hình đọc và viết
Cửa sổ ngữ cảnh giới hạn điều gì?   Lượng nội dung xử lý được một lần
Embedding là gì?    Dãy số biểu diễn đoạn văn bản
2027-03-01 token #1, ngữ cảnh #1, embedding #1
2027-03-02 token #2, ngữ cảnh #2, embedding #2
2027-03-03 prompt #1
2027-03-04 prompt #2
2027-03-05 token #3, ngữ cảnh #3, embedding #3
2027-03-07 prompt #3
2027-03-12 token #4, ngữ cảnh #4, embedding #4
2027-03-14 prompt #4
does not fit: []
```

Ba thẻ được giữ lại. Thẻ 4 trích một câu không hề có trong ghi chép. Thẻ 5 lặp câu hỏi. Thẻ 6 nhồi quá nhiều vào một đáp án.

## Những lỗi đoạn mã không bắt được

Một thẻ có thể trích đúng nguyên văn mà vẫn sai: câu trích không chứng minh được đáp án, câu hỏi mơ hồ, hoặc chính ghi chép của bạn chép nhầm. Hãy đọc từng thẻ được giữ và tự hỏi:

- Câu trích có thật sự trả lời câu hỏi này không?
- Có đúng một đáp án hợp lý không?
- Một tháng sau, không mở bài giảng, bạn còn hiểu câu hỏi không?
- Đây là một ý hay một danh sách năm ý?
- Công thức, ngày tháng, tên riêng có khớp giáo trình không?

| Thẻ yếu | Vấn đề | Thẻ tốt hơn |
| --- | --- | --- |
| "Nói về token" | Không có đáp án rõ | "Token là gì?" |
| "Embedding có phải dãy số không?" | Đoán có/không được | "Embedding được tạo thành từ gì?" |
| "Kể mọi đặc điểm của cửa sổ ngữ cảnh" | Quá nhiều ý | Mỗi đặc điểm một thẻ |

## Bước 4: nhập vào ứng dụng thẻ

Đoạn mã in ra văn bản ngăn cách bằng tab, mở đầu bằng hai dòng khai báo. Để ghi ra đĩa, lưu kết quả `to_anki(good)` với mã hóa UTF-8, ví dụ `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`. UTF-8 giữ nguyên dấu tiếng Việt.

[Sổ tay Anki về nhập tệp văn bản](https://docs.ankiweb.net/importing/text-files.html) yêu cầu tệp văn bản thuần mã UTF-8, và mô tả các dòng khai báo như `#separator`, `#html` cho Anki 2.1.54 trở lên. Sổ tay cũng cho biết Anki dùng trường đầu tiên để phát hiện thẻ trùng, và mặc định sẽ cập nhật ghi chú trùng có cùng loại. Hãy xem các tùy chọn trước khi xác nhận, nhất là khi bạn đã có sẵn bộ thẻ.

Dùng giấy cũng được: một mặt ghi câu hỏi, mặt kia ghi đáp án.

## Bước 5: lập kế hoạch ôn tập

Hàm `plan` cho mỗi chủ đề bốn vòng. Vòng sau cách vòng trước ít nhất 1, rồi 3, rồi 7 ngày, mỗi ngày tối đa ba mục. **Các khoảng cách này là ví dụ do chúng tôi chọn, không phải kết quả nghiên cứu.** Hãy chỉnh cho hợp lịch của bạn. Điều các nguồn ở trên thật sự ủng hộ là: rải việc ôn ra nhiều ngày và mỗi lần ôn đều phải tự nhớ lại.

Nếu ngày thi quá gần, hàm liệt kê phần không xếp được thay vì giấu đi. Lúc đó bạn chọn: bớt chủ đề, bớt vòng, hoặc tăng số mục mỗi ngày. Hàm xếp lịch theo thứ tự trong danh sách, nên hãy đặt chủ đề khó hoặc chiếm nhiều điểm lên đầu.

Nếu ứng dụng của bạn đã có sẵn bộ lập lịch ôn ngắt quãng, hãy để nó lo thời điểm ôn từng thẻ. Chỉ dùng lịch này cho bài mới và đề thi cũ.

Bạn cũng có thể nhờ trợ lý AI phác kế hoạch, nhưng hãy đưa dữ kiện cụ thể rồi tự kiểm tra lại phép tính:

```text
Ngày thi: <ngày>. Ngày học được và số phút: <danh sách>.
Chủ đề kèm mức tự đánh giá 1-5: <danh sách>.
Phác kế hoạch để mỗi chủ đề được ôn lại ở các ngày khác nhau, mở đầu bằng tự nhớ lại.
Nêu phần không xếp được. Không tự giả định tôi có thêm thời gian.
```

## Một buổi ôn dùng thẻ cho đúng

1. Đọc câu hỏi, nói hoặc viết đáp án trước khi lật.
2. Chấm thật. "Suýt nhớ ra" tính là quên.
3. Thẻ quên thì mở ghi chép gốc đúng chỗ được trích.
4. Thẻ gây rối thì viết lại, đừng học thuộc câu chữ của nó.
5. Kết thúc bằng một bài tập hoặc một lần giảng lại không cần thẻ.

Bước cuối quan trọng vì thẻ chỉ phủ những mẩu kiến thức nhỏ. Viết luận, chứng minh hay giải bài tập thì phải luyện đúng dạng bài đó.

## Đi sâu hơn

**Dấu và khoảng trắng.** Mã chuẩn hóa Unicode, bỏ qua hoa thường và khoảng trắng lặp trước khi so câu trích. Nó vẫn loại câu bị đổi dấu câu. Đó là chủ ý: hãy xem lại thẻ thay vì nới lỏng phép kiểm tra.

**Dấu `#` đầu dòng.** Sổ tay Anki cho biết dòng bắt đầu bằng `#` bị coi là chú thích. Câu hỏi nào mở đầu bằng ký tự này thì viết lại trước khi xuất.

**Trích dẫn quá ngắn.** Câu trích chỉ một chữ vẫn qua được phép kiểm tra nhưng chẳng chứng minh được gì. Nếu gặp nhiều, hãy đặt độ dài tối thiểu.

**Hai chiều.** Với từ vựng, bạn có thể muốn cả thuật ngữ sang định nghĩa và ngược lại. Soát xong rồi mới thêm chiều đảo, và kiểm tra để mỗi câu đảo vẫn chỉ có một đáp án.

**Gắn nguồn.** Ghi số chương hoặc trang vào thẻ để sau này tìm lại đoạn gốc.

**Quy định môn học.** Có môn hạn chế đưa tài liệu giảng lên dịch vụ trực tuyến. Hỏi trước khi tải lên. Cách chúng tôi ghi nhãn việc dùng AI nằm ở [trang công khai nội dung AI](@page:ai).

## Những điều cần nhớ
- Chỉ đưa AI ghi chép của bạn và xin câu trích cho từng thẻ.
- Dùng đoạn mã để loại thẻ không có chỗ dựa, rồi tự đọc phần còn lại.
- Mỗi thẻ một ý, một đáp án rõ ràng.
- Rải lịch ôn ra nhiều ngày và trả lời trước khi xem.
- Khoảng cách giữa các vòng là thứ chỉnh được, không phải luật.

## Câu hỏi thường gặp

### Flashcard do AI làm có chính xác không?

Không phải lúc nào cũng vậy. AI có thể diễn đạt sai nguồn hoặc thêm điều nguồn không hề nói. Phép kiểm tra trích dẫn bắt được thẻ không có nguồn, còn việc bạn tự đọc sẽ bắt được thẻ sai.

### Nên làm bao nhiêu thẻ?

Không có con số chung. Hãy làm vừa đủ số thẻ bạn soát được và thật sự ôn được. Xóa những thẻ hỏi chi tiết vụn vặt mà môn học không cần.

### Có bắt buộc dùng Anki không?

Không. Ứng dụng flashcard nào, bảng tính hay giấy đều được. Tệp văn bản trong bài theo định dạng nhập mà Anki công bố.

### AI lập được toàn bộ kế hoạch ôn không?

AI phác được bản nháp. Nhưng chỉ bạn mới biết mình thật sự học được bao nhiêu giờ và yếu ở đâu, nên hãy sửa lại, và điều chỉnh tiếp sau mỗi lần làm đề thử.

Việc tiếp theo: lấy mười câu từ ghi chép mới nhất và làm năm thẻ. Muốn có thêm bản in, [công cụ làm phiếu bài tập](/vi/apps/worksheet-maker/) cho bạn gõ các câu đã soát thành tài liệu.
