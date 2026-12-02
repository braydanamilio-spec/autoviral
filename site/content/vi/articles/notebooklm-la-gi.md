---
id: notebooklm-guide
title: NotebookLM là gì? Cách dùng để học từ tài liệu của bạn
description: NotebookLM (nay là Gemini Notebook) là gì và dùng thế nào: tải PDF làm nguồn, hỏi đáp có trích dẫn, kiểm tra câu trả lời và những giới hạn cần biết.
date: 2026-12-05
publish_at: 2026-12-05T01:00
order: 103
category: workflows
tags: NotebookLM|Gemini Notebook|Đọc tài liệu
tagkeys: notebooklm|research|study
flow: Chọn nguồn>Tải lên>Hỏi có trích dẫn>Đối chiếu nguồn>Tạo ghi chú
glance: Điểm mạnh=Trả lời dựa trên nguồn của bạn|Đầu vào=PDF, tài liệu, trang web|Lưu ý=Vẫn có thể sai, cần đối chiếu
anchors: NotebookLM là gì|NotebookLM|Gemini Notebook|công cụ đọc tài liệu bằng AI
sources: Google - NotebookLM is now Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google - NotebookLM adds Deep Research and more source types|https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-deep-research-file-types/;;Google - AI plans|https://aistudio.google.com/docs/google-ai-plans
related: rag, context, hallucination, ai-tools-for-students
level: Người mới
verified: 2026-12-02
value: A source-hygiene checklist and three copy-paste audit prompts that force quote-level verification of every citation, plus a decision rule for chat vs source notebook vs custom RAG.
---

Trang có một thư mục đầy PDF: bài báo khoa học, biên bản, vài chương sách quét lại. Cô cần trả lời một câu hỏi đơn giản, "các nguồn này có đồng ý với nhau về điều X không?", nhưng đọc hết thì mất cả tuần. Một người bạn chỉ cô một công cụ cho phép tải cả thư mục lên, rồi hỏi bằng ngôn ngữ thường và nhận câu trả lời kèm chú thích trỏ đúng về đoạn gốc. Thay vì tin ngay, cô bấm vào từng chú thích để xem đoạn nguồn. Đó là cách dùng đúng của công cụ này.

Nếu bạn đang hỏi **NotebookLM là gì**, đây là câu trả lời ngắn: một công cụ nghiên cứu và học tập của Google, trả lời câu hỏi dựa trên những nguồn do chính bạn cung cấp. Theo thông báo ngày 16 tháng 7 năm 2026, Google đổi tên sản phẩm thành **Gemini Notebook** và cho biết đây vẫn là cùng một sản phẩm. Bài này giải thích nó làm gì, cách dùng từng bước, cách kiểm tra câu trả lời và những giới hạn cần biết. Tính năng và hạn mức thay đổi theo thời gian, nên hãy xem trang chính thức của Google cho thông tin mới nhất.

## NotebookLM là gì và vì sao nó khác một chatbot thông thường

Một trợ lý chat thông thường trả lời dựa trên những gì nó đã học khi huấn luyện, cộng với nội dung bạn dán vào cuộc trò chuyện. Còn NotebookLM xây quanh ý tưởng "sổ tay" (notebook): bạn tạo một sổ tay, thêm nguồn vào đó, và các câu trả lời được tạo từ chính những nguồn này. Câu trả lời thường kèm trích dẫn để bạn xem lại đoạn gốc.

Ý tưởng này gần với kỹ thuật mà giới kỹ thuật gọi là RAG: tìm đoạn liên quan trong tài liệu rồi để mô hình dựa vào đó để trả lời. Nếu muốn hiểu nền tảng, hãy đọc bài [RAG cho người mới](@guide:rag). Điều quan trọng với bạn: công cụ này hữu ích nhất khi bạn muốn câu trả lời bám vào tài liệu cụ thể của mình, thay vì kiến thức chung chung.

Theo thông báo của Google, ngoài việc đổi tên, sản phẩm được tích hợp sâu hơn với ứng dụng Gemini và có thêm một "máy tính đám mây an toàn" để viết và chạy mã phân tích dữ liệu dựa trên nguồn của bạn. Tính năng chạy mã được nói là có sẵn cho một số gói cao cấp và khách hàng doanh nghiệp, và đang triển khai dần, nên bạn đừng giả định mình đã có nó.

## Bạn có thể đưa những gì vào làm nguồn

Các loại nguồn được hỗ trợ đã mở rộng dần. Dựa trên thông báo của Google và các trang hướng dẫn, các nguồn phổ biến gồm PDF, Google Docs, Google Slides, trang web, video YouTube công khai có phụ đề hoặc bản ghi lời, tệp âm thanh và văn bản dán trực tiếp. Google cũng đã thông báo thêm các loại như tệp Word và Google Sheets. Danh sách và giới hạn kích thước có thể thay đổi, vì vậy hãy kiểm tra trang trợ giúp hiện hành trước khi tải một bộ tài liệu lớn.

Vài lưu ý thực tế:

- Trang web có tường phí thường không thêm được trực tiếp. Bạn có thể lưu trang thành PDF nếu bạn có quyền truy cập và được phép dùng nội dung đó.
- Video YouTube cần có phụ đề hoặc bản ghi lời để công cụ đọc được nội dung.
- Số nguồn tối đa trên mỗi sổ tay và dung lượng mỗi nguồn có giới hạn, và giới hạn khác nhau theo gói. Bài không nêu con số vì các trang bên thứ ba mâu thuẫn nhau, hãy xem trang trợ giúp chính thức của Google.

## Dùng từng bước: từ chồng PDF đến câu trả lời có nguồn

1. **Xác định câu hỏi**: viết ra một đến ba câu hỏi bạn thật sự cần trả lời, thay vì tải lên rồi "xem nó nói gì".
2. **Tạo sổ tay và thêm nguồn**: chỉ thêm tài liệu liên quan. Nguồn lạc đề làm câu trả lời nhiễu hơn.
3. **Đặt tên nguồn dễ nhớ**: khi có nhiều nguồn, tên rõ ràng giúp bạn kiểm tra trích dẫn nhanh hơn.
4. **Hỏi cụ thể**: ví dụ "Theo nguồn A và B, định nghĩa X khác nhau ở điểm nào?" thay vì "Tóm tắt tất cả".
5. **Bấm vào từng trích dẫn**: đọc đoạn gốc và xác nhận nó thật sự nói điều công cụ khẳng định.
6. **Lưu kết quả có giá trị**: ghi lại ghi chú, nhưng hãy viết lại bằng lời của bạn trước khi dùng vào bài viết hay báo cáo.

### Những cách hỏi hiệu quả

- "Liệt kê các luận điểm chính của từng nguồn dưới dạng bảng, mỗi luận điểm kèm trích dẫn."
- "Điểm nào các nguồn mâu thuẫn nhau?"
- "Những câu hỏi còn bỏ ngỏ sau khi đọc các nguồn này là gì?"
- "Giải thích khái niệm Y cho người chưa biết, chỉ dùng thông tin từ nguồn."

Nếu bạn muốn nâng cao kỹ năng đặt câu hỏi, hãy đọc [hướng dẫn viết prompt](@guide:prompt-engineering-guide). Cách hỏi rõ ràng quan trọng gần như ở mọi công cụ.

## Các tính năng đầu ra thường được nhắc đến

Ngoài hỏi đáp, công cụ này còn có các dạng đầu ra khác để ôn tập hoặc trình bày lại nguồn, chẳng hạn bản tóm tắt dạng âm thanh giống như một cuộc trò chuyện giữa hai người dẫn. Các tính năng như vậy có thể thay đổi, có thể phụ thuộc vào gói và ngôn ngữ, và nội dung do AI tạo vẫn có thể chứa sai sót. Hãy dùng chúng như cách mở đầu để làm quen với tài liệu, không phải bản thay thế nguồn gốc.

## Cách kiểm tra câu trả lời

Trích dẫn giúp bạn kiểm tra, nhưng không bảo đảm mọi thứ đúng. Hãy tạo thói quen:

- **Đọc đoạn gốc**: một câu trả lời có trích dẫn vẫn có thể diễn giải lệch đoạn đó.
- **Hỏi ngược**: "Có đoạn nào trong nguồn phản bác điều này không?"
- **Kiểm tra khoảng trống**: nếu nguồn không đề cập, công cụ nên nói là không có. Nếu nó vẫn "trả lời", hãy nghi ngờ.
- **Đối chiếu số liệu và tên riêng** với tài liệu gốc.

Bản chất của mọi mô hình ngôn ngữ là có thể sai, ngay cả khi có nguồn. Bài [AI bịa thông tin](@guide:hallucination) giải thích các kiểu sai thường gặp. Và với tài liệu dài, việc mô hình chỉ xử lý được một lượng nội dung nhất định cùng lúc cũng là lý do bạn nên hiểu về [cửa sổ ngữ cảnh](@guide:context).

## Giới hạn và quyền riêng tư

- **Giới hạn gói**: số nguồn, dung lượng và lượt dùng tính năng nâng cao khác nhau giữa gói miễn phí và trả phí. Xem trang chính thức của Google.
- **Chất lượng nguồn**: tài liệu quét mờ, bố cục lộn xộn hoặc thiếu trang sẽ cho kết quả kém.
- **Dữ liệu nhạy cảm**: trước khi tải tài liệu nội bộ, hợp đồng hay thông tin cá nhân, hãy đọc chính sách dữ liệu của Google và hỏi người phụ trách nếu đó là tài liệu của tổ chức. Đọc thêm trong bài [dùng AI an toàn](@guide:safety).
- **Không thay thế chuyên gia**: với nội dung y tế, pháp lý, tài chính, hãy xem kết quả chỉ là tham khảo và đối chiếu với chuyên gia.

Nếu bạn là sinh viên, bài [công cụ AI cho sinh viên](@guide:ai-tools-for-students) bổ sung ranh giới giữa dùng AI để hiểu bài và để làm bài thay.

Thông tin gốc nằm ở [thông báo đổi tên của Google](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), bài về [Deep Research và các loại nguồn mới](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-deep-research-file-types/) và trang [các gói Google AI](https://aistudio.google.com/docs/google-ai-plans).

## Đi sâu hơn: quy trình kiểm toán một sổ tay nguồn

Câu trả lời có chú thích chỉ đáng tin khi nguồn đúng và bạn thật sự mở chú thích ra. Đây là cách làm của người dùng cẩn thận.

**Khung chọn công cụ:**

- Một vài tài liệu, hỏi nhanh một lần: dán thẳng vào trợ lý chat là đủ.
- Nhiều tài liệu, cần quay lại nhiều lần và cần chú thích về đoạn gốc: dùng sổ tay nguồn như NotebookLM (nay là Gemini Notebook).
- Hàng nghìn tài liệu, cần tích hợp vào ứng dụng hoặc kiểm soát cách tìm kiếm: cần một hệ thống RAG tự xây, xem bài [RAG cho người mới](@guide:rag).

**Chuẩn bị nguồn (làm trước khi hỏi):**

1. Mở từng PDF, kiểm tra chữ có chọn được không. PDF quét ảnh mờ thường cho kết quả kém.
2. Đặt tên theo mẫu `Tác giả_Năm_Chủ đề` để đọc chú thích nhanh.
3. Loại bản trùng và bản cũ. Hai phiên bản của cùng tài liệu dễ tạo mâu thuẫn giả.
4. Ghi chú nơi mỗi nguồn đến từ đâu, để sau này truy lại.

**Ba prompt kiểm toán (sao chép):**

```text
1. Chỉ dựa vào nguồn, liệt kê 5 khẳng định chính kèm tên nguồn và đoạn trích nguyên văn.
2. Có khẳng định nào trong câu trả lời trên KHÔNG có trong nguồn nào? Nếu có, nêu rõ.
3. Điểm nào các nguồn mâu thuẫn nhau? Với mỗi điểm, nêu từng nguồn nói gì.
```

Sau đó mở đoạn trích và đối chiếu nguyên văn. Nếu đoạn trích không nói điều công cụ khẳng định, ghi lại và xem đó là lỗi cần sửa trước khi dùng.

**Lỗi thường gặp:** tải cả thư mục lẫn lộn chủ đề nên câu trả lời bị nhiễu; hỏi quá chung ("tóm tắt tất cả"); tin tóm tắt âm thanh hoặc ghi chú tự động như nguồn gốc; không ghi lại ngày truy cập và phiên bản tài liệu. Về giới hạn kích thước và số nguồn, Google không cho con số cố định trong các trang mình đã đọc nên bài không nêu, hãy xem trang trợ giúp hiện hành.

**Khi nào lời khuyên này không áp dụng:** nếu tài liệu có thông tin nhạy cảm mà tổ chức chưa cho phép đưa lên dịch vụ ngoài, hoặc bạn cần độ chính xác tuyệt đối về pháp lý, y tế hay tài chính, đừng chỉ dựa vào công cụ này, hãy đối chiếu với chuyên gia và bản gốc.

**Việc nên làm tiếp theo:** tải [danh sách kiểm tra chống AI bịa thông tin](@res:hallucination) và dùng nó mỗi lần bạn kiểm tra một câu trả lời từ tài liệu của mình.

## Tóm tắt nhanh

- NotebookLM (nay là Gemini Notebook từ tháng 7 năm 2026) trả lời dựa trên nguồn bạn tải lên và thường kèm trích dẫn.
- Chỉ thêm nguồn liên quan và hỏi cụ thể để câu trả lời sát hơn.
- Luôn bấm vào trích dẫn và đọc đoạn gốc, vì có trích dẫn không đồng nghĩa mọi thứ đều đúng.
- Giới hạn và tính năng khác nhau theo gói và thay đổi theo thời gian, hãy xem trang Google.
- Cẩn thận với tài liệu nhạy cảm và đừng dùng thay lời khuyên chuyên môn.

## Câu hỏi thường gặp

### NotebookLM là gì?

NotebookLM là công cụ nghiên cứu và học tập của Google, cho phép bạn tải tài liệu làm nguồn rồi hỏi đáp, nhận câu trả lời dựa trên chính những nguồn đó, thường kèm trích dẫn. Từ tháng 7 năm 2026 Google gọi nó là Gemini Notebook.

### NotebookLM và Gemini Notebook có phải là một không?

Có. Google thông báo đổi tên NotebookLM thành Gemini Notebook và nói đây là cùng một sản phẩm. Tên và biểu tượng mới được triển khai dần, nên bạn có thể vẫn thấy tên cũ ở một số nơi.

### NotebookLM có miễn phí không?

Có gói miễn phí, và các gói trả phí cho giới hạn cao hơn. Hạn mức và tính năng thay đổi theo thời gian, vì vậy hãy xem thông tin gói trên trang chính thức của Google thay vì dựa vào các con số cũ.

### NotebookLM có bịa thông tin không?

Vẫn có thể. Việc trả lời dựa trên nguồn và đưa trích dẫn giúp giảm rủi ro và giúp bạn kiểm tra, nhưng công cụ vẫn có thể diễn giải sai hoặc bỏ sót. Hãy đọc đoạn gốc trước khi dùng thông tin quan trọng.

### Có thể dùng NotebookLM với tài liệu tiếng Việt không?

Nhiều người dùng tài liệu tiếng Việt cho các việc thường ngày, nhưng chất lượng và hỗ trợ ngôn ngữ của từng tính năng có thể khác nhau. Hãy thử với một tài liệu nhỏ trước và xem trang trợ giúp của Google về ngôn ngữ được hỗ trợ.
