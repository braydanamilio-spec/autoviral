---
id: vietnamese-token-cost
title: Tiếng Việt tốn bao nhiêu token? Đo thật và một cái bẫy
description: Chúng tôi đo 5 cặp câu Anh-Việt bằng tiktoken: tiếng Việt tốn 1,45 đến 2,09 lần token, còn chữ tổ hợp (NFD) đội lên 3,6 đến 4,3 lần so với tiếng Anh.
date: 2026-12-03
publish_at: 2099-01-01T00:00
order: 200
category: basics
tags: token|chi phí API|tiếng Việt
tagkeys: tokens|cost|vietnamese
flow: Lấy câu mẫu>Đếm token>Kiểm tra dạng Unicode>Chuẩn hóa NFC>Đếm lại
glance: o200k_base=Việt bằng 1,45 lần Anh|cl100k_base=Việt bằng 2,09 lần Anh|Chữ NFD=Gấp 2 đến 2,5 lần NFC
anchors: tiếng Việt tốn bao nhiêu token|đếm token tiếng Việt|chuẩn hóa Unicode NFC
sources: OpenAI tiktoken (mã nguồn)|https://github.com/openai/tiktoken;;OpenAI Cookbook: How to count tokens with tiktoken|https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken;;Unicode UAX #15: Normalization Forms|https://unicode.org/reports/tr15/;;Python: unicodedata.normalize|https://docs.python.org/3/library/unicodedata.html#unicodedata.normalize
related: tokens, context, caching, prompts
value: Số liệu do chúng tôi tự đo về số token tiếng Việt so với tiếng Anh trên hai tokenizer, gồm cả dạng NFD làm số token tăng hơn gấp đôi, kèm script chạy được và cách sửa một dòng.
level: Người mới
verified: 2026-12-03
code_test: run
format: experiment
opening: surprising-number
---

Hai chuỗi nhìn giống hệt nhau trên màn hình. Một chuỗi tốn 77 token, chuỗi kia tốn 191. Chênh lệch không nằm ở nội dung, mà ở cách máy lưu dấu tiếng Việt.

Chúng tôi tự đo điều này. Bài này đưa ra con số, đoạn mã để bạn đo lại, và một dòng lệnh để sửa. Nếu bạn chưa rõ token là gì, hãy đọc [bài về token](@guide:tokens) trước.

## Chúng tôi đo thế nào

Chúng tôi viết 5 cặp câu Anh và Việt cùng nghĩa, kiểu câu hay gặp khi làm việc: tóm tắt báo cáo, báo đơn hàng, xin gửi lại tệp, dời lịch họp, mô tả lỗi trong mã. Sau đó đếm token bằng thư viện tiktoken bản 0.14.0 với hai bộ mã hóa:

- `cl100k_base`: bộ cũ hơn, của GPT-4 và GPT-3.5 Turbo.
- `o200k_base`: của GPT-4o và các dòng mới hơn như GPT-4.1, o3, GPT-5.

Bảng ánh xạ nằm trong [tiktoken/model.py](https://github.com/openai/tiktoken/blob/main/tiktoken/model.py). Toàn bộ 5 cặp câu và đoạn mã in ra mọi con số trong bảng dưới đây nằm ở phần Phụ lục để bạn tự chạy lại.

## Kết quả: tổng token của 5 câu

| Phiên bản văn bản | cl100k_base | o200k_base |
| --- | --- | --- |
| Tiếng Anh | 53 (1,00 lần) | 53 (1,00 lần) |
| Tiếng Việt, dạng dựng sẵn (NFC) | 111 (2,09 lần) | 77 (1,45 lần) |
| Tiếng Việt, dạng tổ hợp (NFD) | 227 (4,28 lần) | 191 (3,60 lần) |
| Tiếng Việt bỏ dấu | 79 (1,49 lần) | 69 (1,30 lần) |

Ba điều rút ra:

1. Cùng một ý, tiếng Việt tốn nhiều token hơn tiếng Anh, dù số ký tự lại ít hơn: 235 so với 264. Vì vậy, ước lượng chi phí bằng cách đếm ký tự sẽ sai.
2. Bộ mã hóa mới hơn thu hẹp khoảng cách đáng kể: từ 2,09 lần xuống 1,45 lần.
3. Dạng NFD đắt nhất: tính trên tổng 5 câu, nó tốn gấp khoảng 2 đến 2,5 lần dạng NFC.

Đừng vội bỏ dấu để tiết kiệm. So với NFC, bỏ dấu chỉ bớt 8 token trên `o200k_base` (từ 77 còn 69), đổi lại câu có thể đọc ra nghĩa khác ("ban" có thể là bạn, bán, bàn hay bản).

## Bẫy NFD là gì?

Chữ "ế" có thể được lưu theo hai cách. Cách một là một ký tự dựng sẵn (NFC). Cách hai là chữ "e" cộng thêm dấu mũ và dấu sắc rời (NFD). Mắt bạn thấy hai cách như nhau, nhưng bộ mã hóa thì không. Hai dạng này được định nghĩa trong [chuẩn Unicode UAX #15](https://unicode.org/reports/tr15/).

Văn bản NFD có thể lọt vào từ tệp, tên tệp hoặc công cụ trích xuất mà bạn không kiểm soát. Chúng tôi chưa đo xem ngoài thực tế nó hay gặp đến mức nào, nên hãy kiểm tra dữ liệu của bạn thay vì đoán.

## Tự kiểm tra trong 5 phút

Không cần thư viện ngoài để phát hiện và sửa:

```python
import unicodedata

def sua_nfd(text):
    fixed = unicodedata.normalize("NFC", text)
    if fixed != text:
        print("Có ký tự chưa chuẩn hóa:", len(text), "->", len(fixed))
    return fixed
```

Muốn đếm token thật, cài `pip install tiktoken` rồi chạy:

```python
import unicodedata, tiktoken

enc = tiktoken.get_encoding("o200k_base")
cau = "Hãy tóm tắt báo cáo này trong năm gạch đầu dòng."
for dang in ("NFC", "NFD"):
    s = unicodedata.normalize(dang, cau)
    print(dang, len(s), "ký tự,", len(enc.encode(s)), "token")
```

Nếu dòng NFD có số token lớn hơn hẳn dòng NFC là bạn đã chạy đúng. Sau đó, đặt `sua_nfd` ngay tại chỗ văn bản đi vào hệ thống, trước khi gửi cho mô hình.

## Đi sâu hơn: nơi nên đặt bước chuẩn hóa

**RAG và tìm kiếm.** Hãy chuẩn hóa cả tài liệu lúc lập chỉ mục lẫn câu hỏi lúc truy vấn. Nếu một bên là NFC, một bên là NFD, phép so khớp chuỗi chính xác sẽ trượt dù chữ trông giống hệt nhau. Xem [bài về RAG](@guide:rag).

**Prompt caching.** Cache chỉ khớp khi phần đầu prompt giống hệt nhau. Cùng một đoạn chỉ dẫn mà lúc là NFC, lúc là NFD thì với máy đó là hai chuỗi khác nhau. Xem [prompt caching](@guide:caching).

**Cửa sổ ngữ cảnh.** Tốn nhiều token hơn nghĩa là cửa sổ ngữ cảnh chứa được ít tài liệu tiếng Việt hơn. Xem [cửa sổ ngữ cảnh](@guide:context).

**Đừng dùng NFKC một cách mù quáng.** NFKC còn gộp cả những ký tự tương thích, ví dụ số mũ thành số thường. Với việc chỉ sửa dấu tiếng Việt, NFC là đủ. Chi tiết trong [tài liệu unicodedata của Python](https://docs.python.org/3/library/unicodedata.html#unicodedata.normalize).

**Giới hạn của phép đo.** Mẫu chỉ có 5 cặp câu ngắn do chúng tôi tự viết, nên tỷ lệ với văn bản của bạn có thể khác. Chúng tôi cũng chỉ đo hai bộ mã hóa của OpenAI. Claude và Gemini tách token theo cách khác, nên hãy dùng công cụ đếm token chính thức của từng hãng. [Hướng dẫn đếm token của OpenAI](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken) giải thích thêm vì sao tin nhắn chat tốn thêm vài token so với văn bản thô.

## Phụ lục: chạy lại phép đo

Cài `pip install tiktoken==0.14.0` rồi chạy:

```python
import unicodedata, tiktoken

PAIRS = [
    ("Please summarize this report in five bullet points.", "Hãy tóm tắt báo cáo này trong năm gạch đầu dòng."),
    ("Your order has been shipped and will arrive on Friday.", "Đơn hàng của bạn đã được gửi và sẽ đến vào thứ Sáu."),
    ("I cannot find the attachment, could you send it again?", "Tôi không thấy tệp đính kèm, bạn gửi lại giúp được không?"),
    ("The meeting moved to nine o'clock tomorrow morning.", "Cuộc họp được dời sang chín giờ sáng mai."),
    ("This function returns an error when the list is empty.", "Hàm này trả về lỗi khi danh sách rỗng."),
]

def bo_dau(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    return s.replace("đ", "d").replace("Đ", "D")

rows = {
    "EN": [en for en, vi in PAIRS],
    "VI NFC": [unicodedata.normalize("NFC", vi) for en, vi in PAIRS],
    "VI NFD": [unicodedata.normalize("NFD", vi) for en, vi in PAIRS],
    "VI bo dau": [bo_dau(vi) for en, vi in PAIRS],
}
for name in ("cl100k_base", "o200k_base"):
    enc = tiktoken.get_encoding(name)
    for label, texts in rows.items():
        print(name, label, sum(len(enc.encode(t)) for t in texts), "token,", sum(map(len, texts)), "ky tu")
```

## Việc nên làm hôm nay

Lấy một tệp tiếng Việt thật trong dự án, chạy `sua_nfd(open("tep.txt", encoding="utf-8").read())` (thay `tep.txt` bằng tên tệp). Nếu có thông báo hiện ra, có thể bạn đang tốn token thừa. Hãy đếm token trước và sau khi sửa để biết chắc. Muốn viết prompt gọn hơn nữa, xem [cách viết prompt](@guide:prompts).

## Câu hỏi thường gặp

### Có nên viết prompt bằng tiếng Anh để tiết kiệm?

Có thể tiết kiệm token đầu vào, nhưng chúng tôi chưa đo chất lượng câu trả lời. Hãy thử cả hai cách với việc thật của bạn rồi so sánh.

### Làm sao biết văn bản của tôi chưa ở dạng NFC?

Chạy phép so sánh `unicodedata.normalize("NFC", text) != text`. Nếu kết quả là `True`, văn bản chưa ở dạng NFC.

### Chuẩn hóa NFC có làm đổi nghĩa không?

Với chữ tiếng Việt, nó chỉ gộp chữ cái và dấu thành ký tự dựng sẵn. Chữ hiển thị trên màn hình vẫn giữ nguyên.

### Con số này có áp dụng cho Claude không?

Không. Chúng tôi chỉ đo hai bộ mã hóa trong tiktoken của OpenAI. Với Claude, hãy dùng công cụ đếm token của Anthropic.
