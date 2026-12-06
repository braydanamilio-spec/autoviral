---
id: notebooklm-guide
title: NotebookLM là gì? Cách dùng để học từ tài liệu của bạn
description: NotebookLM (nay là Gemini Notebook) là gì và dùng thế nào: tải PDF làm nguồn, hỏi đáp có trích dẫn, kiểm tra câu trả lời và những giới hạn cần biết.
date: 2026-12-07
publish_at: 2026-12-07T01:00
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
value: Mẫu sổ cái khẳng định và danh sách lỗi lệch trích dẫn giúp kiểm chứng được câu trả lời dựa trên nguồn, thay vì chỉ có trích dẫn cho có.
format: story-case
opening: definition-contrast
verified: 2026-12-02
---

NotebookLM không phải là một chatbot biết mọi thứ. Nó là một người đọc chỉ biết đúng những gì bạn đưa cho nó. Sự khác biệt đó quyết định bạn nên dùng nó thế nào, tin nó đến đâu và lỗi nào vẫn có thể xảy ra. Bài này trả lời câu hỏi **NotebookLM là gì** qua một tình huống minh họa, rồi phân tích từng bước của tình huống đó.

Về tên gọi: theo thông báo vào tháng 7 năm 2026, Google đổi NotebookLM thành **Gemini Notebook** và cho biết đây vẫn là cùng một sản phẩm. Nhiều bài viết, video và trang trợ giúp vẫn dùng tên cũ, nên bài này dùng cả hai tên. Tính năng và hạn mức thay đổi theo thời gian, hãy xem trang chính thức của Google cho thông tin mới nhất.

## NotebookLM là gì, và không phải là gì

Một trợ lý chat thông thường trả lời dựa trên những gì nó đã học khi huấn luyện, cộng với nội dung bạn dán vào cuộc trò chuyện. NotebookLM được xây dựng quanh ý tưởng "sổ tay": bạn tạo một sổ tay, thêm nguồn vào đó, và câu trả lời được tạo từ chính những nguồn này, thường kèm trích dẫn để bạn mở lại đoạn gốc.

Kỹ thuật bên dưới gần với thứ mà giới kỹ thuật gọi là RAG: tìm đoạn liên quan trong tài liệu rồi để mô hình dựa vào đó trả lời. Nếu muốn hiểu nền tảng, hãy đọc bài [RAG cho người mới](@guide:rag). Còn bài [cửa sổ ngữ cảnh](@guide:context) giải thích vì sao mô hình không thể đọc một lượng chữ vô hạn trong một lần.

Theo thông báo của Google, ngoài việc đổi tên, sản phẩm được tích hợp sâu hơn với ứng dụng Gemini và có thêm một "máy tính đám mây an toàn" để viết và chạy mã phân tích dữ liệu từ nguồn của bạn. Theo Google, tính năng chạy mã chỉ có ở một số gói cao cấp và cho khách hàng doanh nghiệp, và đang được triển khai dần, nên đừng mặc định là bạn đã có.

Các loại nguồn được hỗ trợ đã mở rộng dần: PDF, Google Docs, Google Slides, trang web, video YouTube công khai có phụ đề, tệp âm thanh và văn bản dán trực tiếp, và Google cũng đã thông báo thêm vài loại tệp khác. Số nguồn tối đa mỗi sổ tay và dung lượng mỗi nguồn khác nhau theo gói. Chúng tôi không nêu con số vì các trang bên thứ ba đưa số liệu mâu thuẫn nhau; hãy xem trang trợ giúp hiện hành.

## Tình huống minh họa: mười hai tệp PDF cho một bài tổng quan

Đây là tình huống minh họa do chúng tôi dựng, không phải báo cáo về một lần thử thật. Một sinh viên cao học phải viết phần tổng quan tài liệu cho luận văn. Cô có mười hai tệp: ba bài báo khoa học, một báo cáo chính sách, slide bài giảng và vài tập tài liệu photo rồi quét lại. Cô mới đọc kỹ hai tệp. Lật lại mười tệp còn lại chỉ để tìm một con số nhớ mang máng thì mất cả buổi.

Diễn biến theo từng bước:

```text
1. Tạo MỘT sổ tay riêng cho bài tổng quan này. Thêm mười hai tệp. Đổi tên cho dễ nhớ
   ("Nguyen_2023_khao_sat", không để "scan_0034").
2. Hỏi rộng:  "Các nguồn này đưa ra những luận điểm chính nào, và chúng bất đồng ở đâu?"
3. Kết quả:   bốn nhóm ý, mỗi nhóm có trích dẫn.
4. Bấm vào trích dẫn của nhóm ý thứ 2. Đoạn gốc lại mô tả quan điểm NGƯỢC LẠI.
   -> câu trả lời đã nói quá mức về sự đồng thuận.
5. Hỏi lại:   "Viết lại nhóm ý 2 chỉ từ các nguồn ủng hộ nó, và liệt kê các nguồn
   phản bác."
6. Hỏi:       "Mỗi nguồn định nghĩa thuật ngữ <X> thế nào? Trích nguyên văn."
   -> hai tác giả dùng cùng một thuật ngữ với nghĩa khác nhau. Đó thành một đoạn trong bài.
7. Cô tự viết phần phân tích và trích dẫn công trình gốc. Công cụ chỉ cho biết chỗ cần đọc,
   không viết hộ bài.
```

## Tình huống này cho thấy gì

Có ba điều áp dụng được cho việc của bạn.

**Câu trả lời đầu tiên là tấm bản đồ, chưa phải kết luận.** Bước 4 là bài học chính: một trích dẫn nằm cạnh một câu không chứng minh được câu đó đúng. Hãy coi câu trả lời đầu là danh sách những chỗ cần đọc.

**Thu hẹp câu hỏi hiệu quả hơn hỏi lại.** Bước 5 đổi chỉ dẫn, không chỉ đổi cách diễn đạt. Yêu cầu liệt kê cả nguồn phản bác buộc công cụ phải lộ ra những gì nó đã bỏ qua. Ba kiểu hỏi tìm bằng chứng nên dùng:

- "Liệt kê mọi khẳng định về X, kèm nguồn của từng khẳng định."
- "So sánh cách nguồn A và nguồn B định nghĩa Y. Trích nguyên văn."
- "Tài liệu này nói gì về Z? Nếu không nói, hãy cho tôi biết là không có."

Kiểu thứ ba quan trọng nhất. Trả lời dựa trên nguồn làm giảm nguy cơ bịa, nhưng không xóa được. Để viết yêu cầu rõ và trúng hơn, xem [hướng dẫn viết prompt](@guide:prompt-engineering-guide).

**Tài liệu do công cụ tạo ra chỉ là bản nháp.** Các đầu ra như hướng dẫn học, bản tóm lược, tóm tắt âm thanh hay sơ đồ tư duy có thể thay đổi theo thời gian, nên hãy xem những lựa chọn đang có trong sổ tay của bạn.

| Đầu ra | Cần kiểm tra trước khi tin |
| --- | --- |
| Hướng dẫn học | Ý bị thiếu hoặc bị bóp méo |
| Thẻ ghi nhớ, câu hỏi trắc nghiệm | Câu hỏi sai hoặc mơ hồ |
| Tóm tắt âm thanh | Lời nói trơn tru dễ làm mất sắc thái |
| Bản tóm lược, báo cáo | Trích dẫn và ngày tháng |
| Sơ đồ tư duy | Các mối nối giữa ý có thật không |

## Chỗ tình huống này có thể đã đi sai

Nếu một trong các điều kiện sau xảy ra với cô sinh viên, cùng quy trình đó vẫn có thể hỏng mà không ai hay.

- Nguồn thiếu, cũ hoặc sai thì câu trả lời cũng thiếu, cũ hoặc sai. Công cụ không biết có ấn bản mới hơn.
- Tài liệu quét có nhiều cột, bảng hoặc chú thích cuối trang có thể bị trích xuất lỗi. Hãy đối chiếu một bảng với bản PDF.
- Tài liệu mật hoặc có thông tin cá nhân cần kiểm tra chính sách trước. Đọc điều khoản của Google, quy định của tổ chức và bài [dùng AI an toàn](@guide:safety).
- Bài tập ở trường có quy định riêng. Xem bài [công cụ AI cho sinh viên](@guide:ai-tools-for-students) để biết ranh giới giữa dùng AI để hiểu bài và để làm bài thay.

## Đi sâu hơn: sổ cái khẳng định và hiện tượng lệch trích dẫn

Đừng bao giờ chép thẳng kết quả của công cụ vào bài. Hãy ghi lại từng khẳng định bạn thật sự dùng.

```text
| Khẳng định (lời của tôi) | Tệp nguồn | Trang / mục | Đã mở đoạn gốc kiểm tra? | Ghi chú |
| ------------------------ | --------- | ----------- | ------------------------ | ------- |
| <khẳng định>             | <tệp>     | <tr. 12>    | có / chưa                |         |
```

Một prompt để điền sổ cái:

```text
Liệt kê năm khẳng định quan trọng nhất về <chủ đề>. Với mỗi khẳng định ghi: nội dung
trong một câu, tên nguồn và câu nguyên văn làm bằng chứng. Nếu không có bằng chứng
trực tiếp thì ghi "không có bằng chứng trực tiếp".
```

Lỗi cần canh là **lệch trích dẫn**: đoạn được trích nằm gần khẳng định nhưng không chứng minh khẳng định. Hãy đọc cả câu, đừng chỉ nhìn số trang. Cơ chế tìm kiếm cũng có điểm mù: nếu đoạn đúng không bao giờ được lấy ra, câu trả lời có thể bỏ sót mà không báo, nên hãy yêu cầu sổ tay liệt kê những gì nó không tìm thấy.

Chọn công cụ theo hoàn cảnh:

| Hoàn cảnh | Lựa chọn hợp lý | Đánh đổi |
| --- | --- | --- |
| Một vài tài liệu, hỏi một lần | Dán thẳng vào trợ lý chat | Nhanh, nhưng không có giao diện trích dẫn |
| Nhiều tài liệu, cần quay lại, cần chú thích | Sổ tay nguồn như NotebookLM | Xem giới hạn nguồn của gói hiện tại |
| Hàng nghìn tài liệu, cần tích hợp vào ứng dụng | Hệ thống RAG tự xây | Tốn công dựng và bảo trì |
| Tài liệu nhạy cảm | Chưa dùng công cụ nào cho đến khi kiểm tra chính sách | Ẩn danh hoặc bỏ qua |

**Khi nào lời khuyên này không áp dụng:** nếu nguồn của bạn rất ngắn, hoặc câu trả lời bạn cần không nằm trong nguồn, sổ tay chỉ thêm rườm rà. Sổ cái cũng thừa cho việc đọc giải trí; hãy dùng nó khi bạn sắp trích dẫn, báo cáo hoặc ra quyết định dựa trên kết quả. Với nội dung y tế, pháp lý, tài chính, hãy đối chiếu với chuyên gia và bản gốc.

Thông tin gốc nằm ở [thông báo đổi tên của Google](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), bài về [Deep Research và các loại nguồn mới](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-deep-research-file-types/) và trang [các gói Google AI](https://aistudio.google.com/docs/google-ai-plans). Cách thêm nguồn và các loại đầu ra hiện hành được mô tả ở [trang trợ giúp NotebookLM](https://support.google.com/notebooklm/answer/16164461), còn việc giữ nguyên sổ tay và liên kết đã chia sẻ sau khi đổi tên được nêu ở [bản tin Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html).

Trước khi dựa vào bất kỳ câu trả lời nào, hãy tải [checklist chống AI bịa thông tin](@res:hallucination) và dùng nó mỗi lần bạn kiểm tra một câu trả lời từ tài liệu của mình.

## Những điều cần nhớ

- NotebookLM (từ tháng 7 năm 2026 đổi tên thành Gemini Notebook) trả lời dựa trên nguồn bạn tải lên và thường kèm trích dẫn.
- Mỗi chủ đề một sổ tay sẽ cho câu trả lời rõ hơn là dồn mọi tệp vào một chỗ.
- Hãy hỏi cả bằng chứng lẫn những gì còn thiếu, rồi tự mở từng trích dẫn.
- Hướng dẫn học, câu hỏi và tóm tắt âm thanh là bản nháp cần kiểm tra, không phải sự thật đã xác nhận.
- Giới hạn, tính năng và tên gọi thay đổi, hãy xem trang trợ giúp hiện hành của Google.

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
