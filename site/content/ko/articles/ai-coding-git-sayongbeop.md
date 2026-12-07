---
id: git-for-ai-coding
title: AI 코딩을 위한 Git: 체크포인트와 안전한 되돌리기
description: AI 코딩 도구용 Git 기초: 에이전트를 실행하기 전에 체크포인트를 커밋하고, 편집, 새 파일, 잘못된 커밋을 알맞은 명령으로 되돌리세요.
order: 220
category: workflows
tags: git|코딩|되돌리기
tagkeys: git|coding
flow: 체크포인트>도구에게 맡기기>diff 읽기>유지 또는 취소>검증
glance: 도구 실행 전=브랜치에서 커밋|새 파일=restore는 남겨 둠|보호 안 됨=무시 파일
anchors: AI 코딩 git|AI 코드 변경 되돌리기|AI 실행 전 git 체크포인트|git restore revert 차이
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: 초급
value: 상황별 되돌리기 표와, 각 되돌리기 명령이 무엇을 남기는지까지 임시 저장소에서 증명하는 표준 라이브러리 Python 데모.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AI 코딩 도구를 안전하게 쓰려면 **도구가 손대기 전에 작업 상태를 커밋하고, 별도 브랜치에서 작업하고, diff를 읽은 다음 유지하거나 되돌리세요.** 추적 파일의 커밋하지 않은 편집은 `git restore`를 써요. 새 파일은 `git clean -n`으로 미리 보세요. 이미 만든 커밋은 `git revert`를 써요. 커밋이 여러분의 체크포인트예요. Git이 추적하지 않는 것은 그 바깥이에요.

이 글은 Git만 다루므로 폴더 안의 파일을 편집하는 모든 도구에 적용돼요. 도구별 안내는 [Claude Code 첫 세션](@guide:claude-code)을 보세요. 변경이 괜찮은지 판단하려면 [AI가 작성한 코드 리뷰하는 법](@guide:review-ai-code)을 읽으세요.

## 도구를 실행하기 전에 체크포인트 만들기

프로젝트 폴더에서 다음을 실행하세요.

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

두 번째 `git status`가 중요해요. `git add -A`는 무시되지 않는 모든 변경을 스테이징하므로, 커밋하기 전에 목록을 읽으세요. `.env` 파일, 키, 큰 데이터 파일이 보이면 `git restore --staged <file>`로 스테이징을 해제하고 `.gitignore`에 추가하세요. 아직 커밋이 없는 새 저장소에서는 이 명령이 복원할 원본이 없으니 대신 `git rm --cached <file>`을 쓰세요. 키를 이미 커밋했을 때의 대처는 [API 키 안전하게 보관하는 법](@guide:api-key-safety)에서 설명해요.

커밋할 것이 없다면 체크포인트는 이미 있어요. 최신 커밋이에요. `git log --oneline -1`로 짧은 해시를 적어 두세요. 새 브랜치를 쓰면 도구가 실험하는 동안 메인 라인은 그대로예요.

요청은 작게 유지하세요. 커밋 하나에 작업 하나면, 통째로 받거나 버려야 하는 큰 변경 대신 돌아갈 지점이 여러 개 생겨요.

## 실제로 무엇이 바뀌었는지 보기

```bash
git status --short
git diff HEAD
git diff --staged
```

[git diff 설명서](https://git-scm.com/docs/git-diff)에 따르면 그냥 `git diff`는 파일과 스테이징 영역을, `--staged`는 스테이징 영역과 마지막 커밋을 비교하고, `git diff HEAD`는 둘을 함께 보여 줘요. 어느 것도 추적되지 않는 파일은 보여 주지 않아요. 새 파일은 `git status`에는 나오지만 diff에는 없어요. `git add -N <file>`로 표시하면 내용이 보여요. **그다음 `git restore --staged <file>`을 실행해 표시를 없애세요.** 표시가 있는 동안 Git은 파일을 스테이징 영역의 일부로 취급해요. `git restore --staged --worktree`와 `git reset --hard`는 디스크에서 삭제하고, `git stash`는 실패해요.

셸 명령을 실행하는 도구는 스스로 커밋할 수도 있어요. `git log --oneline`도 확인하세요. 작업이 이미 브랜치에 커밋됐다면 `git diff <checkpoint>..HEAD`로 체크포인트와 비교하세요.

## 피해에 맞는 되돌리기 고르기

| 상황 | 명령 | 남는 것 |
| --- | --- | --- |
| 추적 파일 하나가 잘못됨, 커밋 전 | `git restore --staged --worktree -- path` | 나머지 모든 변경 |
| 추적 파일의 모든 편집이 잘못됨 | `git restore --staged --worktree -- .` | 추적되지 않는 파일과 무시 파일 |
| 원치 않는 새 파일 | `git clean -nd` 후 `git clean -fd` | 무시 파일 |
| 아직 모르겠지만 깨끗한 폴더가 필요 | `git stash push -u` | 무시 파일 |
| 잘못된 커밋, 기록은 남겨야 함 | `git revert <commit>` | 이후 커밋 |
| 예전 커밋의 파일 하나가 필요 | `git restore --source=<commit> -- path` | 스테이징 영역 |
| 브랜치 전체가 막다른 길 | commit 또는 stash 후 `git switch -` | 나중에 다시 볼 수 있는 브랜치 |

### 커밋하지 않은 편집

옵션 없는 [`git restore`](https://git-scm.com/docs/git-restore)는 스테이징 영역에서 작업 트리를 복원해요. 도구가 편집을 이미 스테이징했다면 체크포인트가 아니라 스테이징된 버전이 돌아와요. `--staged --worktree`를 붙이면 둘 다 마지막 커밋 상태로 되돌려요. 이미 스테이징된 새 파일은 마지막 커밋에 없으므로 이 명령으로 삭제돼요. 본인의 커밋하지 않은 편집도 덮어쓰니, 체크포인트가 먼저인 이유예요.

### 새 파일

restore는 추적되지 않는 파일을 지우지 않아요. [`git clean`](https://git-scm.com/docs/git-clean)은 지우며, 되돌릴 수 없어요. 항상 `git clean -nd`로 모의 실행하고 이름을 하나씩 읽으세요. `-x`를 무심코 붙이지 마세요. 무시 파일까지 지우는데, 로컬 설정이 흔히 거기 있어요.

### 삭제 대신 보관하기

[`git stash push -u`](https://git-scm.com/docs/git-stash)는 추적 중인 변경과 추적되지 않는 파일을 저장한 뒤 폴더를 깨끗이 해요. `git stash pop`으로 다시 꺼내세요. pop에서 충돌이 나면 Git은 stash 항목을 남겨 두므로, 해결하는 동안 아무것도 사라지지 않아요.

### 커밋

[`git revert`](https://git-scm.com/docs/git-revert)는 이전 커밋을 뒤집는 새 커밋을 기록해요. 작업 트리가 깨끗해야 해요. 기록에 추가만 하므로 이미 push한 작업에는 이것이 맞아요.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset)은 브랜치를 뒤로 옮기고 추적 파일을 덮어써요. 커밋하지 않은 변경은 사라져요. 설명서는 추적되지 않는 파일도 덮어쓸 수 있다고 경고해요. `git status`를 확인했고 정말 원할 때만 쓰세요.

## 버린 커밋 되찾기

reset으로 커밋을 없앴다면 [reflog](https://git-scm.com/docs/git-reflog)를 보세요.

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}`은 HEAD가 한 번 이동하기 전에 있던 곳이에요. 더 이동했다면 목록에서 맞는 줄을 고르세요. reflog는 내 클론에만 있고 항목은 만료돼요. 설명서에는 기본값으로 도달 불가능한 항목은 30일, 도달 가능한 항목은 90일로 나와 있어요. 커밋에는 도움이 되지만 한 번도 커밋하지 않은 작업의 백업은 아니에요.

## 일회용 저장소에서 증명하기

아래를 `undo_demo.py`로 저장하세요. Python과 `git`이 필요하고, 표준 라이브러리만 쓰며, 오프라인으로 동작하고, 자체 임시 폴더를 만들었다가 끝에 삭제해요. 전역 Git 설정은 무시하고 여러분의 프로젝트는 건드리지 않아요.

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

`python3 undo_demo.py`를 실행하세요. 성공하면 다음이 출력돼요.

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

마지막 줄을 보세요. 스크립트가 `.env`를 바꿨지만 어떤 단계도 예전 값을 돌려놓지 못했어요. Git에 그 값이 없었기 때문이에요. 중요한 설정 파일이라면 위험한 세션 전에 프로젝트 밖에 복사해 두세요.

## Git 체크포인트가 보호하지 않는 것

- `.gitignore`에 적힌 `.env`나 로컬 데이터베이스 같은 무시 파일.
- 전역 설정을 포함해 저장소 폴더 밖의 모든 것.
- 명령의 결과: 데이터베이스 변경, 보낸 메일, 배포한 릴리스, 설치한 패키지.
- 이미 push되어 다른 사람이 가져갔을 수 있는 커밋.
- 유출된 비밀 값. 파일을 지워도 키는 안전해지지 않으니 폐기하세요.

이런 것은 방어가 더 앞에 있어야 해요. 도구가 실행할 수 있는 것을 제한하고 실제 자격 증명은 멀리 두세요. 도구가 읽는 텍스트가 도구를 조종하려 할 수도 있는데, [프롬프트 인젝션](@guide:prompt-injection) 글에서 설명해요. 일반적인 습관은 [AI 안전하게 쓰기](@guide:safety)에 있어요.

## 더 깊이 알아보기: 내장 체크포인트와 프로젝트 규칙

자체 복원 지점을 두는 도구도 있어요. Claude Code의 [checkpointing 페이지](https://code.claude.com/docs/en/checkpointing)는 `/rewind`가 파일 편집 도구로 편집한 파일을 복원한다고 해요. 셸 명령으로만 바뀐 파일은 추적되지 않으며, 체크포인트는 버전 관리를 대신하지 않는다고 적혀 있어요. 다른 도구는 다를 수 있으니 되돌리기 버튼에 의존하기 전에 문서를 읽으세요.

도구가 읽는 곳에 Git 규칙을 적을 수도 있어요. 예를 들어 "묻지 않고 커밋하거나 push하지 마"처럼요. [CLAUDE.md 설정 안내](@guide:claude-md-project-setup)는 한 도구에서의 방법을 보여 줘요. 지시는 자물쇠가 아니니 이후에도 `git log`를 확인하세요. [Claude Code 치트시트](@res:claude-code)에는 세션 명령과 Git 습관이 나란히 정리돼 있어요.

## 자주 묻는 질문 (FAQ)

### 이걸 하려면 GitHub가 필요한가요?

아니에요. 여기의 모든 명령은 `git init`으로 시작한 로컬 저장소에서 동작해요. 원격 저장소는 다른 곳에 사본을 더해 디스크 고장에 도움이 되지만, push한 것만 담겨요.

### restore, revert, reset의 차이는 뭔가요?

`restore`는 파일 내용을 바꿔요. `revert`는 이전 커밋을 취소하는 새 커밋을 추가해요. `reset`은 브랜치 포인터를 옮기고, `--hard`면 파일도 덮어써요.

### AI 도구가 Git 명령을 실행하게 해도 되나요?

`git status`, `git diff` 같은 읽기 명령은 위험이 낮아요. `commit`은 허용하기 전에 생각해 보고, `push`, `reset`, `clean`은 엄격하게 하세요. 결과를 되돌리기 어렵거나 불가능해요.

### 체크포인트를 깜빡했는데 되돌릴 수 있나요?

일부는요. 추적 파일은 마지막 커밋으로 되돌릴 수 있지만, 그 안의 커밋하지 않은 내 작업도 버려져요. 아무것도 잃지 않게 먼저 `git stash push -u`를 실행하고 필요한 것을 골라 내세요.
