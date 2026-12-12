---
id: video-hallucination
title: Vì sao AI bịa mà vẫn tự tin? (và 4 cách giảm)
description: Vì sao AI bịa mà vẫn tự tin? (và 4 cách giảm). Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-12
order: 900
category: basics
flow: Ảo giác là gì>Chấm điểm thưởng cho việc đoán>Số đo thực tế>Đi sâu: sự kiện chỉ thấy một lần>4 cách giảm ảo giác
glance: Video=4:32, 7 chương|Nguồn=4 tài liệu gốc|Kiểm chứng=2026-12-12
sources: [2509.04664] Why Language Models Hallucinate|https://arxiv.org/abs/2509.04664;;Why Language Models Hallucinate|https://arxiv.org/html/2509.04664v1;;Why language models hallucinate / OpenAI|https://openai.com/index/why-language-models-hallucinate/;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Người mới bắt đầu
verified: 2026-12-12
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: vi-sao-ai-bia-ma-van-tu-tin
status: draft_post
---

Ba chatbot, một câu hỏi đơn giản, không đáp án nào đúng. Vậy vì sao AI bịa mà vẫn tự tin?

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Nhà nghiên cứu hỏi từng chatbot tên luận án tiến sĩ của một tác giả, tháng năm hai nghìn không trăm hai mươi lăm.

Ba chatbot đưa ra ba tên khác nhau, với năm từ hai nghìn không trăm linh hai đến hai nghìn không trăm linh bảy.

Không tên nào trong ba tên đúng. Và không năm nào trong ba năm đúng cả.

Hôm nay có năm chặng: ảo giác là gì, vì sao chấm điểm thưởng đoán, số liệu thật, sự kiện hiếm, bốn cách sửa.

## Phần 1: Ảo giác là gì

*Trong video: 0:24–1:00*

Đó gọi là ảo giác. OpenAI định nghĩa nó là câu nghe hợp lý nhưng sai, do mô hình ngôn ngữ tạo ra.

> Ảo giác: câu hợp lý nhưng sai.

Nguy hiểm nằm ở giọng điệu. Câu đúng và câu bịa đọc đều trơn tru và cụ thể như nhau.

| Câu trả lời đúng | Câu trả lời bịa |
| --- | --- |
| Trôi chảy | Trôi chảy |
| Chi tiết cụ thể | Chi tiết cụ thể |
| Giọng chắc chắn | Giọng chắc chắn |

Vì vậy chỉ nhìn văn phong thì không biết câu nào thật. Bạn cần kiểm tra bên ngoài văn bản.

> Văn phong không cho biết đâu là thật. Hãy kiểm tra bên ngoài.

Mô hình viết bằng cách đoán đoạn chữ tiếp theo. Nó chọn một đoạn có khả năng cao, rồi chọn đoạn nữa.

1. Câu hỏi của bạn
2. Đoán đoạn tiếp
3. Lặp lại
4. Câu trả lời trôi chảy

*Mỗi lần một đoạn có khả năng cao*

Trong bước đó, không có gì buộc nó phải tra cứu sự thật. Chữ nghe hợp lý chưa phải sự thật đã kiểm chứng.

| Chữ hợp lý | Sự thật đã kiểm |
| --- | --- |
| Nghe có vẻ đúng | Có tra cứu |
| Từ các mẫu câu | Có nguồn |

{{still:1}}

Hỏi sinh nhật của một người ít tiếng tăm. Đoán bừa vẫn có một phần ba trăm sáu mươi lăm cơ hội đúng.

> **1 / 365**: xác suất đoán bừa sinh nhật mà đúng ([nguồn](https://openai.com/index/why-language-models-hallucinate/))

Nói không biết thì chắc chắn được không điểm. Nên với cách chấm chỉ tính đúng sai, đoán luôn trông khôn hơn.

| Nói không biết | Đoán một ngày |
| --- | --- |
| Chắc chắn 0 điểm | 1/365 cơ hội có điểm |
| Trung thực | Trông khôn hơn |

## Phần 2: Chấm điểm thưởng cho việc đoán

*Trong video: 1:00–1:50*

Đây là luận điểm chính của một bài báo năm hai nghìn không trăm hai mươi lăm, của Kalai cùng đồng nghiệp.

> Các bài kiểm tra của ta thưởng cho việc đoán.

Mô hình bịa vì huấn luyện và đánh giá đều thưởng cho việc đoán, thay vì thừa nhận mình không chắc.

1. Huấn luyện thưởng đoán
2. Đánh giá thưởng đoán
3. Thói quen đoán

*Thừa nhận không chắc thì không được điểm*

Hãy nghĩ đến bài thi trắc nghiệm không trừ điểm. Bỏ trống thì không được gì. Đoán liều thì có thể được điểm.

| Để trống | Cứ đoán |
| --- | --- |
| Chắc chắn 0 điểm | Có thể có điểm |
| Trung thực | Điểm trung bình cao hơn |

{{still:2}}

Nên học sinh giỏi trả lời mọi câu. Mô hình bị chấm y như vậy, nên học cùng một thói quen.

> Sai không bị phạt? Cứ trả lời mọi câu.

Ta tính thử. Giả sử có một trăm câu khó, và mỗi lần đoán đúng hai mươi lăm phần trăm.

> **100 × 25%**: giả định: 100 câu khó, mỗi lần đoán đúng 25% ([nguồn](https://arxiv.org/html/2509.04664v1))

Đoán hết thì được hai mươi lăm điểm. Lần nào cũng nói không biết thì được không điểm.

| Luôn đoán | Luôn nói không biết |
| --- | --- |
| 25 câu đúng | 0 câu đúng |
| 25 điểm | 0 điểm |

Giờ đổi một luật: trả lời sai mất ba điểm. Đúng vẫn được một. Không biết thì không điểm.

> Đúng +1 · Sai −3 · Không biết 0

Đoán một trăm câu giờ được hai mươi lăm điểm, mất hai trăm hai mươi lăm. Tổng cộng âm hai trăm.

> **25 − 225 = −200**: giả định: 25 đúng, 75 sai × 3 điểm ([nguồn](https://arxiv.org/html/2509.04664v1))

Im lặng bỗng thắng. Cùng mô hình, cùng câu hỏi, nhưng một luật mới đảo ngược chiến lược tốt nhất.

> Đổi luật chấm điểm, im lặng sẽ thắng.

Bài báo đề xuất nêu rõ ngưỡng tự tin ngay trong câu hỏi, để mô hình biết luật chơi.

1. Nêu ngưỡng
2. Mô hình biết luật
3. Dưới ngưỡng: bỏ qua

*Luật nằm trong câu lệnh*

Ví dụ: chỉ trả lời nếu chắc hơn bảy mươi lăm phần trăm, vì trả lời sai mất ba điểm.

> **75% ↔ −3**: ngưỡng tự tin 75% ứng với mức phạt 3 điểm ([nguồn](https://arxiv.org/html/2509.04664v1))

## Phần 3: Số đo thực tế

*Trong video: 1:50–2:49*

OpenAI công bố một so sánh trên bộ câu hỏi tên là SimpleQA. Nó đo ba tỷ lệ cho mỗi mô hình.

- Từ chối: nói không biết
- Chính xác: câu trả lời đúng
- Lỗi: câu trả lời sai

Mô hình cũ hơn, o4-mini, hầu như luôn trả lời. Nó chỉ từ chối trả lời một phần trăm số câu.

> **1%**: hầu như luôn trả lời ([nguồn](https://openai.com/index/why-language-models-hallucinate/))

Giá của việc luôn trả lời: độ chính xác hai mươi bốn phần trăm, còn tỷ lệ lỗi lên tới bảy mươi lăm phần trăm.

> **75%**: chính xác 24% · sai 75% ([nguồn](https://openai.com/index/why-language-models-hallucinate/))

Mô hình gpt-5-thinking-mini từ chối năm mươi hai phần trăm số câu. Nó nói không biết nhiều hơn hẳn.

> Nói không biết ở 52% số câu.

Độ chính xác của nó là hai mươi hai phần trăm, gần như nhau. Nhưng tỷ lệ lỗi giảm còn hai mươi sáu phần trăm.

> **26%**: chính xác 22% · sai 26% ([nguồn](https://openai.com/index/why-language-models-hallucinate/))

Chỉ xét độ chính xác thì o4-mini cũ thắng, hai mươi bốn phần trăm so với hai mươi hai. Hơn chút ít.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Chính xác 24% | Chính xác 22% |
| Hơn chút ít | Thấp hơn chút |

Xét theo lỗi thì nó thua nặng, bảy mươi lăm phần trăm so với hai mươi sáu. Chỉ một điểm số sẽ đánh lừa bạn.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Lỗi 75% | Lỗi 26% |
| Thua nặng | Ít hơn hẳn |

{{still:3}}

Một lưu ý trung thực: đây là số liệu của chính OpenAI, trên một bộ câu hỏi. Công việc của bạn có thể khác.

> Một hãng, một bộ câu hỏi. Hãy tự đo.

Vậy hãy tự đo. Chọn hai mươi câu bạn đã biết đáp án, rồi hỏi AI từng câu một.

1. 20 câu đã biết
2. Hỏi AI từng câu
3. Phân loại mọi câu trả lời

*Cùng 20 câu cho mọi mô hình*

Chia câu trả lời thành ba nhóm: đúng, sai và không biết. Rồi so hai mô hình trên cùng hai mươi câu.

- Đúng
- Sai
- Không biết

Đừng gộp không biết với sai. Không biết khiến bạn đi kiểm tra. Câu sai đầy tự tin thì dễ được tin.

| Sai mà tự tin | Không biết |
| --- | --- |
| Bạn tin ngay | Bạn đi kiểm tra |
| Không ai kiểm tra | Rủi ro thấp hơn |

## Phần 4: Đi sâu: sự kiện chỉ thấy một lần

*Trong video: 2:49–3:19*

Vì sao có câu hỏi rủi ro hơn? Có sự kiện theo quy luật, như ngữ pháp. Có sự kiện thì không, như sinh nhật.

1. Có quy luật: ngữ pháp
2. Tùy ý: sinh nhật
3. Chỉ có thể nhớ

*Sự kiện tùy ý không theo quy luật nào*

Suy luận mấy cũng không ra một ngày sinh. Bạn chỉ có thể nhớ lại, nếu từng thấy nó.

> Ngày sinh không suy ra được. Chỉ nhớ lại được.

Ví dụ trong bài báo: giả sử hai mươi phần trăm sinh nhật chỉ xuất hiện đúng một lần trong dữ liệu huấn luyện.

> **20%**: ví dụ của bài báo: sự kiện sinh nhật chỉ thấy đúng một lần ([nguồn](https://arxiv.org/html/2509.04664v1))

Khi đó hãy chờ một mô hình nền bịa ít nhất hai mươi phần trăm số câu hỏi sinh nhật như vậy.

1. 20% chỉ thấy một lần
2. Mô hình nền
3. Bịa ít nhất 20%

*Ví dụ của bài báo, về mô hình nền*

Ngược lại, những sự kiện xuất hiện lặp đi lặp lại, như sinh nhật của Einstein, hiếm khi bị sai.

| Hiếm | Phổ biến |
| --- | --- |
| Người ít tiếng tăm | Sinh nhật Einstein |
| Con số ngách | Lặp lại nhiều |
| Phải kiểm tra | Hiếm khi sai |

{{still:4}}

Vậy quy tắc ngón tay cái rất đơn giản: sự kiện càng hiếm, bạn càng phải tự kiểm tra.

> Sự kiện càng hiếm, càng phải kiểm tra.

## Phần 5: 4 cách giảm ảo giác

*Trong video: 3:19–4:02*

Hướng dẫn của Anthropic nêu các cách giảm ảo giác. Đây là bốn cách bạn dùng được ngay hôm nay.

- Cho phép nói không biết
- Trích dẫn trước
- Dẫn nguồn mọi nhận định
- Chỉ dùng tài liệu của bạn

Cách một: cho AI nói không biết. Thêm một dòng vào câu lệnh, bảo nó đừng đoán.

Hướng dẫn của Anthropic nói quyền này có thể giảm mạnh thông tin sai. Nó chỉ tốn một câu.

> Cho phép nói không biết: ít thông tin sai hơn hẳn.

Cách hai: với tài liệu dài, bắt AI trích nguyên văn trước, rồi chỉ trả lời dựa trên các trích đoạn đó.

1. Tài liệu dài
2. Trích nguyên văn
3. Trả lời từ trích đoạn

*Rồi chỉ trả lời từ đó*

Khi nào nên làm vậy? Anthropic gợi ý dùng cho tài liệu dài hơn hai mươi nghìn token.

> **20.000 token**: ngưỡng gợi ý để trích dẫn trước ([nguồn](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Cách ba: mỗi nhận định phải có một trích đoạn làm chứng. Nhận định nào không có thì bị rút lại.

- Mỗi nhận định cần một trích đoạn
- Không trích đoạn: rút lại

Cách bốn: giới hạn AI trong các tài liệu bạn cung cấp, không dùng kiến thức chung của nó.

1. Tài liệu của bạn
2. Chỉ trả lời từ đó
3. Không kiến thức chung

*Giới hạn nguồn nó được dùng*

Một cách kiểm tra thêm: hỏi cùng câu nhiều lần. Ba lần ra ba đáp án khác nhau? Nhiều khả năng là đoán.

> **3 LẦN · 3 ĐÁP ÁN**: đáp án khác nhau = nhiều khả năng là đoán ([nguồn](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Nhưng đừng tin quá. Câu trả lời lặp lại vẫn có thể sai. Các cách này giảm lỗi, không xóa hết.

| Lầm tưởng | Sự thật |
| --- | --- |
| Lệnh tốt là hết bịa | Chỉ giảm bớt |
| Trả lời giống nhau là đúng | Vẫn kiểm tra nguồn |

{{still:5}}

## Phần 6: Từ nay, bạn bắt được lời đoán trước khi tin

*Trong video: 4:02–4:32*

Tập sau: MCP, một chuẩn nối AI với công cụ.

> Tiếp theo: MCP, một chuẩn nối AI với công cụ

Tóm lại: AI đoán chữ có khả năng cao. Chấm điểm thưởng cho việc đoán. Sự kiện hiếm rủi ro nhất.

1. Đoán chữ có khả năng cao
2. Chấm điểm thưởng đoán
3. Sự kiện hiếm = rủi ro nhất

*Trôi chảy không có nghĩa là đúng*

{{still:6}}

Làm ngay: cho phép nói không biết, đòi trích dẫn, hỏi hai lần, và tự kiểm tra các sự kiện hiếm.

- Cho phép nói không biết
- Đòi trích dẫn
- Hỏi hai lần rồi so sánh
- Tự kiểm tra sự kiện hiếm

Ba chatbot tự tin mà đều sai vì đoán không bị phạt. Lần sau, hãy thử cho phép AI nói không biết.

> AI tự tin vì đoán không bị phạt.

## Đi sâu hơn

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| 1 / 365 | xác suất đoán bừa sinh nhật mà đúng | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 100 × 25% | giả định: 100 câu khó, mỗi lần đoán đúng 25% | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 25 − 225 = −200 | giả định: 25 đúng, 75 sai × 3 điểm | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 75% ↔ −3 | ngưỡng tự tin 75% ứng với mức phạt 3 điểm | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 1% | hầu như luôn trả lời | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 75% | chính xác 24% · sai 75% | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 26% | chính xác 22% · sai 26% | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 20% | ví dụ của bài báo: sự kiện sinh nhật chỉ thấy đúng một lần | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 20.000 token | ngưỡng gợi ý để trích dẫn trước | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| 3 LẦN · 3 ĐÁP ÁN | đáp án khác nhau = nhiều khả năng là đoán | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-12: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo và hình ảnh dựng bằng mã; nội dung đã đối chiếu với tài liệu gốc. Con số ghi giả định là ví dụ minh họa.

## Điểm chính

- Ảo giác: câu hợp lý nhưng sai.
- Các bài kiểm tra của ta thưởng cho việc đoán.
- Nói không biết ở 52% số câu.
- Sự kiện tùy ý không theo quy luật nào
- Thêm một dòng vào câu lệnh
- Tiếp theo: MCP, một chuẩn nối AI với công cụ

## Câu hỏi thường gặp

### Câu trả lời đúng và Câu trả lời bịa khác nhau thế nào?

Nguy hiểm nằm ở giọng điệu. Câu đúng và câu bịa đọc đều trơn tru và cụ thể như nhau.

### Chữ hợp lý và Sự thật đã kiểm khác nhau thế nào?

Trong bước đó, không có gì buộc nó phải tra cứu sự thật. Chữ nghe hợp lý chưa phải sự thật đã kiểm chứng.

### Nói không biết và Đoán một ngày khác nhau thế nào?

Nói không biết thì chắc chắn được không điểm. Nên với cách chấm chỉ tính đúng sai, đoán luôn trông khôn hơn.

### Để trống và Cứ đoán khác nhau thế nào?

Hãy nghĩ đến bài thi trắc nghiệm không trừ điểm. Bỏ trống thì không được gì. Đoán liều thì có thể được điểm.

### Luôn đoán và Luôn nói không biết khác nhau thế nào?

Đoán hết thì được hai mươi lăm điểm. Lần nào cũng nói không biết thì được không điểm.
