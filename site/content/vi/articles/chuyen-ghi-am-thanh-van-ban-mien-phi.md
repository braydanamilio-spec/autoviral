---
id: transcribe-audio
title: Chuyển file ghi âm thành văn bản miễn phí
seo_title: Chuyển file ghi âm thành văn bản miễn phí
description: Chuyển file ghi âm thành văn bản miễn phí bằng Whisper trong trình duyệt, rồi mổ xẻ bản nháp: chữ sai, tên riêng, con số, câu lặp và chia đoạn.
order: 226
category: workflows
tags: giọng nói thành chữ|gỡ băng|âm thanh
tagkeys: speech-to-text|audio
flow: Ghi âm>Chép lời>Nghe đối chiếu>Sửa số và tên>Chia đoạn>Lưu
glance: Chi phí=công cụ miễn phí trong trình duyệt|Tải lên=bản ghi ở lại trên máy|Bắt buộc=đối chiếu bản nháp với âm thanh
anchors: chuyển ghi âm thành văn bản|gỡ băng miễn phí|chuyển file mp3 thành chữ|ghi âm thành chữ
sources: OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;OpenAI Whisper repository|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Google Docs Help: type with your voice|https://support.google.com/docs/answer/4492226;;Microsoft Support: transcribe your recordings|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Cơ bản
value: Mổ xẻ từng phần của một bản chép thô, kèm đoạn mã thư viện chuẩn đã chạy thử để liệt kê con số và câu lặp cần soát.
format: teardown
opening: direct-answer
date: 2027-02-17
publish_at: 2027-02-17T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Để chuyển file ghi âm thành văn bản miễn phí, mở [Chuyển giọng nói thành chữ](/vi/apps/speech-to-text/), thêm file âm thanh hoặc video và chọn ngôn ngữ nói. Bấm **Chuyển thành chữ**, rồi chép văn bản hoặc tải file `.txt`. Công cụ chạy mô hình Whisper của OpenAI ngay trong trình duyệt. Máy tải mô hình về, còn âm thanh của bạn không bị tải lên. Kết quả là bản nháp, và phần việc đáng làm là soát lại nó.

Nếu bạn cần file phụ đề, hãy đọc bài [tạo phụ đề SRT](@guide:srt-subtitles). Nếu cần quyết định và việc phải làm sau cuộc họp, xem [AI ghi chép cuộc họp](@guide:ai-meeting-notes). Bài này chỉ lo một việc: có được văn bản dễ đọc và đáng tin.

## Chạy lượt đầu tiên

1. Mở [công cụ chuyển giọng nói thành chữ](/vi/apps/speech-to-text/).
2. Chọn mô hình. Tiny ghi khoảng 44 MB, base khoảng 80 MB. Base chính xác hơn, tiny nhanh hơn.
3. Xem lại ô **Ngôn ngữ nói**. Ô này có thể đã đặt theo ngôn ngữ của trang hoặc theo lần chọn trước. Hãy chọn đúng tiếng đang nói, hoặc để tự nhận diện.
4. Thêm file âm thanh hoặc video. Nếu không đọc được, trang gợi ý thử MP3, WAV, M4A hoặc MP4. Bạn cũng có thể bấm **Ghi âm bằng micro**.
5. Bấm **Chuyển thành chữ**. Lần đầu máy phải tải mô hình và một file chạy, nên chú ý dung lượng mạng.
6. Có chữ rồi thì chép hoặc tải về trước khi rời trang. Chạy lượt mới sẽ xóa ô văn bản.

Nút micro chỉ ghi để công cụ chép lời. Trang không có nút lưu đoạn âm thanh đó. Muốn giữ bản ghi, hãy ghi bằng công cụ khác trước. [Công cụ quay màn hình](/vi/apps/screen-recorder/) của chúng tôi có chế độ chỉ micro và nút tải về.

Trình duyệt phải đọc và giải mã [trọn vẹn cả file](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) rồi mới chép lời. Vì vậy bản ghi rất dài sẽ tốn nhiều bộ nhớ. Nếu trang đuối, hãy cắt thành từng phần. Nên thử một phút trước khi chạy cả giờ.

## Mổ xẻ một bản chép thô

Dưới đây là ví dụ tự đặt về loại bản nháp bạn có thể nhận. Nó được viết cho bài này, không phải kết quả đo thử:

```text
vậy cuộc họp dời sang 14:30 thứ sáu mình cần 25 cái ghế cảm ơn các bạn đã xem
cảm ơn các bạn đã xem ngân sách đã được duyệt nhé hỏi chị lan trước ngày 12
```

Ta tách từng lớp một.

**Hình dạng cả khối.** Công cụ trả về một khối văn bản. Không có tiêu đề, không có tên người nói. Dấu câu và chữ hoa do mô hình đoán nên có thể không đều. Chia đoạn là việc của bạn.

**Giờ và số lượng.** "14:30" và "25" trông rất chắc chắn nên dễ được tin. Hãy nghe lại đúng chỗ đó. Một chữ số sai vẫn đọc trơn như chữ số đúng.

**Câu thừa.** "Cảm ơn các bạn đã xem" không hợp với một cuộc họp. [Thẻ mô hình Whisper](https://github.com/openai/whisper/blob/main/model-card.md) cho biết kết quả có thể chứa chữ không ai nói, và có thể lặp lại. Nghe lại đoạn ấy. Nếu không ai nói, xóa cả hai câu.

**Nghĩa bị lật.** Giả sử người nói thực ra bảo "ngân sách chưa được duyệt". Nghe nhầm một chữ là quyết định đảo ngược. Mọi chữ "không", "chưa", "đừng" đều phải soát bằng tai.

**Tên riêng và dấu thanh.** Mô hình chỉ đoán được cách viết tên người, tên sản phẩm. Hãy để sẵn danh sách tên đúng bên cạnh và tìm từng cái. Với tiếng Việt, soát thêm dấu thanh và địa danh.

**Người nói.** Không có gì cho biết ai bảo "hỏi chị Lan". Cũng theo thẻ mô hình, khả năng phân loại và tách người nói (diarization) chưa được đánh giá một cách vững chắc. Bạn tự thêm tên, và chỉ thêm khi chắc chắn.

## So các cách miễn phí

| Cách | Nhận file? | Âm thanh đi đâu | Cần biết |
| --- | --- | --- | --- |
| [Chuyển giọng nói thành chữ](/vi/apps/speech-to-text/) | Có, âm thanh hoặc video | Xử lý trên máy bạn | Hai mô hình nhỏ; không gắn người nói |
| [Nhập bằng giọng nói trong Google Tài liệu](https://support.google.com/docs/answer/4492226) | Trang trợ giúp chỉ mô tả nói trực tiếp vào micro | Xem điều khoản của Google | Cần Chrome, Edge hoặc Safari |
| [Chép lời trong Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Có: WAV, MP4, M4A, MP3 | Lưu vào OneDrive của bạn | Cần gói Microsoft 365, nên chỉ coi là miễn phí nếu bạn đã có |

Word tách người nói thành "Speaker 1", "Speaker 2" và tiếp theo. Trang của họ cũng ghi giới hạn số phút tải lên mỗi tháng. Ngôn ngữ hỗ trợ và gói dịch vụ có thể thay đổi, nên đọc trang liên kết trước khi dựa vào. Mở file cho loa phát vào micro cũng là một cách thử, nhưng thêm tiếng phòng nên chúng tôi không khuyên.

## Làm sạch âm thanh rồi chạy lại

Khi bản nháp quá tệ, sửa từng chữ có thể lâu hơn là sửa đầu vào.

- Bớt tiếng rè, tiếng ù đều bằng cách [lọc tiếng ồn nền](@guide:denoise-audio), rồi nghe so sánh.
- Nâng bản ghi quá nhỏ theo bài [chuẩn hóa độ lớn âm thanh](@guide:audio-loudness).
- Đổi sang mô hình base nếu bạn đang dùng tiny.
- Chọn hẳn ngôn ngữ nói nếu tự nhận diện đoán sai.
- Người ngồi xa micro thường dễ bị sai hơn, hãy soát lời của họ trước.

[Kho mã Whisper](https://github.com/openai/whisper) ghi rằng chất lượng khác nhau nhiều giữa các ngôn ngữ. Một bản ghi cho kết quả tốt chưa nói được gì về bản ghi khác.

## Liệt kê chỗ cần soát bằng Python

Đoạn mã chỉ dùng thư viện chuẩn và không cần mạng. Nó gom câu thành đoạn, liệt kê con số cần kiểm và báo câu xuất hiện hơn một lần. Mã dựa vào dấu kết câu, nên nếu bản nháp chưa có dấu chấm thì thêm trước. Dữ liệu mẫu bằng tiếng Anh, nhưng cách tách câu dùng được cho tiếng Việt có dấu chấm.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

Lưu thành `review.py` rồi chạy `python3 review.py`. Khi chúng tôi chạy khối mã này, kết quả in ra là:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Với bản chép của bạn, thay `SAMPLE` bằng `open("transcript.txt", encoding="utf-8").read()` và xóa các dòng `assert`. Mã chỉ chỉ ra chỗ nên nghe lại. Nó không biết người ta đã nói gì, và không liệt kê số viết bằng chữ.

## Hoàn thiện và lưu giữ

Đọc cả bài một lượt trong khi phát âm thanh. Chỗ nghe không ra thì ghi "[không rõ 12:40]", đừng đoán. Giữ bản ghi gốc cho tới khi văn bản được chấp nhận.

Nếu dùng máy chung, lưu ý trang này còn lưu 80 ký tự đầu của kết quả vào bộ nhớ cục bộ của trình duyệt để hiện việc bạn làm gần nhất. Hãy xóa dữ liệu của trang nếu điều đó quan trọng.

Hãy nghĩ đến người có giọng trong bản ghi. Xin phép trước khi ghi và chép lời họ. Nếu định dán văn bản vào chatbot để chỉnh, xem [checklist dùng AI an toàn](@res:safety) và bài [bảo mật dữ liệu khi dùng AI](@guide:ai-privacy-checklist). Dặn chatbot giữ nguyên tên và số, rồi đối chiếu bằng [checklist kiểm tra thông tin AI](@res:hallucination). [Chính sách riêng tư](@page:privacy) nói rõ trang này xử lý dữ liệu ra sao.

## Đi sâu hơn

**Âm thanh được xử lý thế nào.** Công cụ giải mã về 16 kHz ngay trong trình duyệt. File có từ hai kênh trở lên thì lấy trung bình hai kênh đầu. Sau đó nó chép theo cửa sổ 30 giây, bước chồng 5 giây, trong một tiến trình nền. Người nói chỉ nằm ở kênh thứ ba sẽ bị bỏ sót.

**Mỗi file tải về chứa gì.** File `.txt` lấy đúng nội dung ô văn bản, kể cả chỗ bạn đã sửa. Nút `.srt` và `.vtt` dựng từ các đoạn đã nhận dạng, nên chỗ sửa trong ô không đi theo.

**Chép lời, không dịch.** Công cụ đặt ở chế độ chép lời. Chọn một ngôn ngữ khác tiếng đang nói không phải cách dịch đáng tin.

## Câu hỏi thường gặp

### Bản ghi của tôi có bị tải lên không?

Không. Máy tải mô hình và file chạy về, còn âm thanh được xử lý trên máy bạn.

### Công cụ có phân biệt người nói không?

Không. Văn bản trả về không có nhãn người nói. Bạn thêm vào trong lúc nghe lại.

### Dùng file video được không?

Được. Ô chọn file nhận cả âm thanh và video. Một file cụ thể có giải mã được hay không còn tùy trình duyệt.

### Độ chính xác khoảng bao nhiêu?

Chúng tôi không đưa con số. Nó tùy bản ghi, ngôn ngữ, giọng nói và mô hình. Hãy thử một đoạn ngắn rồi tự đếm lỗi.
