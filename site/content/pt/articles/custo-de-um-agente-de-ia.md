---
id: agent-cost
title: Custo de um agente de IA: por que cresce e como estimar
description: Uma fórmula e um script em Python que calculam o preço de uma execução de agente por número de passos, com preços da API do Claude de 2026-12-06, com e sem cache.
order: 202
category: agents-tools
tags: agente de IA|custo de API|prompt caching
tagkeys: ai-agent|cost|prompt-caching
flow: Conte os tokens fixos>Conte os tokens por passo>Escolha o número de passos>Calcule com e sem cache>Defina limites
glance: Causa raiz=o histórico é reenviado a cada passo|20 passos=595.000 tokens de entrada (premissa)|Primeira correção=limitar os passos
anchors: custo de agente de IA|quanto custa rodar um agente de IA|calculadora de custo da API do Claude|economia com prompt caching
sources: Preços da API do Claude|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: visão geral de uso de ferramentas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: contagem de tokens|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Intermediário
value: Um modelo de custo executável por número de passos, uma tabela para três modelos Claude com e sem cache e as alavancas ordenadas por efeito.
format: experiment
opening: number-from-a-source
date: 2026-12-07
publish_at: 2026-12-07T12:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O Claude Sonnet 5.5 custa US$ 2 por milhão de tokens de entrada e US$ 10 por milhão de tokens de saída ([página de preços](https://platform.claude.com/docs/en/about-claude/pricing), consultada em 2026-12-06). Parece barato. Mas uma execução de agente com 20 passos, nas premissas abaixo, lê **595.000 tokens de entrada** e custa cerca de **US$ 1,29** sem cache, ou **US$ 0,29** com cache. Com cem execuções por dia, a diferença fica em torno de US$ 100.

É um cálculo a partir de premissas declaradas, não uma fatura real. A fórmula está abaixo para você usar os seus números. Para um formulário rápido, use o [estimador de custo de agentes](/pt/apps/agent-cost-estimator/).

## Por que a conta cresce mais rápido que os passos

A API não se lembra por você. A cada passo, um [agente](@guide:agents) reenvia as instruções do sistema, as definições das ferramentas e todas as chamadas e resultados anteriores. O passo 20 paga por tudo o que veio nos 19 anteriores.

Seja `S` a parte fixa, `H` o que cada passo acrescenta ao histórico e `n` o número de passos. Total de tokens de entrada:

```text
n × S + H × n × (n − 1) / 2
```

O segundo termo cresce com o quadrado. Com `S` = 6.000 e `H` = 2.500: 5 passos leem 55.000 tokens, 20 passos leem 595.000 e 40 passos leem 2.190.000. Dobrar os passos de 20 para 40 multiplica a entrada por cerca de 3,7.

## As premissas

| Item | Valor | De onde vem o seu número real |
| --- | --- | --- |
| Prompt do sistema e ferramentas | 6.000 tokens | [Contagem de tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting) antes de enviar |
| Resultado de ferramenta por passo | 2.000 tokens | Contagem de tokens, ou o aumento da entrada total entre passos menos a saída anterior |
| Saída por passo | 500 tokens | O campo `usage` |
| Cache | Escritas de 5 minutos, cada passo dentro de 5 minutos | Campos de leitura e escrita de cache em `usage` |

Definições de ferramentas também são tokens de entrada. A página de preços lista ainda um prompt do sistema de uso de ferramentas que a API acrescenta, por exemplo 286 tokens no Sonnet 5.5 com `auto`. Contamos isso dentro dos 6.000.

## Preços usados aqui

USD por milhão de tokens, da [página de preços da Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) em 2026-12-06:

| Modelo | Entrada | Escrita de cache de 5 minutos | Leitura de cache | Saída |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompts de até 100.000 tokens) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

A leitura de cache custa 0,05 vez o preço de entrada no Sonnet 5.5 e no Opus 5.5 e 0,1 vez no Haiku 5.5, como a página de preços lista. O Haiku 5.5 tem uma faixa mais cara para prompts acima de 100.000 tokens (US$ 0,50 de entrada, US$ 2,50 de saída). Uma execução longa de agente pode ultrapassá-la facilmente.

## Faça as contas

Salve como `agent_cost.py`, edite `SYSTEM`, `PER_STEP`, `OUT` e os passos no laço `(5, 20, 40)` e rode `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Nossa saída, em USD por execução:

| Modelo | 5 passos | 20 passos | 40 passos |
| --- | --- | --- | --- |
| Haiku 5.5, sem cache / com cache | 0,0067 / 0,0036 | 0,0645 / 0,0171 | acima de 100.000 tokens, outra faixa |
| Sonnet 5.5, sem cache / com cache | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, sem cache / com cache | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

No Sonnet 5.5 com 40 passos, o cache sai quase 7 vezes mais barato. Com 5 passos, apenas cerca de 2 vezes, porque há pouco para reler.

## Alavancas, em ordem

1. **Limite os passos.** Coloque `max_steps` no seu laço. Isso para um agente travado.
2. **Ative o [prompt caching](@guide:caching).** Mantenha o início do prompt inalterado: um carimbo de data e hora no topo das instruções já basta para quebrar o cache. Veja na [documentação](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) o tamanho mínimo e o tempo de vida.
3. **Enxugue os resultados das ferramentas.** Devolva as 20 linhas relevantes, não o arquivo inteiro. `H` está no termo ao quadrado.
4. **Resuma o histórico antigo** quando a [janela de contexto](@guide:context) encher, e aceite que o cache será escrito de novo depois.
5. **Combine modelo e tarefa.** Classificação ou extração podem ir para um modelo mais barato, depois de medir a qualidade. Veja [como escolher um modelo](@guide:choosing-an-ai-model).

Um teste rápido da alavanca 3 com a fórmula: reduzir os resultados de ferramenta de 2.000 para 500 tokens em 20 passos leva a entrada de 595.000 para 310.000, quase a metade.

## Meça antes de confiar

Toda resposta da API tem um campo `usage`. Registre por execução: passos, tokens de entrada, escritas de cache, leituras de cache e tokens de saída. Se as leituras de cache forem zero a partir do segundo passo, o cache não está funcionando.

Compare a estimativa com os logs depois de 20 a 50 execuções reais. A dispersão importa mais que a média: algumas poucas execuções de 60 passos podem ser a maior parte da conta.

## Para se aprofundar

O modelo deixa coisas de fora: escritas de cache de 1 hora custam mais e ferramentas do lado do servidor somam tarifas (a página de preços lista busca na web a US$ 10 por 1.000 buscas, mais tokens). Há ainda as novas tentativas após erros e os [tokens de raciocínio](https://platform.claude.com/docs/en/build-with-claude/thinking), ativos por padrão nesses três modelos e cobrados como saída (os 500 tokens de saída por passo precisam incluí-los). Se o intervalo entre passos passar do tempo de vida do cache, você paga para escrever de novo.

Leitura relacionada: [o que são tokens](@guide:tokens), [se você precisa de um agente](@guide:agents) e a [calculadora de prompt caching](/pt/apps/prompt-caching-calculator/).

## Perguntas frequentes

### Agentes dentro de um app por assinatura custam do mesmo jeito?

Não. Este artigo calcula a API paga por token. Planos de assinatura têm limites e regras próprios.

### O que pesa mais, entrada ou saída?

A saída custa 5 vezes mais por token nos modelos acima, mas um agente de vários passos lê muito. Na execução de 20 passos no Sonnet sem cache, a entrada é US$ 1,19 e a saída US$ 0,10.

### O cache piora as respostas?

O cache reaproveita texto de prompt já processado e não muda o que você envia. O trabalho é manter o prefixo idêntico.

### Como evitar uma fatura surpresa?

Defina limites de passos e tokens no código, um limite de gastos no console da API e um alerta quando uma execução passar do patamar que você escolher.
