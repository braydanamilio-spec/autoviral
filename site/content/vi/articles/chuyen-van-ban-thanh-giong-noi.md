---
id: text-to-speech
title: Chuyển văn bản thành giọng nói miễn phí: cách chọn và kiểm giấy phép
seo_title: Chuyển văn bản thành giọng nói miễn phí, đúng giấy phép
description: Chuyển văn bản thành giọng nói bằng giọng máy, phần mềm mã nguồn mở hay dịch vụ đám mây, và những điều cần kiểm trước khi đăng file âm thanh.
order: 236
category: workflows
tags: văn bản thành giọng nói|giọng AI|giấy phép
tagkeys: text-to-speech|ai-voice|licensing
flow: Xác định mục đích>Chọn cách làm>Đọc điều khoản>Thử một đoạn>Lưu bằng chứng
glance: Chỉ để nghe=giọng có sẵn trên máy|Đăng công khai=đọc giấy phép trước|Miễn phí không có nghĩa là=được dùng lại tùy ý
anchors: chuyển văn bản thành giọng nói|đọc văn bản bằng AI miễn phí|giấy phép giọng đọc AI|tạo file âm thanh từ văn bản
sources: Apple: thỏa thuận cấp phép phần mềm macOS Tahoe|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: có được đăng nội dung đã tạo không|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: điều khoản bổ sung của Gemini API|https://aistudio.google.com/docs/terms;;Piper: phần mềm đọc mã nguồn mở|https://github.com/OHF-Voice/piper1-gpl;;Piper: danh sách giọng và model card|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: hướng dẫn dòng lệnh|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Người mới
value: Tách chuyện nghe và chuyện đăng, so bốn cách miễn phí theo việc có xuất được file không, và dẫn điều khoản chính thức về việc dùng lại giọng.
format: decision-tree
opening: question
date: 2027-03-05
publish_at: 2027-03-05T01:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Muốn **chuyển văn bản thành giọng nói** miễn phí thì nên dùng gì? Hãy trả lời một câu trước: ngoài bạn ra, có ai nghe file đó không? Nếu chỉ cần máy đọc cho bạn nghe, giọng có sẵn trên điện thoại hay máy tính thường là đủ. Nếu cần file âm thanh cho video, khóa học, gian hàng hay podcast, hãy chọn theo giấy phép trước, rồi mới chọn theo giọng hay.

"Dùng miễn phí" và "được đăng miễn phí" là hai lời hứa khác nhau. Nút đọc không mất tiền vẫn có thể kèm giới hạn với bản thu của nó. Bài này tóm lại điều các trang chính thức ghi vào ngày kiểm tra. Đây không phải tư vấn pháp lý.

## Bắt đầu từ mục đích

Đi lần lượt và dừng ở dòng khớp đầu tiên.

1. **Chỉ nghe lại chữ của mình** để soát lỗi, học hay hỗ trợ đọc: dùng tính năng đọc trên máy hoặc giọng của trình duyệt. Không cần file.
2. **Cần file cho việc riêng tư:** phần mềm chạy trên máy hoặc gói miễn phí của dịch vụ đám mây đều có thể được. Vẫn nên xem điều khoản.
3. **Đăng công khai, không kiếm tiền:** kiểm xem có được chia sẻ không và có phải ghi nguồn không.
4. **Đăng để kinh doanh hoặc bật kiếm tiền:** cần điều khoản cho phép dùng thương mại một cách rõ ràng. Không tìm thấy câu đó thì đừng tự cho là được.
5. **Muốn giọng giống một người thật cụ thể:** dừng lại. Việc này cần người đó đồng ý, và giọng nhái còn bị dùng để lừa đảo. Xem [lừa đảo giả giọng bằng AI](@guide:voice-clone-scams).

## So sánh bốn cách miễn phí

| Cách | Có file không | Chữ có rời máy không | Giấy phép cần đọc |
| --- | --- | --- | --- |
| Giọng của hệ điều hành | Tùy hệ điều hành | Tùy hệ điều hành và giọng | Thỏa thuận cấp phép của hệ điều hành |
| Tính năng đọc của trình duyệt | Không qua API web | Tùy giọng | Điều khoản trình duyệt và hệ điều hành |
| Piper trên máy bạn | Có, file WAV | Không, sau khi đã cài và tải giọng | Giấy phép phần mềm và model card của từng giọng |
| Gói miễn phí đám mây | Thường có | Có | Điều khoản dịch vụ và quy định của gói |

### Giọng của hệ điều hành

Đây là cách nghe nhanh nhất, nhưng chuyện dùng lại dễ bị bỏ qua. Giấy phép macOS Tahoe của Apple là ví dụ rõ. Mục về giọng đọc cho phép dùng giọng hệ thống để làm nội dung của riêng bạn cho mục đích "personal, non-commercial use", tức cá nhân và phi thương mại. Mục đó cũng nói không cho phép cách dùng nào khác, và nêu cả việc thu, đăng, phân phối lại trong bối cảnh có lợi nhuận, phi lợi nhuận, chia sẻ công khai hay thương mại.

Vì vậy đừng dựa vào giấy phép này để đăng đoạn thu giọng máy Mac đọc mô tả sản phẩm. Hệ điều hành khác có thỏa thuận riêng, hãy đọc đúng bản của máy bạn.

### Giọng của trình duyệt

Trang web có thể nhờ trình duyệt đọc qua giao diện SpeechSynthesis. [Tài liệu MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) mô tả các thao tác đọc, tạm dừng, đọc tiếp, hủy và liệt kê giọng. Tài liệu không có phương thức nào trả về file âm thanh. Danh sách giọng cũng khác nhau giữa các máy.

### Piper chạy trên máy

[Piper](https://github.com/OHF-Voice/piper1-gpl) tự giới thiệu là bộ đọc nơ-ron chạy cục bộ, kho mã ghi giấy phép GPL-3.0. Danh sách giọng có tiếng Việt. Điểm cần nhớ nằm ở [trang giọng đọc](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): mỗi giọng có tệp MODEL_CARD chứa thông tin giấy phép, và một số giọng có thể bị giới hạn chặt. Phần mềm mã nguồn mở không có nghĩa giọng nào cũng dùng tự do.

Nếu bạn quen dòng lệnh, lệnh cài là `pip install piper-tts`. [Hướng dẫn dòng lệnh](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) đưa ví dụ sau, cú pháp có thể thay đổi:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

Đây là giọng tiếng Anh trong ví dụ của tài liệu. Muốn đọc tiếng Việt, chọn một giọng vi_VN trong danh sách và đọc model card của nó trước khi đăng. Nên cài trong [môi trường ảo Python](@guide:python-venv).

### Dịch vụ đám mây

Giọng thường tự nhiên hơn, và điều khoản cần đọc kỹ nhất. Hai ví dụ cho thấy câu trả lời khác nhau thế nào.

[Bài trợ giúp của ElevenLabs](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) ghi gói miễn phí không được dùng thương mại. Nếu đăng nội dung tạo bằng gói này, bạn phải ghi nguồn bằng cách đưa "elevenlabs.io" hoặc "11.ai" vào tiêu đề. Nội dung tạo ngoài thời gian trả phí không được dùng thương mại, kể cả khi sau đó bạn mua gói. Gói trả phí có kèm giấy phép thương mại, nhưng không áp dụng cho nội dung tạo bằng tính năng beta, và vẫn còn các điều khoản khác.

[Điều khoản Gemini API](https://aistudio.google.com/docs/terms) ghi Google không nhận quyền sở hữu nội dung được tạo ra. Với dịch vụ không trả phí, Google dùng nội dung bạn gửi và câu trả lời để cung cấp, cải thiện sản phẩm, và yêu cầu không gửi thông tin nhạy cảm, bí mật hay cá nhân. Google không nhận sở hữu không đồng nghĩa với việc bảo đảm cách bạn dùng là hợp pháp.

## Công cụ của chúng tôi làm được gì

Chúng tôi chưa có công cụ riêng chỉ để chuyển chữ thành file đọc. Gần nhất là [Xưởng video từ kịch bản](/vi/apps/script-to-video-studio/), một công cụ làm video có phần giọng đọc:

- Nghe thử kịch bản bằng giọng có sẵn của trình duyệt. Giọng nghe thử này **không** được ghi vào video hay lưu thành file.
- Nếu dùng khóa API Gemini hoặc ElevenLabs của chính bạn, công cụ tạo giọng AI, ghi vào video và cho tải file WAV.
- Khi đó chữ trong kịch bản đi từ trình duyệt tới nhà cung cấp, theo điều khoản và gói của bạn.
- Bạn cũng có thể tải lên bản ghi giọng của mình.

Công cụ không cấp thêm quyền nào đối với giọng đọc. Điều khoản của nhà cung cấp vẫn quyết định. Hãy giữ khóa API như mật khẩu, xem [cách cất API key an toàn](@guide:api-key-safety).

## Năm câu kiểm giấy phép

Trước khi đăng, tìm câu trả lời bằng chữ trên trang của chính nhà cung cấp.

- **Thương mại:** gói bạn đang dùng có cho phép không?
- **Ghi nguồn:** có bắt buộc không, ghi ở đâu?
- **Thời điểm:** nâng cấp sau có áp dụng cho file làm trước đó không?
- **Nguồn giọng:** giọng mặc định, giọng cộng đồng hay giọng nhân bản, có điều khoản riêng không?
- **Nội dung chữ:** bạn có quyền đọc thành tiếng bài đó không? Giấy phép giọng không cho bạn quyền với bài viết hay sách của người khác.

Sau đó lưu một phiếu ngắn cạnh file âm thanh:

```text
File âm thanh:
Công cụ và gói:
Tên giọng:
Trang điều khoản (URL):
Ngày tôi đọc:
Cho dùng thương mại? (chép nguyên câu)
Bắt buộc ghi nguồn? (đúng cách ghi)
Ai viết phần chữ:
```

Nếu có điểm chưa rõ mà liên quan tới tiền, hãy hỏi nhà cung cấp bằng văn bản hoặc hỏi người có chuyên môn. Cách trang này xử lý báo cáo bản quyền nằm ở [bản quyền và gỡ bỏ](@page:dmca).

## Làm giọng đọc đúng hơn

Thử một đoạn khó trước khi chuyển cả bài. Đưa vào đó tên riêng, con số, ngày tháng, chữ viết tắt và từ tiếng Anh. Đấy là những chỗ cần nghe kỹ.

Khi máy đọc sai, hãy sửa phần chữ đưa vào. Viết đầy đủ chữ viết tắt. Viết ký hiệu thành lời. Tách câu dài làm hai. Thêm dấu chấm ở chỗ muốn ngắt. Giữ riêng bản gốc để các mẹo phiên âm không lọt vào phụ đề hay trang đăng.

Nghe trọn file một lần. Dòng bị bỏ sót hoặc tên thương hiệu đọc sai rất dễ lọt nếu chỉ nghe đoạn đầu. Nếu âm lượng lệch so với các đoạn khác, xem [chuẩn hóa âm lượng](@guide:audio-loudness).

## Báo cho người nghe khi cần

Giọng tổng hợp có thể bị nhầm là người thật. Nếu người nghe có thể hiểu lầm, hãy nói rõ đây là giọng máy. Nền tảng đăng tải có thể có quy định công bố riêng, nên đọc bản hiện hành. Người làm kênh xem thêm [AI cho người làm YouTube](@guide:ai-for-youtube-creators). Chiều ngược lại, từ âm thanh ra chữ, có ở bài [chuyển ghi âm thành văn bản](@guide:transcribe-audio).

## Đi sâu hơn

**Ba lớp có thể mang điều khoản riêng.** Phần mềm chạy mô hình, mô hình giọng và dịch vụ lưu trữ là ba thứ khác nhau. Piper cho thấy rõ: kho mã có một giấy phép, còn mỗi giọng có thông tin riêng.

**Chạy cục bộ không có nghĩa là không giới hạn.** Nó giữ phần chữ ở lại máy, có ích với hợp đồng hay thư riêng, nhưng không đổi giấy phép của giọng. Xem thêm [danh sách kiểm quyền riêng tư](@guide:ai-privacy-checklist).

**Thu lại loa không xóa được giới hạn.** Nếu điều khoản hạn chế cách dùng giọng, quay màn hình để lấy tiếng cũng vẫn bị hạn chế.

**Lưu bằng chứng.** Lưu bản sao trang điều khoản lúc bạn đọc. Chỉ giữ liên kết thì sau này bạn chỉ thấy bản mới.

## Câu hỏi thường gặp

### Giọng đọc miễn phí có dùng cho video kiếm tiền được không?

Chỉ khi điều khoản của đúng giọng và gói đó cho phép dùng thương mại. ElevenLabs ghi gói miễn phí không được. Giấy phép macOS giới hạn giọng hệ thống ở mục đích cá nhân, phi thương mại.

### Làm sao tạo file âm thanh từ chữ mà không mất tiền?

Piper tạo file WAV ngay trên máy. Một số dịch vụ đám mây cho tải file ở gói miễn phí. Giao diện đọc của trình duyệt theo tài liệu MDN chỉ phát tiếng, không trả về file.

### Ghi nguồn thì có được dùng thương mại không?

Không tự động. Ghi nguồn và quyền thương mại là hai điều kiện riêng. Theo bài của ElevenLabs, nội dung gói miễn phí phải ghi nguồn và vẫn không được dùng thương mại.

### Văn bản của tôi có được giữ kín không?

Tùy cách làm. Phần mềm cục bộ có thể chạy mà không gửi chữ đi. Dịch vụ đám mây nhận mọi thứ bạn dán vào, nên bỏ thông tin nhạy cảm ra.
