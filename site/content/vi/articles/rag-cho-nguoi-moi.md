---
id: rag
title: RAG cho người mới: cho AI đọc tài liệu của riêng bạn
description: RAG là gì, hoạt động ra sao, khi nào nên dùng thay vì fine-tuning và cách xây dựng phiên bản đầu tiên, giải thích đơn giản cho người mới.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, agents
value: A decision rule for when RAG is worth it, a retrieval failure-mode diagnosis table, and a checked reading list of primary RAG sources.
verified: 2026-12-02
---

Các trợ lý AI biết rất nhiều thứ, nhưng chúng không biết **tài liệu của bạn**: sổ tay nhân viên, hướng dẫn sản phẩm, ghi chú cá nhân. Chúng cũng ngừng "học" tại một mốc thời gian nhất định gọi là ngày cắt dữ liệu huấn luyện. **Retrieval-augmented generation**, thường gọi tắt là **RAG** (tạm dịch: sinh câu trả lời có tăng cường truy xuất), là cách phổ biến nhất để lấp khoảng trống này; thuật ngữ bắt nguồn từ bài báo [Lewis và cộng sự (2020)](https://arxiv.org/abs/2005.11401). Bài viết giải thích RAG hoạt động thế nào, gồm những phần nào, hay hỏng ở đâu và cách dựng một bản đầu tiên nhỏ gọn.

## Ý tưởng chính trong một câu

RAG nghĩa là: **trước khi mô hình trả lời, hãy tra cứu thông tin liên quan từ một nguồn đáng tin cậy và đưa nó vào prompt**, để mô hình trả lời dựa trên tài liệu đó thay vì chỉ dựa vào trí nhớ.

Hãy hình dung một kỳ thi được mở sách. Thí sinh (mô hình) vẫn là người viết câu trả lời, nhưng được phép giở sách giáo khoa trước, và bạn có thể thấy họ đã dùng những trang nào.

## Sao không dán hết vào prompt cho xong?

Nếu tài liệu của bạn ngắn thì cứ dán, và bạn nên làm vậy. Với một bản quy định dài 3 trang, dán vào prompt đơn giản hơn nhiều so với việc xây cả một hệ thống. Vấn đề chỉ xuất hiện khi tài liệu lớn. Mọi mô hình đều có [cửa sổ ngữ cảnh](@guide:context) giới hạn, và ngay cả khi một bộ tài liệu lớn vẫn vừa, việc gửi toàn bộ cho mỗi câu hỏi vừa chậm, vừa tốn kém, lại có thể làm phần quan trọng bị chìm giữa đống chữ: nghiên cứu [Lost in the Middle](https://arxiv.org/abs/2307.03172) cho thấy mô hình thường dùng thông tin ở đầu và cuối ngữ cảnh dài tốt hơn phần giữa. RAG giải quyết bằng cách chỉ gửi **vài đoạn liên quan nhất** cho mỗi câu hỏi.

## RAG hoạt động thế nào: quy trình

Một hệ thống RAG điển hình có hai giai đoạn.

### Giai đoạn 1: Chuẩn bị kho kiến thức (làm trước, một lần)

1. **Thu thập** tài liệu: PDF, trang web, trang wiki, phiếu hỗ trợ, ghi chú.
2. **Làm sạch**: bỏ menu, nội dung trùng lặp và những phần nhiễu rõ ràng.
3. **Chia thành chunk**: cắt mỗi tài liệu thành các đoạn, ví dụ vài trăm từ mỗi đoạn, thường có chồng lấn một chút để ý không bị cắt đôi. Chia theo ranh giới tự nhiên như tiêu đề và đoạn văn thường tốt hơn cắt theo độ dài cố định.
4. **Tạo embedding**: một mô hình embedding biến mỗi chunk thành một dãy số thể hiện ý nghĩa của nó. Các chunk cùng chủ đề sẽ có dãy số gần giống nhau.
5. **Lưu trữ** embedding cùng văn bản gốc trong **cơ sở dữ liệu vector** hoặc một chỉ mục tìm kiếm. Nhiều cơ sở dữ liệu thông dụng hiện nay cũng hỗ trợ tìm kiếm vector.

### Giai đoạn 2: Trả lời câu hỏi (mỗi lần có người hỏi)

1. **Embed câu hỏi** bằng cùng mô hình embedding đã dùng ở trên.
2. **Truy xuất** các chunk có embedding gần nhất với câu hỏi. Bước này gọi là tìm kiếm theo độ tương đồng.
3. **Dựng prompt**: gồm chỉ dẫn, các chunk vừa tìm được và câu hỏi.
4. **Sinh câu trả lời**, tốt nhất là kèm tham chiếu cho biết đã dùng chunk nào.

```
câu hỏi -> embed -> tìm trong chỉ mục -> các chunk tốt nhất
                                          |
    prompt = chỉ dẫn + chunk + câu hỏi -> mô hình -> câu trả lời + nguồn
```

## Embedding nói bằng lời đơn giản

Embedding là cách đặt văn bản lên một tấm bản đồ khổng lồ vô hình, sao cho những văn bản có nghĩa gần nhau nằm cạnh nhau. "Làm sao đặt lại mật khẩu?" và "Tôi quên thông tin đăng nhập" nằm gần nhau dù gần như không có từ nào chung. Nhờ vậy RAG tìm được đoạn liên quan ngay cả khi cách diễn đạt khác, điều mà tìm kiếm theo từ khóa đơn thuần thường bỏ lỡ.

Nhiều hệ thống thực tế kết hợp cả hai: tìm theo từ khóa cho các thuật ngữ chính xác như mã sản phẩm, và tìm theo embedding cho ý nghĩa. Cách này thường được gọi là **tìm kiếm lai** (hybrid search).

## RAG và fine-tuning

Nhiều người hỏi có nên "huấn luyện mô hình trên dữ liệu của chúng tôi" không. Fine-tuning và RAG giải quyết hai vấn đề khác nhau.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Phù hợp nhất cho | Sự kiện, tài liệu, thông tin hay thay đổi | Văn phong, định dạng, hành vi chuyên biệt |
| Cập nhật kiến thức | Thay hoặc thêm tài liệu | Huấn luyện lại mô hình |
| Có thể chỉ ra nguồn | Có | Không tự nhiên |
| Công sức thiết lập | Vừa phải | Cao hơn |
| Nguy cơ trả lời lỗi thời | Thấp nếu chỉ mục được làm mới | Cao hơn |

Với bài toán "trả lời câu hỏi dựa trên tài liệu của chúng tôi", RAG thường là lựa chọn đầu tiên đúng đắn.

## RAG hỏng ở đâu

RAG không tự động cho kết quả chính xác. Hầu hết lỗi đến từ vài nguyên nhân:

- **Chunk kém.** Nếu một chunk cắt đôi bảng biểu hoặc mất tiêu đề, mô hình sẽ thấy văn bản khó hiểu.
- **Truy xuất sai.** Đoạn đúng có tồn tại nhưng không nằm trong kết quả hàng đầu. Cách khắc phục gồm chia chunk tốt hơn, dùng tìm kiếm lai và xếp hạng lại (re-ranking) kết quả bằng một mô hình khác.
- **Ngữ cảnh quá nhiều hoặc quá ít.** Lấy mười chunk liên quan lỏng lẻo có thể làm mô hình xao nhãng. Chỉ lấy một chunk lại có thể bỏ sót câu trả lời.
- **Mô hình bỏ qua nguồn.** Hãy nói rõ: chỉ trả lời dựa trên các đoạn được cung cấp, và nói "tôi không biết" nếu không có câu trả lời trong đó.
- **Tài liệu lỗi thời hoặc mâu thuẫn.** Phiên bản cũ của một quy định còn nằm trong chỉ mục sẽ dẫn đến câu trả lời cũ. Hãy giữ chỉ mục cập nhật và gắn nhãn phiên bản.
- **Lộ dữ liệu nhạy cảm.** (OWASP có mục riêng về [điểm yếu của vector và embedding](https://genai.owasp.org/llm-top-10/).) Nếu câu hỏi của mọi người dùng đều tìm trong cùng một chỉ mục, hãy bảo đảm quy tắc phân quyền được tôn trọng để ai cũng chỉ lấy được những gì họ được phép xem.

## Một chỉ dẫn đơn giản cho bước sinh câu trả lời

```
Hãy trả lời câu hỏi chỉ dựa trên các đoạn bên dưới.
Nếu các đoạn không chứa câu trả lời, hãy nói rằng bạn không tìm thấy.
Sau mỗi nhận định, ghi số thứ tự đoạn dạng [2].

Các đoạn:
[1] ...
[2] ...

Câu hỏi: ...
```

Chỉ một prompt như vậy đã ngăn được nhiều trường hợp "bịa" thông tin (hallucination) và giúp việc kiểm tra câu trả lời dễ hơn.

## Xây RAG đầu tiên từng bước

1. **Chọn một trường hợp nhỏ nhưng có thật**: ví dụ bộ FAQ 30 trang hoặc một thư mục sách hướng dẫn sản phẩm.
2. **Viết 20 câu hỏi kiểm thử** kèm đáp án đúng và trang chứa đáp án. Đây là bộ đánh giá của bạn.
3. **Bắt đầu với thiết lập đơn giản**: chia theo tiêu đề, embed bằng một mô hình embedding trên đám mây, lưu trong kho vector gọn nhẹ hoặc thậm chí một tệp cục bộ cho bản thử nghiệm.
4. **Lấy 3 đến 5 chunk hàng đầu** và dùng chỉ dẫn ở trên.
5. **Chạy 20 câu hỏi** và đánh dấu từng câu là đúng, đúng một phần hoặc sai. Ghi lại lỗi nằm ở truy xuất hay ở sinh câu trả lời.
6. **Cải thiện từng thứ một**: kích thước chunk, tìm kiếm lai, xếp hạng lại, cách viết prompt.
7. **Hiển thị nguồn cho người dùng** và thêm cách để họ báo câu trả lời sai.

Hiện có nhiều framework và dịch vụ quản lý tự động hóa phần lớn các bước này, và một số sản phẩm AI đã tích hợp sẵn tính năng "trò chuyện với tệp của bạn". Đó là cách tốt để hiểu khái niệm trước khi viết mã.

## Khi nào bạn không cần RAG

- Tài liệu của bạn vừa thoải mái trong prompt, có thể kết hợp [prompt caching](@guide:caching) để việc đọc lặp lại không tốn kém.
- Nhiệm vụ cần suy luận hoặc viết lách, không phải tra cứu sự kiện.
- Lượng kiến thức nhỏ và ổn định đến mức có thể đưa thẳng vào phần chỉ dẫn.

## RAG và agent

Một [AI agent](@guide:agents) có thể dùng truy xuất như một công cụ, tự quyết định khi nào cần tìm, tìm gì, và có tìm lại không nếu kết quả đầu yếu. Nhiều hệ thống hiện đại là sự pha trộn của cả hai ý tưởng.

## Đi sâu hơn

Bài này là bản đồ khái niệm. Muốn gõ lệnh và chạy thử, xem [RAG thực hành từng bước](@guide:rag-hands-on-tutorial); muốn so với prompt hay fine-tuning, xem [chọn hướng tiếp cận](@guide:choose-approach).

**Quy tắc quyết định: có cần RAG không?**

| Điều kiện | Nên chọn |
| --- | --- |
| Tài liệu vừa trong ngữ cảnh, ít đổi | Dán thẳng vào prompt, thêm [prompt caching](@guide:caching) |
| Tài liệu lớn, đổi thường xuyên, cần trích nguồn | RAG |
| Cần đổi văn phong, định dạng | Fine-tuning hoặc prompt tốt hơn |
| Cần tổng hợp toàn bộ tài liệu (ví dụ "tóm tắt cả kho") | Đưa cả tài liệu vào, RAG lấy vài đoạn sẽ bỏ sót |

Anthropic từng nêu mốc: nếu kho kiến thức dưới khoảng 200.000 token (tầm 500 trang), có thể đưa nguyên vào prompt; xem [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval). Đây là mốc của một nhà cung cấp tại thời điểm viết, hãy kiểm tra giới hạn ngữ cảnh mô hình bạn dùng.

**Chẩn đoán khi câu trả lời sai: lỗi ở truy xuất hay sinh?** Với mỗi câu hỏi trong bộ 20 câu kiểm thử, in ra các chunk được lấy.
- Đoạn chứa đáp án không có trong top-k: lỗi truy xuất. Thử đổi cách chia chunk, thêm tìm kiếm từ khóa (lai), xếp hạng lại.
- Đoạn có mặt nhưng câu trả lời vẫn sai: lỗi sinh. Siết chỉ dẫn, giảm số chunk, đặt đoạn quan trọng nhất ở đầu.
- Chunk đọc không hiểu khi tách riêng: thêm một câu ngữ cảnh vào đầu mỗi chunk. Anthropic báo cáo kỹ thuật này (kèm BM25 và xếp hạng lại) giảm tỷ lệ truy xuất hỏng đáng kể trên bộ dữ liệu của họ; con số phụ thuộc dữ liệu, nên hãy tự đo.

**Khi lời khuyên này không áp dụng.** Nếu bạn dùng sản phẩm "chat với tệp" dựng sẵn, bạn không điều chỉnh được chunk hay top-k; hãy chỉ kiểm tra câu trả lời và trích dẫn. Với dữ liệu rất nhạy cảm, vấn đề đầu tiên là nơi lưu và quyền truy cập, không phải chất lượng truy xuất.

## Những điểm cần nhớ

- RAG truy xuất văn bản liên quan trước, rồi yêu cầu mô hình trả lời dựa trên đó.
- Quy trình: chia chunk, embed, lưu trữ, truy xuất, sinh câu trả lời kèm trích dẫn.
- Tốt hơn fine-tuning cho thông tin hay thay đổi, và có thể chỉ ra nguồn.
- Chất lượng phụ thuộc chủ yếu vào cách chia chunk, truy xuất và chỉ dẫn rõ ràng.
- Hãy kiểm thử bằng một bộ câu hỏi cố định trước khi tin tưởng.

Hãy dùng checklist khởi đầu miễn phí bên dưới khi lên kế hoạch cho dự án đầu tiên.

**Nguồn (đã kiểm tra 2026-12-02)**

- [Lewis và cộng sự: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Liu và cộng sự: Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Câu hỏi thường gặp

### RAG là viết tắt của gì?

Retrieval-augmented generation: việc sinh câu trả lời của mô hình được tăng cường bằng thông tin truy xuất được.

### RAG có loại bỏ hoàn toàn việc AI bịa thông tin không?

Không. RAG giảm tình trạng này nhờ neo câu trả lời vào văn bản được cung cấp, nhưng mô hình vẫn có thể hiểu sai hoặc khái quát quá mức. Trích dẫn nguồn, chỉ dẫn chặt chẽ và việc đánh giá sẽ giúp ích.

### Tôi có cần cơ sở dữ liệu vector không?

Với bản thử nghiệm nhỏ thì chưa chắc. Một tệp đơn giản hoặc chỉ mục trong bộ nhớ có thể là đủ. Với bộ tài liệu lớn hoặc cập nhật thường xuyên, cơ sở dữ liệu vector hoặc cơ sở dữ liệu có hỗ trợ tìm kiếm vector là lựa chọn thực tế.

### Chunk nên dài bao nhiêu?

Không có con số chung cho mọi trường hợp. Nhiều dự án bắt đầu với vài trăm từ rồi điều chỉnh sau khi kiểm thử. Hãy tôn trọng ranh giới tự nhiên như tiêu đề, và thử nhiều kích thước trên bộ câu hỏi của bạn.

### RAG có riêng tư không?

Còn tùy tài liệu và embedding của bạn được lưu ở đâu và dịch vụ nào xử lý chúng. Hãy đọc chính sách dữ liệu của mọi nhà cung cấp liên quan và giữ nguyên các kiểm soát truy cập.
