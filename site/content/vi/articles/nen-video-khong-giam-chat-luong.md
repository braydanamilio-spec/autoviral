---
id: compress-video
title: Nén video miễn phí mà mắt thường không thấy giảm chất lượng
seo_title: Nén video không giảm chất lượng nhìn thấy, miễn phí
description: Giảm dung lượng video miễn phí bằng FFmpeg: chọn mức chất lượng, thử đoạn ngắn, so bằng mắt và SSIM, và luôn giữ lại tệp gốc.
order: 216
category: workflows
tags: nén video|FFmpeg|CRF
tagkeys: compression|ffmpeg|video
flow: Giữ tệp gốc>Thử đoạn mẫu>Chọn mức chất lượng>Mã hóa>So sánh>Gửi đi
glance: Chi phí=miễn phí|Công cụ=FFmpeg có libx264|Nguyên tắc=tự nhìn bằng mắt
anchors: nén video không giảm chất lượng|giảm dung lượng video miễn phí|ffmpeg crf|làm video nhẹ hơn
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Cơ bản
value: Thử nghiệm chạy lại được cho thấy hạt nhiễu làm đổi dung lượng và SSIM ở cùng mức CRF, kèm mã tính bitrate theo giới hạn dung lượng.
format: head-to-head
opening: command-or-code
date: 2027-02-03
publish_at: 2027-02-03T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Đó là câu trả lời ngắn: giữ tệp gốc, mã hóa lại phần hình theo mức chất lượng cố định (CRF), chép nguyên phần tiếng, rồi xem kết quả. Số CRF càng cao thì tệp càng nhỏ và chất lượng càng thấp. Về mặt toán học, mã hóa lại kiểu có mất mát thì luôn mất một ít thông tin. Vì vậy, mục tiêu thực tế là phần mất đó không nhìn ra được ở kích thước người xem sẽ xem. Số 20 ở đây là điểm khởi đầu chúng tôi chọn để thử, không phải đáp án chung.

## Trước khi nén: có thật sự cần không?

Nén luôn phải đánh đổi. Hãy kiểm tra mấy điều sau:

- **Cắt phần thừa.** Bỏ đoạn mở đầu im lặng dài giúp nhẹ tệp mà không đụng phần còn lại.
- **Xem độ phân giải.** [Kiểm tra video](/vi/apps/video-checker/) cho biết độ phân giải và thời lượng ngay trong trình duyệt, không tải tệp lên.
- **Hỏi nơi nhận cần gì.** Nền tảng có thể mã hóa lại bản bạn tải lên, nên gửi một tệp quá nhỏ có thể khiến video bị mất chất lượng hai lần.
- **Chỉ cần đổi định dạng chứa (container)?** Dùng stream copy. [Tài liệu FFmpeg](https://ffmpeg.org/ffmpeg.html) cho biết cách này chép các gói dữ liệu mà không giải mã hay mã hóa, nên không mất chất lượng, nhưng cũng gần như không giảm dung lượng.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Lệnh này sẽ lỗi nếu định dạng đích không chứa được codec trong tệp của bạn. Bộ công cụ trên trình duyệt của chúng tôi chưa có trình nén video: [Nén ảnh](/vi/apps/image-compressor/) chỉ dành cho ảnh. Với video, bài này dùng FFmpeg trên máy tính.

## Ba cách làm tệp nhỏ đi

| Cách làm | Bạn kiểm soát | Hợp khi | Điểm yếu |
| --- | --- | --- | --- |
| Chất lượng cố định (CRF) | Mức chất lượng | Cần nhìn cho đẹp | Không biết trước dung lượng cuối |
| Bitrate mục tiêu | Dung lượng gần đúng | Có giới hạn tải lên cứng | Cảnh khó có thể xấu hơn |
| Hạ độ phân giải | Số điểm ảnh | Người xem dùng màn hình nhỏ | Mất chi tiết mịn, chữ nhỏ |

[Tài liệu codec của FFmpeg](https://ffmpeg.org/ffmpeg-codecs.html) mô tả `crf` là đặt chất lượng cho chế độ chất lượng cố định, còn `preset` và `tune` là đặt cấu hình mã hóa và tinh chỉnh. Preset càng chậm thì máy càng mất nhiều thời gian tính toán để nén. Đừng đoán nó tiết kiệm bao nhiêu trên video của bạn: hãy thử hai preset trên cùng một đoạn mẫu.

## Giải thích từng tùy chọn

- `-c:v libx264` mã hóa H.264, lựa chọn được hỗ trợ rộng. [Trang hướng dẫn tải lên của YouTube](https://support.google.com/youtube/answer/1722171) khuyên dùng H.264 trong MP4, lấy mẫu màu 4:2:0 và giữ tốc độ khung hình như lúc quay.
- `-crf 20` là nút chỉnh chất lượng.
- `-preset slow` đổi thời gian lấy hiệu quả nén.
- `-pix_fmt yuv420p` tạo video 4:2:0.
- `-c:a copy` giữ nguyên âm thanh. Nếu MP4 không chứa được codec tiếng, đổi thành `-c:a aac -b:a 192k`.
- `-movflags +faststart` chuyển phần chỉ mục lên đầu tệp sau khi mã hóa, theo [tài liệu định dạng](https://ffmpeg.org/ffmpeg-formats.html). Trang của YouTube cũng yêu cầu điều này.

Đừng thêm `-r` để đổi tốc độ khung hình nếu bạn không chủ ý.

## Thử trên đoạn ngắn trước

Mã hóa cả video dài rồi mới biết nó xấu là phí thời gian. Hãy cắt một đoạn 20 giây khó nhất: chuyển động nhanh, vùng tối, nhiễu hạt, tán lá, pháo giấy hoặc chữ nhỏ.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Làm lại với vài con số, ví dụ 18, 23 và 28. Xem toàn màn hình, tốc độ bình thường, trên loại màn hình người xem dùng. Dừng ở cùng một khung hình trên từng bản. Chọn số cao nhất mà bạn không phân biệt được với bản gốc.

## Kết quả khi chúng tôi chạy thử

Chúng tôi tạo hai video tổng hợp 720p dài 4 giây bằng FFmpeg 8.1.2: một mẫu hình sạch, và cùng mẫu đó thêm nhiễu hạt ngẫu nhiên. Lưu đoạn sau thành `c.sh` trong một thư mục trống rồi chạy `bash c.sh`. Nó ghi đè `clean.mp4`, `grainy.mp4` và `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

Lần chạy của chúng tôi in ra:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Dung lượng tính bằng byte. SSIM so đầu ra với nguồn của nó; 1 nghĩa là giống hệt theo thước đo này. Máy hoặc bản FFmpeg khác có thể cho số khác.

Có ba điều rút ra. Một, cùng CRF nhưng dung lượng rất khác: ở mức 18, bản có hạt nặng khoảng gấp mười bản sạch. Hai, bản có hạt nhỏ đi rất mạnh từ 18 lên 23, và SSIM cũng tụt nhiều đúng ở bước đó: phần bị bỏ đi chủ yếu liên quan đến hạt nhiễu. Ba, đây là hình giả với nhiễu giả. Nó cho thấy cách hoạt động, không phải con số bạn sẽ nhận được.

SSIM là số để sàng lọc, không phải phán quyết. Nó không biết người xem của bạn để ý điều gì. FFmpeg còn có [bộ lọc libvmaf](https://ffmpeg.org/ffmpeg-filters.html) cho thước đo VMAF, nếu bản cài của bạn có; chúng tôi không dùng ở đây.

## Khi có giới hạn dung lượng cứng

Nếu biểu mẫu hay ứng dụng chat từ chối tệp lớn hơn một mức, hãy tính ngược: lấy dung lượng chia cho thời lượng sẽ ra tổng bitrate. Trừ đi phần tiếng, phần còn lại dành cho hình. Đoạn mã sau chỉ dùng thư viện chuẩn.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Chạy `python3 budget.py`. Kết quả của chúng tôi:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

Mức 100 MB chỉ là ví dụ; hãy dùng giới hạn thật, và xem nơi đó tính 1 MB là 1.000.000 hay 1.048.576 byte. Đoạn mã chừa 3% cho phần đóng gói, đó là giả định của chúng tôi. Số bit trên mỗi điểm ảnh càng thấp thì càng dễ vỡ hình, nên cân nhắc hạ độ phân giải.

Sau đó mã hóa hai lượt, thay 2458 bằng số của bạn (cú pháp macOS và Linux; trên Windows viết `NUL` thay cho `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Xong hãy kiểm tra dung lượng thật; bộ mã hóa chỉ nhắm theo mức trung bình, không hứa chính xác.

Muốn hạ độ phân giải, thêm `-vf "scale=-2:720"` vào cả hai lượt. Số `-2` giữ tỉ lệ khung và cho chiều rộng chẵn.

## Lỗi thường gặp

- Nén đi nén lại một bản đã nén. Hãy quay về tệp gốc.
- Ghi đè lên tệp nguồn.
- Chạy các lệnh này cho video HDR mà không kiểm tra. Chúng ghi ra video 8-bit và không chuyển tông HDR sang SDR, nên màu có thể sai. Hãy thử một đoạn mẫu trước.
- Đánh giá trên khung xem nhỏ ở điện thoại trong khi người xem dùng TV.
- Tăng bitrate cho nguồn kém rồi mong chi tiết quay lại.
- Nén trước khi dựng. Dựng xong mới nén.

Nếu vấn đề nằm ở tiếng thì nén không giúp được. Xem [lọc tiếng ồn khỏi bản ghi](@guide:denoise-audio) và [chuẩn hóa âm lượng](@guide:audio-loudness). Về khung hình, xem [chuyển video ngang sang dọc](@guide:vertical-video); về phụ đề, xem [tạo phụ đề SRT](@guide:srt-subtitles). Các phần còn lại của quy trình có ở [công cụ AI làm video miễn phí](@guide:free-ai-video-tools), [AI cho người làm YouTube](@guide:ai-for-youtube-creators) và [quy trình công cụ miễn phí](@res:free-workflow).

## Đi sâu hơn

**Vì sao nhiễu hạt tốn dung lượng.** Bộ mã hóa video tiết kiệm bằng cách dùng lại những phần giống nhau giữa các khung hình và trong một khung. Hạt nhiễu ngẫu nhiên đổi khác ở mỗi khung nên có rất ít thứ để dùng lại. Khử nhiễu trước khi mã hóa cho tệp nhỏ hơn nhưng làm đổi hình, và đó là lựa chọn thẩm mỹ của bạn.

**So sánh cho công bằng.** Chỉ chạy SSIM trên các tệp cùng độ phân giải và khớp từng khung. Nếu đã hạ kích thước, hãy phóng lại trước khi so, và ghi rõ là bạn đã làm vậy.

**Codec mới hơn.** FFmpeg của bạn có thể có bộ mã hóa H.265 hoặc AV1. Số CRF của chúng không đổi ngang sang H.264 được, và bạn cần kiểm tra thiết bị đích có phát được không. Chúng tôi không thử ở đây.

**Giới hạn của thử nghiệm.** Bốn giây, nội dung tổng hợp, một preset, một máy. Chúng tôi không làm bài đánh giá bằng mắt chính thức.

## Câu hỏi thường gặp

### Nén video mà hoàn toàn không mất gì được không?

Hiếm khi làm được mà vẫn giảm dung lượng đáng kể. Stream copy không mất gì nhưng dung lượng gần như giữ nguyên. Mã hóa lại có mất mát thì giảm được nhưng phải bỏ bớt thông tin.

### Nên chọn CRF bao nhiêu?

Số cao nhất mà trên đoạn mẫu của chính bạn vẫn trông như cũ. Mỗi video một khác, nên không có một con số chung.

### Sao nén xong tệp lại to hơn?

Có lẽ tệp nguồn vốn đã được nén mạnh hơn mức bạn đặt. Giữ tệp nguồn, hoặc thử CRF cao hơn.

### `-c:a copy` có làm giảm chất lượng không?

Không. Các gói âm thanh được chuyển qua nguyên vẹn.

### Dùng trang nén online miễn phí được không?

Có thể, nhưng bạn đang gửi tệp cho bên khác. Hãy đọc điều khoản về quyền riêng tư trước. FFmpeg chạy ngay trên máy bạn.
