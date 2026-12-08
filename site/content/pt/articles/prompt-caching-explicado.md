---
id: caching
title: Mini-projeto de prompt caching: acertos de cache em 45 min
description: Simule um cache de prompt offline, ache o que quebra o prefixo, calcule seu ponto de equilíbrio e confirme os acertos pelos campos de uso de uma API real.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Um simulador offline de cobrança de cache de prefixo (vida útil de 5 minutos e de 1 hora, quatro padrões de tráfego), uma tabela de ponto de equilíbrio e uma ferramenta de diferença de prefixo, tudo executado por nós.
verified: 2026-12-04
updated: 2026-12-08
code_test: run
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

A documentação da Anthropic diz, em paráfrase nossa, que a API pode retomar a partir de um prefixo guardado do seu prompt em vez de processá-lo de novo, e que o relatório de uso mostra quanto foi gravado e quanto foi lido. É fácil concordar com isso sem pensar muito. A pergunta mais difícil é se o *seu* tráfego realmente vai se beneficiar, porque o mesmo recurso pode reduzir a conta ou aumentá-la.

Por isso este mini-projeto começa offline. Em cerca de 45 minutos você vai simular um cache, calcular seu ponto de equilíbrio, montar uma pequena ferramenta que encontra o que quebra um acerto e, só então (opcionalmente), gastar alguns centavos para confirmar tudo numa API real. Os passos 1 a 3 só precisam de Python 3. Se você usa apenas aplicativos de chat, não controla o cache por conta própria, mas a regra de organização ainda ajuda a estruturar prompts longos.

## O modelo mental em um parágrafo

Um modelo processa a entrada a cada requisição. Se um bloco longo de instruções, com milhares de [tokens](@guide:tokens), é idêntico em mil perguntas por dia, esse trabalho é repetido mil vezes. O prompt caching guarda o **prefixo** já processado por um tempo limitado. Uma requisição posterior que começa exatamente com o mesmo conteúdo o lê de volta a uma tarifa menor. Gravar a entrada pode custar mais do que a entrada comum, então um cache que ninguém lê é prejuízo. A resposta é produzida do mesmo jeito; só o processamento e a cobrança mudam.

## Passo 1: ponto de equilíbrio, antes de qualquer código num servidor

Considere o preço do prefixo na tarifa base de entrada como 1. Os multiplicadores publicados pela Anthropic (conferidos em 2026-12-04) são 1,25 para uma gravação de 5 minutos, 2 para uma gravação de 1 hora e 0,1 para uma leitura, com tarifas de leitura menores em alguns modelos mais novos (0,05 e 0,025). Conte quantas requisições são necessárias para o cache ficar mais barato, supondo que toda requisição depois da primeira acerte.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

Com a gravação de 5 minutos, a segunda requisição já paga o investimento. Com a gravação de 1 hora, é preciso uma terceira. Isso vale só para o prefixo em cache, não para a parte que muda nem para a saída.

## Passo 2: simule o seu tráfego

O ponto de equilíbrio pressupõe acertos. Os acertos reais dependem do intervalo entre as requisições. Esta **simulação** segue regras da documentação da Anthropic: a vida útil é renovada cada vez que a entrada é usada e é contada a partir do início da requisição. Premissas: um único prefixo estável, requisições dadas em minutos desde o início, cada requisição começa exatamente no horário listado e não há remoção por outros motivos.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

Esta tabela é a decisão inteira. Com tráfego denso, as duas vidas úteis funcionam e vence a gravação mais barata. Com uma requisição a cada 8 minutos, o cache de 5 minutos é gravado 20 vezes e **custa mais do que não usar cache**, enquanto o de 1 hora sai bem mais barato. Com uma requisição a cada 90 minutos, os dois perdem. Troque as listas por horários dos seus próprios logs.

## Passo 3: ache o que quebra o prefixo

A comparação vai desde o começo, e a Anthropic monta o prefixo na ordem ferramentas, depois sistema, depois mensagens. Uma diferença logo no início estraga tudo o que vem depois. Este auxiliar compara duas requisições e mostra onde elas divergem.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

Caracteres são só um substituto: os provedores comparam tokens ou blocos de conteúdo, não caracteres. O que importa é o formato do resultado. Em projetos reais, mantenha esta ordem:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Passo 4 (opcional): confirme numa API real

Esta parte **não** foi executada por nós (exige a sua própria chave de API). Ela segue o formato de requisição da documentação da Anthropic. Instale `anthropic`, defina `ANTHROPIC_API_KEY` no ambiente, coloque um nome de modelo atual no lugar do marcador e rode duas vezes em até cinco minutos.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Espere um número grande na primeira posição na primeira execução e um número grande na segunda posição na seguinte. Segundo a documentação, `input_tokens` conta apenas o que vem depois do último ponto de corte, então a entrada total verdadeira é a soma dos três.

Se as leituras continuam em zero:

1. O prefixo está acima do mínimo do modelo? A Anthropic lista de 512 a 4.096 tokens, dependendo do modelo, e prompts menores são processados sem cache e sem erro.
2. Rode a comparação do passo 3 em duas requisições reais.
3. Nomes, descrições ou parâmetros das ferramentas mudaram? Isso invalida o cache inteiro.
4. Passou mais tempo do que a vida útil entre as chamadas?
5. Você disparou requisições em paralelo? Uma entrada só fica disponível depois que a primeira resposta começa.
6. O `cache_control` está no último bloco que permanece idêntico, e não num bloco que muda?

## Para se aprofundar

**Limites que surpreendem.** Na Anthropic você pode definir até 4 pontos de corte, e a busca volta no máximo 20 blocos a partir de cada um, então uma conversa que cresce mais do que isso entre duas gravações pode perder o acerto. Os caches não são compartilhados entre organizações.

**Outros provedores (conferidos em 2026-12-04).** O [guia](https://developers.openai.com/api/docs/guides/prompt-caching) da OpenAI descreve um mínimo de 1.024 tokens para o GPT-5.6 e posteriores, uma tarifa de gravação de 1,25x para uma vida útil padrão de 30 minutos, leituras a 0,1x ou 0,05x conforme o modelo e `cached_tokens` no uso. A [documentação do Gemini](https://aistudio.google.com/docs/caching), do Google, descreve cache implícito sem sobretaxa de gravação, um mínimo de 4.096 tokens nos modelos Gemini 3 e 4, e afirma que a retenção é feita no melhor esforço, sem economia garantida.

**Onde isto se encaixa.** O cache é uma alavanca entre várias. Prompts menores, [recuperação](@guide:rag) em vez de documentos inteiros e histórico resumido reduzem o que você envia. Tokens em cache continuam ocupando a [janela de contexto](@guide:context). Um desenho comum é um [prompt do sistema](@guide:system-prompts) em cache seguido do material que muda. Ferramentas de programação como o [Claude Code](@guide:claude-code) também dependem de um começo estável.

**Privacidade.** O conteúdo em cache continua sendo dado seu. Leia os termos de retenção e nunca coloque segredos de um usuário específico num prefixo compartilhado.

**Quando isto não se aplica:** prompts abaixo do mínimo, requisições avulsas e tráfego muito espaçado. Não medimos latência, então não fazemos nenhuma afirmação própria sobre ela.

Use a [checklist gratuita de prompt caching](@res:caching) para auditar um prompt antes de colocá-lo no ar.

## Fontes

**Última conferência: 2026-12-04.**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Perguntas frequentes

### O prompt caching muda as respostas que recebo?

Muda como a entrada é processada e cobrada, não o que é perguntado ao modelo.

### Quanto tempo dura um prompt em cache?

Depende do provedor e do modelo: 5 minutos ou 1 hora na Anthropic, com outros padrões nos demais. Consulte a documentação atual.

### Cache é o mesmo que o modelo lembrar de mim?

Não. É uma otimização temporária para conteúdo idêntico, não uma memória sobre você.

### O cache pode aumentar a minha conta?

Pode, quando as gravações custam mais e as entradas expiram antes que alguém as leia, como mostra a linha de 8 minutos acima.
