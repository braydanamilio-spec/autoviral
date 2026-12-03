---
id: vietnamese-token-cost
title: Tiếng Việt tốn bao nhiêu token? Đo thật và một cái bẫy
description: Chúng tôi đo 5 cặp câu Anh-Việt bằng tiktoken: tiếng Việt tốn 1,45 đến 2,09 lần token, còn chữ tổ hợp (NFD) đội lên 3,6 đến 4,3 lần.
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
value: Our own measurement of Vietnamese vs English token counts on two tokenizers, including the NFD form that more than doubles the count, with a runnable script and a one-line fix.
level: Người mới
verified: 2026-12-03
format: experiment
opening: surprising-number
---

Hai chuỗi nhìn giống hệt nhau trên màn hình. Một chuỗi tốn 77 token, chuỗi kia tốn 191. Chênh lệch không nằm ở nội dung mà ở cách máy lưu dấu tiếng Việt.

Chúng tôi tự đo điều này. Bài này cho bạn con số, đoạn mã để đo lại, và một dòng lệnh để sửa. Nếu bạn chưa rõ token là gì, hãy đọc [bài về token](@guide:tokens) trước.

## Chúng tôi đo thế nào

Chúng tôi viết 5 cặp câu Anh và Việt cùng nghĩa, kiểu câu hay gặp khi làm việc: tóm tắt báo cáo, báo đơn hàng, xin gửi lại tệp, dời lịch họp, mô tả lỗi code. Sau đó đếm token bằng thư viện tiktoken bản 0.14.0 với hai bộ mã hóa:

- `cl100k_base`: dùng cho dòng GPT-4 và GPT-3.5 Turbo.
- `o200k_base`: dùng cho dòng GPT-4o.

Bảng ánh xạ mô hình sang bộ mã hóa nằm trong [mã nguồn tiktoken](https://github.com/openai/tiktoken).

## Kết quả: tổng token của 5 câu

| Phiên bản văn bản | cl100k_base | o200k_base |
| --- | --- | --- |
| Tiếng Anh | 53 (1,00 lần) | 53 (1,00 lần) |
| Tiếng Việt, dạng dựng sẵn (NFC) | 111 (2,09 lần) | 77 (1,45 lần) |
| Tiếng Việt, dạng tổ hợp (NFD) | 227 (4,28 lần) | 191 (3,60 lần) |
| Tiếng Việt bỏ dấu | 79 (1,49 lần) | 69 (1,30 lần) |

Ba điều rút ra:

1. Cùng một ý, tiếng Việt tốn nhiều token hơn tiếng Anh. Số ký tự lại ít hơn: 235 so với 264. Đếm ký tự để ước lượng chi phí sẽ sai.
2. Bộ mã hóa mới hơn thu hẹp khoảng cách đáng kể: từ 2,09 lần xuống 1,45 lần.
3. Dạng NFD là thứ đắt nhất: gấp khoảng 2 đến 2,5 lần dạng NFC của chính câu đó.

Đừng vội bỏ dấu để tiết kiệm. Bỏ dấu chỉ giảm thêm 8 token trên `o200k_base`, đổi lại câu có thể đọc ra nghĩa khác ("ban" có thể là bạn, bán, bàn hay bản).

## Bẫy NFD là gì?

Chữ "ế" có thể được lưu theo hai cách. Cách một là một ký tự dựng sẵn (NFC). Cách hai là chữ "e" cộng thêm dấu mũ và dấu sắc rời (NFD). Mắt bạn thấy như nhau, còn bộ mã hóa thì không. Hai dạng này được định nghĩa trong [chuẩn Unicode UAX #15](https://unicode.org/reports/tr15/).

Văn bản NFD có thể đến từ tệp, tên tệp hoặc công cụ trích xuất mà bạn không kiểm soát. Chúng tôi không đo tần suất gặp nó ngoài thực tế, nên hãy kiểm tra dữ liệu của bạn thay vì đoán.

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

Bạn đã làm đúng khi dòng NFD có số token lớn hơn hẳn dòng NFC. Sau đó đặt `sua_nfd` ngay chỗ văn bản đi vào hệ thống, trước khi gửi cho mô hình.

## Đi sâu hơn: nơi nên đặt bước chuẩn hóa

**RAG và tìm kiếm.** Chuẩn hóa cả tài liệu lúc lập chỉ mục lẫn câu hỏi lúc truy vấn. Nếu một bên NFC, một bên NFD, phép so khớp chuỗi chính xác sẽ trượt dù chữ trông giống nhau. Xem [bài về RAG](@guide:rag).

**Caching prompt.** Cache khớp theo phần đầu giống hệt. Cùng một đoạn chỉ dẫn mà lúc NFC lúc NFD là hai chuỗi khác nhau. Xem [prompt caching](@guide:caching).

**Cửa sổ ngữ cảnh.** Nhiều token hơn nghĩa là chứa được ít tài liệu tiếng Việt hơn. Xem [cửa sổ ngữ cảnh](@guide:context).

**Đừng dùng NFKC một cách mù quáng.** NFKC còn gộp cả những ký tự tương thích, ví dụ số mũ thành số thường. Với việc chỉ sửa dấu tiếng Việt, NFC là đủ. Chi tiết trong [tài liệu unicodedata của Python](https://docs.python.org/3/library/unicodedata.html#unicodedata.normalize).

**Giới hạn của phép đo.** Mẫu chỉ có 5 cặp câu ngắn do chúng tôi tự viết, nên tỷ lệ của bạn có thể khác. Chúng tôi chỉ đo hai bộ mã hóa của OpenAI. Claude và Gemini dùng cách tách token khác, hãy dùng công cụ đếm token chính thức của từng hãng. [Hướng dẫn đếm token của OpenAI](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken) giải thích thêm vì sao tin nhắn chat tốn thêm vài token so với văn bản thô.

## Việc nên làm hôm nay

Lấy một tệp tiếng Việt thật trong dự án, chạy `sua_nfd` trên nội dung của nó. Nếu có thông báo hiện ra, bạn đang trả tiền cho token thừa. Muốn viết prompt gọn hơn nữa, xem [cách viết prompt](@guide:prompts).

## Câu hỏi thường gặp

### Có nên viết prompt bằng tiếng Anh để tiết kiệm?

Có thể tiết kiệm token đầu vào, nhưng chúng tôi không đo chất lượng câu trả lời. Hãy thử cả hai trên việc của bạn rồi so.

### Làm sao biết văn bản của tôi là NFD?

So sánh `unicodedata.normalize("NFC", text) != text`. Nếu đúng thì văn bản chưa ở dạng NFC.

### Chuẩn hóa NFC có làm đổi nghĩa không?

Với chữ tiếng Việt, nó chỉ gộp chữ và dấu thành ký tự dựng sẵn. Chữ hiển thị giữ nguyên.

### Con số này có áp dụng cho Claude không?

Không. Chúng tôi chỉ đo hai bộ mã hóa trong tiktoken.
