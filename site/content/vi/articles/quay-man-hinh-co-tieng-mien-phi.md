---
id: screen-recording
title: Quay màn hình có tiếng miễn phí và sửa lỗi
seo_title: Quay màn hình có tiếng miễn phí và sửa lỗi
description: Quay màn hình kèm giọng nói miễn phí, rồi sửa lỗi hay gặp: mất tiếng, không có âm thanh máy, bị chặn quyền, giật hình, định dạng khó mở.
order: 227
category: workflows
tags: quay màn hình|video|âm thanh
tagkeys: video|audio
flow: Chọn nguồn>Cấp quyền micro>Quay thử>Quay thật>Kiểm tra tiếng>Tải về
glance: Chi phí=miễn phí, có sẵn trong máy hoặc trình duyệt|Cần=trình duyệt chụp được màn hình|Bắt buộc=quay thử ngắn trước
anchors: quay màn hình có tiếng|quay màn hình bị mất tiếng|quay màn hình máy tính miễn phí|quay màn hình kèm giọng nói
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: record the screen on Mac|https://support.apple.com/en-us/102618;;Apple Support: screen and system audio permission|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: record the screen on iPhone|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Chrome Help: camera and microphone permissions|https://support.google.com/chrome/answer/2693767;;Matroska: codec IDs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: ffprobe documentation|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Cơ bản
value: Danh sách sửa lỗi theo triệu chứng cho bản quay câm hoặc không chạy, kèm đoạn mã thư viện chuẩn đã chạy thử để tìm rãnh tiếng trong tệp.
format: troubleshooting
opening: situation
date: 2027-02-18
publish_at: 2027-02-18T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Bạn cần giảng một bài hay chỉ cho đồng nghiệp một lỗi, bấm quay, rồi mở lại thì video câm tịt. Để quay màn hình có tiếng miễn phí trong trình duyệt, mở [Quay màn hình](/vi/apps/screen-recorder/), giữ ô **Ghi micro**, bấm **Bắt đầu ghi**, chọn màn hình, cửa sổ hoặc thẻ và cho phép micro. Quay thử mười giây, bấm **Dừng** rồi nghe lại trước khi quay thật.

## Chọn công cụ quay

| Bạn đang dùng | Cách miễn phí | Giọng nói |
| --- | --- | --- |
| Trình duyệt máy tính | [Quay màn hình](/vi/apps/screen-recorder/) | Ô micro được tích sẵn |
| Mac | [Thanh công cụ Screenshot](https://support.apple.com/en-us/102618), Shift-Command-5 | Chọn micro trong Options |
| Windows | [Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), phím Windows + Shift + R | Trang trợ giúp chúng tôi đọc không tả phần âm thanh, hãy quay thử |
| iPhone | [Ghi màn hình trong Trung tâm điều khiển](https://support.apple.com/en-us/102653) | Nhấn giữ nút ghi, bật Micro |

Tên menu có thể khác theo phiên bản hệ điều hành và ngôn ngữ máy. Nếu thấy khác, hãy làm theo trang liên kết. Công cụ trên web không quay được màn hình iPhone, iPad, vì trình duyệt ở đó không cho trang web chụp màn hình.

## Quay bằng công cụ trong trình duyệt

1. Ở mục **Ghi gì**, chọn màn hình, cửa sổ hoặc thẻ.
2. Giữ ô **Ghi micro** để thu giọng của bạn.
3. Ô **Ghi âm thanh màn hình hoặc thẻ** cũng được tích sẵn. Bỏ tích nếu chỉ cần giọng.
4. Muốn hiện mặt ở góc thì tích **Chèn webcam**, rồi chọn góc, cỡ và hình dạng.
5. Giữ đếm ngược ba giây hoặc chọn mức khác.
6. Bấm **Bắt đầu ghi**, chọn thứ muốn chia sẻ và đồng ý các hộp xin quyền.
7. Bấm **Dừng**, phát lại, rồi bấm **Tải về**.

Dừng chia sẻ bằng nút của chính trình duyệt cũng kết thúc bản ghi. Hãy tải về trước khi đóng trang, vì bản ghi chỉ nằm trong bộ nhớ. Nút **Thử ví dụ** tạo một bản ghi ngắn gồm hình động vẽ sẵn và một âm báo, không xin quyền gì. Nhờ đó bạn biết trình duyệt có ghi được hay không.

## Lỗi: không có giọng nói

- Kiểm tra ô **Ghi micro** đã tích trước khi bấm Bắt đầu. Trong lúc ghi, ô này bị khóa.
- Kiểm tra quyền của trang. Với Chrome, [đường dẫn chính thức](https://support.google.com/chrome/answer/2693767) là Cài đặt, Quyền riêng tư và bảo mật, Cài đặt trang web, rồi Micro.
- Xem hệ thống đang dùng đúng micro bạn nói vào chưa. Có thể máy đang chọn tai nghe hay micro của webcam.
- Đóng ứng dụng gọi điện có thể đang giữ thiết bị rồi thử lại.
- Nếu công cụ báo bị chặn thì cho phép rồi bấm lại. Nếu báo không tìm thấy micro thì cắm thiết bị.

Công cụ xin quyền dùng micro kèm yêu cầu bật khử tiếng vọng và giảm ồn. Đây chỉ là đề nghị gửi cho trình duyệt; áp dụng được đến đâu là do trình duyệt quyết định.

## Lỗi: không có âm thanh của máy

Giọng bạn và âm thanh máy tính phát ra là hai nguồn riêng. Trình duyệt quyết định có cung cấp được nguồn thứ hai hay không. Theo [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia), rãnh tiếng chỉ được thêm khi âm thanh được hỗ trợ và có sẵn cho đúng thứ bạn chọn chia sẻ.

Vì vậy, hãy tìm công tắc chia sẻ âm thanh trong cửa sổ chọn. Nếu tiếng phát từ một trang web, thử chia sẻ thẻ trình duyệt thay vì cả màn hình. Không nhận được âm thanh chia sẻ thì công cụ hiện cảnh báo rằng bản ghi sẽ không có tiếng đó. Hãy đọc cảnh báo trước khi nói liền hai mươi phút.

Nếu trình duyệt không trộn được hai nguồn, công cụ chỉ ghi micro và báo cho bạn. Khi trộn được, cả hai nằm chung một rãnh. Sau đó không chỉnh riêng được, nên hãy để âm nền đủ nhỏ cho giọng nói rõ.

## Lỗi: không bắt đầu được

| Triệu chứng | Nguyên nhân thường gặp | Nên thử |
| --- | --- | --- |
| Báo chia sẻ bị hủy hoặc chặn | Bạn đóng cửa sổ chọn, hoặc hệ thống chặn | Bấm Bắt đầu lại; xem quyền hệ thống |
| Mac không cho chọn gì | Trình duyệt chưa có quyền quay | Menu Apple, Cài đặt hệ thống, Quyền riêng tư & Bảo mật, [Ghi màn hình và âm thanh hệ thống](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| Nút Bắt đầu bị mờ | Trình duyệt thiếu tính năng cần thiết | Đọc thông báo phía trên; thử trình duyệt khác bản mới |
| Không chèn được webcam | Thiếu camera hoặc khả năng ghi canvas | Bỏ tích, chỉ quay màn hình |
| Báo không tìm thấy camera hoặc micro | Thiếu thiết bị | Cắm thiết bị hoặc bỏ tích tùy chọn đó |

Việc chia sẻ màn hình phải do bạn chủ động bắt đầu và lần nào bạn cũng phải đồng ý. Trình duyệt được thiết kế như vậy, không phải lỗi.

## Lỗi: giật hình hoặc tệp khó mở

Khi chèn webcam, công cụ vẽ hai hình lên canvas khoảng 30 lần mỗi giây. Thẻ bị ẩn hoặc thu nhỏ có thể rớt khung hình, nên hãy quay thử với đúng các cửa sổ sẽ dùng. Không chèn webcam thì không qua bước canvas. Khi chèn webcam, hình ghép cũng bị giới hạn cạnh dài nhất là 1920 điểm ảnh.

Tệp có thể là WebM hoặc MP4. Công cụ thử các định dạng theo thứ tự cố định, WebM trước, và lấy cái đầu tiên trình duyệt báo hỗ trợ. [Trình duyệt báo là hỗ trợ cũng chưa chắc ghi thành công](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static). Một số trình phát không tua được tệp vừa ghi. Nếu phần mềm dựng không nhận, thử chuyển đổi hoặc [nén lại video](@guide:compress-video), nhớ giữ bản gốc.

## Kiểm tra tệp có rãnh tiếng không

Video câm có hai trường hợp khác nhau. Tệp có thể không hề có rãnh tiếng, hoặc có rãnh nhưng thu toàn im lặng. Đoạn mã thư viện chuẩn dưới đây tìm dấu hiệu rãnh trong tệp WebM và MP4. Nó dựa vào [mã codec của Matroska](https://www.matroska.org/technical/codec_specs.html) và [mã handler của MP4](https://mp4ra.org/registered-types/handlers) là `vide` và `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Lưu thành `tracks.py` rồi chạy `python3 tracks.py`. Khi chúng tôi chạy khối mã này, kết quả in ra là:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Để kiểm tra tệp của bạn, thay toàn bộ phần từ dòng chú thích dữ liệu mẫu trở xuống bằng `print(report(open("recording.webm", "rb").read()))`. Mã đọc cả tệp vào bộ nhớ. Nó chỉ tìm dấu hiệu chứ không phân tích đầy đủ, nên có thể sót codec khác hoặc trùng byte ngẫu nhiên. Muốn chắc chắn, [ffprobe với `-show_streams`](https://ffmpeg.org/ffprobe.html) liệt kê từng luồng.

Không có rãnh tiếng nghĩa là nguồn chưa hề được thu: xem lại quyền và các ô tích. Có rãnh mà im lặng thì nhiều khả năng bạn chọn nhầm micro, hoặc micro đang bị tắt tiếng.

## Trước khi quay thật

Tắt thông báo và đóng mọi thứ riêng tư. Quay cả màn hình là thu hết những gì hiện ra, nên ưu tiên một cửa sổ hoặc một thẻ. Đừng để lộ mật khẩu hay API key. Báo trước cho người sẽ bị thu giọng hoặc hình. [Chính sách quyền riêng tư](@page:privacy) của chúng tôi áp dụng cho trang này. [Checklist dùng AI an toàn](@res:safety) có ích nếu sau đó bạn gửi tệp cho dịch vụ AI.

Quay xong, bạn có thể [chỉnh độ lớn âm thanh](@guide:audio-loudness), [lọc tiếng ồn nền](@guide:denoise-audio) hoặc [chuyển bản ghi thành văn bản](@guide:transcribe-audio). Nếu định đăng, xem [AI cho người làm YouTube](@guide:ai-for-youtube-creators) và [checklist quy trình miễn phí](@res:free-workflow).

## Đi sâu hơn

**Vì sao đồng hồ vẫn chạy.** Công cụ điều khiển đồng hồ và việc vẽ hình ghép bằng một worker nền, vì bộ hẹn giờ của trang bị làm chậm khi thẻ ẩn. Cách này giúp ích, nhưng không bảo đảm giữ đủ tốc độ khung hình.

**Bộ nhớ.** Trình ghi gom dữ liệu mỗi giây và ghép thành một tệp khi dừng. Bản dài cần nhiều bộ nhớ. Với nội dung quan trọng, hãy quay thành từng phần.

**Những gì được nhớ.** Công cụ lưu các ô tích và lựa chọn trên máy bạn. Nó không lưu bản ghi ở đó.

## Câu hỏi thường gặp

### Bản quay màn hình có bị tải lên không?

Không. Nó nằm trong bộ nhớ của trang cho đến khi bạn tải về.

### Chỉ ghi giọng nói được không?

Được. Ở mục **Ghi gì**, chọn chỉ micro.

### Có tạm dừng được không?

Được, nếu trình ghi của trình duyệt hỗ trợ. Bấm **Tạm dừng** rồi **Tiếp tục**.

### Trang này quay màn hình điện thoại được không?

Trên iPhone, iPad thì không, và nhiều trình duyệt di động khác cũng không cho chụp màn hình. Hãy dùng chức năng quay có sẵn của máy.
