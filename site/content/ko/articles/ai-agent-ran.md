---
id: agents
title: AI 에이전트가 정말 필요할까? 판단 트리
description: AI 에이전트, 고정 워크플로, 일반 프롬프트 중 무엇이 맞을까요? 판단 트리, 실행해 볼 수 있는 안전장치 루프, 토큰과 신뢰성 계산, 꼭 정해 둘 안전 한도까지 알려 드려요.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: 정해진 대본대로 움직이는 대역 모델로 승인 게이트, 반복 호출 중단, 토큰 예산이 작동하는 모습을 보여 주는 실행 가능한 에이전트 루프와, 직접 돌려 본 토큰 증가 및 단계별 신뢰성 계산.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Anthropic 엔지니어링 팀은 자사 데이터에서 에이전트가 채팅 대화보다 토큰을 보통 약 4배, 멀티 에이전트 시스템은 채팅보다 약 15배 더 쓴다고 보고해요([멀티 에이전트 리서치 시스템](https://www.anthropic.com/research/multi-agent-research-system)). 자율성에 따르는 비용의 일부인 셈이에요. 그래서 첫 질문은 "에이전트를 어떻게 만들까?"가 아니라 "정말 필요할까?"여야 해요. 이 글은 여러분의 상황에서 출발해 추천까지 안내하고, 작은 에이전트의 안전장치가 실제로 작동하는 모습을 보여 드려요.

## 먼저, 무엇이 에이전트인가

챗봇은 메시지에 답해요. **AI 에이전트**는 여러 단계에 걸쳐 목표를 향해 일해요. 모델이 다음 행동을 고르면, 여러분의 소프트웨어가 **도구**(검색, 파일 읽기, 데이터베이스 쿼리, 이메일)를 실행하고, 모델이 결과를 읽고 다시 판단해요. 일이 끝나거나 멈춰질 때까지 이 과정을 반복해요.

Anthropic의 [Building effective agents](https://www.anthropic.com/research/building-effective-agents)는 유용한 기준선을 그어요. **워크플로**에서는 모델과 도구가 미리 정한 코드 경로를 따르고, **에이전트**에서는 모델이 자기 진행 과정과 도구 사용을 스스로 동적으로 정해요. 같은 글은 가능한 한 가장 단순한 해법을 권하는데, 그건 에이전트 시스템을 아예 쓰지 않는 것일 수도 있어요.

## 판단 트리

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| 상황 | 선택 | 이유 |
| --- | --- | --- |
| 답이 우리 문서에서 나와야 한다 | [RAG](@guide:rag) | 한 번의 검색은 보통 고정 단계로 충분해요 |
| 버그를 고치고, 테스트를 돌리고, 반복 | [Claude Code](@guide:claude-code) 같은 코딩 에이전트 | 테스트가 결과를 확인하고, 변경분은 사람이 검토해요 |
| 매일 아침 접수 문의를 표로 분류 | 워크플로 | 단계가 절대 바뀌지 않아요 |
| "우리 마케팅을 개선해 줘" | 둘 다 아님 | 확인할 방법이 없어요. 목표를 다시 쓰세요 |

2번 분기를 코딩 없이 만드는 방법은 [초보자를 위한 자동화](@guide:automation)를 보세요. 실제 사례는 [AI 에이전트 활용 예시](@guide:ai-agents-examples)에 있어요.

## 안전장치가 작동하는 모습 보기

아래 루프는 **시뮬레이션**이에요. `scripted`가 정해진 도구 호출 목록으로 모델 역할을 대신하기 때문에 오프라인에서 실행할 수 있고, 어디로도 아무것도 전송되지 않아요. 진짜 주제는 안전장치예요. 단계 한도, 토큰 예산, 읽기 전용이 아닌 도구에 대한 승인, 같은 호출이 반복되면 멈추는 장치가 있어요. 토큰 크기는 가정이에요. 첫 호출에 3,000토큰, 단계마다 1,000토큰씩 늘어난다고 봤어요.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

두 번째 실행에서는 모델이 웹 페이지에 심어진 지시를 따르도록 대본을 짰어요. 승인 게이트는 공격을 알아챌 필요도 없이 이메일을 막았어요. 마지막 실행에서는 단계 한도보다 예산이 먼저 작동했어요. 그래서 둘 다 필요해요.

실제로 쓰려면 `scripted`를 모델 호출로 바꾸면 돼요. Claude라면 [도구 사용 문서](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)에 왕복 과정이 나와요. 모델이 `tool_use` 블록을 돌려주면, 여러분의 코드가 작업을 실행하고 `tool_result`를 돌려보내요.

## 직접 만든다면

끝이 분명한 좁은 일 하나를 고르세요. 읽기 전용 도구로 시작하세요. 목표, 허용된 도구, 확신이 없을 때 할 일, 언제 물어봐야 하는지를 적어 두세요. 모든 호출을 기록하세요. 작은 테스트 과제 묶음을 만들어 두고, 모델을 바꾸기 전에 성공률, 비용, 실패 유형을 기록하세요. 에이전트를 여러 개 두면 비용과 조율 부담이 늘어나니, 먼저 하나로 시도해 보세요.

## 더 깊이 알아보기

**같은 가정에서 본 토큰 증가.** 계산이 하나 더 있어요. 각 단계가 확률 p로 독립적으로 성공한다면, n단계로 이어진 작업이 성공할 확률은 p의 n제곱이에요. 실제 단계는 독립적이지 않고 에이전트가 오류에서 회복하기도 하니, 예측이 아니라 감을 잡는 용도로 보세요.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

여기서는 단계를 10에서 20으로 두 배 늘리면 입력 토큰이 세 배 넘게 늘어요. [프롬프트 캐싱](@guide:caching)을 쓰면 반복되는 앞부분의 가격을 낮출 수 있고, 사용량을 세는 방식은 [토큰](@guide:tokens)에서 설명해요.

**이 패턴의 출처.** [ReAct 논문](https://arxiv.org/abs/2210.03629)은 추론과 행동을 번갈아 하는 방식을 연구했어요. 오늘날 대부분의 에이전트 루프가 이런 모양이에요.

**보안.** 도구 출력은 데이터로 다루세요. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)은 프롬프트 인젝션을 완벽하게 막는 방법이 있는지 불분명하다고 밝히고, 최소 권한과 특권 작업에 대한 사람의 승인을 권해요. [MCP](@guide:mcp) 연결의 경우 [명세](https://modelcontextprotocol.io/specification)는 호스트가 도구를 호출하기 전에 반드시 사용자의 명시적 동의를 받아야 하고, 신뢰할 수 있는 서버에서 온 것이 아니라면 도구 설명을 신뢰할 수 없는 것으로 다뤄야 한다고 해요.

**이 시뮬레이션이 너무 단순한 부분.** 도구 *이름*을 믿어요. 아무 URL이나 가져오는 "읽기" 도구도 요청하는 주소를 통해 데이터를 유출할 수 있으니 인수도 제한하세요. 그리고 짧고 [명확하게 쓴 지시](@guide:prompts)는 도움이 되지만 보안 경계는 아니에요.

**이 조언이 맞지 않는 경우.** 단계가 절대 바뀌지 않는다면 애초에 루프가 필요 없었어요. 호스팅형 에이전트 제품은 한도를 대신 관리해 주지만, 무엇에 접근할 수 있는지는 확인하세요.

에이전트를 만들거나 도입하기 전에 무료 에이전트 설계 체크리스트(@res:agents)를 활용하세요.

### 출처 (2026-12-04 확인)

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## 자주 묻는 질문 (FAQ)

### AI 에이전트는 챗봇과 같은 건가요?

아니요. 챗봇은 답장을 해요. 에이전트는 여러 단계를 거치며 도구를 써서 행동해요. 일부 채팅 앱에는 에이전트 기능이 들어 있어요.

### 에이전트에게 내 파일이나 이메일을 맡겨도 안전한가요?

여러분이 통제하는 한도가 있을 때만 그래요. 접근은 최소한으로, 처음엔 읽기 전용으로, 보내거나 삭제하기 전에는 승인을 거치게 하세요.

### 에이전트를 쓰려면 코딩을 해야 하나요?

완성된 제품이라면 필요 없어요. 직접 만들려면 보통 코드나 시각적 자동화 도구가 필요해요.

### MCP는 무엇인가요?

Model Context Protocol은 AI 애플리케이션을 도구와 데이터 소스에 연결하기 위한 개방형 표준이에요.
