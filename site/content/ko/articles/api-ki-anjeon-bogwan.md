---
id: api-key-safety
title: API 키 안전하게 보관하는 법과 유출됐을 때 대처법
description: API 키를 안전하게 보관하는 방법: 환경 변수, .env 파일, Git 점검, 키 교체, 유출 대응을 바로 실행할 수 있는 표준 라이브러리 Python 스캐너와 함께 정리했어요.
order: 211
category: workflows
tags: API 키|보안|Git
tagkeys: api-keys|ai-security
flow: 키를 코드에서 빼기>.env 무시하기>파일과 기록 검사>키 권한 제한>교체 또는 폐기
glance: 유출된 키=먼저 폐기|.gitignore=추적하지 않는 파일에만 적용|공유=이름만, 값은 절대 안 됨
anchors: API 키 안전하게 보관|API 키 유출|.env 파일 git|API 키 교체
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: 초급
value: 일치한 값을 절대 출력하지 않는 표준 라이브러리 스캐너, 이미 추적 중인 .env를 위한 검증된 Git 순서, 유출 대응 절차.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

프로젝트를 푸시하려는데 코드 안에 API 키가 있는 것을 발견했어요. API 키를 안전하게 보관하려면 **소스 코드에 넣지 말고, 환경 변수나 비밀 관리 도구에서 읽고, 키가 담긴 파일은 절대 커밋하지 않고, 각 키에는 가능한 한 최소한의 권한만 주세요**. 키가 이미 커밋, 채팅, 스크린샷에 들어갔다면 먼저 폐기하세요. 뒷정리는 그다음이에요.

API 키는 프로그램용 비밀번호처럼 작동해요. 키를 가진 사람은 그 키의 권한 안에서 나인 것처럼 행동할 수 있어요. 내 계정에 요금이 청구되거나 데이터에 접근당할 수 있다는 뜻이에요.

## 키를 둘 곳 고르기

| 위치 | 적합한 경우 | 주요 약점 |
| --- | --- | --- |
| 소스 코드에 직접 입력 | 없음 | 모든 복사본과 커밋에 함께 퍼짐 |
| 환경 변수 | 로컬 스크립트, 간단한 서비스 | 해당 프로세스와 자식 프로세스에 보임 |
| Git이 무시하는 `.env` 파일 | 개발자 한 명의 컴퓨터 | 디스크에 남는 평문 파일 |
| 비밀 관리 도구 | 팀과 운영 환경 | 설정이 더 필요하고 자체 접근 규칙이 있음 |

환경 변수는 하드코딩보다 한 단계 나은 방법이지만 금고는 아니에요. [OWASP 치트 시트](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)는 프로세스 목록, 자식 프로세스, 로그, 크래시 덤프를 통해 노출될 수 있다고 경고해요. 운영 환경에서는 전용 비밀 관리 도구를 쓸 만한 가치가 있어요.

## 환경 변수 사용하기

bash나 zsh에서는 다음 명령이 키를 화면에 보여 주지 않고, 값을 명령 기록에 남기지 않고 읽어요.

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

첫 줄 다음에 키를 붙여 넣고 Enter를 누르세요. 변수는 그 셸 세션 동안 유지돼요. PowerShell에서는 `$env:DEMO_API_KEY = "YOUR_KEY_HERE"`가 같은 일을 하지만, 기록에 그 줄이 남을 수 있어요.

Python에서는 변수를 읽고, 없으면 바로 멈추세요.

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

[os 문서](https://docs.python.org/3/library/os.html)에 설명된 대로 Python은 인터프리터가 시작할 때 `os.environ`을 가져와요. 나중에 다른 창에서 설정한 변수는 이미 실행 중인 프로그램에 나타나지 않아요.

확인하려고 키를 출력하지 마세요. 존재하는지 여부만 출력하세요.

## 커밋하지 않고 .env 파일 쓰기

`.env` 파일은 `NAME=value` 형식의 줄을 모은 것이에요. Python 표준 라이브러리는 이 파일을 대신 불러오지 않아요. POSIX 셸에서는 단순한 파일을 이렇게 불러올 수 있어요.

```bash
set -a
. ./.env
set +a
```

셸은 이 파일을 코드로 실행하므로, 직접 작성했거나 전부 확인한 파일만 불러오세요. 공백이나 셸 기호가 들어간 값은 따옴표로 감싸세요.

그리고 첫 커밋 전에 파일을 보호하세요.

```text
# .gitignore
.env
.env.*
!.env.example
```

`DEMO_API_KEY=YOUR_KEY_HERE`처럼 이름과 가짜 값만 담은 `.env.example`을 커밋하세요. 팀원은 어떤 변수가 필요한지 알 수 있고, 비밀은 전혀 옮겨지지 않아요.

### 함정: Git이 이미 추적하는 파일

[gitignore 문서](https://git-scm.com/docs/gitignore)에 따르면 이미 추적 중인 파일은 영향을 받지 않아요. 나중에 `.env`를 `.gitignore`에 추가해도 아무것도 바뀌지 않아요. 다음처럼 확인하고 고치세요.

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

가짜 키를 넣은 임시 저장소에서 실행해 봤어요. 파일이 추적 중이어서 첫 번째 확인은 아무것도 출력하지 않았어요. `git rm --cached` 후에는 두 번째 확인이 일치한 규칙을 출력했어요. 로그에는 예전 커밋이 여전히 보였어요. **파일 추적을 해제해도 기록에서는 지워지지 않아요.** 제거를 커밋하고, 저장소가 한 번이라도 공유된 적이 있다면 그 기록 속 키는 모두 유출된 것으로 간주하세요. 팀원에게 먼저 알리세요. 그 커밋을 pull하면 Git이 각자의 `.env` 파일을 삭제할 수 있으니 백업해 둬야 해요.

## 푸시하기 전에 파일 검사하기

이 스크립트는 표준 라이브러리만 써요. 흔한 키 형태를 찾아 파일, 줄 번호, 종류를 알려 줘요. 일치한 문자열은 절대 출력하지 않아요. 프로젝트 바깥에 `keyscan.py`로 저장하세요.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

인수 없이 실행하면 누가 봐도 가짜인 키를 담은 임시 파일로 자체 테스트를 해요.

```bash
python3 keyscan.py
```

실행 결과는 이랬어요.

```text
app.py:2: prefixed key
self-test passed
```

이제 프로젝트를 대상으로 실행하세요.

```bash
python3 keyscan.py path/to/project
```

종료 코드 1은 검토할 줄이 있다는 뜻이에요. 오탐과 누락이 모두 생길 수 있다고 생각하세요. 이 스크립트는 몇 가지 형태만 알고, 큰 파일은 건너뛰며, 실제 `.env` 파일은 일부러 건너뛰어요. 읽는 것은 작업 폴더이지 Git 기록이 아니에요. 검사 대상 폴더 안에 스크립트를 저장하면 스크립트 자체의 가짜 테스트 키가 표시돼요.

기록에서 특정 문자열을 찾으려면 Git의 `-S` 옵션이 있어요. 그 문자열의 등장 횟수를 바꾼 커밋을 찾아 줘요.

```bash
git log --all --oneline -S"sk-FAKE"
```

비밀이 아닌 짧은 접두사로 검색하세요. 실제 키 전체를 명령에 입력하면 셸 기록에 남아요.

## 키가 유출됐다면 이 순서로

- 제공업체 대시보드에서 **키를 폐기하거나 교체**하세요. [GitHub 안내](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)는 이 단계를 어떤 기록 정리보다 앞에 둬요.
- 필요한 권한만 가진 **새 키를 만들고**, 그 키를 쓰는 곳을 갱신하세요.
- 내가 하지 않은 요청이 있는지 **사용량과 로그를 확인**하세요. 있다면 제공업체에 연락하세요.
- 현재 파일, 로그, 티켓, 채팅 메시지에서 **비밀을 제거**하세요.
- **기록을 어떻게 할지 결정**하세요. 기록을 다시 쓰는 것은 번거롭고, 예전 키가 죽은 뒤에는 선택 사항이에요.
- 같은 경로로 다시 새지 않도록 **방지책을 추가**하세요.

기록을 다시 쓸 때 GitHub는 별도 도구인 `git-filter-repo`를 문서로 안내해요. 실행하기 전에 페이지 전체를 읽으세요. 커밋 해시가 바뀌고, 오래된 복제본이 데이터를 다시 밀어 올릴 수 있어요. 포크, 복제본, 캐시된 화면에 사본이 남을 수도 있어요. 따라서 파일이나 커밋을 삭제하는 것은 키 폐기를 절대 대신하지 못해요.

## 필요해지기 전에 교체 계획 세우기

교체(rotation)는 키를 의도적으로 바꾸는 일이에요. 차분한 절차는 이래요. 새 키를 만들고, 배포하고, 요청이 성공하는지 확인한 뒤, 예전 키를 폐기해요. 유출이 의심되면 겹치는 기간을 건너뛰고, 뭔가 고장 나더라도 즉시 폐기하세요.

키마다 이름, 어떤 서비스가 쓰는지, 담당자, 보관 위치를 적어 두세요. 값은 절대 적지 마세요. 그리고 위험에 맞는 검토 날짜를 정하세요. OWASP는 키의 권한과 노출 정도에 맞춰 교체 주기를 정하라고 권해요.

## 더 깊이 알아보기

**피해 범위를 좁히세요.** 프로젝트마다, 사람마다 키를 하나씩 쓰세요. 제공업체가 지원하면 지출 한도를 설정하고, 한도가 요청을 차단하는지 알림만 보내는지 확인하세요. [OpenAI의 조언](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety)은 만료일과 IP 허용 목록도 다뤄요.

**키를 클라이언트에 두지 마세요.** 브라우저나 모바일 앱에 실려 나간 것은 무엇이든 추출할 수 있어요. 앱과 제공업체 사이에 내 서버를 두세요.

**플랫폼도 감시하게 하세요.** GitHub에 따르면 [비밀 검사(secret scanning)](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)는 공개 저장소의 전체 기록을 무료로 검사해요. [푸시 보호](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)는 지원하는 종류의 비밀이 담긴 푸시를 차단할 수 있어요. 모든 비밀을 알아보지는 못하고, 차단은 우회할 수 있어요.

**AI 도구를 조심하세요.** 코딩 도우미는 프로젝트의 파일을 읽을 수 있어요. [Claude Code](@guide:claude-code)에서는 거부(deny) 규칙으로 `.env` 읽기를 막을 수 있어요. [CLAUDE.md 프로젝트 설정](@guide:claude-md-project-setup)과 [Claude Code 치트 시트](@res:claude-code)도 참고하세요. 규칙은 그 도구의 읽기를 제한할 뿐, 실행을 허용한 모든 프로그램을 제한하지는 않아요. 도구 서버에 관해서는 [MCP 설정 오류](@guide:mcp-config-errors) 글에서 값을 공유하지 않고 설정을 공유하는 방법을 보여 줘요. 에이전트가 읽는 콘텐츠에는 악의적인 지시가 담길 수 있으니 [프롬프트 인젝션](@guide:prompt-injection)도 읽어 보세요.

## 이 조언이 맞지 않는 경우

이 글은 개인과 소규모 팀에 맞아요. 규제 대상이거나 큰 조직에는 보통 비밀 보관, 교체, 사고 보고에 대한 의무 규칙이 있어요. 그 규칙을 따르고, 유출은 보안팀에 빨리 알리세요. 이 스캐너는 학습용 도구이며, 관리되는 스캐너를 대신하지 않아요. 더 넓은 습관은 [AI 안전하게 사용하기](@guide:safety)와 [안전한 AI 사용 체크리스트](@res:safety)를 보세요.

## 자주 묻는 질문 (FAQ)

### 비공개 저장소는 키를 두기에 안전한가요?

아니요. 협업자, 연동 서비스, 로컬 복제본이 모두 사본을 가져요. 저장소가 나중에 공개될 수도 있어요.

### 커밋을 바로 지웠는데도 교체해야 하나요?

네. 그 사이에 누가 복사했는지 알 수 없어요. 폐기해야 그 사본이 쓸모없어져요.

### .env 파일을 암호화하면 충분한가요?

디스크 분실이나 공유 폴더에는 도움이 돼요. 하지만 프로그램에는 평문 값이 필요하고, 복호화 키도 안전한 곳에 있어야 해요.

### 동료에게 채팅으로 키를 보내도 되나요?

피하세요. 사람마다 별도 키를 주거나, 접근 기록이 남는 비밀 관리 도구로 공유하세요.

### 로그에는 무엇을 남겨야 하나요?

변수 이름과 존재 여부예요. 값은 절대 안 되고, 전체 요청 헤더도 주의하세요.
