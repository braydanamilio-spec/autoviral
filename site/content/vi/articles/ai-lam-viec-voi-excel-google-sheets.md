---
id: ai-for-excel
title: AI làm việc với Excel và Google Sheets: sửa công thức
description: Cách dùng AI làm việc với Excel và Google Sheets: giải thích, sửa lỗi công thức, viết hàm mới và kiểm tra lại kết quả để không tin nhầm câu trả lời sai.
date: 2026-12-25
publish_at: 2026-12-25T01:00
order: 114
category: workflows
tags: Excel|Google Sheets|công thức
tagkeys: excel|google-sheets|formulas
flow: Mô tả bảng và lỗi>Nhờ AI giải thích>Nhận công thức sửa>Thử trên dữ liệu mẫu>Kiểm tra bằng tay
glance: AI giúp=Giải thích và viết công thức|Cần đưa=Cấu trúc bảng, ví dụ, thông báo lỗi|Luôn làm=Thử trên vài dòng và đối chiếu
anchors: AI làm việc với Excel và Google Sheets|AI cho Excel|dùng AI với Excel|AI viết công thức Excel
sources: Microsoft Support: Copilot trong Excel|https://support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel;;Google Docs Editors Help: Gemini trong Google Sheets|https://support.google.com/docs/answer/13447104;;Microsoft Support: Hàm XLOOKUP|https://support.microsoft.com/en-us/excel/functions/xlookup-function
related: prompts, hallucination, ai-for-research-papers, best-free-ai-tools
value: Bộ công thức chẩn đoán chạy được cho lỗi #N/A khi tra cứu (khoảng trắng ẩn, khoảng trắng không ngắt dòng, văn bản và số lẫn lộn) với phương pháp bảng thử năm dòng, cùng quy tắc khi nào nên thôi dùng công thức AI mà chuyển sang pivot hoặc cột phụ.
level: Người mới
verified: 2026-12-02
format: troubleshooting
opening: myth
---

**Lầm tưởng: nếu AI viết công thức và Excel hiện ra một con số thì con số đó đúng.** Không phải vậy. Excel chỉ kiểm tra công thức có hợp lệ hay không, chứ không biết nó có đúng ý bạn không. Một công thức có thể chạy trơn tru, không báo lỗi, nhưng vẫn cộng sai dòng, bỏ sót những tên có khoảng trắng ở cuối, hoặc làm tròn quá sớm. **Dùng AI làm việc với Excel và Google Sheets** rất tốt để giải thích và viết nháp công thức, nhưng đừng để AI tự chấm bài của chính nó.

Vì vậy bài này chia theo triệu chứng, đúng như cách sự cố thường xuất hiện. Tìm hiện tượng bạn đang gặp, dò lần lượt các nguyên nhân từ hay gặp đến ít gặp, xác nhận từng cái bằng một phép thử nhanh, rồi mới sửa. Các ý này áp dụng cho Excel, Google Sheets và các bảng tính tương tự.

| Bạn thấy | Đi tới |
| --- | --- |
| #VALUE! ở nhiều dòng | Triệu chứng 1 |
| Tổng sai âm thầm, hoặc chỉ đúng ở dòng 2 | Triệu chứng 2 |
| #N/A, #NAME?, hoặc công thức dán vào bị từ chối | Triệu chứng 3 |
| Không có lỗi nhưng bạn không tin | Chứng minh bản sửa |

## Bắt đầu từ đây: đưa gì cho trợ lý

Mô hình không nhìn thấy bảng tính của bạn nếu bạn không đưa cho nó xem, nên nó phải đoán cột, vùng dữ liệu và kiểu dữ liệu. Hãy gửi đoạn dưới đây, dùng giá trị giả thay cho giá trị thật:

```text
Tôi dùng Excel 2019 trên Windows. Cột A: mã sản phẩm (chữ). Cột B: số lượng
(số, có dòng trống). Sheet "Gia": mã ở cột A, đơn giá ở cột B. Cột C phải hiện
số lượng x đơn giá, và để trống khi số lượng trống.
Công thức: [công thức]. Lỗi: [nguyên văn thông báo lỗi].
Hãy giải thích lỗi ở đâu, đưa công thức sửa cho dòng 2, và cho tôi ba ca thử có thể tự tính tay.
```

Câu cuối quan trọng nhất: nó buộc trợ lý nói rõ đáp án đúng phải trông như thế nào. Chỉ gửi tối đa mười dòng đã ẩn danh. Thay tên, email và số tiền, kiểm tra tùy chọn dữ liệu của công cụ (OpenAI mô tả trong [câu hỏi thường gặp về data controls](https://help.openai.com/en/articles/7730893-data-controls-faq)), và theo quy định của nơi làm việc; xem [dùng AI an toàn](@guide:safety). [Hướng dẫn prompt](@guide:prompts) và [khuyến nghị viết prompt của Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) giải thích vì sao ngữ cảnh làm kết quả khác đi. Trợ lý của chính Microsoft được giới thiệu trong [Get started with Copilot in Excel](https://support.microsoft.com/en-us/excel/copilot/get-started-with-copilot-in-excel); bạn dùng được gì còn tùy gói, nền tảng và cài đặt. Google ghi trên [trang trợ giúp](https://support.google.com/docs/answer/13447104) rằng Gemini trong Sheets có thể không có ở mọi quốc gia hoặc ngôn ngữ, nên hãy xem điều kiện hiện hành.

## Triệu chứng 1: #VALUE! ở nhiều dòng

**Nguyên nhân có thể, thường gặp nhất trước**

1. Một công thức ở bước trước trả về `""` (chuỗi rỗng). Chuỗi rỗng là chữ, mà đem chữ nhân với số thì ra #VALUE!. Một báo cáo tháng có bốn mươi ô lỗi trong cùng một cột thường chỉ vì đúng chuyện này.
2. Số bị lưu dưới dạng chữ, ví dụ khi nhập từ tệp CSV.
3. Dấu cách thừa hoặc dấu cách không ngắt nằm trong ô số.
4. Đưa cả một vùng vào chỗ chỉ nhận một giá trị.

**Xác nhận.** Bấm vào ô lỗi rồi dùng Formulas > Evaluate Formula, mà Microsoft mô tả trong [Evaluate a nested formula one step at a time](https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time). Bấm qua từng bước cho tới phần đầu tiên biến thành lỗi hoặc thành chữ. Để đếm số bị lưu thành chữ (chỉnh lại vùng cho đúng):

```text
=SUMPRODUCT(NOT(ISNUMBER(B2:B100))*(B2:B100<>""))
```

Kết quả lớn hơn 0 nghĩa là có ô là chữ.

**Sửa.** Với nguyên nhân 1, cho công thức trả về 0 thay vì `""` rồi ẩn số 0 bằng định dạng số, hoặc chặn ngay ở công thức dùng ô đó: `=IF(C2="", "", C2*D2)`. Với nguyên nhân 2 và 3, chuyển đổi dữ liệu ở một cột phụ rồi trỏ công thức vào cột đó.

## Triệu chứng 2: tổng sai, hoặc chỉ dòng 2 trông đúng

Không có lỗi nào hiện ra, nên đây là triệu chứng nguy hiểm nhất.

**Nguyên nhân có thể gặp**

1. Tên có khoảng trắng ở cuối: SUMIFS không khớp "Công ty A " với "Công ty A".
2. Vùng dữ liệu dừng trước những dòng mới thêm, hoặc lẫn tham chiếu cả cột với tham chiếu cố định.
3. Làm tròn quá sớm nên các sai lệch nhỏ cộng dồn lại.
4. Bản ghi trùng bị đếm hai lần, hoặc ô trống bị coi là 0 trong khi cần bỏ qua.

**Xác nhận.** Lọc một khách hàng rồi cộng tay các khoản. Sau đó thử các dòng ở rìa: một ô trống, một bản trùng, một số âm, một giá trị chữ, một khách chưa có đơn (có hiện 0 thay vì lỗi không?).

**Sửa.** Làm sạch tên ở cột phụ bằng `=TRIM(A2)`, dùng bảng (table) để dòng mới tự được tính, và chỉ làm tròn một lần ở cuối. Hãy xin trợ lý "một phiên bản người mới cũng sửa được" thay vì một công thức một dòng rất khéo nhưng khó hiểu.

## Triệu chứng 3: #N/A, #NAME?, hoặc công thức bị từ chối

**Nguyên nhân có thể gặp**

1. **#NAME?** hoặc bị từ chối do hàm mà phiên bản của bạn không có. Theo [trang hỗ trợ của Microsoft](https://support.microsoft.com/en-us/excel/functions/xlookup-function), `XLOOKUP` không có trong Excel 2016 và 2019.
2. **Cài đặt vùng.** Một số cài đặt khu vực dùng dấu chấm phẩy thay cho dấu phẩy giữa các đối số, nên công thức dán vào bị từ chối chỉ vì thế. Nếu thấy lỗi cú pháp, hãy thử đổi dấu phân cách.
3. **#N/A** từ phép tra cứu khớp chính xác không tìm ra khóa: lại là khoảng trắng thừa, hoặc một bên là số còn một bên là chữ (ví dụ mã "014" bị lưu thành 14).
4. Thứ tự đối số bị đảo, lỗi mà mô hình thỉnh thoảng mắc.

**Xác nhận.** Cho trợ lý biết phiên bản và cài đặt vùng, và xin phương án INDEX/MATCH nếu XLOOKUP là vấn đề. Kiểm tra khóa bằng ba công thức chẩn đoán sau, đặt ở cột phụ (phần sau `//` chỉ là chú thích, đừng dán vào ô):

```text
=LEN(A2)<>LEN(TRIM(A2))                      // TRUE nếu mã có khoảng trắng thừa
=ISNUMBER(A2)                                // TRUE nếu ô là số thật, FALSE nếu là chữ
=ISNA(MATCH(A2, Danh_muc!$A$2:$A$500, 0))    // TRUE nếu mã không có trong danh mục
```

Nếu `TRIM` chưa hết lỗi, có thể mã chứa dấu cách không ngắt (mã ký tự 160, hay đến từ dữ liệu sao chép từ web). Khi đó dùng `=TRIM(SUBSTITUTE(A2,CHAR(160)," "))`.

**Sửa.** Dùng hàm tương thích, đổi dấu phân cách nếu cài đặt vùng của bạn cần, và làm sạch các cột khóa. Một dạng bền hơn, chạy được cả Excel 2019 và Google Sheets:

```text
=IFNA(INDEX(Danh_muc!$B$2:$B$500, MATCH(TRIM(SUBSTITUTE(A2,CHAR(160)," ")), Danh_muc!$A$2:$A$500, 0)), "KHÔNG CÓ MÃ")
```

Dùng `IFNA` thay `IFERROR` là có chủ ý: `IFNA` chỉ che lỗi "không tìm thấy", còn `IFERROR` che cả lỗi khác như #REF!, làm sai sót bị giấu đi.

## Chứng minh bản sửa: ô kiểm tra không tin người viết

Dù ai viết công thức, hãy thêm một cách tính thứ hai, độc lập với cách đầu. Giả sử cột F là tổng theo từng khách tính bằng SUMIFS từ sheet Don_hang:

```text
=IF(ROUND(SUM(Don_hang!C:C)-SUM(F2:F50),2)=0, "OK", "LỆCH")
```

Một khách thiếu trong danh sách hoặc một tên có dấu cách thừa sẽ làm ô này hiện LỆCH. Giữ một sheet dữ liệu gốc và không bao giờ sửa nó, đặt công thức ở sheet khác, tô màu ô nhập liệu khác với ô công thức, và ghi mục đích của công thức phức tạp vào phần ghi chú. Trước khi kéo công thức cho cả cột, nên làm thêm bảng thử năm dòng: ghi kết quả mong đợi ra trước, rồi mới nhìn kết quả thật.

| Tình huống | Đầu vào | Mong đợi |
| --- | --- | --- |
| Bình thường | NCC-014 | Tên nhà cung cấp đúng |
| Khoảng trắng thừa | " NCC-014 " | Cùng tên như trên |
| Chữ thường | ncc-014 | Cùng tên (MATCH không phân biệt hoa thường) |
| Không có trong danh mục | NCC-999 | KHÔNG CÓ MÃ |
| Ô trống | (trống) | KHÔNG CÓ MÃ, không phải tên bất kỳ |

Nếu AI đã giải thích mà bạn vẫn không giảng lại được công thức cho đồng nghiệp, hãy đơn giản hóa nó.

## Đi sâu hơn: chọn công cụ nào, và khi nào điều này không áp dụng

Hãy hỏi trợ lý nên đi hướng nào trước khi để nó viết một công thức dài 400 ký tự.

| Nhu cầu | Dùng | Đánh đổi |
| --- | --- | --- |
| Tính một lần | Công thức | Nhanh, nhưng logic nằm ẩn trong các ô |
| Làm sạch lặp lại dữ liệu nhập lộn xộn | Power Query (Get & Transform) | Các bước lặp lại được; cần học |
| Quy trình lớn hoặc định kỳ | Một đoạn mã hoặc cơ sở dữ liệu | Cài đặt nhiều hơn, kiểm thử dễ hơn |

Vài lỗi liên quan: hàm biến động (volatile) làm tệp lớn chạy chậm, và những "bản sửa" của AI lặng lẽ đổi vùng dữ liệu hoặc cách làm tròn. Nếu bạn nhờ AI ba lần mà công thức vẫn sai, hãy chia bài toán thành các cột phụ, kiểm tra giữa chừng rồi mới gộp. Thói quen kiểm chứng rồi mới tin này cũng áp dụng cho số liệu nghiên cứu, như trong [AI đọc bài báo khoa học](@guide:ai-for-research-papers). Câu trả lời sai mà tự tin là hiện tượng được mô tả trong [AI bịa thông tin](@guide:hallucination), và bạn có thể tìm một trợ lý miễn phí trong danh sách [công cụ AI miễn phí](@guide:best-free-ai-tools).

**Khi nào lời khuyên này không áp dụng.** Nếu bảng tính phục vụ báo cáo tài chính, kiểm toán hay số liệu phải tuân theo quy định, thì quy trình soát xét và kiểm soát thay đổi của tổ chức bạn được ưu tiên, và gợi ý của AI chỉ là bản nháp. Với một danh sách cá nhân dùng một lần, mức kiểm tra này là nhiều hơn mức bạn cần.

## Bước tiếp theo

In hoặc lưu [checklist chống bịa thông tin](@res:hallucination) miễn phí và để cạnh bảng tính đang làm. Các câu hỏi trong đó cũng chính là cách giữ cho công thức AI viết không sai lệch: nó đến từ đâu, tôi có xác nhận được bằng cách thứ hai không, và điều gì xảy ra ở rìa dữ liệu. Ghép với [hướng dẫn prompt engineering](@guide:prompt-engineering-guide) để có một thói quen dùng lại cho mọi bảng.

## Những điều cần nhớ

- Công thức trả về một con số không chứng minh con số đó đúng.
- Bắt đầu từ triệu chứng, dò các nguyên nhân theo thứ tự và xác nhận từng cái bằng phép thử nhanh.
- Cho trợ lý biết phiên bản, nội dung cột và nguyên văn thông báo lỗi, và xin các ca thử.
- Thêm một ô kiểm tra đối soát, và ẩn danh mọi dữ liệu bạn chia sẻ.

## Câu hỏi thường gặp

### AI có viết công thức Excel và Google Sheets chính xác không?

Thường khá tốt với công thức phổ biến, nhưng vẫn có thể sai logic hoặc dùng hàm không có trong phiên bản của bạn. Hãy luôn thử trên dữ liệu mẫu và đối chiếu một vài dòng bằng tay.

### Có an toàn khi dán dữ liệu bảng tính vào chatbot không?

Chỉ nên dán dữ liệu mẫu hoặc đã ẩn thông tin nhạy cảm. Với dữ liệu thật của công ty hoặc khách hàng, hãy kiểm tra chính sách của công cụ và quy định nội bộ trước.

### Copilot trong Excel hay Gemini trong Sheets có miễn phí không?

Điều kiện thay đổi theo thời gian, theo gói và theo quốc gia. Microsoft cho biết Copilot có thể không có trong gói Microsoft 365 của bạn hoặc bị tổ chức tắt, còn Google nói một số tính năng có giới hạn về khu vực và ngôn ngữ. Hãy xem trang hỗ trợ chính thức hiện hành.

### Vì sao công thức AI đưa cho tôi không chạy?

Nguyên nhân thường gặp: thiếu ngữ cảnh về bố cục bảng, hàm mà phiên bản Excel của bạn không có, đảo thứ tự đối số, dấu phân cách khác theo cài đặt vùng, hoặc dữ liệu là chữ chứ không phải số. Hãy cung cấp thêm chi tiết và xin vài ca thử để lộ ra vấn đề.

### AI có làm sạch được dữ liệu lộn xộn trong Excel không?

Có thể gợi ý công thức, hàm xử lý chữ hoặc các bước tách, cắt khoảng trắng và chuẩn hóa cột. Hãy áp dụng lên một bản sao trước và so một mẫu kết quả với bản gốc trước khi thay thế bất cứ thứ gì.
