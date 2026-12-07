---
id: rag
title: RAG cho người mới: trả lời những câu hỏi khó nhằn
description: RAG là gì, khi nào nên bỏ qua, hỏng ở đâu và đo chất lượng ra sao, trả lời qua những câu hỏi mà một đồng nghiệp hay hoài nghi thường đặt ra.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, settings, choose-approach, agents
value: Phép kiểm tra truy xuất đo được bằng con số, bảng quyết định giữa dán thẳng, RAG và fine-tuning, cùng các kiểu lỗi có dẫn nguồn.
verified: 2026-12-02
format: qa-interview
opening: mistake
---

Sai lầm phổ biến nhất với RAG là dựng quá sớm: cả nhóm cài cơ sở dữ liệu vector, dựng quy trình embedding và viết script chia chunk cho một bản quy định ba trang, trong khi chỉ cần dán thẳng vào prompt là xong. Sai lầm ngược lại cũng hay gặp không kém: nhét cả nghìn trang vào mỗi yêu cầu rồi thắc mắc vì sao vừa chậm, vừa tốn tiền mà câu trả lời lại mơ hồ. Bài này được viết dưới dạng hỏi đáp, dựa trên những câu mà một đồng nghiệp hay hoài nghi thường hỏi trước khi duyệt dự án RAG. Các câu trả lời được giữ ngắn có chủ đích.

## Những câu hỏi cơ bản

**Hỏi: RAG là gì, nói trong một câu?**
Trước khi mô hình trả lời, phần mềm của bạn tra cứu đoạn văn liên quan từ một nguồn đáng tin và đưa vào prompt, để mô hình trả lời dựa trên tài liệu đó thay vì chỉ dựa vào trí nhớ. Tên đầy đủ là retrieval-augmented generation (sinh câu trả lời có tăng cường truy xuất), thuật ngữ bắt nguồn từ bài báo [Lewis và cộng sự (2020)](https://arxiv.org/abs/2005.11401).

**Hỏi: Sao không dán hết tài liệu vào prompt cho xong?**
Nếu vừa thì cứ dán, đó là cách đúng. Mọi mô hình đều có [cửa sổ ngữ cảnh](@guide:context) giới hạn. Kể cả khi cả bộ tài liệu vẫn vừa, gửi toàn bộ cho mỗi câu hỏi vừa chậm vừa tốn, lại có thể làm đoạn quan trọng bị chìm giữa cả đống chữ. RAG chỉ gửi vài đoạn liên quan nhất cho từng câu hỏi.

**Hỏi: Hệ thống gồm những phần nào?**
Gồm hai giai đoạn. Làm trước một lần: thu thập, làm sạch, chia chunk, embed rồi lưu tài liệu. Mỗi lần có câu hỏi: embed câu hỏi, lấy các chunk gần nhất, dựng prompt và tạo câu trả lời.

```
câu hỏi -> embed -> tìm trong chỉ mục -> các chunk tốt nhất
                                          |
    prompt = chỉ dẫn + chunk + câu hỏi -> mô hình -> câu trả lời + nguồn
```

**Hỏi: Embedding thực chất là gì?**
Là một dãy số đặt đoạn văn lên "bản đồ ý nghĩa". "Làm sao đặt lại mật khẩu?" và "Tôi quên thông tin đăng nhập" nằm sát nhau dù hầu như không chung từ nào. Nhờ vậy, truy xuất tìm được cả những đoạn mà tìm theo từ khóa sẽ bỏ sót. Nhiều hệ thống thực tế kết hợp cả hai, gọi là tìm kiếm lai (hybrid search), để các thuật ngữ chính xác như mã sản phẩm vẫn khớp.

## Những phản biện của người hoài nghi

**Hỏi: Fine-tuning mới là cách "chính thống" để dạy mô hình dữ liệu của mình, đúng không?**
Thường là không, nếu mục tiêu là dữ kiện. Fine-tuning thay đổi hành vi và văn phong, chứ không cho bạn kiến thức đáng tin, trích được nguồn và dễ cập nhật.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Phù hợp nhất | Dữ kiện, tài liệu, thông tin hay thay đổi | Văn phong, định dạng, hành vi chuyên biệt |
| Cập nhật kiến thức | Thay hoặc thêm tài liệu | Huấn luyện lại |
| Chỉ ra nguồn | Có | Không có sẵn |
| Công sức thiết lập | Vừa phải | Cao hơn |

**Hỏi: RAG có chấm dứt chuyện AI bịa thông tin không?**
Không. Nó giảm tình trạng này bằng cách neo câu trả lời vào văn bản được cung cấp, nhưng mô hình vẫn có thể hiểu sai một đoạn, ghép nhầm hai đoạn hoặc nói vượt quá những gì văn bản có. Xem thêm bài về [hiện tượng bịa thông tin](@guide:hallucination).

**Hỏi: Có trích nguồn thì tin được chưa?**
Chỉ khi bạn đã kiểm tra rằng đoạn được trích thật sự chứng minh cho nhận định. Trích dẫn cho biết đoạn nào đã được lấy ra, chứ không chứng minh mô hình đọc đúng. Hãy lấy mẫu vài trích dẫn và đối chiếu bằng tay.

**Hỏi: Chỉ dẫn cho bước tạo câu trả lời nên viết thế nào?**
Viết thẳng và rõ:

```
Hãy trả lời câu hỏi chỉ dựa trên các đoạn bên dưới.
Nếu các đoạn không chứa câu trả lời, hãy nói rằng bạn không tìm thấy.
Sau mỗi nhận định, ghi số thứ tự đoạn dạng [2].

Các đoạn:
[1] ...
[2] ...

Câu hỏi: ...
```

**Hỏi: Dữ liệu có riêng tư không?**
Còn tùy tài liệu và embedding của bạn được lưu ở đâu, dịch vụ nào xử lý chúng. Hãy đọc chính sách dữ liệu của từng nhà cung cấp và giữ nguyên các quy tắc kiểm soát truy cập. Xem thêm [checklist quyền riêng tư khi dùng AI](@guide:ai-privacy-checklist).

## Quyết định: dán, RAG hay fine-tuning

**Hỏi: Khi nào nên bỏ qua RAG?**
Khi tài liệu vừa thoải mái trong prompt (có thể kèm [prompt caching](@guide:caching) để việc đọc lặp lại đỡ tốn), khi nhiệm vụ là suy luận hay viết chứ không phải tra cứu dữ kiện, hoặc khi lượng kiến thức nhỏ và ổn định đến mức đưa thẳng vào chỉ dẫn được.

**Hỏi: Chọn giữa ba hướng thế nào?**

| Tình huống của bạn | Thử trước | Đánh đổi |
| --- | --- | --- |
| Vài chục trang, ít thay đổi | Dán hết, bật caching | Đơn giản, nhưng chi phí tăng theo từng câu hỏi |
| Hàng trăm trang, đổi hằng tuần | RAG với tìm kiếm lai | Bạn tự lo chia chunk, lập chỉ mục và đánh giá |
| Cần văn phong riêng, không cần thêm dữ kiện | Prompt tốt hơn, sau đó fine-tuning | Fine-tuning không thêm được kiến thức đáng tin để trích nguồn |

Muốn so sánh kỹ hơn, xem [bảng chọn prompt, RAG hay fine-tuning](@guide:choose-approach).

**Hỏi: RAG liên quan gì đến agent?**
Một [AI agent](@guide:agents) có thể dùng truy xuất như một công cụ: tự quyết khi nào cần tìm, tìm gì, và tìm lại nếu kết quả đầu chưa tốt. Nhiều hệ thống hiện đại kết hợp cả hai.

## RAG hỏng ở đâu

**Hỏi: Vì sao hệ thống RAG hay trả lời tệ?**
Chủ yếu vì năm lý do, hãy kiểm tra theo thứ tự này:

- Chunk kém: chunk cắt đôi bảng biểu hoặc mất tiêu đề.
- Truy xuất sai: đoạn đúng có tồn tại nhưng không nằm trong kết quả đầu. Chia chunk tốt hơn, tìm kiếm lai và xếp hạng lại (re-ranking) giúp được.
- Lượng ngữ cảnh không phù hợp: mười chunk chỉ hơi liên quan làm mô hình phân tán, còn một chunk thì có thể thiếu đáp án.
- Mô hình phớt lờ nguồn: hãy nói rõ chỉ được trả lời từ các đoạn đã cho.
- Tài liệu cũ hoặc mâu thuẫn: bản quy định cũ còn trong chỉ mục sẽ cho câu trả lời cũ.

**Hỏi: Còn phân quyền thì sao?**
Lọc theo quyền của người hỏi trước khi truy xuất, không phải sau khi đã tạo câu trả lời. Nếu không, người dùng có thể nhận về đoạn văn họ không được phép xem.

## Đi sâu hơn: biến chất lượng truy xuất thành con số

**Hỏi: Làm sao biết truy xuất của tôi tốt hay không?**
Hãy đo trước khi đụng đến prompt. Đoạn mã dưới giả định bạn đã chạy `pip install sentence-transformers numpy`; tên mô hình chỉ là một lựa chọn nhỏ gọn thường gặp, hãy xem [tài liệu Sentence Transformers](https://www.sbert.net/) để biết lựa chọn hiện hành.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...nội dung chunk 0...", "...nội dung chunk 1..."]   # chunk của bạn
tests = [("Làm sao đặt lại mật khẩu?", 0)]   # (câu hỏi, chỉ số chunk đúng)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)  # vector đơn vị: tích vô hướng = cosine

hits = 0
for cau_hoi, dung in tests:
    q = model.encode([cau_hoi], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += dung in top3
print(f"hit rate@3: {hits}/{len(tests)}")
```

Chạy với 20 câu hỏi do chính bạn viết. Nếu chunk đúng không lọt top 3, hãy sửa truy xuất trước. Con số in ra là của riêng bạn, không phải benchmark chung.

**Hỏi: Chuyên gia lo ngại những kiểu lỗi nào?**

- **Chunk thiếu ngữ cảnh.** Một chunk ghi "doanh thu tăng 3%" không nói công ty nào. Bài [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) của Anthropic thêm vài câu giải thích vào đầu mỗi chunk; trên các bộ dữ liệu của họ, tỷ lệ truy xuất top-20 thất bại giảm từ 5,7% xuống 2,9% khi kết hợp tìm kiếm từ khóa (kết quả của bạn sẽ khác).
- **Thiên lệch vị trí.** Mô hình dùng thông tin ở giữa đầu vào dài kém tin cậy hơn ở đầu và cuối ([Liu và cộng sự](https://arxiv.org/abs/2307.03172)). Hãy đặt chunk tốt nhất lên trước và giữ số chunk nhỏ.
- **Tài liệu bị cài chỉ dẫn.** Một trang được truy xuất có thể chứa chỉ dẫn nhắm vào mô hình. Hãy coi văn bản truy xuất là dữ liệu, theo [hướng dẫn chống prompt injection của OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): quyền tối thiểu, gắn nhãn nội dung không đáng tin, và để con người duyệt các hành động rủi ro.

**Hỏi: Khi nào những lời khuyên này không áp dụng?**
Nếu cả kho tài liệu vừa trong một prompt, hãy bỏ qua cả quy trình RAG. Nếu câu hỏi cần suy luận xuyên nhiều tài liệu cùng lúc (ví dụ "tóm tắt mọi hợp đồng"), truy xuất top-k đơn thuần không phù hợp; hãy cân nhắc tìm kiếm kiểu agent hoặc tóm tắt trước. Nếu bạn dùng sản phẩm "chat với tệp" dựng sẵn, bạn không chỉnh được chunk hay top-k, chỉ kiểm tra được câu trả lời và trích dẫn. Muốn tự tay làm thử, xem [RAG thực hành từng bước](@guide:rag-hands-on-tutorial).

## Bản dựng đầu tiên, tóm trong vài dòng

Chọn một trường hợp nhỏ có thật, như bộ FAQ 30 trang. Viết 20 câu hỏi kiểm thử kèm đáp án và trang chứa đáp án. Chia theo tiêu đề, embed, lưu vào một chỉ mục gọn nhẹ, lấy 3 đến 5 chunk hàng đầu và dùng chỉ dẫn ở trên. Đánh dấu từng câu là đúng, đúng một phần hoặc sai, kèm ghi chú lỗi nằm ở bước truy xuất hay bước tạo câu trả lời. Mỗi lần chỉ đổi một thứ (kích thước chunk, tìm kiếm lai, xếp hạng lại, cách viết prompt), rồi hiển thị nguồn cho người dùng, kèm nút báo câu trả lời sai.

Hãy dùng checklist khởi đầu miễn phí bên dưới (@res:rag) khi lên kế hoạch cho dự án đầu tiên.

## Những điều cần nhớ

- RAG lấy đoạn văn liên quan trước, rồi yêu cầu mô hình trả lời dựa trên đó.
- Nếu tài liệu vừa trong prompt thì đừng dựng RAG.
- Với thông tin hay thay đổi, RAG phù hợp hơn fine-tuning và chỉ ra được nguồn.
- Chất lượng phụ thuộc chủ yếu vào chia chunk, truy xuất và chỉ dẫn thẳng thắn.
- Hãy kiểm thử bằng bộ câu hỏi cố định trước khi tin.

## Nguồn

Kiểm tra lần cuối: 2026-12-02.

- [Lewis và cộng sự: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu và cộng sự: Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Tài liệu Sentence Transformers](https://www.sbert.net/)

## Câu hỏi thường gặp

### RAG là viết tắt của gì?

Retrieval-augmented generation: việc tạo câu trả lời của mô hình được tăng cường bằng thông tin truy xuất được.

### RAG có loại bỏ hoàn toàn việc AI bịa thông tin không?

Không. RAG giảm tình trạng này nhờ neo câu trả lời vào văn bản được cung cấp, nhưng mô hình vẫn có thể hiểu sai hoặc khái quát quá mức. Trích dẫn nguồn, chỉ dẫn chặt chẽ và việc đánh giá sẽ giúp ích.

### Tôi có cần cơ sở dữ liệu vector không?

Với bản thử nghiệm nhỏ thì chưa chắc. Một tệp đơn giản hoặc chỉ mục trong bộ nhớ có thể là đủ. Với bộ tài liệu lớn hoặc cập nhật thường xuyên, cơ sở dữ liệu vector hoặc cơ sở dữ liệu có hỗ trợ tìm kiếm vector là lựa chọn thực tế.

### Chunk nên dài bao nhiêu?

Không có con số chung cho mọi trường hợp. Nhiều dự án bắt đầu với vài trăm từ rồi điều chỉnh sau khi kiểm thử. Hãy tôn trọng ranh giới tự nhiên như tiêu đề, và thử nhiều kích thước trên bộ câu hỏi của bạn.

### RAG có riêng tư không?

Còn tùy tài liệu và embedding của bạn được lưu ở đâu và dịch vụ nào xử lý chúng. Hãy đọc chính sách dữ liệu của mọi nhà cung cấp liên quan và giữ nguyên các kiểm soát truy cập.
