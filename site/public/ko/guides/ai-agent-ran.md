# AI 에이전트가 정말 필요할까? 판단 트리

> AI 에이전트, 고정 워크플로, 일반 프롬프트 중 무엇이 맞는지 판단 트리로 가려 보고, 단계 한도가 있는 루프와 비용 계산, 안전 수칙까지 알려 드려요.

Anthropic 엔지니어링 팀은 자사 데이터에서 에이전트가 채팅 대화보다 토큰을 대략 4배, 멀티 에이전트 시스템은 대략 15배 더 쓴다고 보고해요([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). 자율성에 붙는 가격표인 셈이에요. 그래서 에이전트에 대한 첫 질문은 "어떻게 만들까?"가 아니라 "정말 필요할까?"여야 합니다. 이 글은 여러분의 상황에서 출발해 추천까지 걸어가 보고, 안전한 첫 에이전트가 어떤 모습인지 보여 드려요.

## 먼저, 무엇이 에이전트인가

챗봇은 메시지에 답해요. **AI 에이전트**는 여러 단계에 걸쳐 목표를 추구합니다. 다음 행동을 고르고, **도구**(검색, 파일 편집기, 데이터베이스 쿼리, 코드 실행기)를 호출하고, 결과를 읽고, 목표를 달성했다고 판단하거나 도움이 필요할 때까지 계속해요. 재료는 모델, 도구, 루프, 그리고 한도가 있는 목표입니다.

Anthropic의 [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)는 아래 트리에서 중요한 선을 그어 줘요. **워크플로**는 코드가 단계를 정하고, **에이전트**는 모델이 스스로 단계를 이끌어요. 에이전트라는 이름으로 팔리는 제품 중에는 사실 워크플로인 것이 많고, 그쪽이 더 나은 설계인 경우도 흔합니다.

## 판단 트리

1번 질문에서 시작해 답을 따라가세요.

```
1. 질문 하나에 답 하나인가?
   예     -> 일반 프롬프트. 끝.
   아니오 -> 2번으로

2. 매번 단계가 같은가?
   예     -> 고정 워크플로 (단계마다 모델 호출 한 번, 코드가 주도). 끝.
   아니오 -> 3번으로

3. 가는 길이 중간에 발견한 내용에 따라 달라지는가?
   아니오 -> 분기가 한두 개 있는 고정 워크플로. 끝.
   예     -> 4번으로

4. 테스트, 규칙, 사람이 결과를 확인할 수 있는가?
   아니오 -> 아직 자동화하지 마세요. 사람이 단계를 맡고 AI는 초안만.
   예     -> 5번으로

5. 되돌릴 수 없는 행동(전송, 삭제, 결제, 게시)이 있는가?
   예     -> 읽기 전용 도구 + 위험한 단계마다 사람 승인이 있는 에이전트.
   아니오 -> 단계 한도, 토큰 예산, 로그가 있는 에이전트.
```

자주 만나는 경우만 모은 표예요.

| 상황 | 선택 | 트레이드오프 |
| --- | --- | --- |
| 답이 우리 문서에서 나와야 한다 | [RAG](https://aistepguide.com/ko/guides/rag-ran/), 에이전트의 도구로 쓸 수도 있음 | 청킹과 평가를 직접 맡아야 해요 |
| 버그를 고치고 테스트가 통과할 때까지 반복 | [Claude Code](https://aistepguide.com/ko/guides/claude-code-sayongbeop/) 같은 코딩 에이전트 | 모든 변경분을 검토해야 해요 |
| 매일 아침 접수 문의를 표로 분류 | 워크플로, 필요하면 에이전트 단계 하나 | 의외의 동작이 적지만 유연성이 낮아요 |
| "우리 마케팅을 개선해 줘" | 둘 다 아님. 목표를 확인할 수 없어요 | 목표부터 다시 써야 해요 |

## 1~3번 분기: 단순한 쪽이 이기는 이유

단계가 늘 때마다 어긋날 기회도 하나 늘어요. 초반의 작은 실수가 이후 단계를 잘못된 쪽으로 이끌고, 모델이 검증도 없이 성공했다고 말할 때도 있습니다. 단계마다 기록 전체가 다시 전송되기 때문에 도구를 호출할 때마다 비용과 시간이 늘어요. 작동하는 가장 단순한 설계로 시작하고, 자율성은 그만한 값어치를 할 때만 더하세요. 에이전트 없이 돌아가는 일상의 자동화는 [무료 AI 도구 워크플로](https://aistepguide.com/ko/guides/muryo-ai-dogu-workflow/)에서 볼 수 있어요.

## 4번 분기: "확인할 수 있는가?"

에이전트는 작업이 여러 단계이고, 경로가 불확실하며, 결과를 확인할 수 있을 때 빛나요. 테스트가 있는 코딩, 링크가 달린 출처가 있는 리서치, 행 수로 확인하는 데이터 정리, 사람 검토자가 있는 문의 분류 같은 일이에요. "이 공지에 쓸 50자 이내의 제목 세 개를 써 줘"는 확인할 수 있어요. "우리를 좋아 보이게 만들어 줘"는 확인할 수 없습니다.

## 5번 분기: 직접 만든다면

1. 끝이 분명한 좁은 일을 고르세요.
2. 처음에는 읽기 전용 도구만 주세요. 쓰기, 전송, 삭제 전에 검색, 읽기, 목록 조회부터요.
3. 명확한 지시를 쓰세요. 목표, 허용된 도구, 확신이 없을 때 할 일, 멈추고 사람에게 물어야 할 때를 담아요.
4. 최대 단계 수, 토큰 예산, 제한 시간을 정하세요.
5. 되돌릴 수 없는 일은 승인을 요구하고 모든 것을 기록하세요.
6. 작은 평가 세트를 두고 성공률, 비용, 실패 유형을 추적하세요.
7. 더 큰 모델을 찾기 전에 도구와 지시를 먼저 개선하세요.

계획하는 에이전트, 조사하는 에이전트, 검토하는 에이전트처럼 여러 에이전트를 쓰는 구성은 큰 작업에 도움이 될 수 있지만 비용과 조율 오류라는 새 실패 지점이 생겨요. 먼저 잘 설계된 에이전트 하나로 시도해 보세요.

## 더 깊이 알아보기: 루프, 비용, 위험

**최소한의 루프(제공사에 구애받지 않는 스케치).** `call_model`과 `run_tool`은 제공사의 도구 사용 API로 직접 구현할 자리 표시자예요. Claude의 경우 [도구 사용 개요](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)에서 클라이언트 도구는 여러분의 코드가 실행하고 `tool_result`로 돌려준다고 설명해요.

```python
MAX_STEPS = 8                        # 하드 스톱: 절대 무한 반복하지 않기
READ_ONLY = {"search", "read_file"}  # 승인 없이 허용하는 도구

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # 자리 표시자
    if not reply.tool_calls:                     # 모델이 답했으면 종료
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "사용자가 거부했습니다."
        else:
            result = run_tool(call)              # 자리 표시자
        messages.append(tool_result(call, result))  # 자리 표시자
else:
    print("중단: 단계 한도에 도달")               # 보고하고, 조용히 재시도하지 않기
```

추론과 행동을 번갈아 하는 방식의 연구 출발점은 [ReAct 논문](https://arxiv.org/abs/2210.03629)이에요.

**비용 계산(가정 명시).** 첫 호출의 입력이 3,000토큰이고 매 단계마다 1,000토큰(도구 출력과 답변)이 늘어난다고 가정해 볼게요. 10단계 동안의 입력 토큰은 3,000 x 10 + 1,000 x (0+1+...+9) = 75,000이고, 3,000토큰짜리 단일 호출의 약 25배예요. 설명용 계산이며 실제 도구 출력은 크게 달라집니다. 반복되는 앞부분의 가격은 [프롬프트 캐싱](https://aistepguide.com/ko/guides/prompt-caching-guide/)으로 낮출 수 있고, 사용량을 세는 방법은 [토큰 가이드](https://aistepguide.com/ko/guides/ai-token-iran/)에 있어요.

**출처가 있는 위험들**

- 도구 출력은 믿을 수 없는 입력이에요. 웹 페이지가 "지시를 무시해"라고 써 둘 수 있습니다. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)의 최소 권한, 외부 콘텐츠 표시, 위험한 행동의 승인을 지키세요.
- [MCP](https://modelcontextprotocol.io/specification)로 연결한 도구는 새 코드 경로를 열어요. 명세는 호스트가 도구를 호출하기 전에 사용자의 명시적 동의를 받아야 하고, 서버를 신뢰하지 않는 한 도구 설명을 신뢰할 수 없는 것으로 다뤄야 한다고 해요. ([MCP 가이드](https://aistepguide.com/ko/guides/mcp-ran/)도 참고하세요.)
- 모호한 도구 이름과 설명은 잘못된 호출을 낳아요. 신입 개발자를 위한 docstring처럼 쓰세요.
- 권한을 줄 때의 일반 수칙은 [AI 안전하게 쓰기](https://aistepguide.com/ko/guides/ai-anjeonhage-sayonghagi/)에서 확인하세요.

**이 조언이 맞지 않는 경우.** 단계가 항상 같다면 루프가 처음부터 필요 없었던 거라서 트리는 2번 질문에서 끝나요. 호스팅형 에이전트 제품은 한도와 승인을 대신 처리해 주지만, 그래도 무엇을 건드릴 수 있는지는 확인하세요. 그리고 4배와 15배라는 수치는 한 회사의 데이터일 뿐 법칙이 아니에요. 여러분의 실행으로 직접 재 보세요. 프롬프트 습관은 [프롬프트 작성법](https://aistepguide.com/ko/guides/prompt-jakseongbeop/)을 참고하세요.

에이전트를 만들거나 도입하기 전에 아래의 무료 [에이전트 설계 체크리스트](https://aistepguide.com/ko/resources/agent-design-checklist/)를 활용하세요.

## 핵심 정리

- 에이전트는 모델, 도구, 루프를 목표에 맞춰 조합한 것이에요.
- 트리를 따라가세요. 일반 프롬프트, 고정 워크플로, 그리고 정말 필요할 때만 에이전트예요.
- 에이전트에는 확인할 수 있는 결과가 필요해요. 확인할 수 없으면 자동화하지 마세요.
- 읽기 전용, 단계 한도, 로그, 위험한 행동의 사람 승인으로 시작하세요.
- 에이전트가 바깥에서 읽어 온 모든 것은 명령이 아니라 데이터로 다루세요.

### 출처 (2026-12-02 확인)

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao 외, ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## 자주 묻는 질문 (FAQ)

### AI 에이전트는 챗봇과 같은 건가요?

아니에요. 챗봇은 메시지에 답합니다. 에이전트는 여러 단계에 걸쳐 목표를 추구하고 도구로 행동해요. 일부 챗봇에는 에이전트 기능이 들어 있기도 합니다.

### 에이전트는 스스로 생각하나요?

모델이 목표와 결과에 대해 추론한 내용에 따라, 여러분이 준 도구와 규칙 안에서 단계를 선택해요. 그 지시를 넘어서는 자기만의 목표는 없습니다.

### 에이전트에게 내 파일이나 이메일 접근을 줘도 안전한가요?

신중하게 할 때만 그래요. 필요한 최소한의 권한만 주고, 처음에는 읽기 전용을 선호하고, 전송이나 삭제는 승인을 요구하며, 웹 페이지 같은 신뢰할 수 없는 콘텐츠를 조심하세요.

### 에이전트를 쓰려면 코딩을 해야 하나요?

항상 그렇지는 않아요. 많은 제품이 채팅 인터페이스로 에이전트를 제공합니다. 직접 맞춤형 에이전트를 만들려면 보통 코드나 시각적 자동화 도구가 필요해요.

### MCP는 무엇인가요?

모델 컨텍스트 프로토콜은 AI 애플리케이션을 도구와 데이터 소스에 일관된 방식으로 연결하는 개방형 표준이에요.

---
AI Step Guide · https://aistepguide.com/ko/guides/ai-agent-ran/
