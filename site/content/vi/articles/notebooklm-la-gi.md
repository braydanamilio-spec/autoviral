---
id: notebooklm-guide
title: NotebookLM là gì? Cách dùng để học từ tài liệu của bạn
description: Hướng dẫn NotebookLM cho người mới: thêm PDF và ghi chú làm nguồn, hỏi đáp có trích dẫn, tạo tài liệu ôn tập và tự kiểm tra câu trả lời.
date: 2026-12-07
publish_at: 2026-12-07T01:00
order: 103
category: workflows
tags: NotebookLM|Gemini Notebook|Đọc tài liệu
tagkeys: notebooklm|research|study
flow: Gom nguồn>Tải lên một sổ tay>Hỏi có trích dẫn>Tạo tài liệu học>Kiểm tra trích dẫn
glance: Hợp nhất với=Câu hỏi về tệp của chính bạn|Tính năng chính=Trích dẫn ngay trong câu trả lời|Lưu ý=Kiểm tra từng trích dẫn
anchors: NotebookLM là gì|NotebookLM|Gemini Notebook|công cụ đọc tài liệu bằng AI
sources: NotebookLM Help|https://support.google.com/notebooklm/answer/16164461;;Google: NotebookLM is now Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM now Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Người mới
value: Mẫu sổ cái khẳng định và danh sách lỗi lệch trích dẫn giúp kiểm chứng được câu trả lời dựa trên nguồn, thay vì chỉ có trích dẫn cho có.
format: story-case
opening: definition-contrast
verified: 2026-12-02
---

NotebookLM không phải là một chatbot biết mọi thứ. Nó là một người đọc chỉ biết đúng những gì bạn đưa cho nó. Sự khác biệt đó quyết định bạn nên dùng nó thế nào, tin nó đến đâu và lỗi nào vẫn có thể xảy ra. Bài hướng dẫn **NotebookLM là gì** và cách dùng này được xây quanh một tình huống minh họa cho thấy cả ba điều đó.

Trước hết là chuyện tên gọi. Tháng 7 năm 2026, Google thông báo NotebookLM nay có tên là Gemini Notebook. Các bài viết, video cũ và một số trang trợ giúp vẫn dùng tên NotebookLM, và bài này dùng cả hai tên cho cùng một dòng sản phẩm.

## NotebookLM là gì, và không phải là gì

[Trang trợ giúp](https://support.google.com/notebooklm/answer/16164461) của Google mô tả việc thêm nguồn như PDF, trang web, video YouTube, tệp âm thanh, Google Docs và Google Slides vào một sổ tay, rồi nhận câu trả lời trong khung chat dựa trên các nguồn đó, kèm trích dẫn ngay trong câu trả lời. Vậy nó là một sổ tay dựa trên nguồn, không phải một trợ lý đa năng tình cờ nhận được tệp tải lên.

Việc đổi tên được nêu trong chính bài viết của Google, [NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), và trong một [bản tin Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) cho biết các sổ tay và liên kết đã chia sẻ vẫn hoạt động. Menu, gói và phạm vi cung cấp khác nhau theo tài khoản và khu vực, nên hãy coi mọi danh sách bước, kể cả của chúng tôi, là khuôn mẫu và làm theo những gì màn hình của bạn hiển thị.

Cơ chế bên dưới là truy xuất: tìm đoạn liên quan trong tệp của bạn rồi trả lời từ đó. Bài [RAG cho người mới](@guide:rag) giải thích ý tưởng này, còn bài [cửa sổ ngữ cảnh](@guide:context) giải thích vì sao mô hình không thể đọc một lượng chữ vô hạn trong một lần.

## Tình huống minh họa: mười hai tệp PDF cho một bài tổng quan tài liệu

Đây là tình huống minh họa, không phải báo cáo về một lần thử thật. Một sinh viên có mười hai tệp cho phần tổng quan tài liệu: ba bài báo khoa học, một báo cáo chính sách, slide bài giảng và vài tài liệu phát tay được quét lại. Cô mới đọc hai tệp. Một chatbot thông thường không nhìn thấy các tệp này, còn lật lại mười tệp kia chỉ để tìm một con số nhớ mang máng thì rất chậm.

Diễn biến theo dòng thời gian:

```text
1. Tạo một sổ tay chỉ cho bài tổng quan này. Thêm mười hai tệp. Đổi tên cho dễ nhớ ("Smith 2023 khảo sát", không để "scan_0034").
2. Hỏi rộng:  "Các nguồn này đưa ra những luận điểm chính nào, và chúng bất đồng ở đâu?"
3. Kết quả:   bốn chủ đề, mỗi chủ đề có trích dẫn.
4. Bấm vào trích dẫn của chủ đề 2. Đoạn gốc lại mô tả một quan điểm NGƯỢC LẠI.
   -> câu trả lời đã nói quá mức về sự đồng thuận.
5. Hỏi lại:   "Viết lại chủ đề 2 chỉ từ các nguồn ủng hộ nó, và liệt kê các nguồn lập luận ngược lại."
6. Hỏi:       "Mỗi nguồn định nghĩa <thuật ngữ chính> thế nào? Trích nguyên văn."
   -> hai tác giả dùng thuật ngữ đó theo nghĩa khác nhau. Điều này trở thành một đoạn trong bài tổng quan.
7. Cô tự viết phần phân tích và trích dẫn công trình gốc. Công cụ chỉ cho cô biết cần đọc ở đâu; nó không viết bài thay cô.
```

## Tình huống này cho thấy gì

Có ba điều áp dụng được cho việc của bạn.

**Câu trả lời đầu tiên là tấm bản đồ, chưa phải kết luận.** Bước 4 là toàn bộ bài học: một trích dẫn nằm cạnh một câu không chứng minh được câu đó. Hãy coi câu trả lời đầu là danh sách những chỗ cần đọc.

**Thu hẹp câu hỏi hiệu quả hơn hỏi lại.** Bước 5 đổi chỉ dẫn, không chỉ đổi cách diễn đạt. Yêu cầu nêu các nguồn phản bác buộc công cụ phải cho thấy những gì nó đã bỏ qua. Prompt tìm bằng chứng tốt trông như sau:

- "Liệt kê mọi khẳng định về X, kèm nguồn của từng khẳng định."
- "So sánh cách nguồn A và nguồn B định nghĩa Y. Trích nguyên văn."
- "Tài liệu này nói gì về Z? Nếu không nói, hãy cho tôi biết là không có."

Câu cuối quan trọng nhất. Công cụ dựa trên nguồn làm giảm nguy cơ bịa thông tin, nhưng không xóa được nó. Để viết yêu cầu sắc hơn, xem [hướng dẫn viết prompt](@guide:prompt-engineering-guide).

**Tài liệu do công cụ tạo ra chỉ là bản nháp.** Trang trợ giúp liệt kê các loại đầu ra như hướng dẫn học, bản tóm lược, Audio Overview và sơ đồ tư duy, còn các trang liên quan nói về thẻ ghi nhớ và câu hỏi trắc nghiệm. Phạm vi cung cấp thay đổi, nên hãy xem các lựa chọn ngay trong sổ tay của bạn.

| Đầu ra | Cần kiểm tra trước khi tin |
| --- | --- |
| Hướng dẫn học | Ý bị thiếu hoặc bị bóp méo |
| Thẻ ghi nhớ và câu hỏi trắc nghiệm | Câu hỏi sai hoặc mơ hồ |
| Tóm tắt âm thanh | Lời tóm tắt nói có thể làm mờ sắc thái |
| Bản tóm lược hoặc báo cáo | Trích dẫn và ngày tháng |
| Sơ đồ tư duy | Các mối nối giữa ý có thật không |

## Chỗ tình huống này có thể đã đi sai

Nếu một trong các điều sau xảy ra với cô sinh viên, cùng quy trình đó sẽ hỏng mà không báo hiệu.

- Nguồn thiếu, cũ hoặc sai thì câu trả lời cũng thiếu, cũ hoặc sai. Công cụ không thể biết đã có ấn bản mới hơn.
- Tài liệu quét có nhiều cột, bảng hoặc chú thích cuối trang có thể bị trích xuất lỗi. Hãy đối chiếu thử một bảng với bản PDF.
- Tài liệu mật hoặc có thông tin cá nhân cần kiểm tra chính sách trước. Đọc điều khoản của Google và quy định của tổ chức, và xem bài [dùng AI an toàn](@guide:safety).
- Bài tập ở trường có quy định riêng. Hãy theo chính sách của trường; bài [công cụ AI cho sinh viên](@guide:ai-tools-for-students) có nói về điều này.

Để tìm công cụ thay thế hoặc dùng kèm miễn phí, xem [các công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools). Nếu chạm giới hạn về số nguồn hoặc dung lượng tệp, hãy xem trang trợ giúp hiện hành của Google, vì giới hạn và tính năng của gói có thay đổi.

## Đi sâu hơn: sổ cái khẳng định và hiện tượng lệch trích dẫn

Đừng bao giờ chép thẳng kết quả của công cụ vào bài. Hãy ghi lại từng khẳng định bạn thật sự dùng.

```text
| Khẳng định (lời của tôi) | Tệp nguồn | Trang / mục | Đã mở đoạn gốc kiểm tra? | Ghi chú |
| ------------------------ | --------- | ----------- | ------------------------ | ------- |
| <khẳng định>             | <tệp>     | <tr. 12>    | có / chưa                |         |
```

Một prompt để điền sổ cái:

```text
Liệt kê năm khẳng định quan trọng nhất về <chủ đề>. Với mỗi khẳng định ghi: nội dung trong một câu,
tên nguồn và câu nguyên văn làm bằng chứng. Nếu không có bằng chứng trực tiếp thì ghi "không có bằng chứng trực tiếp".
```

Lỗi cần canh là **lệch trích dẫn**: đoạn được trích nằm gần khẳng định nhưng không chứng minh khẳng định. Hãy đọc cả câu, đừng chỉ nhìn số trang. Truy xuất cũng có điểm mù: nếu đoạn đúng không bao giờ được lấy ra, câu trả lời có thể bỏ sót mà không báo, nên hãy yêu cầu sổ tay liệt kê những gì nó không tìm thấy.

Công cụ nào hợp với hoàn cảnh nào:

| Hoàn cảnh | Lựa chọn hợp nhất | Đánh đổi |
| --- | --- | --- |
| Nhiều tệp, cần câu trả lời có trích dẫn | Sổ tay dựa trên nguồn | Xem giới hạn nguồn hiện hành của gói |
| Một tài liệu ngắn | Dán vào trợ lý nào cũng được | Nhanh, nhưng không có giao diện trích dẫn |
| Dữ kiện nằm ngoài tệp của bạn | Trợ lý đa năng kèm kiểm tra trên web | Nguy cơ bịa chi tiết cao hơn |
| Tài liệu mật | Chưa dùng cái nào cho đến khi kiểm tra chính sách | Ẩn danh hoặc bỏ qua |

**Khi nào lời khuyên này không áp dụng.** Nếu nguồn của bạn rất ít, hoặc bạn cần một câu trả lời không nằm trong nguồn, sổ tay chỉ thêm rườm rà. Sổ cái cũng thừa cho việc đọc thông thường; hãy dùng nó khi bạn sẽ trích, dẫn nguồn hoặc ra quyết định dựa trên kết quả.

Trước khi dựa vào bất kỳ câu trả lời nào, hãy dùng [checklist chống AI bịa thông tin](@res:hallucination), một quy trình đơn giản để bắt những câu nói chắc nịch nhưng sai.

## Những điều cần nhớ

- NotebookLM, nay gọi là Gemini Notebook, trả lời từ các nguồn bạn thêm vào và hiển thị trích dẫn ngay trong câu trả lời.
- Mỗi chủ đề một sổ tay cho câu trả lời rõ hơn một đống tệp trộn lẫn.
- Hãy hỏi bằng chứng và hỏi cả những gì còn thiếu, rồi tự mở các trích dẫn.
- Hướng dẫn học, câu hỏi trắc nghiệm và tóm tắt âm thanh là bản nháp cần kiểm tra, không phải dữ kiện hoàn chỉnh.
- Giới hạn, tính năng và tên gọi thay đổi, nên hãy lấy trang trợ giúp hiện hành của Google làm chuẩn.

## Câu hỏi thường gặp

### NotebookLM dùng để làm gì?

NotebookLM dùng để hỏi đáp, tóm tắt và sắp xếp tài liệu của chính bạn, như PDF, trang web và ghi chú. Câu trả lời lấy từ nguồn của bạn và có trích dẫn. Sinh viên, nhà nghiên cứu và người đi làm dùng nó để nắm nhanh một khối lượng tài liệu lớn.

### NotebookLM và Gemini Notebook có phải là một không?

Tháng 7 năm 2026, Google thông báo NotebookLM nay có tên là Gemini Notebook. Theo Google, các sổ tay và liên kết hiện có vẫn hoạt động, và một số trang trợ giúp và bài hướng dẫn vẫn dùng tên cũ. Hãy xem trang hiện hành của Google để biết chi tiết cho tài khoản của bạn.

### NotebookLM có miễn phí không?

Phạm vi cung cấp và giới hạn phụ thuộc loại tài khoản Google của bạn và thay đổi theo thời gian, nên chúng tôi không nêu con số nào ở đây. Hãy xem trang trợ giúp hiện hành của Google và thông tin gói của tài khoản để biết những gì được bao gồm.

### NotebookLM có mắc lỗi không?

Có. Dựa trên nguồn làm giảm câu trả lời bịa nhưng không loại bỏ được việc đọc sai, thiếu ngữ cảnh hay lỗi do văn bản trích xuất kém. Hãy mở trích dẫn và so với tài liệu gốc.

### Tôi có tải lên được tài liệu riêng tư hoặc mật không?

Chỉ khi bạn có quyền chia sẻ chúng và đã đọc điều khoản quyền riêng tư của sản phẩm cùng chính sách của tổ chức. Nếu không chắc, đừng tải tệp lên. Hãy dùng tài liệu công khai hoặc đã ẩn danh trong lúc làm quen công cụ.
