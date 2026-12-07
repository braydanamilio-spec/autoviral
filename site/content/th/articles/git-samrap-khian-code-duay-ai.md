---
id: git-for-ai-coding
title: Git สำหรับเขียนโค้ดกับ AI: เช็กพอยต์และย้อนกลับ
description: พื้นฐาน Git สำหรับเครื่องมือเขียนโค้ด AI: commit เช็กพอยต์ก่อนให้เอเจนต์ทำงาน แล้วย้อนการแก้ ไฟล์ใหม่ หรือ commit ที่ผิดด้วยคำสั่งที่ถูกต้อง
order: 220
category: workflows
tags: Git|เขียนโค้ด
tagkeys: git|coding
flow: เช็กพอยต์>ให้เครื่องมือทำงาน>อ่าน diff>เก็บหรือย้อน>ยืนยันผล
glance: ก่อนเครื่องมือทำงาน=commit บน branch|ไฟล์ใหม่=restore ไม่ลบให้|ไม่ครอบคลุม=ไฟล์ที่ถูก ignore
anchors: git สำหรับเขียนโค้ด AI|ย้อนการแก้โค้ดของ AI|git checkpoint ก่อนใช้ AI|git restore กับ revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: ผู้เริ่มต้น
value: ตารางการย้อนกลับตามสถานการณ์ และเดโม Python จากไลบรารีมาตรฐานที่พิสูจน์คำสั่งย้อนแต่ละคำสั่งใน repository ชั่วคราว รวมถึงสิ่งที่มันทิ้งไว้
format: incident-runbook
opening: direct-answer
date: 2027-02-15
publish_at: 2027-02-15T02:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
เพื่อใช้เครื่องมือเขียนโค้ด AI อย่างปลอดภัย ให้ **commit สถานะที่ทำงานได้ก่อนเครื่องมือจะแตะ ทำงานบน branch แยก อ่าน diff แล้วจึงเก็บหรือย้อน**

สำหรับการแก้ไฟล์ที่ติดตามอยู่ซึ่งยังไม่ commit ใช้ `git restore` สำหรับไฟล์ใหม่ ดูตัวอย่างก่อนด้วย `git clean -n` สำหรับ commit ที่ทำไปแล้ว ใช้ `git revert` commit คือเช็กพอยต์ของคุณ สิ่งใดที่ Git ไม่ติดตามจะอยู่นอกเช็กพอยต์

หน้านี้ครอบคลุมเฉพาะ Git จึงใช้ได้กับเครื่องมือใดก็ตามที่แก้ไฟล์ในโฟลเดอร์ของคุณ หากต้องการคู่มือเฉพาะเครื่องมือ ดู [เซสชันแรกกับ Claude Code](@guide:claude-code) หากต้องการตัดสินว่าการเปลี่ยนแปลงดีหรือไม่ อ่าน [วิธีตรวจโค้ดที่ AI เขียน](@guide:review-ai-code)

## ทำเช็กพอยต์ก่อนเครื่องมือทำงาน

รันคำสั่งเหล่านี้ในโฟลเดอร์โครงการ:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

`git status` ครั้งที่สองมีความสำคัญ `git add -A` จะ stage ทุกการเปลี่ยนแปลงที่ไม่ถูก ignore ดังนั้นอ่านรายการก่อน commit หากเห็นไฟล์ `.env` คีย์ หรือไฟล์ข้อมูลใหญ่ ให้เอาออกจาก stage ด้วย `git restore --staged <file>` และเพิ่มลงใน `.gitignore`

ใน repository ใหม่เอี่ยมที่ยังไม่มี commit คำสั่ง unstage ข้างต้นไม่มีต้นทางให้กู้คืน ให้ใช้ `git rm --cached <file>` แทน คู่มือ [เก็บ API key ให้ปลอดภัย](@guide:api-key-safety) อธิบายว่าต้องทำอย่างไรหากคีย์ถูก commit ไปแล้ว

หากไม่มีอะไรให้ commit แปลว่าคุณมีเช็กพอยต์แล้ว คือ commit ล่าสุด จดแฮชสั้นไว้ด้วย `git log --oneline -1` branch ใหม่หมายความว่าสายหลักของคุณคงเดิมขณะที่เครื่องมือทดลอง

ขอให้เครื่องมือทำทีละเรื่องเล็ก ๆ หนึ่งงานต่อหนึ่ง commit ทำให้คุณมีจุดย้อนกลับหลายจุด แทนการเปลี่ยนแปลงก้อนใหญ่ที่ต้องรับหรือปฏิเสธทั้งหมด

## ดูว่าอะไรเปลี่ยนจริง

```bash
git status --short
git diff HEAD
git diff --staged
```

ตาม [คู่มือ git diff](https://git-scm.com/docs/git-diff) `git diff` เปล่า ๆ เปรียบเทียบไฟล์ของคุณกับ staging area, `--staged` เปรียบเทียบ staging area กับ commit ล่าสุด และ `git diff HEAD` แสดงทั้งสองรวมกัน ไม่มีคำสั่งใดแสดงไฟล์ที่ไม่ถูกติดตาม

ไฟล์ใหม่เอี่ยมจะปรากฏใน `git status` แต่ไม่อยู่ใน diff รัน `git add -N <file>` เพื่อทำเครื่องหมาย แล้วเนื้อหาจะปรากฏ **จากนั้นรัน `git restore --staged <file>` เพื่อลบเครื่องหมาย** ขณะที่เครื่องหมายยังอยู่ Git ถือว่าไฟล์เป็นส่วนของ staging area คือ `git restore --staged --worktree` และ `git reset --hard` จะลบมันจากดิสก์ และ `git stash` จะล้มเหลว

เครื่องมือที่รันคำสั่ง shell ได้อาจ commit เองด้วย ตรวจ `git log --oneline` เช่นกัน หากงานถูก commit บน branch ของคุณแล้ว เปรียบเทียบกับเช็กพอยต์ด้วย `git diff <checkpoint>..HEAD`

## เลือกวิธีย้อนให้ตรงกับความเสียหาย

| สถานการณ์ | คำสั่ง | สิ่งที่เหลือไว้ |
| --- | --- | --- |
| ไฟล์ที่ติดตามไฟล์หนึ่งผิด ยังไม่ commit | `git restore --staged --worktree -- path` | การเปลี่ยนแปลงอื่นทั้งหมด |
| การแก้ไฟล์ที่ติดตามผิดทั้งหมด | `git restore --staged --worktree -- .` | ไฟล์ที่ไม่ถูกติดตามและไฟล์ที่ถูก ignore |
| ไฟล์ใหม่ที่ไม่ต้องการ | `git clean -nd` แล้ว `git clean -fd` | ไฟล์ที่ถูก ignore |
| ยังไม่แน่ใจ แต่อยากได้โฟลเดอร์สะอาด | `git stash push -u` | ไฟล์ที่ถูก ignore |
| commit ผิด แต่ควรเก็บประวัติ | `git revert <commit>` | commit ที่ตามมา |
| ต้องการไฟล์เดียวจาก commit เก่า | `git restore --source=<commit> -- path` | staging area |
| ทั้ง branch ไปต่อไม่ได้ | commit หรือ stash แล้ว `git switch -` | branch นั้น ซึ่งกลับไปดูได้ |

### การแก้ที่ยังไม่ commit

[`git restore`](https://git-scm.com/docs/git-restore) แบบไม่มีตัวเลือกจะกู้ working tree จาก staging area หากเครื่องมือ stage การแก้ไปแล้ว จะได้เวอร์ชันที่ stage กลับมา ไม่ใช่เช็กพอยต์ของคุณ

การเพิ่ม `--staged --worktree` จะรีเซ็ตทั้งคู่จาก commit ล่าสุด ไฟล์ใหม่ที่ stage ไปแล้วจะถูกลบด้วยคำสั่งนี้ เพราะ commit ล่าสุดไม่มีมัน มันยังเขียนทับการแก้ที่ยังไม่ commit ของคุณเองด้วย นั่นคือเหตุผลที่ต้องทำเช็กพอยต์ก่อน

### ไฟล์ใหม่

การ restore ไม่ลบไฟล์ที่ไม่ถูกติดตาม [`git clean`](https://git-scm.com/docs/git-clean) ลบ และลบถาวร รัน dry run `git clean -nd` เสมอและอ่านทุกชื่อ อย่าใส่ `-x` โดยไม่คิด เพราะจะลบไฟล์ที่ถูก ignore ด้วย ซึ่งมักเป็นที่เก็บค่าตั้งค่าในเครื่อง

### พักไว้แทนการลบ

[`git stash push -u`](https://git-scm.com/docs/git-stash) บันทึกการเปลี่ยนแปลงที่ติดตามและไฟล์ที่ไม่ถูกติดตาม แล้วทำโฟลเดอร์ให้สะอาด นำกลับด้วย `git stash pop` หาก pop เกิด conflict Git จะเก็บรายการ stash ไว้ จึงไม่มีอะไรหายระหว่างที่คุณแก้

### Commit

[`git revert`](https://git-scm.com/docs/git-revert) บันทึก commit ใหม่ที่กลับผลของ commit ก่อนหน้า ต้องมี working tree ที่สะอาด เนื่องจากประวัติมีแต่เพิ่ม จึงเป็นตัวเลือกที่ถูกสำหรับงานที่ push ไปแล้ว

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) ย้าย branch กลับและเขียนทับไฟล์ที่ติดตาม การเปลี่ยนแปลงที่ยังไม่ commit จะหาย คู่มือยังเตือนว่าอาจเขียนทับไฟล์ที่ไม่ถูกติดตามด้วย ใช้เฉพาะเมื่อตรวจ `git status` แล้วและตั้งใจจริง

## กู้ commit ที่ทิ้งไป

หากคุณ reset จน commit หายไป ดูที่ [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` หมายถึงตำแหน่งที่ HEAD เคยอยู่ก่อนการย้ายหนึ่งครั้ง หลังย้ายหลายครั้งกว่านั้น ให้เลือกบรรทัดที่ถูกจากรายการ reflog อยู่เฉพาะใน clone ของคุณและรายการหมดอายุได้ คู่มือระบุค่าเริ่มต้น 30 วันสำหรับรายการที่เข้าถึงไม่ได้แล้ว และ 90 วันสำหรับรายการที่ยังเข้าถึงได้ มันช่วยเรื่อง commit แต่ไม่ใช่ข้อมูลสำรองของงานที่คุณไม่เคย commit

## พิสูจน์ใน repository ชั่วคราว

บันทึกเป็น `undo_demo.py` ต้องมี Python และโปรแกรม `git` ใช้เฉพาะไลบรารีมาตรฐาน ทำงานออฟไลน์ สร้างโฟลเดอร์ชั่วคราวของตัวเองและลบเมื่อจบ ไม่สนใจค่าตั้งค่า Git ส่วนกลางของคุณ และไม่แตะโครงการของคุณเลย

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

รัน `python3 undo_demo.py` หากสำเร็จจะพิมพ์:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

ดูบรรทัดสุดท้าย สคริปต์เปลี่ยน `.env` และไม่มีขั้นตอนใดนำค่าเก่ากลับมา เพราะ Git ไม่เคยมีมัน หากไฟล์ตั้งค่าสำคัญ ให้คัดลอกไว้นอกโครงการก่อนเซสชันที่เสี่ยง

## สิ่งที่เช็กพอยต์ Git ไม่ครอบคลุม

- ไฟล์ที่ถูก ignore เช่น `.env` หรือฐานข้อมูลในเครื่องที่ระบุใน `.gitignore`
- ทุกอย่างนอกโฟลเดอร์ repository รวมถึงค่าตั้งค่าส่วนกลาง
- ผลของคำสั่ง เช่น การเปลี่ยนฐานข้อมูล อีเมลที่ส่งไป release ที่ deploy แล้ว แพ็กเกจที่ติดตั้ง
- commit ที่ push ไปแล้ว ซึ่งคนอื่นอาจ fetch ไปแล้ว
- ความลับที่รั่ว การลบไฟล์ไม่ได้ทำให้คีย์ปลอดภัยอีกครั้ง ต้องเพิกถอนคีย์

สำหรับเรื่องเหล่านี้ การป้องกันต้องมาก่อน จำกัดสิ่งที่เครื่องมือรันได้ และกันข้อมูลรับรองจริงให้ห่างจากมัน ข้อความที่เครื่องมืออ่านยังอาจพยายามชี้นำมันได้ ซึ่งหน้า [Prompt Injection](@guide:prompt-injection) อธิบายไว้ นิสัยทั่วไปอยู่ใน [ใช้ AI อย่างปลอดภัย](@guide:safety)

## เจาะลึก: เช็กพอยต์ในตัวและกฎของโครงการ

บางเครื่องมือมีจุดกู้คืนของตัวเอง [หน้า checkpointing](https://code.claude.com/docs/en/checkpointing) ของ Claude Code ระบุว่า `/rewind` กู้ไฟล์ที่ถูกแก้ผ่านเครื่องมือแก้ไฟล์ของมัน ไฟล์ที่ถูกเปลี่ยนด้วยคำสั่ง shell เท่านั้นจะไม่ถูกติดตาม และหน้านั้นระบุว่าเช็กพอยต์ไม่ได้ใช้แทน version control เครื่องมืออื่นต่างออกไป จึงควรอ่านเอกสารก่อนพึ่งปุ่ม undo

คุณยังเขียนกฎ Git ไว้ตรงที่เครื่องมืออ่านได้ เช่น "อย่า commit หรือ push โดยไม่ถาม" [คู่มือตั้งค่า CLAUDE.md](@guide:claude-md-project-setup) แสดงวิธีสำหรับเครื่องมือหนึ่ง คำสั่งไม่ใช่กุญแจล็อก จึงยังต้องตรวจ `git log` หลังจากนั้น [ชีตสรุป Claude Code](@res:claude-code) รวมคำสั่งในเซสชันไว้คู่กับนิสัยการใช้ Git

## คำถามที่พบบ่อย

### ต้องมี GitHub สำหรับเรื่องนี้ไหม

ไม่ต้อง คำสั่งทุกคำสั่งในหน้านี้ใช้ได้ใน repository ในเครื่องที่เริ่มด้วย `git init` remote เพิ่มสำเนาไว้ที่อื่น ซึ่งช่วยได้ถ้าดิสก์เสีย แต่มีเฉพาะสิ่งที่คุณ push ไป

### restore, revert และ reset ต่างกันอย่างไร

`restore` เปลี่ยนเนื้อหาไฟล์ `revert` เพิ่ม commit ใหม่ที่ยกเลิก commit ก่อนหน้า `reset` ย้ายตัวชี้ branch และเมื่อใส่ `--hard` จะเขียนทับไฟล์ของคุณด้วย

### ควรให้เครื่องมือ AI รันคำสั่ง Git ไหม

คำสั่งอ่านอย่าง `git status` และ `git diff` เสี่ยงต่ำ คิดก่อนอนุญาต `commit` และเข้มงวดกับ `push`, `reset` และ `clean` เพราะผลของมันย้อนกลับยากหรือย้อนไม่ได้

### ถ้าลืมทำเช็กพอยต์จะย้อนได้ไหม

ได้บางส่วน ไฟล์ที่ติดตามกลับไปยัง commit ล่าสุดได้ แต่จะทิ้งงานของคุณเองที่ยังไม่ commit ในไฟล์เหล่านั้นด้วย รัน `git stash push -u` ก่อนเพื่อไม่ให้อะไรหาย แล้วค่อยเลือกเอาสิ่งที่ต้องการ
