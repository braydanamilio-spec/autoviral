---
id: srt-subtitles
title: Tạo phụ đề SRT miễn phí và sửa lỗi cho video
seo_title: Tạo phụ đề SRT miễn phí và sửa lỗi cho video
description: Tạo phụ đề SRT miễn phí bằng nhận dạng giọng nói ngay trong trình duyệt, rồi sửa chữ sai, dòng dài, lệch giờ và kiểm tra bằng Python.
order: 205
category: workflows
tags: phụ đề SRT|giọng nói thành chữ|video
tagkeys: subtitles|speech-to-text|video
flow: Chép lời>Sửa chữ>Sửa độ dài dòng>Sửa thời gian>Kiểm tra>Tải lên
glance: Chi phí=miễn phí, chạy trong trình duyệt|Tệp=.srt UTF-8 thuần|Bắt buộc=tự đọc lại từng dòng
anchors: tạo phụ đề SRT miễn phí|cách làm file SRT|sửa phụ đề bị lệch|tạo phụ đề tự động
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Cơ bản
value: Đoạn mã chỉ dùng thư viện chuẩn, đã chạy thử: bắt câu chồng giờ, câu khó đọc và dời mốc giờ, kèm bảng sửa lỗi theo từng triệu chứng.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-23
publish_at: 2026-12-23T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Để tạo phụ đề SRT miễn phí, mở [Xưởng phụ đề](/vi/apps/subtitle-studio/), thêm video hoặc âm thanh ở mục "Tự tạo phụ đề từ âm thanh hoặc video", chọn ngôn ngữ nói, bấm **Tạo phụ đề**, sửa chữ trong ô đầu vào rồi tải tệp `.srt` về. Phần nhận dạng giọng nói (Whisper) chạy ngay trong trình duyệt: máy chỉ tải mô hình về, bản ghi âm của bạn không bị tải lên. Dù vậy, bản nháp vẫn cần người đọc lại.

## Bên trong tệp SRT có gì

Tệp SRT là văn bản thuần. Mỗi câu phụ đề gồm số thứ tự, khoảng thời gian, một hay nhiều dòng chữ, rồi một dòng trống:

```text
1
00:00:01,000 --> 00:00:03,500
Xin chào các bạn.

2
00:00:03,600 --> 00:00:06,000
Hôm nay ta làm phụ đề.
```

Thời gian ghi theo giờ, phút, giây, rồi **dấu phẩy** và mili giây. [Trang trợ giúp của YouTube](https://support.google.com/youtube/answer/2734698) xếp SubRip (.srt) vào nhóm định dạng cơ bản, yêu cầu tệp là UTF-8 thuần và cho biết mã định dạng kiểu chữ không được nhận. WebVTT khá giống nhưng mở đầu bằng dòng `WEBVTT` và dùng [dấu chấm trước mili giây](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). Vì vậy, đổi đuôi `.vtt` thành `.srt` không phải là chuyển đổi.

## Tạo bản nháp đầu tiên

Hai công cụ miễn phí của chúng tôi đều xuất được SRT. Hãy chọn theo việc bạn định làm tiếp.

| | [Chuyển giọng nói thành chữ](/vi/apps/speech-to-text/) | [Xưởng phụ đề](/vi/apps/subtitle-studio/) |
| --- | --- | --- |
| Đầu vào | Tệp âm thanh, video hoặc micro | Tệp âm thanh, video, hoặc .srt, .vtt, .ass có sẵn |
| Nguồn mốc giờ | Mốc theo từng đoạn của Whisper | Mốc từng từ, gom thành câu phụ đề |
| Mô hình | tiny (khoảng 44 MB), base (khoảng 80 MB) | tiny (khoảng 41 MB), base (khoảng 77 MB) |
| Tải về | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Chỉnh độ dài dòng | Không | 32, 37, 42 ký tự hoặc tắt; 1 hoặc 2 dòng |
| Hợp với | Cần bản chép lời kèm tệp phụ đề nhanh | Cần sửa phụ đề kỹ |

Các bước trong Xưởng phụ đề:

1. Kéo xuống mục tự tạo phụ đề và thêm tệp của bạn.
2. Chọn mô hình. Máy đủ khỏe thì thử base trước, chậm quá thì đổi sang tiny.
3. Nếu biết ngôn ngữ nói, hãy chọn hẳn, ví dụ Tiếng Việt, thay vì để công cụ tự nhận diện.
4. Bấm **Tạo phụ đề** rồi chờ. Lần đầu máy phải tải mô hình.
5. Các câu hiện trong ô đầu vào. Ô đầu ra bên dưới đổi theo những gì bạn sửa.
6. Bấm nút **Tải**.

Một cái bẫy ở công cụ chuyển giọng nói thành chữ: nút `.srt` và `.vtt` dựng tệp từ các đoạn đã nhận dạng, **không** lấy từ ô văn bản. Chữ bạn sửa trong ô đó sẽ có khi bạn sao chép văn bản hoặc tải tệp `.txt`, nhưng không vào tệp phụ đề. Muốn sửa phụ đề, hãy tải SRT, mở trong Xưởng phụ đề rồi sửa ở đó.

## Sửa chữ sai

[Thẻ mô hình Whisper](https://github.com/openai/whisper/blob/main/model-card.md) cảnh báo mô hình có thể viết ra câu không ai nói, có thể lặp lại, và độ chính xác kém hơn ở một số ngôn ngữ, giọng và phương ngữ. Vì vậy, hãy bật video và đọc theo. Đặc biệt chú ý:

- tên người, tên sản phẩm, thuật ngữ;
- con số, giá tiền, ngày tháng và chữ phủ định ("được" với "không được");
- câu xuất hiện lúc im lặng hoặc chỉ có nhạc;
- một cụm bị lặp nhiều lần;
- dấu thanh tiếng Việt, vì sai một dấu là đổi nghĩa.

Nếu nhờ chatbot sửa dấu câu, hãy dặn giữ nguyên số thứ tự và mốc giờ, rồi chạy đoạn kiểm tra bên dưới. Đừng dán bản ghi riêng tư vào dịch vụ bạn chưa kiểm tra.

## Sửa độ dài dòng và tốc độ đọc

Netflix công bố quy chuẩn giao phụ đề cho nội dung của họ. Đó là thước đo tham khảo, không phải luật cho kênh của bạn. [Yêu cầu chung](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) cho tối đa hai dòng, mỗi câu hiện từ 5/6 giây đến 7 giây. [Hướng dẫn cho tiếng Anh](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) đặt 42 ký tự mỗi dòng và tối đa 20 ký tự mỗi giây với chương trình cho người lớn. Hai con số sau viết cho tiếng Anh, áp sang tiếng Việt chỉ nên coi là điểm bắt đầu.

Xưởng phụ đề mặc định 42 ký tự và 2 dòng. Câu nào không vừa sẽ bị tách thành nhiều câu. Khi không có mốc từng từ, thời gian được chia theo tỉ lệ số ký tự. Hãy nghe lại các điểm cắt mới. Công cụ không tự chữa câu hiện quá nhanh: bạn phải viết gọn hơn hoặc kéo dài thời gian.

## Sửa lệch thời gian

| Triệu chứng | Nguyên nhân thường gặp | Cách sửa |
| --- | --- | --- |
| Câu nào cũng trễ một khoảng như nhau | Lệch cố định, ví dụ đã cắt đoạn mở đầu | Nhập số âm vào **Dời giờ** |
| Câu nào cũng sớm một khoảng như nhau | Đã chèn thêm đoạn ở đầu | Nhập số dương vào **Dời giờ** |
| Đầu đúng, càng về sau càng lệch | Khác tốc độ khung hình hoặc tốc độ phát | Kéo giãn mọi mốc theo một hệ số |
| Một đoạn lệch sau chỗ cắt | Video đã được dựng lại | Dời từ chỗ cắt trở đi, hoặc chép lời lại |
| Hai câu hiện cùng lúc | Mốc giờ chồng nhau | Cho câu trước kết thúc trước câu sau |
| Chữ tiếng Việt thành ký tự lạ | Sai bảng mã | Lưu lại dạng UTF-8 |

**Dời giờ** tính bằng giây. Số dương làm phụ đề hiện muộn hơn, số âm sớm hơn, và mốc giờ không bao giờ xuống dưới 0.

Menu sửa tốc độ khung hình nhân mọi mốc với một tỉ lệ cố định. Mục ghi "23.976 → 25" nhân khoảng 1,0427, tức làm các mốc muộn hơn. Mục "25 → 23.976" nhân khoảng 0,959. Đừng chỉ tin vào nhãn: chọn xong hãy thử một câu gần **cuối** video. Nếu lệch gấp đôi, đổi sang mục ngược lại.

## Kiểm tra tệp bằng Python

Hai công cụ trên không báo câu chồng nhau hay tốc độ đọc. Đoạn mã này chỉ dùng thư viện chuẩn, không cần mạng, và cũng dời hoặc kéo giãn được mốc giờ.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Lưu thành `srtcheck.py` rồi chạy `python3 srtcheck.py`. Khi chúng tôi chạy khối mã này, kết quả in ra là:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Ý nghĩa: câu 2 hiện quá ngắn, đọc không kịp và đè lên câu 1; câu 3 dài hơn 42 ký tự và quá nhanh. Dòng cuối cho thấy câu 1 đã được dời muộn 1,5 giây.

Để dùng với tệp thật, thay `SAMPLE` bằng `open("video.srt", encoding="utf-8-sig").read()`, xóa các dòng `assert` (chúng chỉ đúng với dữ liệu mẫu), và ghi kết quả ra tệp mới bằng `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. Nếu bỏ `encoding`, một số máy (thường là Windows) sẽ báo lỗi với chữ có dấu hoặc lưu sai bảng mã. Giữ lại tệp gốc.

Trình đọc này cố ý khắt khe: thiếu dòng trống hay dùng dấu chấm thay dấu phẩy là dừng lại báo lỗi. Trình đọc dễ dãi có thể lặng lẽ bỏ qua câu lỗi, nên ở đây một thông báo lỗi rõ ràng có ích hơn. Số thứ tự câu trong báo cáo được đếm từ đầu tệp.

## Tải lên YouTube

Trong YouTube Studio, [các bước chính thức](https://support.google.com/youtube/answer/2734796) là: mở **Phụ đề**, chọn video, thêm ngôn ngữ, bấm **Thêm**, chọn **Tải tệp lên**, chọn kiểu **Có thời gian**, bấm **Tiếp tục**, chọn tệp rồi lưu. Tên nút tiếng Việt có thể khác đôi chút so với cách chúng tôi dịch ở đây. Sau đó xem lại video với phụ đề bật.

Nếu bạn cũng tự dựng video, hãy xem [công cụ AI làm video miễn phí](@guide:free-ai-video-tools), [AI cho người làm YouTube](@guide:ai-for-youtube-creators) và [quy trình công cụ AI miễn phí](@guide:free-workflow). Với bản ghi âm cuộc họp, bài [AI ghi chép cuộc họp](@guide:ai-meeting-notes) lo phần tóm tắt, còn [token là gì](@guide:tokens) giải thích cách mô hình chia văn bản.

## Đi sâu hơn

**Mốc giờ từ đâu ra.** Cả hai công cụ giải mã âm thanh về 16 kHz ngay trong trình duyệt và chép lời theo từng khung 30 giây gối lên nhau. Công cụ chuyển giọng nói xin Whisper mốc theo đoạn. Xưởng phụ đề xin mốc từng từ, rồi mở câu mới khi gặp chỗ ngắt hơi, sau dấu kết câu, khi quá thời lượng tối đa hoặc khi chữ không còn vừa. Đây là ước lượng của mô hình, nên câu có thể hiện hơi sớm hoặc hơi muộn so với giọng.

**SRT không giữ mốc từng từ.** Nó chỉ lưu khoảng thời gian của cả câu. Sau khi tự tạo phụ đề, Xưởng phụ đề làm việc với phần chữ SRT trong ô đầu vào, nên nếu xuất tệp ASS karaoke từ đó, hãy kiểm tra lại từng từ.

**Tệp stereo.** Công cụ lấy trung bình hai kênh đầu. Nếu một người nói nằm ở kênh rất nhỏ, hãy chỉnh âm trước khi chép lời.

**Chọn mô hình.** [Kho Whisper](https://github.com/openai/whisper) liệt kê các mô hình lớn hơn tiny và base, đồng thời cho biết chất lượng thay đổi nhiều theo ngôn ngữ. Công cụ trên trình duyệt chỉ có hai bản nhỏ. Nếu bản nháp quá kém, chạy mô hình lớn hơn trên máy là một hướng, đổi lại phải cài đặt và tốn bộ nhớ.

**Giới hạn của đoạn kiểm tra.** Nó không biết chữ đúng hay sai, cũng không biết câu có khớp giọng không. Nó đếm ký tự theo code point của Python, nên với tiếng Việt dạng tổ hợp (thường gặp khi chép từ một số nguồn), hãy chuẩn hóa NFC trước, nếu không số đếm sẽ cao hơn thật.

## Câu hỏi thường gặp

### Làm phụ đề mà không tải video lên được không?

Được. Với cả hai công cụ, bản ghi âm được xử lý ngay trên máy bạn. Chỉ có mô hình và các tệp để chạy nó được tải về.

### Phụ đề có được ghép cứng vào hình không?

Không. Bạn nhận một tệp riêng. Xưởng phụ đề không ghép cứng phụ đề vào video được. Nếu cần, hãy nhập tệp vào phần mềm dựng phim.

### Nên dùng SRT hay VTT?

Dùng định dạng mà nơi bạn đăng yêu cầu. YouTube nhận cả hai. Trang web dùng thẻ HTML `track` thì dùng WebVTT.

### Công cụ có dịch phụ đề không?

Không. Công cụ được đặt ở chế độ chép lời đúng ngôn ngữ đang nói. Hãy dịch phần chữ riêng, giữ nguyên mốc giờ, và nhờ người biết ngôn ngữ đó đọc lại.

### Mất bao lâu?

Tùy độ dài bản ghi âm, mô hình và máy của bạn. Chúng tôi không đưa con số cụ thể. Hãy thử một đoạn dài một phút trước.
