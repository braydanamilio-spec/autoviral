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
value: Bảng giúp chọn cắt cúp, nền mờ hay dựng lại, các lệnh FFmpeg đã chạy thử, và đoạn mã tính khung cắt cùng phần hình bị mất.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Bạn có một video ngang ưng ý và muốn đưa lên điện thoại ở dạng dọc. Có hai cách miễn phí: **cắt cúp** theo khung 9:16 nếu chủ thể chỉ ở yên một vùng, hoặc **giữ trọn hình** trên nền mờ nếu phần rìa cũng quan trọng. [Công cụ cắt video dọc](/vi/apps/vertical-clipper/) làm được cả hai ngay trong trình duyệt mà không tải tệp lên; còn FFmpeg làm cả hai bằng dòng lệnh. Kích thước đầu ra hay dùng là 1080 x 1920.

## Chọn kiểu khung trước

Đổi sang khung dọc không đơn giản là đổi kích thước. Nếu giữ nguyên chiều cao khung 16:9 rồi cắt thành 9:16, bạn chỉ giữ lại khoảng 31,6% bề ngang. Hãy quyết định trước bạn chấp nhận mất phần nào.

| Cảnh quay của bạn | Nên dùng | Lý do |
| --- | --- | --- |
| Một người, ít di chuyển | Cắt cúp | Khuôn mặt lấp đầy màn hình |
| Người nói đi lại giữa hai vị trí | Cắt cúp, chia thành nhiều clip | Mỗi clip có vị trí khung riêng |
| Quay màn hình, slide, biểu đồ | Giữ trọn hình, nền mờ | Cắt sẽ mất chữ |
| Hai người đứng xa nhau | Giữ trọn hình, hoặc tách clip theo từng người | Một khung hẹp không chứa đủ cả hai |
| Chữ nhỏ mà người xem bắt buộc phải đọc | Quay lại hoặc dựng lại theo khung dọc | Chữ bị thu nhỏ có thể không đọc nổi trên điện thoại |

Cách quyết định nhanh:

1. Dừng video ở vài thời điểm. Vẽ (hoặc hình dung) một khung hẹp rộng bằng một phần ba bề ngang.
2. Mọi thứ quan trọng đều nằm gọn trong khung ở một vị trí cố định? Hãy cắt cúp.
3. Chỉ vừa nếu khung phải nhảy sang chỗ khác ở vài thời điểm? Hãy chia video tại những thời điểm đó.
4. Nếu không, hãy giữ trọn hình và dùng khoảng trống cho tiêu đề hoặc phụ đề.

## Nền tảng nói gì

Chúng tôi kiểm tra ngày 2026-12-05; các trang này có thể thay đổi:

- **YouTube:** [trang trợ giúp Shorts](https://support.google.com/youtube/answer/15424877) cho biết video tải lên sau các mốc ngày nêu trong trang, có tỉ lệ **vuông hoặc dọc** và dài tối đa **ba phút**, sẽ được xếp vào Shorts. Một [trang khác](https://support.google.com/youtube/answer/10059070) ghi độ phân giải tối đa của Shorts là 1080p.
- **Quảng cáo TikTok:** [thông số quảng cáo in-feed đấu giá](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) khuyến nghị khung dọc 9:16, tối thiểu 540 x 960 với quảng cáo không phải Spark. Đây là thông số cho quảng cáo, không phải quy định cho bài đăng thông thường.
- **Instagram Reels qua API:** [tài liệu đăng bài](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) khuyến nghị 9:16 để hình không bị cắt hay thừa khoảng trống, tốc độ khung hình từ 23 đến 60 FPS. Đăng trực tiếp trong ứng dụng có thể theo giới hạn khác.

Chúng tôi không đưa ra số pixel cho "vùng an toàn". Nút bấm và chú thích che màn hình ở những chỗ khác nhau tùy ứng dụng và định dạng, nên hãy xem thử trên điện thoại thật.

## Cách 1: làm trong trình duyệt

1. Mở [Cắt video dọc](/vi/apps/vertical-clipper/) và chọn một tệp video trên máy. Công cụ không nhận đường link YouTube hay bài đăng mạng xã hội.
2. Đặt **Bắt đầu** và **Kết thúc** cho clip. Mặc định là 30 giây đầu; bạn có thể tạo tối đa 20 clip.
3. Ở mục **Căn khung**, chọn **Cắt cho đầy khung** rồi chỉnh vị trí ngang, vị trí dọc, phóng to (tối đa 4 lần), hoặc chọn **Giữ trọn hình, nền mờ**.
4. Nếu muốn, gắn thêm tệp SRT hoặc WebVTT. Thời gian phụ đề được tính từ đầu clip, nên hãy dùng ô độ lệch nếu tệp của bạn tính thời gian theo cả video.
5. Chọn kích thước 720 x 1280 (mặc định) hoặc 1080 x 1920, rồi bấm **Xuất clip này** hoặc **Xuất tất cả**.
6. Tải về và xem lại từng tệp.

Những điều cần biết trước:

- xuất theo **thời gian thực**: clip một phút mất khoảng một phút, và thẻ trình duyệt phải luôn hiển thị;
- vị trí cắt cố định cho từng clip, không tự bám theo khuôn mặt;
- video bị mã hóa lại nên chất lượng giảm đi phần nào;
- kết quả là MP4 hay WebM tùy trình duyệt; hãy kiểm tra nơi đăng có nhận định dạng đó không;
- khung vùng an toàn nét đứt chỉ là gợi ý ước lượng của công cụ, không phải thông số của nền tảng, và không bị xuất vào video.

## Cách 2: dùng FFmpeg

Ba lệnh sau đã được chạy trên FFmpeg 8.1.2 với một video thử tổng hợp 1920 x 1080, và lệnh nào cũng cho ra tệp 1080 x 1920. [Tài liệu bộ lọc](https://ffmpeg.org/ffmpeg-filters.html) giải thích từng bộ lọc được dùng.

**Cắt phần giữa:**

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

Phần hình buộc phải mã hóa lại; còn `-c:a copy` giữ [nguyên luồng tiếng](https://ffmpeg.org/ffmpeg.html). Nếu định dạng tiếng của bạn không đưa được vào MP4, hãy đổi thành `-c:a aac`. Thêm `-ss 60 -t 30` trước tên tệp đầu ra để xuất 30 giây bắt đầu từ mốc một phút.

## Tính khung cắt khi chủ thể lệch tâm

Nếu người nói đứng lệch sang trái, hãy ghi vị trí của họ bằng một số từ 0 (mép trái) đến 1 (mép phải). Đoạn mã dưới đây chỉ dùng thư viện chuẩn, tính khung cắt và in ra lệnh tương ứng. Nó chạy không cần FFmpeg và không mở video nào.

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

Hãy coi các con số này là lời cảnh báo về chất lượng. Cắt từ video 720p phải phóng to 2,67 lần, từ 1080p là 1,78 lần, còn video 4K thì được thu nhỏ lại. Phóng to không tạo thêm chi tiết. Với kiểu giữ trọn hình, cả bức hình chỉ chiếm 31,6% khung dọc, nên chữ trong đó trở nên rất nhỏ.

## Những lỗi cần kiểm tra

- **Phụ đề đã in cứng** vào bản gốc có thể bị cắt mất. Hãy làm từ bản gốc chưa có phụ đề và thêm phụ đề sau khi đổi khung. Xem [cách tạo phụ đề SRT](@guide:srt-subtitles).
- **Logo và bảng tên** ở rìa sẽ biến mất hoặc chỉ còn một nửa.
- **Chuyển động nhanh** có thể ra khỏi khung. Hãy xem hết clip, đừng chỉ nhìn ảnh bìa.
- **Âm thanh** không tự tốt lên khi đổi khung. Hãy kiểm tra theo [bài về độ lớn âm thanh](@guide:audio-loudness).
- **Bản quyền.** Chỉ dùng lại hình và nhạc bạn sở hữu hoặc được phép dùng.

Một clip hay còn cần đoạn mở đầu mà người xem hiểu được ngay cả khi không xem video gốc. Để lên kế hoạch, hãy đọc [AI cho người làm YouTube](@guide:ai-for-youtube-creators), [AI làm video miễn phí](@guide:free-ai-video-tools) và [checklist quy trình AI miễn phí](@res:free-workflow). Trước khi đăng nội dung có giọng nói hoặc hình ảnh tổng hợp, xem [cách chúng tôi công khai nội dung AI](@page:ai).

## Đi sâu hơn

**Vì sao dùng số chẵn.** Đoạn mã làm tròn kích thước và tọa độ xuống số chẵn, một lựa chọn an toàn với định dạng điểm ảnh 4:2:0 phổ biến. Vì thế khung cắt rộng 606 pixel thay vì đúng 607,5, và hình bị kéo giãn rất nhẹ khi phóng lên 1080 x 1920.

**Tỉ lệ điểm ảnh.** `setsar=1` đánh dấu điểm ảnh là vuông để trình phát không kéo méo kết quả. Trong phép thử cắt của chúng tôi, công cụ đọc thông tin tệp báo tỉ lệ hiển thị là 9:16.

**Công cụ trên trình duyệt ghi thế nào.** Công cụ phát tệp của bạn, vẽ từng khung hình lên canvas rồi dùng MediaRecorder ghi canvas đó cùng âm thanh, với mức yêu cầu 8 Mbps cho 1080p và 5 Mbps cho 720p. Cách mã hóa thực tế do trình duyệt quyết định.

**Chủ thể di chuyển.** Cả hai cách ở đây đều không bám theo khuôn mặt. Chia thành nhiều clip là cách thay thế thủ công. Nếu chủ thể di chuyển liên tục, hãy dùng phần mềm dựng video có keyframe.

**Giới hạn của phép thử.** Chúng tôi chỉ kiểm tra kích thước đầu ra trên video tổng hợp. Chúng tôi không so chất lượng hình, không thử tệp quay bằng điện thoại có thông tin xoay hay nguồn HDR, và không tải kết quả lên nền tảng nào.

## Câu hỏi thường gặp

### Video vuông 1:1 có làm Shorts được không?

Trang của YouTube tính cả video vuông hoặc dọc dài tối đa ba phút. Nhưng khung vuông không lấp đầy màn hình dọc của điện thoại.

### Nên xuất 720 x 1280 hay 1080 x 1920?

Dùng 1080 x 1920 khi video gốc đủ chi tiết và máy của bạn ghi được mượt; nếu không, hãy thử 720 x 1280.

### Công cụ cắt video dọc có tải video của tôi lên không?

Không. Video được đọc, phát và ghi ngay trong thẻ trình duyệt.

### Xoay video 90 độ có được không?

Cách đó khiến người xem thấy mọi thứ bị nằm nghiêng. Chỉ xoay khi cảnh vốn được quay dọc nhưng bị lưu thành nằm ngang.

### Có làm phụ đề mà không phải gõ tay không?

[Xưởng phụ đề](/vi/apps/subtitle-studio/) tạo được bản nháp phụ đề từ giọng nói ngay trong trình duyệt. Hãy đọc lại trước khi in phụ đề vào hình.
