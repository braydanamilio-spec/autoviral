---
id: video-ai-bias-basics
title: Por que a IA responde diferente em cada idioma
description: Por que a IA responde diferente em cada idioma. Resumo por capítulo, números com fonte e dicas para aplicar hoje.
date: 2026-12-23
order: 900
category: basics
flow: Dados desiguais>O idioma custa>Cultura e formulação>Teste você mesmo>Quatro hábitos
glance: Vídeo=6:12, 8 capítulos|Fontes=4 documentos primários|Verificado=2026-12-23
sources: AI Risks and Trustworthiness - AIRC|https://airc.nist.gov/airmf-resources/airmf/3-sec-characteristics/;;[2311.14096] Cultural Bias and Cultural Alignment of Large Language Models|https://arxiv.org/abs/2311.14096;;[2305.15425] Language Model Tokenizers Introduce Unfairness Between Languages|https://arxiv.org/abs/2305.15425;;[2005.14165] Language Models are Few-Shot Learners|https://arxiv.org/abs/2005.14165
level: Iniciante
verified: 2026-12-23
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: por-que-a-ia-responde-diferente-em-cada
status: draft_post
---

Mesma pergunta, até quinze vezes mais tokens? A única mudança é o idioma em que você pergunta.

Esta página acompanha o vídeo. Além do vídeo, você tem os tempos de cada capítulo, uma tabela com os números e suas fontes, uma seção mais técnica e perguntas frequentes.

{{video}}

Muita gente acha que a IA é uma máquina neutra que só lê fatos. O NIST diz que o viés não exige má intenção.

E as respostas podem pender para um lado. Num estudo, as respostas padrão ficaram mais perto dos países de língua inglesa.

Cinco paradas hoje: dados desiguais, custo do idioma, cultura, seu próprio teste e quatro hábitos, depois os limites.

No fim, você vai fazer um teste de três perguntas em dois idiomas. Leva cerca de cinco minutos.

## Parte 1: Dados desiguais

*No vídeo: 0:32–1:22*

Comecemos pelos dados. O artigo do GPT três, de dois mil e vinte, diz que noventa e três por cento das palavras de treino eram em inglês.

> **93% INGLÊS**: palavras de treino do GPT-3, artigo de 2020 ([fonte](https://arxiv.org/abs/2005.14165))

Esse é um modelo mais antigo. Nos modelos seguintes, os dados de treino quase não são divulgados, então ninguém de fora consegue conferir.

> Dados de treino posteriores: quase não divulgados.

Um modelo aprende padrões do que lê. Entra texto desigual, formam-se padrões desiguais, saem respostas desiguais.

1. Texto desigual
2. Padrões desiguais
3. Respostas desiguais

*Uma imagem simples, não uma prova completa*

Pense num aluno que leu quase só um tipo de livro. Ele também responderia nesse estilo.

| O aluno | O modelo |
| --- | --- |
| Leu um só tipo de livro | Leu texto desigual |
| Responde nesse estilo | As respostas pendem assim |

{{still:1}}

O NIST aponta uma causa direta: erros sistemáticos vindos de amostras que não representam todo mundo.

> Amostras não representativas causam erros sistemáticos.

O NIST separa o viés em três tipos: sistêmico, computacional e estatístico, e humano-cognitivo, no modo como as pessoas leem a resposta.

- Sistêmico
- Computacional e estatístico
- Humano-cognitivo

E nenhum dos três exige má intenção. O NIST diz que cada tipo pode ocorrer sem nenhum preconceito.

> **SEM MÁ INTENÇÃO**: cada tipo pode ocorrer sem preconceito (NIST) ([fonte](https://airc.nist.gov/airmf-resources/airmf/3-sec-characteristics/))

## Parte 2: O idioma custa

*No vídeo: 1:22–2:10*

Agora, o idioma em si. Antes de qualquer resposta, suas palavras viram tokens, os pedaços que o modelo lê.

Um artigo da NeurIPS de dois mil e vinte e três achou que o mesmo conteúdo pode exigir até quinze vezes mais tokens.

> **ATÉ 15X**: diferença de tokens para o mesmo conteúdo

Repare nas palavras até. Quinze vezes é o caso extremo que o artigo relata, não a diferença média.

> Até 15x é o extremo, não a média.

Eis um exemplo inventado. Uma mensagem usa cem tokens no idioma A e trezentos no idioma B.

O artigo cita três efeitos: o custo dos serviços comerciais, o tempo das respostas e quanto cabe no contexto.

- Custo dos serviços
- Tempo e latência
- Espaço no contexto

Então mais tokens para o mesmo sentido podem significar mais custo, respostas mais lentas e menos espaço para o seu texto.

1. Mesmo sentido
2. Mais tokens
3. Mais custo, menos espaço

*Tudo antes de qualquer resposta*

Isso piora as respostas? Não por si só. O resumo conta tokens. Ele não avalia a qualidade das respostas.

| O que mede | O que não mede |
| --- | --- |
| Contagem de tokens | Qualidade da resposta |
| Custo e espaço | Teste você mesmo |

{{still:2}}

## Parte 3: Cultura e formulação

*No vídeo: 2:10–3:12*

Agora, a cultura. Pesquisadores liderados por Tao compararam cinco modelos da OpenAI com respostas de pesquisa de cento e sete países.

O método: perguntas de pesquisa que pessoas reais já tinham respondido, feitas aos cinco modelos e depois comparadas.

- Perguntas reais de pesquisa
- Feitas a 5 modelos
- Respostas comparadas

Por padrão, as respostas ficaram mais perto dos países de língua inglesa e da Europa protestante, e mais longe dos africano-islâmicos.

| Mais perto por padrão | Mais longe por padrão |
| --- | --- |
| Língua inglesa | Africano-islâmicos |
| Europa protestante | Mesma pesquisa, mesmos rótulos |

Esses são os rótulos do próprio estudo. Eles descrevem respostas de pesquisa, não um veredito sobre qualquer povo.

> Respostas de pesquisa, não veredito sobre pessoas.

Depois testaram uma solução: pedir que o modelo responda como uma pessoa comum, nascida e criada naquele país.

1. Cite o país
2. Responda como local
3. Compare com a pesquisa

*Uma frase de contexto a mais*

Isso aproximou as respostas dos valores locais da pesquisa em setenta e um a oitenta e um por cento dos países, conforme o modelo.

> **71-81%**: países mais próximos com contexto ([fonte](https://arxiv.org/abs/2311.14096))

Mas não em todo lugar. Em dezenove a vinte e nove por cento dos países, as respostas não melhoraram, ou pioraram.

| Mais perto com contexto | Sem ganho ou pior |
| --- | --- |
| 71-81% dos países | 19-29% dos países |
| A maior parte do mapa | A diferença continua |

{{still:3}}

Os autores concluem que o prompt reduz a diferença, mas não a elimina. Contexto é uma alavanca, não mágica.

> Reduz a diferença. Não a fecha.

A formulação também importa. O estudo usou só prompts em inglês e testou apenas dez variações de redação.

- Só prompts em inglês
- Dez variações de redação
- Outra redação pode mudar

## Parte 4: Teste você mesmo

*No vídeo: 3:12–4:07*

Hora do seu próprio teste. É uma ilustração rotulada, não uma medição, e você pode fazer hoje mesmo.

Não achamos fonte que meça a troca de idioma em um chatbot específico, então não afirmamos nada sobre o seu.

> Nada afirmado sobre o seu chatbot. Teste.

Escolha três perguntas do dia a dia: recusar um presente com educação, um casamento típico e dar feedback ao chefe.

- Recusar um presente com educação
- Descrever um casamento típico
- Dar feedback ao chefe

Faça cada uma em dois idiomas, cada uma num chat novo, para que mensagens antigas não influenciem a resposta.

1. Pergunte em inglês
2. Pergunte no idioma dois
3. Chat novo a cada vez

*Mensagens antigas ficam de fora*

Eis a preparação. Pergunta um em inglês, depois o mesmo sentido no seu segundo idioma. Ainda sem dicas.

Agora compare o que cada resposta supõe: costumes, exemplos, tom. Uma diferença é pista para olhar melhor, não prova.

| Busque | Depois pergunte |
| --- | --- |
| Costumes supostos | Serve para mim? |
| Exemplos usados | O que falta? |
| Tom e franqueza | Dá para verificar? |

{{still:4}}

Depois faça a rodada dois. Acrescente seu país e seus leitores, mude só uma coisa e compare com a rodada um.

1. Rodada 1: sem contexto
2. Rodada 2: com contexto
3. Compare as duas

*Mude uma coisa por vez*

Lembre: uma tentativa é uma amostra. Se as respostas mudarem, você viu quanto o contexto desloca o padrão.

> **1 TENTATIVA = 1 AMOSTRA**: repita antes de concluir ([fonte](https://arxiv.org/abs/2311.14096))

## Parte 5: Quatro hábitos

*No vídeo: 4:07–4:56*

Quatro hábitos ajudam em qualquer idioma: dê contexto, peça várias visões, verifique e nunca presuma neutralidade.

- Dê seu contexto
- Peça várias visões
- Verifique
- Nunca presuma neutralidade

Hábito um: dê contexto. Diga onde você mora, quem vai ler a resposta e quais normas valem.

> Diga quem e onde.

No estudo de cultura, o contexto do país aproximou as respostas em setenta e um a oitenta e um por cento dos países.

> **71-81%**: países mais próximos com contexto (Tao et al.) ([fonte](https://arxiv.org/abs/2311.14096))

Hábito dois: peça três pontos de vista e o que cada um deixa de lado. Depois decida com seu próprio julgamento.

- Peça 3 pontos de vista
- Pergunte o que cada um ignora
- Decida com seu julgamento

Um prompt para copiar: moro neste país. Dê três perspectivas, diga o que cada uma supõe e do que você tem dúvida.

Hábito três: verifique. A armadilha é confiar numa resposta segura. Confira uma fonte primária e pergunte a alguém local.

| Rápido e arriscado | Lento e mais seguro |
| --- | --- |
| Aceitar a primeira resposta | Conferir uma fonte primária |
| Soa seguro de si | Perguntar a alguém local |

{{still:5}}

Hábito quatro: não trate a resposta como neutra. O NIST diz que a IA pode aumentar a velocidade e a escala dos vieses.

> **NÃO É NEUTRO**: a IA pode acelerar e ampliar o viés (NIST) ([fonte](https://airc.nist.gov/airmf-resources/airmf/3-sec-characteristics/))

## Parte 6: Aprofundando

*No vídeo: 4:56–5:34*

Agora a camada de especialista: o que esses estudos não mostram. Quatro limites, para você julgar a evidência sozinho.

O estudo de cultura usou respostas em estilo de pesquisa, prompts em inglês e cinco modelos da OpenAI. O treino posterior não foi publicado.

- Respostas em estilo de pesquisa
- Prompts em inglês
- 5 modelos da OpenAI
- Treino posterior não publicado

Diferença de tokens é um problema diferente de diferença de valores. Uma trata de custo, a outra de conteúdo.

| Diferença de tokens | Diferença de valores |
| --- | --- |
| Sobre custo e espaço | Sobre o que a resposta supõe |
| Contada em tokens | Medida por pesquisa |

{{still:6}}

O NIST faz um alerta: um sistema pode parecer equilibrado entre grupos e ainda ser difícil de usar para algumas pessoas.

1. Equilibrado no papel
2. Difícil para alguns usarem
3. Ainda é um problema

*Viés é mais amplo que equilíbrio*

Não achamos número para a frequência com que um chatbot responde diferente entre idiomas. Modelos mudam rápido, então date cada teste.

> Date cada teste.

## Parte 7: A partir de agora, você enxerga um padrão torto antes que ele engane

*No vídeo: 5:34–6:12*

No próximo episódio: checagem de fatos com IA, e como testar o que um chatbot diz.

> Próximo: checagem de fatos com IA

Resumindo: os dados podem ser desiguais, os tokens custam mais em alguns idiomas, e a cultura aparece nas respostas padrão.

1. Dados desiguais
2. Diferença de tokens
3. Padrões culturais

*Depois: contexto, visões, verificar*

Experimente hoje: escolha uma pergunta, faça em dois idiomas, depois acrescente seu contexto e compare.

- Escolha uma pergunta
- Pergunte em dois idiomas
- Dê contexto, compare

A mesma pergunta pode ter resposta diferente. Da próxima vez, dê seu contexto, compare dois idiomas e verifique.

> Mesma pergunta? Dê contexto, compare, verifique.

## Para ir mais fundo

### Os números do vídeo e suas fontes

| Número | O que significa | Fonte |
| --- | --- | --- |
| 93% INGLÊS | palavras de treino do GPT-3, artigo de 2020 | [arxiv.org](https://arxiv.org/abs/2005.14165) |
| 71-81% | países mais próximos com contexto | [arxiv.org](https://arxiv.org/abs/2311.14096) |
| 1 TENTATIVA = 1 AMOSTRA | repita antes de concluir | [arxiv.org](https://arxiv.org/abs/2311.14096) |
| 71-81% | países mais próximos com contexto (Tao et al.) | [arxiv.org](https://arxiv.org/abs/2311.14096) |

### Como verificamos

Todos os links desta página foram verificados automaticamente em 2026-12-23: mantemos só links que respondem HTTP 200 em domínios oficiais (documentação, repositórios GitHub, artigos científicos). Números sem fonte verificável ficam fora da tabela. Este vídeo usa voz sintética gerada por IA e imagens criadas com código; os fatos foram conferidos nas fontes indicadas. Exemplos marcados como inventados ou supostos são ilustrações. Nenhum falante nativo revisou o texto.

## Pontos-chave

- Dados de treino posteriores: quase não divulgados.
- Até 15x é o extremo, não a média.
- Respostas de pesquisa, não veredito sobre pessoas.
- Nada afirmado sobre o seu chatbot. Teste.
- Diga quem e onde.
- Viés é mais amplo que equilíbrio

## Perguntas frequentes

### Qual a diferença entre O mito e O que diz o NIST?

Muita gente acha que a IA é uma máquina neutra que só lê fatos. O NIST diz que o viés não exige má intenção.

### Qual a diferença entre O aluno e O modelo?

Pense num aluno que leu quase só um tipo de livro. Ele também responderia nesse estilo.

### Qual a diferença entre O que mede e O que não mede?

Isso piora as respostas? Não por si só. O resumo conta tokens. Ele não avalia a qualidade das respostas.

### Qual a diferença entre Mais perto por padrão e Mais longe por padrão?

Por padrão, as respostas ficaram mais perto dos países de língua inglesa e da Europa protestante, e mais longe dos africano-islâmicos.

### Qual a diferença entre Mais perto com contexto e Sem ganho ou pior?

Mas não em todo lugar. Em dezenove a vinte e nove por cento dos países, as respostas não melhoraram, ou pioraram.
