---
id: video-local-llm-intro
title: Chạy mô hình AI trên máy của bạn
description: Chạy mô hình AI trên máy của bạn. Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay.
date: 2026-12-21
order: 900
category: basics
flow: Cục bộ nghĩa là gì>Riêng tư gồm gì>Các đánh đổi>Lối đi cho người mới>Đi sâu hơn
glance: Video=4:33, 7 chương|Nguồn=4 tài liệu gốc|Kiểm chứng=2026-12-21
sources: Quickstart - Ollama|https://docs.ollama.com/quickstart;;Ollama documentation - Ollama|https://docs.ollama.com/;;ollama/LICENSE at main · ollama/ollama · GitHub|https://github.com/ollama/ollama/blob/main/LICENSE;;GitHub - ollama/ollama: Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other mo|https://github.com/ollama/ollama
level: Người mới bắt đầu
verified: 2026-12-21
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: chay-mo-hinh-ai-tren-may-cua-ban
status: draft_post
---

AI có chat được khi không có mạng không? Được, chỉ 3 việc cần mạng, và trò chuyện không nằm trong đó.

Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.

{{video}}

Thông thường mô hình chạy trên máy của nhà cung cấp. Chạy cục bộ thì tệp nằm trên ổ đĩa và máy bạn làm việc.

Trang ngoại tuyến của LM Studio nêu ba việc cần mạng: tìm kiếm, tải xuống, và kiểm tra cập nhật.

Kế hoạch gồm năm chặng: cục bộ nghĩa là gì, riêng tư, các đánh đổi, lối đi cho người mới, rồi giấy phép và giới hạn.

Một ý duy nhất xuyên suốt video. Mô hình là một tệp, và máy tính của bạn chạy nó.

## Phần 1: Cục bộ nghĩa là gì

*Trong video: 0:25–0:58*

Bước một. Tài liệu LM Studio nói chạy cục bộ cần trọng số, thường là một hoặc nhiều tệp.

> Bạn cần trọng số.

Tiếp theo tệp phải được nạp. Việc nạp dành chỗ trong RAM cho trọng số và các tham số khác.

1. Tải tệp về
2. Nạp vào RAM
3. Trò chuyện

*Nạp tốn bộ nhớ*

Không có bộ nhớ thì không có mô hình. Vì thế laptop nhỏ và máy bàn lớn chạy khác nhau hẳn.

> **RAM**: nơi mô hình đã nạp nằm

Đây là minh họa vô hại với tên mô hình bịa. Không có kết quả thật, và không tải gì cả.

Lệnh run làm ba việc: đặt tên một mô hình, tải nó một lần, rồi mở cuộc trò chuyện trên máy bạn.

- Đặt tên mô hình
- Tải về một lần
- Mở cuộc chat

Hướng dẫn nhanh của Ollama nói thêm: với mô hình cục bộ, hoàn toàn không cần khóa API.

> **KHÔNG KHÓA**: cho mô hình cục bộ, theo tài liệu ([nguồn](https://docs.ollama.com/quickstart))

Khóa thuộc về đường đám mây. Hãy tách riêng: đám mây cần đăng nhập và khóa, cục bộ không cần khóa.

| Mô hình đám mây | Mô hình cục bộ |
| --- | --- |
| Cần đăng nhập | Không khóa API |
| Cần khóa API | Chạy trên máy bạn |

{{still:1}}

## Phần 2: Riêng tư gồm gì

*Trong video: 0:58–1:35*

Bước hai, lời hứa riêng tư. LM Studio nói những gì bạn gõ cho mô hình đã tải không rời khỏi thiết bị.

> Ở lại trên thiết bị.

Đó là lời của nhà phát hành. Chúng tôi chỉ trích dẫn, chưa chứng minh, và không kiểm tra lưu lượng mạng.

- Trích lời nhà phát hành
- Không chứng minh
- Không đo lưu lượng

Ngoại tuyến bạn vẫn chat, dùng tài liệu và chạy máy chủ cục bộ. Tìm kiếm, tải xuống, cập nhật cần mạng.

| Chạy ngoại tuyến | Cần mạng |
| --- | --- |
| Chat với mô hình đã tải | Tìm mô hình |
| Chat với tài liệu bạn | Tải mô hình, runtime |
| Chạy máy chủ cục bộ | Kiểm tra cập nhật app |

{{still:2}}

Nên thứ tự rất quan trọng: tải khi còn mạng, rồi tắt wifi, rồi trò chuyện ngoại tuyến.

1. Tải khi có mạng
2. Tắt wifi
3. Chat ngoại tuyến

*Mạng chỉ để tải*

Coi chừng một cái bẫy. Ollama còn có mô hình đám mây chạy không cần GPU cục bộ. Đó không phải máy bạn.

- Đám mây: không cần GPU
- Cục bộ: máy của bạn
- Chọn cục bộ có chủ ý

Chúng tôi không thấy tuyên bố riêng tư nào trên trang tài liệu Ollama, nên không đưa ra cam kết nào cho nó.

> **KHÔNG NÊU**: nơi tài liệu im lặng ([nguồn](https://docs.ollama.com/))

Hãy xem tài liệu riêng của từng công cụ. Lời hứa của công cụ này không bao giờ áp cho công cụ khác.

> Mỗi công cụ, tài liệu riêng.

## Phần 3: Các đánh đổi

*Trong video: 1:35–2:30*

Có năm đánh đổi cần cân nhắc: kích thước, bộ nhớ, chất lượng, ổ đĩa và thời gian, cuối cùng là bảo trì.

- Kích thước
- Bộ nhớ
- Chất lượng
- Ổ đĩa và thời gian
- Bảo trì

Đánh đổi một, kích thước. Theo LM Studio, máy ít bộ nhớ nên dùng mô hình nhỏ hơn và ngữ cảnh vừa phải.

> Mô hình nhỏ, ngữ cảnh nhỏ.

Kích thước ngữ cảnh là lượng văn bản mô hình giữ cùng lúc. Ngữ cảnh lớn hơn cần nhiều bộ nhớ hơn.

> **NGỮ CẢNH**: văn bản mô hình giữ cùng lúc ([nguồn](https://docs.ollama.com/quickstart))

Đánh đổi hai, bộ nhớ. Trọng số và ngữ cảnh đều dùng nó. Ít bộ nhớ đồ họa thì RAM hệ thống giúp, nhưng chậm hơn.

1. Trọng số mô hình
2. Cửa sổ ngữ cảnh
3. RAM và VRAM

*Ít bộ nhớ, trả lời chậm hơn*

Đánh đổi ba, chất lượng. Các lựa chọn tải là cùng một mô hình ở các mức lượng tử hóa khác nhau.

> Cùng mô hình, nén khác nhau.

Lượng tử hóa nén tệp mô hình. Tệp nhỏ đi, nhưng chất lượng giảm ở mức nào đó.

1. Mô hình đầy đủ
2. Nén lại
3. Nhỏ hơn, yếu hơn

*Đổi chất lượng lấy dung lượng*

Đánh đổi bốn, ổ đĩa và thời gian. Ollama ghi dung lượng tải ngay cạnh câu lệnh run.

> **DUNG LƯỢNG**: ghi cạnh câu lệnh run ([nguồn](https://docs.ollama.com/quickstart))

Trước khi bắt đầu, kiểm tra bốn thứ: dung lượng tệp, ổ đĩa trống, bộ nhớ, và giấy phép.

- Xem dung lượng tệp
- Xem ổ đĩa trống
- Xem bộ nhớ
- Xem giấy phép

Đánh đổi năm, bảo trì. Runtime tải riêng, ứng dụng tự kiểm tra cập nhật, và bạn tự giữ nó chạy.

> Bạn giữ nó chạy.

Trực tuyến dễ dùng, luôn có mạng. Cục bộ cho quyền kiểm soát và ngoại tuyến, đổi lại bạn phải bảo trì.

| Trực tuyến hơn ở | Cục bộ hơn ở |
| --- | --- |
| Không cần phần cứng | Dùng ngoại tuyến |
| Không phải bảo trì | Tệp nằm trên ổ đĩa |
| Dùng ở đâu cũng được | Bạn tự lo bảo trì |

{{still:3}}

Quan điểm của chúng tôi, không phải quy tắc: cục bộ hợp khi cần làm ngoại tuyến, giữ tệp ở nhà, hoặc thích mày mò.

- Cần làm ngoại tuyến
- Tệp ở lại máy
- Bạn thích mày mò

## Phần 4: Lối đi cho người mới

*Trong video: 2:30–3:21*

Lối cho người mới có bốn bước trước khi cài: đọc tài liệu, xem yêu cầu, rồi cả hai giấy phép.

1. Đọc tài liệu
2. Xem yêu cầu
3. Giấy phép phần mềm
4. Giấy phép mô hình

*Đọc trước, cài sau*

Giấy phép là hai thứ riêng. Mã Ollama trên GitHub theo giấy phép MIT. Chỉ áp dụng cho phần mềm chạy.

> **MIT**: giấy phép phần mềm Ollama ([nguồn](https://github.com/ollama/ollama/blob/main/LICENSE))

Mô hình có giấy phép riêng. LM Studio ghi rằng mô hình theo nhiều giấy phép, với mức độ mở khác nhau.

| Phần mềm chạy | Mô hình |
| --- | --- |
| Phần mềm, giấy phép riêng | Trọng số, giấy phép khác |
| Ollama: MIT | Mỗi mô hình một khác |

{{still:4}}

Vậy hãy đọc cả hai giấy phép, mỗi một lần, trước khi tải bất cứ thứ gì.

> Cả hai giấy phép, mỗi lần.

Với Ollama, tải ứng dụng cho macOS, Windows hoặc Linux, chạy một mô hình, rồi gõ slash bye để thoát.

1. Tải ứng dụng
2. Chạy một mô hình
3. Gõ /bye để thoát

*Từ hướng dẫn nhanh chính thức*

Trong cuộc chat, bạn gõ câu hỏi, đọc câu trả lời, rồi thoát bằng slash bye. Một lần nữa, chỉ là ví dụ.

Với LM Studio chỉ ba bước: thẻ Discover để tải, thẻ Chat để nạp, rồi trò chuyện.

- Thẻ Discover: tải
- Thẻ Chat: nạp
- Rồi trò chuyện

Hãy xem trang yêu cầu hệ thống của LM Studio trước, vì nó liệt kê điều mỗi hệ điều hành cần.

> **MỖI HỆ**: yêu cầu cần xem trước

Thử lần đầu: khi mô hình đã tải xong, tắt wifi và hỏi một câu bạn đã biết đáp án.

> Thử khi tắt wifi.

Nếu nó trả lời, mô hình thật sự chạy trên máy bạn. Nếu không, hãy xem lại mô hình đã chọn.

1. Tắt wifi
2. Nó trả lời
3. Chạy trên máy bạn

*Cách tự kiểm tra của chúng tôi*

## Phần 5: Đi sâu hơn

*Trong video: 3:21–3:58*

Giờ đến lớp chuyên sâu: điều ta có thể khẳng định, điều không thể, và lỗi nào hay bắt người mới.

Có tài liệu: chat ở lại thiết bị, mô hình đã tải chạy ngoại tuyến, và mô hình Ollama cục bộ không cần khóa.

| Có tài liệu | Chưa có ở đây |
| --- | --- |
| LM Studio: chat ở lại máy | Tốc độ trên máy bạn |
| Mô hình đã tải chạy offline | Chất lượng so với online |
| Ollama cục bộ: không khóa | Cam kết riêng tư Ollama |

{{still:5}}

Chưa có tài liệu ở đây về tốc độ, chất lượng so với trực tuyến, hay cam kết riêng tư của Ollama. Nên ta không nêu.

> **KHÔNG CÓ**: số liệu tốc độ, chất lượng ta nêu được

Bốn lỗi hay gặp: vô tình chọn đám mây, mô hình quá lớn, chưa đọc giấy phép, không kiểm tra câu trả lời.

- Vô tình chọn đám mây
- Mô hình quá lớn
- Chưa đọc giấy phép
- Không kiểm tra đáp án

Lỗi cuối là quan điểm của chúng tôi: mô hình cục bộ vẫn có thể sai, nên hãy kiểm tra câu trả lời.

> Cục bộ vẫn có thể sai.

Cách làm của chúng tôi: biết giới hạn máy, thử một mô hình nhỏ với việc thật của bạn, cần thì dùng cái lớn hơn.

1. Biết giới hạn
2. Thử mô hình nhỏ
3. Cần thì lớn hơn

*Ý kiến của ta, không phải quy tắc*

Tên mô hình đổi rất nhanh nên chúng tôi không nêu tên nào. Phần cứng quyết định, nên bài thử của bạn là con số.

> Bài thử của bạn là con số.

## Phần 6: Từ hôm nay, chat không cần mạng

*Trong video: 3:58–4:33*

Tập sau: chọn mô hình cho máy tính của bạn.

> Tiếp: chọn mô hình

Tóm lại: mô hình là một tệp, nó nạp vào bộ nhớ, hãy xem cả hai giấy phép, và chấp nhận bảo trì.

- Mô hình là một tệp
- Nó nạp vào bộ nhớ
- Xem cả hai giấy phép
- Chấp nhận bảo trì

Đánh đổi: bạn được kiểm soát và chat ngoại tuyến, trả bằng bộ nhớ và bảo trì, nên hãy chọn cục bộ có chủ ý.

1. Được kiểm soát
2. Trả bằng bộ nhớ
3. Chọn có chủ ý

*Được kiểm soát, trả bằng bảo trì*

{{still:6}}

Hôm nay hãy thử: đọc tài liệu và giấy phép của một phần mềm chạy, tải một mô hình nhỏ, rồi thử khi tắt wifi.

- Đọc tài liệu, giấy phép
- Tải một mô hình nhỏ
- Thử khi tắt wifi

Tóm lại, chỉ ba việc cần mạng; khi tệp mô hình đã nằm trên ổ đĩa, lần trò chuyện tới cần số không.

> 3 việc cần mạng, 0 cho chat.

## Đi sâu hơn

### Cách chúng tôi kiểm chứng

Mọi đường link trên trang được kiểm tra tự động ngày 2026-12-21: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng. Video có giọng đọc do AI tạo và hình ảnh dựng bằng mã; nội dung đã đối chiếu với tài liệu gốc. Ví dụ ghi là bịa hoặc minh họa không phải kết quả thật.

## Điểm chính

- Bạn cần trọng số.
- Ở lại trên thiết bị.
- Mô hình nhỏ, ngữ cảnh nhỏ.
- Đọc trước, cài sau
- Cục bộ vẫn có thể sai.
- Tiếp: chọn mô hình

## Câu hỏi thường gặp

### Trực tuyến và Cục bộ khác nhau thế nào?

Thông thường mô hình chạy trên máy của nhà cung cấp. Chạy cục bộ thì tệp nằm trên ổ đĩa và máy bạn làm việc.

### Mô hình đám mây và Mô hình cục bộ khác nhau thế nào?

Khóa thuộc về đường đám mây. Hãy tách riêng: đám mây cần đăng nhập và khóa, cục bộ không cần khóa.

### Chạy ngoại tuyến và Cần mạng khác nhau thế nào?

Ngoại tuyến bạn vẫn chat, dùng tài liệu và chạy máy chủ cục bộ. Tìm kiếm, tải xuống, cập nhật cần mạng.

### Trực tuyến hơn ở và Cục bộ hơn ở khác nhau thế nào?

Trực tuyến dễ dùng, luôn có mạng. Cục bộ cho quyền kiểm soát và ngoại tuyến, đổi lại bạn phải bảo trì.

### Phần mềm chạy và Mô hình khác nhau thế nào?

Mô hình có giấy phép riêng. LM Studio ghi rằng mô hình theo nhiều giấy phép, với mức độ mở khác nhau.
