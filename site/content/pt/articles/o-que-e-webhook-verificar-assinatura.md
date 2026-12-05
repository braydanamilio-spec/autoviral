---
id: webhook
title: O que é um webhook? Verifique a assinatura
description: Webhook é um serviço chamando sua URL quando algo acontece. Faça um receptor seguro em Python: assinatura HMAC, corpo bruto, replay e duplicatas.
order: 229
category: workflows
tags: webhook|HMAC|segurança
tagkeys: webhook|hmac|security
flow: Um evento acontece>O remetente assina o corpo>Você verifica os bytes brutos>Você confere idade e ID do evento>Você enfileira e responde 2xx
glance: Verifique primeiro=antes de interpretar ou agir|Compare com=hmac.compare_digest|Trate também=replays e duplicatas
anchors: o que é um webhook|verificar assinatura de webhook|webhook HMAC em Python|ataque de replay em webhook
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, rate-limit-429, prompt-injection
level: Intermediário
value: Um receptor testado, só com a biblioteca padrão, que confere o vetor de teste publicado pelo GitHub e depois exercita offline adulteração, replay, duplicata, cabeçalho malformado e rotação de chave.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O sistema de pedidos da sua loja precisa saber no instante em que um pagamento é confirmado, então você dá ao serviço de pagamento uma URL no seu servidor. A partir daí, qualquer pessoa que descubra essa URL também pode mandar para ela uma mensagem dizendo "pago". Esse é todo o problema dos webhooks em uma cena.

Um **webhook** é uma requisição HTTP, geralmente um `POST`, que um serviço envia à sua URL quando algo acontece. Para aceitá-lo com segurança: calcule um HMAC do **corpo bruto da requisição** com o segredo que você compartilha com o remetente, compare-o em tempo constante com o cabeçalho de assinatura, rejeite entregas antigas ou repetidas e só então aja. Neste miniprojeto você constrói essas verificações e as ataca você mesmo.

## Webhook ou polling?

Em uma chamada normal de [API](@guide:what-is-api), seu programa pergunta e o serviço responde. Para saber de eventos novos desse jeito você precisa continuar perguntando, o que se chama polling. Um webhook inverte a direção.

| | Fazer polling em uma API | Receber um webhook |
| --- | --- | --- |
| Quem começa | Você | O remetente |
| Você precisa de | Um agendador | Um endereço HTTPS público |
| Principal risco | Chamadas desperdiçadas, [limites de taxa](@guide:rate-limit-429) | Entregas falsificadas, repetidas ou perdidas |
| Como você se atualiza | No próximo polling | Novas tentativas do remetente ou uma ferramenta de reenvio, se houver |

Em ferramentas sem código, um webhook costuma ser o gatilho que inicia um fluxo de trabalho. Se for o seu caso, comece pelo básico de automação com IA e pelo [planejador da primeira automação](@res:automation), e confira quais verificações de assinatura a sua ferramenta faz.

## Como a assinatura funciona

Você e o remetente compartilham um segredo. O remetente passa o corpo por HMAC com SHA-256, usando esse segredo como chave, e coloca o resultado em um cabeçalho. Você repete o cálculo. Se bater, isso mostra que o remetente conhecia o segredo e que os bytes assinados não foram alterados. Isso não esconde o conteúdo; esse é o trabalho do HTTPS.

Os provedores são diferentes, então copie a receita exata da página do seu:

| Provedor | Cabeçalho | O que é assinado |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, o valor começa com `sha256=` | O payload |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, com entradas `t=` e `v1=` | Carimbo de data/hora, um ponto e o corpo bruto |

Quando o provedor oferece uma biblioteca oficial, prefira-a. A Stripe recomenda as próprias bibliotecas em vez de uma verificação manual. Escrever a verificação à mão uma vez ainda é o jeito mais rápido de entender o que pode dar errado.

## O projeto: o que você vai construir

Nossa demonstração usa um cabeçalho próprio, `t=<seconds>,v1=<hex>`, parecido com a ideia da Stripe. Ele **não** é um verificador pronto para nenhum provedor. As etapas, em ordem:

1. Recusar um segredo ausente e um corpo grande demais.
2. Interpretar o cabeçalho com rigor: um carimbo de data/hora e ao menos uma assinatura.
3. Calcular o HMAC sobre os bytes exatamente como chegaram.
4. Comparar com `hmac.compare_digest`.
5. Conferir se o carimbo está dentro de cinco minutos.
6. Só agora interpretar o JSON e ler o ID do evento.
7. Enfileirar eventos novos uma única vez e responder rápido.

## O código (executável)

Python 3.9 ou posterior, apenas biblioteca padrão, sem rede. O relógio é passado como número para que cada execução se comporte igual. A primeira verificação reproduz o segredo, o payload e a assinatura de teste que o GitHub publica.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Salve como `hook.py` e rode `python3 hook.py`. Saída da nossa execução em 2026-12-05:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Leia os resultados

**Corpo alterado.** Mudar o valor quebra a assinatura.

**JSON reserializado.** Os dados são idênticos, mas o espaçamento muda, então os bytes mudam. Este é o erro a vigiar em frameworks web: eles interpretam o corpo por você, e então você assina a sua própria versão reescrita. A página da Stripe diz claramente que precisa do corpo bruto. Leia os bytes primeiro, verifique e depois interprete.

**Assinatura não ASCII.** Segundo a [documentação do hmac](https://docs.python.org/3/library/hmac.html), `compare_digest` aceita texto apenas se for ASCII. Codificar os dois lados em bytes faz um cabeçalho estranho ser rejeitado em vez de gerar um erro. Não use `==`, que pode vazar informação de tempo.

**Chave antiga mais chave nova.** O cabeçalho pode trazer várias assinaturas, e basta uma coincidir. A Stripe descreve isso durante a rotação de segredos.

**A mesma entrega de novo.** Retorna 200, mas não enfileira nada. Uma duplicata não é, por si só, um ataque; responder com erro pode apenas provocar mais tentativas.

## Replay e duplicatas

Uma mensagem capturada com assinatura válida continua válida, a menos que você a limite. Duas ferramentas ajudam. Um **carimbo de data/hora assinado** permite rejeitar mensagens antigas; as bibliotecas da Stripe usam por padrão uma tolerância de cinco minutos, e uma nova tentativa recebe um carimbo novo. Um **registro de IDs processados** impede que o mesmo evento aja duas vezes.

O esquema do GitHub assina o payload sem carimbo de data/hora. Suas [boas práticas](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) apontam para o cabeçalho `X-GitHub-Delivery`, que permanece o mesmo no reenvio. Nossa dedução: como a assinatura cobre o payload e não esse cabeçalho, trate o cabeçalho como ajuda contra duplicatas e também torne a própria ação segura para repetir, por exemplo conferindo se o pedido já está marcado como pago.

## Coloque em um servidor de verdade

`receive` só entende o cabeçalho de demonstração acima. Para GitHub, Stripe ou outro remetente real, troque `verify` pela receita ou biblioteca oficial desse provedor, ou toda entrega legítima será rejeitada. Passe a ela a string do cabeçalho e os bytes do corpo intactos, com a hora atual de `int(time.time())`. Depois:

- Atenda apenas por HTTPS e mantenha a verificação de certificado ligada no remetente.
- Carregue o segredo do ambiente ou de um cofre de segredos, nunca do código. Veja [como guardar chaves com segurança](@guide:api-key-safety).
- Limite o tamanho do corpo durante a leitura, não depois de carregar tudo na memória.
- Troque o conjunto e a lista em memória por um banco de dados e uma fila de verdade. Faça "registrar o ID" e "enfileirar" terem sucesso ou falharem juntos, com uma restrição de unicidade no ID.
- Responda rápido. O GitHub espera uma resposta 2xx em até 10 segundos; a Stripe a pede antes de qualquer trabalho lento.
- Não construa um receptor público sobre `http.server`; a [documentação](https://docs.python.org/3/library/http.server.html) diz que ele não é recomendado para produção.
- Registre as rejeições com um motivo, mas não o segredo nem o payload completo.

Alguns frameworks bloqueiam requisições `POST` externas com a proteção contra falsificação de requisição entre sites (CSRF). A Stripe observa que talvez seja preciso isentar a rota do webhook. Faça isso só para essa rota e só com a verificação de assinatura no lugar.

## O que uma assinatura válida não prova

Ela não torna o conteúdo inofensivo. A observação de um cliente dentro de um evento autêntico continua sendo um texto escrito por um estranho. Se você o passar a um modelo, leia sobre [prompt injection](@guide:prompt-injection) e mantenha ações arriscadas atrás de uma conferência humana. O [checklist de uso seguro de IA](@res:safety) é uma boa segunda passada. Se os dados forem pessoais, decida por quanto tempo vai guardá-los e informe isso no seu aviso de privacidade.

Se encontrar um erro neste guia, [conte para nós](@page:contact).

## Para se aprofundar

**A ordem não é garantida.** A Stripe diz que os eventos podem não chegar na ordem em que foram gerados. Não deixe um evento "criado" atrasado sobrescrever um estado "pago" mais recente. Na dúvida, busque o objeto atual na API.

**Entregas perdidas acontecem.** O comportamento de novas tentativas varia. A Stripe documenta tentativas automáticas com recuo exponencial por até três dias no modo real (live); a página do GitHub orienta a reenviar webhooks perdidos após uma indisponibilidade. Não presuma que seu provedor tenta de novo antes de ler a página dele. Uma tarefa periódica de reconciliação que compare seus registros com os do provedor é uma boa rede de segurança.

**Por que HMAC e não um hash simples?** Qualquer um pode calcular o hash de um corpo. Só quem tem o segredo produz o HMAC correspondente. Isso também significa que você poderia produzi-lo, então ele prova a origem entre duas partes, não para um terceiro.

## Perguntas frequentes

### Um token secreto na URL basta?

É mais fraco. URLs tendem a parar em logs e capturas de tela, e o token não diz nada sobre o corpo ter sido alterado. Use assinaturas quando o remetente oferecer.

### E se meu provedor não assina webhooks?

Trate a chamada apenas como um aviso. Antes de agir, busque o objeto real na API do provedor com as suas próprias credenciais e restrinja o acesso das outras formas que o provedor documentar.

### Por que a verificação falha se o segredo está certo?

Confira se você assina os bytes brutos, usa o segredo daquele endpoint e modo exatos, inclui o carimbo ou o prefixo do jeito que o provedor descreve e compara hexadecimal com hexadecimal.

### Posso testar sem uma URL pública?

Sim. O script acima não precisa de nenhuma. Para eventos reais, alguns provedores oferecem ferramentas de encaminhamento, como a Stripe CLI, e serviços de túnel podem expor uma porta local para testes temporários.
