---
id: rate-limit-429
title: Erro 429 em API: tente de novo com backoff em Python
description: Espere o Retry-After; sem ele, use backoff com jitter e pare em erros de cota. Uma função de retry testada para APIs de LLM em Python.
order: 209
category: agents-tools
tags: limite de requisições|HTTP 429|novas tentativas
tagkeys: rate-limit|http-429|retry
flow: Leia status e corpo>Dá para repetir?>Use Retry-After>Senão, backoff com jitter>Pare no orçamento
glance: Primeira escolha=obedecer ao Retry-After|Alternativa=backoff exponencial com jitter|Nunca repetir=erros de gasto ou cota
anchors: erro 429 rate limit|429 Too Many Requests em API|backoff exponencial em Python|retry em API de LLM
sources: Claude: limites de uso|https://platform.claude.com/docs/en/api/rate-limits;;Claude: erros e novas tentativas|https://platform.claude.com/docs/en/api/errors;;OpenAI: limites de uso|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: limites de uso|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Intermediário
value: Uma função de retry testada com leitura de Retry-After, jitter, orçamento de tempo e detecção de limite de gasto, além de uma tabela que separa os tipos de 429.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Recebeu `429 Too Many Requests` de uma API? **Espere e tente de novo um número limitado de vezes.** Se a resposta tiver um cabeçalho `Retry-After`, espere pelo menos esse tempo. Se não tiver, dobre um atraso base após cada falha, adicione aleatoriedade e imponha um teto. Mas leia antes o corpo do erro: alguns 429 significam um limite de gasto ou de cota, e nenhuma quantidade de tentativas resolve isso.

## O que o código realmente diz

A [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) define o 429 como o status que indica que o usuário enviou requisições demais em um dado período. A resposta pode incluir `Retry-After`. O padrão não diz como um servidor conta requisições ou identifica você, então cada API tem suas próprias regras.

Nas APIs de modelos de linguagem, “demais” muitas vezes não se refere à contagem de requisições. A [API do Claude](https://platform.claude.com/docs/en/api/rate-limits) mede requisições, tokens de entrada e tokens de saída por minuto. A [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) lista requisições e tokens por minuto e por dia, entre outros. O [Gemini](https://aistudio.google.com/docs/rate-limits) costuma medir requisições por minuto, tokens de entrada por minuto e requisições por dia, aplicados por projeto e não por chave de API. O primeiro limite que você atingir é o que o barra.

Assim, dez requisições muito longas podem ser limitadas enquanto cem curtas passam. [O que são tokens](@guide:tokens) explica a unidade, e o [contador de tokens de IA](/pt/apps/ai-token-counter/) ajuda a estimar o tamanho de um prompt.

## Decida antes de tentar de novo

Percorra esta lista e pare na primeira que corresponder.

1. **O corpo cita um limite de gasto, cota ou cobrança?** Pare e avise uma pessoa.
2. **A resposta diz `Retry-After`?** Espere pelo menos esse tempo.
3. **O erro é temporário (429, 500, 502, 503, 504 ou o 529 do Claude)?** Faça backoff com jitter.
4. **É outra coisa, como 400, 401 ou 403?** Corrija a requisição ou a chave. Repetir só repete o engano.
5. **Acabaram as tentativas ou o tempo?** Desista de forma limpa e guarde a tarefa para depois.

| O que você vê | Significado | Ação |
| --- | --- | --- |
| 429 com `Retry-After` | Limite temporário | Espere e tente de novo |
| Claude `enforced_spend_limit_reached` | Teto de gasto mensal do nível | Pare; não é enviado `retry-after` |
| OpenAI `insufficient_quota` ou `billing_hard_limit_reached` | Cota ou cobrança | Uma pessoa precisa agir |
| Claude `ramp_limit_exceeded` | O uso subiu bruscamente demais | Espere e aumente aos poucos |
| OpenAI `slow_down` | A taxa de requisições subiu rápido demais | Reduza o tráfego e suba devagar |
| Claude 529 `overloaded_error` | Serviço sobrecarregado | Faça backoff; não é a sua cota |

Esses nomes vêm das páginas oficiais lidas em 2026-12-05. Note que o teto de gasto do Claude e seu limite comum compartilham o tipo de erro `rate_limit_error`; na Messages API, `error.details.error_code` os distingue.

## Uma função de retry que você pode executar

Somente a biblioteca padrão. Os dublês de teste lançam objetos `urllib.error.HTTPError` reais e o tempo é simulado, então roda offline e na hora.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Salve como `retry429.py` e execute `python3 retry429.py`. Nossa execução em 2026-12-05 imprimiu:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

No teste, a função aleatória sempre retorna o limite superior, para os números se repetirem. No uso real, cada espera é diferente.

Para chamar uma API ao vivo, faça de `send` uma função que execute uma única chamada `urllib.request.urlopen` com um `timeout` e retorne o corpo interpretado. O Python lança [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) com `code` e `headers`, que é o que a função lê. Falhas de rede e tempos esgotados lançam outras exceções que este exemplo não captura; decida você se é seguro repeti-las.

## Por que cada linha está ali

- **`Retry-After` vem em duas formas.** A [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) permite um número de segundos ou uma data HTTP. O interpretador lida com ambos e ignora valores inválidos.
- **A dica do servidor vence sua fórmula.** O exemplo espera o tempo indicado mais um pouco de jitter, nunca menos.
- **O jitter espalha os clientes.** Se muitos workers falham juntos e todos dormem exatamente dois segundos, colidem de novo juntos.
- **Dois limites, não um.** Um número máximo de tentativas e um orçamento total de tempo. Se o servidor pede uma hora, uma requisição web não deve ficar pendurada por uma hora.
- **O último erro é relançado.** Quem chama vê o status real em vez de um vago “falhou”. O corpo já foi lido a essa altura, então salve-o dentro de `error_codes` se quiser registrá-lo.

## Confira seu SDK antes de adicionar um loop

Muitos SDKs já fazem novas tentativas. A Anthropic documenta que o SDK dela tenta duas vezes por padrão, cobrindo erros de conexão, tempos esgotados, 408, 409, 429 e 500 ou acima, e que segue `retry-after` e `x-should-retry`. Se você envolver isso em seu próprio loop de cinco, uma requisição lógica pode virar quinze. O guia da OpenAI diz o mesmo em termos gerais: desative as tentativas do SDK ou conte-as nos seus limites.

As tentativas também se acumulam entre camadas. Uma fila de tarefas que repete um worker que repete um SDK multiplica as três. Escolha uma única camada para ser dona das tentativas.

## Pare de bater no limite

Backoff é recuperação, não planejamento de capacidade.

- **Dose as requisições.** A página do Claude diz que um limite por minuto pode ser aplicado em intervalos menores, então uma rajada pode falhar. Distribua o trabalho.
- **Limite a concorrência.** Use um número pequeno e fixo de workers e compartilhe uma única visão do período de espera.
- **Leia os cabeçalhos de capacidade restante.** O Claude envia cabeçalhos `anthropic-ratelimit-*`; a OpenAI envia `x-ratelimit-*`. Desacelere antes de chegar a zero.
- **Envie menos tokens.** Corte histórico e documentos não usados. Na API do Claude, tokens lidos do cache não contam para o limite de tokens de entrada em seus limites padrão; veja o [prompt caching](@guide:caching) e o [checklist de cache](@res:caching).
- **Tire o trabalho em massa do caminho ao vivo.** APIs em lote têm seus próprios limites.
- **Peça um limite maior** quando o tráfego for real e estável.

Lembre-se de que requisições com falha não são capacidade de graça: a OpenAI afirma que requisições sem sucesso contam para o seu limite por minuto, então martelar o endpoint piora tudo.

## Novas tentativas e efeitos colaterais

Repetir uma leitura é inofensivo. Repetir uma ação pode não ser. A RFC 9110 lista PUT, DELETE e os métodos seguros como idempotentes; POST não está entre eles. Um 429 normalmente significa que a requisição foi recusada, mas um tempo esgotado deixa você sem saber se o trabalho aconteceu.

Isso importa em loops de agentes. Se um [agente que usa ferramentas](@guide:function-calling) já enviou um e-mail e a próxima requisição ao modelo retorna 429, repita apenas a requisição ao modelo. Não reinicie o loop inteiro nem envie o e-mail de novo. Registre o que já foi feito, usando uma chave de idempotência se o serviço de destino aceitar.

## Quando isto não se aplica

Se uma pessoa está esperando na tela, esperas longas são um atendimento ruim. Mostre que o serviço está ocupado e ofereça tentar de novo. Se você roda tarefas sem supervisão, por exemplo no seu primeiro workflow de automação, coloque o item com falha em uma fila e avise alguém quando ele continuar falhando.

## Para se aprofundar

A documentação do Claude diz que a API usa um **balde de tokens** (token bucket): a capacidade se recompõe continuamente até o máximo em vez de reiniciar em momentos fixos. Um modelo de reabastecimento recompensa o tráfego constante e pune as rajadas.

O Claude também descreve **limites de rampa**, que podem retornar 429 mesmo quando você ainda está abaixo dos limites por minuto, porque o uso cresceu bruscamente. O conselho é manter um nível que funcione e depois aumentar passo a passo.

Para tokens de saída, a mesma página diz que `max_tokens` não conta para o limite de saída do Claude; apenas os tokens realmente gerados contam. Não presuma que outros fornecedores calculam do mesmo jeito.

Por fim, registre cada 429 com a hora, o modelo, o código de erro, a espera escolhida e o id da requisição, se houver. Conte-os por hora. Um raro é normal; um fluxo constante significa que o desenho precisa de ritmo, não de mais tentativas. Execuções longas de agentes tornam isso mais provável porque o histórico cresce, como mostrado em [custo de um agente de IA](@guide:agent-cost).

## Perguntas frequentes

### Quanto devo esperar depois de um 429?

Use `Retry-After` quando houver. Sem ele, comece em torno de um segundo, dobre a cada vez, adicione jitter aleatório e limite tanto a espera individual quanto o total. Os números do exemplo são exemplos, não regras de fornecedor.

### Por que recebo 429 se envio poucas requisições?

Você pode ter atingido um limite de tokens ou diário, um limite de rajada curta, um limite de rampa ou um limite de gasto ou cota. O corpo do erro e os cabeçalhos geralmente dizem qual.

### Criar outra chave de API ajuda?

Não onde os limites valem para a organização ou o projeto. O Claude os define por organização, o Gemini por projeto e a OpenAI por organização e projeto.

### Devo tentar para sempre?

Não. Limite as tentativas e o tempo total, depois salve a tarefa e relate a falha.

### 429 é o mesmo que 503 ou 529?

Não. O 429 diz respeito ao seu uso. O 503 e o 529 do Claude apontam para um serviço temporariamente incapaz ou sobrecarregado. Ambos podem ser repetidos com backoff.
