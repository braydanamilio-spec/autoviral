---
id: rag-hands-on-tutorial
title: RAG là gì? Hướng dẫn làm từng bước cho người mới
description: RAG là gì và làm thế nào? Hướng dẫn từng bước dạy trợ lý AI đọc tài liệu riêng của bạn: chia đoạn, embedding, tìm kiếm, trả lời có nguồn và kiểm thử.
date: 2026-12-13
publish_at: 2026-12-13T01:00
order: 111
category: agents-tools
tags: RAG|tài liệu riêng|chatbot nội bộ
tagkeys: rag|private-docs|internal-chatbot
flow: Gom tài liệu>Chia thành đoạn>Tạo embedding>Tìm đoạn liên quan>Trả lời có nguồn
glance: Ý tưởng=Tìm trước, trả lời sau|Khối chính=Chia đoạn, embedding, truy xuất|Kiểm thử=Bộ câu hỏi mẫu có đáp án
anchors: RAG là gì|hướng dẫn làm RAG|làm RAG từng bước|RAG từng bước
sources: Lewis và cộng sự: Retrieval-Augmented Generation (arXiv)|https://arxiv.org/abs/2005.11401;;OpenAI Docs: Embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude Docs: Reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
related: rag, context, mcp-server-tutorial, prompt-engineering-guide
value: A tested, dependency-free Python mini-RAG (heading-based chunking, retrieval, prompt builder, retrieval hit-rate test) that shows the whole pipeline end to end, plus a debugging order and a rule for when RAG is the wrong tool.
level: Trung cấp
verified: 2026-12-02
---

Công ty nhỏ của chị Mai có một cuốn sổ tay nhân sự dài ba mươi trang: nghỉ phép, công tác phí, quy trình làm thêm giờ. Nhân viên mới hỏi gì chị cũng phải mở sổ ra tìm. Chị thử hỏi một chatbot phổ thông "công ty mình nghỉ phép thế nào" và nhận được câu trả lời rất tự tin, nhưng hoàn toàn không đúng với quy định thật. Chatbot đâu có đọc cuốn sổ tay của chị.

Giải pháp là **RAG**. Nếu bạn đang tự hỏi **RAG là gì**, hiểu ngắn gọn: thay vì bắt mô hình nhớ mọi thứ, hệ thống tìm trước vài đoạn tài liệu liên quan nhất, đặt chúng vào câu hỏi, rồi mới nhờ mô hình trả lời dựa trên các đoạn đó. Bài này đi qua từng bước để "dạy" một trợ lý AI cuốn sổ tay của riêng bạn, từng đoạn một, kèm cách kiểm thử và những cái bẫy hay gặp. Nếu bạn mới bắt đầu, hãy đọc nhanh [RAG cho người mới](@guide:rag) để nắm khái niệm trước.

## RAG hoạt động thế nào trong một hình dung

RAG là viết tắt của retrieval-augmented generation, nghĩa là sinh văn bản có tăng cường bằng truy xuất. Khái niệm này được đưa ra trong [một bài nghiên cứu đăng trên arXiv](https://arxiv.org/abs/2005.11401), và từ đó trở thành cách phổ biến để cho mô hình tiếp cận kiến thức bên ngoài.

Hãy hình dung một thủ thư. Bạn hỏi một câu, thủ thư không đọc thuộc cả thư viện mà đi tìm vài trang đúng chủ đề rồi đặt trước mặt bạn để trả lời. Phần "tìm trang" là truy xuất, phần "đọc và trả lời" là mô hình ngôn ngữ. Khác với việc huấn luyện lại mô hình, bạn chỉ cần cập nhật kho tài liệu khi quy định thay đổi. Nếu bạn chưa chắc nên chỉ cần viết prompt tốt hay cần cả RAG, hãy đọc trước [hướng dẫn viết prompt](@guide:prompt-engineering-guide).

## Bước 1: Gom và làm sạch tài liệu

Chất lượng RAG không vượt quá chất lượng tài liệu đầu vào. Với sổ tay của chị Mai, việc đầu tiên là:

- Dùng bản mới nhất, loại bỏ các phiên bản cũ mâu thuẫn nhau.
- Chuyển PDF sang văn bản sạch. Kiểm tra bảng và cột, vì chúng hay bị lẫn khi trích xuất.
- Giữ lại tiêu đề mục và tên tài liệu, vì sau này bạn sẽ dùng chúng để dẫn nguồn.
- Bỏ thông tin không nên cho trợ lý thấy, như lương từng người hay dữ liệu cá nhân.

## Bước 2: Chia tài liệu thành các đoạn (chunk)

Mô hình có giới hạn về lượng chữ nhận vào một lần, gọi là cửa sổ ngữ cảnh (xem bài [cửa sổ ngữ cảnh](@guide:context)). Vì vậy bạn không đưa cả sổ tay vào mà cắt thành các đoạn nhỏ, mỗi đoạn nói về một ý.

Nguyên tắc thực dụng:

1. **Cắt theo ý, không cắt theo số ký tự thuần túy.** Một mục "Nghỉ phép năm" nên nằm trọn trong một hoặc vài đoạn liền nhau.
2. **Đoạn đủ dài để có nghĩa, đủ ngắn để tập trung.** Không có con số đúng cho mọi tài liệu, hãy thử nhiều cỡ và so kết quả.
3. **Cho các đoạn gối lên nhau một chút**, để một ý nằm giữa hai đoạn không bị mất.
4. **Gắn nhãn cho mỗi đoạn**: tên tài liệu, tên mục, số trang.

Đây là bước người mới hay xem nhẹ, nhưng nó ảnh hưởng đến chất lượng nhiều hơn việc chọn mô hình.

## Bước 3: Biến mỗi đoạn thành embedding

Embedding là danh sách các con số (vector) biểu diễn ý nghĩa của một đoạn văn. Theo [tài liệu của OpenAI](https://developers.openai.com/api/docs/guides/embeddings), khoảng cách nhỏ giữa hai vector cho thấy hai đoạn có liên quan chặt, khoảng cách lớn cho thấy ít liên quan. Nhờ vậy máy có thể tìm theo nghĩa chứ không chỉ theo từ khóa trùng khớp.

Cách làm cơ bản: gọi một mô hình embedding cho từng đoạn, rồi lưu cặp "vector và văn bản gốc" vào một kho, có thể là cơ sở dữ liệu vector hoặc đơn giản là một tệp khi dữ liệu nhỏ. Hãy xem mô hình embedding và giá trong trang tài liệu của nhà cung cấp mà bạn chọn, vì chúng thay đổi.

## Bước 4: Truy xuất đoạn liên quan khi có câu hỏi

Khi nhân viên hỏi "làm thêm giờ có được trả thêm không?", hệ thống:

1. Biến câu hỏi thành embedding bằng đúng mô hình đã dùng ở bước 3.
2. So sánh với các vector đã lưu và lấy ra vài đoạn gần nhất.
3. Có thể lọc thêm theo tên tài liệu hoặc ngày hiệu lực.

Số đoạn lấy ra là một tham số bạn sẽ chỉnh. Ít quá thì thiếu ý, nhiều quá thì làm loãng và tốn token (xem bài [token là gì](@guide:tokens)).

## Bước 5: Ghép prompt và yêu cầu trả lời có nguồn

Bây giờ bạn đặt các đoạn vừa tìm được vào prompt cùng câu hỏi. Prompt nên có các luật rõ ràng:

- "Chỉ trả lời dựa trên các đoạn trích bên dưới."
- "Nếu các đoạn không chứa câu trả lời, hãy nói rằng bạn không tìm thấy và đề nghị liên hệ phòng nhân sự."
- "Cuối mỗi ý, ghi tên mục và tài liệu làm căn cứ."

Luật thứ hai là quan trọng nhất. Nó cho phép mô hình nói "không biết" thay vì đoán, đúng như [tài liệu của Anthropic về giảm ảo giác](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) khuyến khích. Cách viết chỉ dẫn rõ ràng được bàn kỹ trong [hướng dẫn viết prompt](@guide:prompts).

## Bước 6: Kiểm thử với bộ câu hỏi có đáp án

Đừng tin cảm giác "trông ổn". Hãy lập một bộ vài chục câu hỏi thật mà nhân viên thường hỏi, kèm đáp án đúng do bạn xác nhận từ sổ tay. Với mỗi câu hãy kiểm tra:

- Đoạn đúng có nằm trong các đoạn được tìm ra không? Nếu không, lỗi nằm ở bước chia đoạn hoặc truy xuất.
- Nếu đoạn đúng đã có mà câu trả lời vẫn sai, lỗi nằm ở prompt hoặc mô hình.
- Với câu hỏi mà sổ tay không đề cập, hệ thống có nói "không tìm thấy" không?

Ghi lại kết quả mỗi lần chỉnh để biết thay đổi nào thật sự cải thiện.

## Những lỗi hay gặp

| Triệu chứng | Nguyên nhân thường gặp | Cách xử lý |
| --- | --- | --- |
| Trả lời sai dù tài liệu có đáp án | Đoạn bị cắt dở ý | Chia đoạn theo mục, thêm phần gối |
| Trả lời dựa vào quy định cũ | Còn bản cũ trong kho | Xóa hoặc gắn ngày hiệu lực |
| Bịa khi không có thông tin | Prompt cho phép đoán | Thêm luật "không tìm thấy thì nói thẳng" |
| Câu trả lời lan man | Lấy quá nhiều đoạn | Giảm số đoạn, thêm lọc |

Về mặt bảo mật, hãy nhớ rằng nội dung các đoạn được gửi cho nhà cung cấp mô hình. Đừng đưa dữ liệu nhạy cảm vào kho nếu chưa hiểu chính sách của họ, và xem thêm [dùng AI an toàn](@guide:safety). Nếu sau này bạn muốn trợ lý kết nối thẳng với công cụ và dữ liệu, bài [hướng dẫn MCP server](@guide:mcp-server-tutorial) là bước tiếp theo hợp lý. Trước đó, các [công cụ AI miễn phí](@guide:best-free-ai-tools) có thể giúp bạn thử ý tưởng mà chưa cần viết mã.

## Đi sâu hơn: một RAG nhỏ chạy được và cách gỡ lỗi

Đoạn mã dưới đây (Python 3, chỉ dùng thư viện chuẩn, đã chạy thử với một sổ tay mẫu 3 mục) làm trọn luồng: chia theo tiêu đề, truy xuất, dựng prompt, và đo xem đoạn đúng có được tìm ra không. Truy xuất ở đây dùng đếm từ để bạn thấy toàn bộ luồng mà không cần khóa API. Khi dùng embedding thật, chỉ thay hàm `retrieve()`.

```python
# mini_rag.py - RAG tối giản chạy offline (chỉ thư viện chuẩn của Python 3)
# Truy xuất ở đây dùng đếm từ (TF-IDF đơn giản) để bạn thấy toàn bộ luồng.
# Khi dùng embedding thật, chỉ thay hàm retrieve() bằng tìm kiếm vector.
import math, re, sys
from collections import Counter

def chunk_by_heading(text):
    """Cắt theo tiêu đề '## ' để mỗi đoạn là một mục trọn ý."""
    chunks, title, buf = [], "Mở đầu", []
    for line in text.splitlines():
        if line.startswith("## "):
            if buf: chunks.append((title, " ".join(buf)))
            title, buf = line[3:].strip(), []
        else:
            buf.append(line.strip())
    if buf: chunks.append((title, " ".join(buf)))
    return chunks

def tokens(s):
    return re.findall(r"\w+", s.lower())

def retrieve(question, chunks, k=2):
    n = len(chunks)
    df = Counter(w for t, b in chunks for w in set(tokens(t + " " + b)))
    q = tokens(question)
    scored = []
    for title, body in chunks:
        tf = Counter(tokens(title + " " + body))
        score = sum(tf[w] * math.log(1 + n / df[w]) for w in q if w in tf)
        scored.append((score, title, body))
    scored.sort(reverse=True)
    return [(t, b) for s, t, b in scored[:k] if s > 0]

def build_prompt(question, hits):
    ctx = "\n\n".join(f"[Nguồn: {t}]\n{b}" for t, b in hits)
    return ("Chỉ trả lời dựa trên các đoạn trích dưới đây. "
            "Nếu không có câu trả lời, nói 'Tôi không tìm thấy trong tài liệu'. "
            "Cuối mỗi ý ghi [Nguồn: tên mục].\n\n"
            f"{ctx}\n\nCâu hỏi: {question}")

if __name__ == "__main__":
    handbook = open(sys.argv[1], encoding="utf-8").read()   # tệp .md có các mục '## ...'
    chunks = chunk_by_heading(handbook)
    # Bộ kiểm thử: (câu hỏi, mục đúng phải xuất hiện trong kết quả truy xuất)
    tests = [("Làm thêm giờ có được trả thêm không", "Làm thêm giờ"),
             ("Nghỉ phép năm được mấy ngày", "Nghỉ phép năm")]
    ok = 0
    for q, expected in tests:
        hits = retrieve(q, chunks)
        found = any(t == expected for t, _ in hits)
        ok += found
        print("ĐẠT" if found else "TRƯỢT", "|", q, "->", [t for t, _ in hits])
    print(f"Truy xuất đúng: {ok}/{len(tests)}")
    print(build_prompt(tests[0][0], retrieve(tests[0][0], chunks)))  # dán prompt này vào chatbot
```

Tệp đầu vào là Markdown có các mục `## Tên mục`. Chạy `python3 mini_rag.py so_tay.md`, sửa danh sách `tests` thành câu hỏi thật của bạn.

**Thứ tự gỡ lỗi:** đo truy xuất trước, mô hình sau. Nếu đoạn đúng không nằm trong top-k thì sửa cách chia đoạn, thêm tiêu đề, hoặc đổi cách tìm. Chỉ khi đoạn đúng đã có mà câu trả lời vẫn sai mới đổi prompt hoặc mô hình.

**Chọn giữa các hướng:**

| Tình huống | Hướng hợp lý |
| --- | --- |
| Tài liệu ngắn, vừa cửa sổ ngữ cảnh | Dán cả tài liệu vào prompt, chưa cần RAG |
| Tài liệu dài, hay đổi, cần dẫn nguồn | RAG |
| Cần đổi giọng văn hay định dạng ổn định | Viết prompt tốt hoặc fine-tuning, không phải RAG |
| Câu hỏi cần tổng hợp toàn bộ tài liệu ("tóm tắt cả sổ tay") | Truy xuất top-k dễ bỏ sót, cần cách khác |

**Lỗi hay gặp trong thực tế:** từ đồng nghĩa hoặc cách nói khác với tài liệu khiến tìm theo từ khóa trượt (đây là lý do dùng embedding); bảng bị trích xuất thành dòng chữ lộn xộn; hai bản quy định cũ và mới cùng nằm trong kho; mục "Lương" lọt vào kho cho cả nhân viên thường đọc.

**Khi lời khuyên này không phù hợp:** nếu sổ tay chỉ vài trang, đừng dựng RAG; dán thẳng vào chat rồi hỏi sẽ nhanh và đỡ lỗi hơn. Mã mẫu chỉ để học luồng, chưa có phân quyền, ghi log hay xử lý PDF, nên đừng đưa thẳng vào sản phẩm thật.

Với bộ khung bắt đầu gọn gàng, hãy tải [danh sách kiểm tra RAG khởi đầu](@res:rag) miễn phí. Chị Mai dùng đúng cách đó: chia sổ tay theo mục, thử với hai mươi câu hỏi quen thuộc, và chỉ mở cho nhân viên khi hệ thống biết nói "mình không tìm thấy".

## Tóm tắt nhanh

- RAG là tìm trước các đoạn liên quan trong tài liệu của bạn, rồi nhờ mô hình trả lời dựa trên chúng.
- Chia đoạn theo ý và gắn nhãn nguồn quan trọng hơn việc chọn mô hình lớn.
- Embedding giúp tìm theo nghĩa, không chỉ theo từ khóa.
- Prompt phải cho phép mô hình nói "không tìm thấy" và yêu cầu dẫn nguồn.
- Kiểm thử bằng bộ câu hỏi có đáp án, tách riêng lỗi truy xuất và lỗi trả lời.
- Chú ý dữ liệu nhạy cảm và phiên bản tài liệu cũ.

## Câu hỏi thường gặp

### RAG là gì và khác gì với fine-tuning?

RAG đưa tài liệu liên quan vào prompt ngay lúc trả lời, nên cập nhật kiến thức chỉ cần đổi kho tài liệu. Fine-tuning điều chỉnh chính mô hình bằng dữ liệu huấn luyện và phù hợp hơn khi bạn cần thay đổi phong cách hay hành vi. Với việc hỏi đáp trên tài liệu, RAG thường là điểm khởi đầu hợp lý.

### Tôi có cần biết lập trình để làm RAG không?

Để dựng một hệ thống tùy chỉnh thì thường cần một ít lập trình. Tuy nhiên nhiều công cụ cho phép tải tài liệu lên và hỏi đáp có dẫn nguồn mà không cần viết mã, rất hợp để thử ý tưởng trước.

### RAG có hết hiện tượng AI bịa thông tin không?

Không hết hoàn toàn nhưng giảm đáng kể khi truy xuất tốt và prompt yêu cầu bám vào đoạn trích. Mô hình vẫn có thể hiểu sai hoặc diễn đạt lệch, nên cần kiểm thử và kiểm chứng.

### Chia đoạn bao nhiêu chữ là tốt nhất?

Không có con số đúng cho mọi tài liệu. Hãy bắt đầu bằng việc chia theo mục và ý, thử vài cỡ khác nhau rồi so kết quả trên bộ câu hỏi kiểm thử của bạn.

### Tài liệu của tôi có bị dùng để huấn luyện mô hình không?

Tùy nhà cung cấp và loại dịch vụ. Hãy đọc chính sách dữ liệu của dịch vụ embedding và mô hình bạn dùng trước khi tải tài liệu nhạy cảm lên.
