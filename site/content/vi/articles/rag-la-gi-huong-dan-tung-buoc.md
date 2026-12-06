---
id: rag-hands-on-tutorial
title: Hướng dẫn làm RAG từng bước cho người mới bắt đầu
description: RAG là gì và làm thế nào? Hướng dẫn từng bước dạy trợ lý AI đọc tài liệu riêng của bạn: chia đoạn, embedding, tìm kiếm, trả lời có nguồn và kiểm thử.
date: 2026-12-21
publish_at: 2026-12-21T01:00
order: 111
category: agents-tools
tags: RAG|tài liệu riêng|chatbot nội bộ
tagkeys: rag|private-docs|internal-chatbot
flow: Gom tài liệu>Chia thành đoạn>Tạo embedding>Tìm đoạn liên quan>Trả lời có nguồn
glance: Ý tưởng=Tìm trước, trả lời sau|Khối chính=Chia đoạn, embedding, truy xuất|Kiểm thử=Bộ câu hỏi mẫu có đáp án
anchors: RAG là gì|hướng dẫn làm RAG|làm RAG từng bước|RAG từng bước
sources: Lewis và cộng sự: Retrieval-Augmented Generation (arXiv)|https://arxiv.org/abs/2005.11401;;OpenAI Docs: Embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude Docs: Reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
code_test: run
code_data: so_tay.md
related: rag, context, embeddings, mcp-server-tutorial, prompt-engineering-guide
value: Mini-RAG bằng Python đã chạy thử, không phụ thuộc thư viện ngoài (chia đoạn theo tiêu đề, truy xuất, dựng prompt, kiểm tra tỷ lệ trúng khi truy xuất) cho thấy toàn bộ quy trình từ đầu đến cuối, cùng thứ tự gỡ lỗi và quy tắc khi nào RAG là công cụ sai.
level: Trung cấp
verified: 2026-12-02
format: mini-project
opening: quote-from-docs
---

Trong bài báo đặt ra tên gọi RAG, [Lewis và cộng sự](https://arxiv.org/abs/2005.11401) ghép một bộ sinh văn bản đã huấn luyện sẵn với một "bộ nhớ" tài liệu có thể tra cứu, để mô hình tìm thông tin thay vì chỉ dựa vào những gì nó đã học thuộc (đây là cách chúng tôi diễn đạt lại phần tóm tắt của bài báo). Đó là toàn bộ ý tưởng của **RAG**, và bạn có thể dựng một bản thu nhỏ chạy được trong chưa đến một giờ. Bài này là một dự án nhỏ: năm cột mốc, mỗi cột mốc có kết quả để bạn tự kiểm tra.

Nếu bạn muốn nắm khái niệm trước, hãy đọc [RAG cho người mới](@guide:rag).

## Bạn sẽ làm gì và cần chuẩn bị gì

Bạn sẽ dựng một trợ lý nhỏ trả lời câu hỏi về sổ tay nhân sự và nói rõ đã dùng mục nào. Hệ thống có hai pha. Pha **lập chỉ mục**: cắt tài liệu thành đoạn, biến mỗi đoạn thành một "dấu vân tay" bằng số gọi là embedding, rồi lưu lại. Pha **trả lời**: biến câu hỏi thành embedding, tìm các đoạn gần nhất, dán chúng vào prompt và dặn mô hình chỉ được trả lời từ các đoạn đó.

Bạn cần Python 3 (chỉ thư viện chuẩn), một trình soạn thảo văn bản và, nếu muốn, một chatbot để dán prompt cuối cùng vào. Thời gian: 30 đến 60 phút. Bước embedding trong dự án này chỉ là bản đồ chơi dựa trên đếm từ để mọi thứ chạy offline; cột mốc 5 chỉ chỗ lắp mô hình embedding thật vào.

Mọi kết quả bên dưới do chúng tôi chạy bằng Python 3 vào ngày 2026-12-02 trên tệp mẫu nhỏ. Chúng là những gì đã quan sát được trên tệp mẫu, không phải lời hứa cho tài liệu của bạn.

## Các cột mốc

### Cột mốc 1: tạo một tệp nguồn nhỏ và sạch

Lưu đoạn sau thành `so_tay.md`. Đây là sổ tay giả định, viết riêng cho bài này:

```text
# Nghỉ phép năm
Nhân viên toàn thời gian được nghỉ phép năm 12 ngày có lương mỗi năm. Hãy gửi đơn trên cổng nhân sự ít nhất 7 ngày trước ngày nghỉ đầu tiên. Nghỉ liên tục quá 5 ngày cần trưởng bộ phận duyệt bằng văn bản.

# Làm việc từ xa
Nhân viên được làm việc tại nhà tối đa 2 ngày mỗi tuần. Giờ cốt lõi là 9:00 đến 15:00. Hãy thống nhất ngày làm tại nhà với quản lý vào đầu mỗi quý.

# Công tác phí
Nộp hồ sơ thanh toán trong vòng 30 ngày kể từ ngày chi, kèm hóa đơn. Khoản chi trên 5 triệu đồng cần quản lý duyệt trước khi mua. Tiền ăn khi đi công tác được hoàn tối đa 300 nghìn đồng mỗi ngày.

# Bảo mật
Dùng trình quản lý mật khẩu của công ty. Báo mất laptop cho bộ phận IT trong vòng 2 giờ. Không dán dữ liệu khách hàng vào công cụ AI công cộng.
```

Kết quả mong đợi: một tệp bốn mục. Với tài liệu thật của bạn, hãy giữ tiêu đề mục (chúng mang nghĩa), bỏ bản trùng và bản cũ, chuyển bản scan thành chữ thật bằng OCR, và ghi lại tên tệp, mục, ngày để dẫn nguồn. Kiểm tra tính bảo mật của tài liệu trước, xem [dùng AI an toàn](@guide:safety).

### Cột mốc 2: chia đoạn theo tiêu đề

Lưu thành `rag.py`. Mã này tách theo tiêu đề markdown, rồi cắt thành các cửa sổ từ gối lên nhau, và giữ tiêu đề làm nhãn:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: thay bằng mô hình embedding thật
    return [Counter(re.findall(r"\w+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(câu hỏi, mục đúng), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Thêm đoạn này vào cuối tệp rồi chạy `python3 rag.py`:

```python
chunks = chunk(open("so_tay.md", encoding="utf-8").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "đoạn:", [c["heading"] for c in chunks])
```

Kết quả mong đợi (chúng tôi đã thấy): `4 đoạn: ['Nghỉ phép năm', 'Làm việc từ xa', 'Công tác phí', 'Bảo mật']`. Mỗi mục ngắn hơn 120 từ nên thành đúng một đoạn. Với mục dài, bạn sẽ thấy nhiều đoạn dưới cùng một tiêu đề.

### Cột mốc 3: tìm kiếm và đọc kết quả đầu

Thêm vào cuối tệp:

```python
q = "Tôi được làm việc tại nhà mấy ngày một tuần?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"][:60]))
```

Kết quả mong đợi (chúng tôi đã thấy): dòng đầu bắt đầu bằng `[Làm việc từ xa]`, dòng hai là `[Nghỉ phép năm]`. Hạng hai thường chỉ là nhiễu, nên đừng coi nó là bằng chứng.

### Cột mốc 4: kiểm thử như người hoài nghi

Truy xuất là chỗ phần lớn hệ thống RAG hỏng, nên hãy đo nó trước khi đụng đến prompt. Thêm các câu hỏi có mục nguồn đã biết:

```python
tests = [
    ("Tôi được nghỉ phép năm bao nhiêu ngày?", "Nghỉ phép năm"),
    ("Phải xin nghỉ trước bao lâu?", "Nghỉ phép năm"),
    ("Tôi được làm việc tại nhà mấy ngày một tuần?", "Làm việc từ xa"),
    ("Tiền ăn khi đi công tác được hoàn tối đa bao nhiêu?", "Công tác phí"),
    ("Máy tính xách tay bị thất lạc thì làm gì?", "Bảo mật"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Kết quả mong đợi (chúng tôi đã thấy): `recall@1 0.8` và `recall@3 0.8`. Một câu trượt hẳn: sổ tay viết "laptop" còn câu hỏi viết "máy tính xách tay", hai cách nói không có từ nào chung, nên bản đếm từ không nối được chúng, kể cả khi lấy ba đoạn đầu. Đó chính là điều cần học ở bước này, không phải lỗi do bạn chép sai. Mô hình embedding thật nắm được nghĩa nên có thể kỳ vọng xử lý tốt hơn, nhưng hãy đo thay vì giả định. Với tài liệu của mình, hãy dùng 15 đến 30 câu hỏi thật, và thêm vài câu hoàn toàn không có đáp án. Kiểm tra cả việc truy xuất, độ bám nguồn, việc từ chối, việc dẫn nguồn, và cách cập nhật chỉ mục khi quy định đổi.

### Cột mốc 5: ghép prompt trả lời

Dán các đoạn tìm được vào mẫu sau rồi gửi cho một chatbot bất kỳ. Vì sao từng phần nằm đó được giải thích trong [hướng dẫn viết prompt](@guide:prompts), [prompt engineering](@guide:prompt-engineering-guide) và [khuyến nghị viết prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):

```text
Bạn là trợ lý của sổ tay nhân sự công ty. Chỉ trả lời dựa trên các đoạn trích bên dưới.
Nếu đoạn trích không có câu trả lời, hãy nói "Tôi không tìm thấy trong sổ tay."
Sau mỗi ý, ghi nguồn trong ngoặc vuông kèm tên mục.

Đoạn trích:
[Làm việc từ xa] Nhân viên được làm việc tại nhà tối đa 2 ngày mỗi tuần. ...

Câu hỏi: Tôi được làm việc tại nhà mấy ngày một tuần?
```

Kết quả mong đợi: một câu như "Tối đa 2 ngày mỗi tuần [Làm việc từ xa]". Sau đó hãy hỏi điều sổ tay không đề cập, ví dụ chế độ nghỉ thai sản. Mong đợi: câu từ chối. Nếu mô hình vẫn trả lời bằng trí nhớ, hãy siết lại câu "chỉ dựa trên các đoạn trích". Để đi tiếp, thay `embed` bằng lời gọi mô hình embedding thật: dùng cùng một mô hình cho đoạn và câu hỏi, ghi lại tên mô hình, và lập lại toàn bộ embedding nếu đổi mô hình. [Hướng dẫn embedding của OpenAI](https://developers.openai.com/api/docs/guides/embeddings) là một tài liệu tham khảo dễ đọc.

## Nếu nó không chạy

| Triệu chứng | Nguyên nhân có thể | Thử |
| --- | --- | --- |
| Đúng tài liệu, sai đoạn | Đoạn quá lớn | Chia nhỏ hơn theo tiêu đề |
| Câu trả lời cụt giữa ý | Đoạn quá nhỏ, không gối | Tăng phần gối, giữ tiêu đề trong đoạn |
| Trượt mã số, thuật ngữ chính xác | Embedding làm mờ chúng | Thêm tìm theo từ khóa (kết hợp) |
| Đoạn đúng xếp hạng 6 | Xếp hạng yếu | Xếp hạng lại, hoặc tăng k |
| Mô hình lờ các đoạn trích | Prompt thiếu ranh giới | Thêm "chỉ dựa trên đoạn trích" và câu từ chối |
| `FileNotFoundError` | Sai thư mục | Chạy từ thư mục có `so_tay.md` |

Chỉ thêm tìm kết hợp hoặc xếp hạng lại sau khi bản cơ bản đã chạy và bạn đo được sự khác biệt.

## Đi sâu hơn: ngữ cảnh của đoạn, bảo mật, chi phí và giới hạn

**Mất ngữ cảnh.** Một đoạn có thể mất bối cảnh của tài liệu mà nó thuộc về. Bài về [contextual retrieval của Anthropic](https://www.anthropic.com/news/contextual-retrieval) thêm một lời giải thích ngắn về vị trí của đoạn trước khi lập chỉ mục. Bài này báo cáo rằng thêm ngữ cảnh và kết hợp tìm theo từ khóa với embedding làm giảm số lần truy xuất thất bại trong thử nghiệm của chính Anthropic (ví dụ từ 5,7% xuống 2,9% với 20 đoạn đầu, và thấp hơn khi có xếp hạng lại). Hãy coi đó là kết quả của hãng trên dữ liệu của họ và tự đo trên dữ liệu của bạn.

**Bảo mật.** Coi văn bản truy xuất được là không đáng tin: tài liệu có thể chứa chỉ dẫn nhắm vào mô hình (prompt injection). Hãy kiểm soát quyền truy cập ngay lúc truy xuất để mỗi người chỉ nhận các đoạn họ được phép đọc, và ghi nhật ký đoạn nào đã được dùng cho từng câu trả lời. Nội dung các đoạn cũng được gửi cho nhà cung cấp mô hình, nên đọc chính sách dữ liệu của họ trước khi đưa tài liệu nhạy cảm vào.

**Chi phí là một phép tính.** Chi phí embedding xấp xỉ (tổng token của mọi đoạn) nhân (giá mỗi token của nhà cung cấp), tính một lần, cộng thêm phần lập lại khi tài liệu đổi. Hãy đếm token (xem [token là gì](@guide:tokens)) và xem giá hiện hành. Chi phí trả lời tăng theo k nhân kích thước đoạn cho mỗi câu hỏi, và các đoạn chiếm chỗ trong [cửa sổ ngữ cảnh](@guide:context).

**Dữ liệu sống.** Nếu muốn trợ lý lấy dữ liệu từ công cụ thay vì một thư mục tĩnh, xem [hướng dẫn MCP server](@guide:mcp-server-tutorial). RAG giảm chứ không xóa hẳn hiện tượng bịa thông tin, xem [AI bịa thông tin](@guide:hallucination) và [tài liệu của Anthropic về giảm bịa thông tin](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations).

**Khi nào lời khuyên này không áp dụng.** Nếu cả sổ tay vừa vặn trong cửa sổ ngữ cảnh và hiếm khi đổi, dán thẳng vào chat có thể tốt hơn là dựng cả đường ống. Nếu cần câu trả lời chính xác, có cấu trúc như tổng số tiền, truy vấn cơ sở dữ liệu là công cụ đúng. Cách không cần mã, như tải tệp lên một trợ lý có dẫn nguồn, hợp để thử cá nhân nhưng bạn ít kiểm soát việc chia đoạn và truy xuất hơn; giá và giới hạn thay đổi nên hãy xem trang giá, và tham khảo thêm [công cụ AI miễn phí](@guide:best-free-ai-tools).

## Bắt đầu bằng một checklist

Trước khi trỏ hệ thống này vào tài liệu thật, hãy đi qua [checklist RAG khởi đầu](@res:rag) miễn phí. Nó gói các cột mốc ở trên thành kế hoạch một trang về tài liệu, chia đoạn, kiểm thử và an toàn, để bạn bắt lỗi trên giấy thay vì trước mặt đồng nghiệp.

## Tóm tắt nhanh

- RAG là tìm trước các đoạn liên quan trong tài liệu của bạn, rồi nhờ mô hình trả lời dựa trên chúng.
- Chuỗi việc: làm sạch tài liệu, chia đoạn, embedding, tìm kiếm, prompt có dẫn nguồn, kiểm thử.
- Đo truy xuất bằng recall trước khi sửa prompt.
- Dặn mô hình chỉ dựa vào đoạn trích và nói rõ khi không tìm thấy.
- Thử cả câu hỏi không có đáp án; RAG giảm hiện tượng bịa thông tin nhưng không xóa hẳn.

## Câu hỏi thường gặp

### RAG là gì và khác gì với fine-tuning?

RAG đưa tài liệu liên quan vào prompt ngay lúc trả lời, nên cập nhật kiến thức chỉ cần đổi kho tài liệu. Fine-tuning điều chỉnh chính mô hình bằng dữ liệu huấn luyện và phù hợp hơn khi bạn cần thay đổi phong cách hay hành vi. Với việc hỏi đáp trên tài liệu, RAG thường là điểm khởi đầu hợp lý.

### Tôi có cần biết lập trình để làm RAG không?

Với thử nghiệm đầu tiên thì không nhất thiết. Một số trợ lý cho tải tệp lên và hỏi đáp có dẫn nguồn. Muốn kiểm soát nhiều hơn về chia đoạn, tìm kiếm và chi phí, bước tiếp theo là một đoạn mã nhỏ hoặc một quy trình low-code.

### RAG có hết hiện tượng AI bịa thông tin không?

Không hết hoàn toàn nhưng giảm khi truy xuất tốt và prompt yêu cầu bám vào đoạn trích. Truy xuất kém, thiếu tài liệu hoặc prompt yếu vẫn gây ra câu trả lời sai, nên hãy yêu cầu dẫn nguồn và kiểm chứng những điều quan trọng.

### Chia đoạn bao nhiêu chữ là tốt nhất?

Không có con số đúng cho mọi tài liệu. Hãy bắt đầu bằng các đoạn mỗi đoạn chứa một ý trọn vẹn, như một mục hoặc vài đoạn văn, thêm chút gối, rồi thử truy xuất trên câu hỏi thật trước khi chỉnh.

### Tài liệu của tôi có bị dùng để huấn luyện mô hình không?

Tùy nhà cung cấp và loại dịch vụ. Hãy đọc chính sách dữ liệu của dịch vụ embedding và mô hình bạn dùng trước khi tải tài liệu nhạy cảm lên.
