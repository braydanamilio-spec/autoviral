---
id: video-prompt-writing
title: Viết lời nhắc cho AI sao cho hiệu quả: 1 khung và 1 bài thử
description: Viết lời nhắc cho AI sao cho hiệu quả: 1 khung và 1 bài thử. Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-15
order: 900
category: basics
flow: Nói rõ việc cần làm>Ví dụ và cấu trúc>Đi sâu: tài liệu dài>Thử trước khi tin>Khi nào nên sửa cách khác
glance: Video=4:30, 7 chương|Nguồn=3 tài liệu gốc|Kiểm chứng=2026-12-15
sources: Prompting best practices - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Prompt engineering / OpenAI API|https://developers.openai.com/api/docs/guides/prompt-engineering;;[2307.03172] Lost in the Middle: How Language Models Use Long Contexts|https://arxiv.org/abs/2307.03172
level: Người mới bắt đầu
verified: 2026-12-15
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: viet-loi-nhac-cho-ai-sao-cho-hieu
status: draft_post
---

Câu hỏi đặt cuối: tốt hơn tới ba mươi phần trăm. Vì sao thứ tự lại quan trọng?

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Con số đó đến từ thử nghiệm riêng của một hãng, không phải nghiên cứu độc lập. Dù vậy, cấu trúc rõ ràng đổi được kết quả.

Ví dụ minh họa. Viết về đợt giảm giá là mơ hồ. Bản rõ nêu người đọc, độ dài, giọng văn và việc cần làm.

Hôm nay có năm chặng: nói rõ việc cần làm, ví dụ và thẻ, tài liệu dài, một bài thử đơn giản, và các cách sửa khác.

## Phần 1: Nói rõ việc cần làm

*Trong video: 0:20–1:08*

Hướng dẫn của một hãng mô hình nói: hãy coi mô hình như nhân viên mới xuất sắc nhưng chưa biết quy tắc của bạn.

> Giỏi nhưng mới: chưa biết quy tắc của bạn.

Cách thử của họ: đưa lời nhắc cho một đồng nghiệp ít biết bối cảnh. Họ thấy rối thì mô hình cũng sẽ rối.

> **1 ĐỒNG NGHIỆP**: họ làm theo được? thì mới gửi ([nguồn](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))

Cứ làm đúng nghĩa đen: viết lời nhắc, đưa cho đồng nghiệp, rồi viết lại chỗ nào họ bị vướng.

1. Viết lời nhắc
2. Đưa đồng nghiệp
3. Viết lại chỗ vướng

*Cách riêng của chúng tôi để làm phép thử này*

Cụ thể nghĩa là ba điều: định dạng đầu ra, các giới hạn, và đánh số bước khi thứ tự quan trọng.

- Định dạng đầu ra
- Các giới hạn
- Đánh số bước khi thứ tự quan trọng

Muốn nhiều hơn thì phải nói. So sánh: tạo bảng điều khiển, với xin thật nhiều tính năng và tương tác phù hợp.

| Ngắn | Đầy đủ hơn |
| --- | --- |
| Tạo bảng điều khiển phân tích | Tạo bảng điều khiển |
|  | Nhiều tính năng phù hợp |
|  | Vượt mức cơ bản |

{{still:1}}

Hãy thêm lý do, đừng chỉ nêu luật. Đừng chỉ cấm dấu ba chấm; hãy nói rằng công cụ đọc to sẽ đọc câu trả lời.

- Luật: không dùng dấu ba chấm
- Lý do: câu được đọc to
- Công cụ đọc không phát âm được

Vì sao có ích? Có lý do, mô hình hiểu vì sao, và áp dụng được cho cả những trường hợp bạn chưa liệt kê.

1. Luật + lý do
2. Mô hình hiểu vì sao
3. Áp dụng cho ca mới

*Nó suy rộng từ lời giải thích*

Hãy nói nên làm gì, đừng nói đừng làm gì. Thay vì cấm markdown, hãy xin văn xuôi liền mạch, mượt mà.

> Viết thành các đoạn văn xuôi liền mạch.

Ví dụ minh họa: một email xin lỗi. Nêu người đọc, chuyện đã xảy ra, đề nghị của bạn, và tối đa năm câu.

## Phần 2: Ví dụ và cấu trúc

*Trong video: 1:08–1:54*

Ví dụ là một trong những cách đáng tin nhất để lái kết quả. Hướng dẫn gợi ý từ ba đến năm ví dụ.

> **3 ĐẾN 5**: số ví dụ hướng dẫn gợi ý ([nguồn](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))

Ví dụ tốt thì liên quan, đủ đa dạng để phủ cả ca biên, và được bọc trong thẻ, tách khỏi phần hướng dẫn.

- Liên quan
- Đa dạng, có ca biên
- Bọc trong thẻ

Một cái bẫy hay gặp: các ví dụ giống hệt nhau. Mô hình có thể sao chép độ dài hoặc câu mở đầu.

| Giống nhau | Đa dạng |
| --- | --- |
| Cùng độ dài | Độ dài khác nhau |
| Cùng câu mở đầu | Câu mở đầu khác nhau |

{{still:2}}

Hãy trộn các ví dụ: một ca bình thường, một ca khó, và một ca thiếu dữ liệu, để không có gì lặp lại.

- Ca bình thường
- Ca khó
- Thiếu dữ liệu

Dùng thẻ để tách các phần: hướng dẫn, bối cảnh, ví dụ và đầu vào, mỗi phần một thẻ tên rõ ràng.

Đặt tên thẻ rõ ràng và nhất quán, và dùng đúng một tên mỗi khi nhắc tới phần đó.

- Tên rõ ràng
- Tên nhất quán
- Cùng một tên mọi lần

Chỉ một câu về vai trò cũng có ích. Ví dụ trong hướng dẫn: trợ lý lập trình hữu ích, chuyên về Python.

> Bạn là trợ lý lập trình chuyên về Python.

Kết quả sai? Đừng chất thêm chữ. Hãy hỏi: việc chưa rõ, thiếu bối cảnh, hay thiếu một ví dụ?

1. Việc chưa rõ?
2. Thiếu bối cảnh?
3. Thiếu ví dụ?

*Danh sách kiểm của riêng chúng tôi*

Mỗi lần chỉ đổi một thứ. Sửa vai trò, ví dụ và định dạng cùng lúc thì bạn không biết cái nào giúp.

| Đổi cùng lúc | Đổi một thứ |
| --- | --- |
| Vai trò | Chạy lại cùng đầu vào |
| Ví dụ | So với bản cũ |
| Định dạng |  |
| Không rõ nguyên nhân |  |

## Phần 3: Đi sâu: tài liệu dài

*Trong video: 1:54–2:34*

Với đầu vào dài, từ khoảng hai mươi nghìn token trở lên, hãy đặt tài liệu trước và câu hỏi sau cùng.

1. Tài liệu dài
2. Hướng dẫn, ví dụ
3. Câu hỏi sau cùng

*Từ khoảng 20.000 token trở lên*

Cùng nội dung, hai thứ tự: câu hỏi trước rồi đến nhiều trang tài liệu, hoặc tài liệu trước và câu hỏi cuối.

| Câu hỏi trước | Câu hỏi sau cùng |
| --- | --- |
| Câu hỏi | Tài liệu dài |
| Rồi tài liệu dài | Rồi câu hỏi |

{{still:3}}

Nhớ ba mươi phần trăm chứ? Đặt câu hỏi ở cuối đã cải thiện chất lượng tới ba mươi phần trăm trong thử nghiệm của hãng.

> **TỚI 30%**: số của hãng, không độc lập ([nguồn](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))

Một nghiên cứu riêng năm hai nghìn không trăm hai mươi ba thấy mô hình thường làm tốt nhất khi thông tin quan trọng ở đầu hoặc cuối.

> Đầu và cuối được dùng tốt hơn phần giữa.

Trong nghiên cứu đó, thông tin nằm giữa một ngữ cảnh dài thường được dùng kém hơn.

- Đầu: dùng tốt
- Giữa: dùng kém hơn
- Cuối: dùng tốt

Nghiên cứu đó thử các mô hình thời đó. Đừng coi là luật ngày nay; hãy tự thử cả hai thứ tự.

| Đừng mặc định | Nên làm |
| --- | --- |
| Mô hình nào cũng vậy | Thử cả hai thứ tự |
| Mãi mãi vẫn đúng | So trên việc thật |

Một mẹo khác: bảo mô hình trích các đoạn liên quan trước, rồi chỉ trả lời dựa trên các trích dẫn đó.

Trích trước giúp mô hình tập trung và bỏ qua phần còn lại. Dù vậy, hãy đối chiếu trích dẫn với bản gốc.

> Trích trước, trả lời sau, rồi kiểm tra trích dẫn.

## Phần 4: Thử trước khi tin

*Trong video: 2:34–3:24*

Một hãng thứ hai khuyên xây bài thử đo hành vi của lời nhắc, và kiểm tra trước mọi thay đổi khi chạy thật.

- Lưu đầu vào mẫu
- Đo kết quả
- Kiểm tra trước khi đổi
- Giữ bản cũ

Vòng lặp rất đơn giản: lưu đầu vào, chạy cả hai bản, chấm điểm mọi kết quả, và giữ bản thắng.

1. Lưu đầu vào
2. Chạy cả hai bản
3. Chấm điểm
4. Giữ bản thắng

*Mỗi lần cùng đầu vào*

Chọn kỹ năm đầu vào: hai ca bình thường, một ca rất dài, một ca thiếu dữ kiện, một ca lạc đề.

Một ví dụ giả định: năm đầu vào nhân hai bản lời nhắc là mười lần chạy. Đủ nhỏ để làm ngay hôm nay.

> **5 × 2 = 10**: giả định: số lần chạy cho một lần so sánh ([nguồn](https://developers.openai.com/api/docs/guides/prompt-engineering))

Chấm mỗi lần chạy bằng bốn câu hỏi: đúng việc, đúng định dạng, không bịa, và độ dài vừa phải.

- Đúng việc?
- Đúng định dạng?
- Có bịa gì không?
- Độ dài vừa?

Bốn phép kiểm trên năm đầu vào cho hai mươi kết quả mỗi bản. Đó là điểm của bạn trên hai mươi.

1. 5 đầu vào
2. × 4 phép kiểm
3. = 20 kết quả

*Cho mỗi bản lời nhắc*

Một bảng điểm minh họa: bản A đạt mười hai trên hai mươi phép kiểm, bản B đạt mười bảy trên hai mươi.

Vậy chọn B, nhưng hãy đọc ba phép kiểm nó trượt. Những lỗi đó cho biết bạn cần sửa gì tiếp.

> B đạt 17 trên 20. Đọc 3 lỗi của nó.

Chính hãng đó khuyên ghim một bản chụp mô hình cụ thể khi chạy thật. Có mô hình mới? Hãy thử lại lời nhắc.

| Không ghim | Ghim bản chụp |
| --- | --- |
| Mô hình có thể đổi | Mỗi lần cùng mô hình |
| Kết quả cũ có thể sai | Thử lại khi nâng cấp |

{{still:4}}

Tự kiểm tra bắt được lỗi toán và mã. Nhưng vài mô hình mới đã tự xác minh, nên hỏi lại tốn thêm.

| Đáng thử | Cẩn thận |
| --- | --- |
| Toán | Mô hình đã tự kiểm |
| Mã | Thêm độ trễ |
| Đối chiếu tiêu chí | Đo rồi hãy giữ |

## Phần 5: Khi nào nên sửa cách khác

*Trong video: 3:24–3:58*

Để tự sửa, có một chuỗi hay dùng: viết bản nháp, xem lại theo tiêu chí, rồi tinh chỉnh từ phần xem lại đó.

1. Viết bản nháp
2. Xem lại theo tiêu chí
3. Tinh chỉnh

*Tách bước để kiểm từng bước*

Đừng hét bằng chữ in hoa. Hướng dẫn lưu ý vài mô hình mới có thể phản ứng quá mức với lời lẽ gay gắt. Cứ viết bình thường.

| Quá gắt | Bình thường |
| --- | --- |
| QUAN TRỌNG: PHẢI | Dùng công cụ này khi… |
| Có thể phản ứng quá | Điều kiện rõ ràng |

{{still:5}}

Nếu một dữ kiện không có trong lời nhắc hay kiến thức của mô hình, lời lẽ nào cũng không thay được. Hãy thêm tài liệu.

> Thiếu dữ kiện? Thêm tài liệu, đừng thêm chữ.

Lời lẽ không sửa được mọi thứ. Thiếu dữ liệu? Đưa tài liệu. Cần toán chính xác? Dùng công cụ. Rủi ro cao? Người kiểm tra.

- Thiếu dữ liệu: thêm tài liệu
- Toán chính xác: dùng công cụ
- Rủi ro cao: người kiểm tra

Hãy giữ một nhật ký nhỏ cho mỗi lời nhắc: ngày, thay đổi, điểm số, và những gì còn sai.

1. Ngày
2. Thay đổi
3. Điểm
4. Còn sai

*Lần sau, bạn không phải đoán*

Một nhật ký minh họa: bản A được mười hai trên hai mươi, bản B mười bảy, còn ba phép kiểm vẫn trượt.

## Phần 6: Từ nay, lời nhắc nào cũng được thử trước

*Trong video: 3:58–4:30*

Tập sau: cuộc gọi lừa đảo giả giọng người thân.

> Tập sau: cuộc gọi giả giọng người thân

Tóm lại: nêu việc và lý do, đưa ví dụ đa dạng trong thẻ, rồi thử trên cùng những đầu vào.

1. Việc + lý do
2. Ví dụ + thẻ
3. Thử và chấm điểm

*Rõ trước, khéo sau*

{{still:6}}

Còn ba mươi phần trăm thì sao? Có thật, nhưng là số của một hãng. Năm đầu vào của bạn cho câu trả lời của riêng bạn.

> **5 ĐẦU VÀO CỦA BẠN**: hơn mọi con số quảng bá ([nguồn](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))

Làm ngay nhé: nêu người đọc, nêu định dạng, đưa lý do, và thử trên năm đầu vào.

- Nêu người đọc
- Nêu định dạng
- Đưa lý do
- Thử 5 đầu vào

Tóm lại, với tài liệu dài hãy đặt câu hỏi cuối, nêu việc và lý do, rồi thử mọi lời nhắc.

> Nêu việc, lý do, định dạng. Rồi thử.

## Đi sâu hơn

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| 1 ĐỒNG NGHIỆP | họ làm theo được? thì mới gửi | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| 3 ĐẾN 5 | số ví dụ hướng dẫn gợi ý | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| TỚI 30% | số của hãng, không độc lập | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| 5 × 2 = 10 | giả định: số lần chạy cho một lần so sánh | [developers.openai.com](https://developers.openai.com/api/docs/guides/prompt-engineering) |
| 5 ĐẦU VÀO CỦA BẠN | hơn mọi con số quảng bá | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-15: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo và hình ảnh dựng bằng mã; nội dung đã đối chiếu với tài liệu gốc. Con số ghi giả định là ví dụ minh họa.

## Điểm chính

- Giỏi nhưng mới: chưa biết quy tắc của bạn.
- Chép khung này rồi điền vào
- Từ khoảng 20.000 token trở lên
- Mỗi lần cùng đầu vào
- Tách bước để kiểm từng bước
- Tập sau: cuộc gọi giả giọng người thân

## Câu hỏi thường gặp

### Mơ hồ và Rõ khác nhau thế nào?

Ví dụ minh họa. Viết về đợt giảm giá là mơ hồ. Bản rõ nêu người đọc, độ dài, giọng văn và việc cần làm.

### Ngắn và Đầy đủ hơn khác nhau thế nào?

Muốn nhiều hơn thì phải nói. So sánh: tạo bảng điều khiển, với xin thật nhiều tính năng và tương tác phù hợp.

### Giống nhau và Đa dạng khác nhau thế nào?

Một cái bẫy hay gặp: các ví dụ giống hệt nhau. Mô hình có thể sao chép độ dài hoặc câu mở đầu.

### Đổi cùng lúc và Đổi một thứ khác nhau thế nào?

Mỗi lần chỉ đổi một thứ. Sửa vai trò, ví dụ và định dạng cùng lúc thì bạn không biết cái nào giúp.

### Câu hỏi trước và Câu hỏi sau cùng khác nhau thế nào?

Cùng nội dung, hai thứ tự: câu hỏi trước rồi đến nhiều trang tài liệu, hoặc tài liệu trước và câu hỏi cuối.
