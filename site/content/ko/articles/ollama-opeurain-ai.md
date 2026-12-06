---
id: local-llm
title: Ollama로 내 컴퓨터에서 AI 모델 오프라인 실행
description: Ollama로 AI를 오프라인 실행하기: 설치, 모델 받기, 클라우드 기능 끄기, 메모리 사용 확인, 파이썬에서 로컬 API 호출하기.
order: 210
category: basics
tags: Ollama|초보자|오프라인 AI
tagkeys: local-llm|beginners
flow: Ollama 설치>모델 받기>클라우드 끄기>연결 끊고 시험>로컬 API 호출
glance: 로컬 주소=127.0.0.1:11434|인터넷 필요=다운로드할 때|메모리 확인=ollama ps
anchors: AI 오프라인 실행|로컬 LLM|Ollama|내 컴퓨터에서 AI 모델 실행
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: 초보자
value: 원격 모델을 거부하고 속도를 재는 표준 라이브러리 파이썬 클라이언트, 메모리 추정, 오프라인 증명 시험.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

AI 모델을 오프라인으로 실행하려면 **Ollama를 설치하고, 온라인일 때 모델 하나를 내려받고, 클라우드 기능을 끈 다음, 그 모델과 내 컴퓨터에서 대화하세요**. 다운로드에는 인터넷이 필요해요. [FAQ](https://docs.ollama.com/faq)에 따르면 내려받은 로컬 모델을 실행해도 프롬프트가 Ollama로 전송되지 않아요. 이 페이지의 나머지는 단계, 오프라인에서 작동한다는 것을 증명하는 방법, 로컬 모델이 실망스러운 지점을 보여 줘요.

모델이라는 개념이 낯설다면 먼저 [대규모 언어 모델이란](@guide:llm-explained)을 읽으세요. 디스크의 파일 하나가 어떻게 질문에 답하는지 설명해요.

## 로컬 모델이 맞는 경우

로컬 모델에는 얻는 것과 잃는 것이 있어요. 텍스트가 어디로 가는지 통제할 수 있게 되는 대신, 편리함과 흔히 답변 품질을 포기해요.

| 상황 | 로컬 모델 | 호스팅 어시스턴트 |
| --- | --- | --- |
| 안정적인 연결이 없음 | 설정 후 작동 | 작동하지 않음 |
| 텍스트가 기기에 남아야 함 | 클라우드 기능을 끄면 적합 | 승인된 계약 필요 |
| 가장 강력한 답이 필요함 | 대개 더 약함 | 보통 더 나은 선택 |
| 오래되었거나 작은 컴퓨터 | 느리거나 로드되지 않을 수 있음 | 잘 작동 |
| 최신 뉴스를 원함 | 스스로는 새 소식을 모름 | 제품에 따라 다름 |

처음에 맡기기 좋은 일은 문단 다시 쓰기, 짧은 메모 요약, 커밋 메시지 초안, 코드 조각 설명이에요. 모두 결과를 직접 확인할 수 있는 작업이에요. 더 넓은 비교는 [어떤 AI 모델을 쓸까](@guide:choosing-an-ai-model)를 보세요.

## Ollama를 설치하고 모델 하나 받기

1. [빠른 시작](https://docs.ollama.com/quickstart)을 따라 macOS, Windows 또는 Linux용 앱을 내려받으세요. [GitHub 저장소](https://github.com/ollama/ollama)에는 터미널 설치 명령도 있어요. 설치 스크립트는 셸로 넘기기 전에 반드시 읽으세요.
2. 앱을 열거나 터미널에서 시작하세요.
3. Ollama 라이브러리에서 모델을 고르세요. 작은 것부터 시작하세요.
4. 내려받아 실행하세요. `MODEL_NAME`은 라이브러리의 정확한 이름으로 바꾸세요.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

대화를 끝내려면 `/bye`를 입력하세요. 다음 명령으로 보유한 모델을 관리할 수 있어요.

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls`는 설치된 모델을 나열해요. `ps`는 지금 메모리에 올라가 있는 모델을 보여 줘요. `stop`은 하나를 내리고, `rm`은 디스크에서 삭제해요. 전체 목록은 [CLI 레퍼런스](https://docs.ollama.com/cli)에 있어요.

모델마다 고유한 라이선스가 있어요. Ollama가 오픈 소스라는 사실이 모델 출력으로 무엇을 할 수 있는지를 정해 주지 않아요. 업무에 쓰기 전에 모델의 라이선스를 읽으세요.

## 내 컴퓨터에 들어갈까

대략적인 추정에는 두 숫자가 필요해요. 모델의 매개변수 수와 하나를 저장하는 비트 수예요. 가중치는 약 `매개변수 × 비트 ÷ 8` 바이트를 차지해요.

예를 들어 70억 개의 매개변수를 4비트로 저장한다고 해 보세요. 7,000,000,000 × 4 ÷ 8, 약 3.5 GB예요. 8비트라면 같은 모델에 약 7 GB가 필요해요. 이것은 측정이 아니라 산수예요. 실행 프로그램과 대화도 메모리를 쓰므로 실제 사용량은 더 많아요.

비트 수를 낮추는 것을 양자화(quantisation)라고 해요. 파일이 작아지지만 정확도가 일부 떨어질 수 있어요. 고르기 전에 자신의 작업에서 답을 비교하세요.

모델을 불러온 뒤 `ollama ps`를 실행하고 프로세서 열을 읽으세요. FAQ의 설명에 따르면 전부 GPU는 모델이 그래픽 메모리에 완전히 있다는 뜻이고, 전부 CPU는 시스템 메모리에 있다는 뜻이며, 분할은 둘 다라는 뜻이에요. 분할이나 CPU 실행은 보통 더 느려요.

## 클라우드 기능을 끄고 증명하기

Ollama는 클라우드 모델도 실행할 수 있어요. 그것은 오프라인이 아니며 프롬프트가 컴퓨터 밖으로 나가요. 로컬 전용 모드를 쓰는 방법으로 FAQ는 두 가지를 제시해요. `OLLAMA_NO_CLOUD=1`을 설정하거나 `~/.ollama/server.json`에 다음을 넣으세요.

```json
{
  "disable_ollama_cloud": true
}
```

파일에 이미 설정이 있다면 파일을 바꾸지 말고 이 키를 추가하세요. 그다음 Ollama를 다시 시작하세요. 클라우드 모델과 웹 검색은 사용할 수 없게 돼요.

터미널 하나에서 변수를 설정해도 메뉴나 서비스로 시작한 앱에는 전달되지 않을 수 있어요. 운영체제에 맞는 FAQ 안내를 따르세요.

이제 직접 시험해 보세요.

- 온라인일 때 모델을 받고 한 번 실행하세요.
- Ollama를 완전히 종료한 뒤 Wi-Fi를 끄고 네트워크 케이블을 뽑으세요.
- Ollama를 다시 시작하고 `ollama ls`를 실행하세요. 모델이 목록에 있어야 해요.
- `ollama run`으로 질문하세요. 답이 나오면 이 구성은 네트워크 없이 작동해요.
- 사용할 모든 기능을 확인한 뒤에만 다시 연결하세요.

로컬이 비밀을 뜻하지는 않아요. 컴퓨터의 다른 소프트웨어, 백업, 셸 기록에 텍스트가 남을 수 있어요. [AI 안전하게 사용하기](@guide:safety)의 습관과 [안전한 AI 사용 체크리스트](@res:safety)는 여기에도 적용돼요.

## 파이썬에서 로컬 모델 호출하기

Ollama는 내 컴퓨터에서 HTTP API를 제공해요. 기본적으로 `127.0.0.1`의 `11434` 포트에 바인딩돼요. 아래 스크립트는 표준 라이브러리만 써요. 로컬 모델을 나열하고, 원격 호스트를 가리키는 항목을 건너뛰고, 질문 하나를 한 뒤 속도를 알려 줘요.

`local_llm.py`로 저장하세요.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

먼저 인수 없이 실행하세요. 이 모드는 지어낸 응답을 쓰므로 Ollama도 네트워크도 없이 작동해요.

```bash
python3 local_llm.py
```

다음은 저희 실행 결과예요.

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

25라는 값은 스크립트의 가짜 숫자에서 나온 것이며 여러분의 하드웨어와는 무관해요. Ollama가 실행 중이면 실제 명령을 쓰세요.

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

속도는 `eval_count`를 `eval_duration`으로 나눈 값이에요. [generate API](https://docs.ollama.com/api/generate)는 시간을 나노초로 알려 주므로 스크립트는 10억으로 나눠요. API는 기본적으로 스트리밍해요. 스크립트는 JSON 응답 하나를 받기 위해 `stream`을 false로 설정해요. 원격 확인은 [모델 목록](https://docs.ollama.com/api/tags)의 `remote_host`와 `remote_model` 필드에 의존해요. 이것은 안전망이며 로컬 전용 모드를 대신하지 않아요.

## 더 깊이 알아보기

**컨텍스트 길이.** 모델이 한 번에 고려할 수 있는 텍스트의 양이며 [토큰](@guide:tokens)으로 세요. Ollama의 [컨텍스트 길이 페이지](https://docs.ollama.com/context-length)는 기본값이 사용 가능한 그래픽 메모리에 따라 달라지고, 창이 클수록 메모리가 더 필요하다고 해요. 긴 문서가 무시되는 것 같다면 이것이 원인일 가능성이 커요. 기본값은 바뀔 수 있으니 그 페이지에서 현재 값을 확인하세요. 증상은 [컨텍스트 윈도우 문제](@guide:context) 가이드에서 설명해요.

서버를 시작할 때 설정할 수 있어요.

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**답변 후의 메모리.** FAQ에 따르면 모델은 기본적으로 몇 분 동안 올라가 있어요. `keep_alive` 설정으로 바꿀 수 있고, `ollama stop`은 즉시 내려요.

**누가 API에 접근할 수 있나.** [인증 페이지](https://docs.ollama.com/api/authentication)는 로컬 API에 인증이 필요 없다고 밝혀요. 기본 주소는 내 컴퓨터에서 오는 연결만 받아요. `OLLAMA_HOST`를 `0.0.0.0`으로 바꾸면 네트워크에 노출돼요. 앞단에 접근 제어를 두지 않았다면 그렇게 하지 마세요.

**디스크 공간.** 모델은 커요. FAQ는 시스템별 기본 폴더와 위치를 옮기는 `OLLAMA_MODELS` 변수를 안내해요.

**내 사례로 품질 판단하기.** 실제 입력 열 개와 좋은 답의 모습을 적으세요. 두 모델에서 실행하세요. 공정하게 비교하는 방법은 [LLM 평가](@guide:llm-eval) 가이드가 보여 줘요.

## 문제 해결

- **11434 포트에서 응답이 없음.** Ollama가 실행 중이 아니에요. 앱을 열거나 `ollama serve`를 실행하세요.
- **모델을 찾을 수 없음.** `ollama ls`를 실행하고 콜론 뒤 부분까지 이름을 정확히 복사하세요.
- **답변이 매우 느림.** `ollama ps`를 확인하세요. 더 작은 모델이나 더 짧은 컨텍스트를 써 보세요.
- **회사 네트워크에서 다운로드 실패.** 프록시가 필요할 수 있어요. FAQ를 보고, 먼저 IT 팀에 문의하세요.
- **자신 있지만 틀린 답.** 작은 모델은 사실을 지어낼 수 있어요. 중요한 것은 1차 출처로 확인하세요.

## 이 조언이 적용되지 않는 경우

이 페이지는 컴퓨터 한 대를 한 사람이 쓰는 경우를 다뤄요. 팀이 공유하는 서버에는 인증, 로깅, 업데이트, 담당자가 필요해요. 규제를 받는 직장은 오프라인으로 작동하더라도 승인되지 않은 소프트웨어를 금지할 수 있어요. 저희는 스크립트의 오프라인 모드만 시험했어요. 이 페이지를 위해 모델이나 하드웨어를 벤치마크하지 않았으므로 속도에 대한 주장은 하지 않아요.

## 자주 묻는 질문 (FAQ)

### Ollama를 쓰려면 인터넷이 필요한가요?

Ollama와 모델을 내려받을 때 필요해요. 그 후 로컬 모델은 내 컴퓨터에서 실행돼요. 위에서 보여 준 대로 네트워크를 끄고 시험하세요.

### 그래픽 카드가 필요한가요?

아니요. FAQ는 모델이 CPU만으로 실행되는 경우를 설명해요. GPU보다 느릴 것으로 예상하세요.

### 계정이나 API 키가 필요한가요?

로컬 API에는 필요 없어요. 로그인은 클라우드 모델과 일부 게시 또는 다운로드 기능을 위한 거예요.

### 로컬 모델이 내 파일을 읽을 수 있나요?

스스로는 못 해요. 모델은 보낸 텍스트만 봐요. 연결한 도구나 에이전트는 파일을 읽을 수 있으니 권한을 확인하세요.

### 업데이트하거나 삭제하려면 어떻게 하나요?

FAQ에 따르면 macOS와 Windows 앱은 업데이트를 자동으로 내려받고, Linux 사용자는 설치 스크립트를 다시 실행해요. 모델은 `ollama rm`으로 삭제해요.
