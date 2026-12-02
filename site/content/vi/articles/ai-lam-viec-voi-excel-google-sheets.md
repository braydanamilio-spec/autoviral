---
id: ai-for-excel
title: AI làm việc với Excel và Google Sheets: sửa công thức
description: Cách dùng AI làm việc với Excel và Google Sheets: giải thích, sửa lỗi công thức, viết hàm mới và kiểm tra lại kết quả để không tin nhầm câu trả lời sai.
date: 2026-12-16
publish_at: 2026-12-16T01:00
order: 114
category: workflows
tags: Excel|Google Sheets|công thức
tagkeys: excel|google-sheets|formulas
flow: Mô tả bảng và lỗi>Nhờ AI giải thích>Nhận công thức sửa>Thử trên dữ liệu mẫu>Kiểm tra bằng tay
glance: AI giúp=Giải thích và viết công thức|Cần đưa=Cấu trúc bảng, ví dụ, thông báo lỗi|Luôn làm=Thử trên vài dòng và đối chiếu
anchors: AI làm việc với Excel và Google Sheets|AI cho Excel|dùng AI với Excel|AI viết công thức Excel
sources: Microsoft Support: Copilot trong Excel|https://support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel;;Google Docs Editors Help: Gemini trong Google Sheets|https://support.google.com/docs/answer/13447104;;Microsoft Support: Hàm XLOOKUP|https://support.microsoft.com/en-us/excel/functions/xlookup-function
related: prompts, hallucination, ai-for-research-papers, best-free-ai-tools
value: A runnable diagnostic-formula kit for #N/A lookups (hidden spaces, non-breaking spaces, text-vs-number) with a five-row test-table method and a rule for when to stop using AI formulas and use a pivot or helper columns.
level: Người mới
verified: 2026-12-02
---

Cuối tháng, chị Hoa ở phòng kế toán mở bảng theo dõi chi phí và thấy cả một cột đầy chữ #N/A. Công thức tra cứu mà chị chép từ một bảng cũ bỗng không còn tìm ra tên nhà cung cấp. Chị dán công thức vào một chatbot và hỏi: "Tại sao nó lỗi, và sửa giúp mình". Trong vài giây, chị nhận được lời giải thích rõ ràng và một công thức mới.

Chuyện này mô tả khá đúng cách **dùng AI làm việc với Excel và Google Sheets** hiệu quả nhất: AI là người giải thích và gợi ý công thức, còn bạn là người kiểm tra. Bài này đi qua một công thức hỏng cụ thể, từ giải thích lỗi, nhận bản sửa cho đến cách tự kiểm tra hai lần để không tin nhầm một công thức nhìn có vẻ đúng.

## AI giúp được gì với bảng tính

Bảng tính là nơi AI hữu ích vì mỗi câu hỏi thường nhỏ, cụ thể và dễ kiểm tra. Những việc phù hợp:

- Giải thích một công thức dài bằng lời đơn giản.
- Tìm nguyên nhân thông báo lỗi như #N/A, #VALUE!, #REF!.
- Viết công thức mới từ mô tả bằng tiếng Việt.
- Gợi ý cách làm sạch dữ liệu: tách họ tên, chuẩn hóa ngày, xóa khoảng trắng thừa.
- Đề xuất cách tổ chức bảng hoặc biểu đồ phù hợp.

Còn những việc bạn cần cẩn thận: AI không nhìn thấy bảng của bạn nếu bạn không mô tả hoặc dán dữ liệu mẫu, nó có thể dùng hàm không tồn tại trong phiên bản của bạn, và nó có thể viết công thức chạy được nhưng cho kết quả sai logic.

## Hai hướng dùng: chatbot ngoài và AI tích hợp

**Chatbot bên ngoài** (ChatGPT, Claude, Gemini...): bạn mô tả bảng hoặc dán vài dòng dữ liệu mẫu, nhận công thức rồi tự dán vào bảng tính. Cách này linh hoạt, dùng được với mọi phần mềm, và bạn kiểm soát được dữ liệu nào được gửi đi.

**AI tích hợp trong ứng dụng**: [Microsoft mô tả Copilot trong Excel](https://support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel) có thể áp dụng công thức, phân tích dữ liệu, tạo biểu đồ và PivotTable, nhưng có thể không nằm trong gói Microsoft 365 của bạn hoặc bị tổ chức tắt. Nếu bạn không thấy Copilot, hãy hỏi bộ phận CNTT. Google ghi trên [trang trợ giúp](https://support.google.com/docs/answer/13447104) rằng Gemini trong Google Sheets có các tính năng như hàm AI để tạo văn bản, tóm tắt hoặc phân loại dữ liệu ngay trong ô, và tính năng này thuộc Workspace Experiments, có thể không có ở mọi quốc gia hoặc ngôn ngữ. Các tính năng này thay đổi nhanh, hãy xem trang chính thức để biết điều kiện hiện hành.

## Ví dụ: sửa một công thức tra cứu bị lỗi

Công thức của chị Hoa tra tên nhà cung cấp theo mã trong một bảng khác nhưng trả về #N/A. Đây là cách chị làm, theo từng bước.

### Bước 1: Mô tả bảng như đang kể cho đồng nghiệp

Prompt chị viết:

"Tôi dùng Excel. Cột A của sheet Chi_phi chứa mã nhà cung cấp, ví dụ NCC-014. Sheet Danh_muc có cột A là mã, cột B là tên nhà cung cấp, dữ liệu từ dòng 2 đến dòng 500. Công thức ở ô C2 của sheet Chi_phi đang là: [dán công thức]. Nó trả về #N/A ở nhiều dòng dù mã có vẻ giống nhau. Hãy giải thích có thể do nguyên nhân nào, theo thứ tự khả năng, và cách kiểm tra từng nguyên nhân."

Chú ý các chi tiết giúp AI: tên phần mềm, cấu trúc cột, ví dụ giá trị thật, công thức hiện tại và triệu chứng. Đây cũng là nguyên tắc chung của việc viết prompt có ngữ cảnh, được nói kỹ ở bài [viết prompt tốt hơn](@guide:prompts).

### Bước 2: Đọc lời giải thích, đừng dán công thức mới vội

AI liệt kê những nguyên nhân thường gặp, và chị Hoa thử từng cái:

1. **Khoảng trắng thừa** ở đầu hoặc cuối mã. Hai mã nhìn giống nhau nhưng khác nhau với máy.
2. **Một bên là số, một bên là chữ**, ví dụ mã "014" ở một bảng được lưu thành số 14.
3. **Phạm vi tra cứu bị lệch** khi kéo công thức xuống mà quên khóa địa chỉ bằng ký hiệu $.
4. **Kiểu so khớp** không phải khớp chính xác.

Chị dùng một ô thử để kiểm tra độ dài của mã ở hai bảng, và phát hiện bảng cũ có khoảng trắng thừa. Nguyên nhân tìm ra bằng quan sát chứ không phải tin lời AI.

### Bước 3: Nhờ AI viết công thức sửa, kèm ràng buộc phiên bản

"Hãy viết công thức sửa, dùng hàm có trong Excel của tôi. Tôi dùng Excel 2019. Giải thích từng phần của công thức."

Chi tiết phiên bản rất quan trọng. Theo [trang hỗ trợ của Microsoft](https://support.microsoft.com/en-us/excel/functions/xlookup-function), hàm XLOOKUP không có trong Excel 2016 và Excel 2019. Nếu AI gợi ý XLOOKUP mà bạn dùng bản cũ, công thức sẽ không chạy. Khi đó hãy nhờ dùng VLOOKUP hoặc INDEX kết hợp MATCH. Ngoài ra, dấu phân cách giữa các đối số trong công thức có thể là dấu phẩy hoặc dấu chấm phẩy tùy cài đặt vùng và ngôn ngữ của máy bạn. Nếu công thức báo lỗi cú pháp, hãy thử đổi dấu phân cách.

### Bước 4: Thử trên dữ liệu mẫu, đối chiếu bằng tay

Đừng áp dụng ngay cho cả cột năm trăm dòng. Hãy:

1. Sao chép sheet ra một bản thử, hoặc làm trên vài dòng.
2. Chọn năm dòng có tình huống khác nhau: bình thường, mã có khoảng trắng, mã không có trong danh mục.
3. Tự tra tay từng dòng trong danh mục và so với kết quả của công thức.
4. Kiểm tra dòng cuối cùng và dòng trống, vì lỗi hay ẩn ở rìa.
5. Chỉ khi cả năm dòng đúng mới kéo công thức cho toàn cột.

Bước đối chiếu này giúp bạn tránh một rủi ro phổ biến: công thức chạy không báo lỗi nhưng cho kết quả sai. Xem thêm cách kiểm chứng thông tin trong bài [AI bịa thông tin là gì](@guide:hallucination).

## Bảng: nên hỏi gì, nên cung cấp gì

| Mục đích | Hãy cung cấp | Hãy yêu cầu |
| --- | --- | --- |
| Giải thích công thức | Công thức nguyên văn | Giải thích từng phần bằng lời |
| Sửa lỗi | Công thức, thông báo lỗi, vài dòng dữ liệu mẫu | Liệt kê nguyên nhân và cách kiểm tra |
| Viết công thức mới | Tên cột, ví dụ đầu vào và đầu ra mong muốn | Công thức kèm giải thích và một ví dụ |
| Làm sạch dữ liệu | Ví dụ dữ liệu bẩn và dạng mong muốn | Các bước, không chỉ kết quả |

## Quyền riêng tư với bảng tính

Bảng tính hay chứa số liệu tài chính, danh sách khách hàng, lương nhân viên. Trước khi dán vào chatbot, hãy thay dữ liệu thật bằng dữ liệu mẫu giữ nguyên cấu trúc, ví dụ đổi tên khách thành "Khách 1". AI chỉ cần cấu trúc và kiểu dữ liệu để viết công thức, không cần thông tin thật. Nếu dùng Copilot hoặc Gemini trong ứng dụng, hãy kiểm tra chính sách dữ liệu của tổ chức và nhà cung cấp. Đọc thêm trong bài [dùng AI an toàn](@guide:safety).

## Đi sâu hơn: bộ chẩn đoán và bảng kiểm thử cho công thức do AI viết

**Ba công thức chẩn đoán** (phần sau `//` chỉ là chú thích, đừng dán vào ô; đặt ở cột phụ, thay `A2` và vùng cho đúng bảng của bạn; nếu máy dùng dấu chấm phẩy, đổi `,` thành `;`):

```text
=LEN(A2)<>LEN(TRIM(A2))          // TRUE nếu mã có khoảng trắng thừa ở đầu/cuối/giữa
=ISNUMBER(A2)                    // TRUE nếu ô là số thật, FALSE nếu là chữ
=ISNA(MATCH(A2, Danh_muc!$A$2:$A$500, 0))   // TRUE nếu mã không tồn tại ở danh mục
```

Nếu `TRIM` không làm hết lỗi, có thể mã chứa khoảng trắng không ngắt (mã ký tự 160, thường đến từ dữ liệu sao chép từ web hoặc phần mềm khác). Khi đó dùng `=TRIM(SUBSTITUTE(A2,CHAR(160)," "))`.

**Công thức sửa dạng bền hơn** cho ví dụ của chị Hoa, chạy được cả Excel 2019 và Google Sheets:

```text
=IFNA(INDEX(Danh_muc!$B$2:$B$500, MATCH(TRIM(SUBSTITUTE(A2,CHAR(160)," ")), Danh_muc!$A$2:$A$500, 0)), "KHÔNG CÓ MÃ")
```

Dùng `IFNA` thay vì `IFERROR` có chủ ý: `IFNA` chỉ che lỗi "không tìm thấy", còn `IFERROR` che cả lỗi khác như #REF!, khiến sai sót bị giấu đi. Chữ "KHÔNG CÓ MÃ" cũng dễ lọc để rà tay.

**Bảng kiểm thử năm dòng** (dán cạnh công thức, ghi kết quả mong đợi trước khi nhìn kết quả thật):

| Tình huống | Đầu vào | Mong đợi |
| --- | --- | --- |
| Bình thường | NCC-014 | Tên nhà cung cấp đúng |
| Khoảng trắng thừa | " NCC-014 " | Cùng tên như trên |
| Chữ thường | ncc-014 | Cùng tên (MATCH không phân biệt hoa thường) |
| Không có trong danh mục | NCC-999 | KHÔNG CÓ MÃ |
| Ô trống | (trống) | KHÔNG CÓ MÃ, không phải một tên bất kỳ |

**Lỗi hay gặp với công thức do AI viết:** dùng hàm chỉ có ở bản mới; viết cho Sheets nhưng dán vào Excel (và ngược lại); khóa địa chỉ sai nên phạm vi lệch khi kéo xuống; so khớp gần đúng thay vì chính xác (đối số cuối của MATCH phải là 0 ở ví dụ trên); và công thức mảng không chạy theo cách bạn nghĩ.

**Khi lời khuyên này không phù hợp:** nếu bạn chỉ cần tổng hợp số liệu, PivotTable hoặc bảng tổng hợp thường nhanh và ít lỗi hơn công thức dài. Với bảng rất lớn hoặc dữ liệu lặp lại hằng tháng, tính năng nhập và biến đổi dữ liệu của ứng dụng bền hơn một chuỗi công thức lồng nhau.

## Khi nào nên dừng nhờ AI

Nếu bạn nhờ AI ba lần mà công thức vẫn sai, hãy chia nhỏ bài toán: làm từng bước trong các cột phụ, kiểm tra kết quả giữa chừng, rồi mới gộp lại. Công thức dài lồng nhiều tầng khó bảo trì, và bạn là người sẽ phải sửa nó sau này. Một công thức bạn hiểu luôn tốt hơn một công thức "chạy được nhưng không ai dám đụng vào". Nếu bạn muốn khám phá thêm công cụ, xem [các công cụ AI miễn phí](@guide:best-free-ai-tools), và nếu bạn xử lý tài liệu nghiên cứu cùng số liệu, bài [AI đọc và tóm tắt bài báo khoa học](@guide:ai-for-research-papers) có cùng tinh thần kiểm chứng từng lớp.

Hãy tải [danh sách kiểm tra chống bịa thông tin](@res:hallucination) miễn phí và dán cạnh bảng tính của bạn: trước khi tin một công thức hoặc con số do AI đưa ra, hãy thử trên dữ liệu mẫu và đối chiếu ít nhất một dòng bằng tay. Chị Hoa làm đúng như vậy, và cột #N/A biến mất sau một lần sửa.

## Tóm tắt nhanh

- AI rất hợp để giải thích công thức, tìm nguyên nhân lỗi và viết hàm mới, nhưng kết quả cần được kiểm tra.
- Cung cấp phần mềm, phiên bản, cấu trúc cột, ví dụ và thông báo lỗi để nhận câu trả lời sát thực tế.
- Hàm có thể không tồn tại ở phiên bản của bạn; ví dụ XLOOKUP không có trong Excel 2016 và 2019.
- Dấu phân cách trong công thức có thể khác nhau theo cài đặt vùng.
- Luôn thử trên vài dòng và đối chiếu bằng tay trước khi áp dụng cho cả cột.
- Thay dữ liệu thật bằng dữ liệu mẫu khi dán vào chatbot.

## Câu hỏi thường gặp

### AI có viết công thức Excel và Google Sheets chính xác không?

Thường khá tốt với công thức phổ biến, nhưng vẫn có thể sai logic hoặc dùng hàm không có trong phiên bản của bạn. Hãy luôn thử trên dữ liệu mẫu và đối chiếu một vài dòng bằng tay.

### Copilot trong Excel hay Gemini trong Sheets có miễn phí không?

Điều kiện thay đổi theo thời gian, gói đăng ký và quốc gia. Microsoft cho biết Copilot có thể không có trong gói đăng ký hoặc bị tổ chức tắt, còn Google nói một số tính năng thuộc Workspace Experiments với giới hạn về khu vực và ngôn ngữ. Hãy xem trang hỗ trợ chính thức hiện hành.

### Vì sao công thức AI đưa cho tôi báo lỗi cú pháp?

Hai nguyên nhân thường gặp là hàm không có trong phiên bản của bạn và dấu phân cách đối số khác nhau theo cài đặt vùng, phẩy hoặc chấm phẩy. Hãy nói cho AI biết phiên bản bạn dùng và thử đổi dấu phân cách.

### Có an toàn khi dán dữ liệu bảng tính vào chatbot không?

Chỉ nên dán dữ liệu mẫu hoặc đã ẩn thông tin nhạy cảm. Với dữ liệu thật của công ty hoặc khách hàng, hãy kiểm tra chính sách của công cụ và quy định nội bộ trước.

### Tôi nên học công thức hay nhờ AI hết?

Nên làm cả hai. Hiểu những hàm cơ bản giúp bạn nhận ra khi AI sai và viết yêu cầu tốt hơn. AI giúp bạn tiết kiệm thời gian ở những công thức phức tạp và giải thích lỗi nhanh hơn.
