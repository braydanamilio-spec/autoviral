---
id: video-rag
title: RAG từ con số 0: cho AI đọc 2000 trang tài liệu của bạn (có tính toán thật)
description: RAG từ con số 0: cho AI đọc 2000 trang tài liệu của bạn (có tính toán thật). Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-03
order: 900
category: basics
flow: Vì sao AI không biết tài liệu của bạn>Quy trình RAG từng bước>Làm thử: sổ tay 2000 trang>Chuyên sâu: vì sao tìm kiếm hay trượt>Lỗi hay gặp khi làm RAG
glance: Video=4:47, 7 chương|Nguồn=6 tài liệu gốc|Kiểm chứng=2026-12-03
sources: [2005.11401] Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks|https://arxiv.org/abs/2005.11401;;Contextual retrieval in AI systems \ Anthropic|https://www.anthropic.com/research/contextual-retrieval;;Vector embeddings / OpenAI API|https://developers.openai.com/api/docs/guides/embeddings;;[2307.03172] Lost in the Middle: How Language Models Use Long Contexts|https://arxiv.org/abs/2307.03172;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;Context windows - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/context-windows
level: Người mới bắt đầu
verified: 2026-12-03
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: rag-tu-con-so-0-cho-ai-doc
status: draft_post
---

Chatbot đọc bao nhiêu trang trong 2000 trang tài liệu của bạn? Với RAG, câu trả lời là chừng 20 đoạn ngắn, chọn đúng chỗ. Hôm nay mình dựng thử một hệ thống như vậy, có số liệu thật.

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Lộ trình hôm nay. Trước hết, vì sao AI không biết tài liệu của bạn. Tiếp theo, RAG chạy qua từng bước thế nào. Sau đó, mình làm thử một phép tính thật. Cuối cùng là phần chuyên sâu và các lỗi hay gặp.

## Phần 1: Vì sao AI không biết tài liệu của bạn

*Trong video: 0:18–0:56*

Mô hình học từ dữ liệu công khai, đến một ngày cắt nhất định. Sổ tay công ty, hợp đồng, phiếu hỗ trợ của bạn không nằm trong đó. Nên khi bạn hỏi, nó chỉ có hai nguồn: thứ đã học, và thứ đang nằm trong prompt.

> Model chỉ biết thứ đã học, cộng thứ bạn đưa vào prompt.

Hỏi thẳng, mô hình đoán từ trí nhớ cũ. Thiếu dữ kiện, nó có thể bịa ra câu trả lời nghe rất hợp lý. Có RAG, nó đọc đúng đoạn văn của bạn trước, rồi trả lời và chỉ ra nguồn.

| Hỏi thẳng | Có RAG |
| --- | --- |
| Đoán từ trí nhớ cũ | Đọc đoạn văn của bạn |
| Dễ bịa khi thiếu dữ kiện | Trả lời dựa trên dữ kiện |
| Không chỉ ra nguồn | Trích được nguồn |

{{still:1}}

Câu hỏi đầu tiên luôn là: có cần RAG không? Anthropic gợi ý một ngưỡng. Nếu toàn bộ tài liệu dưới 200000 token, tức khoảng 500 trang, cứ đưa hết vào prompt là được.

> **200K token ≈ 500 trang**: Dưới ngưỡng này: đưa cả tài liệu vào prompt, chưa cần RAG ([nguồn](https://www.anthropic.com/research/contextual-retrieval))

Vậy quy tắc rất đơn giản. Đếm token của tài liệu trước. Dưới ngưỡng đó, đưa hết vào và dùng prompt caching cho rẻ. Vượt ngưỡng, hoặc tài liệu đổi mỗi ngày, lúc đó RAG mới đáng công.

1. Đếm token tài liệu
2. Dưới 200K: đưa hết
3. Trên 200K: dùng RAG

*Ngưỡng tham khảo, không phải luật cứng*

## Phần 2: Quy trình RAG từng bước

*Trong video: 0:56–1:46*

RAG là viết tắt của tạo sinh có truy xuất. Bài báo gốc năm 2020 đã đặt tên cho ý tưởng này. Quy trình có bốn bước: cắt tài liệu, nhúng thành véc-tơ, tìm đoạn gần nhất, rồi dán vào prompt.

1. Cắt tài liệu
2. Nhúng thành véc-tơ
3. Tìm đoạn gần nhất
4. Dán vào prompt

*Tìm trước, trả lời sau*

{{still:2}}

Bước một, cắt tài liệu thành đoạn nhỏ. Anthropic cho biết mỗi đoạn thường không quá vài trăm token. Cắt theo đoạn văn hay tiêu đề, đừng cắt giữa câu. Và gắn kèm tên tệp, tên mục để sau này trích nguồn.

- Mỗi đoạn vài trăm token
- Cắt theo ý, không cắt giữa câu
- Gắn tên tệp và tên mục

Bước hai, mô hình nhúng biến mỗi đoạn thành một dãy số gọi là véc-tơ. Mô hình nhúng nhỏ của OpenAI cho ra 1536 con số cho mỗi đoạn. Đoạn nói cùng một ý sẽ có véc-tơ nằm gần nhau.

> **1536 con số**: Mỗi đoạn thành một véc-tơ 1536 chiều (mô hình nhỏ của OpenAI) ([nguồn](https://developers.openai.com/api/docs/guides/embeddings))

Bước ba, câu hỏi của người dùng cũng được nhúng thành véc-tơ. Hệ thống so nó với mọi đoạn đã lưu, thường bằng độ tương đồng cô-sin. Rồi lấy ra các đoạn gần nhất, ví dụ 20 đoạn.

1. Câu hỏi
2. Thành véc-tơ
3. So độ gần
4. Lấy 20 đoạn

*Đo bằng độ tương đồng cô-sin*

Bước bốn, dán các đoạn tìm được vào prompt, kèm chỉ dẫn rõ ràng. Chỉ trả lời dựa trên các đoạn này, ghi nguồn, và nói không biết nếu không tìm thấy. Câu cuối đó cho mô hình một lối thoát, thay vì phải bịa.

> Chỉ dùng các đoạn dưới đây. Ghi nguồn. Không có thì nói không biết.

## Phần 3: Làm thử: sổ tay 2000 trang

*Trong video: 1:46–2:33*

Giờ làm thử. Giả định công ty bạn có bộ sổ tay 2000 trang. Theo tỉ lệ 200000 token cho 500 trang, mỗi trang khoảng 400 token. Vậy cả bộ là 800000 token, gấp bốn lần ngưỡng. Đây là lúc cần RAG.

> **2000 × 400 = 800K**: Giả định: 400 token mỗi trang (từ tỉ lệ 200K ≈ 500 trang) ([nguồn](https://www.anthropic.com/research/contextual-retrieval))

Cắt mỗi đoạn 800 token, đúng cỡ Anthropic dùng trong ví dụ chi phí của họ. 800000 chia 800 là 1000 đoạn. Mỗi đoạn được nhúng một lần, rồi lưu vào kho véc-tơ.

1. 800K token
2. Đoạn 800 token
3. = 1000 đoạn
4. Lưu kho véc-tơ

*800 token mỗi đoạn: cỡ ví dụ của Anthropic*

Nhúng có đắt không? Bảng giá của OpenAI ghi mô hình nhúng nhỏ xử lý khoảng 62500 trang mỗi đô la. 2000 trang chỉ tốn chừng 3 xu. Phần đắt thật nằm ở chỗ khác.

> **≈ 0,03 USD**: Nhúng 2000 trang: mô hình nhỏ xử lý ~62.500 trang mỗi đô la ([nguồn](https://developers.openai.com/api/docs/guides/embeddings))

Phần đắt là mỗi câu hỏi. Đưa cả bộ là 800000 token mỗi lần hỏi. Với RAG, 20 đoạn nhân 800 token là 16000 token. Nhỏ hơn 50 lần, và mô hình chỉ đọc phần liên quan.

| Đưa cả bộ | RAG 20 đoạn |
| --- | --- |
| 800.000 token | 16.000 token |
| Quá lớn cho nhiều model | Nhỏ hơn 50 lần |
| Chậm và đắt | Chỉ phần liên quan |

{{still:3}}

Thêm một phép tính. Giả định cửa sổ 200000 token, thì 16000 token chỉ chiếm 8%. Phần còn lại dành cho lịch sử chat, chỉ dẫn và câu trả lời.

## Phần 4: Chuyên sâu: vì sao tìm kiếm hay trượt

*Trong video: 2:33–3:37*

Vào phần chuyên sâu. Tìm theo véc-tơ giỏi bắt ý, nhưng có điểm mù. Một đoạn ghi doanh thu tăng 3% mà không nói công ty nào, quý nào, thì gần như vô dụng. Mã lỗi và tên riêng cũng khó khớp theo nghĩa.

- Đoạn mất ngữ cảnh
- Mã lỗi, tên riêng khó khớp
- Câu hỏi diễn đạt khác tài liệu
- Ý chính bị cắt đôi

Anthropic đo trên nhiều bộ dữ liệu. Với cách nhúng thông thường và lấy 20 đoạn, việc tìm vẫn trượt 5,7% số lần. Nghe nhỏ, nhưng cứ 100 câu hỏi thì gần 6 câu mô hình không có đoạn đúng để đọc.

Cách sửa của Anthropic gọi là truy xuất theo ngữ cảnh. Trước khi nhúng, nhờ một mô hình viết thêm một câu cho biết đoạn đó nằm ở đâu trong tài liệu. Rồi kết hợp tìm theo nghĩa với tìm theo từ khóa BM25.

Kết quả: tỉ lệ trượt giảm từ 5,7% xuống 2,9%, tức giảm 49%. Chỉ bằng việc thêm một câu ngữ cảnh cho mỗi đoạn, và tìm thêm theo từ khóa.

> **5,7% → 2,9%**: Ngữ cảnh + BM25: giảm 49% số lần tìm trượt ([nguồn](https://www.anthropic.com/research/contextual-retrieval))

Tầng tiếp theo là xếp hạng lại. Lấy rộng 150 đoạn, cho một mô hình chấm điểm từng đoạn với câu hỏi, rồi giữ 20 đoạn tốt nhất. Tỉ lệ trượt xuống 1,9%, giảm 67% so với ban đầu. Đổi lại, mỗi câu hỏi chậm hơn và tốn thêm một lần gọi mô hình.

| Không xếp lại | Xếp hạng lại |
| --- | --- |
| Lấy 20 đoạn | Lấy 150, giữ 20 |
| Trượt 2,9% | Trượt 1,9% |
| Nhanh hơn | Chậm hơn một chút |

{{still:4}}

Còn một bẫy ở phía mô hình. Nghiên cứu năm 2023 về prompt dài cho thấy mô hình dùng thông tin ở đầu và cuối tốt hơn ở giữa. Nên hãy đặt đoạn điểm cao nhất lên đầu, và câu hỏi ở cuối.

> Đoạn đúng mà nằm giữa đống đoạn khác vẫn có thể bị bỏ qua.

## Phần 5: Lỗi hay gặp khi làm RAG

*Trong video: 3:37–4:17*

Năm lỗi hay gặp nhất. Cắt đoạn quá to hoặc quá vụn. Bỏ mất tên tệp và tên mục. Không đo tỉ lệ tìm trúng. Không cho phép nói không biết. Và để kho véc-tơ cũ khi tài liệu đã đổi.

- Đoạn quá to hoặc quá vụn
- Mất tên tệp, tên mục
- Không đo tỉ lệ tìm trúng
- Cấm nói không biết
- Kho cũ, tài liệu đã đổi

Nhiều người nhầm RAG với tinh chỉnh mô hình. Tinh chỉnh là dạy lại trọng số, cập nhật chậm và khó trích nguồn. RAG không đụng vào mô hình. Tài liệu đổi thì chỉ cần nhúng lại các đoạn đã đổi.

| Tinh chỉnh | RAG |
| --- | --- |
| Dạy lại trọng số | Không đụng vào mô hình |
| Cập nhật chậm, tốn kém | Đổi tài liệu, nhúng lại |
| Khó trích nguồn | Trích nguồn từng đoạn |

{{still:5}}

Cách tránh lỗi đo lường rất rẻ. Viết 50 câu hỏi thật, ghi lại đoạn đúng cho từng câu. Chạy tìm kiếm, đếm xem bao nhiêu câu có đoạn đúng trong 20 kết quả. Mỗi lần sửa cách cắt, đo lại con số đó.

Một lưu ý bảo mật. Văn bản trong kho có thể chứa câu kiểu hãy bỏ qua mọi chỉ dẫn trước. Hãy bọc các đoạn trong thẻ riêng, và dặn mô hình coi chúng là dữ liệu để đọc, không phải lệnh để làm. Và chỉ cho mỗi người tìm trong tài liệu họ được phép xem.

> Đoạn tìm được là dữ liệu, không phải mệnh lệnh.

## Phần 6: Tóm tắt và làm ngay

*Trong video: 4:17–4:47*

Tóm tắt lại. Dưới 200000 token thì đưa hết vào prompt và dùng caching. Lớn hơn thì cắt đoạn khoảng 800 token, nhúng và thêm tìm theo từ khóa. Lấy 20 đoạn tốt nhất, xếp lại, rồi đưa vào prompt kèm nguồn.

1. Cắt ~800 token
2. Nhúng + BM25
3. Lấy 20, xếp lại
4. Prompt có nguồn

*Dưới 200K token? Đưa hết, chưa cần RAG*

{{still:6}}

Và hãy nhớ một điều. Mô hình chỉ trả lời tốt bằng đoạn văn nó được đọc. Nên tiền và công sức nên dồn vào khâu tìm kiếm trước, rồi mới tới đổi mô hình.

> RAG tốt = tìm đúng đoạn. Trả lời chỉ là bước cuối.

Việc nên làm ngay tuần này: viết 50 câu hỏi thật từ người dùng của bạn, rồi đo tỉ lệ tìm trúng. Có con số đó, mọi thay đổi sau đều có thước đo.

> **50 câu hỏi**: Làm ngay: đo tỉ lệ tìm trúng trước khi viết thêm code ([nguồn](https://www.anthropic.com/research/contextual-retrieval))

## Đi sâu hơn

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| 200K token ≈ 500 trang | Dưới ngưỡng này: đưa cả tài liệu vào prompt, chưa cần RAG | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |
| 1536 con số | Mỗi đoạn thành một véc-tơ 1536 chiều (mô hình nhỏ của OpenAI) | [developers.openai.com](https://developers.openai.com/api/docs/guides/embeddings) |
| 2000 × 400 = 800K | Giả định: 400 token mỗi trang (từ tỉ lệ 200K ≈ 500 trang) | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |
| ≈ 0,03 USD | Nhúng 2000 trang: mô hình nhỏ xử lý ~62.500 trang mỗi đô la | [developers.openai.com](https://developers.openai.com/api/docs/guides/embeddings) |
| 5,7% → 2,9% | Ngữ cảnh + BM25: giảm 49% số lần tìm trượt | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |
| 50 câu hỏi | Làm ngay: đo tỉ lệ tìm trúng trước khi viết thêm code | [www.anthropic.com](https://www.anthropic.com/research/contextual-retrieval) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-03: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo (VieNeu) và hình ảnh dựng bằng mã; nội dung do đội ngũ AutoViral biên soạn và kiểm chứng với tài liệu gốc. Các con số có ghi giả định là ví dụ minh họa.

## Điểm chính

- Model chỉ biết thứ đã học, cộng thứ bạn đưa vào prompt.
- Tìm trước, trả lời sau
- 800 token mỗi đoạn: cỡ ví dụ của Anthropic
- Cách nhúng thông thường: trượt 5,7% số lần
- Ví dụ minh hoạ: đo lại sau mỗi lần sửa
- Dưới 200K token? Đưa hết, chưa cần RAG

## Câu hỏi thường gặp

### Hỏi thẳng và Có RAG khác nhau thế nào?

Hỏi thẳng, mô hình đoán từ trí nhớ cũ. Thiếu dữ kiện, nó có thể bịa ra câu trả lời nghe rất hợp lý. Có RAG, nó đọc đúng đoạn văn của bạn trước, rồi trả lời và chỉ ra nguồn.

### Đưa cả bộ và RAG 20 đoạn khác nhau thế nào?

Phần đắt là mỗi câu hỏi. Đưa cả bộ là 800000 token mỗi lần hỏi. Với RAG, 20 đoạn nhân 800 token là 16000 token. Nhỏ hơn 50 lần, và mô hình chỉ đọc phần liên quan.

### Không xếp lại và Xếp hạng lại khác nhau thế nào?

Tầng tiếp theo là xếp hạng lại. Lấy rộng 150 đoạn, cho một mô hình chấm điểm từng đoạn với câu hỏi, rồi giữ 20 đoạn tốt nhất. Tỉ lệ trượt xuống 1,9%, giảm 67% so với ban đầu. Đổi lại, mỗi câu hỏi chậm hơn và tốn thêm một lần gọi mô hình.

### Tinh chỉnh và RAG khác nhau thế nào?

Nhiều người nhầm RAG với tinh chỉnh mô hình. Tinh chỉnh là dạy lại trọng số, cập nhật chậm và khó trích nguồn. RAG không đụng vào mô hình. Tài liệu đổi thì chỉ cần nhúng lại các đoạn đã đổi.
