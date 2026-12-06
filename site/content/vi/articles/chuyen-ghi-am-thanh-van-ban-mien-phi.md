---
id: transcribe-audio
title: Chuyển tệp ghi âm thành văn bản miễn phí
seo_title: Chuyển tệp ghi âm thành văn bản miễn phí
description: Chuyển tệp ghi âm thành văn bản miễn phí bằng Whisper trong trình duyệt, rồi soát kỹ bản nháp: chữ sai, tên riêng, con số, câu lặp và chia đoạn.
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
value: Phân tích từng phần của một bản chép lời thô, kèm đoạn mã chỉ dùng thư viện chuẩn, đã chạy thử, để liệt kê con số và câu lặp cần soát.
format: teardown
opening: direct-answer
date: 2027-02-17
publish_at: 2027-02-17T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Để chuyển tệp ghi âm thành văn bản miễn phí, mở [Chuyển giọng nói thành chữ](/vi/apps/speech-to-text/), thêm tệp âm thanh hoặc video rồi chọn ngôn ngữ nói. Bấm **Chuyển thành chữ**, sau đó chép văn bản hoặc tải về tệp `.txt`. Công cụ chạy mô hình Whisper của OpenAI ngay trong trình duyệt. Máy chỉ tải mô hình về, còn âm thanh của bạn không bị tải lên. Kết quả chỉ là bản nháp; phần việc thật sự đáng làm là soát lại nó.

Nếu bạn cần tệp phụ đề, hãy đọc bài [tạo phụ đề SRT](@guide:srt-subtitles). Nếu bạn cần tóm tắt các quyết định và việc phải làm sau cuộc họp, xem [AI ghi chép cuộc họp](@guide:ai-meeting-notes). Bài này chỉ tập trung vào một việc: có được văn bản dễ đọc và đáng tin.

## Chạy lượt đầu tiên

1. Mở [công cụ chuyển giọng nói thành chữ](/vi/apps/speech-to-text/).
2. Chọn mô hình. Trang ghi tiny khoảng 44 MB, base khoảng 80 MB. Base chính xác hơn, tiny chạy nhanh hơn.
3. Xem lại ô **Ngôn ngữ nói**. Ô này có thể đã được đặt sẵn theo ngôn ngữ của trang hoặc theo lần chọn trước. Hãy chọn đúng ngôn ngữ đang nói trong bản ghi, hoặc chọn tự nhận diện.
4. Thêm tệp âm thanh hoặc video. Nếu tệp không đọc được, trang sẽ gợi ý dùng MP3, WAV, M4A hoặc MP4. Bạn cũng có thể bấm **Ghi âm bằng micro**.
5. Bấm **Chuyển thành chữ**. Lần đầu, máy phải tải mô hình và một tệp chạy, nên hãy dùng mạng mà bạn không ngại tốn dung lượng.
6. Khi chữ hiện ra, hãy chép hoặc tải về trước khi rời trang. Chạy lượt mới sẽ xóa ô văn bản.

Nút micro chỉ ghi âm để công cụ chép lời. Trang không có nút lưu lại đoạn âm thanh đó, nên nếu muốn giữ bản ghi, hãy ghi bằng công cụ khác trước. [Công cụ quay màn hình](/vi/apps/screen-recorder/) của chúng tôi có chế độ chỉ micro và nút tải về.

Trình duyệt phải đọc và giải mã [trọn vẹn cả tệp](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) rồi mới bắt đầu chép lời. Vì vậy bản ghi rất dài sẽ tốn nhiều bộ nhớ. Nếu trang chạy ì ạch, hãy cắt bản ghi thành nhiều phần. Nên thử một phút trước khi chạy cả tiếng đồng hồ.

## Phân tích một bản chép lời thô

Dưới đây là một ví dụ tự đặt ra về kiểu bản nháp bạn có thể nhận được. Chúng tôi viết nó cho bài này, không phải kết quả chạy thử:

```text
vậy cuộc họp dời sang 14:30 thứ sáu mình cần 25 cái ghế cảm ơn các bạn đã xem
cảm ơn các bạn đã xem ngân sách đã được duyệt nhé hỏi chị lan trước ngày 12
```

Hãy xem từng phần một.

**Cả bản là một khối chữ.** Công cụ trả về văn bản thành một khối liền, không có tiêu đề, không có tên người nói. Dấu câu và chữ hoa do mô hình tự đoán nên có thể chỗ có chỗ không. Việc chia đoạn là của bạn.

**Giờ giấc và số lượng.** "14:30" và "25" trông rất chính xác nên dễ khiến bạn tin. Hãy nghe lại đúng những chỗ đó. Một chữ số sai đọc lên vẫn trơn tru như chữ số đúng.

**Câu thừa.** "Cảm ơn các bạn đã xem" không hợp với một cuộc họp. [Thẻ mô hình Whisper](https://github.com/openai/whisper/blob/main/model-card.md) cho biết kết quả có thể chứa những câu không ai nói, và có thể bị lặp lại. Hãy nghe lại đoạn ấy. Nếu không ai nói câu đó, xóa cả hai lần xuất hiện.

**Nghĩa bị lật.** Giả sử người nói thực ra bảo "ngân sách chưa được duyệt". Chỉ nghe nhầm một chữ là quyết định bị đảo ngược. Vì thế mọi chữ "không", "chưa", "đừng" đều phải nghe lại để soát.

**Tên riêng và dấu thanh.** Mô hình chỉ có thể đoán cách viết tên người, tên sản phẩm. Hãy để sẵn danh sách tên viết đúng bên cạnh và tìm từng tên trong văn bản. Với tiếng Việt, hãy soát thêm dấu thanh và địa danh.

**Người nói.** Không có gì cho biết ai đã nói "hỏi chị Lan". Cũng theo thẻ mô hình, khả năng phân loại và tách người nói (diarization) chưa được đánh giá kỹ lưỡng. Bạn phải tự thêm tên, và chỉ thêm khi chắc chắn.

## So các cách miễn phí

| Cách | Nhận tệp? | Âm thanh đi đâu | Cần biết |
| --- | --- | --- | --- |
| [Chuyển giọng nói thành chữ](/vi/apps/speech-to-text/) | Có, âm thanh hoặc video | Xử lý trên máy bạn | Hai mô hình nhỏ; không gắn người nói |
| [Nhập bằng giọng nói trong Google Tài liệu](https://support.google.com/docs/answer/4492226) | Trang trợ giúp chỉ mô tả nói trực tiếp vào micro | Xem điều khoản của Google | Cần Chrome, Edge hoặc Safari |
| [Chép lời trong Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Có: WAV, MP4, M4A, MP3 | Lưu vào OneDrive của bạn | Cần gói Microsoft 365, nên chỉ coi là miễn phí nếu bạn đã có |

Word tách người nói thành "Speaker 1", "Speaker 2", v.v., và trang của Microsoft có ghi giới hạn lượng âm thanh tải lên mỗi tháng. Gói dịch vụ có thể thay đổi, nên hãy đọc trang liên kết trước khi dựa vào. Bạn cũng có thể thử phát tệp qua loa để ô nhập bằng giọng nói thu lại, nhưng cách này thêm tiếng ồn trong phòng nên chúng tôi không khuyên dùng.

## Làm sạch âm thanh rồi chạy lại

Khi bản nháp quá tệ, ngồi sửa từng chữ có thể còn lâu hơn là cải thiện đầu vào.

- Giảm tiếng rè, tiếng ù đều bằng cách [lọc tiếng ồn nền](@guide:denoise-audio), rồi nghe so sánh.
- Tăng âm lượng bản ghi quá nhỏ theo các bước trong bài [chuẩn hóa độ lớn âm thanh](@guide:audio-loudness).
- Đổi sang mô hình base nếu bạn đang dùng tiny.
- Tự chọn ngôn ngữ nói nếu chế độ tự nhận diện đoán sai.
- Lời của người ngồi xa micro thường sai nhiều hơn, hãy soát phần của họ trước.

[Kho mã Whisper](https://github.com/openai/whisper) ghi rằng chất lượng chênh lệch nhiều giữa các ngôn ngữ. Một bản ghi cho kết quả tốt chưa nói lên được gì về bản ghi khác.

## Liệt kê chỗ cần soát bằng Python

Đoạn mã chỉ dùng thư viện chuẩn và không cần mạng. Nó gom câu thành đoạn, liệt kê các con số cần kiểm tra và báo những câu xuất hiện hơn một lần. Mã dựa vào dấu kết câu, nên nếu bản nháp chưa có dấu chấm thì hãy thêm vào trước. Dữ liệu mẫu bằng tiếng Anh, nhưng cách tách câu vẫn dùng được cho văn bản tiếng Việt có dấu chấm.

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

Với bản chép của bạn, thay `SAMPLE` bằng `open("transcript.txt", encoding="utf-8").read()` và xóa các dòng `assert`. Đoạn mã chỉ chỉ ra những chỗ nên nghe lại. Nó không biết người ta thực sự đã nói gì, và không liệt kê được số viết bằng chữ.

## Hoàn thiện và lưu giữ

Đọc toàn bộ văn bản một lượt trong khi phát âm thanh. Chỗ nào nghe không ra thì ghi "[không rõ 12:40]", đừng đoán. Giữ bản ghi gốc cho tới khi văn bản được duyệt.

Nếu dùng máy tính chung, lưu ý rằng trang web còn lưu 80 ký tự đầu của kết quả vào bộ nhớ cục bộ của trình duyệt để hiện việc bạn làm gần nhất. Hãy xóa dữ liệu trang nếu điều đó quan trọng với bạn.

Hãy nghĩ đến những người có giọng nói trong bản ghi. Xin phép họ trước khi ghi âm và chép lời. Nếu định dán văn bản vào chatbot để chỉnh, xem [checklist dùng AI an toàn](@res:safety) và bài [bảo mật dữ liệu khi dùng AI](@guide:ai-privacy-checklist). Dặn chatbot giữ nguyên tên và số, rồi đối chiếu với bản nháp bằng [checklist kiểm tra thông tin AI](@res:hallucination). [Chính sách riêng tư](@page:privacy) nói rõ trang này xử lý dữ liệu ra sao.

## Đi sâu hơn

**Âm thanh được xử lý thế nào.** Công cụ giải mã âm thanh về 16 kHz ngay trong trình duyệt. Với tệp có từ hai kênh trở lên, nó lấy trung bình của hai kênh đầu. Sau đó nó chép lời theo từng cửa sổ 30 giây, bước trượt 5 giây, trong một tiến trình chạy nền. Người nói chỉ có ở kênh thứ ba sẽ bị bỏ sót.

**Mỗi tệp tải về chứa gì.** Tệp `.txt` lấy đúng nội dung trong ô văn bản, kể cả những chỗ bạn đã sửa. Còn nút `.srt` và `.vtt` tạo tệp từ các đoạn đã nhận dạng, nên chỗ bạn sửa trong ô không có trong đó.

**Chép lời, không dịch.** Công cụ được đặt ở chế độ chép lời. Chọn một ngôn ngữ khác với ngôn ngữ đang nói không phải là cách dịch đáng tin cậy.

## Câu hỏi thường gặp

### Bản ghi của tôi có bị tải lên không?

Không. Máy tải mô hình và tệp chạy về, còn âm thanh được xử lý trên máy bạn.

### Công cụ có phân biệt người nói không?

Không. Văn bản trả về không có nhãn người nói. Bạn tự thêm vào trong lúc nghe lại.

### Dùng tệp video được không?

Được. Ô chọn tệp nhận cả âm thanh và video. Một tệp cụ thể có giải mã được hay không còn tùy trình duyệt.

### Độ chính xác khoảng bao nhiêu?

Chúng tôi không đưa ra con số nào. Độ chính xác tùy vào bản ghi, ngôn ngữ, giọng nói và mô hình. Hãy thử một đoạn ngắn rồi tự đếm lỗi.
