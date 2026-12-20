---
id: video-ai-glossary
title: 12 từ AI, mỗi từ một bức tranh
description: 12 từ AI, mỗi từ một bức tranh. Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-20
order: 900
category: basics
flow: Văn bản đi vào>Bộ não>Công việc>Nâng cấp>Đi sâu hơn
glance: Video=4:33, 7 chương|Nguồn=4 tài liệu gốc|Kiểm chứng=2026-12-20
sources: Machine Learning Glossary / Google for Developers|https://developers.google.com/machine-learning/glossary;;Glossary - Claude Platform Docs|https://platform.claude.com/docs/en/about-claude/glossary;;LLMs: Fine-tuning, distillation, and prompt engineering / Machine Learning / Google for Developers|https://developers.google.com/machine-learning/crash-course/llm/tuning;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Người mới bắt đầu
verified: 2026-12-20
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: 12-tu-ai-moi-tu-mot-buc-tranh
status: draft_post
---

Mười hai từ AI bạn nghe hằng ngày. Giải thích được sáu không? Cuối video, cả mười hai, mỗi từ một hình.

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Thiếu những từ này, tên công cụ và tiêu đề nghe như tiếng ồn. Có chúng, lời quảng cáo kiểm chứng được.

Mọi định nghĩa lấy từ bốn nguồn đã công bố: hai bảng thuật ngữ của Google và Anthropic, cùng hai hướng dẫn.

Đây là bản đồ bốn nhóm: văn bản đi vào, bộ não, công việc, và các nâng cấp.

Mỗi nhóm có ba từ, nên bốn nhóm thành mười hai. Mỗi từ một hình, bắt đầu ngay bây giờ.

## Phần 1: Văn bản đi vào

*Trong video: 0:23–1:12*

Từ thứ nhất: token. Bảng thuật ngữ Google gọi nó là đơn vị nhỏ nhất mà mô hình ngôn ngữ đọc và dự đoán.

> Đơn vị nhỏ nhất mô hình đọc.

Cụm dogs like cats là ba token từ. Còn riêng chữ dogs có thể tách thành dog và s.

Cắt theo ký tự thì bike fish là chín token, vì khoảng trắng cũng được tính là một.

> **9 TOKEN**: bike fish, cắt theo ký tự ([nguồn](https://developers.google.com/machine-learning/glossary))

Vậy có ba cách cắt văn bản: theo từ, theo ký tự, hoặc theo từ con. Cùng văn bản, số đếm khác nhau.

- Cả từ
- Từng ký tự
- Từ con

Từ thứ hai: prompt. Là bất kỳ văn bản nào bạn nhập vào mô hình ngôn ngữ lớn để định hướng cách nó hoạt động.

> Văn bản định hướng mô hình.

Prompt dài bao nhiêu? Có thể ngắn như một cụm từ, hoặc dài như cả một cuốn tiểu thuyết.

> **CỤM TỪ → TIỂU THUYẾT**: độ dài của một prompt ([nguồn](https://developers.google.com/machine-learning/glossary))

Bảng thuật ngữ nêu bốn loại: câu hỏi, chỉ dẫn, vai trò, hoặc nửa câu để hoàn thành.

- Câu hỏi: chim bồ câu bay nhanh cỡ nào?
- Chỉ dẫn: viết một bài thơ vui
- Vai trò: giải thích cho tiến sĩ vật lý
- Nửa câu: Thủ tướng sống tại

Từ thứ ba: cửa sổ ngữ cảnh, context window. Là số token mô hình xử lý được trong một prompt.

1. Prompt đếm bằng token
2. Vừa cửa sổ
3. Mô hình dùng được

*Đếm bằng token*

Anthropic gọi cửa sổ ngữ cảnh là bộ nhớ làm việc của mô hình. Cửa sổ càng lớn, chứa càng nhiều chữ.

> Bộ nhớ làm việc của mô hình.

Đừng nhầm với dữ liệu huấn luyện. Cửa sổ được đọc ngay bây giờ; kho dữ liệu đã được học từ trước.

| Kho huấn luyện | Cửa sổ ngữ cảnh |
| --- | --- |
| Đống văn bản khổng lồ | Bộ nhớ làm việc |
| Thấy lúc huấn luyện | Đọc ngay bây giờ |
| Không phải cửa sổ | Đếm bằng token |

{{still:1}}

## Phần 2: Bộ não

*Trong video: 1:12–2:00*

Từ thứ tư: model, mô hình. Google nói đó là cấu trúc toán học nhận đầu vào và trả về đầu ra.

1. Đầu vào
2. Mô hình
3. Đầu ra

*Vào một, ra một*

Nói đơn giản, mô hình là tham số cộng cấu trúc: hai phần cần có để đưa ra dự đoán.

- Tham số
- Cấu trúc
- Cùng nhau: dự đoán

Và nó là một đối tượng. Bảng thuật ngữ nói bạn có thể lưu, khôi phục hoặc sao chép nó.

> Lưu. Khôi phục. Sao chép.

Từ thứ năm: tham số, parameter. Là trọng số và độ lệch mô hình tự học khi huấn luyện, không gõ tay.

- Trọng số và độ lệch
- Học khi huấn luyện
- Không gõ tay

Bao nhiêu? Bảng thuật ngữ chỉ nói mô hình ngôn ngữ lớn có số lượng rất cao.

> **RẤT CAO**: tham số trong LLM, theo bảng thuật ngữ ([nguồn](https://developers.google.com/machine-learning/glossary))

Ví dụ nhỏ của bảng thuật ngữ: đầu ra y bằng độ lệch b, cộng trọng số nhân đầu vào.

Vậy b, w một và w hai là tham số, học một lần. Các giá trị x là đầu vào, đưa vào mỗi lần.

| Tham số | Đầu vào |
| --- | --- |
| b, w1, w2 | x1, x2 |
| Học khi huấn luyện | Đưa vào mỗi lần |

{{still:2}}

Từ thứ sáu: huấn luyện, training. Đọc một ví dụ, chỉnh tham số một chút, rồi sang ví dụ tiếp theo.

1. Đọc một ví dụ
2. Chỉnh tham số
3. Ví dụ tiếp theo

*Dần dần, từng ví dụ*

Bao nhiêu lần? Mỗi ví dụ có thể được dùng từ vài lần đến hàng tỷ lần.

> **HÀNG TỶ**: số lần một ví dụ có thể được dùng ([nguồn](https://developers.google.com/machine-learning/glossary))

Anthropic mô tả tiền huấn luyện: học từ kho dữ liệu lớn không gắn nhãn để dự đoán từ tiếp theo.

> Dự đoán từ tiếp theo.

## Phần 3: Công việc

*Trong video: 2:00–2:55*

Từ thứ bảy: suy luận, inference. Dùng mô hình đã huấn luyện để tạo câu trả lời cho prompt của bạn.

> Mô hình đã học, đang trả lời.

Huấn luyện tạo ra mô hình từ các ví dụ. Suy luận đưa mô hình hoàn chỉnh vào làm việc với prompt của bạn.

| Huấn luyện | Suy luận |
| --- | --- |
| Đọc nhiều ví dụ | Nhận prompt của bạn |
| Chỉnh tham số | Dùng mô hình đã học |
| Tạo ra mô hình | Tạo câu trả lời |

Suy luận gồm ba bước: prompt của bạn đi vào, mô hình đã huấn luyện chạy, câu trả lời đi ra.

1. Prompt của bạn
2. Mô hình đã học
3. Câu trả lời

*Mô hình đang làm việc*

Từ thứ tám: ảo giác, hallucination. Kết quả nghe có vẻ hợp lý nhưng sai về sự thật.

> Nghe đúng. Thực tế sai.

Ví dụ của Google: mô hình nói một vị tổng thống nổi tiếng mất năm một nghìn tám trăm sáu mươi lăm. Tự tin, và sai.

> **1865**: một năm mất sai, ví dụ trong bảng thuật ngữ ([nguồn](https://developers.google.com/machine-learning/glossary))

Hướng dẫn của Anthropic nêu ba cách sửa: cho phép nói không biết, yêu cầu trích dẫn nguyên văn, kiểm chứng sự thật quan trọng.

- Cho phép nói không biết
- Yêu cầu trích nguyên văn
- Kiểm chứng sự thật quan trọng

Dù vậy, hướng dẫn nói các kỹ thuật này giảm ảo giác nhưng không loại bỏ hoàn toàn.

> **GIẢM ≠ KHÔNG**: ảo giác giảm đi, không biến mất ([nguồn](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Từ thứ chín: embedding. Một mảng số mô tả một đầu vào, mỗi mục một danh sách.

> Một danh sách số cho mỗi thứ.

Bảng thuật ngữ hình dung một mảng cho mỗi loài trong bảy mươi ba nghìn loài cây, kể cả cây bao báp.

> **73.000**: loài cây, mỗi loài một danh sách số ([nguồn](https://developers.google.com/machine-learning/glossary))

Thứ giống nhau có số giống nhau. Cây gỗ đỏ và cây sequoia nằm gần; gỗ đỏ và cây dừa thì xa hơn.

| Giống nhau | Ít giống hơn |
| --- | --- |
| Gỗ đỏ | Gỗ đỏ |
| Sequoia | Cây dừa |
| Số gần nhau | Số xa nhau |

{{still:3}}

Một điều cần lưu ý: các số đổi mỗi lần bạn huấn luyện lại mô hình, nên mảng cũ và mới khác nhau.

1. Huấn luyện
2. Embedding
3. Huấn luyện lại: số mới

*Không cố định mãi*

## Phần 4: Nâng cấp

*Trong video: 2:55–3:41*

Từ thứ mười: fine-tuning. Lượt huấn luyện thứ hai, theo từng nhiệm vụ, trên mô hình đã tiền huấn luyện.

1. Tiền huấn luyện
2. Fine-tuning
3. Một nhiệm vụ cụ thể

*Lượt hai cho một việc*

Lượt một: bộ dữ liệu chung rất lớn. Lượt hai: vài trăm hoặc vài nghìn ví dụ cho một việc.

| Tiền huấn luyện | Fine-tuning |
| --- | --- |
| Dữ liệu chung rất lớn | Vài trăm đến vài nghìn |
| Kỹ năng rộng | Một nhiệm vụ |

Việc mẫu của bảng thuật ngữ là trả lời câu hỏi y khoa. Và mô hình đã tinh chỉnh giữ nguyên kích thước.

- Việc: câu hỏi y khoa
- Ví dụ tập trung
- Kích thước mô hình không đổi

Từ thứ mười một: agent. Phần mềm suy luận về yêu cầu của bạn, rồi lập kế hoạch và hành động thay bạn.

> Lập kế hoạch. Làm. Cho bạn.

Ba bước: suy luận về việc, lập các bước, thực hiện hành động. Chatbot trả lời; agent hành động.

1. Suy luận về việc
2. Lập các bước
3. Làm thay bạn

*Phần mềm hành động thay bạn*

Prompt xin chữ. Agent được giao một mục tiêu. Lời khuyên của chúng tôi: xem kỹ các hành động của nó.

| Prompt | Agent |
| --- | --- |
| Xin chữ | Được giao mục tiêu |
| Bạn tự hành động | Tự làm các bước |

{{still:4}}

Từ thứ mười hai: RAG, tạo sinh tăng cường truy xuất. Nó đặt câu trả lời trên kiến thức lấy sau huấn luyện.

1. Đặt câu hỏi
2. Truy xuất nguồn tin cậy
3. Trả lời dựa vào đó

*Kiến thức thêm sau huấn luyện*

Hình dung nhé: bạn hỏi, nó truy xuất tài liệu tin cậy, đưa vào cửa sổ ngữ cảnh, rồi trả lời.

Google nêu bốn lý do: câu trả lời đúng hơn, kiến thức mới, kiến thức thay đổi được, và nguồn được trích dẫn.

- Câu trả lời đúng hơn
- Kiến thức chưa được huấn luyện
- Kiến thức bạn thay đổi được
- Câu trả lời trích nguồn

## Phần 5: Đi sâu hơn

*Trong video: 3:41–4:07*

Nhầm lẫn một: prompt không đụng đến tham số. Fine-tuning thay đổi chúng, và mô hình giữ nguyên kích thước.

| Dùng prompt | Fine-tune |
| --- | --- |
| Ví dụ hoặc chỉ dẫn | Huấn luyện trên dữ liệu |
| Tham số giữ nguyên | Tham số được tinh chỉnh |

{{still:5}}

Nhầm lẫn hai, thứ tự: tiền huấn luyện để dự đoán từ, fine-tune cho một việc, rồi suy luận trên prompt của bạn.

1. Tiền huấn luyện
2. Fine-tune
3. Suy luận

*Học trước, trả lời sau*

Nhầm lẫn ba: RAG thêm sự thật lúc trả lời. Fine-tuning thay đổi chính mô hình.

| RAG | Fine-tuning |
| --- | --- |
| Lấy tài liệu lúc chạy | Huấn luyện thêm ví dụ |
| Có thể trích nguồn | Tinh chỉnh tham số |

Từ cũng đổi nghĩa giữa các lĩnh vực: suy luận có nghĩa khác trong thống kê; agent, trong học tăng cường.

- Suy luận: cũng là thuật ngữ thống kê
- Agent: cũng là thuật ngữ học tăng cường

Một giới hạn thành thật: bảng thuật ngữ chỉ định nghĩa ngắn, và mỗi hãng diễn đạt khác nhau. Hãy kiểm tra nguồn khi cần.

> Định nghĩa ngắn, không phải tất cả.

## Phần 6: Lần sau bạn giải thích được cả mười hai

*Trong video: 4:07–4:33*

Tập sau: cửa sổ ngữ cảnh, nhìn kỹ hơn.

> Tiếp theo: cửa sổ ngữ cảnh

Tóm lại bốn nhóm: văn bản đi vào, bộ não, công việc, và các nâng cấp.

- Văn bản: token, prompt, cửa sổ
- Bộ não: model, tham số, huấn luyện
- Việc: suy luận, ảo giác, embedding
- Nâng cấp: fine-tuning, agent, RAG

Hãy thử ngay hôm nay: chọn một từ, nhớ lại hình của nó, rồi giải thích cho bạn bè trong một câu.

1. Chọn một từ
2. Nhớ lại hình
3. Giải thích 1 câu

*Dạy lại để nhớ lâu*

{{still:6}}

Tóm lại, sáu từ từng mơ hồ lúc đầu, giờ cả mười hai đều có một hình bạn giải thích được.

> 12 từ, 12 hình.

## Đi sâu hơn

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| 9 TOKEN | bike fish, cắt theo ký tự | [developers.google.com](https://developers.google.com/machine-learning/glossary) |
| 1865 | một năm mất sai, ví dụ trong bảng thuật ngữ | [developers.google.com](https://developers.google.com/machine-learning/glossary) |
| 73.000 | loài cây, mỗi loài một danh sách số | [developers.google.com](https://developers.google.com/machine-learning/glossary) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-20: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo và hình ảnh dựng bằng mã; nội dung đã đối chiếu với tài liệu gốc. Các ví dụ ghi là ví dụ trong bảng thuật ngữ được lấy từ nguồn.

## Điểm chính

- Đơn vị nhỏ nhất mô hình đọc.
- Vào một, ra một
- Mô hình đã học, đang trả lời.
- Lượt hai cho một việc
- Học trước, trả lời sau
- Tiếp theo: cửa sổ ngữ cảnh

## Câu hỏi thường gặp

### Khi thiếu từ và Khi có từ khác nhau thế nào?

Thiếu những từ này, tên công cụ và tiêu đề nghe như tiếng ồn. Có chúng, lời quảng cáo kiểm chứng được.

### Kho huấn luyện và Cửa sổ ngữ cảnh khác nhau thế nào?

Đừng nhầm với dữ liệu huấn luyện. Cửa sổ được đọc ngay bây giờ; kho dữ liệu đã được học từ trước.

### Tham số và Đầu vào khác nhau thế nào?

Vậy b, w một và w hai là tham số, học một lần. Các giá trị x là đầu vào, đưa vào mỗi lần.

### Huấn luyện và Suy luận khác nhau thế nào?

Huấn luyện tạo ra mô hình từ các ví dụ. Suy luận đưa mô hình hoàn chỉnh vào làm việc với prompt của bạn.

### Giống nhau và Ít giống hơn khác nhau thế nào?

Thứ giống nhau có số giống nhau. Cây gỗ đỏ và cây sequoia nằm gần; gỗ đỏ và cây dừa thì xa hơn.
