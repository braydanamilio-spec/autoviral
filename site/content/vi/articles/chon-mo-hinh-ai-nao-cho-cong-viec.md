---
id: choosing-an-ai-model
title: Chọn mô hình AI nào cho công việc: đi từ nhiệm vụ
description: Chọn mô hình AI nào cho công việc? Đi từ nhiệm vụ, ngữ cảnh, chi phí và rủi ro tới lựa chọn hợp lý, không cần chạy theo mỗi bản phát hành mới.
date: 2026-12-31
publish_at: 2026-12-31T01:00
order: 129
category: basics
tags: chọn mô hình AI|so sánh|chi phí
tagkeys: choose-model|comparison|cost
flow: Mô tả nhiệm vụ>Xác định ràng buộc>Thử trên 3 ví dụ thật>So sánh kết quả và chi phí>Chốt và xem lại định kỳ
glance: Câu hỏi đầu tiên=Nhiệm vụ của bạn là gì|Cách kiểm tra=Thử 3 ví dụ thật của bạn|Tần suất xem lại=Vài tháng một lần
anchors: chọn mô hình AI nào cho công việc|chọn mô hình AI|nên dùng mô hình AI nào|chọn AI phù hợp công việc
sources: Anthropic - Models overview|https://docs.anthropic.com/en/docs/about-claude/models/overview;;OpenAI - Models|https://platform.openai.com/docs/models;;Google - Gemini API models|https://ai.google.dev/gemini-api/docs/models;;NIST - AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, tokens, caching, context
level: Trung cấp
verified: 2026-12-31
---

Chiều thứ Sáu, nhóm của Quân họp về chuyện "đổi sang mô hình mới". Một bạn nói mô hình A vừa ra, vượt mặt mọi bảng xếp hạng. Một bạn khác đã đọc bài so sánh nói mô hình B rẻ hơn nhiều. Cuối cùng cả nhóm đổi qua đổi lại ba lần trong hai tháng, mất công cập nhật prompt mà chất lượng công việc gần như không đổi. Quân rút ra: họ đã chọn theo tin tức, thay vì chọn theo nhiệm vụ.

Bài này đưa ra một lối đi để **chọn mô hình AI nào cho công việc** của bạn: bắt đầu từ nhiệm vụ, qua các ràng buộc, rồi thử trên dữ liệu thật. Mình không đưa danh sách "mô hình tốt nhất" vì nó lỗi thời rất nhanh. Thay vào đó là khung ra quyết định bạn dùng được ở bất kỳ thời điểm nào, kể cả khi tên mô hình đã khác.

## Trước hết: sản phẩm khác mô hình

Người dùng thường nhầm hai thứ. **Sản phẩm** là ứng dụng bạn mở, như ChatGPT, Claude hay Gemini. **Mô hình** là bộ máy bên dưới, và một sản phẩm thường cung cấp nhiều mô hình với mức cân bằng khác nhau giữa chất lượng, tốc độ và giá. Các nhà cung cấp mô tả điều này trong trang tài liệu mô hình của họ, như danh sách mô hình của [Anthropic](https://docs.anthropic.com/en/docs/about-claude/models/overview), [OpenAI](https://platform.openai.com/docs/models) và [Google](https://ai.google.dev/gemini-api/docs/models), nên khi cần chi tiết hiện hành hãy mở các trang đó.

Vì tên và phiên bản thay đổi liên tục, hãy nghĩ theo "nhóm năng lực" thay vì tên riêng:

- **Mô hình nhỏ, nhanh**: phù hợp việc đơn giản, lặp lại, cần phản hồi tức thì và chi phí thấp.
- **Mô hình cân bằng**: lựa chọn mặc định cho phần lớn công việc văn phòng.
- **Mô hình mạnh nhất hoặc chuyên suy luận**: dùng cho việc phức tạp, nhiều bước, nơi sai sót tốn kém, thường chậm hơn và đắt hơn.

## Bước 1: Mô tả nhiệm vụ cụ thể

"Cần AI tốt" không phải nhiệm vụ. Hãy viết một câu theo mẫu: "Tôi cần [động từ] [đối tượng] cho [người dùng], với mức chính xác [mức]."

Ví dụ: "Tôi cần phân loại email khách hàng thành năm nhóm cho đội hỗ trợ, chấp nhận sai thỉnh thoảng nhưng cần nhanh." Nhiệm vụ này cần mô hình nhỏ, nhanh. Một ví dụ khác: "Tôi cần soát hợp đồng và liệt kê điều khoản rủi ro, sai sót rất tốn kém." Nhiệm vụ này cần mô hình mạnh cộng với người kiểm tra.

## Bước 2: Xác định năm ràng buộc

| Ràng buộc | Câu hỏi | Ảnh hưởng đến lựa chọn |
| --- | --- | --- |
| Độ khó | Việc đơn giản hay nhiều bước, cần lập luận? | Việc khó thường cần mô hình mạnh hơn |
| Độ dài đầu vào | Bạn cần đọc tài liệu dài đến đâu? | Cần cửa sổ ngữ cảnh đủ lớn, xem [cửa sổ ngữ cảnh](@guide:context) |
| Tốc độ | Người dùng chờ trực tiếp hay chạy nền? | Việc chờ trực tiếp ưu tiên nhanh |
| Chi phí | Dùng thủ công hay hàng nghìn lượt mỗi ngày? | Khối lượng lớn nhạy cảm với giá theo token |
| Rủi ro và dữ liệu | Có dữ liệu nhạy cảm hoặc quyết định quan trọng không? | Cần kiểm tra điều khoản dữ liệu và người duyệt |

Về chi phí, nền tảng là [token](@guide:tokens): bạn thường trả theo lượng đầu vào và đầu ra. Với prompt dài lặp lại, [prompt caching](@guide:caching) có thể giảm chi phí ở những nhà cung cấp hỗ trợ, nhưng quy tắc cụ thể khác nhau, hãy đọc tài liệu hiện hành. Con số giá nên lấy từ trang giá chính thức, không từ bài viết cũ.

## Bước 3: Chọn hai đến ba ứng viên

Đừng thử cả chục mô hình. Hãy chọn:

1. Một mô hình cân bằng của nhà cung cấp bạn đã quen.
2. Một mô hình nhỏ hơn, rẻ hơn của cùng nhà cung cấp, để xem có đủ dùng không.
3. Một ứng viên từ nhà cung cấp khác, nếu bạn không muốn lệ thuộc một nơi.

Nếu bạn đang chọn giữa các trợ lý cho công việc lập trình hay trò chuyện, hai bài [ChatGPT hay Claude cho lập trình](@guide:chatgpt-vs-claude-coding) và [hướng dẫn Gemini cho người mới](@guide:gemini-beginner-guide) cho thêm bối cảnh, còn bài [so sánh ChatGPT, Claude, Gemini](@guide:compare) cho cái nhìn tổng quan.

## Bước 4: Thử trên ba ví dụ thật của bạn

Bảng xếp hạng và điểm benchmark đo những bài kiểm tra chung, không phải việc của bạn. Đây là cách kiểm tra ngắn gọn:

1. Chọn ba ví dụ thật: một dễ, một trung bình, một khó hoặc có bẫy. Ẩn danh dữ liệu nhạy cảm trước.
2. Dùng cùng một prompt cho từng mô hình ứng viên.
3. Chấm theo vài tiêu chí bạn đặt trước: đúng ý, đúng định dạng, có bịa không, giọng văn có hợp không.
4. Ghi lại thời gian chờ và ước tính chi phí theo số token đã dùng.
5. Chọn mô hình rẻ nhất, nhanh nhất mà vẫn đạt tiêu chí. Không cần mô hình mạnh nhất nếu mô hình nhỏ đã đủ.

Khi chấm, hãy để ý hiện tượng bịa thông tin, xem [AI bịa thông tin](@guide:hallucination). Một mô hình mạnh vẫn có thể sai, chỉ là sai ít hơn hoặc tinh vi hơn.

## Bước 5: Chốt, ghi lại và xem lại định kỳ

- Ghi lại: nhiệm vụ nào dùng mô hình nào, vì sao, prompt đã dùng, ngày kiểm tra.
- Đặt lịch xem lại vài tháng một lần, hoặc khi chi phí tăng, chất lượng giảm, hay nhà cung cấp thông báo thay đổi lớn.
- Giữ prompt đủ độc lập để đổi mô hình mà không phải viết lại từ đầu.
- Với việc quan trọng, vẫn cần người duyệt kết quả. Tài liệu như [khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework) là điểm tham khảo nếu tổ chức bạn cần quy trình chính thức.

Bạn không cần phản ứng với mỗi bản phát hành mới. Một quy tắc hợp lý: chỉ thử mô hình mới khi có lý do cụ thể, như cần ngữ cảnh dài hơn, chi phí thấp hơn hoặc một tính năng bạn thiếu.

## Những cách chọn nên tránh

- **Chọn theo tên tuổi hoặc tin tức**: mô hình "hot" chưa chắc hợp việc của bạn.
- **Luôn chọn mô hình mạnh nhất**: tốn chi phí và thường chậm hơn mức cần thiết.
- **Chọn chỉ theo giá**: mô hình rẻ làm sai sẽ tốn thời gian sửa hơn số tiền tiết kiệm.
- **Không thử trên dữ liệu thật**: benchmark không phản ánh ngữ cảnh tiếng Việt và tài liệu nội bộ của bạn.
- **Đổi liên tục**: mỗi lần đổi đều tốn công cập nhật prompt và kiểm tra lại.

Nếu bạn đang cân nhắc giữa các công cụ miễn phí cho công việc nhỏ, hãy xem [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools) và nhớ rằng giới hạn gói miễn phí cũng nên được đưa vào ràng buộc ở Bước 2.

Để có sẵn bảng so sánh điền tay theo các bước trên, bạn có thể tải [quy trình AI miễn phí](@res:free-workflow) và ghi kết quả ba ví dụ thật của mình vào đó khi so sánh các ứng viên.

## Tóm tắt nhanh

- Phân biệt sản phẩm (ứng dụng) với mô hình (bộ máy bên dưới), và nghĩ theo nhóm năng lực thay vì tên riêng.
- Bắt đầu từ nhiệm vụ cụ thể và năm ràng buộc: độ khó, độ dài đầu vào, tốc độ, chi phí, rủi ro.
- Chọn hai đến ba ứng viên và thử trên ba ví dụ thật, ẩn danh dữ liệu nhạy cảm.
- Chọn mô hình rẻ và nhanh nhất mà vẫn đạt tiêu chí của bạn.
- Ghi lại quyết định và xem lại định kỳ, không đổi theo từng bản phát hành.

## Câu hỏi thường gặp

### Nên chọn mô hình AI nào cho công việc văn phòng hằng ngày?

Với viết email, tóm tắt và soạn báo cáo, mô hình ở nhóm cân bằng của các nhà cung cấp lớn thường là điểm khởi đầu hợp lý. Hãy thử trên vài tài liệu thật của bạn để xem mô hình nhỏ hơn có đủ dùng không, vì nó thường nhanh và rẻ hơn.

### Mô hình mới nhất có luôn tốt hơn không?

Không luôn luôn. Mô hình mới thường có cải tiến, nhưng bạn chỉ biết chắc khi thử trên nhiệm vụ của mình. Chất lượng, tốc độ và chi phí là ba thứ cần cân nhắc cùng nhau.

### Điểm benchmark có đáng tin để chọn mô hình không?

Benchmark hữu ích để biết xu hướng chung, nhưng không đo đúng việc, ngôn ngữ và dữ liệu của bạn. Hãy xem chúng như thông tin tham khảo và dựa vào kết quả trên ví dụ thật.

### Có nên dùng nhiều mô hình cho các việc khác nhau không?

Có thể, nếu khối lượng và chi phí đủ lớn để đáng công. Ví dụ dùng mô hình nhỏ cho phân loại và mô hình mạnh hơn cho phân tích khó. Nhưng đừng làm phức tạp quá sớm, một mô hình cân bằng thường đã đủ cho đa số người dùng cá nhân.

### Bao lâu nên xem lại lựa chọn mô hình?

Vài tháng một lần là hợp lý, hoặc khi chi phí, chất lượng hay điều khoản thay đổi. Việc xem lại có kế hoạch tốt hơn việc đổi theo mỗi tin tức mới.
