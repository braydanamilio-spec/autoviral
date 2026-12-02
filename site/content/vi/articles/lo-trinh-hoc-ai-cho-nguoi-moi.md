---
id: ai-learning-roadmap
title: Lộ trình học AI cho người mới: kế hoạch 30 ngày thực hành
description: Lộ trình học AI cho người mới trong 30 ngày: 4 tuần từ khái niệm nền, viết prompt, đến quy trình tự động và thói quen an toàn, mỗi ngày chỉ cần ít phút.
date: 2027-01-01
publish_at: 2027-01-01T01:00
order: 130
category: basics
tags: lộ trình học AI|người mới|kế hoạch 30 ngày
tagkeys: learning-roadmap|beginners|30-day-plan
flow: Tuần 1 Khái niệm nền>Tuần 2 Viết prompt>Tuần 3 Dữ liệu và công cụ>Tuần 4 Quy trình và an toàn>Chọn một dự án nhỏ
glance: Thời lượng=30 ngày, 20 đến 30 phút mỗi ngày|Yêu cầu=Không cần biết lập trình|Kết quả=Một quy trình AI dùng được cho việc của bạn
anchors: lộ trình học AI cho người mới|lộ trình học AI|học AI từ đầu|bắt đầu học AI
sources: Google - Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Microsoft - Generative AI for Beginners|https://microsoft.github.io/generative-ai-for-beginners/;;Anthropic - Prompt engineering overview|https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview;;NIST - AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, prompts, agents, ai-glossary
level: Người mới bắt đầu
verified: 2027-01-01
---

Đầu năm mới, Khoa tự hứa sẽ "học AI". Anh mở YouTube, thấy hàng trăm video và khóa học với những cái tên như agent, fine-tuning, RAG, rồi đóng tab sau mười lăm phút. Không phải anh thiếu thời gian, mà là thiếu một con đường: biết hôm nay học gì, mai học gì, và học đến đâu thì đủ dùng cho công việc.

Bài này là **lộ trình học AI cho người mới** chia thành bốn tuần, mỗi ngày khoảng 20 đến 30 phút. Bạn không cần biết lập trình và không cần trả phí để bắt đầu. Điểm khác của lộ trình này là mỗi tuần đều kết thúc bằng một sản phẩm nhỏ do bạn tự làm, để cuối tháng bạn có một quy trình dùng được cho chính công việc của mình, thay vì chỉ có thêm vài khái niệm trong đầu.

## Nguyên tắc của lộ trình

Trước khi vào từng tuần, hãy nhớ bốn nguyên tắc:

- **Học bằng việc thật của bạn**: chọn một công việc lặp lại, ví dụ viết email hay tóm tắt tài liệu, và dùng nó làm đề bài cả tháng.
- **Khái niệm đi cùng thực hành**: mỗi khái niệm đều thử ngay trên một công cụ.
- **Ít mà đều**: hai mươi phút mỗi ngày hiệu quả hơn năm tiếng cuối tuần.
- **Tin nhưng kiểm tra**: AI có thể sai, và thói quen kiểm tra là kỹ năng cốt lõi nhất.

Công cụ và gói miễn phí thay đổi nhanh, vì vậy hãy xem trang giá hiện tại. Danh sách gợi ý có trong bài [công cụ AI miễn phí tốt nhất](@guide:best-free-ai-tools). Chọn một trợ lý (ChatGPT, Claude hoặc Gemini) và dùng nó xuyên suốt tháng đầu để khỏi bị phân tâm.

## Tuần 1: Nền tảng, hiểu AI đang làm gì (ngày 1 đến 7)

Mục tiêu: nói được bằng lời của mình AI trả lời như thế nào và vì sao nó đôi khi sai.

1. **Ngày 1 đến 2**: đọc [LLM là gì](@guide:llm-explained) và bài [thuật ngữ AI thông dụng](@guide:ai-glossary). Chỉ cần nhớ khung chung, chưa cần nhớ hết từ.
2. **Ngày 3**: tìm hiểu [token](@guide:tokens). Dán một đoạn văn vào công cụ đếm token và xem số token thay đổi thế nào.
3. **Ngày 4**: đọc về [cửa sổ ngữ cảnh](@guide:context). Thử dán một văn bản dài rồi hỏi về chi tiết ở đầu và ở cuối.
4. **Ngày 5**: đọc [AI bịa thông tin](@guide:hallucination). Hỏi AI một câu về một chủ đề bạn rất rành và tìm lỗi.
5. **Ngày 6 đến 7**: làm sản phẩm tuần 1, một trang ghi chú gồm năm khái niệm, mỗi khái niệm một ví dụ từ công việc của bạn.

Nếu muốn học thêm theo hệ thống, khóa [Machine Learning Crash Course của Google](https://developers.google.com/machine-learning/crash-course) và bộ [Generative AI for Beginners của Microsoft](https://microsoft.github.io/generative-ai-for-beginners/) là hai tài liệu miễn phí, dành thời gian khi bạn muốn đi sâu. Chúng không bắt buộc trong lộ trình này.

## Tuần 2: Viết prompt, nói chuyện với AI hiệu quả (ngày 8 đến 14)

Mục tiêu: biến yêu cầu mơ hồ thành yêu cầu rõ ràng, và lưu lại các khung dùng được.

- **Ngày 8 đến 9**: đọc [cách viết prompt tốt hơn](@guide:prompts) và [hướng dẫn prompt engineering](@guide:prompt-engineering-guide). Nhớ năm thành phần: bối cảnh, nhiệm vụ, đầu vào, định dạng, ràng buộc.
- **Ngày 10 đến 11**: lấy một công việc thật và viết lại cùng một prompt ba lần, mỗi lần rõ hơn. So sánh kết quả.
- **Ngày 12**: thử cho ví dụ mẫu trong prompt và so với không có ví dụ. Xem [tài liệu prompt engineering của Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) để biết kỹ thuật này.
- **Ngày 13 đến 14**: tạo ba khung prompt cho ba việc lặp lại của bạn. Đó là sản phẩm tuần 2.

Bạn có thể tải [bộ checklist viết prompt](@res:prompts) để làm điểm tựa trong tuần này.

## Tuần 3: Đưa dữ liệu và công cụ vào, từ trả lời sang làm việc (ngày 15 đến 21)

Mục tiêu: hiểu cách AI làm việc với tài liệu của bạn và các công cụ bên ngoài.

| Ngày | Chủ đề | Việc cần làm |
| --- | --- | --- |
| 15 đến 16 | Tài liệu của bạn | Đính kèm một tài liệu và hỏi đáp, xem [RAG cho người mới](@guide:rag) để hiểu cơ chế |
| 17 | Giảm chi phí | Đọc [prompt caching](@guide:caching), chỉ cần hiểu ý tưởng |
| 18 đến 19 | Agent | Đọc [AI agent là gì](@guide:agents), phân biệt chat, workflow và agent |
| 20 | Tự động hóa | Xem [n8n cho người mới](@guide:n8n-tutorial-beginners), chưa cần làm, chỉ cần biết khả năng |
| 21 | Sản phẩm tuần 3 | Chọn một việc và vẽ ra các bước: chỗ nào AI làm, chỗ nào bạn làm |

Điểm quan trọng: chưa cần tự động hóa mọi thứ. Nhiều người nên dừng ở "AI nháp, tôi duyệt" cho đến khi quy trình ổn định.

## Tuần 4: Quy trình, an toàn và dự án đầu tiên (ngày 22 đến 30)

Mục tiêu: có một quy trình hoàn chỉnh cho việc của bạn, kèm thói quen an toàn.

1. **Ngày 22 đến 23**: đọc [dùng AI an toàn](@guide:safety). Rà soát cài đặt dữ liệu của tài khoản AI bạn đang dùng, và đặt quy tắc không dán dữ liệu nhạy cảm.
2. **Ngày 24 đến 26**: dựng quy trình thử nghiệm cho việc đã chọn ở ngày 21: đầu vào, prompt, bước kiểm tra của con người, đầu ra.
3. **Ngày 27 đến 28**: chạy quy trình trên ba trường hợp thật. Ghi lại chỗ sai và sửa prompt hoặc quy trình.
4. **Ngày 29**: đo thời gian tiết kiệm bằng cách so sánh với lúc chưa dùng AI. Dùng số liệu của chính bạn, đừng lấy từ bài viết khác.
5. **Ngày 30**: viết một trang tổng kết: quy trình hoạt động thế nào, giới hạn nào còn đó, bước tiếp theo là gì.

Để khung quy trình có sẵn, hãy tải [quy trình AI miễn phí](@res:free-workflow) và điền theo dự án của bạn.

## Sau 30 ngày: học tiếp theo hướng nào

Tùy mục tiêu của bạn, hãy chọn một hướng và tiếp tục:

- **Công việc văn phòng và viết lách**: mở rộng thư viện khung prompt, thử các quy trình viết có kiểm chứng.
- **Làm nội dung**: kết hợp tạo ảnh, video và kịch bản với quy trình biên tập có người duyệt.
- **Tự động hóa**: bắt đầu với một quy trình nhỏ trong n8n hoặc công cụ tương tự, giữ bước duyệt của con người.
- **Kỹ thuật**: tìm hiểu API, RAG và agent ở mức triển khai, hoặc thử các trợ lý lập trình.

Với tổ chức, [khung quản lý rủi ro AI của NIST](https://www.nist.gov/itl/ai-risk-management-framework) là tài liệu tham khảo về cách nhìn rủi ro một cách có hệ thống.

## Những cái bẫy thường gặp khi tự học AI

- **Nhảy qua nhảy lại giữa các công cụ**: hãy gắn bó với một công cụ trong tháng đầu.
- **Sưu tầm khóa học mà không làm**: mỗi tuần phải có sản phẩm nhỏ.
- **Tin tuyệt đối vào kết quả**: luôn kiểm tra số liệu và nguồn.
- **Học quá sâu quá sớm**: bạn chưa cần biết toán đằng sau mô hình để dùng AI hiệu quả.
- **Quên tính thực tế**: mục tiêu là giải quyết việc của bạn, không phải học mọi thứ.

## Tóm tắt nhanh

- Lộ trình 30 ngày chia bốn tuần: khái niệm nền, viết prompt, dữ liệu và công cụ, quy trình và an toàn.
- Mỗi tuần kết thúc bằng một sản phẩm nhỏ gắn với công việc thật của bạn.
- Dùng một công cụ xuyên suốt tháng đầu, và xem trang giá hiện tại vì gói miễn phí thay đổi.
- Kỹ năng quan trọng nhất là kiểm tra kết quả và bảo vệ dữ liệu, không phải thuộc nhiều thuật ngữ.
- Sau 30 ngày, chọn một hướng và đào sâu theo mục tiêu của bạn.

## Câu hỏi thường gặp

### Người không biết lập trình có học AI được không?

Được. Để dùng AI trong công việc, bạn chủ yếu cần biết viết yêu cầu rõ ràng, kiểm tra kết quả và hiểu giới hạn. Lập trình chỉ cần khi bạn muốn tự xây ứng dụng, và vẫn có thể học sau.

### Mỗi ngày nên học bao lâu?

Khoảng 20 đến 30 phút là đủ nếu bạn đều đặn và luôn thực hành bằng việc thật. Học ít nhưng đều thường hiệu quả hơn học dồn.

### Có cần trả tiền để theo lộ trình này không?

Không bắt buộc. Bạn có thể bắt đầu với gói miễn phí của các trợ lý phổ biến. Gói miễn phí có giới hạn thay đổi theo thời gian, nên hãy xem trang giá hiện hành, và chỉ cân nhắc trả phí khi bạn thấy giới hạn thực sự cản trở công việc.

### Nên học ChatGPT, Claude hay Gemini trước?

Bất kỳ cái nào cũng được, vì kỹ năng nền như viết prompt, kiểm tra kết quả và bảo vệ dữ liệu áp dụng cho cả ba. Hãy chọn cái bạn thấy dễ tiếp cận nhất và dùng xuyên suốt tháng đầu. Về sau bạn có thể thử các công cụ khác.

### Học xong 30 ngày rồi thì làm gì tiếp?

Chọn một dự án thật gắn với công việc và mở rộng dần, ví dụ thêm khung prompt, tự động hóa một bước, hoặc đào sâu một chủ đề như RAG hay agent. Hãy lặp lại việc đo kết quả bằng số liệu của chính bạn để biết điều gì thật sự hiệu quả.
