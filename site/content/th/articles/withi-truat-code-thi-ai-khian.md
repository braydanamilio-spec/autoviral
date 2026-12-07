---
id: review-ai-code
title: วิธีตรวจโค้ดที่ AI เขียน ก่อนจะเชื่อใจ
description: ตรวจโค้ดที่ AI เขียนตามลำดับที่แน่นอน คือขอบเขต เทสต์ dependency บรรทัดเสี่ยง แล้วรันดูเอง พร้อมสคริปต์ Python สแกน diff
order: 221
category: workflows
tags: การรีวิวโค้ด|เขียนโค้ด
tagkeys: code-review|coding
flow: ตรวจขอบเขต>ตรวจเทสต์>ตรวจแพ็กเกจ>อ่านบรรทัด>รันดู
glance: อ่านก่อน=รายชื่อไฟล์ที่เปลี่ยน|สัญญาณอันตราย=เทสต์ถูกลบ|หลักฐาน=คุณรันเองแล้ว
anchors: ตรวจโค้ดที่ AI สร้าง|วิธีรีวิวโค้ด AI|เชื่อโค้ด AI ได้ไหม|เช็กลิสต์รีวิวโค้ด AI
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: ระดับกลาง
value: ลำดับการตรวจที่มีเงื่อนไขให้หยุด และสคริปต์ Python จากไลบรารีมาตรฐานที่ชี้บรรทัดใน diff ที่ควรอ่านก่อน
format: checklist
opening: situation
date: 2027-02-12
publish_at: 2027-02-12T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
เครื่องมือ AI ของคุณเพิ่งแก้ไฟล์หลายไฟล์แล้วรายงานว่าทุกอย่างทำงานได้ ก่อนจะเชื่อ **ให้ตรวจห้าอย่างตามลำดับ ได้แก่ ขอบเขตของการเปลี่ยนแปลง เทสต์ dependency ใหม่ บรรทัดเสี่ยง และพฤติกรรมเมื่อคุณรันเอง** หยุดและส่งกลับทันทีที่ข้อใดไม่ผ่าน อย่ารับโค้ดที่คุณอธิบายไม่ได้

หน้านี้ว่าด้วยการตัดสินการเปลี่ยนแปลง ไม่ขึ้นกับว่าเครื่องมือไหนเขียน หากต้องการทางย้อนกลับก่อน ให้ตั้ง [เช็กพอยต์ด้วย Git](@guide:git-for-ai-coding)

## เช็กลิสต์การตรวจ

- ไฟล์ที่เปลี่ยนตรงกับงาน ไม่มีส่วนเกินที่อธิบายไม่ได้
- ไม่มีเทสต์ถูกลบ ข้าม หรือทำให้อ่อนลง
- dependency ใหม่ทุกตัวมีอยู่จริง เป็นตัวที่คุณตั้งใจ และจำเป็น
- ไม่มีความลับ การปิดตัวตรวจความปลอดภัย หรือข้อผิดพลาดที่ถูกกลืนเงียบ
- คุณอธิบายบรรทัดที่เปลี่ยนทุกบรรทัดด้วยคำของคุณเองได้
- คุณรันเทสต์และลองฟีเจอร์แล้ว รวมถึงใส่ข้อมูลผิด ๆ

ลำดับนี้ตั้งใจไว้ การตรวจช่วงแรกทำได้เร็วและอาจตีกลับการเปลี่ยนแปลงได้ก่อนที่คุณจะเสียเวลาอ่านละเอียด

## 1. ตรวจขอบเขต

```bash
git status --short
git diff HEAD --stat
```

`git status` แสดงไฟล์ที่ยังไม่ถูกติดตาม แต่ไฟล์เหล่านั้นไม่อยู่ใน `git diff` ซึ่ง [คู่มือ git diff](https://git-scm.com/docs/git-diff) บอกเป็นนัยจากการที่เปรียบเทียบเฉพาะ commit, staging area และไฟล์ที่ติดตามอยู่

รัน `git add -N .` เพื่อให้ไฟล์ใหม่ปรากฏใน diff และรัน `git reset -q` เมื่ออ่านเสร็จ คำสั่ง reset จะยกเลิกการ stage ทั้งหมดและไม่แตะไฟล์ของคุณ อย่าข้าม เพราะขณะที่ไฟล์ใหม่ถูกทำเครื่องหมายแบบนี้อยู่ `git restore --staged --worktree` และ `git reset --hard` จะลบมัน และ `git stash` จะล้มเหลว หากเครื่องมือ commit ไปแล้ว ให้ใช้ `git diff <checkpoint>..HEAD --stat`

ถามกับแต่ละไฟล์ว่า ทำไมสิ่งนี้ต้องเปลี่ยน การแก้บั๊กที่เขียนค่าตั้งค่าใหม่ จัดรูปแบบทั้งโฟลเดอร์ หรือแก้สคริปต์ build ไปด้วย ควรถูกตั้งคำถาม การเปลี่ยนแปลงก้อนใหญ่ที่ปนกันตรวจยาก ขอให้เอาส่วนที่ไม่เกี่ยวออก หรือแยกเป็น commit ต่างหาก

## 2. ตรวจเทสต์ก่อนตัวโค้ด

เปิดดูการเปลี่ยนแปลงในเทสต์ก่อน [คู่มือของ GitHub เรื่องการตรวจโค้ดที่ AI สร้าง](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) เตือนเป็นพิเศษเรื่องเทสต์ที่ถูกลบหรือข้ามเพื่อให้ build ผ่าน ระวังค่าที่คาดหวังซึ่งถูกแก้ให้ตรงกับผลลัพธ์ที่ผิด และ mock ที่แทนที่สิ่งที่กำลังทดสอบเอง

[คู่มือผู้ตรวจโค้ดของ Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) ถามว่าเทสต์จะล้มเหลวจริงหรือไม่ถ้าโค้ดพัง คุณตรวจได้โดยตรง คือเอาการแก้ออก เก็บเทสต์ใหม่ไว้ แล้วรัน ถ้าเทสต์ยังผ่าน แปลว่ามันไม่ได้พิสูจน์อะไรเกี่ยวกับการแก้นั้น

เทสต์ที่ผ่านแสดงแค่ว่ากรณีที่ทดสอบผ่าน หากเครื่องมือตัวเดียวกันเขียนทั้งโค้ดและเทสต์ ทั้งสองอาจเข้าใจผิดแบบเดียวกัน เพิ่มกรณีของคุณเองอย่างน้อยหนึ่งกรณี โดยดึงจากข้อกำหนด ไม่ใช่จากโค้ด

## 3. ตรวจ dependency ใหม่ทุกตัว

ดู `requirements.txt`, `pyproject.toml`, `package.json` หรือไฟล์เทียบเท่า และบรรทัด import ใหม่ โค้ดที่สร้างขึ้นอาจอ้างชื่อแพ็กเกจหรือฟังก์ชันที่ไม่มีจริง คู่มือของ GitHub ยังเอ่ยถึง slopsquatting ซึ่งเรียกว่าเป็นการโจมตีเชิงทฤษฎีที่ใช้แพ็กเกจปลอมหรือเป็นอันตราย ข้อกังวลคือมีคนเผยแพร่แพ็กเกจในชื่อที่โมเดลมักแต่งขึ้น

ก่อนติดตั้ง ให้หาแพ็กเกจใน registry ทางการ ยืนยันการสะกด ลิงก์ซอร์สของโครงการ การดูแลรักษา และสัญญาอนุญาต การที่มีอยู่จริงยังไม่พอ เพราะแพ็กเกจอันตรายก็มีอยู่จริงเช่นกัน ถามว่าไลบรารีมาตรฐานหรือแพ็กเกจที่คุณใช้อยู่แล้วทำได้หรือไม่

## 4. สแกน แล้วอ่านบรรทัดเสี่ยง

สคริปต์ด้านล่างอ่าน diff แล้วชี้บรรทัดที่ควรให้ความสนใจก่อน ใช้เฉพาะไลบรารีมาตรฐาน ทำงานออฟไลน์ และไม่รันโค้ดของคุณ

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

บันทึกเป็น `diff_scan.py` แล้วรัน `python3 diff_scan.py` โดยไม่ใส่อาร์กิวเมนต์เพื่อสแกนตัวอย่างในตัว:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

จากนั้นรันกับการเปลี่ยนแปลงของคุณเอง โดยเขียน diff ไว้นอกโครงการ:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

สำหรับบรรทัดที่ถูกลบ ตัวเลขอ้างถึงไฟล์เก่า สำหรับบรรทัดที่เพิ่ม อ้างถึงไฟล์ใหม่ รายการ `dependency-file` ใช้เลข 0 เพราะเป็นการติดธงทั้งไฟล์

นี่เป็นแค่การจับคู่รูปแบบ ไม่ใช่เครื่องมือความปลอดภัย มันพลาดข้อผิดพลาดเชิงตรรกะ ความลับส่วนใหญ่ และหลายภาษา และอาจติดธงบรรทัดที่ไม่มีพิษภัย assertion ที่ถูกแก้จะแสดงเป็น `test-removed` แม้ตัวใหม่จะถูกต้อง **รายงานว่างไม่ได้แปลว่าโค้ดปลอดภัย** ลบไฟล์ diff ทิ้งหลังใช้หากอาจมีข้อมูลส่วนตัว

### อ่านสิ่งที่ตัวสแกนตัดสินไม่ได้

ตอนนี้อ่าน diff ทั้งหมด สำหรับตรรกะใหม่แต่ละส่วน ให้ถามว่า:

- เกิดอะไรขึ้นเมื่อข้อมูลเข้าว่าง หายไป ใหญ่มาก หรือประสงค์ร้าย
- ข้อมูลจากผู้ใช้ไปถึงคำสั่งฐานข้อมูล คำสั่ง shell พาธไฟล์ หรือหน้าเว็บตรงไหน
- ใครได้รับอนุญาตให้เรียกใช้ และตรวจสิทธิ์ตรงไหน
- เกิดอะไรขึ้นเมื่อการเรียกผ่านเครือข่ายหรือการเขียนไฟล์ล้มเหลวกลางคัน
- มีสิ่งนี้อยู่ที่อื่นในโครงการแล้วหรือยัง

ความซับซ้อนก็นับเป็นข้อค้นพบ คู่มือของ Google ถือว่าโค้ดที่ผู้อ่านเข้าใจได้ไม่เร็วคือซับซ้อนเกินไป และเตือนไม่ให้สร้างเพื่อความต้องการที่ยังไม่มี ขอเวอร์ชันที่เรียบง่ายกว่า

## 5. รันด้วยตัวเอง

รันเทสต์ในเทอร์มินัลของคุณเอง แล้วใช้ฟีเจอร์แบบที่ผู้ใช้จะใช้ ทั้งกรณีปกติ ข้อมูลว่าง ชนิดข้อมูลผิด และการทำซ้ำ ใช้ข้อมูลทดสอบและข้อมูลรับรองสำหรับทดสอบ ห้ามใช้ของ production

ข้อความว่า "เทสต์ผ่านทั้งหมด" เป็นแค่คำกล่าวอ้าง ผลลัพธ์บนจอของคุณคือหลักฐาน หากโครงการไม่มีเทสต์ ให้จดขั้นตอนที่ลองและผลที่ได้ เพื่อทำซ้ำหลังการเปลี่ยนแปลงครั้งหน้า สำหรับฟีเจอร์ที่เรียกโมเดล ตัวอย่างตายตัวไม่กี่ข้อช่วยได้ ดังใน [LLM Evaluation สำหรับมือใหม่](@guide:llm-eval)

การรันโค้ดที่ไม่รู้จักมีความเสี่ยงในตัวเอง อ่านสคริปต์ติดตั้งและคำสั่ง shell ใหม่ก่อนรันอะไรก็ตาม และควรใช้สภาพแวดล้อมที่แยกออกมาโดยไม่มีความลับจริง

## เมื่อไรควรปฏิเสธแทนการซ่อม

ส่งกลับหรือเริ่มใหม่เมื่อคุณอธิบายมันไม่ได้ เมื่อมันแตะมากเกินงานไปไกล เมื่อเทสต์ถูกทำให้อ่อนลงโดยไม่มีเหตุผล หรือเมื่อการแก้จะใช้เวลานานกว่าเขียนใหม่ ให้เหตุผลที่ชัดเจน เช่น "เทสต์จำนวนเงินติดลบถูกลบ ให้กู้คืนแล้วแก้ฟังก์ชัน"

ปรับความพยายามให้เหมาะกับความเสี่ยง สคริปต์ใช้ครั้งเดียวบนข้อมูลสำเนาตรวจเบา ๆ ได้ ส่วนการล็อกอิน การชำระเงิน สิทธิ์ การลบข้อมูล และ migration ต้องมีคนที่รู้เรื่องนั้น ถ้าคุณไม่ใช่คนนั้น ให้บอกตรง ๆ และขอคนช่วย

## เจาะลึก: ผู้ตรวจคนที่สอง

ผู้ตรวจที่ยังสดใหม่ช่วยได้เพราะไม่ได้ตามเหตุผลที่สร้างโค้ดนั้นมา [แนวปฏิบัติที่ดีของ Claude Code](https://code.claude.com/docs/en/best-practices) อธิบายการตรวจ diff ใน subagent ใหม่ และเตือนด้วยว่าผู้ตรวจที่ถูกสั่งให้หาปัญหามักจะหาเจอสักอย่าง ขอให้รายงานช่องว่างที่กระทบความถูกต้อง และยืนยันแต่ละข้อด้วยตัวเอง

โมเดลที่เป็นผู้ตรวจอาจผิดอย่างมั่นใจได้ ด้วยเหตุผลใน [AI Hallucination](@guide:hallucination) มันเพิ่มสายตาอีกคู่ แต่ไม่ได้แบกรับความรับผิดชอบ คอมเมนต์หรือเอกสารในโค้ดยังอาจพยายามชี้นำมันได้ ดังที่อธิบายใน [Prompt Injection](@guide:prompt-injection)

หากจะเลือกผู้ช่วย ให้รัน [การทดสอบเขียนโค้ดชุดเดียวกัน](@guide:chatgpt-vs-claude-coding) กับงานของคุณเอง สำหรับนิสัยในเซสชันเรื่องการวางแผนและอ่านการเปลี่ยนแปลง ให้เก็บ [ชีตสรุป Claude Code](@res:claude-code) ไว้ใกล้ตัว และดู [โปรเจกต์เซสชันแรก](@guide:claude-code) หากการทำงานในเทอร์มินัลเป็นเรื่องใหม่สำหรับคุณ

## คำถามที่พบบ่อย

### ถ้าเป็นมือใหม่จะตรวจโค้ด AI ได้ไหม

คุณตรวจขอบเขต เทสต์ที่ถูกลบ แพ็กเกจใหม่ และพฤติกรรมได้ ขอให้เครื่องมืออธิบายบรรทัด แล้วยืนยันคำอธิบายกับเอกสารทางการ เรื่องความปลอดภัยหรือเงิน ให้หาผู้ตรวจที่มีประสบการณ์

### เทสต์ผ่านแล้วพอหรือยัง

ไม่พอ เทสต์ครอบคลุมเฉพาะกรณีที่เขียนไว้ อ่านว่ามัน assert อะไร เพิ่มกรณีของคุณเอง และลองฟีเจอร์ด้วยมือ

### ควรให้ AI ตรวจโค้ดของตัวเองไหม

มันจับข้อผิดพลาดบางอย่างได้ โดยเฉพาะในเซสชันใหม่ ถือผลเป็นข้อเสนอแนะ มันไม่แทนการอ่านและการรันเทสต์ของคุณ

### ควรตรวจโค้ดครั้งละเท่าไร

น้อยพอที่จะเข้าใจได้ครบถ้วน ถ้าสมาธิเริ่มหลุด ให้ขอการเปลี่ยนแปลงที่เล็กลง commit เล็กหลายอันตรวจและย้อนกลับง่ายกว่าอันใหญ่อันเดียว
