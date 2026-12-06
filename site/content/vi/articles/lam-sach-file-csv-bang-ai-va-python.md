---
id: clean-csv
title: Làm sạch file CSV lộn xộn bằng AI và Python
description: Để AI đề xuất quy tắc, để Python áp dụng. Script thư viện chuẩn chạy được, giữ lại dòng bị loại kèm lý do và đối chiếu đủ số bản ghi.
order: 223
category: workflows
tags: CSV|làm sạch dữ liệu|Python
tagkeys: csv|data-cleaning|python
flow: Giữ file gốc>Lấy mẫu an toàn>AI đề xuất quy tắc>Python áp dụng>Đối chiếu số dòng
glance: AI làm=đề xuất quy tắc|Python làm=áp dụng giống nhau mọi dòng|Không bao giờ=âm thầm xóa hay đoán
anchors: làm sạch file CSV|xử lý CSV bằng Python|AI làm sạch dữ liệu|file CSV lỗi font ngày tháng
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Trung cấp
value: Bộ làm sạch chỉ dùng thư viện chuẩn đã chạy thử, quy tắc ngày và số kiểu Việt Nam tường minh, báo cáo dòng bị loại và chặn công thức trong bảng tính.
format: mini-project
opening: answer-first
date: 2027-02-15
publish_at: 2027-02-15T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Muốn làm sạch file CSV lộn xộn bằng AI và Python, đừng dán cả file vào chatbot rồi xin một bản sạch. Hãy cho AI xem tên cột và vài dòng đã ẩn danh, nhờ nó **đề xuất quy tắc**, tự bạn duyệt, rồi để script áp dụng. Script xử lý dòng thứ 5.000 giống hệt dòng thứ 5, giữ lại mọi bản ghi bị loại kèm lý do, và tháng sau chạy lại được. Bài thực hành này dựng script đó chỉ bằng thư viện chuẩn.

## File lộn xộn và mục tiêu

Dữ liệu mẫu là một bản xuất đơn hàng nhỏ với các lỗi quen thuộc:

- có dấu BOM ở đầu file và ngăn cột bằng dấu chấm phẩy;
- hai kiểu ngày, trong đó có một ngày không tồn tại;
- khoảng trắng thừa trong tên;
- một nhóm hàng viết hai kiểu, thêm một nhóm lạ;
- một đơn nhập hai lần, một dòng thiếu ô, và một ô bắt đầu bằng `=`.

Mục tiêu không phải là một file hết sạch vấn đề. Mục tiêu là file sạch **kèm** danh sách những gì không làm sạch được, sao cho số dòng tốt + số bị loại + số trùng bằng số bản ghi đầu vào. Dòng trống được bỏ qua.

## Bước 1: giữ nguyên bản gốc

Để file gốc ở chế độ chỉ đọc và ghi kết quả ra file mới. Nếu dữ liệu có họ tên, email hay số tài khoản, hãy thay bằng giá trị bịa trước khi đưa cho trợ lý trực tuyến, và theo quy định nơi làm việc. Xem [dùng AI an toàn](@guide:safety) và [checklist an toàn](@res:safety).

## Bước 2: xin AI quy tắc, đừng xin dữ liệu

```text
Đây là tên cột và 8 dòng bịa từ một file CSV xuất ra.
Liệt kê mọi vấn đề chất lượng dữ liệu bạn thấy.
Với mỗi vấn đề, đề xuất quy tắc: sửa gì, loại gì, điều gì bạn không quyết được.
Không viết lại các dòng. Nếu chưa chắc thứ tự ngày tháng và dấu thập phân thì hỏi tôi.
```

Câu cuối rất quan trọng. `05/12/2026` là ngày 5 tháng 12 theo cách viết ở Việt Nam, nhưng là 12 tháng 5 theo kiểu Mỹ. `1.250` có thể là một nghìn hai trăm năm mươi, cũng có thể là một phẩy hai lăm. Đó là thông tin về hệ thống đã xuất file; hãy tìm hiểu, đừng để ai đoán. Nhóm hàng cũng vậy: AI gợi ý hai cách viết là một nhóm, còn bạn quyết định. [Prompt rõ ràng](@guide:prompts) giúp ích ở bước này; nếu muốn nhận quy tắc dưới dạng dữ liệu, xem [AI trả về JSON đúng cấu trúc](@guide:structured-output).

| Quyết định | Ai quyết | Nằm ở đâu |
| --- | --- | --- |
| Thứ tự ngày, dấu thập phân | Bạn, theo hệ thống nguồn | `RULES` |
| Cách viết nào cùng một nhóm | AI gợi ý, bạn duyệt | `RULES` |
| Thế nào là trùng | Bạn | trong script |
| Áp dụng quy tắc | Python | trong script |

## Bước 3: áp dụng quy tắc bằng Python

Script cần Python 3.9 trở lên, không dùng mạng, không cần khóa API.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffNgày;Khách hàng;Nhóm;Số tiền\r\n"
       "05/12/2026;  Nguyễn   An ;VPP;1.250.000\r\n"
       "2026-12-05;Nguyễn An;văn phòng phẩm;1250000\r\n"
       "31/02/2026;Bình;vpp;10.000\r\n"
       "06/12/2026;=SUM(A1:A9);Đi lại;-20.000\r\n"
       "07/12/2026;Chi;linh kiện;5.000\r\n"
       "08/12/2026;Dung;đi lại\r\n").encode("utf-8")

RULES = {
    "date": "ngày", "amount": "số_tiền", "category": "nhóm",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"vpp": "Văn phòng phẩm", "văn phòng phẩm": "Văn phòng phẩm", "đi lại": "Đi lại"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

Lưu thành `lam_sach_csv.py` rồi chạy `python3 lam_sach_csv.py`. Kết quả chạy ngày 2026-12-05:

```text
ngày,khách_hàng,nhóm,số_tiền
2026-12-05,Nguyễn An,Văn phòng phẩm,1250000
2026-12-06,'=SUM(A1:A9),Đi lại,-20000
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Vào sáu bản ghi: hai bản ghi sạch, ba bị loại, một bị trùng. Số bản ghi tính trên các dòng không trống, dòng tiêu đề là 1; nó có thể lệch số dòng trong trình soạn thảo nếu file có dòng trống hoặc ô chứa xuống dòng.

## Bước 4: vì sao script làm như vậy

**Đọc file.** [Tài liệu module csv](https://docs.python.org/3/library/csv.html) dặn mở file với `newline=''` để đọc đúng chỗ xuống dòng nằm trong ô có ngoặc kép; script làm tương đương bằng `io.StringIO`. [Bộ mã `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) bỏ dấu BOM ở đầu, nếu không nó dính vào tên cột đầu tiên. File dùng bảng mã khác sẽ báo lỗi ngay; hãy tìm đúng bảng mã rồi sửa dòng đó, nhất là với file tiếng Việt từ phần mềm cũ.

**Dấu ngăn cột.** Script đếm dấu phẩy, chấm phẩy và tab ở dòng đầu. Đây là cách đoán đơn giản, sẽ sai nếu tên cột chứa ký tự kia, nên hãy truyền `delimiter=` khi bạn đã biết. Thư viện chuẩn có `csv.Sniffer`, bản thân nó cũng chỉ là suy đoán.

**Cấu trúc.** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), một bản mô tả mang tính tham khảo chứ không phải chuẩn bắt buộc, nói mỗi dòng nên có cùng số trường và khoảng trắng là một phần của trường. File thực tế thì muôn kiểu. Script loại bản ghi lệch số ô thay vì tự đắp thêm, vì ô thiếu có thể nằm giữa. `strict=True` khiến đầu vào sai ngoặc kép bị báo lỗi.

**Giá trị.** Chữ được chuẩn hóa NFC theo [trang unicodedata](https://docs.python.org/3/library/unicodedata.html), nhờ đó hai cách gõ dấu tiếng Việt không bị coi là hai nhóm. Chuỗi khoảng trắng, kể cả xuống dòng trong ô, gộp thành một dấu cách; sửa hàm `tidy` nếu cột ghi chú cần giữ xuống dòng. Số tiền dùng `Decimal` và mẫu chặt, nên `1,2,3` bị loại chứ không thành 123; `0.500` cũng bị loại khi dấu chấm là dấu ngăn hàng nghìn. Còn giá trị như `1.250` vẫn được đọc theo `decimal_mark`, nên thiết lập này phải đúng.

**Trùng lặp.** Chỉ coi là trùng khi mọi cột sau làm sạch đều giống. Hai lần mua thật có giá trị y hệt cũng sẽ bị gộp, nên hãy xuất thêm mã đơn nếu được.

**Công thức.** Ô như `=SUM(A1:A9)` có thể bị bảng tính thực thi. [Trang CSV injection của OWASP](https://community.owasp.org/attacks/CSV_Injection) liệt kê các ký tự đầu ô nguy hiểm. Script thêm dấu nháy đơn phía trước, nhưng OWASP cảnh báo Excel có thể làm mất lớp bảo vệ sau khi lưu rồi mở lại, và không có cách nào hợp với mọi phần mềm. File từ người lạ phải coi là không đáng tin.

## Bước 5: chạy trên file của bạn

Thay biến `RAW` bằng `open("don_hang.csv", "rb").read()`, sửa `RULES`, xóa dòng `assert` cuối vốn khớp với dữ liệu mẫu, rồi ghi kết quả:

```text
with open("don_hang_sach.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Sau đó đối chiếu. Đếm số bản ghi, so một con tổng bạn biết từ hệ thống nguồn, và mở mười dòng sạch ngẫu nhiên đặt cạnh bản gốc. Đọc hết các bản ghi bị loại. Nếu nhiều dòng chung một lý do thì đang thiếu quy tắc; hãy bổ sung và chạy lại cả file. Đừng sửa tay file kết quả.

## Đi sâu hơn: file lớn và chạy định kỳ

Bản này nạp cả file vào bộ nhớ, ổn với file vừa phải. Với file lớn, hãy đọc và ghi từng bản ghi, chỉ giữ một tập khóa để phát hiện trùng. Thư viện như pandas có nhiều công cụ hơn, đổi lại bạn phải cài thêm và kiểm soát việc nó tự đoán kiểu dữ liệu.

Cất quy tắc và một file thử nhỏ cạnh script. Gặp kiểu lộn xộn mới, thêm một dòng vào file thử trước rồi mới sửa quy tắc. Nếu việc của bạn nằm trong bảng tính và lỗi ở công thức chứ không ở khâu nhập, xem bài [AI làm việc với Excel và Google Sheets](@guide:ai-for-excel). Quy tắc AI gợi ý cũng có thể sai mà nghe rất chắc, giống các kiểu [AI bịa thông tin](@guide:hallucination); hãy tập thói quen dùng [checklist kiểm tra](@res:hallucination).

## Câu hỏi thường gặp

### Tôi tải thẳng file CSV lên AI rồi nhờ làm sạch được không?

Với file rất nhỏ, không nhạy cảm thì có thể thử, nhưng bạn phải kiểm tra từng dòng. Script giúp xem được và lặp lại được mọi thay đổi.

### Sao không tự động xóa dòng lỗi?

Dòng bị loại có thể là một đơn hàng thật bị gõ nhầm. Giữ lại kèm lý do để có người sửa tại nguồn.

### Ngày tháng lẫn nhiều định dạng thì làm thế nào?

Liệt kê theo thứ tự những định dạng bạn biết chắc nguồn có tạo ra. Đừng khai báo cả kiểu ngày trước và kiểu tháng trước cho cùng một mẫu: giá trị mơ hồ sẽ được đọc theo kiểu đứng đầu.

### Script có sửa file gốc không?

Không. Bản mẫu đọc dữ liệu từ chuỗi, còn khi dùng với file thì chỉ đọc đầu vào. Hãy ghi ra một tên file khác.
