---
id: text-to-speech
title: Chuyển văn bản thành giọng nói miễn phí: cách chọn và kiểm tra giấy phép
seo_title: Chuyển văn bản thành giọng nói miễn phí, đúng giấy phép
description: Chuyển văn bản thành giọng nói bằng giọng máy, phần mềm mã nguồn mở hay dịch vụ đám mây, và những điều cần kiểm tra trước khi đăng tệp âm thanh.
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
value: Tách riêng việc nghe cho mình và việc đăng công khai, so sánh bốn cách miễn phí theo tiêu chí có xuất được tệp hay không, và dẫn điều khoản chính thức về việc dùng lại giọng đọc.
format: decision-tree
opening: question
date: 2027-03-05
publish_at: 2027-03-05T01:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Muốn **chuyển văn bản thành giọng nói** miễn phí thì nên dùng gì? Câu trả lời phụ thuộc vào một câu hỏi: ngoài bạn ra, có ai khác nghe tệp đó không? Nếu bạn chỉ cần máy đọc cho mình nghe, giọng có sẵn trên điện thoại hay máy tính thường là đủ. Nếu cần tệp âm thanh cho video, khóa học, gian hàng hay podcast, hãy chọn công cụ theo giấy phép trước, rồi mới xét đến giọng hay hay dở.

"Dùng miễn phí" và "được đăng miễn phí" là hai lời hứa khác nhau. Một nút đọc không mất tiền vẫn có thể giới hạn việc bạn làm với bản thu từ nó. Bài này giúp bạn chọn cách làm, rồi chỉ ra những gì cần kiểm tra. Nội dung dựa trên các trang chính thức vào ngày kiểm tra ghi ở trên. Đây không phải tư vấn pháp lý.

## Bắt đầu từ mục đích: bạn cần âm thanh để làm gì?

Đọc lần lượt từng dòng và dừng ở dòng đầu tiên đúng với bạn.

1. **Chỉ nghe lại chữ của mình** để soát lỗi, học hay hỗ trợ đọc: dùng tính năng đọc to có sẵn trên máy hoặc giọng của trình duyệt. Bạn không cần tệp.
2. **Cần tệp cho dự án riêng, không đăng:** phần mềm chạy trên máy hoặc gói miễn phí của dịch vụ đám mây đều có thể dùng được. Vẫn nên xem điều khoản, vì các gói có thể thay đổi.
3. **Đăng công khai, không kiếm tiền:** kiểm tra xem có được chia sẻ không và có phải ghi tên nhà cung cấp không.
4. **Đăng để kinh doanh hoặc bật kiếm tiền:** bạn cần điều khoản ghi rõ là được dùng thương mại. Không tìm thấy câu đó thì đừng tự cho là được.
5. **Muốn giọng giống một người thật cụ thể:** dừng lại. Việc này cần người đó đồng ý, và giọng giả còn bị dùng để lừa đảo. Xem [lừa đảo giả giọng bằng AI](@guide:voice-clone-scams).

## So sánh bốn cách miễn phí

| Cách | Có xuất ra tệp không? | Chữ có bị gửi ra khỏi máy không? | Giấy phép cần đọc |
| --- | --- | --- | --- |
| Giọng của hệ điều hành | Tùy hệ điều hành | Tùy hệ điều hành và giọng | Thỏa thuận cấp phép của hệ điều hành |
| Tính năng đọc của trình duyệt | Không qua API web | Tùy giọng | Điều khoản trình duyệt và hệ điều hành |
| Piper trên máy bạn | Có, tệp WAV | Không, sau khi đã cài và tải giọng về | Giấy phép phần mềm và model card của từng giọng |
| Gói miễn phí đám mây | Thường có | Có | Điều khoản dịch vụ và quy định của gói |

### Giọng của hệ điều hành

Đây là cách nhanh nhất để nghe, nhưng việc dùng lại bản thu lại là chỗ nhiều người vướng. Giấy phép macOS Tahoe của Apple là một ví dụ rõ ràng. Mục về giọng đọc cho phép dùng giọng hệ thống để làm nội dung của riêng bạn cho mục đích "personal, non-commercial use", tức cá nhân và phi thương mại. Mục đó cũng nói rõ không cho phép cách dùng nào khác, và nêu đích danh việc thu, đăng, phân phối lại trong bối cảnh có lợi nhuận, phi lợi nhuận, chia sẻ công khai hay thương mại.

Vì vậy, đừng dựa vào giấy phép này để đăng một đoạn quay màn hình có giọng máy Mac đọc mô tả sản phẩm. Hệ điều hành khác có thỏa thuận riêng. Hãy đọc đúng bản của máy bạn thay vì áp quy định của Apple sang.

### Giọng của trình duyệt

Trang web có thể nhờ trình duyệt đọc qua giao diện SpeechSynthesis. [Tài liệu MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) mô tả các thao tác đọc, tạm dừng, đọc tiếp, hủy và liệt kê giọng. Tài liệu không có phương thức nào trả về tệp âm thanh. Danh sách giọng cũng khác nhau giữa các máy, nên cùng một trang có thể đọc bằng giọng khác nhau với hai người truy cập.

### Piper chạy trên máy

[Piper](https://github.com/OHF-Voice/piper1-gpl) tự giới thiệu là phần mềm chuyển văn bản thành giọng nói dùng mạng nơ-ron, chạy nhanh và chạy cục bộ; kho mã ghi giấy phép GPL-3.0. Danh sách giọng có nhiều ngôn ngữ, trong đó có tiếng Việt. Điểm quan trọng nằm ở [trang giọng đọc](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): mỗi giọng có tệp MODEL_CARD chứa thông tin giấy phép, và một số giọng có thể có giấy phép hạn chế. Phần mềm là mã nguồn mở không có nghĩa là giọng nào cũng được dùng tự do.

Nếu bạn quen dùng terminal, lệnh cài là `pip install piper-tts`. [Hướng dẫn dòng lệnh](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) đưa ra hai bước sau, cú pháp có thể thay đổi theo thời gian:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

Giọng tiếng Anh ở đây chỉ là ví dụ trong tài liệu. Muốn đọc tiếng Việt, hãy chọn một giọng vi_VN trong danh sách và đọc model card của nó trước khi dùng kết quả ở nơi công khai. Nên cài trong [môi trường ảo Python](@guide:python-venv) để tách riêng khỏi các dự án khác.

### Dịch vụ đám mây

Giọng đọc thường tự nhiên hơn, và điều khoản cũng cần đọc kỹ nhất. Hai ví dụ dưới đây cho thấy câu trả lời có thể khác nhau đến mức nào.

[Bài trợ giúp của ElevenLabs](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) ghi rằng gói miễn phí không được dùng thương mại. Nếu đăng nội dung tạo bằng gói này, bạn phải ghi nguồn bằng cách đưa "elevenlabs.io" hoặc "11.ai" vào tiêu đề. Bài viết cũng nói nội dung tạo ra khi bạn chưa trả phí thì không được dùng thương mại, kể cả khi sau đó bạn mua gói. Gói trả phí có kèm giấy phép thương mại, nhưng không áp dụng cho nội dung tạo bằng tính năng beta, và vẫn còn các điều khoản khác.

[Điều khoản Gemini API](https://aistudio.google.com/docs/terms) ghi rằng Google không nhận quyền sở hữu nội dung được tạo ra. Với dịch vụ không trả phí, điều khoản cũng nói Google dùng nội dung bạn gửi và câu trả lời để cung cấp và cải thiện sản phẩm, đồng thời yêu cầu bạn không gửi thông tin nhạy cảm, bí mật hay cá nhân. Không nhận quyền sở hữu không có nghĩa là Google bảo đảm cách bạn dùng là hợp pháp.

## Công cụ của chúng tôi làm được gì và không làm được gì

Chúng tôi chưa có công cụ riêng chỉ để chuyển văn bản thành giọng nói. Thứ gần nhất là [Xưởng video từ kịch bản](/vi/apps/script-to-video-studio/), một công cụ làm video có phần giọng đọc:

- Nghe thử kịch bản bằng giọng có sẵn của trình duyệt. Giọng nghe thử này **không** được ghi vào video hay lưu thành tệp.
- Nếu dùng API key Gemini hoặc ElevenLabs của chính bạn, công cụ có thể tạo giọng AI, ghi vào video và cho bạn tải về tệp WAV.
- Khi đó, chữ trong kịch bản được gửi từ trình duyệt tới nhà cung cấp, theo điều khoản của họ và gói của bạn.
- Bạn cũng có thể tải lên bản ghi giọng của chính mình thay thế.

Công cụ không cho bạn thêm quyền nào đối với giọng đọc. Điều khoản của nhà cung cấp vẫn là thứ quyết định. Hãy giữ API key như mật khẩu, theo hướng dẫn trong bài [cách cất API key an toàn](@guide:api-key-safety).

## Năm câu hỏi kiểm tra giấy phép

Trước khi đăng, hãy tìm câu trả lời được viết rõ trên trang của chính nhà cung cấp cho từng câu hỏi.

- **Dùng thương mại:** gói bạn đang thực sự dùng có cho phép không?
- **Ghi nguồn:** có bắt buộc không, và ghi chính xác ở đâu?
- **Thời điểm:** nâng cấp gói sau này có áp dụng cho tệp đã làm trước đó không?
- **Nguồn giọng:** đó là giọng mặc định, giọng cộng đồng hay giọng nhân bản, và giọng đó có điều khoản riêng không?
- **Phần chữ:** bạn có quyền đọc thành tiếng văn bản đó không? Giấy phép giọng không cho bạn quyền với bài viết hay sách của người khác.

Sau đó, hãy ghi lại một phiếu ngắn. Chép khối dưới đây vào một tệp văn bản đặt cạnh tệp âm thanh:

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

Nếu sau này điều khoản thay đổi, ít nhất bạn biết mình đã dựa vào điều gì và vào lúc nào. Nếu có điểm chưa rõ mà liên quan tới tiền, hãy hỏi nhà cung cấp bằng văn bản hoặc hỏi người có chuyên môn. Cách trang này xử lý báo cáo bản quyền nằm ở [bản quyền và gỡ bỏ](@page:dmca).

## Làm giọng đọc đúng hơn

Hãy thử một đoạn khó trước khi chuyển cả bài. Cho vào đó tên riêng, con số, ngày tháng, chữ viết tắt và từ tiếng Anh. Đó là những chỗ cần nghe kỹ.

Khi máy đọc sai, hãy sửa phần chữ đưa vào thay vì loay hoay với phần cài đặt. Viết đầy đủ chữ viết tắt. Viết ký hiệu thành chữ. Tách câu dài làm hai. Thêm dấu chấm ở chỗ muốn ngắt. Giữ riêng bản gốc để những chỗ bạn viết lại cho dễ đọc không lọt vào phụ đề hay trang đăng.

Nghe trọn tệp một lần từ đầu đến cuối. Một dòng bị bỏ sót hoặc một tên thương hiệu bị đọc sai rất dễ lọt qua nếu bạn chỉ nghe đoạn đầu. Nếu âm lượng nhỏ hơn hoặc to hơn hẳn các đoạn khác, xem [chuẩn hóa âm lượng](@guide:audio-loudness).

## Báo cho người nghe khi cần

Giọng tổng hợp có thể bị nhầm là người thật. Nếu người nghe có thể hiểu lầm, hãy nói rõ đây là giọng do máy tạo. Nền tảng đăng tải có thể có quy định công khai riêng, nên hãy đọc bản hiện hành ở nơi bạn đăng. Người làm kênh có thể xem thêm [AI cho người làm YouTube](@guide:ai-for-youtube-creators). Chiều ngược lại, từ âm thanh ra chữ, được hướng dẫn trong bài [chuyển ghi âm thành văn bản](@guide:transcribe-audio).

## Đi sâu hơn

**Ba lớp, mỗi lớp có thể có điều khoản riêng.** Phần mềm chạy mô hình, bản thân mô hình giọng và dịch vụ lưu trữ nó là ba thứ khác nhau. Piper cho thấy rõ điều này: kho mã có một giấy phép, còn mỗi giọng có thông tin giấy phép riêng.

**Chạy trên máy không có nghĩa là không bị giới hạn.** Cách này giữ phần chữ ở lại máy, có ích với hợp đồng hay thư riêng, nhưng không thay đổi giấy phép của giọng. Xem thêm [checklist quyền riêng tư](@guide:ai-privacy-checklist).

**Thu lại tiếng từ loa không xóa được giới hạn.** Nếu điều khoản hạn chế cách dùng một giọng, quay màn hình để lấy tiếng cũng không thoát được hạn chế đó.

**Lưu bằng chứng.** Lưu một bản sao trang điều khoản ở thời điểm bạn đọc. Nếu chỉ giữ liên kết, sau này bạn chỉ thấy được bản mới nhất.

## Câu hỏi thường gặp

### Giọng đọc miễn phí có dùng cho video kiếm tiền được không?

Chỉ khi điều khoản của đúng giọng và gói đó cho phép dùng thương mại. ElevenLabs ghi rằng gói miễn phí không được. Giấy phép macOS của Apple giới hạn giọng hệ thống ở mục đích cá nhân, phi thương mại. Hãy kiểm tra đúng công cụ bạn dùng.

### Làm sao tạo tệp âm thanh từ chữ mà không mất tiền?

Piper tạo tệp WAV ngay trên máy bạn. Một số dịch vụ đám mây cho tải tệp ở gói miễn phí. Còn giao diện đọc của trình duyệt, theo tài liệu MDN, chỉ phát tiếng chứ không trả về tệp.

### Ghi nguồn thì có được dùng thương mại không?

Không tự động được. Ghi nguồn và quyền dùng thương mại là hai điều kiện riêng. Theo bài của ElevenLabs, nội dung gói miễn phí phải ghi nguồn và vẫn không được dùng thương mại.

### Văn bản của tôi có được giữ kín không?

Còn tùy cách làm. Phần mềm chạy trên máy có thể hoạt động mà không gửi chữ đi đâu. Dịch vụ đám mây nhận mọi thứ bạn dán vào, nên hãy bỏ thông tin nhạy cảm ra.
