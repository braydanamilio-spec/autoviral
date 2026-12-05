---
id: rag
title: RAG cho người mới: trả lời những câu hỏi khó nhằn
description: RAG là gì, khi nào nên bỏ qua, vì sao gõ không dấu làm tìm kiếm trượt và cách tự kiểm tra, trả lời qua những câu một đồng nghiệp hoài nghi sẽ hỏi.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, agents
value: Thí nghiệm tự chạy trên dữ liệu tiếng Việt (có dấu, không dấu, hỏi lệch từ, mã sản phẩm) với tìm kiếm từ khóa, phép tính token dán hết so với truy xuất và bảng quyết định.
verified: 2026-12-04
updated: 2026-12-04
code_test: run
sources: Lewis và cộng sự: Retrieval-Augmented Generation|https://arxiv.org/abs/2005.11401;;Anthropic: Contextual Retrieval|https://www.anthropic.com/research/contextual-retrieval;;Liu và cộng sự: Lost in the Middle|https://arxiv.org/abs/2307.03172;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: qa-interview
opening: mistake
ai_review: c956a00812886ed4 2026-12-05 AI reviewer (not the author)
---

Một lỗi rất dễ mắc với RAG là dựng quá sớm: cài cơ sở dữ liệu vector, đường ống embedding, script chia đoạn, tất cả cho một bản nội quy ba trang mà dán thẳng vào prompt là xong. Lỗi ngược lại: nhét cả nghìn trang vào mỗi câu hỏi rồi thắc mắc sao chậm, tốn mà trả lời mơ hồ. Bài này viết dạng hỏi đáp, theo những câu một đồng nghiệp hay vặn trước khi duyệt dự án, kèm một thí nghiệm nhỏ bạn chạy lại được.

## Hiểu cho đúng đã

**Hỏi: RAG là gì, nói một câu?**
Trước khi mô hình trả lời, phần mềm của bạn tra đoạn văn liên quan trong nguồn bạn tin, rồi đưa vào prompt. Tên đầy đủ retrieval-augmented generation đến từ bài báo [Lewis và cộng sự (2020)](https://arxiv.org/abs/2005.11401), ghép mô hình ngôn ngữ với một chỉ mục Wikipedia tra cứu được.

**Hỏi: Vậy mô hình có "học" tài liệu của tôi không?**
Không. Mô hình không đổi gì cả. Nó đọc các đoạn được đưa vào cho đúng lượt hỏi đó, giống thi được mở sách.

**Hỏi: Gồm những khâu nào?**
Làm trước: gom tài liệu, làm sạch, chia đoạn, lập chỉ mục. Mỗi câu hỏi: tìm, lấy vài đoạn tốt nhất, ghép prompt, sinh câu trả lời.

```
câu hỏi -> tìm trong chỉ mục -> các đoạn tốt nhất
                                      |
  chỉ dẫn + các đoạn + câu hỏi -> mô hình -> trả lời + nguồn
```

**Hỏi: Câu chỉ dẫn cho khâu trả lời nên thế nào?**

```
Chỉ trả lời dựa trên các đoạn dưới đây.
Nếu các đoạn không có câu trả lời, hãy nói là không tìm thấy.
Sau mỗi ý, ghi số đoạn làm căn cứ, ví dụ [2].

[1] ...
[2] ...

Câu hỏi: ...
```

## Có đáng dựng không?

**Hỏi: Sao không dán hết cho nhanh?**
Nếu vừa thì nhiều khi nên dán. Bài [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) của Anthropic nói với kho kiến thức dưới 200.000 token (khoảng 500 trang), bạn có thể đưa nguyên vào prompt, kết hợp [prompt caching](@guide:caching).

**Hỏi: Truy xuất tiết kiệm được bao nhiêu?**
Đây là phép tính, không phải số đo. Giả định: mỗi đoạn 400 token, lấy 5 đoạn, chỉ dẫn và câu hỏi 600 token, 1.000 câu hỏi.

```python
DOAN, K, CO_DINH, SO_CAU = 400, 5, 600, 1000

print(f"số câu hỏi giả định: {SO_CAU:,}".replace(",", "."))
print("kho (token)   dán hết (triệu token)   lấy 5 đoạn (triệu token)")
for kho in (2_000, 20_000, 200_000):
    dan = (kho + CO_DINH) * SO_CAU / 1e6
    rag = (min(kho, DOAN * K) + CO_DINH) * SO_CAU / 1e6
    print(f"{kho:>11,}   {dan:>21.1f}   {rag:>24.1f}")
```

```text
số câu hỏi giả định: 1.000
kho (token)   dán hết (triệu token)   lấy 5 đoạn (triệu token)
      2,000                     2.6                        2.6
     20,000                    20.6                        2.6
    200,000                   200.6                        2.6
```

Kho 2.000 token thì truy xuất chẳng tiết kiệm gì. Kho 200.000 token thì chênh lớn, dù giá đọc từ cache sẽ thu hẹp khoảng cách về tiền, và [cửa sổ ngữ cảnh](@guide:context) vẫn phải chứa đủ cả kho. Lưu ý văn bản tiếng Việt thường tốn token hơn bạn nghĩ ([số đo](@guide:vietnamese-token-cost)).

**Hỏi: Dán, RAG hay fine-tuning?**

| Tình huống | Thử trước | Cái giá |
| --- | --- | --- |
| Tài liệu nhỏ, ít đổi | Dán hết, bật cache | Chi phí tăng theo từng câu hỏi |
| Kho lớn hoặc đổi thường xuyên | RAG | Tự lo chỉ mục và đánh giá |
| Cần giọng văn riêng, không cần thêm dữ kiện | Prompt tốt hơn, rồi mới fine-tuning | Không cho dữ kiện dễ cập nhật, trích nguồn được |

Xem thêm [cách chọn hướng đi](@guide:choose-approach).

## Thí nghiệm: tìm từ khóa trượt ở đâu?

**Hỏi: Tìm theo từ khóa chưa đủ sao?**
Thử luôn. Sáu câu chính sách tự bịa của một shop, chấm điểm bằng BM25 (công thức xếp hạng từ khóa kinh điển). Người Việt có lúc gõ không dấu, nên chúng tôi thử cả kiểu đó, trước và sau khi bỏ dấu ở cả hai phía.

```python
import math, re, unicodedata
from collections import Counter

tai_lieu = [
    "Quên mật khẩu thì bấm liên kết đặt lại trong email chúng tôi gửi.",
    "Tiền hoàn được chuyển về đúng thẻ đã thanh toán trong mười ngày làm việc.",
    "Lỗi E-4012 nghĩa là cổng thanh toán quá thời gian chờ, hãy thử lại.",
    "Đơn nghỉ phép năm cần quản lý duyệt trước hai tuần.",
    "Máy tính xách tay phải được mã hóa và khóa màn hình khi rời bàn.",
    "Lỗi E-4210 nghĩa là tệp tải lên vượt quá dung lượng cho phép.",
]

def bo_dau(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return "".join(c for c in s if not unicodedata.combining(c))

def tach(s, gap_dau):
    s = unicodedata.normalize("NFC", s).lower()
    return re.findall(r"[\w-]+", bo_dau(s) if gap_dau else s)

def bm25(cau, gap_dau, k1=1.5, b=0.75):
    toks = [tach(d, gap_dau) for d in tai_lieu]
    tb = sum(map(len, toks)) / len(toks)
    diem = []
    for t in toks:
        tf, s = Counter(t), 0.0
        for q in set(tach(cau, gap_dau)):
            n = sum(q in khac for khac in toks)
            if tf[q]:
                idf = math.log(1 + (len(toks) - n + 0.5) / (n + 0.5))
                s += idf * tf[q] * (k1 + 1) / (tf[q] + k1 * (1 - b + b * len(t) / tb))
        diem.append(s)
    return diem

bo_thu = {
    "mã lỗi":    [("E-4012 là gì", 2), ("E-4210", 5)],
    "có dấu":    [("quên mật khẩu", 0), ("nghỉ phép năm ai duyệt", 3)],
    "không dấu": [("quen mat khau", 0), ("nghi phep nam ai duyet", 3)],
    "lệch từ":   [("không đăng nhập được", 0), ("bao giờ nhận lại tiền", 1),
                  ("muốn xin đi du lịch", 3), ("bảo vệ laptop", 4)],
}
print(f"{'kiểu hỏi':<11}giữ dấu   bỏ dấu hai phía")
for kieu, cau_hoi in bo_thu.items():
    kq = []
    for gap in (False, True):
        trung = 0
        for q, dung in cau_hoi:
            d = bm25(q, gap)
            tot = max(range(len(d)), key=d.__getitem__)
            trung += d[tot] > 0 and tot == dung
        kq.append(f"{trung}/{len(cau_hoi)}")
    print(f"{kieu:<11}{kq[0]:<10}{kq[1]}")
```

```text
kiểu hỏi   giữ dấu   bỏ dấu hai phía
mã lỗi     2/2       2/2
có dấu     2/2       2/2
không dấu  0/2       2/2
lệch từ    1/4       1/4
```

Đây là minh họa, không phải benchmark: mười câu hỏi do chúng tôi viết trên sáu câu văn. Cái đáng rút ra là kiểu lỗi. Gõ không dấu làm tìm kiếm từ khóa mù hẳn nếu bạn không chuẩn hóa, và bỏ dấu ở cả chỉ mục lẫn câu hỏi là cách vá rẻ. Đổi lại, bỏ dấu có thể gộp những từ khác nghĩa ("nghỉ" và "nghĩ"), nên hãy thử trên dữ liệu thật. Còn khi khách hỏi bằng từ khác hẳn tài liệu thì từ khóa yếu.

**Hỏi: Vậy embedding giải quyết được?**
Embedding biến đoạn văn thành dãy số sao cho nghĩa gần nhau nằm gần nhau, nên đỡ được chuyện hỏi lệch từ. Ở đây chúng tôi không chạy mô hình embedding nào. Nó có điểm yếu ngược lại: bài của Anthropic nêu ví dụ mã lỗi mà tìm theo nghĩa có thể bỏ lỡ còn BM25 khớp đúng. Vì vậy nhiều hệ thống dùng cả hai (tìm kiếm lai).

## RAG trả lời sai thì soi đâu?

**Hỏi: Thứ tự kiểm tra?**

- Đoạn đúng chưa được lập chỉ mục, hoặc bản cũ vẫn còn đó.
- Chia đoạn làm đứt bảng, mất tiêu đề.
- Tìm kiếm xếp đoạn đúng quá thấp.
- Nhét quá nhiều đoạn lan man, hoặc quá ít nên thiếu ý.
- Mô hình phớt lờ hoặc suy diễn quá đoạn văn. Xem [AI bịa thông tin](@guide:hallucination).

**Hỏi: Có trích nguồn là tin được?**
Chỉ khi bạn mở đoạn đó ra và thấy nó thật sự ủng hộ ý được nêu.

**Hỏi: Dữ liệu có an toàn không?**
Lọc theo quyền của người hỏi *trước* khi truy xuất, và đọc chính sách dữ liệu của mọi dịch vụ chạm vào văn bản. Xem [checklist quyền riêng tư](@guide:ai-privacy-checklist).

## Đi sâu hơn

**Hỏi: Người khác đo được gì?**
Cũng trong bài của Anthropic: thêm vài câu ngữ cảnh vào từng đoạn làm tỷ lệ truy xuất top-20 thất bại giảm từ 5,7% xuống 3,7% với embedding, còn 2,9% khi kết hợp BM25, và 1,9% khi xếp hạng lại. Đó là dữ liệu của họ, kết quả của bạn sẽ khác.

**Hỏi: Thứ tự các đoạn có quan trọng không?**
Có thể. [Liu và cộng sự](https://arxiv.org/abs/2307.03172) thấy mô hình thường làm tốt nhất khi thông tin cần dùng nằm đầu hoặc cuối đầu vào dài. Giữ số đoạn ít.

**Hỏi: Tài liệu bị cài lệnh thì sao?**
Văn bản truy xuất được có thể chứa chỉ dẫn nhắm vào mô hình. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) khuyên cấp quyền tối thiểu, tách rõ nội dung không đáng tin và cần người duyệt hành động đặc quyền. Càng quan trọng khi [AI agent](@guide:agents) là bên đi truy xuất.

**Hỏi: Tự kiểm tra hệ thống của mình thế nào?**
Viết 20 câu hỏi thật, ghi đoạn nào trả lời câu nào, đếm xem đoạn đó lọt top bao nhiêu lần. Sửa tìm kiếm trước, rồi mới chỉnh prompt. Muốn gõ lệnh làm theo, xem [RAG thực hành từng bước](@guide:rag-hands-on-tutorial).

**Hỏi: Khi nào bài này không áp dụng?**
Yêu cầu kiểu "tóm tắt mọi hợp đồng" cần toàn bộ tài liệu chứ không phải top 5. Còn sản phẩm "chat với tệp" làm sẵn thường không cho bạn chỉnh chia đoạn hay tìm kiếm, chỉ kiểm được câu trả lời và trích dẫn.

Dùng checklist khởi đầu miễn phí (@res:rag) khi lên kế hoạch dự án đầu tiên.

**Nguồn (đã kiểm tra 2026-12-04)**

- [Lewis và cộng sự: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)
- [Liu và cộng sự: Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Câu hỏi thường gặp

### RAG là viết tắt của gì?

Retrieval-augmented generation: câu trả lời được tăng cường bằng văn bản truy xuất ngay lúc hỏi.

### RAG có hết hẳn chuyện AI bịa không?

Không. Mô hình vẫn có thể đọc sai hoặc nói quá. Chỉ dẫn chặt, trích dẫn và kiểm thử giúp giảm bớt.

### Có bắt buộc dùng cơ sở dữ liệu vector?

Bản thử nghiệm nhỏ thì chưa cần; một tệp hay chỉ mục trong bộ nhớ có thể đủ.

### Mỗi đoạn nên dài bao nhiêu?

Không có số chung. Tôn trọng tiêu đề, bảng biểu, rồi thử vài cỡ với bộ câu hỏi của bạn.
