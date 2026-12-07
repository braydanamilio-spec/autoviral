---
id: tokens
title: Tokens de IA explicados: mitos, fatos e como contá-los
description: O que é um token de IA, como estimá-lo (cerca de 4 caracteres ou 0,75 palavra) e seis mitos que fazem os chats custar mais, com exemplos de contagem passo a passo.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: tokens | janela de contexto | custo | prompt caching | contagem
value: Seis mitos comuns sobre tokens, cada um com uma contagem passo a passo que você pode repetir, mais uma checklist de dez pontos para economizar.
image: /img/resources/tokens-cheat-sheet.svg
image_alt: Gráfico de barras mostrando os tokens de entrada crescendo de 3.050 para 3.750 ao longo de três turnos de um mesmo chat, com a regra prática de tokens para o inglês.
---

Uma amiga cola um relatório de três páginas num chat e faz três perguntas curtas. Ela acha que gastou algumas centenas de tokens. Em muitas configurações de chat, ela enviou cerca de 10.200 tokens de entrada, porque cada turno levou o relatório de novo. Os números abaixo são um exemplo com premissas declaradas, não a medição de um produto específico.

![Os tokens de entrada crescem a cada turno de um chat|Exemplo: um relatório de 3.000 tokens e três perguntas curtas. Ilustração, não uma medição.](/img/resources/tokens-cheat-sheet.svg)

Esta página percorre seis mitos sobre tokens. Cada um traz o fato, uma contagem que você pode repetir e como conferir por conta própria. No fim há uma checklist para imprimir.

## Primeiro, o que é um token

Um token é um pedaço de texto que o modelo lê ou escreve. Pode ser uma palavra inteira, parte de uma palavra, um sinal de pontuação ou um trecho de código. Um programa chamado tokenizador corta o seu texto nesses pedaços antes que o modelo o veja. Veja o nosso [guia de LLM em linguagem simples](@guide:llm-explained) para entender onde isso se encaixa.

Para texto comum em inglês, uma regra aproximada basta para planejar:

| Item | Tokens aproximados |
| --- | --- |
| 1 token | cerca de 4 caracteres ou 0,75 palavra |
| 100 palavras | de 130 a 140 |
| 1 página (500 palavras) | de 650 a 700 |
| 1.000 palavras | de 1.300 a 1.400 |

São estimativas. As contagens exatas dependem do modelo, porque cada família de modelos tem o seu próprio tokenizador.

## Mito 1: “Um token é uma palavra”

**O que é verdade:** um token costuma ser menor ou maior que uma palavra. Palavras curtas e comuns geralmente são um token. Palavras longas ou raras se dividem em vários pedaços. Números, emojis e código muitas vezes se dividem bastante.

**Conte:** pegue 1.000 palavras em inglês. Com 0,75 palavra por token, divida: 1.000 / 0,75 = cerca de 1.333 tokens. Isso bate com a tabela.

**Verifique:** cole o seu próprio texto no contador de tokens do seu provedor. A Anthropic documenta a [contagem de tokens](https://docs.anthropic.com/en/docs/build-with-claude/token-counting), e a OpenAI oferece uma [página de tokenizador](https://platform.openai.com/tokenizer) para os seus modelos.

## Mito 2: “Só conta o que eu digito”

**O que é verdade:** os dois lados contam: tokens de entrada (o que você envia) e tokens de saída (o que o modelo escreve). Os provedores geralmente cobram os dois separadamente. Confira a página de preços atual do seu provedor para ver as tarifas reais.

**Conte:** você envia um briefing de 500 palavras (cerca de 675 tokens) e recebe uma resposta de 800 palavras (cerca de 1.075 tokens). Esse turno usou cerca de 1.750 tokens no total, e mais da metade foi a resposta.

**Verifique:** a maioria das APIs devolve um campo de uso com as contagens de entrada e de saída de cada chamada. Num aplicativo de chat, procure um indicador de uso ou de contexto, se houver.

## Mito 3: “Cada mensagem nova começa do zero”

**O que é verdade:** o modelo não tem memória entre as chamadas. Para manter uma conversa, o aplicativo envia as mensagens anteriores de novo. Por isso cada turno tende a ser maior que o anterior.

**Exemplo passo a passo (nossas premissas).** Um relatório de 3.000 tokens. Cada pergunta tem 50 tokens. Cada resposta tem 300 tokens. O aplicativo reenvia tudo a cada turno e não encurta o histórico.

| Turno | O que é enviado | Tokens de entrada | Saída |
| --- | --- | --- | --- |
| 1 | relatório + pergunta | 3.050 | 300 |
| 2 | turno 1 (entrada + resposta) + nova pergunta | 3.400 | 300 |
| 3 | turno 2 (entrada + resposta) + nova pergunta | 3.750 | 300 |
| Total | | 10.200 | 900 |

Se você tivesse começado um chat novo só com a seção de que precisava (digamos 500 tokens), três turnos custariam bem menos. Alguns aplicativos cortam ou comprimem as mensagens antigas, então os seus totais reais podem ser diferentes.

**Verifique:** chame a API duas vezes e compare as contagens de entrada informadas, ou acompanhe o medidor de contexto, se o seu aplicativo tiver um.

## Mito 4: “Uma janela de contexto maior significa que devo enchê-la”

**O que é verdade:** a janela de contexto é o máximo que um modelo consegue tratar numa conversa, entrada e saída juntas. É um limite, não uma meta. Uma janela mais cheia custa mais e é mais lenta, e a passagem relevante pode se perder no meio do resto. A [documentação de janelas de contexto](https://platform.claude.com/docs/en/build-with-claude/context-windows) da Anthropic explica o que enche a janela. O nosso [guia da janela de contexto](@guide:context) cobre o lado prático.

**Conte:** suponha que a sua janela seja de 200.000 tokens. Um livro de 600 páginas, a cerca de 650 tokens por página, tem cerca de 390.000 tokens. Não cabe. Um capítulo de 10 páginas (cerca de 6.500 tokens) cabe com folga e normalmente dá uma resposta mais precisa.

**Verifique:** faça uma pergunta cuja resposta esteja no meio de um texto longo colado e veja se o modelo a encontra. Depois repita só com a parte relevante.

## Mito 5: “Outros idiomas e código custam o mesmo”

**O que é verdade:** a regra dos 4 caracteres vale para prosa em inglês. Muitos outros idiomas, código-fonte, JSON e tabelas costumam precisar de mais tokens para o mesmo significado. O tamanho da diferença depende do tokenizador, então não damos um multiplicador fixo.

**Conte:** não adivinhe. Pegue o mesmo parágrafo em dois idiomas e passe os dois pelo contador. Compare os totais.

**Verifique:** sempre conte os seus dados reais quando o trabalho for grande ou repetido.

## Mito 6: “Raciocínio e ferramentas são de graça”

**O que é verdade:** alguns modelos gastam tokens em raciocínio interno antes da resposta visível. As chamadas de ferramentas e os seus resultados também entram no contexto. Confira a documentação do seu provedor para ver como isso é cobrado e contado no modelo que você usa.

**Conte:** um agente que chama uma ferramenta de busca cinco vezes, com cerca de 800 tokens por resultado, acrescenta cerca de 4.000 tokens antes de escrever qualquer coisa. Veja o nosso [guia de agentes de IA](@guide:agents) para entender como os ciclos crescem.

**Verifique:** leia os campos de uso depois de uma execução com ferramentas, não só o texto visível.

## Erros comuns

- Estimar só pela resposta visível e esquecer o histórico reenviado.
- Colar um documento inteiro quando só uma seção é necessária.
- Manter um chat aberto por dias, misturando assuntos sem relação.
- Confiar na regra dos 4 caracteres para código, tabelas ou texto em outros idiomas.
- Cortar tokens a ponto de o prompt perder o contexto de que o modelo precisa. Menos tokens nem sempre é melhor; menos tokens, e melhores, é.

## Para se aprofundar

**Os tokenizadores são diferentes.** O mesmo texto dá contagens diferentes em modelos diferentes, então um orçamento feito com um tokenizador pode errar em outro. Conte com o tokenizador do modelo que você vai chamar.

**O cache muda o preço da entrada repetida.** Se você envia as mesmas instruções longas ou o mesmo documento a cada chamada, o [prompt caching](@guide:caching) pode reduzir o custo da parte repetida. Suporte, tamanhos mínimos e limites de tempo variam conforme o provedor, então leia a documentação atual. Veja a [documentação de prompt caching da Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Recuperação em vez de colar.** Se a fonte é grande, a [recuperação (RAG)](@guide:rag) envia só as passagens que importam para cada pergunta.

**Escolha do modelo.** Um modelo menor muitas vezes basta para tarefas simples. O nosso [guia de escolha de modelo](@guide:choosing-an-ai-model) tem um método de decisão.

**Quando este conselho não se aplica:** se você usa um plano de chat de preço fixo e nunca chama uma API, talvez não pague por token. O limite de contexto e a velocidade continuam valendo.

## Perguntas frequentes

### Quantos tokens são 1.000 palavras?

Para prosa em inglês, cerca de 1.300 a 1.400. Trate como uma estimativa e conte com a ferramenta do seu provedor quando importar.

### Eu pago por tokens que não vejo?

Possivelmente. O histórico reenviado, as instruções do sistema, os resultados de ferramentas e o raciocínio podem contar. Confira os campos de uso que o seu provedor devolve.

### Um prompt mais curto sempre dá uma resposta melhor?

Não. Corte o texto repetido e irrelevante, mas mantenha os fatos que o modelo não tem como saber. O nosso [guia de hábitos de prompt](@guide:prompts) mostra o que manter.

### Por que o meu chat longo piora com o tempo?

O contexto se enche de material antigo, e fatos importantes podem se perder. Resuma a conversa e depois comece um chat novo com o resumo.

### Um token é igual em todos os modelos?

Não. Cada família de modelos tem o seu próprio tokenizador e as suas próprias regras de contagem.

## Fontes

Última conferência: 2026-12-02.

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## Relacionados

- [O que são tokens? O artigo completo](@guide:tokens)
- [Janela de contexto explicada](@guide:context)
- [Prompt caching explicado](@guide:caching)
- [Análise de um prompt: do ruim ao bom](@res:prompts)
- [RAG para iniciantes](@guide:rag)

## Checklist para imprimir {#print}

### O que é um token

- [ ] Um token é um pedaço de texto: uma palavra, parte de uma palavra, um sinal de pontuação ou um trecho de código.
- [ ] Tokens de entrada (o que eu envio) e tokens de saída (o que o modelo escreve) são contados.
- [ ] Janela de contexto = o máximo de tokens numa conversa, entrada e saída juntas.

### Regra prática (texto em inglês)

- [ ] 1 token é cerca de 4 caracteres ou 0,75 palavra.
- [ ] 100 palavras são de 130 a 140 tokens; 1 página (500 palavras) são de 650 a 700; 1.000 palavras são de 1.300 a 1.400.
- [ ] Outros idiomas, código e dados muito formatados costumam precisar de mais; uso o contador de tokens do meu provedor para números exatos.

### Economia

- [ ] Começo um chat novo quando o assunto muda.
- [ ] Peço um formato e um tamanho de saída específicos.
- [ ] Colo só a parte relevante de um documento.
- [ ] Removi assinaturas, cabeçalhos repetidos e texto padrão.
- [ ] Troquei explicações longas por uma lista curta de tópicos.
- [ ] Reaproveito instruções estáveis com prompt caching quando o meu provedor oferece.
- [ ] Uso um modelo menor para tarefas simples.
- [ ] Conferi a contagem real de tokens em trabalhos importantes ou caros.
- [ ] Sei que o raciocínio e os resultados de ferramentas podem acrescentar tokens.
- [ ] Pedi ao modelo que resumisse conversas longas antes de continuar.

### Lembre-se

- [ ] Menos tokens, e melhores: um prompt focado normalmente custa menos e dá uma resposta melhor.
