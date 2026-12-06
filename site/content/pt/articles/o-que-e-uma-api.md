---
id: what-is-api
title: O que é uma API? Guia simples para quem usa IA
description: Uma API permite que um programa peça algo a outro. Veja requisições, chaves, códigos de status e custos, com uma demo em Python offline.
order: 228
category: basics
tags: API|HTTP|ferramentas de IA
tagkeys: api|http|ai-tools
flow: Seu programa>Requisição com chave>O servidor confere>Resposta com status>Seu código lê
glance: API=um contrato entre programas|Requisição=método, endereço, cabeçalhos, corpo|Chave=trate como uma senha
anchors: o que é uma API|API explicada para iniciantes|chave de API de IA|como funciona uma API
sources: MDN: API (glossário)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: visão geral do HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: códigos de status HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Visão geral da API do Claude|https://platform.claude.com/docs/en/api/overview;;Central de ajuda do Claude: por que a API é cobrada à parte|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Iniciante
value: Explica o que é uma API pelas escolhas de quem usa ferramentas de IA (chat ou API, chaves, cobrança), com uma demonstração offline de requisição e resposta que cobre nove casos de falha.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Por que uma ferramenta pede para você colar uma "chave de API" se você já tem uma conta de chat que funciona? Porque são duas portas diferentes. Uma **API** (interface de programação de aplicações) é a porta para o software: um conjunto de regras que permite que um programa peça algo a outro programa e receba uma resposta previsível. A janela de chat é a porta para as pessoas. A chave diz ao serviço qual conta está batendo na porta do software.

Na prática, usar uma API de IA significa que o seu programa envia uma **requisição** pela web, o serviço confere a chave, faz o trabalho e devolve uma **resposta** com um código de status e dados. O restante deste guia desmonta essa frase.

## A ideia, sem jargão

O [glossário da MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) descreve uma API como recursos e regras dentro de um programa que permitem que outro software interaja com ele, em vez de uma pessoa usando a tela. Ele também a chama de um contrato simples.

"Contrato" é a palavra útil. O provedor declara o que você pode pedir, em que formato e o que volta. Você não precisa saber como o trabalho é feito por dentro. Enquanto os dois lados cumprirem o contrato, o provedor pode mudar o funcionamento interno e o seu programa continua funcionando.

O termo é mais amplo do que serviços web. Um navegador oferece APIs para a câmera ou para a sua localização. Quando as ferramentas de IA dizem "API", geralmente querem dizer uma **API web**: o contrato é usado enviando mensagens por HTTP, o mesmo protocolo que o seu navegador usa para carregar páginas.

## Aplicativo de chat ou API?

| Pergunta | Aplicativo de chat | API |
| --- | --- | --- |
| Quem opera | Você, digitando | Seu programa, ou uma ferramenta agindo por você |
| O que você envia | Uma mensagem | Dados estruturados, geralmente JSON |
| O que volta | Texto na tela | Dados que o seu código consegue ler |
| O que identifica você | Um login | Uma chave ou token de acesso |
| Bom para | Pensar, rascunhar, perguntas pontuais | Repetir a mesma tarefa, conectar sistemas |

Não presuma que uma assinatura de chat cobre o uso da API. No caso do Claude, o [artigo de ajuda da Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) diz que os planos pagos e o Console são produtos separados e que a API é cobrada à parte; diz também que alguns planos incluem créditos mensais de API. Outros provedores definem as próprias condições, então leia a página de preços antes de conectar qualquer coisa.

## O que há dentro de uma requisição

A [visão geral do HTTP da MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) lista as partes. Em termos do dia a dia:

- **Método:** o tipo de ação. `GET` normalmente lê algo; `POST` envia dados para serem processados.
- **Endereço (URL):** qual serviço e qual função. O endereço de cada função costuma ser chamado de endpoint.
- **Cabeçalhos:** etiquetas no envelope, como quem você é e em que formato está o conteúdo.
- **Corpo:** o conteúdo em si, por exemplo o seu texto e as configurações, escrito em JSON.

Um exemplo real do contrato: a [visão geral da API do Claude](https://platform.claude.com/docs/en/api/overview) informa o endereço base `api.anthropic.com`, lista `POST /v1/messages` para enviar mensagens e nomeia os cabeçalhos que uma requisição HTTP direta precisa ter, incluindo uma credencial, `anthropic-version` e `content-type`. As bibliotecas oficiais (SDKs) adicionam a maioria deles por você.

JSON é apenas texto com campos nomeados, como `{"text": "hello"}`. Se você quer que a própria resposta de um modelo siga um formato fixo, esse é outro assunto: veja [JSON confiável de um LLM](@guide:structured-output).

## O que volta

Uma resposta traz um **código de status**, cabeçalhos e geralmente um corpo. Leia o código primeiro. Estes significados seguem a [referência de códigos de status da MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| Código | Significado | Seu primeiro passo |
| --- | --- | --- |
| 200 | A requisição teve sucesso | Leia o corpo |
| 400 | O servidor não processa uma requisição malformada | Confira o corpo e os campos |
| 401 | Não autenticado | Veja se a chave está presente e correta |
| 403 | Identificado, mas sem permissão | Confira as permissões da conta |
| 404 | Recurso não encontrado | Confira o endereço |
| 429 | Requisições demais em um período | Reduza o ritmo; veja [como lidar com erros 429](@guide:rate-limit-429) |
| 500 | O servidor teve um problema inesperado | Espere e tente de novo um número limitado de vezes |

Um 200 significa que a troca funcionou. Não significa que a resposta de uma IA é verdadeira. Confira afirmações importantes, porque os modelos podem [inventar coisas](@guide:hallucination).

## Teste offline (executável)

Este script precisa de Python 3.9 ou mais recente, sem rede e sem chave real. Ele monta um objeto de requisição de verdade, mas nunca o envia. Uma função chamada `fake_server` faz o outro lado e "resume" devolvendo a primeira frase. Não há IA envolvida: a ideia é enxergar o contrato.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Salve como `try_api.py` e execute `python3 try_api.py`. Saída da nossa execução em 2026-12-05:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Mude uma coisa de cada vez e preveja o código antes de executar. As asserções vão parar o script se algum caso deixar de se comportar como descrito. Repare na ordem das verificações: endereço, método, chave, tamanho e depois conteúdo. Serviços reais escolhem a própria ordem e os próprios códigos, então siga a documentação deles.

## Chaves, custo e limites

Uma chave de API funciona como uma senha que pode gastar dinheiro. Mantenha-a fora de capturas de tela, documentos compartilhados, código de front-end e Git. Nosso guia sobre [como guardar chaves de API com segurança](@guide:api-key-safety) explica onde colocá-la e o que fazer após um vazamento.

APIs de IA costumam ser cobradas pela quantidade de texto processado, contada em [tokens](@guide:tokens). O [guia rápido de tokens](@res:tokens) ajuda você a estimar. Os provedores também limitam a velocidade das chamadas e, em alguns casos, quanto você pode gastar; a visão geral do Claude indicada acima menciona os dois tipos de limite.

Tudo o que você coloca em uma requisição sai do seu computador. Antes de enviar dados de clientes ou dados pessoais, leia os termos de dados do provedor e percorra o [checklist de uso seguro de IA](@res:safety).

## Onde você encontra APIs sem escrever código

Ferramentas de automação conectam aplicativos pelas APIs deles e escondem a requisição atrás de um formulário. Quando uma ferramenta dessas pede uma chave, ela vai chamar o serviço usando a sua conta. O guia de automação com IA para iniciantes mostra como as etapas se encaixam.

Modelos de IA também podem pedir que o seu programa execute uma função, que por sua vez pode chamar uma API. Isso é [function calling](@guide:function-calling). E o [MCP](@guide:mcp) é um protocolo compartilhado para conectar aplicações de IA a ferramentas e dados, para que cada conexão não precise ser inventada do zero.

Existe também o sentido inverso. Com uma API, o seu programa pergunta. Com um webhook, o outro serviço chama você quando algo acontece.

## Quando você não precisa de uma API

Se você faz uma tarefa poucas vezes por mês e lê cada resposta, um aplicativo de chat geralmente basta. Uma API acrescenta uma chave para proteger, uma conta para vigiar e erros para tratar. Ela começa a compensar quando o mesmo formato de entrada chega repetidas vezes, ou quando o resultado precisa ir direto para outro sistema.

## Para se aprofundar

Muitas APIs web são descritas como REST ou RESTful, como a Anthropic descreve a própria. Informalmente, isso significa que os recursos têm endereços e você age sobre eles com métodos HTTP. É um estilo de projeto, não uma garantia de que duas APIs se pareçam.

Três detalhes importam quando o seu código roda sem supervisão. **Tempos limite:** decida quanto esperar. **Novas tentativas:** repetir uma leitura costuma ser inofensivo, mas repetir um `POST` pode fazer o trabalho, e cobrá-lo, duas vezes. Verifique se o provedor documenta uma forma de marcar uma repetição. **Versões:** algumas APIs pedem que você informe uma versão, como faz o cabeçalho `anthropic-version`, para que o comportamento não mude sem você perceber.

Resultados grandes costumam ser divididos em páginas. A visão geral do Claude descreve endpoints de listagem que devolvem uma página e um cursor para a próxima. Se o seu relatório parece ter linhas faltando, procure a paginação antes de desconfiar dos dados.

## Perguntas frequentes

### Uma API é o mesmo que um site?

Não. Um site devolve páginas para pessoas lerem. Uma API web devolve dados para programas. Uma empresa muitas vezes oferece os dois, com regras separadas.

### Preciso saber programar para usar uma API?

Nem sempre. Muitas ferramentas só precisam que você cole uma chave. Ainda assim, ler códigos de status e saber quais dados você envia ajuda quando algo falha.

### É seguro compartilhar uma chave de API com um colega?

Melhor não. Dê a cada pessoa ou ferramenta a própria chave quando o provedor permitir, para poder revogar uma sem quebrar as outras.

### Por que minha requisição funcionou ontem e falha hoje?

Leia primeiro o código de status e a mensagem de erro. Lugares comuns para olhar: uma chave expirada ou revogada, um limite de taxa ou de gasto, um endereço ou nome de modelo que mudou e um problema do lado do provedor.
