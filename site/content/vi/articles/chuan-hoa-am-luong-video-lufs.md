---
id: audio-loudness
title: Chuẩn hóa âm lượng video theo LUFS, miễn phí
seo_title: Chuẩn hóa âm lượng video theo LUFS miễn phí
description: LUFS là gì, mức nào được công bố chính thức, và cách đo rồi chuẩn hóa âm thanh video miễn phí bằng FFmpeg hoặc Audacity, kèm mã Python.
order: 212
category: workflows
tags: LUFS|âm lượng|video
tagkeys: loudness|audio|video
flow: Đo>Chọn mức>Soát đỉnh>Chuẩn hóa>Đo lại
glance: Chi phí=công cụ miễn phí|Đơn vị=LUFS tích hợp|Để ý=true peak và tần số lấy mẫu
anchors: chuẩn hóa âm lượng video|LUFS là gì|ffmpeg loudnorm|video tiếng quá nhỏ
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Cơ bản
value: Đoạn mã đo độ lớn và tính mức khuếch đại chỉ dùng thư viện chuẩn, đã chạy thử, kèm số đo thật từ phép thử FFmpeg hai lượt, kể cả lúc bộ lọc tự đổi chế độ hoặc tần số lấy mẫu.
format: experiment
opening: number-from-a-source
date: 2027-01-29
publish_at: 2027-01-29T01:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Spotify cho biết họ phát nhạc ở mức [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/), còn Apple đề nghị người làm podcast giữ [khoảng -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). Muốn tự chuẩn hóa âm thanh video miễn phí, bạn làm thế này: đo độ lớn tích hợp, chọn đúng mức mà nơi nhận tệp thật sự công bố, chạy bộ lọc `loudnorm` của FFmpeg hai lượt (hoặc dùng Loudness Normalization trong Audacity), giữ nguyên phần hình, rồi đo lại.

## LUFS nói cho dễ hiểu

LUFS là viết tắt của "đơn vị độ lớn so với mức tối đa". Con số này cho biết cả chương trình **nghe** to đến đâu, chứ không phải sóng âm cao đến đâu. Với tệp bình thường, giá trị luôn âm, càng gần 0 càng to: -14 to hơn -23. LKFS là cùng một đơn vị, chỉ khác tên.

Cách đo được định nghĩa trong [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770); lúc chúng tôi kiểm tra, bản đang có hiệu lực là BS.1770-5. Nói ngắn gọn: tín hiệu được lọc cho giống cách tai người cảm nhận, lấy trung bình theo từng khối ngắn, rồi bỏ các khối quá nhỏ để những quãng nghỉ không kéo con số xuống.

Ba con số rất dễ nhầm:

- **Độ lớn tích hợp (LUFS):** một giá trị duy nhất cho cả tệp. Các mức mục tiêu đều nói về con số này.
- **True peak (dBTP):** đỉnh cao nhất của sóng được tái tạo, kể cả phần nằm giữa các mẫu.
- **Đỉnh mẫu (dBFS):** mẫu cao nhất được lưu trong tệp. Con số này có thể thấp hơn true peak.

## Nên chọn mức nào?

Hãy dùng con số do nơi nhận tệp công bố. Dưới đây là những mức chúng tôi xác nhận được trên trang chính thức ngày 2026-12-05:

| Bên công bố | Áp dụng cho | Độ lớn | Đỉnh |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Chương trình phát sóng | -23,0 LUFS | -1 dBTP khi sản xuất |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Âm thanh podcast | khoảng -16 LKFS, ±1 dB | true peak không quá -1 dB FS |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Bản master nhạc và khi phát | -14 LUFS | dưới -1 dB true peak; -2 nếu to hơn -14 |

**Còn YouTube, TikTok, Reels?** Chúng tôi không đưa số. [Trang thông số tải lên của YouTube](https://support.google.com/youtube/answer/1722171) mà chúng tôi kiểm tra có ghi codec, số kênh, tần số lấy mẫu và bitrate âm thanh, nhưng không ghi mức độ lớn mục tiêu. Còn những con số được truyền tay trên các blog cho mấy nền tảng này thì chúng tôi không kiểm chứng được. Nếu khách hàng hay nền tảng đưa yêu cầu bằng văn bản, hãy làm theo yêu cầu đó. Nếu không ai đưa, hãy tự chọn một mức, dùng chung cho mọi video, rồi nghe so sánh với những video bạn thấy nghe dễ chịu. Đó là quy ước riêng của kênh bạn, không phải luật.

## Đo trước khi sửa

Cách nhanh nhất không cần cài đặt gì. [Công cụ kiểm tra video](/vi/apps/video-checker/) đọc tệp video hoặc âm thanh ngay trong trình duyệt, không tải tệp lên, rồi hiện độ lớn tích hợp và đỉnh mẫu. Bạn nên biết giới hạn của nó:

- chỉ đo, không sửa tệp;
- ô mục tiêu để sẵn -14 vì đây là mức tham chiếu phổ biến, không phải quy định, nên hãy nhập mức của bạn;
- báo **đỉnh mẫu**, không phải true peak;
- chỉ đo âm thanh tối đa 15 phút và 500 MB, sau khi trình duyệt đổi về 48 kHz.

Nếu máy đã cài FFmpeg, lệnh sau in ra các số cần cho bước tiếp theo và không ghi ra tệp nào:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Ở đây -16 chỉ là mức ví dụ, hãy thay bằng mức của bạn. Cuối phần nhật ký sẽ có `input_i`, `input_tp`, `input_lra`, `input_thresh` và `target_offset`.

## Chuẩn hóa bằng FFmpeg hai lượt

[Tài liệu loudnorm](https://ffmpeg.org/ffmpeg-filters.html) mô tả cả cách chạy một lượt và hai lượt. Với tệp đã dựng xong, nên chạy hai lượt: lấy các số vừa đo đưa ngược vào lệnh.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Hãy dùng số đo **của bạn**, đừng chép số ở trên. `-c:v copy` [chép nguyên luồng hình](https://ffmpeg.org/ffmpeg.html), không mã hóa lại, nên chỉ phần tiếng bị xử lý. `TP=-1.5` chừa khoảng trống nhiều hơn một chút so với -1; đó là lựa chọn của chúng tôi. Nếu gõ lệnh này trong zsh với biến shell, hãy viết `${VAR}` bên trong ngoặc kép, vì trong zsh `$VAR:l` mang nghĩa đặc biệt.

### Kết quả khi chúng tôi chạy thử

Chúng tôi tạo một video thử dài 40 giây với âm tổng hợp 997 Hz, cứ 10 giây đổi mức to nhỏ một lần, và dùng FFmpeg 8.1.2. Lệnh dưới đây tạo ra tệp thử đó để bạn tự làm lại:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

Đây là âm thử chứ không phải giọng nói, nên hãy coi kết quả là minh họa cách bộ lọc hoạt động. Chúng tôi đo từng tệp bằng lệnh đo ở trên (`input_i` và `input_tp`), và chạy lượt hai một lần cho mỗi mục tiêu, chỉ đổi `I=`. Phiên bản FFmpeg khác có thể cho số hơi khác.

| Lượt | Chế độ được báo | Độ lớn đo lại | True peak đo lại |
| --- | --- | --- | --- |
| Trước khi sửa | không có | -21,57 LUFS | -17,88 dBTP |
| Mục tiêu -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Mục tiêu -5 (cố ý đặt quá cao) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Có hai bài học. Thứ nhất, hãy đọc dòng "Normalization Type". Theo tài liệu, chế độ tuyến tính (linear) cần đủ bốn số đo, dải độ lớn mục tiêu không được thấp hơn của tệp gốc, và mức tăng không được đẩy true peak vượt giới hạn. Thiếu một điều kiện, bộ lọc chuyển sang chế độ **động** (dynamic), tức là thay đổi âm lượng theo thời gian. Thứ hai, với mục tiêu quá cao, chế độ động không đạt đúng con số: đầu ra đo được -5,24 LUFS so với mục tiêu -5, còn true peak nằm sát giới hạn -1,5. Vì vậy hãy luôn đo lại tệp kết quả.

Chúng tôi cũng thử chạy một lượt với mục tiêu -16 mà không có `-ar 48000`: âm thanh đầu ra bị đổi thành **96000 Hz**. Tài liệu giải thích rằng chế độ động nâng tần số lấy mẫu lên 192 kHz để dò true peak, và khuyên bạn đặt rõ tần số đầu ra.

## Chuẩn hóa bằng Audacity

Nếu bạn thích bấm nút hơn và đang làm với tệp âm thanh, [hướng dẫn Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) đặt chức năng này ở **Effect > Volume and Compression > Loudness Normalization**. Chọn perceived loudness rồi nhập mức mục tiêu; mặc định là -23 LUFS. Lưu ý tùy chọn "dual mono": nó được bật sẵn và làm thay đổi cách đo track mono, nên một công cụ đo khác có thể lệch khoảng 3 LU. Chúng tôi không chạy Audacity khi viết bài này; đoạn trên dựa theo tài liệu. Xuất âm thanh xong, bạn ghép nó lại vào video bằng phần mềm dựng.

## Kiểm tra phép tính bằng Python

Đoạn mã dưới đây chỉ dùng thư viện chuẩn, không cần FFmpeg. Nó đo độ lớn theo cách tính cho tần số 48 kHz, rồi trả lời câu hỏi: nếu chỉ vặn to cho đạt mục tiêu thì các đỉnh có còn nằm dưới giới hạn không?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Lưu thành `loudness.py` rồi chạy `python3 loudness.py`. Khi chúng tôi chạy, kết quả in ra là:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

Hai tín hiệu nghe to như nhau, nhưng tín hiệu thứ hai không thể chỉ đơn giản vặn to lên: một tiếng "tách" trong đó đã nằm sát mức tối đa. Mức khuếch đại chỉ là phép trừ (mục tiêu trừ số đo), và mọi đỉnh đều tăng đúng bằng lượng đó. Khi đỉnh vượt giới hạn, bạn phải sửa tiếng tách, dùng bộ hạn chế đỉnh (limiter), hoặc chấp nhận mục tiêu thấp hơn.

Muốn đo tệp của bạn, hãy xuất ra WAV 48 kHz 16 bit (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), rồi gọi `lufs(read_wav("a.wav"))`. Với tệp thử ở trên, đoạn mã cho -21,44 LUFS, còn bộ lọc `ebur128` của FFmpeg báo -21,4 với bản gốc AAC. Nếu tệp im lặng hoàn toàn, `lufs` trả về `None`. Python thuần chạy khá chậm với tệp dài.

## Những lỗi chuẩn hóa không chữa được

- **Nhạc lấn át giọng nói.** Một mức khuếch đại đẩy cả hai lên cùng lúc. Hãy giảm nhạc trong phần mềm dựng trước.
- **Một người nói nhỏ hẳn.** Chỉnh đoạn hoặc track đó trước khi chuẩn hóa toàn bài.
- **Tiếng ồn cũng to theo.** Vặn to một bản thu nhỏ thì tiếng xì nền cũng tăng đúng bằng chừng ấy.
- **Bản thu bị vỡ tiếng.** Tiếng méo đã nằm sẵn trong tệp thì chuẩn hóa xong vẫn còn.

## Các công cụ khác của chúng tôi dùng vào đâu

[Xưởng làm video từ kịch bản](/vi/apps/script-to-video-studio/) cân mức giọng đọc AI do nó tạo ra theo **RMS** (mục tiêu -16 dBFS, đỉnh không quá -1 dBFS). RMS không phải LUFS, nên nếu có yêu cầu về độ lớn, hãy đo video sau khi xuất. [Công cụ cắt video dọc](/vi/apps/vertical-clipper/) không có nút chỉnh âm lượng; hãy chỉnh mức của tệp gốc trước, rồi xem [chuyển video ngang sang dọc](@guide:vertical-video).

Với các khâu còn lại, hãy đọc [AI làm video miễn phí](@guide:free-ai-video-tools), [AI cho người làm YouTube](@guide:ai-for-youtube-creators), [tạo phụ đề SRT](@guide:srt-subtitles) và [checklist quy trình AI miễn phí](@res:free-workflow). Nếu video có giọng AI, xem [cách chúng tôi công khai nội dung AI](@page:ai) để biết chúng tôi ghi nhãn nội dung của mình thế nào.

## Đi sâu hơn

**Ngưỡng loại khối (gating).** Bộ đo dùng các khối 400 ms chồng lên nhau 75%. Khối từ -70 LKFS trở xuống bị loại, sau đó loại tiếp các khối thấp hơn mức trung bình còn lại quá 10 LU. Vì thế phép kiểm tra cuối cùng trong mã, vốn nối thêm khoảng lặng, gần như không làm đổi kết quả.

**Số kênh.** Cùng một tín hiệu mono, đặt trên hai kênh sẽ đo cao hơn đặt trên một kênh khoảng 3 LU. Hãy xác định rõ mình đang đo kiểu nào trước khi so hai công cụ.

**Dải độ lớn.** LRA cho biết độ lớn dao động nhiều hay ít. Trong phép thử của chúng tôi, một âm đều có LRA đo được 0,00 vẫn chạy ở chế độ động dù mục tiêu chỉ là -16, đã đưa đủ số đo và có `linear=true`. Chúng tôi tạo âm này bằng `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Gặp trường hợp này, đừng mặc định là chế độ tuyến tính, hãy đọc bản tóm tắt.

**Nền tảng tự chuẩn hóa khi phát không thay được việc của bạn.** Spotify cho biết họ tăng giảm âm lượng lúc phát, và có thể không nâng hết một bài nhỏ lên vì vướng khoảng trống đỉnh (headroom). Dịch vụ khác có thể làm khác; chúng tôi không khẳng định gì về những nơi chưa kiểm tra.

**Giới hạn của đoạn mã.** Nó chỉ xử lý một hoặc hai kênh, chỉ có hệ số cho 48 kHz, chỉ tính đỉnh mẫu, và chưa được kiểm định với bộ tín hiệu thử chính thức, ngoài các phép kiểm tra ghi trong mã.

## Câu hỏi thường gặp

### Càng to càng tốt?

Không. Nếu dịch vụ tự giảm âm lượng tệp quá to thì phần to thêm chẳng được gì, còn ép đỉnh mạnh có thể làm giảm chất lượng.

### Chuẩn hóa theo đỉnh có giống không?

Không. Cách đó chỉnh âm lượng dựa trên đỉnh cao nhất. Hai tệp có cùng đỉnh vẫn có thể nghe to nhỏ rất khác nhau.

### Chuẩn hóa có làm giảm chất lượng hình không?

Với `-c:v copy` thì hình không bị mã hóa lại. Còn phần tiếng trong lệnh của chúng tôi được mã hóa lại sang AAC, nên hãy giữ tệp gốc.

### Làm trên điện thoại được không?

Bạn đo được bằng công cụ kiểm tra video trên trình duyệt điện thoại, nếu trình duyệt giải mã được tệp. Cách dùng FFmpeg ở trên thì dành cho máy tính.

### Sao hai công cụ đo ra khác nhau?

Hãy kiểm tra xem mỗi bên đọc tệp nào, đo true peak hay đỉnh mẫu, có đổi tần số lấy mẫu không, và xử lý tín hiệu mono ra sao.
