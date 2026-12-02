---
id: rag
title: Tự xây RAG nhỏ trên tài liệu của bạn và đo thử
description: Xây RAG nhỏ bằng khoảng 25 dòng Python, chạy bộ 17 câu hỏi kiểm thử và xem truy xuất hỏng ở đâu: câu dùng đúng từ trúng 11/12, câu diễn đạt lại trúng 0/5.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: rag | truy xuất | bộ kiểm thử | chunk | embedding | đánh giá
value: Một bộ truy xuất chạy được trong 25 dòng, bộ 17 câu hỏi kiểm thử với kết quả thật của chúng tôi, và cách phân biệt lỗi truy xuất với lỗi sinh câu trả lời.
image: /img/resources/checklist-rag-khoi-dau.svg
image_alt: Luồng từ tài liệu qua chunk, chỉ mục đến kết quả hàng đầu, kèm điểm kiểm thử 11/12 cho câu dùng đúng từ và 0/5 cho câu diễn đạt lại.
---

Chúng tôi dựng một RAG nhỏ trên ba tài liệu ngắn rồi hỏi 17 câu. Với 12 câu dùng đúng từ trong tài liệu, đoạn đúng đứng đầu 11 lần. Với 5 câu cùng ý nhưng khác từ, đoạn đúng đứng đầu **0 lần**. Khoảng cách đó là bài học thật của RAG: dựng pipeline thì dễ, còn bộ kiểm thử mới cho bạn biết nó có chạy tốt không.

![Pipeline RAG nhỏ và kết quả kiểm thử|Tài liệu, chunk, chỉ mục, kết quả hàng đầu và điểm của 17 câu hỏi](/img/resources/checklist-rag-khoi-dau.svg)

Đây là một mini-project. Bạn sẽ xây bộ truy xuất, viết bộ câu hỏi kiểm thử, đọc kết quả rồi quyết định sửa gì. Nếu muốn nắm khái niệm trước, hãy đọc [RAG cho người mới](@guide:rag). Nếu muốn một bài hướng dẫn đầy đủ với cuốn sổ tay mẫu, xem [hướng dẫn RAG từng bước](@guide:rag-hands-on-tutorial).

## Vì sao nên bắt đầu bằng bản nhỏ

RAG nghĩa là: trước khi mô hình trả lời, code của bạn tìm đoạn văn liên quan nhất và đưa vào prompt. Phần lớn lỗi xảy ra ở bước tìm này, không phải ở mô hình. Bản nhỏ cho bạn nhìn thấy bước tìm hỏng, trên dữ liệu đủ nhỏ để tự đọc hết.

**Bộ tài liệu của chúng tôi.** Ba checklist gốc của họ tài nguyên này (RAG, cửa sổ ngữ cảnh, prompt caching), đúng như trước khi viết lại. Sau khi tách theo tiêu đề `##` và bỏ các phần dưới 8 từ, còn **16 chunk** và khoảng 450 từ có nghĩa. Bộ này nhỏ, nhưng là văn bản thật, các chủ đề chồng lấn nhau (cả ba đều nhắc "prompt", "câu hỏi", "câu trả lời"), và chính điều đó làm việc truy xuất trở nên khó.

## Bước 1: Quyết định có cần RAG không

- **Tài liệu quá lớn để dán vào mọi prompt.** Vì sao: dán thẳng đơn giản hơn và thường tốt hơn. Kiểm tra: đếm token (khoảng 100 token cho 75 từ tiếng Anh, theo [bài hỗ trợ của OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Nếu toàn bộ vừa cửa sổ của mô hình và còn chỗ cho câu trả lời, hãy dán và dừng ở đó. Xem [prompt, RAG hay fine-tuning](@guide:choose-approach).
- **Một trường hợp nhỏ nhưng có thật.** Vì sao: "chat với mọi tài liệu của công ty" thì không kiểm thử được. Kiểm tra: bạn viết được 20 câu hỏi cho nó.
- **Ai được xem tài liệu nào.** Vì sao: truy xuất không biết quyền truy cập nếu bạn không thêm vào. Kiểm tra: lấy hai người dùng khác quyền và chắc chắn chunk của tệp hạn chế không bao giờ lọt vào prompt của người kia.

## Bước 2: Chuẩn bị và chia nhỏ

Làm sạch trước: bỏ menu, nội dung trùng và phiên bản cũ. Sau đó chia theo tiêu đề và đoạn văn, chồng lấn một chút nếu phần dài. Mỗi chunk giữ tên tệp và tiêu đề để câu trả lời có thể trích dẫn. Đoạn script dưới đây làm việc đó trong vài dòng.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # bỏ phần front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Chúng tôi chạy đoạn này ngày 2026-12-02 bằng Python 3. Nó chấm điểm chunk theo số từ chung, có trọng số theo độ hiếm (kiểu TF-IDF). Nó **không dùng embedding**, tức là bộ truy xuất theo từ khóa. Đây là cố ý: đó là mốc mà một mô hình embedding phải vượt qua. Script xử lý văn bản tiếng Anh; với tiếng Việt, bạn cần bộ tách từ phù hợp hoặc chuyển thẳng sang embedding.

## Bước 3: Embed và lưu (bản thật)

Trong RAG thật, bạn thay `score` bằng cách này: embed từng chunk một lần bằng một mô hình embedding, lưu vector vào chỉ mục, embed mỗi câu hỏi bằng **đúng mô hình đó** rồi lấy các chunk gần nhất. Trộn hai mô hình thì khoảng cách vô nghĩa. Kiểm tra: lưu tên mô hình cạnh chỉ mục và từ chối truy vấn bằng mô hình khác.

## Bước 4: Trả lời từ các đoạn tìm được

Gửi 3 đến 5 chunk hàng đầu cho mô hình cùng chỉ dẫn chặt. Dùng tìm kiếm lai (từ khóa cộng vector) nếu các thuật ngữ chính xác như mã sản phẩm quan trọng. Prompt:

```text
Hãy trả lời câu hỏi chỉ dựa trên các đoạn bên dưới.
Nếu các đoạn không chứa câu trả lời, hãy nói rằng bạn không tìm thấy.
Sau mỗi nhận định, ghi số thứ tự đoạn dạng [2].
```

Kiểm tra: hỏi một câu mà đáp án không có trong tài liệu. Câu trả lời đúng là "tôi không tìm thấy". Nếu mô hình vẫn trả lời, hãy siết prompt trước khi động vào thứ khác.

## Bước 5: Bộ kiểm thử và kết quả của chúng tôi

Viết 20 câu hỏi có đáp án và nguồn đã biết. Chúng tôi viết 17 câu: 12 câu dùng đúng từ trong tài liệu và 5 câu diễn đạt lại. Với mỗi câu, chúng tôi ghi thứ hạng của chunk đúng.

| Nhóm câu hỏi | Số câu | Chunk đúng xếp thứ 1 | Chunk đúng trong top 3 |
| --- | --- | --- | --- |
| Dùng đúng từ trong tài liệu | 12 | 11 | 12 |
| Diễn đạt lại (cùng ý, khác từ) | 5 | 0 | 1 |

Bốn câu diễn đạt lại và vị trí chúng rơi vào:

| Câu hỏi (dịch) | Chunk đúng | Hạng thực tế (trên 16) |
| --- | --- | --- |
| Những gì bị tính vào ngân sách token của tôi? | Những gì lấp đầy cửa sổ | 6 |
| Hóa đơn không giảm sau khi đổi, giờ làm gì? | Kiểm tra (caching) | 12 |
| Làm sao để bot không bịa? | Prompt cho bước sinh câu trả lời | 16 |
| Đưa cái này cho khách hàng có an toàn không? | Ra mắt | 15 |

Hạng 16 trên 16: chunk đúng đứng cuối. Đây là **lỗi truy xuất**: đoạn đúng chưa bao giờ tới được mô hình, nên sửa prompt không cứu được. Hãy đánh dấu mỗi lần trượt là lỗi truy xuất (sai chunk) hay lỗi sinh (đúng chunk, trả lời tệ). Cách sửa phụ thuộc vào điều đó. Các câu hỏi gốc của chúng tôi bằng tiếng Anh, vì tài liệu bằng tiếng Anh.

**Lưu ý.** Chúng tôi viết 12 câu dùng đúng từ sau khi đã đọc các chunk, nên điểm đó hơi lạc quan. Người dùng thật nói giống các câu diễn đạt lại hơn.

## Bước 6: Mỗi lần chỉ đổi một thứ

Các thí nghiệm tiếp theo, theo thứ tự này, mỗi lần chạy lại đúng 17 câu:

1. Đổi điểm từ khóa sang embedding. Các câu diễn đạt lại nên khá hơn.
2. Thêm tìm kiếm lai để thuật ngữ chính xác vẫn khớp.
3. Thử kích thước chunk. Quá nhỏ mất ngữ cảnh; quá lớn làm loãng độ khớp.
4. Thêm bước xếp hạng lại trên top 10 để chọn ra 3 đoạn tốt nhất.
5. Cuối cùng mới sửa prompt.

Nếu một thay đổi giúp nhóm này nhưng hại nhóm kia, hãy giữ cài đặt cũ. Đổi hai thứ cùng lúc thì bạn không biết cái nào có tác dụng.

## Trước khi ra mắt

Hiển thị nguồn cho người dùng, cho họ cách báo câu trả lời sai, gỡ hoặc gắn nhãn phiên bản tài liệu cũ, và kiểm tra chính sách quyền riêng tư của mọi nhà cung cấp liên quan. Danh sách in bên dưới có đủ các mục.

## Lỗi thường gặp

- Kiểm thử bằng câu hỏi chép từ tài liệu rồi tin vào điểm số.
- Đổi cách chia chunk và prompt trong cùng một lần chạy.
- Để phiên bản tài liệu cũ nằm trong chỉ mục.
- Giấu nguồn: không có trích dẫn thì không ai kiểm tra được câu trả lời.
- Bỏ qua bài thử "không tìm thấy", khiến bot tự bịa.

## Đào sâu cho người có kinh nghiệm

**Chỉ số.** Con số ở trên là tỷ lệ trúng ở top k (chunk đúng có nằm trong k đầu không). Khi một câu hỏi có nhiều chunk liên quan, hãy thêm recall ở k và một điểm có xét thứ hạng. Tách riêng chúng khỏi chất lượng câu trả lời, vốn cần người hoặc rubric chấm.

**Contextual retrieval.** [Bài về contextual retrieval của Anthropic](https://www.anthropic.com/news/contextual-retrieval) mô tả việc thêm một đoạn ngữ cảnh ngắn riêng cho từng chunk trước khi embed để giảm lỗi mất ngữ cảnh. Hãy thử trên bộ kiểm thử của bạn; đừng mặc định mức cải thiện sẽ chuyển sang dữ liệu của bạn.

**Bảo mật.** Văn bản truy xuất được là đầu vào không đáng tin. Một tài liệu có thể chứa chỉ dẫn nhắm vào mô hình, và chunk của tệp hạn chế phải được lọc trước khi vào prompt.

**Khi lời khuyên của chúng tôi không áp dụng.** Nếu dữ liệu của bạn vừa cửa sổ ngữ cảnh, nếu bạn cần câu trả lời chính xác từ cơ sở dữ liệu (hãy dùng SQL), hoặc nếu bạn cần một kỹ năng mới chứ không phải dữ kiện mới, RAG nhiều khả năng không phải công cụ phù hợp.

## Câu hỏi thường gặp

### Cần bao nhiêu câu hỏi kiểm thử?

Bắt đầu với 20 câu: đủ để thấy quy luật, đủ ít để tự chấm tay. Sau này thêm mọi lỗi thật của người dùng vào bộ này.

### Bộ truy xuất theo từ khóa có phải RAG "thật" không?

Bước truy xuất có thể theo từ khóa, vector hoặc kết hợp. Bản từ khóa của chúng tôi là mốc để vượt qua, không phải lời khuyên dùng.

### Vì sao truy xuất hỏng dù đáp án có trong tài liệu?

Câu hỏi và đoạn văn cùng nghĩa nhưng khác từ. Embedding, tìm kiếm lai và tiêu đề chunk tốt hơn thường giúp ích. Hãy đo thay vì đoán.

### Có cần cơ sở dữ liệu vector không?

Với vài trăm chunk, một tệp và chỉ mục trong bộ nhớ là đủ. Chuyển sang kho vector khi quy mô hoặc tốc độ buộc bạn phải làm vậy.

### RAG có chặn hoàn toàn việc bịa không?

Không. Nó giảm bịa nhờ đưa nguồn cho mô hình, nhưng mô hình vẫn có thể đọc sai đoạn văn. Trích dẫn giúp người đọc kiểm tra. Xem [ảo giác AI là gì](@guide:hallucination).

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Lewis và cộng sự, Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [Tài liệu OpenAI API: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Số liệu kiểm thử là kết quả chạy script trên của chúng tôi ngày 2026-12-02. Chúng chỉ đúng cho bộ tài liệu nhỏ đó.

## Xem thêm

- [RAG cho người mới: giải đáp các câu hỏi hoài nghi](@guide:rag)
- [Hướng dẫn RAG từng bước](@guide:rag-hands-on-tutorial)
- [Prompt, RAG hay fine-tuning](@guide:choose-approach)
- [Cửa sổ ngữ cảnh là gì](@guide:context)
- [Xử lý sự cố cửa sổ ngữ cảnh](@res:context)

## Checklist để in {#print}

### Quyết định

- [ ] Tài liệu quá lớn để dán vào mọi prompt.
- [ ] Tôi đã chọn một trường hợp nhỏ nhưng có thật (ví dụ một bộ FAQ hoặc một cuốn hướng dẫn).
- [ ] Tôi biết ai được xem tài liệu nào (quy tắc truy cập).

### Chuẩn bị kiến thức

- [ ] Đã thu thập và làm sạch tài liệu (bỏ menu, nội dung trùng).
- [ ] Đã chia thành chunk theo tiêu đề và đoạn văn, có chồng lấn một chút.
- [ ] Mỗi chunk giữ tiêu đề và nguồn để có thể trích dẫn.
- [ ] Embedding được tạo bằng một mô hình embedding, dùng cho cả chunk lẫn câu hỏi.
- [ ] Chunk và embedding được lưu trong chỉ mục (kho vector hoặc cơ sở dữ liệu có tìm kiếm vector).

### Trả lời

- [ ] Câu hỏi được embed bằng cùng mô hình.
- [ ] Lấy 3 đến 5 chunk hàng đầu (thử tìm kiếm lai cho các thuật ngữ chính xác).
- [ ] Prompt nêu rõ: chỉ trả lời dựa trên các đoạn, trích dẫn [n], nói rõ nếu không tìm thấy.

### Kiểm thử

- [ ] 20 câu hỏi kiểm thử có đáp án và trang nguồn đã biết.
- [ ] Mỗi kết quả được đánh dấu đúng, đúng một phần hoặc sai.
- [ ] Với mỗi lỗi, tôi ghi lại: lỗi truy xuất hay lỗi sinh câu trả lời.
- [ ] Tôi chỉ thay đổi một thứ mỗi lần: kích thước chunk, tìm kiếm lai, xếp hạng lại, prompt.

### Ra mắt

- [ ] Người dùng nhìn thấy nguồn.
- [ ] Có cách để báo câu trả lời sai.
- [ ] Phiên bản tài liệu cũ đã được gỡ hoặc gắn nhãn.
- [ ] Đã kiểm tra chính sách quyền riêng tư của mọi nhà cung cấp liên quan.
