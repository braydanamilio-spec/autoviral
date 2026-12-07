---
id: srt-subtitles
title: วิธีทำซับ SRT ฟรี และแก้ซับให้ถูกต้อง
seo_title: วิธีทำซับ SRT ฟรี และแก้ซับให้ถูกต้อง
description: ทำซับ SRT ฟรีด้วยการแปลงเสียงเป็นข้อความในเบราว์เซอร์ แล้วแก้คำผิด บรรทัดยาว และเวลา พร้อมสคริปต์ตรวจภาษา Python ที่รันได้
order: 205
category: workflows
tags: ซับ SRT|แปลงเสียงเป็นข้อความ|วิดีโอ
tagkeys: subtitles|speech-to-text|video
flow: ถอดเสียง>แก้คำ>แก้ความยาวบรรทัด>แก้เวลา>ตรวจ>อัปโหลด
glance: ค่าใช้จ่าย=ฟรี รันในเบราว์เซอร์|ไฟล์=.srt แบบ UTF-8 ล้วน|ต้องทำ=อ่านทุกบรรทัดด้วยตัวเอง
anchors: วิธีทำซับ SRT|โปรแกรมทำ SRT ฟรี|แก้เวลาซับไม่ตรง|ทำซับจากเสียง
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: ผู้เริ่มต้น
value: สคริปต์ที่ใช้เฉพาะไลบรารีมาตรฐานและทดสอบแล้ว ซึ่งหาซับที่เวลาซ้อนกันหรืออ่านยากและเลื่อนเวลาได้ พร้อมตารางแก้ปัญหาตามอาการ
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-29
publish_at: 2026-12-29T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

ถ้าต้องการทำซับ SRT ฟรี ให้เปิด [สตูดิโอคำบรรยาย](/th/apps/subtitle-studio/) เพิ่มไฟล์วิดีโอหรือเสียงในส่วน "คำบรรยายอัตโนมัติจากเสียงหรือวิดีโอ" เลือกภาษาที่พูด กด **สร้างคำบรรยาย** แก้ข้อความในช่องข้อมูลต้นทาง แล้วดาวน์โหลดไฟล์ `.srt` ระบบรู้จำเสียง (Whisper) ทำงานในเบราว์เซอร์ของคุณ คือดาวน์โหลดโมเดลลงมา ส่วนไฟล์บันทึกของคุณไม่ถูกอัปโหลด ฉบับร่างที่ได้ยังต้องให้คนอ่านตรวจ

## ในไฟล์ SRT มีอะไร

ไฟล์ SRT คือข้อความล้วน ซับแต่ละช่วง (เรียกว่า "cue") มีหมายเลข ช่วงเวลา ข้อความหนึ่งบรรทัดหรือมากกว่า แล้วตามด้วยบรรทัดว่าง

```text
1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,600 --> 00:00:06,000
Today we make subtitles.
```

เวลาเรียงเป็นชั่วโมง นาที วินาที ตามด้วย**จุลภาค**และมิลลิวินาที [หน้าช่วยเหลือของ YouTube](https://support.google.com/youtube/answer/2734698) จัด SubRip (.srt) อยู่ในรูปแบบพื้นฐาน ระบุว่าไฟล์ต้องเป็น UTF-8 ล้วน และบอกว่าระบบไม่รู้จักมาร์กอัปจัดรูปแบบ WebVTT เป็นญาติใกล้ชิด แต่ขึ้นต้นด้วยบรรทัด `WEBVTT` และใช้ [จุดก่อนมิลลิวินาที](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format) การเปลี่ยนนามสกุล `.vtt` เป็น `.srt` จึงไม่ใช่การแปลงไฟล์

## ทำฉบับร่างแรก

เครื่องมือฟรีของเราสองตัวสร้าง SRT ได้ เลือกตามสิ่งที่คุณจะทำต่อ

| | [แปลงเสียงเป็นข้อความ](/th/apps/speech-to-text/) | [สตูดิโอคำบรรยาย](/th/apps/subtitle-studio/) |
| --- | --- | --- |
| ข้อมูลนำเข้า | ไฟล์เสียง ไฟล์วิดีโอ หรือไมโครโฟน | ไฟล์เสียงหรือวิดีโอ หรือไฟล์ .srt, .vtt, .ass ที่มีอยู่ |
| ที่มาของเวลา | เวลาระดับช่วงข้อความจาก Whisper | เวลาระดับคำจาก Whisper จัดกลุ่มเป็น cue |
| โมเดล | tiny (ประมาณ 44 MB), base (ประมาณ 80 MB) | tiny (ประมาณ 41 MB), base (ประมาณ 77 MB) |
| ดาวน์โหลดได้ | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| ควบคุมความยาวบรรทัด | ไม่ได้ | 32, 37, 42 อักขระ หรือปิด; 1 หรือ 2 บรรทัด |
| เหมาะกับ | ต้องการบทถอดความพร้อมไฟล์ซับแบบเร็ว | ซับที่คุณตั้งใจจะแก้ |

ขั้นตอนในสตูดิโอคำบรรยาย

1. เลื่อนไปยังส่วนซับอัตโนมัติแล้วเพิ่มไฟล์
2. เลือกโมเดล ลอง base ก่อนถ้าเครื่องไหว และใช้ tiny ถ้าช้าเกินไป
3. ถ้ารู้ภาษาที่พูด ให้เลือกภาษานั้นแทนการตรวจจับอัตโนมัติ
4. กด **สร้างคำบรรยาย** แล้วรอ การรันครั้งแรกจะดาวน์โหลดโมเดล
5. cue จะปรากฏในช่องข้อมูลต้นทาง ช่องผลลัพธ์ด้านล่างจะเปลี่ยนตามที่คุณแก้
6. กด **ดาวน์โหลด**

กับดักข้อหนึ่งในเครื่องมือแปลงเสียงเป็นข้อความ: ปุ่ม `.srt` และ `.vtt` สร้างไฟล์จากช่วงข้อความที่รู้จำได้ **ไม่ใช่** จากช่องบทถอดความ คำที่คุณแก้ในช่องนั้นจะไปถึงข้อความที่คัดลอกและไฟล์ `.txt` แต่ไม่ถึงไฟล์ซับ ถ้าจะแก้ซับ ให้ดาวน์โหลด SRT เปิดในสตูดิโอคำบรรยายแล้วแก้ที่นั่น

## แก้คำ

[การ์ดโมเดล Whisper](https://github.com/openai/whisper/blob/main/model-card.md) เตือนว่าโมเดลอาจเขียนข้อความที่ไม่มีใครพูด อาจพูดซ้ำตัวเอง และแม่นยำน้อยลงในบางภาษา สำเนียง และภาษาถิ่น (ดู [AI hallucination](@guide:hallucination)) จึงต้องเปิดวิดีโอแล้วอ่านตาม ดูเป็นพิเศษที่

- ชื่อคน ชื่อผลิตภัณฑ์ และศัพท์เทคนิค
- ตัวเลข ราคา วันที่ และคำปฏิเสธ ("ได้" กับ "ไม่ได้")
- ประโยคที่โผล่ขึ้นตอนเงียบหรือมีแต่เพลง
- วลีเดิมที่ซ้ำหลายครั้ง

ถ้าอยากให้แชตบอตช่วยเรื่องเครื่องหมายวรรคตอน ให้สั่งให้คงตัวเลขและช่วงเวลาไว้ตามเดิม แล้วรันตัวตรวจด้านล่าง อย่าวางเนื้อหาบันทึกส่วนตัวลงในบริการที่คุณยังไม่ได้ตรวจสอบ (ดู [การใช้ AI อย่างปลอดภัย](@guide:safety))

## แก้ความยาวบรรทัดและความเร็วในการอ่าน

Netflix เผยแพร่กฎการส่งมอบสำหรับงานผลิตของตัวเอง ใช้เป็นไม้บรรทัดอ้างอิงได้ แต่ไม่ใช่กฎหมายของช่องคุณ [ข้อกำหนดทั่วไป](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) ให้มีได้มากสุดสองบรรทัด และ cue ยาวตั้งแต่ห้าส่วนหกวินาทีถึง 7 วินาที [คู่มือสไตล์ภาษาอังกฤษ](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) กำหนด 42 อักขระต่อบรรทัด และไม่เกิน 20 อักขระต่อวินาทีสำหรับรายการผู้ใหญ่

สตูดิโอคำบรรยายตั้งค่าเริ่มต้นที่ 42 อักขระและ 2 บรรทัด cue ที่ใส่ไม่พอจะถูกตัดเป็นหลาย cue และเมื่อไม่มีเวลาระดับคำ จะแบ่งเวลาตามสัดส่วนจำนวนอักขระ ให้ฟังตรวจจุดตัดใหม่ เครื่องมือไม่ได้แก้ cue ที่เร็วเกินอ่าน คุณต้องย่อประโยคหรือยืดเวลา cue

## แก้เวลา

| อาการ | สาเหตุที่น่าจะเป็น | วิธีแก้ |
| --- | --- | --- |
| ทุกบรรทัดช้าเท่ากันหมด | เหลื่อมคงที่ เช่น ตัดอินโทรใหม่ออกไป | ใส่เลขติดลบใน **เลื่อนเวลา** |
| ทุกบรรทัดเร็วเท่ากันหมด | มีบางอย่างถูกเพิ่มตอนต้น | ใส่เลขบวกใน **เลื่อนเวลา** |
| ตอนแรกตรง ยิ่งท้ายยิ่งเพี้ยน | อัตราเฟรมหรือความเร็วเล่นต่างกัน | ยืดทุกเวลาด้วยตัวคูณเดียว |
| ช่วงหนึ่งเพี้ยนหลังจุดตัด | วิดีโอถูกตัดต่อ | ตั้งเวลาใหม่ตั้งแต่จุดตัด หรือถอดเสียงใหม่ |
| สอง cue ขึ้นจอพร้อมกัน | เวลาซ้อนกัน | ให้อันแรกจบก่อนอันถัดไปเริ่ม |
| อักขระแปลก ๆ | เข้ารหัสข้อความผิด | บันทึกเป็น UTF-8 |

**เลื่อนเวลา** มีหน่วยเป็นวินาที ค่าบวกทำให้ซับขึ้นช้าลง ค่าลบทำให้เร็วขึ้น และเวลาจะไม่ต่ำกว่าศูนย์

เมนูแก้เฟรมเรตคูณทุกเวลาด้วยอัตราส่วนคงที่ รายการที่เขียนว่า "23.976 → 25" คูณประมาณ 1.0427 ทำให้เวลาช้าลงไป ส่วน "25 → 23.976" คูณประมาณ 0.959 อย่าเชื่อป้ายอย่างเดียว หลังเลือกแล้วให้ทดสอบบรรทัดใกล้ **ท้าย** วิดีโอ ถ้าเพี้ยนเพิ่มเป็นสองเท่า ให้ใช้รายการตรงข้าม

## ตรวจไฟล์ด้วย Python

เครื่องมือข้างต้นไม่รายงานเวลาซ้อนหรือความเร็วในการอ่าน สคริปต์นี้ใช้แค่ไลบรารีมาตรฐาน ไม่ต้องใช้เครือข่าย และเลื่อนหรือยืดเวลาได้ด้วย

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

บันทึกเป็น `srtcheck.py` แล้วรัน `python3 srtcheck.py` ตอนที่เรารันบล็อกนี้ มันพิมพ์ว่า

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

ถ้าจะใช้กับไฟล์ของคุณ ให้แทน `SAMPLE` ด้วย `open("video.srt", encoding="utf-8-sig").read()` ลบบรรทัด `assert` (เป็นการตรวจเฉพาะตัวอย่าง) แล้วบันทึกผลเป็นไฟล์ใหม่ด้วย `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))` ถ้าไม่ใส่ `encoding` บางระบบ (มักเป็น Windows) จะล้มเหลวกับข้อความที่มีเครื่องหมายกำกับเสียง หรือบันทึกด้วยการเข้ารหัสผิด เก็บไฟล์ต้นฉบับไว้

ตัวแยกวิเคราะห์ตั้งใจให้เข้มงวด มันจะหยุดเมื่อขาดบรรทัดว่างหรือใช้จุดแทนจุลภาค โปรแกรมอ่านที่ผ่อนปรนอาจข้าม cue แบบนั้นไปเงียบ ๆ การแจ้งข้อผิดพลาดดัง ๆ จึงมีประโยชน์กว่าในกรณีนี้ หมายเลข cue ในรายงานนับจากต้นไฟล์

## อัปโหลดไป YouTube

ใน YouTube Studio [ขั้นตอนตามเอกสาร](https://support.google.com/youtube/answer/2734796) คือ เปิด **Subtitles** เลือกวิดีโอ เพิ่มภาษา กด **Add** เลือก **Upload file** เลือก **With timing** กด **Continue** เลือกไฟล์แล้วบันทึก จากนั้นดูวิดีโอโดยเปิดคำบรรยาย

ถ้าคุณตัดต่อตัววิดีโอด้วย ดูเครื่องมือวิดีโอ AI ฟรี, AI สำหรับครีเอเตอร์ YouTube และ [เวิร์กโฟลว์เครื่องมือ AI ฟรี](@guide:free-workflow) สำหรับการบันทึกประชุมหรือการโทร [AI สรุปประชุม](@guide:ai-meeting-notes) ครอบคลุมด้านการสรุป และ [token คืออะไร](@guide:tokens) อธิบายว่าโมเดลตัดข้อความเป็นชิ้นอย่างไร

## เจาะลึก

**เวลาเกิดมาอย่างไร** เครื่องมือทั้งสองถอดรหัสเสียงเป็น 16 kHz ในเบราว์เซอร์ และถอดความเป็นหน้าต่างละ 30 วินาทีแบบมีส่วนซ้อน เครื่องมือแปลงเสียงเป็นข้อความขอเวลาระดับช่วงข้อความจาก Whisper สตูดิโอคำบรรยายขอเวลาระดับคำ แล้วเริ่ม cue ใหม่เมื่อมีการหยุดพัก หลังเครื่องหมายจบประโยค เมื่อเกินระยะเวลาสูงสุด หรือเมื่อข้อความใส่ไม่พอ ทั้งหมดเป็นค่าประมาณของโมเดล cue จึงอาจเริ่มก่อนหรือหลังเสียงพูดเล็กน้อย

**SRT ไม่เก็บเวลาระดับคำ** SRT เก็บแค่ช่วงเวลาของ cue หลังทำซับอัตโนมัติ สตูดิโอจะทำงานจากข้อความ SRT ในช่องข้อมูลต้นทาง ดังนั้น ASS แบบคาราโอเกะที่สร้างจากมันควรตรวจทีละคำ

**ไฟล์สเตอริโอ** เครื่องมือเฉลี่ยสองช่องเสียงแรก ถ้าผู้พูดคนหนึ่งอยู่ในช่องที่เบามาก ให้แก้การมิกซ์เสียงก่อนถอดความ

**การเลือกโมเดล** [คลังโค้ด Whisper](https://github.com/openai/whisper) ระบุโมเดลที่ใหญ่กว่า tiny และ base และบอกว่าประสิทธิภาพต่างกันมากตามภาษา เครื่องมือในเบราว์เซอร์มีให้แค่สองตัวเล็ก ถ้าฉบับร่างแย่ การรันโมเดลใหญ่กว่าในเครื่องเป็นทางเลือก โดยแลกกับการติดตั้งและหน่วยความจำ

**ข้อจำกัดของตัวตรวจ** มันบอกไม่ได้ว่าคำถูกหรือไม่ หรือ cue ตรงกับเสียงหรือเปล่า มันนับอักขระเป็น code point ของ Python จึงควรทำ normalise ข้อความที่แยกเครื่องหมายกำกับเสียง (NFC) ก่อน

## คำถามที่พบบ่อย

### ทำซับได้โดยไม่ต้องอัปโหลดวิดีโอไหม

ได้ ทั้งสองเครื่องมือประมวลผลไฟล์บันทึกบนอุปกรณ์ของคุณ ดาวน์โหลดเพียงไฟล์โมเดลและรันไทม์

### ซับจะถูกฝังลงในภาพไหม

ไม่ คุณได้ไฟล์แยกต่างหาก สตูดิโอคำบรรยายฝังซับลงวิดีโอไม่ได้ ถ้าต้องการให้นำไฟล์เข้าโปรแกรมตัดต่อวิดีโอ

### ใช้ SRT หรือ VTT

ใช้ตามที่ปลายทางกำหนด YouTube รับทั้งสองแบบ หน้าเว็บที่ใช้องค์ประกอบ HTML `track` ใช้ WebVTT

### แปลซับได้ไหม

เครื่องมือเหล่านี้ถอดความตามภาษาที่พูด ตั้งไว้เป็นการถอดความ ไม่ใช่การแปล ให้แปลข้อความแยกต่างหาก คงเวลาไว้ และให้คนที่รู้ภาษานั้นอ่านตรวจ

### ใช้เวลานานแค่ไหน

ขึ้นกับความยาวของไฟล์ โมเดล และอุปกรณ์ของคุณ เราไม่ให้ตัวเลข ลองกับคลิปหนึ่งนาทีก่อน
