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
value: Bảng chọn cách OCR miễn phí và đoạn Python chạy được, bắt lỗi con số bằng tỷ lệ lỗi ký tự, từ lẫn cả chữ lẫn số, và phép cộng lại tổng tiền.
format: troubleshooting
opening: question
date: 2027-02-01
publish_at: 2027-02-01T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Cần lấy chữ trong ảnh hay bản scan mà không muốn gõ lại? Hãy dùng thứ bạn đang có sẵn. Với một tấm ảnh, dùng công cụ đọc chữ trên điện thoại hoặc máy tính. Với ảnh hay PDF nhỏ mà bạn được phép tải lên mạng, mở bằng Google Docs từ Google Drive. Với PDF scan cần giữ riêng tư và muốn tìm kiếm được, chạy **OCRmyPDF** ngay trên máy. Sau đó đối chiếu từng con số, từng tên riêng với bản gốc, vì OCR thường sai mà không báo gì.

OCR là nhận dạng ký tự quang học: phần mềm nhìn ảnh chụp các con chữ rồi đoán đó là ký tự gì. Hãy để ý chữ "đoán". Một bản scan bạn nhìn thấy rất đẹp vẫn có thể bị đọc số 7 thành số 1.

## Chọn cách làm qua một bảng

| Tài liệu của bạn | Cách miễn phí | Tệp có ở lại trên máy? | Cần để ý |
| --- | --- | --- | --- |
| Ảnh đã lưu trên iPhone | Live Text | Xem điều khoản riêng tư của Apple | Không phải ngôn ngữ, vùng nào cũng có |
| Nội dung trên màn hình Windows 11 | Snipping Tool, mục Text actions | Có, theo Microsoft | Sao chép, dán ra rồi soát lại |
| Ảnh nằm trong sổ ghi chú | OneNote, Copy Text from Picture | Tùy cách bạn đồng bộ | Có thể phải đợi xử lý |
| Ảnh hoặc PDF nhỏ | Google Drive, mở bằng Google Docs | Không, tệp được tải lên | Bảng và cột hay mất |
| PDF scan nhiều trang | OCRmyPDF | Có | Phải cài đặt và gõ lệnh trong terminal |
| Xử lý từng ảnh bằng script | Tesseract | Có | Phụ thuộc nhiều vào chất lượng ảnh |

Trước khi tải giấy tờ tùy thân, hồ sơ bệnh án hay hợp đồng lên đâu đó, hãy xem [bảo mật dữ liệu khi dùng AI](@guide:ai-privacy-checklist). Nếu tài liệu không phải của bạn, đừng chia sẻ đi đâu mà hãy xử lý ngay trên máy.

## Cách 1: công cụ có sẵn

**iPhone.** [Hướng dẫn của Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) mô tả cách làm: kiểm tra Live Text đã bật trong phần Ngôn ngữ & Vùng, mở ảnh, chạm nút phát hiện văn bản, chọn đoạn chữ rồi sao chép. Sau đó dán vào Ghi chú. Live Text không có cho mọi ngôn ngữ và khu vực, nên hãy kiểm tra xem ngôn ngữ bạn cần có được hỗ trợ không.

**Windows 11.** [Trang Snipping Tool của Microsoft](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) hướng dẫn chụp một vùng màn hình, chọn **Text actions**, rồi sao chép một phần hoặc toàn bộ chữ. Microsoft cho biết việc nhận dạng này chạy ngay trên máy bạn. Trang đó không liệt kê các ngôn ngữ được hỗ trợ, nên hãy thử với tiếng Việt trước khi dựa vào nó.

**OneNote.** Chèn ảnh, bấm chuột phải và chọn **Copy Text from Picture**. Với bản in nhiều trang, OneNote cho phép chép một trang hoặc tất cả các trang. [Microsoft lưu ý](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) lệnh này có thể chưa hiện ra ngay khi ảnh còn đang được xử lý.

## Cách 2: Google Drive sang Google Docs

Trên máy tính, tải tệp lên Drive, bấm chuột phải, chọn **Mở bằng**, rồi **Google Tài liệu**. Bạn sẽ có một tài liệu mới chứa chữ đã nhận dạng.

[Trang trợ giúp của Google](https://support.google.com/drive/answer/176692?hl=en) nêu vài điều kiện mà bạn nên biết trước khi trách công cụ:

- Tệp nên từ 2 MB trở xuống.
- Chữ nên cao ít nhất 10 pixel.
- Trang phải đúng chiều, nên hãy xoay lại trước.
- Ảnh nét, sáng đều, tương phản rõ và dùng phông chữ phổ biến sẽ cho kết quả tốt nhất.
- In đậm, in nghiêng và ngắt dòng thường được giữ lại. Danh sách, bảng, cột và chú thích cuối trang thường bị mất.

Nếu PDF lớn hơn, hãy tách nhỏ, hoặc dùng cách chạy trên máy ở bên dưới.

## Cách 3: chạy trên máy, riêng tư, cho PDF scan

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) là phần mềm mã nguồn mở. Nó dùng công cụ nhận dạng Tesseract và thêm một lớp chữ vào PDF scan, nhờ đó bạn tìm kiếm và sao chép được chữ mà trang vẫn trông y như bản scan. Cài đặt theo tài liệu của dự án cho hệ điều hành của bạn, rồi chạy lệnh cơ bản:

```bash
ocrmypdf -l vie input.pdf output.pdf
```

Vài tùy chọn hữu ích trong [trang cookbook](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l vie+eng` cho tài liệu có cả hai thứ tiếng; gói ngôn ngữ nào cũng phải được cài sẵn. Không ghi `-l` thì chương trình mặc định là tiếng Anh.
- `--deskew` nắn thẳng trang hơi nghiêng.
- `--rotate-pages` xoay lại trang bị nằm ngang hoặc lộn ngược.
- `--sidecar output.txt` ghi thêm phần chữ nhận dạng ra tệp văn bản.

Nếu PDF đã có sẵn lớp chữ, theo mặc định chương trình sẽ dừng và báo lỗi. Đó là dấu hiệu có thể bạn không cần OCR: hãy thử bôi đen chữ trong trình đọc PDF trước.

Với một ảnh đơn lẻ, [dòng lệnh Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) in chữ ra màn hình nếu bạn đặt tên đầu ra là `-`:

```bash
tesseract trang.png - -l vie
```

[Danh sách ngôn ngữ](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) ghi tiếng Việt có mã `vie`. Thêm `tsv` vào cuối lệnh, bạn sẽ nhận được một bảng có cột `conf`, tức độ tin cậy của từng từ. Hãy soát những từ có điểm thấp trước. Điểm cao cũng không chứng minh được là từ đó đúng.

## Khi kết quả toàn chữ vô nghĩa

Hãy cải thiện ảnh trước khi đổi công cụ. [Hướng dẫn chất lượng của Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) nêu các nguyên nhân quen thuộc:

| Biểu hiện | Nguyên nhân thường gặp | Nên thử |
| --- | --- | --- |
| Sai chữ khắp nơi | Độ phân giải thấp | Scan lại từ 300 DPI trở lên |
| Dòng bị dính hoặc lộn xộn | Trang nghiêng | Nắn thẳng hoặc chụp lại chính diện |
| Ký hiệu lạ ở mép | Viền đen của máy scan | Cắt bỏ viền |
| Cắt ảnh sát chữ thì không ra gì hoặc đọc kém | Không có lề, hoặc lề quá rộng | Chừa một viền nhỏ |
| Chấm bụi thành dấu câu | Nhiễu | Chiếu sáng tốt hơn, scan sạch hơn |
| Số trong bảng bị xáo | Không hiểu bố cục | Cắt từng cột, hoặc gõ tay |

Khi chụp bằng điện thoại, hãy giữ máy song song với tờ giấy, chiếu đèn từ bên cạnh cho đỡ lóa, và để trang giấy lấp đầy khung hình. Với tiếng Việt, hãy phóng to xem dấu có rõ không: dấu mờ thì máy chỉ còn cách đoán.

Chữ viết tay là chuyện khác. Tài liệu của OCRmyPDF nói nó không nhận dạng được chữ viết tay. Tài liệu cũng cảnh báo rằng thứ tự đọc ở trang nhiều cột có thể bị sai, và đôi khi kết quả là chuỗi ký tự vô nghĩa.

## Soát lỗi, đừng chỉ đọc lướt

Đọc lướt sẽ bỏ sót đúng những lỗi khiến bạn mất tiền. Có ba cách kiểm tra đơn giản:

1. **Đo** trên một mẫu nhỏ: gõ tay vài dòng rồi so.
2. **Đánh dấu từ đáng ngờ** vừa có chữ vừa có số, như `12O00`.
3. **Tính lại** mọi chỗ có phép tính: thành tiền từng dòng và tổng cộng.

Lưu thành `soat_ocr.py` rồi chạy `python3 soat_ocr.py`. Mã chỉ dùng thư viện chuẩn. Hóa đơn trong mã là **mẫu do chúng tôi tự đặt ra** để minh họa, không phải do công cụ OCR nào tạo ra.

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

Chỉ có ba ký tự sai, tỷ lệ lỗi 3,4%, nghe có vẻ ổn. Thế nhưng tổng tiền lại sai. Lỗi thứ ba, 57000 bị đọc thành 51000, không lẫn chữ với số, nên chỉ phép cộng lại mới phát hiện được. Vì vậy chỉ nhìn một con số điểm là không đủ.

Hãy sửa các biểu thức mẫu trong `check_sums` cho khớp với bố cục tài liệu của bạn, và thay `TRUTH`, `OCR` bằng văn bản thật. Nhớ sửa hoặc xóa các dòng `assert`, vì chúng chỉ đúng với kết quả của ví dụ mẫu.

## Nhờ trợ lý AI dọn dẹp

Trợ lý chat có thể nối lại những dòng bị ngắt sai hoặc xếp các dòng thành bảng. Nhưng nó cũng có thể âm thầm "sửa" một con số hay tự thêm từ còn thiếu, đúng kiểu [AI bịa thông tin](@guide:hallucination). Hãy yêu cầu nó giữ nguyên mọi ký tự trừ khi bạn đồng ý, đánh dấu chỗ không đọc được bằng `[?]`, rồi so kết quả của nó với bản OCR, đừng chỉ so bằng trí nhớ.

Với tài liệu dài, xem [dùng AI tóm tắt PDF](@guide:ai-summarize-documents), và nhớ chạy OCR trước. Muốn đưa bảng vào bảng tính, hãy đọc [AI làm việc với Excel và Google Sheets](@guide:ai-for-excel). Với số liệu bạn định trích dẫn, hãy để sẵn [checklist kiểm tra thông tin](@res:hallucination) bên cạnh.

## Đi sâu hơn

**Tỷ lệ lỗi ký tự và lỗi từ.** Đoạn mã tính khoảng cách chỉnh sửa (số lần thêm, xóa, thay ký tự) rồi chia cho độ dài bản chuẩn. Tỷ lệ lỗi từ tính tương tự nhưng theo từng từ, nên khắt khe hơn, vì sai một chữ cái là hỏng cả từ. Cả hai đều cần một bản chuẩn đáng tin do người gõ.

**Unicode với tiếng Việt.** Cùng một chữ có dấu có thể được lưu thành một mã duy nhất, hoặc thành chữ cái cộng với dấu rời. Đoạn mã chuẩn hóa cả hai văn bản về cùng một dạng trước, để hai đoạn trông giống hệt nhau không bị tính là lỗi.

**Kiểm tra ở chỗ dễ sai nhất.** Với kho tài liệu dài, hãy lấy mẫu từ những trang scan xấu nhất, đừng chỉ xem trang đầu. Với giấy tờ pháp lý, y tế, tài chính, hãy soát mọi con số, bất kể tỷ lệ lỗi là bao nhiêu.

**Giữ bản gốc.** Bản chữ chỉ là bản sao cho tiện dùng. Bản scan mới là bằng chứng, nên hãy lưu cả hai và đặt tên giống nhau.

## Khi nào cách này không hiệu quả

Phông chữ cách điệu, con dấu đè lên chữ, giấy in nhiệt đã mờ, chữ viết tay và trang nhiều cột dày đặc thường khiến công cụ miễn phí bó tay. Khi đó, gõ tay có khi còn nhanh hơn ngồi sửa. Phép tính lại chỉ giúp ở chỗ các con số phải khớp nhau; nó không phát hiện được số tài khoản hay tên người bị đọc sai.

## Những điều cần nhớ

- Một tấm ảnh thì dùng công cụ sẵn trên điện thoại hoặc Windows.
- PDF scan cần giữ trên máy thì dùng OCRmyPDF.
- Cải thiện ảnh trước khi đổi công cụ.
- Đối chiếu số và tên, rồi tính lại tổng.
- Giữ bản scan gốc cạnh bản chữ.

## Câu hỏi thường gặp

### OCR miễn phí có dùng được cho hóa đơn không?

Dùng làm bản nháp thì thường được, nhưng đừng bao giờ bỏ qua khâu soát. Hãy tính lại tổng và so từng ký tự của các mã số.

### Làm sao biết PDF là bản scan?

Thử bôi đen một câu trong trình đọc. Nếu chỉ chọn được cả trang như một tấm ảnh thì nhiều khả năng đó là bản scan.

### OCR có giữ được bố cục bảng không?

Đừng trông cậy vào điều đó. Google cho biết bảng và cột thường không được nhận ra, còn hướng dẫn của Tesseract nói bảng rất khó nếu không xử lý bố cục thêm.

### Tải tài liệu lên mạng để OCR có an toàn không?

Còn tùy tài liệu và dịch vụ. Với nội dung nhạy cảm, hãy ưu tiên công cụ chạy trên máy và đọc điều khoản dữ liệu của dịch vụ.

Tiếp theo: [dùng AI tóm tắt phần chữ vừa trích](@guide:ai-summarize-documents).
