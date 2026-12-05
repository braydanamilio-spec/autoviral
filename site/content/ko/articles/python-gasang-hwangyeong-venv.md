---
id: python-venv
title: AI 스크립트 실행을 위한 파이썬 가상 환경(venv)
description: 시스템 파이썬을 건드리지 않고 가상 환경에서 AI 스크립트를 실행하세요. 결정 트리, 정확한 명령어, 오프라인 확인 프로그램을 정리했어요.
order: 230
category: workflows
tags: 코딩|초보자|Python
tagkeys: coding|beginners
flow: 결정하기>venv 만들기>활성화>설치>목록 저장
glance: 만들기=python3 -m venv .venv|확인=sys.prefix != sys.base_prefix|고장 나면=삭제 후 다시 만들기
anchors: 파이썬 가상 환경|python venv|externally managed environment|pip install AI 스크립트
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: 초급
value: venv, pipx, 아무것도 안 쓰기 중에서 고르는 결정 트리와, 어떤 인터프리터가 격리됐는지 증명하는 실행 가능한 오프라인 스크립트.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

흔한 실수는 AI 스크립트를 위한 `pip install`을 컴퓨터가 이미 쓰고 있는 파이썬에 바로 실행하는 거예요. 해결책은 **프로젝트마다 전용 가상 환경을 주는 것**이에요. 프로젝트 폴더에서 `python3 -m venv .venv`로 만들고, `source .venv/bin/activate`(Windows: `.venv\Scripts\activate`)로 활성화한 뒤, `python -m pip install`로 설치하세요. 문제가 생기면 `.venv`를 삭제하고 다시 만드세요.

가상 환경은 설치한 패키지를 위한 자체 공간이 있는 폴더예요. [Python venv 문서](https://docs.python.org/3/library/venv.html)에 따르면 기본적으로 기본 설치의 패키지와 격리돼요. 그래서 한 프로젝트가 다른 프로젝트가 보는 것을 바꾸지 않고 필요한 버전의 라이브러리를 가질 수 있어요.

보안 샌드박스는 아니에요. 그 안의 스크립트도 여러분의 권한으로 파일을 읽고 네트워크를 쓸 수 있어요. 실행하기 전에 [AI가 작성한 코드를 리뷰](@guide:review-ai-code)하세요.

## 무엇이 필요한지 정하기

질문을 차례로 따라가다가 처음 "예"가 나오면 멈추세요.

```text
1. 어디서나 쓰고 싶은 명령줄 앱(라이브러리가 아님)을 설치하나요?
   예 -> pipx 고려
2. pip이 "externally managed" 메시지를 내며 거부했나요?
   예 -> venv를 만들고, 억지로 설치하지 않기
3. 한 번 쓰고 버릴 실험인가요?
   예 -> 임시 폴더에 venv를 만들고 나중에 삭제
4. 스크립트가 표준 라이브러리 밖의 것을 import 하나요?
   예 -> 프로젝트마다 venv 하나
5. 표준 라이브러리만 쓰나요?
   예 -> venv는 선택 사항
```

| 상황 | 선택 | 이유 |
| --- | --- | --- |
| 라이브러리로 AI 서비스를 호출하는 스크립트 | 프로젝트 안의 venv | 버전이 프로젝트에 머묾 |
| 두 프로젝트가 같은 라이브러리의 다른 버전이 필요 | venv 두 개 | 환경 하나는 버전 하나만 담음 |
| 포매터 같은 완성된 도구 | pipx | 앱마다 환경을 만들어 줌 |
| 표준 라이브러리만 쓰는 짧은 스크립트 | 없어도 되거나 venv | 설치할 것이 없음 |

[pipx](https://pipx.pypa.io/stable/)는 명령어로 실행하는 애플리케이션용이에요. 내 코드가 라이브러리를 import 하는 프로젝트 환경을 대신하지는 못해요.

## 환경 만들고 활성화하기

macOS와 Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

예전 명령 프롬프트에서는 `.venv\Scripts\activate.bat`을 실행하세요. fish 셸에서는 `source .venv/bin/activate.fish`를 쓰세요. `requests`는 예시 패키지일 뿐이며 설치하려면 네트워크 연결이 필요해요.

PowerShell이 활성화 스크립트 실행을 거부하면, Python 문서는 사용자 계정에 허용이 필요할 수 있다고 안내해요.

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

이 명령은 내 계정의 Windows 보안 설정을 바꿔요. 업무용 컴퓨터라면 먼저 관리자에게 문의하거나, 아래 설명처럼 활성화를 건너뛰세요.

작업을 마치면 `deactivate`를 입력하세요. 다음번에는 다시 활성화만 하면 되고, 새로 만들거나 다시 설치하지 않아도 돼요.

그냥 `pip` 대신 `python -m pip`을 쓰는 것은 좋은 습관이에요. `python`이 가리키는 바로 그 인터프리터에 설치되므로 한 가지만 확인하면 돼요.

## 활성화가 걸리적거리면 건너뛰기

활성화는 터미널을 위한 편의 기능이에요. 문서에 따르면 대신 환경의 인터프리터를 전체 경로로 호출할 수 있어요.

```bash
.venv/bin/python my_script.py
```

Windows에서는 경로가 `.venv\Scripts\python.exe`예요. 아무도 `activate`를 입력하지 않는 예약 작업이나 편집기 작업에서 편리해요. 편집기에서는 `.venv` 안의 인터프리터를 선택해, 실행 버튼이 터미널과 같은 것을 쓰게 하세요.

## 실제로 어떤 파이썬을 쓰는지 확인하기

"모듈을 찾을 수 없음" 혼란의 대부분은 설치한 인터프리터와 실행하는 인터프리터가 달라서 생겨요. 문서에 나온 판별법은 가상 환경 안에서는 `sys.prefix`가 `sys.base_prefix`와 다르다는 것이에요.

아래 프로그램은 표준 라이브러리만 쓰고 오프라인에서 작동해요. 현재 인터프리터가 venv 안에 있는지 알려 주고, pip 없는 임시 환경을 만들어 그 인터프리터에게 같은 질문을 한 뒤 삭제해요. `venv_check.py`로 저장하세요.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

`python3 venv_check.py`를 실행하세요. 활성화하지 않은 일반 인터프리터에서 시작하면 출력은 이래요.

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

환경 안에서 실행하면 첫 줄이 `True`가 돼요. 셋째 줄은 시스템 전역 패키지가 새 환경에서는 보이지 않는다는 뜻이에요.

## 의존성 저장하고 다시 구성하기

환경은 언제든 버릴 수 있어요. 문서는 옮기거나 복사하지 말고 Git에 올리지도 말라고 해요. 보관할 것은 패키지 목록이에요.

```bash
python -m pip freeze > requirements.txt
# 나중에, 또는 다른 컴퓨터에서, 새 venv 안에서
python -m pip install -r requirements.txt
```

[pip freeze 참고 문서](https://pip.pypa.io/en/stable/cli/pip_freeze/)에 따르면 출력은 설치된 패키지를 requirements 형식으로 나열한 거예요. 잠금 파일도 아니고 의존성 해석기의 결과도 아니라고 해요. 한 시스템에서 만든 목록은 다른 시스템에서 수정이 필요할 수 있어요.

Python 3.13부터 `venv`는 환경 안에 Git용 `.gitignore`를 써 줘요. 이전 버전이라면 프로젝트의 ignore 파일에 `.venv/`를 추가하세요. 체크포인트는 [AI 코딩을 위한 Git](@guide:git-for-ai-coding)을 보세요.

AI 스크립트는 흔히 API 키가 필요해요. 코드나 `requirements.txt`에 쓰지 말고 `.venv` 안에도 두지 마세요. [API 키 안전하게 보관하는 법](@guide:api-key-safety)을 따르세요.

## pip이 외부에서 관리되는 환경이라고 할 때

일부 운영체제는 pip이 가상 환경 밖에서 설치하지 못하도록 파이썬에 표시를 해 둬요. [패키징 명세](https://packaging.python.org/en/latest/specifications/externally-managed-environments/)는 그 패키지들을 다른 도구, 보통 시스템 패키지 관리자가 소유한다고 설명해요.

`--break-system-packages`에 손대지 마세요. 명세는 이 강제 옵션을 위험한 것으로 보며, 도구를 섞으면 최악의 경우 운영체제가 망가질 수 있다고 경고해요. 대신 venv를 만드세요. 명령줄 앱에는 pipx를 쓰세요.

권한 오류를 피하려고 `sudo pip install`을 쓰는 것도 삼가세요. 시스템이 관리한다고 여기는 위치에 파일을 넣게 돼요.

## 흔한 문제 해결하기

| 증상 | 가능성 높은 원인 | 해결 방법 |
| --- | --- | --- |
| 설치 후에도 `ModuleNotFoundError` | 다른 인터프리터에 설치됨 | 확인 프로그램 실행 후 `python -m pip`으로 재설치 |
| 폴더 이름을 바꾸니 환경이 고장 남 | 환경은 옮길 수 없음 | `.venv` 삭제, 다시 만들고 목록으로 재설치 |
| 파이썬 업그레이드 후 작동 안 함 | 예전 기본 파이썬을 가리킴 | 다시 만들기 |
| macOS나 Linux에서 `python`을 못 찾음 | 명령어가 `python3`임 | `python3`로 생성. 활성화 후에는 `python` 사용 가능 |
| 패키지 빌드 중 설치 실패 | 파이썬 버전 또는 빌드 도구 | 첫 오류 줄과 패키지 요구 사항 읽기 |

AI 도구에 도움을 요청할 때는 정확한 오류와 `python --version` 출력을 함께 주세요. 키와 개인 경로는 먼저 지우세요.

## 누군가 준 스크립트를 실행하기 전에

동료, 튜토리얼, 어시스턴트 중 어디서 왔든 새 스크립트는 이 순서로 다루세요.

첫째, 맨 위의 import 줄을 읽으세요. 표준 라이브러리에 속하지 않는 것은 설치해야 하므로, 환경이 필요한지부터 알 수 있어요. 설치하는 이름과 import 하는 이름이 다를 수 있다는 점에 유의하세요. 설치 이름은 추측하지 말고 라이브러리의 공식 문서에서 확인하세요.

둘째, 설치하기 전에 패키지 이름을 하나씩 살펴보세요. 잘못 입력했거나 지어낸 이름은 존재하지 않을 수도, 신뢰할 생각이 없는 누군가의 것일 수도 있어요. 가상 환경은 나쁜 패키지로부터 보호해 주지 않아요.

셋째, 환경을 만들고 스크립트에 필요한 것만 설치한 뒤 데이터 사본으로 실행하세요. 잘 되면 사용한 파이썬 버전을 짧게 적어 패키지 목록을 코드 옆에 저장하세요. 6개월 뒤의 나를 포함해 다음 사람이 추측하지 않아도 돼요.

## 핵심 정리

- 프로젝트 하나에 `.venv` 폴더 하나, 첫 설치 전에 만들기.
- 어느 인터프리터에 설치되는지 알 수 있게 `python -m pip`으로 설치하기.
- `requirements.txt`는 보관하고 `.venv`는 버려도 되는 것으로 여기기.
- 가상 환경은 패키지를 분리할 뿐 권한을 분리하지 않아요.
- 시스템이 관리하는 파이썬에 억지로 설치하지 않기.

## 더 깊이 알아보기

**격리가 기대는 것.** 환경에는 `pyvenv.cfg` 파일이 있어요. `--system-site-packages`로 만들지 않았다면 `include-system-site-packages` 항목은 `false`예요.

**처음부터 최신 pip.** `python3 -m venv --upgrade-deps .venv`는 환경을 만들면서 pip을 업그레이드해요. 네트워크 연결이 필요해요.

**다음에 볼 것.** 스크립트가 호스팅 모델을 호출한다면 [429 오류에 대비한 백오프 재시도](@guide:rate-limit-429)를 추가하세요. 내 컴퓨터에서 모델을 돌리고 싶다면 [AI 모델 오프라인 실행](@guide:local-llm)을 보세요. 데이터 스크립트라면 [지저분한 CSV 정리](@guide:clean-csv)를 해 보세요. 어시스턴트와 함께 스크립트를 작성한다면 [안전한 첫 Claude Code 세션](@guide:claude-code)으로 시작하세요.

## 자주 묻는 질문 (FAQ)

### 스크립트마다 새 가상 환경이 필요한가요?

아니요. 프로젝트마다 하나를 쓰세요. 같은 라이브러리를 쓰는 여러 스크립트는 환경 하나를 함께 써도 돼요.

### .venv 폴더를 삭제해도 되나요?

네, 내 파일이 그 안에 없다면요. 코드는 `.venv` 밖에 두고 패키지 목록을 보관하면 언제든 다시 만들 수 있어요.

### venv가 다른 버전의 파이썬을 설치하나요?

아니요. 이미 가진 파이썬을 바탕으로 만들어져요. 다른 버전이 필요하면 그 인터프리터를 먼저 설치한 뒤 그것으로 환경을 만드세요.

### 가상 환경이 있으면 정체 모를 스크립트도 안전하게 실행할 수 있나요?

아니요. 패키지만 분리해요. 스크립트와 설치한 패키지는 모두 내 사용자 권한으로 실행돼요.
