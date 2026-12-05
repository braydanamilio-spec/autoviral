---
id: ai-crawlers
title: robots.txt로 AI 학습 크롤러는 막고 검색은 유지하기
description: 어떤 AI 봇이 학습용이고 어떤 봇이 검색용인지 정리하고, 복사해 쓰는 robots.txt와 Python 점검 스크립트를 드려요. 표준 라이브러리는 버전에 따라 답이 다를 수 있어요.
order: 201
category: workflows
tags: robots.txt|AI 크롤러|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: 목표 정하기>봇 이름 찾기>robots.txt 작성>점검 실행>서버 로그 읽기
glance: 학습용=GPTBot, ClaudeBot|검색용=OAI-SearchBot, Claude-SearchBot|아닌 것=보안 장벽
anchors: AI 크롤러 차단|AI 봇 robots.txt|GPTBot 차단|llms.txt란
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;The llms.txt proposal|https://llmstxt.org/
related: safety, mcp, tokens
level: 초급
value: 학습 봇과 검색 봇을 나누는 robots.txt, 실행 가능한 RFC 9309 매처, Python 3.9.6과 3.15.2가 같은 파일을 다르게 읽는다는 실측 결과.
format: mini-project
opening: question
date: 2026-12-07
publish_at: 2026-12-07T00:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

내 글이 AI 학습 데이터에 들어가지 않게 하면서, 사람들이 ChatGPT나 Claude에게 물을 때는 계속 인용되려면 어떻게 해야 할까요? 짧게 답하면 `robots.txt`에서 **학습용 봇**(`GPTBot`, `ClaudeBot`, `Google-Extended` 토큰)**은 차단**하고 **검색용 봇**(`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`)**은 그대로 두는** 거예요. 이 파일을 도메인 루트에 두세요.

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

`/private/`와 사이트맵 주소는 본인 것으로 바꾸세요. 입력 양식이 편하다면 [robots.txt·llms.txt 생성기](/ko/apps/llms-txt-robots-generator/)를 쓰세요.

## 각 봇이 하는 일

이 표는 2026년 12월 5일에 읽은 각 회사의 공식 문서를 요약한 거예요. 이름과 정책은 바뀌므로, 운영 중인 파일을 고치기 전에 출처를 열어 보세요.

| robots.txt 이름 | 회사 | 문서에 적힌 목적 | 비고 |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | 학습에 쓰일 수 있는 콘텐츠 | 검색 봇과 별개로 설정 |
| `OAI-SearchBot` | OpenAI | ChatGPT 검색에 페이지 표시 | 거부하면 검색 답변에서 빠짐. 탐색용 링크는 남을 수 있음 |
| `ChatGPT-User` | OpenAI | 사용자가 요청한 가져오기 | robots.txt가 "적용되지 않을 수 있음" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | 학습에 기여할 수 있는 콘텐츠 | `Crawl-delay` 지원 |
| `Claude-SearchBot` | Anthropic | 검색 결과 개선 | 차단하면 노출이 줄 수 있음 |
| `Claude-User` | Anthropic | 사용자에게 답하려고 페이지 가져오기 | 차단하면 그 가져오기가 멈춤 |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | 향후 Gemini 모델 학습과 [Gemini 제품의 그라운딩](https://developers.google.com/crawling/docs/google-extended). Google 검색에는 영향 없음 | 별도의 HTTP 사용자 에이전트 없음. 차단하면 그곳의 출처에서 빠질 수 있음 |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Perplexity 검색 결과 | 파운데이션 모델 학습에 쓰지 않는다고 명시 |
| `Perplexity-User` | Perplexity | 사용자가 요청한 가져오기 | 일반적으로 robots.txt를 무시한다고 명시 |

사용자가 시작하는 요청을 담은 행이 한계를 보여 줘요. robots.txt는 어떤 기계도 페이지를 읽지 않는다고 보장하지 않아요.

## robots.txt가 못 하는 세 가지

- **보안 수단이 아니에요.** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309)는 이 규칙이 접근 권한 부여의 한 형태가 아니라고 말해요. 비공개 자료는 로그인 뒤에 두세요.
- **Google에서 페이지를 지우지 않아요.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro)에 따르면 차단한 URL도 다른 곳에서 링크하면 색인될 수 있어요. 이때는 `noindex`나 비밀번호를 쓰세요.
- **이미 수집된 데이터는 되돌리지 못해요.** Anthropic은 `ClaudeBot` 차단을 **앞으로의** 자료를 학습 데이터셋에서 제외하라는 신호로 설명해요.

## 규칙 순서의 함정

RFC 9309에서는 **가장 길게 일치하는 규칙**이 이기고, `Allow`와 `Disallow`가 동등하면 `Allow`를 쓰는 것이 권장돼요. 많은 사람이 첫 줄이 이긴다고 생각해요.

같은 파일 하나를 [Python 표준 라이브러리](https://docs.python.org/3/library/urllib.robotparser.html)의 `urllib.robotparser`로 돌려 봤어요. 이 파일은 `Allow: /private/press/`보다 `Disallow: /private/`를 먼저 적었어요.

| Python | 검색 봇이 `/private/press/a`를 읽을 수 있나? |
| --- | --- |
| 3.9.6 | 아니요 (앞 규칙이 이김) |
| 3.15.2 | 예 (최장 일치) |

이 두 버전만 macOS에서 시험했어요. 실무 요점은, 규칙을 어떻게 맞추는지 알기 전에는 검사 도구를 믿지 말라는 거예요. 두 해석 모두에서 안전하려면 좁은 `Allow` 줄을 넓은 `Disallow`보다 **앞에** 두세요.

## 5분 만에 내 파일 점검하기

아래 스크립트는 표준 라이브러리만 써요. `ROBOTS`를 본인 파일로 바꾸고 `python3 check_robots.py`를 실행하세요. `rfc` 열은 RFC 9309를 보고 작성한 짧은 매처예요(`*`와 `$`에는 충분해요). `stdlib` 열은 여러분의 Python이 내놓는 답이에요.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

샘플 파일에서 확인할 점은 이래요(값은 여러분의 규칙에 따라 달라요). `GPTBot`은 모든 경로에서 `False`, `OAI-SearchBot`은 `/guide/`에서 `True`여야 해요. 두 열이 다르면 파일의 의미가 읽는 쪽에 따라 달라진다는 뜻이니 줄 순서를 바꾸세요.

실수하기 쉬운 점 하나. 봇에 전용 그룹이 있으면 그 봇은 **그 그룹만** 쓰고 `*` 규칙을 더하지 않아요. 위 샘플에서 `GPTBot`은 전부 차단이라 잃는 게 없어요. `Crawl-delay`를 넣으려고 그룹을 만든다면 `Disallow` 줄도 그 안에 복사하세요.

## llms.txt가 필요할까?

[llms.txt](https://llmstxt.org/)는 2024년 9월에 공개된 **제안**이에요. 보통 사이트 루트에 두는 Markdown 파일로, 필수 H1 제목 다음에 선택 사항인 요약과 링크 목록이 와요. 아무것도 차단하지 않아요.

Google 검색에 대해서는 [공식 문서](https://developers.google.com/search/docs/appearance/ai-features)가 이런 파일을 사용하지 않으며 순위에 도움이 되지도 해가 되지도 않는다고 말해요. SEO 비법이 아니라, 읽기로 한 도구를 위한 덤으로 보세요.

## 더 깊이 알아보기

배포한 뒤에는 `https://example.com/robots.txt`(본인 도메인으로)를 열어 서버가 올바른 텍스트를 돌려주는지 확인하세요. RFC 9309에 따르면 파일에 접근할 수 없는 경우가 아니면 크롤러는 캐시 사본을 24시간 넘게 쓰지 않아야 하고, OpenAI는 검색 반영에 약 24시간이 걸린다고 밝혀요.

그다음 서버 로그를 읽으세요. 사용자 에이전트 문자열은 위조할 수 있으니, 방화벽에서 거른다면 회사가 공개한 IP 목록(OpenAI와 Perplexity는 공개해요)과 대조하세요. Anthropic은 IP 차단으로는 거부 의사가 확실히 유지되지 않을 수 있다고 말해요.

함께 읽기: [AI 안전하게 쓰기](@guide:safety), [토큰이란](@guide:tokens), [MCP란](@guide:mcp), AI 개인정보 설정, [AI 환각](@guide:hallucination).

→ [AI 에이전트가 정말 필요할까? 판단 트리](@guide:agents)

## 자주 묻는 질문 (FAQ)

### GPTBot을 차단하면 ChatGPT 유입을 잃나요?

OpenAI는 `GPTBot`과 `OAI-SearchBot`을 별개의 설정으로 설명해요. 앞의 것은 차단하고 뒤의 것은 허용하는 구성이 유효해요.

### Google-Extended를 차단하면 Google 순위가 떨어지나요?

Google은 `Google-Extended`를 제어 토큰으로 설명하며, 검색을 담당하는 `Googlebot`과는 별개예요. Google에 남고 싶다면 `Googlebot`은 차단하지 마세요.

### 모든 AI 봇을 차단하고 싶다면요?

표는 OpenAI, Anthropic, Google, Perplexity만 다뤄요. 이 이름들과 로그에서 찾은 다른 이름을 `Disallow: /` 그룹에 넣으세요. robots.txt로는 모든 AI 봇 차단을 보장할 수 없어요. 대신 AI 검색의 인용을 포기하게 되고, 사용자가 시작한 가져오기는 여전히 일어날 수 있어요.

### 파일은 얼마나 자주 검토해야 하나요?

몇 달에 한 번요. 회사들이 봇 이름을 추가할 수 있고, 적지 않은 이름은 `*` 그룹에 들어가요.
