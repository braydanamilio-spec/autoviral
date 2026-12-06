---
id: vertical-video
title: Chuyển video ngang sang dọc 9:16 miễn phí
seo_title: Chuyển video ngang sang dọc 9:16 miễn phí
description: Đổi video 16:9 sang 9:16 cho Shorts, Reels, TikTok miễn phí: chọn cắt cúp, nền mờ hay viền đen, bằng trình duyệt hoặc FFmpeg.
order: 213
category: workflows
tags: video dọc|9:16|Shorts
tagkeys: vertical-video|shorts|video
flow: Chọn kiểu khung>Cắt đoạn>Đổi khung>Thêm phụ đề>Xem trên điện thoại
glance: Chi phí=miễn phí|Kích thước hay dùng=1080 x 1920|Đánh đổi=cắt cúp chỉ giữ khoảng một phần ba bề ngang
anchors: chuyển video ngang sang dọc|đổi 16:9 sang 9:16|làm Shorts từ video dài|ffmpeg cắt video dọc
sources: YouTube Help: three-minute Shorts|https://support.google.com/youtube/answer/15424877;;YouTube Help: get started with Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: auction in-feed ad specifications|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels specifications)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg filters: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Cơ bản
value: Bảng quyết định cắt cúp, nền mờ hay dựng lại, lệnh FFmpeg đã chạy thử, và đoạn mã tính khung cắt cùng phần hình bị mất.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Bạn có một video ngang ưng ý và muốn xem dọc trên điện thoại. Có hai cách miễn phí: **cắt cúp** theo khung 9:16 nếu chủ thể ở yên một vùng, hoặc **giữ trọn hình** trên nền mờ nếu phần rìa quan trọng. [Công cụ cắt video dọc](/vi/apps/vertical-clipper/) làm được cả hai ngay trong trình duyệt mà không tải file lên; FFmpeg làm cả hai bằng dòng lệnh. Kích thước đầu ra hay dùng là 1080 x 1920.

## Chọn kiểu khung trước

Đổi sang khung dọc không phải chỉ là đổi kích cỡ. Giữ nguyên chiều cao khung 16:9 rồi cắt thành 9:16 thì chỉ còn khoảng 31,6% bề ngang. Hãy quyết định mình chịu mất gì.

| Cảnh quay của bạn | Nên dùng | Lý do |
| --- | --- | --- |
| Một người, ít di chuyển | Cắt cúp | Khuôn mặt lấp đầy màn hình |
| Người nói đi giữa hai vị trí | Cắt cúp, chia thành nhiều clip | Mỗi clip đặt vị trí riêng |
| Quay màn hình, slide, biểu đồ | Giữ trọn hình, nền mờ | Cắt sẽ mất chữ |
| Hai người đứng xa nhau | Giữ trọn hình, hoặc tách clip theo người | Một cửa sổ hẹp không chứa đủ |
| Chữ nhỏ bắt buộc phải đọc | Quay lại hoặc dựng lại theo khung dọc | Chữ thu nhỏ có thể không đọc nổi |

Đường quyết định nhanh:

1. Dừng ở vài thời điểm. Hình dung một cửa sổ hẹp bằng một phần ba bề ngang.
2. Mọi thứ quan trọng có nằm trong một vị trí cửa sổ không? Cắt cúp.
3. Chỉ vừa khi cửa sổ nhảy ở vài thời điểm? Chia video tại đó.
4. Còn lại thì giữ trọn hình, dùng khoảng trống cho tiêu đề hoặc phụ đề.

## Nền tảng nói gì

Kiểm tra ngày 2026-12-05, và các trang này có thể thay đổi:

- **YouTube:** [trang trợ giúp Shorts](https://support.google.com/youtube/answer/15424877) cho biết video tải lên sau các mốc ngày nêu ở đó, tỉ lệ **vuông hoặc dọc**, dài tối đa **ba phút**, được xếp là Shorts. Một [trang khác](https://support.google.com/youtube/answer/10059070) ghi độ phân giải tối đa của Shorts là 1080p.
- **Quảng cáo TikTok:** [thông số quảng cáo in-feed đấu giá](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) khuyến nghị dọc 9:16, tối thiểu 540 x 960 với quảng cáo không phải Spark. Đây là thông số quảng cáo, không phải quy định cho bài đăng thường.
- **Instagram Reels qua API:** [tài liệu đăng bài](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) khuyến nghị 9:16 để không bị cắt hay thừa khoảng trống, tốc độ 23 đến 60 FPS. Đăng trong ứng dụng có thể có giới hạn khác.

Chúng tôi không đưa số pixel "vùng an toàn". Nút bấm và chú thích che màn hình mỗi ứng dụng một khác, nên hãy xem thử trên điện thoại thật.

## Cách 1: làm trong trình duyệt

1. Mở [Cắt video dọc](/vi/apps/vertical-clipper/) và chọn file video trên máy. Công cụ không nhận link YouTube hay mạng xã hội.
2. Đặt **Bắt đầu** và **Kết thúc** cho clip. Mặc định là 30 giây đầu; tối đa 20 clip.
3. Ở mục **Căn khung**, chọn **Cắt cho đầy khung** rồi chỉnh vị trí ngang, vị trí dọc, phóng to (tối đa 4 lần), hoặc chọn **Giữ trọn hình, nền mờ**.
4. Có thể gắn file SRT hoặc WebVTT. Thời gian phụ đề tính từ đầu clip, nên dùng độ lệch nếu file của bạn tính theo cả video.
5. Chọn kích thước 720 x 1280 (mặc định) hoặc 1080 x 1920, rồi bấm **Xuất clip này** hoặc **Xuất tất cả**.
6. Tải về và xem lại từng file.

Cần biết trước:

- xuất theo **thời gian thực**: clip một phút mất khoảng một phút, thẻ trình duyệt phải luôn hiển thị;
- vị trí cắt cố định cho mỗi clip, không tự bám theo khuôn mặt;
- video bị mã hóa lại nên giảm một phần chất lượng;
- kết quả là MP4 hay WebM tùy trình duyệt; kiểm tra nơi đăng có nhận không;
- khung nét đứt chỉ là gợi ý của công cụ, không phải thông số nền tảng, và không xuất vào video.

## Cách 2: dùng FFmpeg

Ba lệnh sau đã chạy trên FFmpeg 8.1.2 với video thử tổng hợp 1920 x 1080, lệnh nào cũng cho file 1080 x 1920. [Tài liệu bộ lọc](https://ffmpeg.org/ffmpeg-filters.html) giải thích từng bộ lọc.

**Cắt giữa:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Giữ trọn hình, viền đen:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Giữ trọn hình trên bản sao làm mờ:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

Phần hình buộc phải mã hóa lại; `-c:a copy` giữ [nguyên luồng tiếng](https://ffmpeg.org/ffmpeg.html). Nếu định dạng tiếng không nhét được vào MP4, đổi thành `-c:a aac`. Thêm `-ss 60 -t 30` trước tên file đầu ra để xuất 30 giây tính từ phút thứ nhất.

## Tính khung cắt khi chủ thể lệch tâm

Nếu người nói đứng lệch trái, hãy ghi vị trí của họ bằng số từ 0 (mép trái) đến 1 (mép phải). Đoạn mã thư viện chuẩn này tính cửa sổ cắt và in ra lệnh. Chạy nó không cần FFmpeg và nó không mở video nào.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Lưu thành `vertical.py` rồi chạy `python3 vertical.py`. Kết quả khi chúng tôi chạy:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Hãy đọc các số này như lời cảnh báo chất lượng. Cắt từ 720p phải phóng 2,67 lần, từ 1080p là 1,78 lần, còn 4K thì được thu xuống. Phóng to không thêm chi tiết. Với kiểu giữ trọn hình, bức hình chỉ chiếm 31,6% khung dọc, nên chữ trong đó rất nhỏ.

## Những bẫy cần soát

- **Phụ đề đã in cứng** trong bản gốc có thể bị cắt mất. Hãy làm từ bản sạch và thêm phụ đề sau khi đổi khung. Xem [cách tạo phụ đề SRT](@guide:srt-subtitles).
- **Logo và bảng tên** ở rìa sẽ mất hoặc còn một nửa.
- **Chuyển động nhanh** có thể ra khỏi khung. Xem trọn clip, đừng chỉ nhìn ảnh bìa.
- **Âm thanh** không tự tốt lên khi đổi khung. Kiểm tra theo [bài về độ lớn âm thanh](@guide:audio-loudness).
- **Bản quyền.** Chỉ dùng lại hình và nhạc bạn sở hữu hoặc được phép dùng.

Một clip hay còn cần đoạn mở đầu hiểu được khi đứng riêng. Để lên kế hoạch, đọc [AI cho người làm YouTube](@guide:ai-for-youtube-creators), [AI làm video miễn phí](@guide:free-ai-video-tools) và [checklist quy trình AI miễn phí](@res:free-workflow). Trước khi đăng nội dung có giọng hoặc hình tổng hợp, xem [cách chúng tôi công khai nội dung AI](@page:ai).

## Đi sâu hơn

**Vì sao dùng số chẵn.** Đoạn mã làm tròn kích thước và tọa độ xuống số chẵn, lựa chọn an toàn cho định dạng điểm ảnh 4:2:0 phổ biến. Vì thế cửa sổ rộng 606 thay vì đúng 607,5, hình bị kéo giãn rất nhẹ khi phóng lên 1080 x 1920.

**Tỉ lệ điểm ảnh.** `setsar=1` đánh dấu điểm ảnh là vuông để trình phát không kéo méo kết quả. Trong phép thử cắt, công cụ đọc file báo tỉ lệ hiển thị 9:16.

**Công cụ trên trình duyệt ghi thế nào.** Nó phát file, vẽ từng khung lên canvas và dùng MediaRecorder ghi canvas cùng âm thanh, yêu cầu 8 Mbps cho 1080p và 5 Mbps cho 720p. Mã hóa thực tế do trình duyệt quyết định.

**Chủ thể di chuyển.** Cả hai cách ở đây đều không bám theo khuôn mặt. Chia thành nhiều clip là cách thủ công thay thế. Nếu chuyển động liên tục, hãy dùng phần mềm dựng có keyframe.

**Giới hạn phép thử.** Chúng tôi chỉ kiểm kích thước đầu ra trên hình tổng hợp. Chúng tôi không so chất lượng hình, không thử file điện thoại có cờ xoay hay nguồn HDR, và không tải kết quả lên nền tảng nào.

## Câu hỏi thường gặp

### Video vuông 1:1 có làm Shorts được không?

Trang của YouTube tính cả video vuông hoặc dọc dài tối đa ba phút. Nhưng khung vuông không lấp đầy màn hình điện thoại.

### Nên xuất 720 x 1280 hay 1080 x 1920?

Dùng 1080 x 1920 khi nguồn đủ chi tiết và máy ghi mượt; nếu không thì thử 720 x 1280.

### Công cụ cắt video dọc có tải video của tôi lên không?

Không. Video được đọc, phát và ghi ngay trong thẻ trình duyệt.

### Xoay video 90 độ có được không?

Người xem sẽ thấy mọi thứ nằm ngang. Chỉ xoay khi cảnh vốn được quay dọc mà bị lưu nằm.

### Có làm phụ đề mà không phải gõ tay không?

[Xưởng phụ đề](/vi/apps/subtitle-studio/) tạo được bản nháp từ giọng nói ngay trong trình duyệt. Hãy đọc lại trước khi in vào hình.
