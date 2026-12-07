---
id: audio-loudness
title: ความดังเสียงวิดีโอ (LUFS) และวิธีปรับให้ได้มาตรฐานฟรี
seo_title: ปรับความดังเสียงวิดีโอ (LUFS) ฟรี
description: LUFS คืออะไร เป้าหมายใดมีการเผยแพร่จริง และวิธีวัดกับปรับระดับเสียงวิดีโอของคุณให้ได้มาตรฐานฟรีด้วย FFmpeg หรือ Audacity แบบทีละขั้นตอน
order: 212
category: workflows
tags: LUFS|เสียง|วิดีโอ
tagkeys: loudness|audio|video
flow: วัด>เลือกเป้าหมาย>ตรวจ peak>ปรับระดับ>วัดซ้ำ
glance: ค่าใช้จ่าย=เครื่องมือฟรี|หน่วย=LUFS (integrated)|สิ่งที่ต้องดู=true peak และ sample rate
anchors: ปรับความดังเสียง|LUFS คืออะไร|ffmpeg loudnorm สองรอบ|เสียงวิดีโอเบาเกินไป
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: ผู้เริ่มต้น
value: ตัววัดความดังและตัววางแผน gain ที่ใช้แค่ไลบรารีมาตรฐานและทดสอบแล้ว พร้อมการรัน FFmpeg สองรอบที่เราวัดผลจริง รวมกรณีที่มันเปลี่ยนโหมดหรือ sample rate แบบเงียบ ๆ
format: experiment
opening: number-from-a-source
date: 2027-02-02
publish_at: 2027-02-02T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify ระบุว่าเล่นเพลงกลับที่ [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/) ส่วน Apple แนะนำให้ผู้ทำพอดแคสต์รักษาระดับไว้ [ประมาณ -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements) ถ้าจะปรับความดังวิดีโอของคุณเองฟรี ให้วัด integrated loudness เลือกเป้าหมายที่ปลายทางเผยแพร่ไว้จริง รันฟิลเตอร์ `loudnorm` ของ FFmpeg สองรอบ (หรือใช้ Loudness Normalization ใน Audacity) ไม่แตะต้องภาพ แล้ววัดผลลัพธ์อีกครั้ง

## LUFS แบบภาษาง่าย ๆ

LUFS ย่อมาจาก "loudness units relative to full scale" หมายถึงหน่วยความดังเทียบกับระดับเต็มสเกล เป็นตัวเลขบอกว่าทั้งรายการ**ฟังดู**ดังแค่ไหน ไม่ใช่ว่ารูปคลื่นสูงแค่ไหน ในไฟล์ปกติค่าทั้งหมดเป็นลบ และยิ่งใกล้ศูนย์ยิ่งดัง คือ -14 ดังกว่า -23 ส่วน LKFS คือหน่วยเดียวกันในอีกชื่อหนึ่ง

วิธีวัดกำหนดไว้ใน [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770) ฉบับที่ระบุว่ามีผลบังคับใช้ตอนที่เราตรวจคือ BS.1770-5 สรุปสั้น ๆ คือ สัญญาณถูกกรองให้คล้ายกับการได้ยินของเรา หาค่าเฉลี่ยเป็นบล็อกสั้น ๆ และตัดบล็อกที่เบามากทิ้ง เพื่อไม่ให้ช่วงเว้นวรรคดึงตัวเลขลง

มีสามตัวเลขที่สับสนกันง่าย

- **Integrated loudness (LUFS):** ทั้งไฟล์สรุปเป็นค่าเดียว เป้าหมายต่าง ๆ หมายถึงค่านี้
- **True peak (dBTP):** ระดับสูงสุดของรูปคลื่นที่สร้างขึ้นใหม่ รวมสิ่งที่เกิดระหว่างตัวอย่างสัญญาณ
- **Sample peak (dBFS):** ตัวอย่างสัญญาณที่เก็บไว้ซึ่งสูงสุด อาจต่ำกว่า true peak

## ควรใช้เป้าหมายไหน

ใช้ตัวเลขที่ปลายทางซึ่งรับไฟล์เผยแพร่ไว้ ต่อไปนี้คือค่าที่เรายืนยันได้จากหน้าทางการเมื่อ 2026-12-05

| ผู้เผยแพร่ | ใช้กับ | ความดัง | Peak |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | รายการกระจายเสียง | -23.0 LUFS | -1 dBTP ในขั้นผลิต |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | เสียงพอดแคสต์ | ราว -16 LKFS, ±1 dB | true peak ไม่เกิน -1 dB FS |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | มาสเตอร์เพลงและการเล่นกลับ | -14 LUFS | true peak ต่ำกว่า -1 dB และ -2 ถ้าดังกว่า -14 |

**แล้ว YouTube, TikTok หรือ Reels ล่ะ** เราไม่ให้ตัวเลข [หน้าการเข้ารหัสสำหรับอัปโหลดของ YouTube](https://support.google.com/youtube/answer/1722171) ที่เราตรวจระบุ codec เสียง ช่องสัญญาณ sample rate และ bitrate แต่ไม่มีเป้าหมายความดัง ตัวเลขที่บล็อกต่าง ๆ พูดซ้ำกันสำหรับแพลตฟอร์มเหล่านี้ไม่ใช่สิ่งที่เราตรวจยืนยันได้

ถ้าลูกค้าหรือแพลตฟอร์มให้เป้าหมายเป็นลายลักษณ์อักษร ให้ใช้ค่านั้น ถ้าไม่มีใครให้ ให้เลือกค่าเดียว ใช้กับวิดีโอทุกชิ้นของคุณ แล้วฟังเทียบกับวิดีโอที่คุณคิดว่าฟังสบาย นั่นเป็นสไตล์ประจำของคุณ ไม่ใช่กฎ

## วัดก่อนแก้ไขอะไร

ทางที่เร็วที่สุดไม่ต้องติดตั้งอะไร [Video Checker](/th/apps/video-checker/) ของเราอ่านไฟล์วิดีโอหรือเสียงในเบราว์เซอร์ของคุณโดยไม่อัปโหลด แล้วแสดง integrated loudness และ sample peak ควรรู้ข้อจำกัดของมันดังนี้

- วัดอย่างเดียว ไม่เปลี่ยนไฟล์ของคุณ
- ช่องเป้าหมายเริ่มที่ -14 ในฐานะค่าอ้างอิงที่พบบ่อย ไม่ใช่กฎ ให้พิมพ์ค่าของคุณเอง
- รายงาน **sample peak** ไม่ใช่ true peak
- วัดเสียงได้ไม่เกิน 15 นาทีและ 500 MB เท่านั้น หลังจากเบราว์เซอร์ resample เป็น 48 kHz แล้ว

ถ้าติดตั้ง FFmpeg แล้ว คำสั่งนี้จะพิมพ์ตัวเลขที่ต้องใช้ในขั้นต่อไป และไม่เขียนไฟล์ใด ๆ

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

ค่า -16 ในที่นี้เป็นเพียงตัวอย่างเป้าหมาย ให้แทนด้วยของคุณ ท้ายล็อกคุณจะได้ `input_i`, `input_tp`, `input_lra`, `input_thresh` และ `target_offset`

## ปรับระดับด้วย FFmpeg สองรอบ

[เอกสารของ loudnorm](https://ffmpeg.org/ffmpeg-filters.html) อธิบายการใช้ทั้งแบบรอบเดียวและสองรอบ สำหรับไฟล์ที่ทำเสร็จแล้ว ให้ใช้สองรอบ โดยป้อนค่าที่วัดได้กลับเข้าไป

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

ใช้ตัวเลขที่ **คุณ** วัดได้ ไม่ใช่ตัวเลขเหล่านี้ `-c:v copy` [คัดลอกสตรีมวิดีโอ](https://ffmpeg.org/ffmpeg.html) โดยไม่เข้ารหัสใหม่ จึงประมวลผลเฉพาะเสียง `TP=-1.5` เผื่อที่ว่างมากกว่า -1 เล็กน้อย ระยะเผื่อนี้เป็นการเลือกของเรา ถ้าคุณพิมพ์คำสั่งใน zsh พร้อมตัวแปร shell ให้เขียน `${VAR}` ภายในเครื่องหมายคำพูด เพราะ `$VAR:l` มีความหมายพิเศษใน zsh

### สิ่งที่เกิดขึ้นเมื่อเรารัน

เราสร้างวิดีโอทดสอบยาว 40 วินาที มีโทนสังเคราะห์ 997 Hz ที่เปลี่ยนระดับทุก 10 วินาที และใช้ FFmpeg 8.1.2 คำสั่งนี้สร้างไฟล์ดังกล่าว คุณจึงทดสอบซ้ำได้

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

มันเป็นโทนเสียง ไม่ใช่เสียงพูด จึงให้ถือผลลัพธ์เป็นการสาธิตพฤติกรรม เราวัดแต่ละไฟล์ด้วยคำสั่งวัดข้างต้น (`input_i` และ `input_tp`) และรันรอบที่สองหนึ่งครั้งต่อเป้าหมาย โดยเปลี่ยนเฉพาะ `I=` FFmpeg เวอร์ชันอื่นอาจให้ตัวเลขต่างไปเล็กน้อย

| การรัน | โหมดที่รายงาน | ความดังเมื่อวัดซ้ำ | true peak เมื่อวัดซ้ำ |
| --- | --- | --- | --- |
| ก่อนปรับ | ไม่มี | -21.57 LUFS | -17.88 dBTP |
| เป้าหมาย -16 | Linear | -15.97 LUFS | -12.31 dBTP |
| เป้าหมาย -5 (ตั้งใจให้สุดโต่ง) | Dynamic | -5.24 LUFS | -1.50 dBTP |

ได้บทเรียนสองข้อ ข้อแรก ให้อ่านบรรทัด "Normalization Type" เอกสารระบุว่าโหมด linear ต้องมีค่าที่วัดได้ครบทั้งสี่ มีเป้าหมาย loudness range ไม่ต่ำกว่าของต้นฉบับ และมี gain ที่ไม่ดัน true peak เกินขีดจำกัดของคุณ มิฉะนั้นจะถอยกลับไปใช้โหมด **dynamic** ซึ่งเปลี่ยนระดับไปตามเวลา

ข้อสอง โหมด dynamic ไม่ได้ลงตรงเป้าหมายสุดโต่งพอดี ผลลัพธ์วัดได้ -5.24 LUFS สำหรับเป้าหมาย -5 โดย true peak อยู่ที่ขีด -1.5 จงวัดไฟล์ผลลัพธ์เสมอ

เรายังลองรันรอบเดียวที่ -16 โดยไม่ใส่ `-ar 48000` เสียงผลลัพธ์ออกมาเป็น **96000 Hz** เอกสารอธิบายว่าโหมด dynamic จะ upsample เป็น 192 kHz เพื่อตรวจ true peak และบอกให้คุณกำหนดอัตราผลลัพธ์อย่างชัดเจน

## ปรับระดับด้วย Audacity แทน

ถ้าคุณชอบกดปุ่มและทำงานกับไฟล์เสียง [คู่มือ Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) ระบุว่าคำสั่งอยู่ที่ **Effect > Volume and Compression > Loudness Normalization** ให้เลือก perceived loudness แล้วพิมพ์เป้าหมายของคุณ ค่าเริ่มต้นคือ -23 LUFS

สังเกตตัวเลือก "dual mono" ซึ่งเปิดอยู่เป็นค่าเริ่มต้นและเปลี่ยนวิธีวัดแทร็ก mono ตัววัดอื่นจึงอาจต่างไปราว 3 LU เราไม่ได้รัน Audacity สำหรับคู่มือนี้ ย่อหน้านี้อ้างตามคู่มือของโปรแกรม จากนั้นนำเสียงที่ส่งออกกลับเข้าวิดีโอด้วยโปรแกรมตัดต่อของคุณ

## ตรวจการคำนวณด้วย Python

สคริปต์นี้ต้องการแค่ไลบรารีมาตรฐาน ไม่ต้องใช้ FFmpeg สคริปต์วัดที่ 48 kHz แล้วถามว่า ถ้าเพียงเร่งเสียงให้ถึงเป้าหมาย ค่า peak ยังอยู่ในขอบเขตหรือไม่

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

บันทึกเป็น `loudness.py` แล้วรัน `python3 loudness.py` การรันของเราพิมพ์ออกมาว่า

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

สัญญาณทั้งสองดังเท่ากัน แต่อันหนึ่งจะเร่งเฉย ๆ ไม่ได้ เพราะเสียงคลิกเพียงครั้งเดียวอยู่ใกล้ระดับเต็มสเกลอยู่แล้ว gain ได้จากการลบ (เป้าหมายลบค่าที่วัดได้) และทุก peak ขยับไปด้วยปริมาณเท่ากัน เมื่อไม่พอดี คุณต้องซ่อมเสียงคลิก จำกัด peak หรือยอมรับเป้าหมายที่ต่ำลง

ถ้าจะวัดไฟล์ของคุณเอง ให้ส่งออกเป็น WAV 48 kHz 16 บิต (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`) แล้วเรียก `lufs(read_wav("a.wav"))` กับไฟล์ทดสอบข้างต้น สคริปต์นี้ให้ -21.44 LUFS และฟิลเตอร์ `ebur128` ของ FFmpeg รายงาน -21.4 สำหรับต้นฉบับ AAC ไฟล์ที่เงียบสนิทจะทำให้ `lufs` คืนค่า `None` และ Python ล้วนจะช้าเมื่อไฟล์ยาว

## แก้ปัญหาที่การปรับความดังช่วยไม่ได้

- **ดนตรีกลบเสียงพูด** ค่า gain เดียวขยับทั้งสองไปพร้อมกัน ให้ลดดนตรีในโปรแกรมตัดต่อก่อน
- **ผู้พูดคนหนึ่งเบากว่ามาก** ปรับช่วงหรือแทร็กนั้นก่อนปรับทั้งไฟล์
- **เสียงรบกวนดังขึ้นด้วย** การเร่งเสียงบันทึกที่เบาจะเร่งเสียงซ่าในปริมาณเท่ากัน
- **การบันทึกที่เสียงแตก** ความเพี้ยนที่อยู่ในไฟล์แล้วจะยังอยู่

## เครื่องมืออื่นของเราเข้ามาตรงไหน

[Script to Video Studio](/th/apps/script-to-video-studio/) ปรับระดับเสียงบรรยาย AI ที่สร้างขึ้นด้วยค่า **RMS** (เป้าหมาย -16 dBFS และคุม peak ไว้ที่ -1 dBFS หรือต่ำกว่า) RMS ไม่ใช่ LUFS ถ้าคุณมีข้อกำหนดเรื่องความดัง ให้วัดวิดีโอที่ส่งออกแล้ว [Vertical Clipper](/th/apps/vertical-clipper/) ไม่มีตัวปรับระดับเสียง ให้ตั้งระดับของต้นฉบับก่อน แล้วค่อยดูเรื่องการแปลงวิดีโอแนวนอนเป็นแนวตั้ง

สำหรับขั้นตอนที่เหลือ อ่าน [เครื่องมือ AI ทำวิดีโอฟรี](@guide:free-ai-video-tools) [AI สำหรับ YouTuber](@guide:ai-for-youtube-creators) [วิธีทำซับ SRT](@guide:srt-subtitles) และ [เช็กลิสต์เวิร์กโฟลว์ AI ฟรี](@res:free-workflow) ของเรา ถ้าวิดีโอของคุณใช้เสียง AI ด้วย ดู [การเปิดเผยเนื้อหา AI ของเรา](@page:ai) ว่าเราติดป้ายเนื้อหาของเราเองอย่างไร

## เจาะลึก

**Gating** ตัววัดใช้บล็อกยาว 400 ms ซ้อนกัน 75% บล็อกที่อยู่ที่ -70 LKFS หรือต่ำกว่าจะถูกตัด จากนั้นตัดบล็อกที่ต่ำกว่าค่าเฉลี่ยของส่วนที่เหลือเกิน 10 LU นี่คือเหตุที่การตรวจข้อสุดท้ายในสคริปต์ซึ่งต่อความเงียบเข้าไป แทบไม่ทำให้ผลขยับ

**ช่องสัญญาณ** สัญญาณ mono เดียวกันบนสองช่องจะวัดได้สูงกว่าบนช่องเดียวราว 3 LU ให้ตัดสินใจก่อนว่ากำลังวัดแบบไหน แล้วจึงเปรียบเทียบเครื่องมือ

**Loudness range** LRA บอกว่าความดังแปรผันมากเพียงใด ในการทดสอบของเรา โทนคงที่ซึ่งวัด LRA ได้ 0.00 ยังคงอยู่ในโหมด dynamic แม้เป้าหมายเป็น -16 ใส่ค่าที่วัดได้ครบและตั้ง `linear=true` แล้ว เราสร้างไฟล์นั้นด้วย `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav` ถ้าคุณพบแบบนี้ อย่าเหมาเอาว่าเป็นโหมด linear ให้อ่านสรุปผล

**การปรับความดังตอนเล่นกลับไม่ใช่การปรับของคุณ** Spotify ระบุว่าใช้ gain ระหว่างเล่นกลับ และอาจจำกัดว่าจะเร่งเพลงที่เบาได้แค่ไหนเพราะเรื่อง headroom บริการอื่นอาจมีพฤติกรรมต่างกัน และเราไม่อ้างอะไรเกี่ยวกับบริการที่เราไม่ได้ตรวจ

**ข้อจำกัดของสคริปต์** รองรับหนึ่งหรือสองช่อง ใช้ค่าสัมประสิทธิ์ 48 kHz เท่านั้น วัดแค่ sample peak และยังไม่ได้รับรองกับสัญญาณทดสอบทางการนอกเหนือจาก assertion ที่แสดงไว้

## คำถามที่พบบ่อย

### ยิ่งดังยิ่งดีเสมอไหม

ไม่ ถ้าบริการลดเสียงไฟล์ที่ดังลง ความดังส่วนเกินก็ไม่ได้อะไรเพิ่ม และการใช้ limiter หนัก ๆ อาจทำให้คุณภาพเสีย

### การปรับตาม peak เหมือนกันไหม

ไม่เหมือน มันขยายตามค่า peak สูงสุด สองไฟล์ที่ peak เท่ากันอาจฟังดังต่างกันมาก

### การปรับความดังทำให้คุณภาพวิดีโอลดลงไหม

เมื่อใช้ `-c:v copy` ภาพไม่ถูกเข้ารหัสใหม่ แต่เสียงถูกเข้ารหัสใหม่เป็น AAC ในคำสั่งของเรา จึงควรเก็บต้นฉบับไว้

### ทำบนโทรศัพท์ได้ไหม

คุณวัดได้ด้วย Video Checker ในเบราว์เซอร์มือถือ ถ้าเบราว์เซอร์ถอดรหัสไฟล์ของคุณได้ ส่วนวิธี FFmpeg ข้างต้นใช้บนคอมพิวเตอร์

### ทำไมตัววัดสองตัวให้ค่าไม่ตรงกัน

ตรวจว่าแต่ละตัวอ่านไฟล์ไหน วัด true peak หรือ sample peak มีการ resample หรือไม่ และจัดการเสียง mono อย่างไร
