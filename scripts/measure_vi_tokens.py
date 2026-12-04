#!/usr/bin/env python3
"""Reproduces the English vs Vietnamese token counts quoted in the token guides (pip install tiktoken==0.14.0)."""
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
