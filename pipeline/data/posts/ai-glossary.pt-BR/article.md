---
id: video-ai-glossary
title: 12 palavras de IA, uma imagem para cada
description: 12 palavras de IA, uma imagem para cada. Resumo por capítulo, números com fonte e dicas para aplicar hoje.
date: 2026-12-21
order: 900
category: basics
flow: Texto que entra>O cérebro>O trabalho>Upgrades>Vá além
glance: Vídeo=5:58, 7 capítulos|Fontes=4 documentos primários|Verificado=2026-12-21
sources: Machine Learning Glossary / Google for Developers|https://developers.google.com/machine-learning/glossary;;Glossary - Claude Platform Docs|https://platform.claude.com/docs/en/about-claude/glossary;;LLMs: Fine-tuning, distillation, and prompt engineering / Machine Learning / Google for Developers|https://developers.google.com/machine-learning/crash-course/llm/tuning;;Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Iniciante
verified: 2026-12-21
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: 12-palavras-de-ia-uma-imagem-para-cada
status: draft_post
---

Doze palavras de IA que você ouve, mas sabe explicar seis? No fim, as doze, uma imagem cada.

Esta página acompanha o vídeo. Além do vídeo, você tem os tempos de cada capítulo, uma tabela com os números e suas fontes, uma seção mais técnica e perguntas frequentes.

{{video}}

Sem as palavras, menus e manchetes soam como barulho. Com elas, as promessas ficam verificáveis.

Cada definição vem de quatro fontes publicadas: dois glossários, do Google e da Anthropic, mais dois guias.

Aqui está o mapa em quatro grupos: o texto que entra, o cérebro, o trabalho e os upgrades.

Cada grupo tem três palavras, então quatro grupos somam doze. Uma imagem por palavra, começando agora.

## Parte 1: Texto que entra

*No vídeo: 0:31–1:33*

Palavra um: token. O glossário do Google chama de unidade atômica que um modelo de linguagem lê e prevê.

> A unidade atômica que o modelo lê.

A frase dogs like cats tem três tokens de palavra. E dogs sozinha pode se dividir em dog e s.

Cortando por caracteres, bike fish dá nove tokens, porque o espaço em branco conta como um.

> **9 TOKENS**: bike fish, cortado em caracteres ([fonte](https://developers.google.com/machine-learning/glossary))

Então há três jeitos de cortar texto: palavras, caracteres ou subpalavras. Mesmo texto, contagens diferentes.

- Palavras inteiras
- Caracteres soltos
- Subpalavras

Palavra dois: prompt. Qualquer texto que você escreve para um grande modelo de linguagem para orientar seu comportamento.

> Texto que orienta o modelo.

Quanto pode ser longo um prompt? Curto como uma frase, ou longo como um romance inteiro.

> **FRASE → ROMANCE**: o tamanho de um prompt ([fonte](https://developers.google.com/machine-learning/glossary))

O glossário cita quatro tipos: uma pergunta, uma instrução, um papel ou meia frase para completar.

- Pergunta: com que velocidade voa um pombo?
- Instrução: escreva um poema engraçado
- Papel: explique a um doutor em física
- Parcial: O primeiro-ministro mora em

Palavra três: janela de contexto. O número de tokens que um modelo processa em um prompt.

1. Prompt em tokens
2. Cabe na janela
3. O modelo pode usar

*Contada em tokens*

A Anthropic chama a janela de contexto de memória de trabalho do modelo. Quanto maior, mais texto cabe.

> A memória de trabalho do modelo.

Não confunda com dados de treinamento. A janela é lida agora; o corpus foi aprendido antes.

| Corpus de treinamento | Janela de contexto |
| --- | --- |
| Enorme pilha de texto | Memória de trabalho |
| Visto no treinamento | Lida agora mesmo |
| Algo diferente | Contada em tokens |

{{still:1}}

## Parte 2: O cérebro

*No vídeo: 1:33–2:37*

Palavra quatro: modelo. Para o Google, qualquer construção matemática que recebe uma entrada e devolve uma saída.

1. Entrada
2. Modelo
3. Saída

*Entra dado, sai resposta*

Em resumo, um modelo é parâmetros mais estrutura: as duas peças necessárias para fazer previsões.

- Parâmetros
- Estrutura
- Juntos: previsões

E é um objeto. O glossário diz que você pode salvá-lo, restaurá-lo ou copiá-lo.

> Salve. Restaure. Copie.

Palavra cinco: parâmetro. Os pesos e vieses que o modelo aprende no treinamento, sem digitar à mão.

- Pesos e vieses
- Aprendidos no treinamento
- Não digitados à mão

Quantos? O glossário só diz que um grande modelo de linguagem tem um número muito alto deles.

> **MUITO ALTO**: parâmetros de um LLM, segundo o glossário ([fonte](https://developers.google.com/machine-learning/glossary))

O exemplo minúsculo do glossário: a saída y é igual a um viés b, mais pesos vezes entradas.

Então b, w um e w dois são parâmetros, aprendidos uma vez. Os valores x são entradas, dadas a cada vez.

| Parâmetros | Entradas |
| --- | --- |
| b, w1, w2 | x1, x2 |
| Aprendidos no treinamento | Dadas a cada vez |

{{still:2}}

Palavra seis: treinamento. Ler um exemplo, ajustar os parâmetros um pouco, depois passar ao próximo.

1. Ler um exemplo
2. Ajustar parâmetros
3. Próximo exemplo

*Aos poucos, exemplo a exemplo*

Com que frequência? Cada exemplo pode ser usado de poucas vezes até bilhões de vezes.

> **BILHÕES**: vezes que um exemplo pode ser usado ([fonte](https://developers.google.com/machine-learning/glossary))

A Anthropic descreve o pré-treinamento: aprender com um grande corpus sem rótulos a prever a próxima palavra.

> Prever a próxima palavra.

## Parte 3: O trabalho

*No vídeo: 2:37–3:47*

Palavra sete: inferência. Usar um modelo treinado para gerar uma resposta ao seu prompt.

> Um modelo treinado, respondendo.

O treinamento constrói o modelo a partir de exemplos. A inferência põe o modelo pronto para trabalhar no seu prompt.

| Treinamento | Inferência |
| --- | --- |
| Lê muitos exemplos | Recebe seu prompt |
| Ajusta parâmetros | Usa o modelo treinado |
| Constrói o modelo | Gera uma resposta |

Inferência em três passos: seu prompt entra, o modelo treinado roda, uma resposta sai.

1. Seu prompt
2. Modelo treinado
3. Resposta

*O modelo trabalhando*

Palavra oito: alucinação. Saída que parece plausível, mas é factualmente errada.

> Parece certo. Está errado.

Exemplo do Google: um modelo afirmando que um presidente famoso morreu em mil oitocentos e sessenta e cinco. Confiante, e errado.

> **1865**: um ano de morte errado, exemplo do glossário ([fonte](https://developers.google.com/machine-learning/glossary))

O guia da Anthropic oferece três correções: permitir não sei, pedir citações diretas, validar fatos críticos.

- Permitir não sei
- Pedir citações diretas
- Validar fatos críticos

Mesmo assim, o guia diz que essas técnicas reduzem as alucinações, mas não as eliminam.

> **REDUZ ≠ ZERO**: alucinações diminuem, nunca somem ([fonte](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Palavra nove: embedding. Um conjunto de números que descreve uma entrada, uma lista por item.

> Uma lista de números por coisa.

O glossário imagina um conjunto para cada uma das setenta e três mil espécies de árvores, até o baobá.

> **73.000**: espécies de árvores, uma lista cada ([fonte](https://developers.google.com/machine-learning/glossary))

Coisas parecidas ganham números parecidos. Sequoia-vermelha e sequoia-gigante ficam perto; sequoia-vermelha e coqueiro, mais longe.

| Parecidas | Menos parecidas |
| --- | --- |
| Sequoia-vermelha | Sequoia-vermelha |
| Sequoia-gigante | Coqueiro |
| Números próximos | Números distantes |

{{still:3}}

Um detalhe: os números mudam a cada novo treinamento do modelo, então os conjuntos antigos e novos diferem.

1. Treinar
2. Embeddings
3. Retreinar: novos números

*Não é fixo para sempre*

## Parte 4: Upgrades

*No vídeo: 3:47–4:51*

Palavra dez: ajuste fino. Uma segunda passagem de treinamento, específica para uma tarefa, sobre um modelo pré-treinado.

1. Pré-treinamento
2. Ajuste fino
3. Uma tarefa específica

*Segunda passagem para um trabalho*

Primeira passagem: um vasto conjunto de dados geral. Segunda: centenas ou milhares de exemplos para um trabalho.

| Pré-treinamento | Ajuste fino |
| --- | --- |
| Vastos dados gerais | Centenas a milhares |
| Habilidades amplas | Uma tarefa |

{{still:4}}

O trabalho de exemplo do glossário é responder perguntas médicas. E o modelo ajustado mantém o tamanho original.

- Trabalho: perguntas médicas
- Exemplos focados
- Mesmo tamanho de modelo

Palavra onze: agente. Software que raciocina sobre seu pedido, depois planeja e age por você.

> Planeja. Faz. Por você.

Três movimentos: raciocinar, planejar os passos, executar ações. Um chatbot responde; um agente age.

1. Raciocinar
2. Planejar os passos
3. Agir por você

*Software agindo em seu nome*

Um prompt pede palavras. Um agente recebe um objetivo. Nossa dica: revise as ações dele de perto.

| Prompt | Agente |
| --- | --- |
| Pede palavras | Recebe um objetivo |
| Você age com elas | Executa os passos |

Palavra doze: RAG, geração aumentada por recuperação. Ancora as respostas em conhecimento recuperado depois do treinamento.

1. Fazer uma pergunta
2. Recuperar fontes confiáveis
3. Responder com elas

*Conhecimento após o treinamento*

Imagine: você pergunta, ele recupera documentos confiáveis, passa à janela de contexto e então responde.

O Google lista quatro motivos: respostas mais factuais, conhecimento novo, conhecimento alterável e fontes citadas.

- Respostas mais factuais
- Conhecimento que ele não treinou
- Conhecimento que você pode mudar
- Respostas que citam fontes

## Parte 5: Vá além

*No vídeo: 4:51–5:27*

Confusão um: um prompt não mexe nos parâmetros. O ajuste fino os muda, e o modelo mantém o tamanho.

| Use prompt | Ajuste fino |
| --- | --- |
| Exemplos ou instruções | Treina com dados da tarefa |
| Parâmetros intactos | Parâmetros refinados |

Confusão dois, a ordem: pré-treinar para prever palavras, ajustar para uma tarefa, depois inferência no seu prompt.

1. Pré-treinar
2. Ajuste fino
3. Inferência

*Aprende primeiro, responde depois*

Confusão três: o RAG acrescenta fatos na hora da resposta. O ajuste fino muda o próprio modelo.

| RAG | Ajuste fino |
| --- | --- |
| Busca documentos na execução | Treina com mais exemplos |
| Pode citar fontes | Refina os parâmetros |

{{still:5}}

As palavras também mudam entre áreas: inferência significa outra coisa em estatística; agente, em aprendizado por reforço.

- Inferência: também termo de estatística
- Agente: também termo de aprendizado por reforço

Um limite honesto: glossários dão definições curtas, e cada empresa as redige de um jeito. Confira as fontes quando importar.

> Definições curtas, não a história toda.

## Parte 6: Da próxima vez, você explica as doze

*No vídeo: 5:27–5:58*

Próximo episódio: janelas de contexto, de perto.

> A seguir: janelas de contexto

Resumo em quatro grupos: o texto que entra, o cérebro, o trabalho e os upgrades.

- Texto: token, prompt, janela
- Cérebro: modelo, parâmetro, treinamento
- Trabalho: inferência, alucinação, embedding
- Upgrades: ajuste fino, agente, RAG

Experimente hoje: escolha uma palavra, lembre da imagem dela e explique a um amigo em uma frase.

1. Escolha uma palavra
2. Lembre da imagem
3. Explique em 1 frase

*Ensine para dominar*

{{still:6}}

Seis palavras estavam confusas no início, e agora as doze têm uma imagem que você sabe explicar.

> 12 palavras, 12 imagens.

## Para ir mais fundo

### Os números do vídeo e suas fontes

| Número | O que significa | Fonte |
| --- | --- | --- |
| 9 TOKENS | bike fish, cortado em caracteres | [developers.google.com](https://developers.google.com/machine-learning/glossary) |
| 1865 | um ano de morte errado, exemplo do glossário | [developers.google.com](https://developers.google.com/machine-learning/glossary) |
| 73.000 | espécies de árvores, uma lista cada | [developers.google.com](https://developers.google.com/machine-learning/glossary) |

### Como verificamos

Todos os links desta página foram verificados automaticamente em 2026-12-21: mantemos só links que respondem HTTP 200 em domínios oficiais (documentação, repositórios GitHub, artigos científicos). Números sem fonte verificável ficam fora da tabela. Este vídeo usa voz sintética gerada por IA e imagens criadas com código; os fatos foram conferidos nas fontes indicadas. Exemplos marcados como inventados ou supostos são ilustrações. Nenhum falante nativo revisou o texto.

## Pontos-chave

- A unidade atômica que o modelo lê.
- Entra dado, sai resposta
- Um modelo treinado, respondendo.
- Segunda passagem para um trabalho
- Aprende primeiro, responde depois
- A seguir: janelas de contexto

## Perguntas frequentes

### Qual a diferença entre Sem as palavras e Com as palavras?

Sem as palavras, menus e manchetes soam como barulho. Com elas, as promessas ficam verificáveis.

### Qual a diferença entre Corpus de treinamento e Janela de contexto?

Não confunda com dados de treinamento. A janela é lida agora; o corpus foi aprendido antes.

### Qual a diferença entre Parâmetros e Entradas?

Então b, w um e w dois são parâmetros, aprendidos uma vez. Os valores x são entradas, dadas a cada vez.

### Qual a diferença entre Treinamento e Inferência?

O treinamento constrói o modelo a partir de exemplos. A inferência põe o modelo pronto para trabalhar no seu prompt.

### Qual a diferença entre Parecidas e Menos parecidas?

Coisas parecidas ganham números parecidos. Sequoia-vermelha e sequoia-gigante ficam perto; sequoia-vermelha e coqueiro, mais longe.
