---
id: video-context-windows
title: Vì sao AI quên sau 10 tin nhắn? Cửa sổ ngữ cảnh giải thích qua video
seo_title: Vì sao AI quên sau 10 tin nhắn? Giải thích qua video
description: Vì sao chat AI tệ dần sau vài chục tin nhắn: cửa sổ ngữ cảnh, token, attention, phép tính chi phí có nguồn, và 4 cách giữ câu trả lời chính xác.
date: 2026-12-03
order: 900
category: basics
tags: cửa sổ ngữ cảnh|token|chat AI
tagkeys: context-window|tokens|chat
flow: Cuốn sổ nháp, không phải bộ nhớ>Token: đơn vị đo>Bên trong mô hình>Vì sao chat dài trở nên tệ>Cách làm việc cùng nó
glance: Video=4:39, 7 chương|Nguồn=7 tài liệu gốc|Kiểm chứng=2026-12-03
anchors: AI quên sau 10 tin nhắn|vì sao chat AI tệ dần|chat AI càng dài càng kém
sources: Context windows - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Liu và cộng sự (2023), Lost in the Middle: How Language Models Use Long Contexts|https://arxiv.org/abs/2307.03172;;Vaswani và cộng sự (2017), Attention Is All You Need|https://arxiv.org/abs/1706.03762;;Prompt caching - Claude Platform Docs|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude Docs: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Claude Docs: Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Qwen2.5-7B-Instruct: config.json (Hugging Face)|https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/raw/main/config.json
related: context, tokens, caching, rag, system-prompts, choose-approach
level: Người mới bắt đầu
verified: 2026-12-03
value: Video companion with chapter timestamps, a worked prompt-caching cost calculation for the video's 40-turn example, a KV-cache memory calculation from a real open model config, a decision table (new chat vs summary vs retrieval vs caching) and sourced numbers.
format: video-walkthrough
opening: question
video: vi-sao-ai-quen-sau-10-tin-nhan
status: draft_post
---

Vì sao AI quên điều bạn nói chỉ sau 10 tin nhắn? Nó không hỏng. Nó đang chạy đúng thiết kế: mỗi lượt, ứng dụng gửi lại cả cuộc trò chuyện vào một không gian có giới hạn gọi là cửa sổ ngữ cảnh. Video dưới đây giải thích từng bước bằng hình, còn trang này thêm phần tính toán có nguồn để bạn tự kiểm tra.

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Đây là lộ trình. Đầu tiên, cửa sổ ngữ cảnh thực chất là gì. Sau đó là token, đơn vị dùng để đo nó. Rồi chuyện gì xảy ra bên trong mô hình. Và cuối cùng, cách làm việc cùng nó thay vì chống lại nó.

## Phần 1: Cuốn sổ nháp, không phải bộ nhớ

*Trong video: 0:15–0:53*

Mô hình ngôn ngữ không nhớ cuộc trò chuyện của bạn. Mỗi lần bạn bấm gửi, ứng dụng gói toàn bộ cuộc trò chuyện từ đầu. Rồi nó đưa lại cho mô hình, bắt đầu lại từ số không.

> Mô hình không có trạng thái. App gửi lại mọi thứ, mỗi lượt.

Hãy nghĩ nó như một cuốn sổ nháp. Tin nhắn của bạn, câu trả lời, các tệp bạn dán đều được ghi lên cuốn sổ đó. Chỉ dẫn ẩn của ứng dụng cũng vậy. Mô hình đọc toàn bộ cuốn sổ, rồi viết phần tiếp theo.

1. Tin nhắn của bạn
2. Chỉ dẫn app + tệp
3. Mô hình đọc tất cả
4. Câu trả lời

*Mọi thứ nó biết lúc này đều nằm trên sổ*

Kích thước cuốn sổ đó chính là cửa sổ ngữ cảnh. Đó là lượng văn bản tối đa mô hình nhìn được trong một yêu cầu. Thứ gì nằm ngoài giới hạn thì với mô hình coi như không tồn tại.

> **GIỚI HẠN**: Văn bản tối đa mỗi yêu cầu, gồm cả đầu vào và đầu ra ([nguồn](https://platform.claude.com/docs/en/build-with-claude/context-windows))

Vậy bộ nhớ và ngữ cảnh là hai thứ khác nhau. Con người nhớ chuyện tuần trước mà không cần đọc lại. Mô hình chỉ biết những gì đang nằm trên sổ. Các tính năng gọi là bộ nhớ chỉ lưu vài ghi chú ngắn rồi dán lại vào.

| Trí nhớ con người | Cửa sổ ngữ cảnh |
| --- | --- |
| Còn lại qua nhiều ngày | Chỉ trong yêu cầu này |
| Nhớ lại không cần đọc lại | Phải gửi lại mỗi lượt |
| Mờ nhưng bền | Chính xác nhưng tạm thời |

{{still:1}}

## Phần 2: Token: đơn vị đo

*Trong video: 0:53–1:54*

Cửa sổ không được đo bằng từ hay chữ cái. Nó được đo bằng token. Bộ tách token cắt văn bản của bạn thành các mảnh nhỏ. Mỗi mảnh ứng với một con số mà mô hình xử lý được.

1. Văn bản gốc
2. Bộ tách token
3. Các mảnh
4. Mã token

*Mô hình chỉ thấy những con số*

Trong tiếng Anh, một token trung bình khoảng bốn ký tự, tức khoảng ba phần tư một từ. Vậy một nghìn token là chừng 750 từ, khoảng một trang rưỡi.

> **≈ 750 từ**: tương đương khoảng 1.000 token tiếng Anh ([nguồn](https://platform.claude.com/docs/en/build-with-claude/context-windows))

Hãy tính thử. Giả sử cửa sổ là hai trăm nghìn token. Bạn dán một tài liệu năm mươi nghìn token, và đã chat được 30000 token. Còn lại 120000 token cho câu trả lời và mọi thứ sắp tới. Đây là phép tính bạn nên làm trước khi dán.

> **200K − 50K − 30K = 120K**: Ví dụ tính: còn lại bao nhiêu token cho câu trả lời ([nguồn](https://platform.claude.com/docs/en/build-with-claude/context-windows))

Từ phổ biến thường chỉ là một token. Từ hiếm, tên riêng và code bị chặt thành nhiều mảnh. Con số và emoji cũng có thể tốn bất ngờ.

- Từ hiếm bị tách mảnh
- Code và ký hiệu cộng dồn
- Số dài bị vỡ ra
- Emoji có thể tốn vài token

Ngôn ngữ cũng quan trọng. Bộ tách token chủ yếu được xây quanh tiếng Anh. Nên nhiều ngôn ngữ khác cần nhiều token hơn cho cùng một ý. Cùng một tin nhắn bằng tiếng Việt hay tiếng Bồ Đào Nha có thể chiếm nhiều cửa sổ hơn.

| Tiếng Anh | Nhiều ngôn ngữ khác |
| --- | --- |
| Ít token hơn | Nhiều token mỗi câu |
| Nhét được nhiều hơn | Cửa sổ đầy sớm hơn |

{{still:2}}

Và cửa sổ là dùng chung. Câu hỏi, tệp, lịch sử và câu trả lời đang viết đều tính vào cùng một tổng. Một câu trả lời rất dài sẽ để lại ít chỗ cho mọi thứ còn lại.

Các mô hình suy nghĩ từng bước trước khi trả lời cũng tốn token cho phần suy nghĩ đó. Token suy luận chiếm chỗ y như văn bản thường, nên câu hỏi khó có thể ngốn cửa sổ rất nhanh.

> Token suy luận cũng tính vào ngân sách.

## Phần 3: Bên trong mô hình

*Trong video: 1:54–2:38*

Bên trong mô hình có một cơ chế gọi là attention. Nó cho phép mỗi token nhìn các token khác để quyết định cái gì quan trọng. Nhờ vậy từ nó được nối đúng với danh từ cách đó nhiều câu.

1. Token
2. Nhìn mọi token trước
3. Cân nhắc điều quan trọng
4. Tạo ra ý nghĩa

*Mỗi token mới có thể nhìn lại cả cuốn sổ*

{{still:3}}

Điều này mạnh nhưng đắt. Nếu làm ngây thơ, so mỗi token với mọi token khác thì chi phí tăng theo bình phương độ dài. Văn bản gấp đôi thì phần việc đó tăng gần gấp bốn.

> **Gấp 2 văn bản → gấp 4 việc**: Chi phí attention cơ bản tăng theo bình phương ([nguồn](https://arxiv.org/abs/1706.03762))

Các kỹ sư chống lại điều này bằng nhiều mẹo khéo. Attention tối ưu, lưu đệm kết quả trung gian và các phương pháp thưa đều giảm chi phí. Nhưng đầu vào dài vẫn chậm và đắt hơn đầu vào ngắn.

- Attention nhanh hơn
- Bộ đệm key-value cho phần đã tính
- Attention thưa thông minh hơn
- Vẫn vậy: dài hơn là chậm hơn

Bộ đệm cũng có giá. Để khỏi tính lại quá khứ, mô hình lưu giá trị trung gian cho từng token. Bộ nhớ đó tăng theo độ dài cuộc trò chuyện và phải nằm trên card đồ họa.

Đây là phần bất ngờ. Một mô hình có thể nhận cửa sổ khổng lồ mà vẫn dùng nó không đều. Các nghiên cứu về prompt dài cho thấy một điều. Mô hình dùng thông tin ở đầu và cuối tốt hơn những dữ kiện bị chôn ở giữa.

> Đầu và cuối được chú ý. Phần giữa thì mờ.

## Phần 4: Vì sao chat dài trở nên tệ

*Trong video: 2:38–3:37*

Khi cuộc chat dài ra, cuốn sổ đầy dần tin nhắn cũ, ngõ cụt và các lần sửa. Độ chính xác thường giảm khi prompt dài hơn, ngay cả trước khi chạm giới hạn chính thức.

Nhiều thứ hỏng cùng lúc. Chỉ dẫn ban đầu bị loãng. Tin nhắn mâu thuẫn làm nó rối. Nội dung không liên quan tranh giành sự chú ý. Và ở giới hạn, phần cũ nhất bị cắt hoặc tóm tắt.

- Chỉ dẫn đầu bị loãng
- Sửa cũ mâu thuẫn với mới
- Văn bản thừa gây xao nhãng
- Chạm giới hạn thì phần cũ bị bỏ

Chi phí cũng quan trọng. Hầu hết dịch vụ tính tiền mọi token đầu vào ở mỗi lượt. Cuộc trò chuyện dài nghĩa là bạn trả tiền để gửi lại cùng một lịch sử hết lần này đến lần khác. Và câu trả lời đến chậm hơn.

| Chat ngắn, tập trung | Chat không hồi kết |
| --- | --- |
| Rẻ | Trả tiền lịch sử mỗi lượt |
| Nhanh | Trả lời chậm hơn |
| Chỉ dẫn rõ | Câu trả lời trôi dạt |

{{still:4}}

Một ví dụ cụ thể. Bạn chat 40 lượt về một bản hợp đồng dài 20000 token. Mỗi lượt, toàn bộ hợp đồng được gửi lại. 40 nhân 20000 là 800000 token đầu vào, chỉ cho một tài liệu. Mở chat mới với bản tóm tắt hai nghìn token thì mỗi lượt nhẹ hơn mười lần.

1. Hợp đồng 20K token
2. Gửi lại 40 lượt
3. = 800K token đầu vào
4. Tóm tắt 2K: nhẹ hơn 10 lần

*Giả định: tài liệu 20.000 token, 40 lượt hỏi*

Có một mẹo hữu ích từ phía nhà cung cấp gọi là prompt caching. Nếu phần đầu prompt giữ nguyên, hệ thống có thể dùng lại công việc đã làm. Nhờ vậy các yêu cầu lặp lại rẻ hơn và nhanh hơn.

> **−90%**: Phần đầu prompt giữ nguyên được lưu đệm: đọc lại rẻ hơn tới 90% ([nguồn](https://platform.claude.com/docs/en/build-with-claude/prompt-caching))

Ba lỗi hay gặp nhất. Dán cả tài liệu khi chỉ cần vài đoạn. Giữ một chat cho mọi việc. Và quên rằng câu trả lời dài cũng ăn token. Tránh ba lỗi này là bạn đã khá hơn đa số người dùng.

- Dán cả tài liệu, chỉ cần vài đoạn
- Một chat cho mọi việc
- Quên rằng câu trả lời cũng tốn token

## Phần 5: Cách làm việc cùng nó

*Trong video: 3:37–4:19*

Thứ nhất, hãy mở chat mới cho mỗi việc mới. Một cuốn sổ sạch tốt hơn một cuốn sổ chen chúc, và không gì từ chủ đề cũ can thiệp được.

- Mỗi chat một việc
- Đổi chủ đề thì mở chat mới
- Đừng dán thứ không cần

Thứ hai, khi buộc phải tiếp tục một chat, hãy nhờ mô hình viết bản tóm tắt ngắn. Gồm các quyết định và dữ kiện đến giờ. Sau đó mở chat mới và chỉ dán bản tóm tắt. Bạn giữ được kiến thức và bỏ được nhiễu.

1. Chat dài
2. Nhờ tóm tắt
3. Chat mới
4. Chỉ dán bản tóm tắt

*Mang theo kiến thức, bỏ lại nhiễu*

Thứ ba, đặt tài liệu quan trọng ở nơi mô hình chú ý. Đặt chỉ dẫn chính ở đầu, đặt câu hỏi ở cuối. Rồi nhắc lại ngắn gọn các quy tắc then chốt trước yêu cầu cuối.

- Chỉ dẫn trước
- Câu hỏi sau cùng
- Nhắc lại quy tắc then chốt một lần
- Đừng chôn dữ kiện chính ở giữa

Thứ tư, đừng dán cả một thư viện khi bạn chỉ cần vài đoạn. Hệ thống truy xuất tìm trong tài liệu của bạn trước, rồi chỉ gửi các đoạn liên quan vào cửa sổ.

| Dán tất cả | Truy xuất phần liên quan |
| --- | --- |
| Làm đầy cửa sổ | Đầu vào nhỏ, tập trung |
| Giấu mất câu trả lời | Chính xác hơn |
| Tốn hơn | Chi phí thấp hơn |

{{still:5}}

Và hãy nhớ, cửa sổ lớn hơn là cuốn sổ lớn hơn, không phải bộ não tốt hơn. Nó cho phép bạn đưa vào nhiều hơn. Nhưng chất lượng vẫn phụ thuộc vào thứ bạn đưa vào và vị trí bạn đặt nó.

> Cửa sổ lớn ≠ suy nghĩ tốt hơn. Hãy chọn lọc đầu vào.

## Phần 6: Tóm tắt

*Trong video: 4:19–4:39*

Hãy tóm tắt lại. Mô hình không có bộ nhớ, chỉ có một cuốn sổ được gửi lại mỗi lượt. Kích thước cuốn sổ là cửa sổ ngữ cảnh, đo bằng token, dùng chung cho đầu vào và đầu ra.

1. Sổ nháp gửi lại mỗi lượt
2. Đo bằng token
3. Đầu vào + đầu ra chung
4. Dài thì đắt và lệch

*Không có bộ nhớ, chỉ có cửa sổ ngữ cảnh*

{{still:6}}

Vậy hãy giữ chat ngắn và tập trung. Khi nó trôi dạt, tóm tắt rồi bắt đầu lại. Đặt phần quan trọng ở đầu và cuối, và chỉ gửi thứ công việc cần.

> **4 QUY TẮC**: Chat ngắn · Tóm tắt · Hai đầu · Chỉ gửi thứ cần ([nguồn](https://platform.claude.com/docs/en/build-with-claude/context-windows))

## Đi sâu hơn: ba phép tính đằng sau video

Phần này dành cho người muốn tự kiểm tra con số. Nếu bạn mới làm quen, hãy đọc trước bài [cửa sổ ngữ cảnh là gì và cách sửa khi AI quên](@guide:context) và bài [token trong AI](@guide:tokens).

### Phép tính 1: prompt caching làm ví dụ 40 lượt rẻ đi bao nhiêu

Trong video, bạn hỏi 40 lượt về một hợp đồng 20.000 token, nên mô hình đọc lại 800.000 token đầu vào. Theo [tài liệu prompt caching của Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), ghi vào bộ đệm (thời hạn 5 phút) tính 1,25 lần giá token đầu vào thường, còn đọc lại từ bộ đệm tính 0,1 lần. Bộ đệm mặc định sống 5 phút.

| Cách gửi | Cách tính | Tương đương token giá thường |
| --- | --- | --- |
| Không dùng bộ đệm | 40 × 20.000 | 800.000 |
| Có bộ đệm, hỏi liên tục | 20.000 × 1,25 + 39 × 20.000 × 0,1 | 103.000 |

Tức là phần hợp đồng rẻ đi khoảng 87%. Giả định: hợp đồng nằm ở đầu prompt và không đổi, mỗi lượt cách lượt trước dưới 5 phút, chưa tính câu hỏi và câu trả lời mới của từng lượt. Một số mô hình mới còn có giá đọc bộ đệm thấp hơn 0,1 lần, xem bảng giá trong cùng tài liệu. Muốn tự thử, đọc bài [dự án nhỏ để thấy prompt caching hoạt động](@guide:caching).

Lưu ý: bộ đệm làm rẻ và nhanh hơn, nhưng không làm cửa sổ rộng hơn. Hợp đồng vẫn chiếm 20.000 token trong mỗi lượt, và vấn đề lạc ở giữa vẫn còn.

### Phép tính 2: vì sao ngữ cảnh dài tốn bộ nhớ máy chủ

Bộ đệm key-value lưu hai vector (key và value) cho mỗi token, ở mỗi lớp, cho mỗi đầu attention key-value. Lấy một mô hình mở có cấu hình công khai là Qwen2.5-7B-Instruct: [tệp config.json](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/raw/main/config.json) ghi 28 lớp, 28 đầu attention, 4 đầu key-value, kích thước ẩn 3584 (mỗi đầu 128 chiều) và kiểu bfloat16 (2 byte).

- Mỗi token: 2 × 28 lớp × 4 đầu × 128 chiều × 2 byte = 57.344 byte, khoảng 56 KiB.
- Một cuộc trò chuyện 32.768 token (độ dài vị trí tối đa trong cấu hình đó): khoảng 1,75 GiB bộ nhớ GPU, chỉ cho một người dùng.
- Nếu mỗi đầu trong 28 đầu đều có key-value riêng, con số sẽ gấp 7 lần, khoảng 12,25 GiB. Chia sẻ key-value giữa các đầu là một trong những mẹo khiến ngữ cảnh dài khả thi.

Đây là phép tính của chúng tôi trên một mô hình mở; các dịch vụ thương mại không công bố cấu hình, nên đừng áp con số này cho họ.

### Phép tính 3: vì sao văn bản gấp đôi thì việc gấp bốn

Bảng 1 trong bài báo [Attention Is All You Need](https://arxiv.org/abs/1706.03762) ghi độ phức tạp mỗi lớp của self-attention là O(n²·d), với n là số token và d là số chiều. Khi n tăng gấp đôi, n² tăng gấp bốn. Các kỹ thuật attention tối ưu giảm chi phí thực tế, nhưng không xóa được hệ quả: prompt dài vẫn chậm và đắt hơn.

### Những điều tài liệu gốc nói rõ (kiểm tra ngày 2026-12-03)

- Cửa sổ ngữ cảnh chứa cả lịch sử hội thoại lẫn phần mô hình đang viết ra, gồm system prompt, tin nhắn và định nghĩa công cụ ([Claude Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)). Xem thêm bài [mổ xẻ một system prompt](@guide:system-prompts).
- Token suy luận (thinking) cũng tính vào giới hạn cửa sổ. Tùy đời mô hình, API giữ lại hoặc tự bỏ các khối suy luận của lượt trước.
- Khi đầu vào vượt cửa sổ, API trả lỗi "prompt is too long" chứ không âm thầm cắt bớt. Việc tóm tắt hay bỏ tin nhắn cũ là do ứng dụng chat làm, mỗi ứng dụng một kiểu.
- Nghiên cứu [Lost in the Middle](https://arxiv.org/abs/2307.03172) của Liu và cộng sự thấy kết quả thường tốt nhất khi thông tin cần dùng nằm ở đầu hoặc cuối prompt, và giảm rõ khi nó nằm ở giữa.

### Chọn cách nào khi chat bắt đầu trôi

| Tình huống | Nên làm | Vì sao |
| --- | --- | --- |
| Đổi sang việc khác | Mở chat mới | Không mang theo nhiễu của chủ đề cũ |
| Cùng việc, chat đã rất dài | Nhờ tóm tắt rồi mở chat mới | Giữ quyết định, bỏ các lần sửa và ngõ cụt |
| Cần tra một kho tài liệu lớn | Truy xuất (RAG), chỉ gửi đoạn liên quan | Đầu vào nhỏ và đúng chỗ hơn, xem bài [RAG cho người mới](@guide:rag) |
| Hỏi nhiều lần trên cùng một tài liệu qua API | Prompt caching | Rẻ và nhanh hơn, nhưng cửa sổ không rộng thêm |
| Không chắc nên dùng prompt, RAG hay fine-tuning | Đi theo cây quyết định | Xem bài [prompt, RAG hay fine-tuning](@guide:choose-approach) |

Khi nào lời khuyên này không áp dụng: nếu bạn chỉ hỏi vài câu ngắn, cửa sổ còn rất trống và mở chat mới không giúp gì thêm.

### Các con số trong video và nguồn

| Con số | Ý nghĩa | Nguồn |
| --- | --- | --- |
| ≈ 750 từ | tương đương khoảng 1.000 token tiếng Anh | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/context-windows) |
| 200K − 50K − 30K = 120K | Ví dụ tính: còn lại bao nhiêu token cho câu trả lời | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/context-windows) |
| Tiếng Anh 16 / Tiếng Bồ Đào Nha 18 / Tiếng Đức 19 / Tiếng Việt 20 / Tiếng Pháp 20 | Cùng một ý, mỗi ngôn ngữ tốn bao nhiêu token? | tự đo bằng tiktoken; câu “Mô hình không nhớ cuộc trò chuyện…” ở 5 ngôn ngữ |
| Gấp 2 văn bản → gấp 4 việc | Chi phí attention cơ bản tăng theo bình phương | [arxiv.org](https://arxiv.org/abs/1706.03762) |
| −90% | Phần đầu prompt giữ nguyên được lưu đệm: đọc lại rẻ hơn tới 90% | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) |
| 4 QUY TẮC | Chat ngắn · Tóm tắt · Hai đầu · Chỉ gửi thứ cần | [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/context-windows) |

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-03: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo (VieNeu) và hình ảnh dựng bằng mã; nội dung do đội ngũ AutoViral biên soạn và kiểm chứng với tài liệu gốc.

### Đọc thêm trên AI Step Guide

- [Cửa sổ ngữ cảnh: vì sao AI quên và cách sửa](@guide:context)
- [Token trong AI: 6 hiểu lầm khiến bạn tốn tiền](@guide:tokens)
- [Prompt caching: dự án nhỏ 45 phút để thấy cache hoạt động](@guide:caching)
- [RAG cho người mới: trả lời những câu hỏi khó nhằn](@guide:rag)
- [System prompt: mổ xẻ một bản nháp rồi viết lại](@guide:system-prompts)
- [Prompt, RAG hay fine-tuning: cây quyết định](@guide:choose-approach)

## Điểm chính

- Mô hình không có trí nhớ giữa các lượt: ứng dụng gửi lại cả cuộc trò chuyện mỗi lần bạn bấm gửi.
- Cửa sổ ngữ cảnh đo bằng token và dùng chung cho câu hỏi, tài liệu, lịch sử, phần suy luận và câu trả lời.
- Chat càng dài càng chậm, càng tốn và dễ trôi, kể cả trước khi chạm giới hạn chính thức.
- Đặt chỉ dẫn ở đầu, câu hỏi ở cuối, đừng chôn dữ kiện quan trọng ở giữa.
- Mở chat mới cho việc mới; khi buộc phải tiếp tục, tóm tắt rồi bắt đầu lại.

## Câu hỏi thường gặp

### Vì sao AI quên điều tôi dặn ở đầu cuộc chat?

Thường là chỉ dẫn vẫn còn trong cửa sổ nhưng bị loãng giữa rất nhiều tin nhắn sau, hoặc ứng dụng đã tóm tắt hay bỏ phần cũ khi cuộc chat quá dài. Nhắc lại quy tắc chính ngay trước yêu cầu cuối, hoặc tóm tắt rồi mở chat mới.

### Cửa sổ ngữ cảnh lớn hơn có làm AI thông minh hơn không?

Không. Cửa sổ lớn cho phép đưa vào nhiều văn bản hơn, nhưng chất lượng vẫn phụ thuộc vào việc bạn đưa gì vào và đặt ở đâu. Thông tin nằm giữa prompt dài thường được dùng kém hơn thông tin ở đầu hoặc cuối.

### Tiếng Việt có tốn nhiều token hơn tiếng Anh không?

Thường là có: bộ tách token được xây chủ yếu quanh tiếng Anh, nên cùng một ý bằng tiếng Việt có thể cần nhiều token hơn và làm đầy cửa sổ sớm hơn. Cách chắc nhất là đếm thử bằng công cụ đếm token của chính dịch vụ bạn dùng.

### Prompt caching có làm cửa sổ ngữ cảnh rộng hơn không?

Không. Bộ đệm chỉ giúp đọc lại phần đầu prompt giống hệt rẻ và nhanh hơn. Phần đó vẫn chiếm chỗ trong cửa sổ ở mỗi lượt.

### Khi nào nên mở một cuộc chat mới?

Khi bạn đổi sang việc khác, khi câu trả lời bắt đầu mâu thuẫn với các quyết định trước, hoặc khi cuộc chat đã chứa nhiều lần sửa và ngõ cụt. Mang theo một bản tóm tắt ngắn các quyết định và dữ kiện, không mang cả lịch sử.
