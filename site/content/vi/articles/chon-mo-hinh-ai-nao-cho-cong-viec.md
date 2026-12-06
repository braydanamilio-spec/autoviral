---
id: choosing-an-ai-model
title: Chọn mô hình AI nào? Cây quyết định theo nhiệm vụ
description: Chọn mô hình AI nào cho công việc? Trả lời vài câu có/không về dữ liệu, rủi ro, độ dài và khối lượng để ra đúng nhóm mô hình, khỏi chạy theo bản mới.
date: 2027-01-21
publish_at: 2027-01-21T01:00
order: 129
category: basics
tags: chọn mô hình AI|so sánh|chi phí
tagkeys: choose-model|comparison|cost
flow: Mô tả nhiệm vụ>Xác định ràng buộc>Thử trên 3 ví dụ thật>So sánh kết quả và chi phí>Chốt và xem lại định kỳ
glance: Câu hỏi đầu tiên=Nhiệm vụ của bạn là gì|Cách kiểm tra=Thử 3 ví dụ thật của bạn|Tần suất xem lại=Mỗi tháng hoặc mỗi quý
anchors: chọn mô hình AI nào cho công việc|chọn mô hình AI|nên dùng mô hình AI nào|chọn AI phù hợp công việc
sources: Anthropic - Models overview|https://platform.claude.com/docs/en/models/overview;;OpenAI - Models|https://developers.openai.com/api/docs/models;;Google - Gemini API models|https://aistudio.google.com/docs/models;;NIST - AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, tokens, caching, context
level: Trung cấp
value: Bảng chấm điểm, công thức chi phí với giả định nêu rõ và mẫu định tuyến ưu tiên mô hình nhỏ để chọn mô hình từ tác vụ thật thay vì tin tức ra mắt.
verified: 2026-12-02
format: decision-tree
opening: definition-contrast
---

Chọn mô hình không phải là chọn thương hiệu. Thương hiệu là một logo và một gói trả phí. Mô hình là một tổ hợp cụ thể của chất lượng, tốc độ, giá, lượng văn bản nó xử lý được cùng lúc, công cụ nó dùng được và chính sách dữ liệu đi kèm, và các thứ này khác nhau theo từng nhóm mô hình ngay trong một hãng. Hỏi "mô hình nào tốt nhất?" là đang gộp hai thứ làm một, và không bảng xếp hạng nào trả lời được câu đó cho đúng việc bạn cần làm chiều thứ Ba tuần này.

Vì vậy bài này đi từ tình huống của bạn. Trả lời các câu hỏi theo thứ tự, đi theo nhánh, và bạn sẽ dừng ở một nhóm mô hình cùng một bài thử nhỏ, không phải một tên sản phẩm. Tên đổi mỗi vài tuần, nên danh sách hiện hành hãy xem ở trang của nhà cung cấp: [tổng quan mô hình của Anthropic](https://platform.claude.com/docs/en/models/overview), [trang mô hình của OpenAI](https://developers.openai.com/api/docs/models) và [trang mô hình Gemini của Google](https://aistudio.google.com/docs/models). Benchmark công khai hữu ích để lập danh sách rút gọn, nhưng chúng đo những thứ cụ thể trong điều kiện cụ thể, ít khi giống tài liệu, giọng văn và mức chịu rủi ro của bạn.

## Cây quyết định

Đọc từ trên xuống và dừng ở nhánh đầu tiên khớp với bạn.

```text
H1  Đầu vào có dữ liệu riêng tư hoặc mật không?
 |- CÓ    -> Kiểm tra loại tài khoản và điều khoản dữ liệu TRƯỚC. Không chấp nhận
 |           được thì dừng hoặc bỏ dữ liệu nhạy cảm. Chấp nhận được thì sang H2,
 |           chỉ dùng công cụ đã được duyệt.
 '- KHÔNG -> H2

H2  Trả lời sai có làm bạn mất hơn khoảng một giờ sửa không?
 |- CÓ    -> Lá C (mạnh nhất) + kiểm tra độc lập
 '- KHÔNG -> H3

H3  Đầu vào dài không (cả báo cáo, hợp đồng, nhiều trang)?
 |- CÓ    -> Chọn mô hình có ngữ cảnh đủ lớn: lá B hoặc C. Đối chiếu với bản gốc.
 '- KHÔNG -> H4

H4  Bạn chạy hàng trăm, hàng nghìn lần (phân loại, gắn nhãn, trích xuất)?
 |- CÓ    -> Lá A (nhanh, rẻ) + danh sách nhãn rõ ràng + thử trên mẫu
 '- KHÔNG -> H5

H5  Cần tìm web, tệp, ảnh, bảng tính hoặc chạy mã không?
 |- CÓ    -> Chọn ứng dụng/gói có công cụ đó, rồi dùng nhóm cân bằng (lá B)
 '- KHÔNG -> Lá B (cân bằng), hạ xuống A nếu thấy thừa
```

## Đọc từng nhánh

### H1: dữ liệu nhạy cảm đi trước

Chất lượng có tốt đến đâu cũng vô ích nếu loại tài khoản hay điều khoản dữ liệu đã loại công cụ ra. Hãy xử lý chuyện này trước mọi thứ. Bài [checklist quyền riêng tư](@guide:ai-privacy-checklist) và [thói quen dùng AI an toàn](@guide:safety) nói rõ cần xem những gì. Nếu không xác nhận được điều khoản, hãy bỏ chi tiết nhạy cảm hoặc đổi sang công cụ đã được duyệt.

### H2: chi phí kỳ vọng của một lỗi

Quy tắc đơn giản: nếu một câu trả lời sai tốn bạn một giờ dọn dẹp, dù chỉ ở vài phần trăm số lần, thì nhóm mạnh hơn có thể tự trả được tiền của nó. Với quyết định hệ trọng, hãy dùng lựa chọn mạnh nhất bạn có, sau đó kiểm tra độc lập và nhờ người có chuyên môn xem lại. Cách kiểm tra đầu ra có trong bài [AI bịa thông tin](@guide:hallucination).

### H3: độ dài

Mô hình phải giữ bao nhiêu văn bản cùng lúc? Hãy đọc về [cửa sổ ngữ cảnh](@guide:context) và [token](@guide:tokens), vì đầu vào dài vừa tốn tiền hơn vừa làm mô hình khó giữ chi tiết. Với báo cáo dài, đưa toàn văn và đối chiếu các ý chính với bản gốc.

### H4: khối lượng

Mỗi ngày một câu hỏi hay mỗi tháng mười nghìn lượt? Ở khối lượng lớn, chi phí và cache là yếu tố quyết định, xem [prompt caching](@guide:caching).

### H5: công cụ và phần còn lại

Không phải mô hình hay ứng dụng nào cũng có đủ công cụ. Tốc độ và ngân sách (miễn phí, thuê bao hay trả theo lượng dùng, hãy xem trang giá hiện hành) sẽ phân định khi còn lưỡng lự. Một số ứng dụng tự chọn mô hình cho bạn; khi đó các nhóm mô tả bên dưới vẫn đúng về mặt nguyên tắc.

## Các lá: bạn chọn gì và đánh đổi gì

Hầu hết nhà cung cấp có khoảng ba nhóm. Nhãn khác nhau, nhưng sự đánh đổi khá ổn định.

| Lá | Nhóm | Hợp với | Đánh đổi |
| --- | --- | --- | --- |
| A | Nhanh và nhỏ | Viết lại câu, gắn nhãn, tóm tắt ngắn, bản nháp bạn sẽ sửa | Có thể hụt ở lập luận tinh tế hoặc tài liệu dài |
| B | Cân bằng | Viết hằng ngày, phân tích, hỗ trợ lập trình | Mặc định hợp lý, không rẻ nhất cũng không mạnh nhất |
| C | Mạnh nhất (thường có suy luận mở rộng) | Bài toán khó, tài liệu dài, sai sót tốn kém | Chậm và đắt hơn |

Quy tắc thực dụng: **bắt đầu ở giữa, hạ xuống nếu thấy thừa, chỉ nâng lên khi kết quả trên bài thử của bạn chưa đạt.** Nâng cấp phải là phản ứng với bằng chứng, không phải với quảng cáo.

Những việc thường rơi vào đâu: viết lại một đoạn cho thân thiện hơn là A hoặc B. Tóm tắt báo cáo dài là B hoặc C kèm kiểm tra. Sửa lỗi một đoạn mã là B hoặc C, tốt nhất có chạy mã hoặc tích hợp trình soạn thảo (so sánh cho lập trình có ở bài [ChatGPT hay Claude cho lập trình](@guide:chatgpt-vs-claude-coding)). Hỏi đáp hằng ngày và học tập hợp với một trợ lý miễn phí, bài [Gemini cho người mới](@guide:gemini-beginner-guide) chỉ một cách khám phá. Phân loại hàng trăm tin nhắn hỗ trợ khách hàng là A với danh sách nhãn rõ ràng. Muốn đặt ba trợ lý lớn cạnh nhau, đọc [so sánh ChatGPT, Claude, Gemini](@guide:compare), và xem rộng hơn ở [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools).

## Thử trước khi chốt

Cây quyết định cho bạn một ứng viên, còn bài thử mười phút sẽ xác nhận ứng viên đó.

1. Gom **ba đến năm ví dụ thật** của việc bạn, đã bỏ chi tiết nhạy cảm.
2. Viết **một prompt rõ ràng**, giữ nguyên chữ cho mọi mô hình. Xem [prompt engineering cho người mới](@guide:prompt-engineering-guide).
3. Chạy từng ví dụ qua hai hoặc ba ứng viên.
4. **Chấm** độ đúng, độ hữu ích, giọng văn và công sửa lại.
5. Ghi **tốc độ và chi phí** cạnh chất lượng.
6. **Chọn phương án rẻ nhất vẫn đạt tiêu chuẩn** và ghi lý do.

Hãy tự chấm, hoặc ít nhất kiểm tra ngẫu nhiên, đừng để mô hình tự chấm câu trả lời của chính nó. Sau đó cho quyết định một hạn sử dụng: xem lại mỗi tháng hoặc khi giá, chính sách, nhóm mô hình hay việc của bạn thay đổi, và bỏ qua thông báo phát hành ở giữa. Đổi liên tục làm bạn mất thói quen viết prompt và các chỉ dẫn đã lưu.

## Đi sâu hơn: đặt con số vào quyết định

### Ước tính chi phí với giả định nêu rõ

Với API hay gói trả theo lượng dùng, chi phí tháng xấp xỉ số lượt x (token vào x giá vào + token ra x giá ra). Giá dưới đây là **giá giả định để minh họa**, không phải giá thật của hãng nào. Hãy thay bằng số trên trang giá hiện hành.

| | Nhóm A (giả định) | Nhóm B (giả định) |
| --- | --- | --- |
| Giá vào mỗi triệu token | 1 | 5 |
| Giá ra mỗi triệu token | 4 | 20 |
| Khối lượng: 10.000 lượt, mỗi lượt 2.000 token vào và 500 token ra (20 triệu vào, 5 triệu ra) | 20 + 20 = 40 mỗi tháng | 100 + 100 = 200 mỗi tháng |

Chênh lệch là 160 mỗi tháng. Chỉ nâng lên khi kết quả tốt hơn đáng giá hơn mức đó. Nếu cùng một đoạn chỉ dẫn dài lặp lại ở mọi lượt, [prompt caching](@guide:caching) có thể làm phép tính này đổi khác.

### Bảng chấm để sao chép

```text
việc: [MỘT CÂU]            quy tắc loại trực tiếp: [vd. không bịa số liệu]
ví_dụ | mô_hình/nhóm | đúng? (0-2) | giọng ổn? (0-2) | phút sửa | giây chờ
1     | [A]          |             |                 |          |
1     | [B]          |             |                 |          |
```

Dùng cùng một prompt cho mọi dòng. Vi phạm quy tắc loại trực tiếp thì mô hình bị loại, dù các điểm khác ra sao.

### Lỗi hay gặp khi làm thật

- **Đánh giá trên một ví dụ:** dùng ít nhất ba đến năm.
- **Prompt chỉnh riêng cho một mô hình:** dành một giờ tối ưu prompt cho A rồi so với B chưa chỉnh là so sánh thiên vị.
- **Quên chuyện ngừng hỗ trợ:** nhà cung cấp gỡ phiên bản cũ theo lịch công bố (xem [trang ngừng hỗ trợ của Anthropic](https://platform.claude.com/docs/en/about-claude/model-deprecations)), nên hãy ghim phiên bản cụ thể trong tự động hóa và đặt lịch kiểm tra.
- **Để chính sách dữ liệu sau cùng:** vì thế H1 nằm trên cùng của cây.

**Khi nào lời khuyên này không áp dụng:** nếu ứng dụng trợ lý tự chọn mô hình cho bạn, hoặc công ty bắt buộc dùng một loại, bạn không chọn được nhóm, và phần có ích là bài thử: biết nó làm kém ở đâu rồi bù bằng prompt. Giá trong bài cố ý không phải số thật, nên luôn kiểm tra trang của nhà cung cấp. Còn nếu chỉ dùng AI vài lần mỗi tuần, đừng tính từng token, cứ dùng mô hình mặc định và xem lại khi gặp vấn đề. Phép tính chi tiết chỉ đáng khi khối lượng lớn hoặc rủi ro cao. Về quản trị rủi ro ở cấp tổ chức, tham khảo [khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework).

## Lấy bảng so sánh về dùng

Muốn có khung cho bài thử của riêng bạn? Dùng [quy trình AI miễn phí](@res:free-workflow) để ghi việc, ràng buộc, điểm số và lựa chọn cuối vào một chỗ.

## Tóm tắt nhanh

- Bắt đầu từ nhiệm vụ và ràng buộc, không phải từ bảng xếp hạng hay thương hiệu.
- Xử lý độ nhạy cảm dữ liệu trước, rồi đến chi phí của lỗi, độ dài, khối lượng và công cụ.
- Nghĩ theo nhóm (nhanh, cân bằng, mạnh nhất) và chỉ nâng lên khi bài thử đòi hỏi.
- Thử hai đến ba lựa chọn trên ba đến năm ví dụ thật trước khi quyết.
- Đặt ngày xem lại, và bỏ qua tin phát hành ở giữa.

## Câu hỏi thường gặp

### Mô hình AI nào tốt nhất?

Không có mô hình tốt nhất cho mọi việc. Chất lượng, tốc độ, chi phí và công cụ hỗ trợ khác nhau, nên lựa chọn tốt nhất tùy việc, ràng buộc của bạn và một bài thử ngắn với ví dụ của chính bạn.

### Có cần luôn dùng mô hình mới nhất không?

Thường là không. Mô hình mới hoặc mạnh nhất có thể chậm và đắt hơn, còn mô hình nhỏ hơn làm tốt việc đơn giản. Hãy nâng cấp khi bài thử của bạn cho thấy khoảng cách thật.

### Điểm benchmark có đáng tin để chọn mô hình không?

Hữu ích để lập danh sách rút gọn, nhưng chúng đo những tác vụ cụ thể trong điều kiện cụ thể. Tài liệu và tiêu chuẩn của bạn là thước đo tốt hơn.

### Nên dùng một trợ lý cho mọi việc hay nhiều trợ lý?

Một trợ lý thì đơn giản hơn, và nhiều người dùng một mô hình cân bằng là đủ. Thêm một trợ lý thứ hai cho việc riêng như tài liệu dài hoặc lập trình chỉ hợp lý khi bạn có bằng chứng nó giúp ích.

### Bao lâu nên xem lại lựa chọn?

Mỗi tháng hoặc mỗi quý là đủ với đa số người. Xem sớm hơn nếu giá, chính sách hoặc công việc của bạn thay đổi.
