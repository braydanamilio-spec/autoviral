---
id: denoise-audio
title: วิธีลบเสียงรบกวนพื้นหลังออกจากไฟล์บันทึกเสียง ฟรี
seo_title: ลบเสียงรบกวนพื้นหลังจากไฟล์เสียง ฟรี
description: ลบเสียงซ่า เสียงฮัม และเสียงห้องฟรีด้วย Audacity หรือ FFmpeg วัดว่าอะไรเปลี่ยนไป และรู้ว่าเสียงรบกวนแบบไหนลบให้สะอาดไม่ได้
order: 217
category: workflows
tags: การลดเสียงรบกวน|เสียง|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: เก็บต้นฉบับ>ระบุชนิดเสียงรบกวน>เก็บตัวอย่าง>ลดอย่างเบามือ>ฟัง>ส่งออก
glance: ค่าใช้จ่าย=ฟรี|เครื่องมือ=Audacity หรือ FFmpeg|ระวัง=เสียงพูดเหมือนอยู่ในน้ำหรือกลวง
anchors: ลบเสียงรบกวนจากไฟล์เสียง|ลดเสียงรบกวนฟรี|ffmpeg afftdn|audacity noise profile
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: ผู้เริ่มต้น
value: ตารางอาการ ผลการรัน afftdn ที่วัดจริงซึ่งแสดงว่าทำไมค่า noise floor จึงสำคัญ และเครื่องวัด noise floor ที่เขียนด้วย stdlib
format: troubleshooting
opening: definition-contrast
date: 2027-02-09
publish_at: 2027-02-09T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

การลดเสียงรบกวนคือการลดเสียงที่ไม่ต้องการซึ่งอยู่ **เบื้องหลัง** เสียงที่ต้องการ ไม่เหมือนกับการซ่อมเสียงพูดที่บิดเพี้ยน ถูกคลิป หรืออยู่ไกลไมโครโฟน วิธีลบเสียงรบกวนที่คงที่แบบฟรีคือ ใน Audacity ให้เลือกช่วงที่มีแต่เสียงรบกวน เก็บโปรไฟล์ของมัน แล้วใช้ Noise Reduction กับทั้งแทร็ก หรือรันฟิลเตอร์ `afftdn` ของ FFmpeg เริ่มอย่างเบามือ ฟัง และเก็บต้นฉบับไว้

## ระบุชนิดของเสียงรบกวนก่อน

| สิ่งที่ได้ยิน | ชนิด | ลองทำอะไร | ผลลัพธ์ที่เป็นจริง |
| --- | --- | --- | --- |
| เสียงซ่าหรือพัดลมต่อเนื่อง | คงที่ ย่านกว้าง | Audacity Noise Reduction หรือ `afftdn` | มักดีขึ้นชัดเจน |
| เสียงครืนต่ำ แรงกระแทกโต๊ะผ่านขาตั้ง | ความถี่ต่ำ | ฟิลเตอร์ high-pass | ช่วยลดเสียงครืนที่ต่ำกว่าเสียงพูด |
| เสียงฮัมจากไฟบ้านหรือเสียงหวีด | โทนแคบ | notch filter ก่อน | ขึ้นกับฮาร์มอนิก |
| การจราจร ฝูงชน แป้นพิมพ์ เสียงคลิก | เปลี่ยนไปเรื่อย | แก้ด้วยมือ หรืออัดใหม่ | วิธีใช้โปรไฟล์ได้ผลไม่ดี |
| ห้องก้อง | เสียงสะท้อน | เข้าใกล้ไมค์ ทำให้ห้องนุ่มขึ้น | การลดเสียงรบกวนไม่ใช่เครื่องมือที่เหมาะ |
| เสียงแตกพร่า | คลิปปิ้ง | ลดระดับสัญญาณเข้าแล้วอัดใหม่ | ไม่ใช่ปัญหาเสียงรบกวน |

[คู่มือ Audacity](https://manual.audacityteam.org/man/noise_reduction.html) ระบุว่าเอฟเฟกต์นี้ไม่เหมาะกับเสียงคลิก เสียงป๊อป หรือเสียงรบกวนที่ไม่สม่ำเสมอ เช่น การจราจรหรือผู้ชม และเตือนว่าผลอาจน่าผิดหวังเมื่อเสียงรบกวนดังหรือแปรปรวน หรือเมื่อเสียงพูดไม่ได้ดังกว่าเสียงรบกวนมากนัก

## เส้นทางที่ 1: Audacity

ทำตามคู่มือ (เราไม่ได้รัน Audacity สำหรับบทความนี้)

1. เปิดสำเนาของไฟล์บันทึก
2. เลือกส่วนที่มี **แต่เสียงรบกวน** เช่น ช่วงหยุดก่อนเริ่มพูด คู่มือระบุอย่างน้อย 2048 แซมเปิล ยิ่งยาวยิ่งดี
3. เปิด **Effect > Noise Removal and Repair > Noise Reduction** แล้วกด **Get Noise Profile**
4. เลือกเสียงที่ต้องการทำความสะอาดแล้วเปิดเอฟเฟกต์อีกครั้ง
5. ปรับค่า กด **Preview** แล้วจึงใช้
6. ส่งออกเป็นไฟล์ใหม่

คู่มือระบุตัวควบคุมสามอย่าง ได้แก่ noise reduction หน่วย dB, sensitivity และ frequency smoothing และแนะนำให้ใช้ค่าต่ำที่สุดที่ให้ผลยอมรับได้ ตัวเลือก **Residue** จะเล่นสิ่งที่จะถูกลบออก หากคุณได้ยินคำพูดในนั้น แปลว่ากำลังตัดเข้าไปในเสียงพูด

## เส้นทางที่ 2: FFmpeg

สำหรับไฟล์บันทึกเสียงหรือไฟล์วิดีโอ

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` ปล่อยภาพไว้โดยไม่แตะต้อง เพราะ[stream copy](https://ffmpeg.org/ffmpeg.html) ไม่ถอดรหัสหรือเข้ารหัสภาพ สำหรับไฟล์เสียง ใช้ `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`

[เอกสารฟิลเตอร์](https://ffmpeg.org/ffmpeg-filters.html)ให้ค่าเหล่านี้สำหรับ `afftdn`

- `nr`: ปริมาณการลดหน่วย dB ค่าเริ่มต้น 12 ช่วง 0.01 ถึง 97
- `nf`: ค่าประมาณของ noise floor ค่าเริ่มต้น -50 ช่วง -80 ถึง -20
- `tn`: ติดตาม noise floor ที่เปลี่ยนแปลง ค่าเริ่มต้นปิด
- `om`: โหมดเอาต์พุต `om=n` ส่งออกเฉพาะเสียงรบกวนที่ถูกลบ มีประโยชน์สำหรับฟังตรวจสอบ

ฟิลเตอร์ `highpass` ตัดเนื้อเสียงที่ต่ำกว่าจุดตัด ค่าเริ่มต้นตามเอกสารคือ 3000 Hz ซึ่งจะทำให้เสียงพูดเสียหาย จึงต้องกำหนด `f` เองเสมอ ค่า 80 Hz ที่ใช้ที่นี่เป็นจุดเริ่มต้นแบบระมัดระวังของเรา ให้ฟังเสียงทุ้มลึกด้วย

FFmpeg ยังมี `anlmdn` สำหรับเสียงรบกวนย่านกว้างด้วยวิธี non-local means และ `arnndn` ซึ่งเป็นตัวลดเสียงรบกวนเสียงพูดแบบโครงข่ายประสาท `arnndn` ต้องใช้ไฟล์โมเดลที่คุณจัดหาเอง ใช้เฉพาะจากแหล่งที่คุณไว้ใจ เราไม่ได้ทดสอบทั้งสองตัว

## สิ่งที่เกิดขึ้นเมื่อเรารันจริง

เราสร้างไฟล์สังเคราะห์ด้วย FFmpeg 8.1.2 คือ white noise อย่างเดียวสองวินาที ตามด้วยโทน 300 Hz พร้อมเสียงรบกวนเดียวกัน โทนนี้ใช้แทนเสียงพูด ไม่ใช่คำพูดจริง บันทึกเป็น `n.sh` ในโฟลเดอร์ว่างแล้วรัน `bash n.sh`

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

การรันของเราพิมพ์ออกมาดังนี้

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

ค่าเหล่านี้คือระดับ RMS หน่วย dBFS ยิ่งติดลบมากยิ่งเบา

| การตั้งค่า | ช่วงที่มีแต่เสียงรบกวนเบาลง | ส่วนที่เป็นโทนเปลี่ยนไป |
| --- | --- | --- |
| High-pass ที่ 80 Hz | แทบไม่เปลี่ยน | แทบไม่เปลี่ยน |
| `afftdn` floor ค่าเริ่มต้น | ประมาณ 1 dB | แทบไม่เปลี่ยน |
| `nf=-40`, `nr=12` | ประมาณ 9 dB | น้อยกว่า 0.1 dB |
| `nf=-40`, `nr=24` | ประมาณ 12 dB | น้อยกว่า 0.1 dB |

บทเรียนคือ ด้วย floor ค่าเริ่มต้น -50 ฟิลเตอร์แทบไม่ทำอะไร เพราะเสียงรบกวนของเราอยู่ใกล้ -39 การบอกว่า floor อยู่ตรงไหนสำคัญกว่าสิ่งอื่นใด และการเพิ่ม `nr` เป็นสองเท่าไม่ได้ให้ประโยชน์เป็นสองเท่า โทนบริสุทธิ์รักษาไว้ได้ง่ายกว่าเสียงพูดมาก ผลนี้จึงไม่ได้บอกอะไรว่าคำพูดจะฟังเป็นธรรมชาติแค่ไหน

## วัด noise floor ของคุณเอง

สคริปต์ที่ใช้ไลบรารีมาตรฐานนี้หาช่วงครึ่งวินาทีที่เบาที่สุดและดังที่สุดของไฟล์ WAV 16 บิต แล้วแนะนำค่า `nf` เริ่มต้น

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

รัน `python3 floor.py` สคริปต์สร้างสัญญาณทดสอบของตัวเองและพิมพ์ว่า

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

สำหรับไฟล์ของคุณ ให้แปลงด้วย `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav` แล้วรัน

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

สคริปต์สันนิษฐานว่าไฟล์ของคุณมีช่วงไม่มีเสียงพูดอย่างน้อยครึ่งวินาที หากไม่มี "floor" ที่ได้จะเป็นเสียงพูดเบา ๆ และคำแนะนำจะสูงเกินไป ไฟล์ที่มีความเงียบแบบดิจิทัลจะรายงาน floor ต่ำเกินจริง ให้ถือตัวเลขเป็นการเดาครั้งแรก

## ฟังแบบนักวิจารณ์

ใช้หูฟังและเปรียบเทียบสิบวินาทีเดียวกันก่อนและหลัง สัญญาณที่แสดงว่าคุณทำมากเกินไป

- เสียงพูดฟังเหมือนอยู่ในน้ำหรือเป็นโลหะ
- ท้ายคำหรือพยัญชนะเบาหายไป
- พื้นหลังดังขึ้นลงเป็นจังหวะระหว่างคำ
- ความเงียบตายสนิทจนรอยตัดต่อชัดเจน

หากได้ยินแบบนี้ ให้ลดปริมาณการลดเสียงลง เสียงซ่าคงที่เล็กน้อยมักฟังง่ายกว่าเสียงพูดที่เสียหาย นี่คือความชอบในเชิงบรรณาธิการของเรา

## ป้องกันในครั้งต่อไป

เลื่อนไมโครโฟนเข้าใกล้ปาก ปิดพัดลมเมื่อทำได้อย่างปลอดภัย ปิดหน้าต่าง เพิ่มเฟอร์นิเจอร์นุ่ม ๆ และบันทึกเสียงบรรยากาศห้องไว้สองสามวินาทีตอนเริ่ม

เมื่อบันทึกด้วยไมโครโฟนใน [Screen Recorder](/th/apps/screen-recorder/) ของเรา เครื่องมือจะขอให้เบราว์เซอร์ตัดเสียงสะท้อนและลดเสียงรบกวน สิ่งเหล่านี้เป็นเพียงคำขอ [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) ระบุว่าค่า `true` แบบธรรมดาเป็นเพียงความต้องการ และการรองรับมีจำกัด มันไม่ทำความสะอาดไฟล์ที่คุณมีอยู่แล้ว และไม่มีเครื่องมือบนเบราว์เซอร์ของเราตัวใดทำได้

## การลดเสียงรบกวนอยู่ตรงไหนในลำดับงาน

ทำความสะอาดเสียงรบกวนก่อน แล้วค่อยปรับระดับ เพราะการเร่งไฟล์บันทึกก็เร่งเสียงรบกวนไปด้วย ดู[การปรับความดังให้เป็นมาตรฐาน](@guide:audio-loudness) จากนั้น[ทำซับ](@guide:srt-subtitles) และ[บีบอัดวิดีโอ](@guide:compress-video)เป็นขั้นสุดท้ายเท่านั้น

สำหรับการประชุม ดู[AI สรุปประชุม](@guide:ai-meeting-notes) สำหรับชุดเครื่องมือที่กว้างขึ้น ดู[เครื่องมือ AI ทำวิดีโอฟรี](@guide:free-ai-video-tools) และ[เช็กลิสต์เวิร์กโฟลว์ฟรี](@res:free-workflow) [Video Checker](/th/apps/video-checker/) วัดความดังของผลลัพธ์ได้ แต่ไม่ได้วัดเสียงรบกวน

## เจาะลึก

**ทำไมตัวอย่างเสียงรบกวนจึงช่วยได้** วิธีใช้โปรไฟล์ประเมินว่าเสียงรบกวนมีหน้าตาอย่างไรในแต่ละความถี่ แล้วลดส่วนที่คล้ายกันลง เมื่อเสียงพูดกับเสียงรบกวนใช้ความถี่ร่วมกัน การลดอย่างหนึ่งย่อมกระทบอีกอย่าง

**การเก็บตัวอย่างภายใน FFmpeg** `afftdn` มีคำสั่ง `sample_noise` สำหรับเริ่มและหยุดเรียนรู้โปรไฟล์จากอินพุต เอกสารแสดงการใช้คู่กับ `asendcmd` เราไม่ได้ใช้ในที่นี้

**สเตอริโอ** หากแต่ละช่องมีเสียงรบกวนต่างกัน ให้ตรวจทั้งสองช่อง สคริปต์อ่านเฉพาะช่องแรก

## คำถามที่พบบ่อย

### ลบเสียงรบกวนได้หมดจดไหม

โดยปกติทำไม่ได้โดยไม่ทำร้ายเสียงที่คุณต้องการเก็บ ให้ตั้งเป้าให้ไม่รบกวนการฟังก็พอ

### ควรลดเสียงรบกวนก่อนถอดความไหม

ลองทั้งสองแบบแล้วเปรียบเทียบข้อความ เรายังไม่ได้วัดว่าช่วยหรือไม่

### ลบเพลงที่อยู่หลังเสียงพูดได้ไหม

นั่นคือการแยกแหล่งเสียง ซึ่งเป็นงานคนละอย่างกับวิธีในที่นี้

### วิธีนี้ลดคุณภาพวิดีโอไหม

ไม่ หากใช้ `-c:v copy` ส่วนเสียงถูกเข้ารหัสใหม่ จึงควรเก็บต้นฉบับไว้

### อัปโหลดไฟล์ไปยังบริการทำความสะอาดเสียงออนไลน์ปลอดภัยไหม

ตรวจว่าใครเป็นผู้ประมวลผลและเก็บอะไรไว้ และขอความยินยอมจากคนที่ถูกบันทึกเสียง สองเส้นทางข้างต้นทำงานบนคอมพิวเตอร์ของคุณ
