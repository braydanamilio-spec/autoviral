---
id: caching
title: Experimento de prompt caching: a conta de custo e um teste que você pode rodar
description: O prompt caching compensa? Conta de custo para um prompt de 8.000 tokens: 10 requisições custam 19.200 unidades em vez de 82.000, mas requisições espaçadas custam 24% a mais.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | custo | experimento | ponto de equilíbrio | API de LLM | prefixo
value: Um cálculo de custo com premissas declaradas e preços simbólicos, o ponto de equilíbrio, o caso em que o cache perde e um teste de três execuções para verificar você mesmo os acertos de cache.
image: /img/resources/prompt-caching-checklist.svg
image_alt: Comparação em barras do custo relativo de 10 requisições: 82.000 unidades sem cache, 19.200 com cache dentro de cinco minutos, 102.000 quando as requisições são espaçadas demais.
---

O cache não é dinheiro de graça. Com os multiplicadores que a Anthropic documenta, dez requisições que compartilham um prefixo de 8.000 tokens custam cerca de **19.200 unidades em vez de 82.000** se chegarem dentro da vida útil do cache. As mesmas dez requisições, espaçadas por mais de cinco minutos, custam **102.000**, ou seja, 24% a mais do que não usar cache. Esta página mostra a conta e depois um experimento de três execuções para confirmá-la com os seus próprios prompts.

![Custo relativo de dez requisições com e sem cache|82.000 sem cache, 19.200 com cache dentro da janela, 102.000 quando as requisições são espaçadas demais](/img/resources/prompt-caching-checklist.svg)

## A pergunta e a hipótese

**Pergunta.** Para um prompt com um prefixo longo e estável, em que padrão de requisições o cache reduz a conta e quando ele a aumenta?

**Hipótese.** O cache ganha quando pelo menos duas requisições reutilizam o mesmo prefixo antes de o cache expirar, e perde quando cada requisição paga o custo extra de escrita e nunca tem um acerto.

Não chamamos nenhuma API para testar isso. Os números abaixo são aritmética a partir de multiplicadores documentados. A terceira seção traz as execuções para você medir por conta própria.

## Premissas (todas declaradas, todas alteráveis)

Da [documentação de prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) da Anthropic, como a lemos em 2026-12-02:

- Escrever o cache padrão de 5 minutos custa **1,25 vez** o preço base de entrada. A opção de 1 hora custa **2 vezes**.
- Ler do cache custa **0,1 vez** o preço base de entrada na maioria dos modelos. Alguns modelos listam um multiplicador de leitura menor (0,05 ou 0,025), então confira o seu.
- A vida útil padrão é de 5 minutos, renovada sem custo extra a cada vez que o conteúdo em cache é usado.
- Prompts abaixo de um tamanho mínimo não entram no cache e nenhum erro é retornado. O mínimo depende do modelo (a página lista 512, 1.024, 2.048 e 4.096 tokens para modelos diferentes).

Nosso cenário (ilustrativo, não é um benchmark):

- Prefixo estável: T = 8.000 tokens (instruções, texto de referência, exemplos).
- Parte nova por requisição: 200 tokens (a pergunta do usuário).
- Os tokens de saída são ignorados, já que o cache não os altera.
- Medimos o custo em **unidades de tokens** ao preço base de entrada. Multiplique pelo seu preço por token para obter o dinheiro. Os preços ficam simbólicos de propósito: pegue-os na página de preços atual do seu provedor.

## Experimento 1: sem cache vs cache dentro da janela

Dez requisições, todas em até 5 minutos.

| Caso | Cálculo | Unidades de tokens |
| --- | --- | --- |
| Sem cache | 10 x (8.000 + 200) | 82.000 |
| Com cache, leitura 0,1 | escrita 8.000 x 1,25 + 200, depois 9 x (8.000 x 0,1 + 200) | 10.200 + 9.000 = 19.200 |
| Com cache, leitura 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Economia: 19.200 / 82.000 = 23,4% do custo original, ou seja, **76,6% a menos**. Com uma taxa de leitura de 0,05, 81% a menos.

**Ponto de equilíbrio.** O custo do prefixo com cache após N requisições é `T x (1.25 + 0.1 x (N - 1))`; sem cache, `T x N`. Resolva `1.25 + 0.1 (N - 1) < N`: N > 1,22. Ou seja, **a segunda requisição já compensa**, se houver acerto.

## Experimento 2: onde o cache perde

Se as requisições chegam com mais de 5 minutos de intervalo, cada uma encontra um cache expirado e paga a escrita de novo.

| Caso | Cálculo | Unidades de tokens |
| --- | --- | --- |
| Sem cache | 10 x 8.200 | 82.000 |
| Com cache, toda requisição erra | 10 x (8.000 x 1,25 + 200) | 102.000 |
| Cache de 1 hora, intervalos abaixo de 1 hora | 8.000 x 2 + 200, depois 9 x (800 + 200) | 16.200 + 9.000 = 25.200 |

Tráfego espaçado com o cache padrão: **24,4% a mais** do que sem cache. A opção de 1 hora tem uma escrita mais cara, mas ganha se os intervalos ficarem entre 5 e 60 minutos. Calcule os seus intervalos reais a partir dos logs antes de escolher.

**Total do dia.** Cinco rajadas de dez requisições por dia: sem cache, 5 x 82.000 = 410.000 unidades; com cache, 5 x 19.200 = 96.000 unidades. São os mesmos 76,6%, na escala do seu preço.

## Experimento 3: rode você mesmo em três chamadas

Este esboço usa a Messages API da Anthropic. Não rodamos este código exato aqui; confira os nomes dos campos na documentação. Use um prefixo maior que o mínimo do seu modelo.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

Os três números são os tokens de escrita no cache, de leitura do cache e de entrada normal. Segundo a documentação, a entrada total é a soma dos três. Se escrita e leitura forem ambas 0, o prompt não foi para o cache.

Formato esperado da tabela de resultados (preencha com os seus números):

| Execução | Escrita | Leitura | Entrada normal |
| --- | --- | --- | --- |
| 1: primeira chamada | cerca de T | 0 | cerca de 200 |
| 2: segunda chamada, mesmo prefixo | 0 | cerca de T | cerca de 200 |
| 3: segunda chamada, com um carimbo de data e hora no topo | cerca de T | 0 | cerca de 200 |

A execução 3 mostra o bug clássico: qualquer mudança no prefixo recalcula tudo o que vem depois da primeira diferença.

## Regras de estrutura e por que cada uma funciona

O cache reutiliza o **prefixo** de um prompt, então a ordem importa.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Conteúdo estável primeiro.** Por quê: o cache compara a partir do início. Verifique: a sua contagem de leitura é igual ao tamanho da parte estável.
- **Conteúdo variável por último.** Por quê: a pergunta do usuário muda a cada vez, então precisa ficar depois da parte em cache.
- **Sem carimbos de data e hora, nomes de usuário nem IDs aleatórios perto do topo.** Por quê: um caractere alterado no começo quebra a correspondência. Verifique: compare (diff) os primeiros 500 caracteres de duas requisições.
- **Ferramentas, exemplos e documentos sempre na mesma ordem.** Por quê: trocar a ordem é uma mudança.
- **Evite pequenas edições de redação na parte estável.** Por quê: cada edição força uma nova escrita ao preço com acréscimo.

## Erros comuns

- Ativar o cache em prompts de uso único.
- Ler só a contagem total de entrada, e não escrita e leitura separadamente.
- Presumir um acerto quando o prompt está abaixo do tamanho mínimo.
- Colocar a data atual no prompt do sistema.
- Comparar provedores pelo desconto de destaque sem conferir os custos de escrita e as vidas úteis.

## Para se aprofundar

**Outros provedores.** O [guia de prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) da OpenAI descreve o cache como ativado por padrão nos modelos compatíveis, com a entrada em cache recebendo um desconto que depende do modelo. A [documentação de cache do Gemini](https://aistudio.google.com/docs/caching), do Google, descreve o cache implícito e o cache explícito que você mesmo gerencia. A lógica do ponto de equilíbrio é a mesma; os números mudam.

**Latência.** O cache também pode reduzir o tempo até o primeiro token em prefixos longos. Meça em vez de presumir.

**Rajadas em paralelo.** Se você dispara muitas requisições idênticas no mesmo instante, a primeira ainda pode estar escrevendo o cache quando as outras começam. Não testamos isso; meça com o teste de três chamadas antes de contar com isso.

**Quando o nosso conselho não se aplica.** Prompts curtos, tarefas únicas e prompts que mudam no topo não ganham nada. E o cache muda a cobrança e a velocidade, não as respostas.

## Perguntas frequentes

### O cache muda as respostas do modelo?

Não. Ele muda como a entrada repetida é processada e cobrada.

### Como sei que funcionou?

Leia os campos de uso: uma leitura de cache acima de zero na segunda requisição e nas seguintes. Se as leituras ficarem em zero, compare dois prompts consecutivos e veja a primeira diferença.

### E se as minhas requisições têm minutos de intervalo?

Compare o cache padrão de 5 minutos com a opção de 1 hora usando os seus intervalos reais, como no Experimento 2.

### O prefixo é curto demais?

Os modelos têm um tamanho mínimo para entrar no cache. Abaixo dele, nada é guardado e nenhum erro aparece.

### Posso usar os mesmos números em outros provedores?

Não. Multiplicadores, mínimos e vidas úteis variam. Refaça a tabela com a lista de preços atual deles.

## Fontes

Última conferência: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Preços, tamanhos mínimos e vidas úteis mudam, então confira de novo antes de contar com qualquer número desta página.

## Relacionados

- [Prompt caching explicado](@guide:caching)
- [O que são tokens](@guide:tokens)
- [Janela de contexto explicada](@guide:context)
- Prompts do sistema explicados
- [Por que a IA esqueceu: solução de problemas de contexto](@res:context)

## Checklist para imprimir {#print}

### O cache é adequado para este prompt?

- [ ] O mesmo texto longo (instruções, documentos, exemplos) é enviado muitas vezes.
- [ ] As requisições chegam com frequência suficiente para reutilizar o cache antes de ele expirar.
- [ ] O prompt é maior que o tamanho mínimo que o provedor aceita para cache.

Se as três condições forem verdadeiras, o cache provavelmente ajuda.

### Estrutura

- [ ] O conteúdo estável vem primeiro: instruções, material de referência, exemplos.
- [ ] O conteúdo variável vem por último: a pergunta atual do usuário.
- [ ] Sem carimbos de data e hora, nomes de usuário nem IDs aleatórios perto do topo.
- [ ] Ferramentas, exemplos e documentos estão sempre na mesma ordem.
- [ ] Evito pequenas edições de redação na parte estável.

### Verificação

- [ ] Li o relatório de uso: escrita no cache, leitura do cache e tokens de entrada normais.
- [ ] As leituras de cache estão acima de zero na segunda requisição e nas seguintes.
- [ ] Se as leituras são zero, comparo dois prompts consecutivos para achar a primeira diferença.

### Lembretes

- [ ] Conferi a documentação atual do meu provedor para preços, tamanhos mínimos e vidas úteis.
- [ ] Lembro que o cache não muda as respostas, só como a entrada repetida é processada e cobrada.
