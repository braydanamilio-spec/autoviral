---
id: ocr-text
title: Chuyển ảnh thành chữ miễn phí: ảnh chụp và PDF scan
seo_title: Chuyển ảnh thành chữ miễn phí và cách soát lỗi OCR
description: Cách lấy chữ từ ảnh hoặc PDF scan miễn phí bằng điện thoại, Windows, Google Docs, Tesseract, OCRmyPDF, kèm mã Python soát lỗi con số.
order: 214
category: workflows
tags: OCR|PDF scan|công cụ miễn phí
tagkeys: ocr|pdf|free-tools
flow: Chuẩn bị ảnh rõ>Chọn công cụ>Trích chữ>Soát số và tên>Lưu cùng bản gốc
glance: Một tấm ảnh=công cụ sẵn trên máy|PDF scan=OCRmyPDF|Luôn soát=số, tên riêng, bảng
anchors: chuyển ảnh thành chữ|OCR miễn phí|chuyển PDF scan thành văn bản|soát lỗi OCR
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Người mới
value: Bảng chọn cách OCR miễn phí và đoạn Python chạy được, bắt chữ số sai bằng tỷ lệ lỗi ký tự, từ lẫn chữ số và phép cộng lại tổng tiền.
format: troubleshooting
opening: question
date: 2027-02-01
publish_at: 2027-02-01T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Cần lấy chữ trong ảnh hay bản scan mà không muốn gõ lại? Hãy dùng thứ bạn đang có. Một tấm ảnh thì dùng công cụ đọc chữ trên điện thoại hoặc máy tính. Ảnh hay PDF nhỏ được phép tải lên mạng thì mở bằng Google Docs từ Google Drive. PDF scan cần giữ riêng tư và tìm kiếm được thì chạy **OCRmyPDF** ngay trên máy. Sau đó đối chiếu từng con số, từng tên riêng với bản gốc, vì OCR sai rất lặng lẽ.

OCR là nhận dạng ký tự quang học: phần mềm nhìn ảnh chụp các con chữ rồi đoán đó là ký tự gì. Chữ "đoán" rất quan trọng. Bản scan mắt bạn thấy đẹp vẫn có thể biến số 7 thành số 1.

## Chọn cách làm trong một bảng

| Tài liệu của bạn | Cách miễn phí | Có ở lại trên máy? | Cần để ý |
| --- | --- | --- | --- |
| Ảnh đã lưu trên iPhone | Live Text | Xem điều khoản riêng tư của Apple | Không phải ngôn ngữ, vùng nào cũng có |
| Nội dung trên màn hình Windows 11 | Snipping Tool, mục Text actions | Có, theo Microsoft | Dán ra rồi soát |
| Ảnh nằm trong sổ ghi chú | OneNote, Copy Text from Picture | Tuỳ cách bạn đồng bộ | Có thể phải đợi xử lý |
| Ảnh hoặc PDF nhỏ | Google Drive, mở bằng Google Docs | Không, file được tải lên | Bảng và cột hay mất |
| PDF scan nhiều trang | OCRmyPDF | Có | Phải cài đặt và dùng dòng lệnh |
| Từng ảnh trong một script | Tesseract | Có | Phụ thuộc nhiều vào chất lượng ảnh |

Trước khi tải giấy tờ tuỳ thân, hồ sơ bệnh án hay hợp đồng lên đâu đó, hãy xem [bảo mật dữ liệu khi dùng AI](@guide:ai-privacy-checklist). Tài liệu không phải của bạn thì nên xử lý ngay trên máy.

## Cách 1: công cụ có sẵn

**iPhone.** [Hướng dẫn của Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) mô tả: bật Live Text trong phần Ngôn ngữ & Vùng, mở ảnh, chạm nút phát hiện văn bản, chọn đoạn chữ rồi sao chép. Dán vào Ghi chú. Live Text không có cho mọi ngôn ngữ và khu vực, nên hãy kiểm tra tiếng bạn cần có được hỗ trợ không.

**Windows 11.** [Trang Snipping Tool của Microsoft](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) hướng dẫn chụp vùng màn hình, chọn **Text actions**, rồi sao chép một phần hoặc toàn bộ chữ. Microsoft cho biết việc nhận dạng này chạy ngay trên máy bạn. Trang đó không liệt kê ngôn ngữ hỗ trợ, nên hãy thử với tiếng Việt trước khi tin.

**OneNote.** Chèn ảnh, bấm chuột phải và chọn **Copy Text from Picture**. Với bản in nhiều trang, OneNote cho chép một trang hoặc tất cả. [Microsoft lưu ý](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) lệnh này có thể chưa hiện ngay khi ảnh còn đang được xử lý.

## Cách 2: Google Drive sang Google Docs

Trên máy tính, tải file lên Drive, bấm chuột phải, chọn **Mở bằng**, rồi **Google Tài liệu**. Bạn sẽ có một tài liệu mới chứa chữ đã nhận dạng.

[Trang trợ giúp của Google](https://support.google.com/drive/answer/176692?hl=en) nêu vài điều kiện, nên đọc trước khi trách công cụ:

- File nên từ 2 MB trở xuống.
- Chữ nên cao ít nhất 10 pixel.
- Trang phải quay đúng chiều, nên hãy xoay trước.
- Ảnh nét, sáng đều, tương phản rõ và phông chữ phổ biến cho kết quả tốt hơn.
- In đậm, in nghiêng, ngắt dòng thường được giữ. Danh sách, bảng, cột, chú thích cuối trang thường không.

PDF lớn hơn thì tách nhỏ, hoặc dùng cách chạy trên máy bên dưới.

## Cách 3: chạy trên máy, riêng tư, cho PDF scan

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) là phần mềm mã nguồn mở. Nó dùng bộ máy Tesseract và thêm một lớp chữ vào PDF scan. Bạn tìm kiếm và sao chép được, còn trang vẫn trông như bản scan. Cài theo tài liệu của dự án cho hệ điều hành của bạn, rồi chạy:

```bash
ocrmypdf -l vie input.pdf output.pdf
```

Vài tuỳ chọn hữu ích trong [sổ tay công thức](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l vie+eng` cho tài liệu trộn hai thứ tiếng; mỗi gói ngôn ngữ phải được cài. Không ghi `-l` thì mặc định là tiếng Anh.
- `--deskew` nắn thẳng trang hơi nghiêng.
- `--rotate-pages` sửa trang bị quay ngang hoặc lộn ngược.
- `--sidecar output.txt` ghi thêm phần chữ nhận dạng ra file văn bản.

Nếu PDF đã có sẵn chữ, chương trình mặc định dừng và báo lỗi. Đó là gợi ý rằng có thể bạn không cần OCR: hãy thử bôi đen chữ trong trình đọc PDF trước.

Với một ảnh đơn lẻ, [dòng lệnh Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) in chữ ra màn hình khi tên đầu ra là `-`:

```bash
tesseract trang.png - -l vie
```

[Danh sách ngôn ngữ](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) ghi tiếng Việt có mã `vie`. Thêm `tsv` vào cuối lệnh, bạn nhận được bảng có cột `conf`, là độ tin cậy cho từng từ. Từ có điểm thấp nên soát trước. Điểm cao không chứng minh là đúng.

## Khi kết quả toàn rác

Hãy sửa ảnh trước khi đổi công cụ. [Hướng dẫn chất lượng của Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) nêu các nguyên nhân quen thuộc:

| Triệu chứng | Nguyên nhân dễ gặp | Nên thử |
| --- | --- | --- |
| Sai chữ khắp nơi | Độ phân giải thấp | Scan lại từ 300 DPI trở lên |
| Dòng bị dính hoặc lộn xộn | Trang nghiêng | Nắn thẳng hoặc chụp lại chính diện |
| Ký hiệu lạ ở mép | Viền đen của máy scan | Cắt bỏ viền |
| Cắt sát chữ thì đọc kém | Không có lề, hoặc lề quá rộng | Chừa một viền nhỏ |
| Chấm bụi thành dấu câu | Nhiễu | Chiếu sáng tốt hơn, scan sạch hơn |
| Số trong bảng bị xáo | Không hiểu bố cục | Cắt từng cột, hoặc gõ tay |

Chụp bằng điện thoại thì giữ máy song song với giấy, để đèn chiếu xiên cho đỡ loá, và cho trang giấy lấp đầy khung hình. Với tiếng Việt, hãy phóng to xem dấu có rõ không: dấu mờ thì máy chỉ còn cách đoán.

Chữ viết tay là chuyện khác. Tài liệu của OCRmyPDF nói nó không nhận được chữ viết tay. Họ cũng cảnh báo thứ tự đọc ở trang nhiều cột có thể sai, và đôi khi trả về chuỗi vô nghĩa.

## Soát lỗi, đừng chỉ đọc lướt

Đọc lướt bỏ sót đúng những lỗi làm mất tiền. Có ba phép kiểm rẻ:

1. **Đo** trên mẫu: gõ tay vài dòng rồi so.
2. **Gắn cờ từ đáng ngờ** vừa có chữ vừa có số, như `12O00`.
3. **Tính lại** mọi chỗ có phép tính: thành tiền và tổng cộng.

Lưu thành `soat_ocr.py` rồi chạy `python3 soat_ocr.py`. Mã chỉ dùng thư viện chuẩn. Hoá đơn trong mã là **mẫu bịa bằng tay** để minh hoạ, không công cụ OCR nào tạo ra nó.

```python
import re
from unicodedata import normalize

# Mẫu bịa: một hoá đơn giả định. TRUTH là bản gõ tay theo ảnh,
# OCR bắt chước lỗi đọc hay gặp. Không công cụ OCR nào tạo ra nó.
TRUTH = """Vở ô ly 2 x 15000 = 30000
Bút bi 3 x 5000 = 15000
Bìa hồ sơ 1 x 12000 = 12000
TỔNG 57000"""
OCR = """Vở ô ly 2 x 15000 = 30000
Bút b1 3 x 5000 = 15000
Bìa hồ sơ 1 x 12000 = 12O00
TỔNG 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Từ vừa có chữ vừa có số: b1, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TỔNG (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"dòng {n}: {qty} x {price} bằng {amount}, bản chữ ghi {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"dòng {n}: các món cộng lại {running}, bản chữ ghi {total.group(1)}")
    return problems


print(f"tỷ lệ lỗi ký tự: {error_rate(TRUTH, OCR):.1%}")
print("từ lẫn chữ và số:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["b1", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Kết quả in ra:

```text
tỷ lệ lỗi ký tự: 3.4%
từ lẫn chữ và số: ['b1', '12O00']
dòng 3: 1 x 12000 bằng 12000, bản chữ ghi 12O00
dòng 4: các món cộng lại 57000, bản chữ ghi 51000
```

Chỉ ba ký tự sai, tỷ lệ lỗi 3,4 phần trăm, nghe có vẻ ổn. Thế mà tổng tiền sai. Lỗi 57000 thành 51000 không lẫn chữ với số, nên chỉ phép cộng lại mới bắt được. Vì vậy một con số điểm là không đủ.

Hãy sửa mẫu trong `check_sums` cho khớp bố cục của bạn, thay `TRUTH` và `OCR` bằng văn bản thật. Nhớ sửa hoặc xoá các dòng `assert`, vì chúng khoá kết quả của mẫu.

## Nhờ trợ lý AI dọn dẹp

Trợ lý chat có thể nối lại dòng bị gãy hoặc xếp thành bảng. Nó cũng có thể âm thầm "sửa" một con số hay bịa ra từ còn thiếu, đúng kiểu [AI bịa thông tin](@guide:hallucination). Hãy yêu cầu giữ nguyên mọi ký tự trừ khi bạn đồng ý, đánh dấu chỗ không đọc được bằng `[?]`, rồi so đầu ra của nó với bản OCR chứ đừng so bằng trí nhớ.

Tài liệu dài thì xem [dùng AI tóm tắt PDF](@guide:ai-summarize-documents), nhớ OCR trước. Muốn đưa bảng vào bảng tính, đọc [AI làm việc với Excel và Google Sheets](@guide:ai-for-excel). Số liệu bạn định trích dẫn thì giữ [checklist kiểm tra thông tin](@res:hallucination) bên cạnh.

## Đi sâu hơn

**Tỷ lệ lỗi ký tự và lỗi từ.** Mã tính khoảng cách sửa (thêm, xoá, thay) chia cho độ dài bản chuẩn. Tỷ lệ lỗi từ làm tương tự trên từng từ và khắt khe hơn, vì sai một chữ là hỏng cả từ. Cả hai đều cần bản chuẩn do người gõ cẩn thận.

**Unicode với tiếng Việt.** Cùng một chữ có dấu có thể lưu thành một mã hoặc thành chữ cái cộng dấu rời. Mã chuẩn hoá cả hai văn bản về một dạng trước, để hai đoạn trông giống nhau không bị tính là lỗi.

**Soát chỗ dễ đau.** Với kho tài liệu dài, hãy kiểm cả những trang scan xấu nhất, đừng chỉ trang đầu. Giấy tờ pháp lý, y tế, tài chính thì soát mọi con số, bất kể tỷ lệ lỗi.

**Giữ bản gốc.** Bản chữ chỉ là bản tiện dụng. Bản scan mới là bằng chứng, nên lưu cả hai với tên giống nhau.

## Khi cách này không ổn

Phông chữ cách điệu, con dấu đè lên chữ, giấy in nhiệt đã mờ, chữ viết tay và trang nhiều cột dày đặc thường làm công cụ miễn phí bó tay. Lúc đó gõ tay có thể nhanh hơn sửa. Phép tính lại chỉ giúp ở chỗ các số phải khớp nhau; nó không phát hiện được số tài khoản hay tên người bị đọc sai.

## Những điểm chính

- Một tấm ảnh thì dùng công cụ sẵn trên điện thoại hoặc Windows.
- PDF scan cần giữ trên máy thì dùng OCRmyPDF.
- Cải thiện ảnh trước khi đổi công cụ.
- Đối chiếu số và tên, tính lại tổng.
- Giữ bản scan gốc cạnh bản chữ.

## Câu hỏi thường gặp

### OCR miễn phí có dùng được cho hoá đơn không?

Dùng làm bản nháp thì thường được, nhưng không bao giờ bỏ qua khâu soát. Tính lại tổng và so mã số từng ký tự.

### Làm sao biết PDF là bản scan?

Thử bôi đen một câu trong trình đọc. Nếu chỉ chọn được cả trang như một tấm ảnh thì nhiều khả năng đó là bản scan.

### OCR có giữ được bố cục bảng không?

Đừng trông cậy. Google nói bảng và cột thường không được nhận ra, còn hướng dẫn của Tesseract nói bảng rất khó nếu không xử lý bố cục thêm.

### Tải tài liệu lên mạng để OCR có an toàn không?

Tuỳ tài liệu và dịch vụ. Với nội dung nhạy cảm, ưu tiên công cụ chạy trên máy và đọc điều khoản dữ liệu.

Tiếp theo: [dùng AI tóm tắt phần chữ vừa trích](@guide:ai-summarize-documents).
