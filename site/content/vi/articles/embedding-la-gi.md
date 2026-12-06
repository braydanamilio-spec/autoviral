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
value: Một thí nghiệm chạy được, đặt vector theo nghĩa cạnh vector theo mặt chữ để cho thấy giống chữ không có nghĩa là giống ý, kèm cách kiểm tra một mô hình thật.
format: experiment
opening: definition-contrast
date: 2027-02-02
publish_at: 2027-02-02T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

**Embedding** là một dãy số đại diện cho một đoạn văn bản (hoặc ảnh, hay thứ khác), do mô hình tạo ra sao cho những thứ có nghĩa liên quan với nhau sẽ có dãy số nằm gần nhau. Nó không phải bản tóm tắt, cũng không phải chính các từ. Bạn so hai dãy số bằng vài phép tính, và điểm số cho biết mô hình coi chúng liên quan đến mức nào. Đó chính là cốt lõi của tìm kiếm theo ý nghĩa.

Điểm khác với tìm kiếm thông thường nằm ở đây. Tìm theo từ khóa hỏi: "hai đoạn có chung từ nào không?". Tìm bằng embedding hỏi: "mô hình có đặt hai đoạn gần nhau không?". "Tôi không vào được tài khoản" và "Đặt lại mật khẩu" gần như chẳng chung từ nào, nhưng người đọc thấy ngay mối liên hệ.

## Hình dung như một tấm bản đồ

Hãy tưởng tượng bạn ghim từng câu lên một tấm bản đồ. Các câu về mật khẩu tụ lại một góc, các câu về hoàn tiền tụ ở góc khác. Embedding chính là tọa độ của cái ghim. Bản đồ thật chỉ có hai tọa độ; embedding có nhiều hơn hẳn, thường là hàng trăm hoặc hàng nghìn.

[Khóa Machine Learning Crash Course của Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) mô tả embedding là một vector trong không gian embedding, và khoảng cách giữa hai mục có thể đọc như độ giống tương đối. Tài liệu cũng lưu ý rằng từng chiều riêng lẻ hiếm khi dễ hiểu như một cái nhãn kiểu "mức độ giống món tráng miệng". Vì vậy đừng mong vị trí thứ 17 mang nghĩa "tiền".

Mô hình embedding là họ hàng của [mô hình ngôn ngữ lớn](@guide:llm-explained), nhưng đầu ra khác. Mô hình chat viết ra chữ. Mô hình embedding trả về số. Cả hai đều đọc văn bản thành [token](@guide:tokens) trước.

## Người ta dùng vào việc gì

[Hướng dẫn embeddings của OpenAI](https://developers.openai.com/api/docs/guides/embeddings) liệt kê nhiều công dụng, chẳng hạn:

| Công dụng | Câu hỏi nó trả lời |
| --- | --- |
| Tìm kiếm | Đoạn nào liên quan nhất đến câu hỏi? |
| Gom nhóm | Những tin nhắn nào tụ thành nhóm? |
| Gợi ý | Còn thứ gì giống món này? |
| Phát hiện bất thường | Mục nào khác hẳn phần còn lại? |
| Phân loại | Đoạn này gần nhãn nào nhất? |

Cả năm việc đều chung một cách làm: biến mọi thứ thành vector rồi so khoảng cách.

## Độ tương đồng cosine, giải thích một lần cho rõ

Điểm hay dùng nhất là **độ tương đồng cosine**: hai mũi tên chỉ cùng hướng đến mức nào. Nhân các vị trí tương ứng với nhau, cộng lại, rồi chia cho tích độ dài của hai mũi tên. Cùng hướng thì được 1. Vuông góc thì được 0. Độ dài không được tính đến, nên `[1, 2]` và `[10, 20]` vẫn được 1 điểm.

Ví dụ với hai chiều: `a = [3, 4]` và `b = [4, 3]`. Hai tích là 12 và 12, tổng bằng 24. Mỗi mũi tên dài 5. Vậy điểm là 24 chia 25, tức 0,96.

OpenAI khuyên dùng độ tương đồng cosine cho embedding của họ và cho biết vector đã được chuẩn hóa về độ dài 1, nên chỉ cần tính tích vô hướng là ra cùng giá trị. [Tài liệu của Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) nói điều tương tự về embedding của Voyage AI, và nêu rõ Anthropic không có mô hình embedding riêng.

## Thí nghiệm: theo nghĩa và theo mặt chữ

Dưới đây là một bộ tìm kiếm tí hon, chạy chỉ cần Python. Nó có hai phần:

- **Vector theo nghĩa** do chúng tôi tự đặt, gồm ba vị trí có nhãn. Không mô hình nào tạo ra chúng. Chúng minh họa điều mà một mô hình embedding tốt hướng tới.
- **Vector theo mặt chữ** được tính từ chính văn bản: đếm các mẩu ba ký tự. Đây là phép tính thật, và nó không biết gì về nghĩa.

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

Khối đầu đúng cả ba vì chúng tôi đã cài sẵn đáp án vào các con số. Đó không phải bằng chứng về mô hình nào. Nó chỉ cho thấy cơ chế: khi các đoạn liên quan có vector gần nhau, tìm kiếm chỉ còn là xếp hạng theo điểm.

Khối sau mới là bài học thật. Chỉ dựa vào mặt chữ, câu "Tôi không vào được tài khoản" và câu đòi tiền tình cờ chọn đúng, nhưng với điểm rất thấp. Câu hỏi về gói đồ thì được 0,00: không có mẩu chữ nào chung, nên kết quả đứng đầu chỉ là do thứ tự sắp xếp. Lấp khoảng trống đó là việc của một mô hình embedding đã được huấn luyện: nó học từ một lượng lớn văn bản xem những cách nói nào đi với nhau, để bạn khỏi phải tự gán nhãn.

Cũng để ý rằng lần tìm nào cũng trả về một thứ gì đó. Điểm 0,00 vẫn có "kết quả tốt nhất". Một hệ thống không bao giờ nói "không tìm thấy" sẽ tự tin đưa ra những thứ vô nghĩa. Hãy đặt một ngưỡng điểm tối thiểu và chọn ngưỡng đó dựa trên chính bộ câu hỏi thử của bạn, vì thang điểm của mỗi mô hình mỗi khác.

## Thay bằng mô hình thật

Thay các vector tự đặt bằng lời gọi tới một mô hình. Phần còn lại (`cosine` và `search`) giữ nguyên. Bạn có hai hướng chính:

- **API trên mạng.** Bạn gửi văn bản và nhận lại vector. Hãy đọc điều khoản dữ liệu và mức phí hiện hành của nhà cung cấp trước khi gửi bất cứ thứ gì riêng tư.
- **Thư viện chạy trên máy** như Sentence Transformers. [Trang tìm kiếm ngữ nghĩa](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) giải thích cách đưa kho tài liệu và câu hỏi vào cùng một không gian. Tệp mô hình chỉ cần tải về một lần, và chất lượng mỗi mô hình một khác.

Với tiếng Việt, hãy tìm mô hình đa ngôn ngữ. [Trang mô hình huấn luyện sẵn](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) có liệt kê vài mô hình hỗ trợ tiếng Việt cùng nhiều thứ tiếng khác, và khuyên bạn thử trên đúng việc của mình thay vì tin vào bảng xếp hạng.

Có một quy tắc không bao giờ thay đổi: tạo embedding cho tài liệu và câu hỏi bằng **cùng một mô hình**. Vector của hai mô hình khác nhau nằm trên hai tấm bản đồ khác nhau. Đổi mô hình thì phải tạo lại embedding cho toàn bộ.

Một số mô hình cần biết đoạn văn bản là câu hỏi hay tài liệu. [Trang Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) gọi kiểu dùng câu hỏi ngắn để tìm đoạn văn dài là tìm kiếm "bất đối xứng", và có hàm riêng cho câu hỏi và cho tài liệu. Tham số `input_type` của Voyage cũng nhằm mục đích tương tự.

## Thử trước khi tin

Viết 20 câu hỏi thật và ghi lại đoạn nào phải đứng đầu với mỗi câu. Chạy tìm kiếm, đếm số lần đoạn đúng đứng đầu và số lần nó nằm trong ba kết quả đầu. Thêm vài câu lẽ ra không khớp với đoạn nào. Sau đó so hai mô hình trên cùng một danh sách. Thói quen này giống hệt việc [kiểm thử câu trả lời AI](@guide:llm-eval).

Với tiếng Việt, nên cho cả câu không dấu, chữ viết tắt và từ địa phương vào bộ thử, nếu người dùng của bạn hay gõ như vậy.

Hãy xem kỹ những lần tìm sai. Nguyên nhân thường gặp là đoạn quá ngắn, đoạn dài trộn nhiều chủ đề, từ ngữ nội bộ và các mã cần khớp chính xác. Với mã kiểu `ERR-4012`, hãy chạy thêm tìm kiếm từ khóa thông thường song song.

## Liên hệ với RAG

RAG dùng tìm kiếm bằng embedding để tìm các đoạn văn rồi đưa cho mô hình chat. Bài này chỉ dừng ở bước tìm. Muốn hiểu cả quy trình, hãy đọc [RAG cho người mới](@guide:rag) rồi làm theo [hướng dẫn RAG từng bước](@guide:rag-hands-on-tutorial). Nếu chưa chắc mình cần truy xuất, xem [prompt, RAG hay fine-tuning](@guide:choose-approach). [Checklist khởi đầu RAG](@res:rag) giúp lên kế hoạch cho dự án đầu tiên.

Nhiều dự án dùng embedding rất hữu ích mà không cần mô hình chat: gom nhóm phiếu hỗ trợ, phát hiện câu hỏi gần trùng nhau, gợi ý bài viết liên quan. Đầu ra của chúng là những danh sách bạn tự xem lại được.

## Đi sâu hơn

**Chuẩn hóa một lần.** Chia mỗi vector cho độ dài của nó ngay khi lưu. Về sau độ tương đồng cosine chỉ còn là tích vô hướng, tính nhanh hơn.

**Số chiều tốn bộ nhớ.** Tính thử: 100.000 vector nhân 1.024 số nhân 4 byte là khoảng 410 MB, chưa kể chỉ mục. Vector ngắn hơn thì đỡ tốn chỗ; hãy đo xem bạn mất bao nhiêu độ chính xác. Nếu tự cắt ngắn vector của OpenAI, hướng dẫn của họ yêu cầu chuẩn hóa lại.

**Tìm kiếm ở quy mô lớn.** So câu hỏi với từng vector một thì đơn giản và chính xác. Trang Sentence Transformers gợi ý cách này cho kho tới khoảng một triệu mục; lớn hơn thì hãy xem các chỉ mục tìm láng giềng gần đúng (approximate nearest neighbour), vốn hy sinh một chút độ chính xác để đổi lấy tốc độ.

**Giống không có nghĩa là đúng.** "Cửa hàng mở cửa Chủ nhật" và "Cửa hàng nghỉ Chủ nhật" cùng nói về một chuyện nên có thể được điểm rất gần nhau. Giống nhau không có nghĩa là đồng ý, càng không phải là đã kiểm chứng.

**Vector đã lưu cũng là dữ liệu.** Hãy bảo vệ và phân quyền truy cập như với văn bản gốc.

## Giới hạn của bài này

Các vector tự đặt chỉ để minh họa phần hình học. Chúng tôi không chạy mô hình embedding thật nào ở đây, nên bài này không khẳng định mô hình nào sẽ chấm điểm câu của bạn ra sao. Hãy chạy bộ câu thử của riêng bạn trước khi dựa vào một mô hình.

## Những điều cần nhớ

- Embedding là dãy số được sắp sao cho những thứ liên quan nằm gần nhau.
- Độ tương đồng cosine so hướng, không so độ dài.
- Dùng cùng một mô hình cho cả tài liệu và câu hỏi.
- Lần tìm nào cũng có kết quả đứng đầu, nên phải đặt ngưỡng và thử nó.
- Giống nhau không có nghĩa là chính xác.

## Câu hỏi thường gặp

### Embedding có phải là token không?

Không. Token là mẩu văn bản mà mô hình đọc vào. Embedding là vector mô tả một mục, có thể là cả một câu hoặc cả một tài liệu.

### Có cần cơ sở dữ liệu vector không?

Với kho nhỏ thì chưa cần. Một danh sách trong bộ nhớ và hàm `search` ở trên là đủ để học và thử.

### Có khôi phục được chữ từ embedding không?

Embedding không được thiết kế để giải mã ngược, nhưng đừng coi nó là dữ liệu đã ẩn danh. Hãy bảo vệ nó như văn bản gốc.

### Vì sao kết quả đứng đầu lại sai?

Thường là do đoạn văn chứa nhiều chủ đề, mô hình yếu với ngôn ngữ bạn dùng, hoặc câu hỏi chứa một mã cần khớp chính xác. Hãy xem những lần tìm sai và thêm tìm kiếm từ khóa ở chỗ cần khớp đúng từng chữ.

Tiếp theo: [RAG dùng phép tìm kiếm này ra sao](@guide:rag).
