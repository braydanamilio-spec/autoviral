---
id: video-hallucination
title: Por que a IA inventa e fala com tanta certeza (e 4 soluções)
description: Por que a IA inventa e fala com tanta certeza (e 4 soluções). Resumo por capítulo, números com fonte e dicas para aplicar hoje.
date: 2026-12-12
order: 900
category: basics
flow: O que é alucinação>Pontuação premia o chute>Medições reais>Aprofundando: fatos vistos uma vez>4 formas de reduzir
glance: Vídeo=6:01, 7 capítulos|Fontes=4 documentos primários|Verificado=2026-12-12
sources: [2509.04664] Why Language Models Hallucinate|https://arxiv.org/abs/2509.04664;;Why Language Models Hallucinate|https://arxiv.org/html/2509.04664v1;;Why language models hallucinate / OpenAI|https://openai.com/index/why-language-models-hallucinate/;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Iniciante
verified: 2026-12-12
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: por-que-a-ia-inventa-e-fala-com
status: draft_post
---

Três chatbots, uma pergunta simples, nenhuma resposta certa. Então por que a IA inventa, mas soa tão segura?

Esta página acompanha o vídeo. Além do vídeo, você tem os tempos de cada capítulo, uma tabela com os números e suas fontes, uma seção mais técnica e perguntas frequentes.

{{video}}

Pesquisadores pediram a cada chatbot o título da tese de doutorado de um autor, em maio de dois mil e vinte e cinco.

Os três chatbots deram três títulos diferentes, com anos que iam de dois mil e dois a dois mil e sete.

Nenhum dos três títulos estava correto. E nenhum dos três anos estava correto também.

Cinco paradas hoje: o que é, por que a nota premia o chute, números reais, fatos raros e quatro soluções.

## Parte 1: O que é alucinação

*No vídeo: 0:31–1:16*

Isso se chama alucinação. A OpenAI define como uma afirmação plausível, mas falsa, feita por um modelo de linguagem.

> Alucinação: afirmações plausíveis, mas falsas.

O perigo é o tom. Uma frase verdadeira e uma inventada parecem igualmente fluidas e específicas.

| Resposta verdadeira | Resposta inventada |
| --- | --- |
| Fluida | Fluida |
| Detalhes específicos | Detalhes específicos |
| Tom confiante | Tom confiante |

Então só o estilo do texto não diz qual é a real. Você precisa de uma checagem fora do texto.

> O estilo não diz o que é real. Cheque fora do texto.

Um modelo escreve prevendo qual texto vem a seguir. Ele escolhe um pedaço provável, depois outro.

1. Sua pergunta
2. Prever o próximo pedaço
3. Repetir
4. Resposta fluida

*Um pedaço provável por vez*

Nada nessa etapa o obriga a consultar o fato. Texto provável não é fato checado.

| Texto provável | Fato checado |
| --- | --- |
| Parece certo | Consultado |
| Vem de padrões | Tem fonte |

Pergunte o aniversário de uma pessoa pouco conhecida. Um chute às cegas ainda tem uma chance em trezentas e sessenta e cinco.

> **1 / 365**: chance de acertar um aniversário no chute ([fonte](https://openai.com/index/why-language-models-hallucinate/))

Dizer não sei dá zero, com certeza. Então, na precisão simples, o chute sempre parece mais esperto.

| Dizer não sei | Chutar uma data |
| --- | --- |
| Nota 0 garantida | 1 chance em 365 de pontuar |
| Honesto | Parece mais esperto |

{{still:1}}

## Parte 2: Pontuação premia o chute

*No vídeo: 1:16–2:26*

Esta é a ideia central de um artigo de dois mil e vinte e cinco, de Kalai e colegas.

> Nossos testes premiam o chute.

Os modelos alucinam porque o treino e a avaliação premiam o chute, em vez de admitir que não têm certeza.

1. O treino premia o chute
2. A avaliação premia o chute
3. Um hábito de chutar

*Admitir dúvida não pontua*

Pense numa prova de múltipla escolha sem penalidade. Em branco não pontua. Um chute qualquer pode pontuar.

| Deixar em branco | Chutar mesmo assim |
| --- | --- |
| Nota 0 garantida | Pode pontuar |
| Honesto | Nota média maior |

{{still:2}}

Por isso o aluno esperto responde tudo. Os modelos são avaliados do mesmo jeito, então aprendem o mesmo hábito.

> Errar não tem penalidade? Responda todas as perguntas.

Vamos fazer a conta. Suponha cem perguntas difíceis, e cada chute acerta vinte e cinco por cento das vezes.

> **100 × 25%**: suposto: 100 perguntas difíceis, 25% de chance por chute ([fonte](https://arxiv.org/html/2509.04664v1))

Chutar todas rende vinte e cinco pontos. Dizer não sei todas as vezes rende zero.

| Sempre chutar | Sempre não sei |
| --- | --- |
| 25 acertos | 0 acertos |
| 25 pontos | 0 pontos |

Agora mude uma regra: errar custa três pontos. Acertar ainda vale um. Não sei vale zero.

> Certo +1 · Errado −3 · Não sei 0

Chutar cem perguntas agora ganha vinte e cinco pontos e perde duzentos e vinte e cinco. O total dá menos duzentos.

> **25 − 225 = −200**: suposto: 25 certas, 75 erradas × 3 pontos ([fonte](https://arxiv.org/html/2509.04664v1))

De repente o silêncio vence. Mesmo modelo, mesmas perguntas, mas uma regra nova inverte a melhor estratégia.

> Mude a regra da nota, e o silêncio vence.

O artigo sugere informar a meta de confiança na própria pergunta, para o modelo conhecer a regra.

1. Informe a meta
2. O modelo sabe a regra
3. Abaixo da meta: abster-se

*A regra vai no prompt*

Por exemplo: responda só se tiver mais de setenta e cinco por cento de certeza, pois errar custa três pontos.

> **75% ↔ −3**: uma exigência de 75% de confiança equivale a 3 pontos de penalidade ([fonte](https://arxiv.org/html/2509.04664v1))

## Parte 3: Medições reais

*No vídeo: 2:26–3:42*

A OpenAI publicou uma comparação num conjunto de perguntas chamado SimpleQA. Ele mede três taxas de cada modelo.

- Abstenção: diz não sei
- Precisão: respostas certas
- Erro: respostas erradas

O modelo mais antigo, o4-mini, quase sempre respondia. Ele se absteve em apenas um por cento das vezes.

> **1%**: quase sempre respondeu ([fonte](https://openai.com/index/why-language-models-hallucinate/))

O preço de sempre responder: precisão de vinte e quatro por cento, e taxa de erro de setenta e cinco por cento.

> **75%**: certo 24% · errado 75% ([fonte](https://openai.com/index/why-language-models-hallucinate/))

O modelo gpt-5-thinking-mini se absteve em cinquenta e dois por cento das perguntas. Disse não sei bem mais vezes.

> Disse não sei em 52% das perguntas.

A precisão dele foi de vinte e dois por cento, quase igual. Mas a taxa de erro caiu para vinte e seis por cento.

> **26%**: certo 22% · errado 26% ([fonte](https://openai.com/index/why-language-models-hallucinate/))

Julgando só pela precisão, o antigo o4-mini vence, vinte e quatro por cento a vinte e dois. Uma vantagem pequena.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Precisão 24% | Precisão 22% |
| Vantagem pequena | Um pouco menor |

Julgando pelos erros, ele perde feio, setenta e cinco por cento contra vinte e seis. Uma única nota engana você.

| o4-mini | gpt-5-thinking-mini |
| --- | --- |
| Erros 75% | Erros 26% |
| Perde feio | Bem menos |

{{still:3}}

Um aviso honesto: são números da própria OpenAI, num único conjunto de perguntas. No seu trabalho pode ser diferente.

> Um fornecedor, um conjunto de perguntas. Meça o seu.

Então meça você mesmo. Escolha vinte perguntas cujas respostas você já sabe e pergunte cada uma à IA.

1. 20 perguntas conhecidas
2. Pergunte cada uma à IA
3. Classifique cada resposta

*As mesmas 20 perguntas para cada modelo*

Separe as respostas em três pilhas: certas, erradas e não sei. Depois compare dois modelos nas mesmas vinte.

- Certas
- Erradas
- Não sei

Não misture não sei com errado. Não sei manda você conferir. Um erro confiante acaba sendo acreditado.

| Errado confiante | Não sei |
| --- | --- |
| Você acredita | Você vai conferir |
| Ninguém confere | Risco menor |

## Parte 4: Aprofundando: fatos vistos uma vez

*No vídeo: 3:42–4:20*

Por que algumas perguntas são mais arriscadas? Alguns fatos seguem padrões, como a gramática. Outros não, como aniversários.

1. Com padrão: gramática
2. Arbitrário: aniversários
3. Só lembrar

*Fatos arbitrários não seguem padrão*

Nenhum raciocínio leva a um aniversário. Você só pode lembrá-lo, se o tiver visto.

> Um aniversário não se deduz. Só se lembra.

O artigo dá um exemplo: suponha que vinte por cento dos aniversários apareçam exatamente uma vez nos dados de treino.

> **20%**: exemplo do artigo: aniversários vistos exatamente uma vez ([fonte](https://arxiv.org/html/2509.04664v1))

Então espere que um modelo base alucine em pelo menos vinte por cento dessas perguntas de aniversário.

1. 20% vistos uma vez
2. Modelo base
3. Alucina em ao menos 20%

*Exemplo do artigo, sobre modelos base*

Já os fatos que aparecem sem parar, como o aniversário de Einstein, raramente estão errados.

| Raro | Comum |
| --- | --- |
| Pessoas pouco conhecidas | Aniversário de Einstein |
| Números de nicho | Muito repetido |
| Precisa checar | Raramente errado |

{{still:4}}

Então a regra prática é simples: quanto mais raro o fato, mais você mesmo deve checar.

> Quanto mais raro o fato, mais você checa.

## Parte 5: 4 formas de reduzir

*No vídeo: 4:20–5:24*

O guia da Anthropic lista formas de reduzir alucinações. Aqui estão quatro soluções que você pode usar hoje.

- Permitir não sei
- Citar primeiro
- Citar cada afirmação
- Usar só seus documentos

Solução um: deixe a IA dizer não sei. Acrescente uma linha ao prompt, mandando não chutar.

O guia da Anthropic diz que essa permissão pode reduzir drasticamente informações falsas. Custa uma frase.

> Permissão para dizer não sei: bem menos informação falsa.

Solução dois: em documentos longos, faça a IA extrair citações exatas primeiro e responder só com base nelas.

1. Documento longo
2. Citações exatas
3. Resposta com base nelas

*Depois responda só com elas*

Quando fazer isso? A Anthropic sugere para documentos acima de vinte mil tokens.

> **20.000 tokens**: limite sugerido para citar primeiro ([fonte](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Solução três: exija uma citação de apoio para cada afirmação. Se a afirmação não tem citação, ela é retirada.

- Toda afirmação precisa de citação
- Sem citação: retire a afirmação

Solução quatro: restrinja a IA aos documentos que você fornece, não ao conhecimento geral dela.

1. Seus documentos
2. Responde só com eles
3. Sem conhecimento geral

*Restrinja no que ela pode se basear*

Uma checagem extra: faça a mesma pergunta várias vezes. Três tentativas, três respostas diferentes? Provavelmente é chute.

> **3 TENTATIVAS · 3 RESPOSTAS**: se diferem = provável chute ([fonte](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Mas não confie demais. Uma resposta repetida ainda pode estar errada. Essas soluções reduzem erros, não eliminam.

| Mito | Fato |
| --- | --- |
| Um bom prompt acaba com isso | Só reduz |
| Mesma resposta é verdade | Cheque a fonte |

{{still:5}}

## Parte 6: A partir de agora, você flagra o chute

*No vídeo: 5:24–6:01*

No próximo episódio: MCP, um padrão para ferramentas de IA.

> A seguir: MCP, um padrão para ferramentas de IA

Resumindo: a IA prevê texto provável. A nota premia o chute. Fatos raros têm o maior risco.

1. Prevê texto provável
2. A nota premia o chute
3. Fatos raros = maior risco

*Fluente não significa verdadeiro*

{{still:6}}

Tente agora: deixe-a dizer não sei, exija citações, pergunte duas vezes e cheque você mesmo os fatos raros.

- Deixe-a dizer não sei
- Exija citações
- Pergunte duas vezes e compare
- Cheque você os fatos raros

Três chatbots soaram seguros e erraram todos porque chutar custa pouco. No próximo teste, peça: se não tiver certeza, diga não sei.

> A IA soa segura porque chutar custa pouco.

## Para ir mais fundo

### Os números do vídeo e suas fontes

| Número | O que significa | Fonte |
| --- | --- | --- |
| 1 / 365 | chance de acertar um aniversário no chute | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 100 × 25% | suposto: 100 perguntas difíceis, 25% de chance por chute | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 25 − 225 = −200 | suposto: 25 certas, 75 erradas × 3 pontos | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 75% ↔ −3 | uma exigência de 75% de confiança equivale a 3 pontos de penalidade | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 1% | quase sempre respondeu | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 75% | certo 24% · errado 75% | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 26% | certo 22% · errado 26% | [openai.com](https://openai.com/index/why-language-models-hallucinate/) |
| 20% | exemplo do artigo: aniversários vistos exatamente uma vez | [arxiv.org](https://arxiv.org/html/2509.04664v1) |
| 20.000 tokens | limite sugerido para citar primeiro | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |
| 3 TENTATIVAS · 3 RESPOSTAS | se diferem = provável chute | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |

### Como verificamos

Todos os links desta página foram verificados automaticamente em 2026-12-12: mantemos só links que respondem HTTP 200 em domínios oficiais (documentação, repositórios GitHub, artigos científicos). Números sem fonte verificável ficam fora da tabela. Este vídeo usa voz sintética gerada por IA e imagens criadas com código; os fatos foram conferidos nas fontes indicadas. Valores supostos são ilustrativos. Nenhum falante nativo revisou o texto.

## Pontos-chave

- Alucinação: afirmações plausíveis, mas falsas.
- Nossos testes premiam o chute.
- Disse não sei em 52% das perguntas.
- Fatos arbitrários não seguem padrão
- Uma linha extra no prompt
- A seguir: MCP, um padrão para ferramentas de IA

## Perguntas frequentes

### Qual a diferença entre Resposta verdadeira e Resposta inventada?

O perigo é o tom. Uma frase verdadeira e uma inventada parecem igualmente fluidas e específicas.

### Qual a diferença entre Texto provável e Fato checado?

Nada nessa etapa o obriga a consultar o fato. Texto provável não é fato checado.

### Qual a diferença entre Dizer não sei e Chutar uma data?

Dizer não sei dá zero, com certeza. Então, na precisão simples, o chute sempre parece mais esperto.

### Qual a diferença entre Deixar em branco e Chutar mesmo assim?

Pense numa prova de múltipla escolha sem penalidade. Em branco não pontua. Um chute qualquer pode pontuar.

### Qual a diferença entre Sempre chutar e Sempre não sei?

Chutar todas rende vinte e cinco pontos. Dizer não sei todas as vezes rende zero.
