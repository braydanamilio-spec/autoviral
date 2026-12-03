---
id: video-tokens
title: Token từ chữ đến tiền: vì sao tiếng Việt tốn hơn và cách cắt hóa đơn AI
description: Token từ chữ đến tiền: vì sao tiếng Việt tốn hơn và cách cắt hóa đơn AI. Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-03
order: 900
category: basics
flow: Token được cắt ra thế nào?>Vì sao tiếng Việt tốn token hơn?>Chuyên sâu: token thành tiền>Đếm token thế nào cho đúng?>Cắt token: mẹo và bẫy
glance: Video=5:05, 7 chương|Nguồn=5 tài liệu gốc|Kiểm chứng=2026-12-03
sources: [1508.07909] Neural Machine Translation of Rare Words with Subword Units|https://arxiv.org/abs/1508.07909;;[2305.15425] Language Model Tokenizers Introduce Unfairness Between Languages|https://arxiv.org/abs/2305.15425;;Pricing - Claude Platform Docs|https://platform.claude.com/docs/en/about-claude/pricing;;Token counting - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/token-counting;;OpenAI Platform|https://platform.openai.com/tokenizer
level: Người mới bắt đầu
verified: 2026-12-03
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: token-tu-chu-den-tien-vi-sao-tieng
status: draft_post
---

Vì sao một câu có thể tốn token gấp 15 lần? Một nghiên cứu năm 2023 thấy chênh lệch giữa các ngôn ngữ có khi lên tới mức đó. Hôm nay mình mổ xẻ vì sao, và nó chạm vào hóa đơn của bạn thế nào.

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Video đi qua năm câu hỏi. Token được cắt ra thế nào. Vì sao tiếng Việt tốn hơn. Token biến thành tiền ra sao. Đếm token thế nào cho đúng. Và cách cắt bớt mà không mất chất lượng.

## Phần 1: Token được cắt ra thế nào?

*Trong video: 0:19–1:18*

Nhắc nhanh từ tập trước. Mô hình không đọc chữ, nó đọc token, những mảnh văn bản nhỏ. Cửa sổ ngữ cảnh đo bằng token, và hóa đơn cũng tính bằng token. Hôm nay mình soi kỹ cái kéo cắt ra chúng.

> Token là mảnh văn bản. Cửa sổ và hóa đơn đều đo bằng nó.

Google ghi trong tài liệu Gemini: một token khoảng 4 ký tự, và 100 token chừng 60 đến 80 từ tiếng Anh. Đó là tiếng Anh. Với tiếng Việt, con số này khác hẳn, và mình sẽ thấy vì sao.

> **1 token ≈ 4 ký tự**: Gemini: 100 token ≈ 60–80 từ tiếng Anh

Phần lớn bộ tách token hiện nay dựa trên BPE, mã hóa gộp cặp byte. Năm 2015, một bài báo về dịch máy dùng nó để xử lý từ hiếm. Ý tưởng: bắt đầu từ ký tự, đếm cặp nào hay đi cùng nhau, gộp thành mảnh mới, rồi lặp lại.

1. Bắt đầu từ ký tự
2. Đếm cặp hay đi cùng
3. Gộp thành mảnh mới
4. Lặp đến đủ từ vựng

*Từ phổ biến gọn trong 1 token, từ hiếm vỡ thành nhiều mảnh*

Kết quả là từ phổ biến thường gọn trong một token. Từ hiếm, tên riêng, mã sản phẩm thì vỡ thành nhiều mảnh. Bộ tách token không hiểu nghĩa. Nó chỉ nhớ thống kê của dữ liệu dùng để dựng nó.

| Từ phổ biến | Từ hiếm, tên riêng |
| --- | --- |
| Gặp rất nhiều lần | Ít gặp khi dựng bộ tách |
| Thường là một token | Vỡ thành nhiều mảnh |

{{still:1}}

Quan trọng: mỗi hãng có bộ tách riêng. Cùng một câu đưa vào Claude, GPT hay Gemini sẽ ra số token khác nhau. Nên đừng mang con số đếm của hãng này sang hãng khác.

Ngay trong một hãng cũng vậy. Anthropic ghi rằng các mô hình từ Claude 4.7 dùng bộ tách mới. Cùng một văn bản, nó tạo ra khoảng 30% token nhiều hơn so với mô hình cũ.

> **+30% token**: Bộ tách mới từ Claude 4.7: cùng văn bản, nhiều token hơn ([nguồn](https://platform.claude.com/docs/en/about-claude/pricing))

## Phần 2: Vì sao tiếng Việt tốn token hơn?

*Trong video: 1:18–2:12*

Lý do thứ nhất nằm ở byte. Nhiều bộ tách hiện đại bắt đầu từ byte UTF-8. Chữ a không dấu chỉ là 1 byte. Còn chữ ệ, có cả mũ lẫn dấu nặng, chiếm tới 3 byte.

1. Chữ ệ
2. 1 ký tự
3. 3 byte UTF-8
4. Nhiều mảnh hơn

*Chữ a không dấu: chỉ 1 byte*

Mình đo thử bằng Python. Cụm trí tuệ nhân tạo có 16 ký tự nhưng chiếm 22 byte. Cụm tiếng Anh cùng nghĩa có 23 ký tự và đúng 23 byte. Byte chưa phải token, nhưng là nguyên liệu đầu vào của bộ tách.

Lý do thứ hai là dữ liệu. Bộ tách học cách gộp từ dữ liệu, mà phần lớn dữ liệu là tiếng Anh. Cặp chữ tiếng Việt ít được gộp hơn, nên một âm tiết có dấu có thể vỡ thành vài mảnh.

| Tiếng Anh | Tiếng Việt |
| --- | --- |
| Nhiều trong dữ liệu | Ít hơn trong dữ liệu |
| Hay được gộp | Ít được gộp hơn |
| Không dấu: 1 byte | Có dấu: tới 3 byte |

{{still:2}}

Nghiên cứu năm 2023 mình nhắc ở đầu đã đo cùng một văn bản trên nhiều ngôn ngữ. Số token có khi chênh nhau tới 15 lần. Nghĩa là cùng nội dung, có người trả nhiều tiền hơn và nhét được ít hơn vào cửa sổ.

> **Tới 15 lần**: Chênh lệch độ dài token giữa các ngôn ngữ, cùng một nội dung ([nguồn](https://arxiv.org/abs/2305.15425))

Vậy với tiếng Việt, đừng dùng tỉ lệ ba phần tư từ của tiếng Anh. Hãy đo trên chính văn bản của bạn. Chuẩn hóa Unicode về dạng dựng sẵn NFC, vì ở dạng tách rời, chữ ệ thành 3 ký tự và 5 byte. Và thử viết chỉ dẫn hệ thống dài bằng tiếng Anh, rồi đo lại chất lượng.

- Đo trên văn bản thật
- Chuẩn hóa về NFC
- Bỏ tỉ lệ của tiếng Anh
- Thử chỉ dẫn tiếng Anh, đo lại

## Phần 3: Chuyên sâu: token thành tiền

*Trong video: 2:12–3:06*

Vào phần chuyên sâu: token biến thành tiền thế nào. Giá luôn tách hai phần. Với Claude Sonnet 4.6, đầu vào là 3 đô mỗi triệu token, đầu ra là 15 đô. Đầu ra đắt gấp 5 lần.

| Token đầu vào | Token đầu ra |
| --- | --- |
| 3 USD / triệu token | 15 USD / triệu token |
| Prompt, tệp, lịch sử | Câu trả lời, suy luận |

{{still:3}}

Tính thử một chatbot nhỏ. Giả định mỗi ngày 1000 lượt hỏi, mỗi lượt 2000 token đầu vào và 500 token đầu ra. Đầu vào là 2 triệu token, tốn 6 đô. Đầu ra chỉ 500000 token, nhưng tốn 7,5 đô. Tổng 13,5 đô mỗi ngày.

> **6 + 7,5 = 13,5 USD**: Giả định: 1000 lượt/ngày, mỗi lượt 2000 token vào + 500 token ra ([nguồn](https://platform.claude.com/docs/en/about-claude/pricing))

Nhìn kỹ nhé. Đầu ra ít hơn 4 lần về số token, nhưng chiếm 56% hóa đơn. Muốn tiết kiệm, hãy cắt câu trả lời dài dòng trước, rồi mới tới prompt.

Có hai nút giảm giá chính thức. Phần đầu prompt lặp lại có thể lưu cache, đọc lại chỉ bằng 0,1 lần giá đầu vào trên hầu hết mô hình. Việc không gấp thì gửi theo lô, giảm 50% cả đầu vào lẫn đầu ra.

1. Phần đầu lặp lại
2. Đọc cache: 0,1 lần giá
3. Việc không gấp
4. Theo lô: giảm 50%

Và có những token bạn không nhìn thấy. Khi bật công cụ, hệ thống tự thêm một chỉ dẫn ẩn. Với Claude Sonnet 4.6, phần đó là 497 token mỗi yêu cầu, chưa tính mô tả công cụ của bạn. Token suy luận cũng tính tiền như đầu ra.

> Định nghĩa công cụ và token suy luận cũng nằm trên hóa đơn.

## Phần 4: Đếm token thế nào cho đúng?

*Trong video: 3:06–3:50*

Cách chắc nhất là để chính nhà cung cấp đếm. Anthropic có API đếm token, nhận đúng dữ liệu như khi gửi tin nhắn. Nó miễn phí, chỉ giới hạn số lần gọi mỗi phút, và kết quả là ước lượng rất sát.

Mỗi hãng có công cụ riêng. Claude có API đếm token. Gemini có hàm đếm token trong thư viện. OpenAI có trang tách token để xem văn bản bị cắt thế nào. Và mỗi phản hồi đều trả về số token thật đã dùng, hãy ghi lại.

Một mốc để ước lượng nhanh. Tài liệu của Anthropic ghi một trang web trung bình 10 KB vào khoảng 2500 token. Một bài báo PDF 500 KB có thể tới 125000 token.

> **10 KB ≈ 2500 token**: Một trang web trung bình, theo tài liệu của Anthropic ([nguồn](https://platform.claude.com/docs/en/about-claude/pricing))

Vậy khi nào ước lượng, khi nào đếm thật? Chia số ký tự cho 4 đủ để ước chừng tiếng Anh. Với tiếng Việt, hay khi đổi mô hình, hãy đếm bằng API của đúng mô hình đó. Anthropic dặn rõ: đừng dùng lại số đếm từ mô hình cũ.

| Chia 4 ký tự | Đếm bằng API |
| --- | --- |
| Nhanh, không cần mạng | Đúng bộ tách của model |
| Lệch với tiếng Việt | Đếm lại khi đổi model |

{{still:4}}

## Phần 5: Cắt token: mẹo và bẫy

*Trong video: 3:50–4:38*

Năm mẹo cắt token. Một, giới hạn độ dài câu trả lời, vì đầu ra đắt nhất. Hai, chỉ gửi đoạn cần, đây là lúc RAG ở tập trước có ích. Ba, đặt phần cố định ở đầu để lưu cache. Bốn, bỏ HTML và khoảng trắng thừa khi dán trang web. Năm, tóm tắt lịch sử chat dài.

- Giới hạn độ dài trả lời
- Chỉ gửi đoạn cần
- Phần cố định để đầu, lưu cache
- Bỏ HTML, khoảng trắng thừa
- Tóm tắt lịch sử chat

Nhưng cẩn thận ba bẫy. Ép câu trả lời quá ngắn làm mất ý, hoặc bị cắt giữa chừng khi chạm giới hạn token đầu ra. Dùng tỉ lệ tiếng Anh cho văn bản tiếng Việt làm sai ngân sách. Và nén prompt quá tay có thể xóa mất chỉ dẫn quan trọng.

| Bẫy | Nên làm |
| --- | --- |
| Ép trả lời quá ngắn | Giới hạn vừa đủ |
| Dùng tỉ lệ tiếng Anh | Đếm bằng API |
| Nén mất chỉ dẫn | Đo chất lượng sau khi cắt |

{{still:5}}

Một mẹo nhỏ cho lập trình viên. Khi chỉ cần dữ liệu, hãy yêu cầu mô hình trả về JSON gọn với đúng các trường cần thiết. Không lời chào, không nhắc lại câu hỏi. Mỗi lượt bớt được ít token đầu ra, nhân lên hàng nghìn lượt là thành tiền.

> Cần dữ liệu? Đòi JSON gọn, không lời chào, không nhắc lại câu hỏi.

Áp vào ví dụ chatbot. Giả định 1500 trong 2000 token đầu vào là chỉ dẫn cố định, đọc từ cache. Phần đầu vào giảm từ 6 đô còn khoảng 2 đô mỗi ngày, chưa tính phí ghi cache. Không đổi một chữ nào trong câu trả lời.

> **6 → ≈ 2 USD/ngày**: Giả định: 1500/2000 token đầu vào đọc từ cache, giá 0,1 lần ([nguồn](https://platform.claude.com/docs/en/about-claude/pricing))

## Phần 6: Tóm tắt

*Trong video: 4:38–5:05*

Tóm tắt lại. BPE cắt văn bản theo thống kê. Tiếng Việt có dấu thường vỡ nhiều mảnh hơn. Đầu ra đắt gấp 5 lần đầu vào. Và đếm thật, lưu cache, gửi theo lô là ba cách giữ hóa đơn trong tầm tay.

1. BPE cắt văn bản
2. Tiếng Việt: nhiều mảnh hơn
3. Đầu ra đắt gấp 5
4. Đếm, cache, theo lô

*Luôn đo trên văn bản thật của bạn*

{{still:6}}

Nếu chỉ nhớ một câu, hãy nhớ câu này. Token là đơn vị tiền tệ của AI. Bạn không quản lý được thứ bạn không đo.

> Token là tiền. Đo trước, rồi mới cắt.

Việc làm ngay hôm nay: lấy 10 prompt tiếng Việt thật của bạn, đếm bằng API của mô hình bạn dùng, rồi so với cách chia 4. Bạn sẽ biết ngân sách thật của mình.

> **10 prompt thật**: Làm ngay: đếm bằng API, so với cách chia 4 ký tự ([nguồn](https://platform.claude.com/docs/en/build-with-claude/token-counting))

## Đi sâu hơn

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| +30% token | Bộ tách mới từ Claude 4.7: cùng văn bản, nhiều token hơn | [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing) |
| Tới 15 lần | Chênh lệch độ dài token giữa các ngôn ngữ, cùng một nội dung | [arxiv.org](https://arxiv.org/abs/2305.15425) |
| 6 + 7,5 = 13,5 USD | Giả định: 1000 lượt/ngày, mỗi lượt 2000 token vào + 500 token ra | [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing) |
| 10 KB ≈ 2500 token | Một trang web trung bình, theo tài liệu của Anthropic | [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing) |
| 6 → ≈ 2 USD/ngày | Giả định: 1500/2000 token đầu vào đọc từ cache, giá 0,1 lần | [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing) |
| 10 prompt thật | Làm ngay: đếm bằng API, so với cách chia 4 ký tự | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/token-counting) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-03: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo (VieNeu) và hình ảnh dựng bằng mã; nội dung do đội ngũ AutoViral biên soạn và kiểm chứng với tài liệu gốc. Giá lấy từ bảng giá chính thức ngày 2026-12-03; các con số có ghi giả định là ví dụ minh họa.

## Điểm chính

- Token là mảnh văn bản. Cửa sổ và hóa đơn đều đo bằng nó.
- Chữ a không dấu: chỉ 1 byte
- Ít token hơn 4 lần nhưng chiếm 56% chi phí
- Miễn phí, kết quả là ước lượng
- Cần dữ liệu? Đòi JSON gọn, không lời chào, không nhắc lại câu hỏi.
- Luôn đo trên văn bản thật của bạn

## Câu hỏi thường gặp

### Từ phổ biến và Từ hiếm, tên riêng khác nhau thế nào?

Kết quả là từ phổ biến thường gọn trong một token. Từ hiếm, tên riêng, mã sản phẩm thì vỡ thành nhiều mảnh. Bộ tách token không hiểu nghĩa. Nó chỉ nhớ thống kê của dữ liệu dùng để dựng nó.

### Tiếng Anh và Tiếng Việt khác nhau thế nào?

Lý do thứ hai là dữ liệu. Bộ tách học cách gộp từ dữ liệu, mà phần lớn dữ liệu là tiếng Anh. Cặp chữ tiếng Việt ít được gộp hơn, nên một âm tiết có dấu có thể vỡ thành vài mảnh.

### Token đầu vào và Token đầu ra khác nhau thế nào?

Vào phần chuyên sâu: token biến thành tiền thế nào. Giá luôn tách hai phần. Với Claude Sonnet 4.6, đầu vào là 3 đô mỗi triệu token, đầu ra là 15 đô. Đầu ra đắt gấp 5 lần.

### Chia 4 ký tự và Đếm bằng API khác nhau thế nào?

Vậy khi nào ước lượng, khi nào đếm thật? Chia số ký tự cho 4 đủ để ước chừng tiếng Anh. Với tiếng Việt, hay khi đổi mô hình, hãy đếm bằng API của đúng mô hình đó. Anthropic dặn rõ: đừng dùng lại số đếm từ mô hình cũ.

### Bẫy và Nên làm khác nhau thế nào?

Nhưng cẩn thận ba bẫy. Ép câu trả lời quá ngắn làm mất ý, hoặc bị cắt giữa chừng khi chạm giới hạn token đầu ra. Dùng tỉ lệ tiếng Anh cho văn bản tiếng Việt làm sai ngân sách. Và nén prompt quá tay có thể xóa mất chỉ dẫn quan trọng.
