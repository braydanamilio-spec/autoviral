---
id: embeddings
title: Embedding là gì? Thử tìm kiếm theo độ giống bằng Python
seo_title: Embedding là gì? Ví dụ tìm kiếm chạy được
description: Embedding biến văn bản thành dãy số để máy so được ý nghĩa. Xem độ tương đồng cosine bằng Python thuần, lúc nào nó sai và cách kiểm tra.
order: 215
category: basics
tags: embedding|tìm kiếm ngữ nghĩa|cosine
tagkeys: embeddings|semantic-search|how-ai-works
flow: Văn bản>Mô hình embedding>Vector>So vector>Kết quả xếp hạng
glance: Embedding=một dãy số|So bằng=độ tương đồng cosine|Quy tắc=cùng một mô hình
anchors: embedding là gì|vector embedding|độ tương đồng cosine|tìm kiếm theo ngữ nghĩa
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Người mới
value: Một thí nghiệm chạy được đặt vector theo nghĩa cạnh vector theo mặt chữ, cho thấy trùng chữ không phải là trùng ý, kèm cách kiểm tra mô hình thật.
format: experiment
opening: definition-contrast
date: 2027-02-02
publish_at: 2027-02-02T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

**Embedding** là một dãy số đại diện cho một đoạn văn bản (hoặc ảnh, hay thứ khác), do mô hình tạo ra sao cho những thứ liên quan về nghĩa có dãy số nằm gần nhau. Nó không phải bản tóm tắt, cũng không phải chính các từ. Bạn so hai dãy bằng vài phép tính, và điểm số cho biết mô hình coi chúng liên quan đến mức nào. Đó là động cơ của tìm kiếm theo ý nghĩa.

Khác biệt với tìm kiếm thường nằm ở đây. Tìm theo từ khoá hỏi: "hai đoạn có chung từ không?". Tìm bằng embedding hỏi: "mô hình có đặt hai đoạn gần nhau không?". "Tôi không vào được tài khoản" và "Đặt lại mật khẩu" gần như chẳng chung từ nào, nhưng người đọc thấy ngay mối liên hệ.

## Hình dung như một tấm bản đồ

Hãy tưởng tượng bạn ghim từng câu lên bản đồ. Các câu về mật khẩu tụ một góc, các câu về hoàn tiền tụ góc khác. Embedding là toạ độ của cái ghim. Bản đồ thường chỉ có hai toạ độ; embedding có nhiều hơn hẳn, thường hàng trăm hoặc hàng nghìn.

[Khoá Machine Learning Crash Course của Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) mô tả embedding là một vector trong không gian embedding, và khoảng cách giữa hai mục có thể đọc như độ giống tương đối. Tài liệu cũng lưu ý từng chiều riêng lẻ hiếm khi dễ hiểu như một cái nhãn kiểu "độ giống món tráng miệng". Vậy đừng chờ vị trí thứ 17 mang nghĩa "tiền".

Mô hình embedding là họ hàng của [mô hình ngôn ngữ lớn](@guide:llm-explained), nhưng đầu ra khác. Mô hình chat viết ra chữ. Mô hình embedding trả về số. Cả hai đều đọc văn bản thành [token](@guide:tokens) trước.

## Người ta dùng vào việc gì

[Hướng dẫn embeddings của OpenAI](https://developers.openai.com/api/docs/guides/embeddings) liệt kê nhiều công dụng, trong đó có:

| Công dụng | Câu hỏi nó trả lời |
| --- | --- |
| Tìm kiếm | Đoạn nào liên quan nhất đến câu hỏi? |
| Gom nhóm | Tin nhắn nào tụ thành nhóm? |
| Gợi ý | Còn gì giống món này? |
| Phát hiện bất thường | Mục nào khác hẳn phần còn lại? |
| Phân loại | Đoạn này gần nhãn nào nhất? |

Cả năm đều là một động tác: biến mọi thứ thành vector rồi so khoảng cách.

## Độ tương đồng cosine, hiểu một lần

Điểm hay dùng là **cosine**: hai mũi tên chỉ cùng hướng đến mức nào. Nhân các vị trí tương ứng, cộng lại, rồi chia cho độ dài hai mũi tên. Cùng hướng được 1. Vuông góc được 0. Độ dài bị bỏ qua, nên `[1, 2]` và `[10, 20]` được 1 điểm.

Ví dụ hai chiều: `a = [3, 4]` và `b = [4, 3]`. Hai tích là 12 và 12, tổng 24. Mỗi mũi tên dài 5. Vậy điểm là 24 chia 25, tức 0,96.

OpenAI khuyên dùng cosine cho embedding của họ và cho biết vector đã được chuẩn hoá về độ dài 1, nên chỉ cần tích vô hướng là ra cùng giá trị. [Tài liệu của Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) nói điều tương tự về embedding của Voyage AI, và nêu rõ Anthropic không có mô hình embedding riêng.

## Thí nghiệm: theo nghĩa và theo mặt chữ

Đây là một bộ tìm kiếm tí hon, chạy chỉ với Python. Nó có hai phần:

- **Vector theo nghĩa** do tôi tự đặt, ba vị trí có nhãn. Không mô hình nào tạo ra chúng. Chúng cho thấy điều một mô hình embedding tốt cố làm.
- **Vector theo mặt chữ** tính từ văn bản: đếm các mẩu ba ký tự. Đây là phép tính thật, và nó không biết gì về nghĩa.

Lưu thành `embedding_demo.py` rồi chạy `python3 embedding_demo.py`.

```python
from math import sqrt

# Vector tự đặt để dạy học, KHÔNG phải kết quả của mô hình nào. Embedding thật
# do mô hình tạo ra, dài hơn nhiều và từng vị trí không có nhãn.
# Các vị trí ở đây: [đăng nhập, thanh toán, giao hàng]
DOCS = {
    "Đặt lại mật khẩu ở trang đăng nhập.": [0.9, 0.1, 0.0],
    "Tiền hoàn về đúng thẻ bạn đã trả.": [0.1, 0.9, 0.2],
    "Theo dõi bưu kiện bằng mã đơn hàng.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "Tôi không vào được tài khoản": [0.8, 0.0, 0.1],
    "Gói đồ của tôi đâu rồi?": [0.1, 0.1, 0.8],
    "Cho tôi lấy lại tiền": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Vector chỉ theo mặt chữ: đếm các mẩu 3 ký tự."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("vector theo nghĩa (tự đặt):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("vector theo mặt chữ (tính ra):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["Tôi không vào được tài khoản"], DOCS)[0][1].startswith("Đặt")
assert search(QUERIES["Gói đồ của tôi đâu rồi?"], DOCS)[0][1].startswith("Theo")
assert search(QUERIES["Cho tôi lấy lại tiền"], DOCS)[0][1].startswith("Tiền")
```

Kết quả in ra:

```text
vector theo nghĩa (tự đặt):
  'Tôi không vào được tài khoản' -> 'Đặt lại mật khẩu ở trang đăng nhập.' (0.99)
  'Gói đồ của tôi đâu rồi?' -> 'Theo dõi bưu kiện bằng mã đơn hàng.' (0.99)
  'Cho tôi lấy lại tiền' -> 'Tiền hoàn về đúng thẻ bạn đã trả.' (0.99)
vector theo mặt chữ (tính ra):
  'Tôi không vào được tài khoản' -> 'Đặt lại mật khẩu ở trang đăng nhập.' (0.11)
  'Gói đồ của tôi đâu rồi?' -> 'Đặt lại mật khẩu ở trang đăng nhập.' (0.00)
  'Cho tôi lấy lại tiền' -> 'Tiền hoàn về đúng thẻ bạn đã trả.' (0.14)
```

## Kết quả nói gì

Khối đầu đúng cả ba vì tôi đã viết đáp án vào các con số. Đó không phải bằng chứng về mô hình nào. Nó chỉ cho thấy cơ chế: khi các đoạn liên quan có vector gần nhau, tìm kiếm chỉ là xếp theo điểm.

Khối sau mới là bài học. Chỉ dựa vào mặt chữ, câu "Tôi không vào được tài khoản" và câu đòi tiền tình cờ trúng, nhưng với điểm rất thấp. Câu hỏi gói đồ thì được 0,00: chẳng có mẩu chữ nào chung, nên kết quả đứng đầu chỉ là do thứ tự sắp xếp. Lấp khoảng trống đó là việc của mô hình embedding đã được huấn luyện: nó học từ lượng lớn văn bản xem cách nói nào đi với nhau, để bạn khỏi phải tự gán nhãn.

Cũng để ý rằng lần tìm nào cũng trả về một thứ gì đó. Điểm 0,00 vẫn có "kết quả tốt nhất". Hệ thống không bao giờ nói "không tìm thấy" sẽ tự tin đưa ra điều vô nghĩa. Hãy đặt ngưỡng điểm tối thiểu, chọn từ chính bộ câu hỏi thử của bạn, vì thang điểm mỗi mô hình mỗi khác.

## Thay bằng mô hình thật

Thay các vector tự đặt bằng lời gọi mô hình. Phần còn lại (`cosine` và `search`) giữ nguyên. Có hai hướng chính:

- **API trên mạng.** Gửi văn bản, nhận vector. Hãy đọc điều khoản dữ liệu và mức phí hiện hành trước khi gửi gì riêng tư.
- **Thư viện chạy trên máy** như Sentence Transformers. [Trang tìm kiếm ngữ nghĩa](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) giải thích cách đưa kho tài liệu và câu hỏi vào cùng một không gian. File mô hình cần tải một lần, chất lượng mỗi mô hình khác nhau.

Với tiếng Việt, hãy tìm mô hình đa ngôn ngữ. [Trang mô hình có sẵn](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) có nêu vài mô hình bao gồm tiếng Việt trong nhiều thứ tiếng, và khuyên thử trên đúng việc của bạn thay vì tin bảng xếp hạng.

Có một quy tắc không đổi: embed tài liệu và câu hỏi bằng **cùng một mô hình**. Vector của hai mô hình nằm trên hai bản đồ khác nhau. Đổi mô hình thì embed lại toàn bộ.

Một số mô hình cần biết đoạn đó là câu hỏi hay tài liệu. [Trang Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) gọi kiểu câu hỏi ngắn tìm đoạn dài là tìm kiếm "bất đối xứng" và có hàm riêng cho hai loại. Tham số `input_type` của Voyage cũng nhằm mục đích tương tự.

## Thử trước khi tin

Viết 20 câu hỏi thật và ghi đoạn nào phải đứng đầu cho mỗi câu. Chạy tìm kiếm, đếm số lần đoạn đúng đứng đầu và số lần nằm trong ba kết quả đầu. Thêm vài câu lẽ ra không khớp gì. Rồi so hai mô hình trên cùng danh sách. Thói quen này giống hệt việc [kiểm thử câu trả lời AI](@guide:llm-eval).

Với tiếng Việt, nên cho cả câu không dấu, viết tắt và tiếng địa phương vào bộ thử, nếu người dùng của bạn gõ như vậy.

Hãy đọc các ca trượt. Nguyên nhân thường gặp là đoạn quá ngắn, đoạn dài trộn nhiều chủ đề, từ nội bộ và mã chính xác. Với mã kiểu `ERR-4012`, hãy thêm tìm kiếm từ khoá song song.

## Liên hệ với RAG

RAG dùng tìm kiếm embedding để tìm đoạn văn rồi đưa cho mô hình chat. Bài này dừng ở bước tìm. Muốn hiểu cả quy trình, đọc [RAG cho người mới](@guide:rag) rồi làm theo [hướng dẫn RAG từng bước](@guide:rag-hands-on-tutorial). Nếu chưa chắc mình cần truy xuất, xem [prompt, RAG hay fine-tuning](@guide:choose-approach). [Checklist khởi đầu RAG](@res:rag) giúp lên kế hoạch cho dự án đầu tiên.

Nhiều dự án hữu ích không cần mô hình chat: gom nhóm phiếu hỗ trợ, phát hiện câu hỏi gần trùng, gợi ý bài liên quan. Đầu ra của chúng là danh sách bạn xem lại được.

## Đi sâu hơn

**Chuẩn hoá một lần.** Chia mỗi vector cho độ dài của nó khi lưu. Về sau cosine chỉ còn là tích vô hướng, rẻ hơn.

**Số chiều tốn bộ nhớ.** Tính thử: 100.000 vector nhân 1.024 số nhân 4 byte là khoảng 410 megabyte, chưa tính chỉ mục. Vector ngắn đỡ tốn chỗ; hãy đo xem mất bao nhiêu độ chính xác. Nếu tự cắt ngắn vector của OpenAI, hướng dẫn của họ yêu cầu chuẩn hoá lại.

**Tìm kiếm ở quy mô lớn.** So câu hỏi với từng vector thì đơn giản và chính xác. Trang Sentence Transformers gợi ý cách này cho kho đến khoảng một triệu mục; lớn hơn thì xem các chỉ mục láng giềng gần đúng, đổi một chút chính xác lấy tốc độ.

**Giống không có nghĩa là đúng.** "Cửa hàng mở Chủ nhật" và "Cửa hàng nghỉ Chủ nhật" cùng nói một chuyện và có thể được điểm gần nhau. Độ giống không phải là đồng ý, càng không phải kiểm chứng.

**Vector cũng là dữ liệu.** Hãy bảo vệ và phân quyền như với văn bản gốc.

## Giới hạn của bài này

Các vector tự đặt chỉ minh hoạ hình học. Tôi không chạy mô hình embedding thật nào ở đây, nên bài không khẳng định mô hình nào sẽ chấm câu của bạn ra sao. Hãy chạy bộ câu thử của riêng bạn trước khi dựa vào nó.

## Những điểm chính

- Embedding là dãy số được đặt sao cho thứ liên quan nằm gần nhau.
- Cosine so hướng, không so độ dài.
- Dùng một mô hình cho cả tài liệu và câu hỏi.
- Lần tìm nào cũng có kết quả đầu, nên phải đặt và thử ngưỡng.
- Giống nhau không có nghĩa là chính xác.

## Câu hỏi thường gặp

### Embedding có phải là token không?

Không. Token là mẩu văn bản mô hình đọc vào. Embedding là vector mô tả một mục, có thể là cả câu hoặc cả tài liệu.

### Có cần cơ sở dữ liệu vector không?

Kho nhỏ thì chưa. Một danh sách trong bộ nhớ và hàm `search` ở trên đủ để học và thử.

### Có khôi phục được chữ từ embedding không?

Embedding không được thiết kế để giải mã ngược, nhưng đừng coi nó là dữ liệu ẩn danh. Hãy bảo vệ như văn bản gốc.

### Vì sao kết quả đứng đầu lại sai?

Thường do đoạn văn chứa nhiều chủ đề, mô hình yếu với tiếng bạn dùng, hoặc câu hỏi chứa mã chính xác. Xem các ca trượt và thêm tìm từ khoá ở chỗ cần khớp đúng từng chữ.

Tiếp theo: [RAG dùng phép tìm kiếm này ra sao](@guide:rag).
