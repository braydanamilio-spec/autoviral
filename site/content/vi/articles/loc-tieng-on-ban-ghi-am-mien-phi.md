---
id: denoise-audio
title: Cách lọc tiếng ồn bản ghi âm miễn phí
seo_title: Lọc tiếng ồn nền khỏi bản ghi âm miễn phí
description: Giảm tiếng xì, ù và ồn phòng miễn phí bằng Audacity hoặc FFmpeg, đo xem đã đổi gì, và biết loại ồn nào khó lọc cho sạch.
order: 217
category: workflows
tags: lọc tiếng ồn|xử lý âm thanh|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Giữ tệp gốc>Gọi tên tiếng ồn>Lấy mẫu>Giảm nhẹ tay>Nghe lại>Xuất tệp
glance: Chi phí=miễn phí|Công cụ=Audacity hoặc FFmpeg|Dấu hiệu quá tay=giọng méo, rỗng
anchors: lọc tiếng ồn file ghi âm|khử tiếng ồn miễn phí|ffmpeg afftdn|audacity noise reduction
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Cơ bản
value: Bảng chẩn đoán theo triệu chứng, số đo afftdn cho thấy vì sao mức sàn nhiễu quan trọng, và mã đo sàn nhiễu bằng thư viện chuẩn.
format: troubleshooting
opening: definition-contrast
date: 2027-02-05
publish_at: 2027-02-05T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Lọc ồn là làm nhỏ một âm thanh không mong muốn nằm **phía sau** âm bạn cần. Việc này khác với cứu một giọng đã méo, bị vỡ tiếng hay thu quá xa micro. Muốn bỏ tiếng ồn đều đều mà không tốn tiền: trong Audacity, chọn một đoạn chỉ có tiếng ồn, lấy mẫu nhiễu, rồi áp Noise Reduction cho cả bản ghi; hoặc chạy bộ lọc `afftdn` của FFmpeg. Hãy bắt đầu nhẹ tay, nghe lại, và giữ tệp gốc.

## Gọi đúng tên tiếng ồn

| Bạn nghe thấy | Loại | Nên thử | Kết quả thực tế |
| --- | --- | --- | --- |
| Tiếng xì hoặc quạt đều đều | Ổn định, dải rộng | Audacity Noise Reduction hoặc `afftdn` | Thường đỡ rõ rệt |
| Ù trầm, rung bàn truyền qua chân micro | Tần số thấp | Lọc thông cao | Giúp với tiếng rung nằm dưới giọng |
| Tiếng ù điện lưới hoặc tiếng rít | Âm đơn, dải hẹp | Lọc notch trước | Tùy các hài âm |
| Xe cộ, đám đông, bàn phím, tiếng lách cách | Thay đổi liên tục | Sửa tay, hoặc thu lại | Cách lấy mẫu nhiễu cho kết quả kém |
| Phòng bị vang | Dội âm | Đưa micro gần, thêm vật mềm | Lọc ồn không phải công cụ phù hợp |
| Rè vỡ tiếng | Quá tải đầu vào | Giảm mức thu và thu lại | Không phải vấn đề tiếng ồn |

[Hướng dẫn của Audacity](https://manual.audacityteam.org/man/noise_reduction.html) nói hiệu ứng này không hợp với tiếng lách cách, tiếng bụp hay tiếng ồn thất thường như xe cộ, khán giả. Tài liệu cũng lưu ý kết quả có thể kém khi ồn quá to hoặc biến đổi, hay khi giọng nói không to hơn tiếng ồn bao nhiêu.

## Cách 1: Audacity

Theo hướng dẫn chính thức (chúng tôi không chạy Audacity khi viết bài này):

1. Mở một bản sao của tệp ghi.
2. Chọn đoạn **chỉ có tiếng ồn**, chẳng hạn khoảng lặng trước khi nói. Tài liệu yêu cầu ít nhất 2048 mẫu; dài hơn thì tốt hơn.
3. Vào **Effect > Noise Removal and Repair > Noise Reduction** rồi bấm **Get Noise Profile**.
4. Chọn phần âm thanh cần làm sạch và mở lại hiệu ứng.
5. Chỉnh, bấm **Preview** để nghe thử, rồi áp dụng.
6. Xuất ra tệp mới.

Có ba núm chính: mức giảm ồn theo dB, độ nhạy và độ làm mượt tần số. Tài liệu khuyên dùng giá trị thấp nhất mà vẫn cho kết quả chấp nhận được. Tùy chọn **Residue** phát phần sẽ bị loại bỏ. Nếu nghe thấy lời nói trong đó, bạn đang cắt vào giọng.

## Cách 2: FFmpeg

Với bản ghi hoặc tệp video:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` giữ nguyên phần hình, vì [stream copy](https://ffmpeg.org/ffmpeg.html) không giải mã hay mã hóa. Với tệp âm thanh, dùng `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

[Tài liệu bộ lọc](https://ffmpeg.org/ffmpeg-filters.html) mô tả `afftdn` như sau:

- `nr`: mức giảm tính bằng dB, mặc định 12, từ 0,01 đến 97.
- `nf`: ước lượng sàn nhiễu, mặc định -50, từ -80 đến -20.
- `tn`: bám theo sàn nhiễu thay đổi, mặc định tắt.
- `om`: chế độ đầu ra; `om=n` chỉ xuất phần nhiễu bị bỏ, tiện để nghe kiểm tra.

Bộ lọc `highpass` bỏ phần âm thanh dưới tần số cắt. Theo tài liệu, mặc định của nó là 3000 Hz, đủ làm hỏng giọng nói, nên hãy luôn tự đặt `f`. Mức 80 Hz ở đây là điểm khởi đầu thận trọng của chúng tôi; hãy nghe kỹ giọng trầm.

FFmpeg còn có `anlmdn` cho nhiễu dải rộng theo phương pháp non-local means, và `arnndn` khử ồn giọng nói bằng mạng nơ-ron. `arnndn` cần một tệp mô hình do bạn cung cấp; chỉ dùng tệp từ nguồn bạn tin cậy. Chúng tôi chưa thử cả hai.

## Kết quả khi chúng tôi chạy thử

Chúng tôi tạo tệp tổng hợp bằng FFmpeg 8.1.2: hai giây chỉ có nhiễu trắng, sau đó là âm đơn 300 Hz kèm cùng loại nhiễu. Âm đơn đóng vai giọng nói; nó không phải lời nói. Lưu đoạn sau thành `n.sh` trong thư mục trống rồi chạy `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

Lần chạy của chúng tôi in ra:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

Đó là mức RMS tính bằng dBFS; càng âm càng nhỏ.

| Thiết lập | Đoạn chỉ có nhiễu nhỏ đi | Đoạn âm đơn thay đổi |
| --- | --- | --- |
| Lọc thông cao 80 Hz | gần như không | gần như không |
| `afftdn`, sàn mặc định | khoảng 1 dB | gần như không |
| `nf=-40`, `nr=12` | khoảng 9 dB | dưới 0,1 dB |
| `nf=-40`, `nr=24` | khoảng 12 dB | dưới 0,1 dB |

Bài học rút ra: để sàn mặc định -50 thì bộ lọc gần như không làm được gì, vì nhiễu của chúng tôi ở khoảng -39. Cho bộ lọc biết đúng sàn nhiễu quan trọng hơn mọi thứ khác. Ngoài ra, tăng gấp đôi `nr` không đem lại hiệu quả gấp đôi. Âm đơn dễ giữ nguyên hơn giọng người rất nhiều, nên thử nghiệm này không cho biết giọng thật sau khi lọc sẽ tự nhiên đến đâu.

## Tự đo sàn nhiễu của bạn

Đoạn mã thư viện chuẩn sau tìm nửa giây nhỏ nhất và to nhất trong tệp WAV 16-bit, rồi gợi ý giá trị `nf` để bắt đầu.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

Chạy `python3 floor.py`. Mã tự tạo tín hiệu thử và in ra:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Với bản ghi của bạn, chuyển đổi bằng `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`, rồi chạy:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

Mã giả định tệp có ít nhất nửa giây không có tiếng nói. Nếu không có, "sàn nhiễu" thực ra là lời nói nhỏ và giá trị gợi ý sẽ quá cao. Tệp có đoạn im lặng tuyệt đối (im lặng kỹ thuật số) sẽ báo sàn nhiễu thấp một cách phi thực tế. Hãy coi con số là phỏng đoán ban đầu.

## Nghe lại thật khó tính

Đeo tai nghe và so cùng một đoạn mười giây trước và sau. Dấu hiệu đã quá tay:

- giọng nghe như dưới nước hoặc có âm kim loại;
- đuôi từ hay phụ âm nhẹ biến mất;
- nền phập phồng giữa các từ;
- khoảng lặng im bặt đến mức lộ rõ chỗ cắt.

Gặp những dấu hiệu này thì giảm mức lọc. Một chút tiếng xì đều đều thường dễ nghe hơn một giọng bị hỏng. Đó là quan điểm biên tập của chúng tôi.

## Phòng ngừa cho lần sau

Đưa micro lại gần miệng, tắt quạt nếu an toàn, đóng cửa sổ, thêm đồ vải mềm trong phòng, và thu vài giây tiếng phòng trống lúc bắt đầu. Khi ghi có micro bằng [Quay màn hình](/vi/apps/screen-recorder/) của chúng tôi, công cụ yêu cầu trình duyệt bật khử tiếng vọng và giảm ồn. Đó chỉ là yêu cầu: [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) cho biết giá trị `true` đơn thuần là mong muốn, và mức hỗ trợ còn hạn chế. Công cụ không làm sạch tệp có sẵn, và chưa công cụ trên trình duyệt nào của chúng tôi làm được việc đó.

## Lọc ồn đứng ở đâu trong quy trình

Lọc ồn trước, chỉnh âm lượng sau, vì tăng âm bản ghi cũng tăng luôn tiếng ồn. Xem [chuẩn hóa âm lượng](@guide:audio-loudness). Tiếp theo [làm phụ đề](@guide:srt-subtitles), và cuối cùng mới [nén video](@guide:compress-video). Với bản ghi cuộc họp, xem [AI ghi chép cuộc họp](@guide:ai-meeting-notes); về bộ công cụ rộng hơn, xem [công cụ AI làm video miễn phí](@guide:free-ai-video-tools) và [quy trình công cụ miễn phí](@res:free-workflow). [Kiểm tra video](/vi/apps/video-checker/) đo được độ lớn của kết quả, nhưng không đo tiếng ồn.

## Đi sâu hơn

**Vì sao mẫu nhiễu có ích.** Các cách dựa trên mẫu nhiễu ước lượng tiếng ồn phân bố ra sao theo từng tần số, rồi giảm những phần giống nó. Khi giọng và tiếng ồn dùng chung tần số, giảm cái này sẽ ảnh hưởng tới cái kia.

**Lấy mẫu ngay trong FFmpeg.** `afftdn` có lệnh `sample_noise` để bắt đầu và dừng học mẫu nhiễu từ đầu vào; tài liệu minh họa bằng `asendcmd`. Chúng tôi không dùng ở bài này.

**Stereo.** Nếu mỗi kênh ồn khác nhau, hãy kiểm tra cả hai. Đoạn mã chỉ đọc kênh đầu.

## Câu hỏi thường gặp

### Có xóa sạch hoàn toàn tiếng ồn được không?

Thường là không, nếu không muốn làm hỏng phần âm cần giữ. Hãy nhắm tới mức người nghe không còn để ý.

### Có nên lọc ồn trước khi chép lời tự động?

Hãy thử cả hai rồi so văn bản. Chúng tôi chưa đo xem nó có giúp không.

### Tách nhạc nền khỏi giọng được không?

Đó là bài toán tách nguồn âm, khác với các cách trong bài.

### Cách này có làm giảm chất lượng hình không?

Không, khi dùng `-c:v copy`. Phần tiếng bị mã hóa lại, nên hãy giữ tệp gốc.

### Gửi bản ghi lên dịch vụ lọc online có an toàn không?

Hãy xem ai xử lý, họ lưu gì, và xin phép người có mặt trong bản ghi. Hai cách trên chạy ngay trên máy bạn.
