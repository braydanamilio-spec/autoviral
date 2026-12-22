---
id: video-local-llm-intro
title: Rodando um modelo de IA no seu próprio computador
description: Rodando um modelo de IA no seu próprio computador. Resumo por capítulo, números com fonte e dicas para aplicar hoje.
date: 2026-12-22
order: 900
category: basics
flow: O que é local>O que a privacidade cobre>As trocas>Um caminho para iniciantes>Aprofundando
glance: Vídeo=5:56, 7 capítulos|Fontes=4 documentos primários|Verificado=2026-12-22
sources: Quickstart - Ollama|https://docs.ollama.com/quickstart;;Ollama documentation - Ollama|https://docs.ollama.com/;;ollama/LICENSE at main · ollama/ollama · GitHub|https://github.com/ollama/ollama/blob/main/LICENSE;;GitHub - ollama/ollama: Get up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other mo|https://github.com/ollama/ollama
level: Iniciante
verified: 2026-12-22
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: rodando-um-modelo-de-ia-no-seu-proprio
status: draft_post
---

Uma IA consegue conversar sem internet nenhuma? Consegue, mas só três tarefas exigem rede, e conversar não é uma delas.

Esta página acompanha o vídeo. Além do vídeo, você tem os tempos de cada capítulo, uma tabela com os números e suas fontes, uma seção mais técnica e perguntas frequentes.

{{video}}

Normalmente o modelo roda nas máquinas do provedor. No modo local, o arquivo fica no seu disco e o seu computador faz o trabalho.

A página offline do LM Studio cita três tarefas que precisam de rede: buscar, baixar e verificar atualizações.

Eis o plano em cinco paradas: o que é local, privacidade, as trocas, um caminho para iniciantes e licença e limites.

Uma ideia sustenta este vídeo inteiro. O modelo é um arquivo, e o seu próprio computador o executa.

## Parte 1: O que é local

*No vídeo: 0:36–1:24*

Passo um. A documentação do LM Studio diz que rodar localmente exige os pesos, em geral um ou mais arquivos.

> Você precisa dos pesos.

Depois o arquivo precisa ser carregado. Carregar reserva memória na sua RAM para os pesos e outros parâmetros.

1. Baixe o arquivo
2. Carregue na RAM
3. Converse

*Carregar usa sua memória*

Sem memória, sem modelo. Por isso um notebook pequeno e um desktop potente se comportam de forma tão diferente.

> **RAM**: onde vive um modelo carregado

Aqui vai uma ilustração inofensiva, com um nome de modelo inventado. Nada é saída real, e nada é baixado.

O comando run faz três coisas: nomeia um modelo, baixa uma vez e abre um chat no seu computador.

- Nomeia um modelo
- Baixa uma vez
- Abre um chat

O início rápido do Ollama traz um detalhe: para modelos locais, não é preciso nenhuma chave de API.

> **SEM CHAVE**: para modelos locais, segundo a doc ([fonte](https://docs.ollama.com/quickstart))

A chave pertence ao caminho da nuvem. Separe os dois: nuvem exige login e chave, local não exige chave.

| Modelos na nuvem | Modelos locais |
| --- | --- |
| Exige login | Sem chave de API |
| Exige chave de API | Roda no seu computador |

{{still:1}}

## Parte 2: O que a privacidade cobre

*No vídeo: 1:24–2:11*

Passo dois, a promessa de privacidade. O LM Studio diz que nada que você digita sai do seu dispositivo.

> Fica no seu dispositivo.

Essa é a declaração do fabricante. Nós a citamos, não a provamos e não testamos o tráfego de rede.

- Citamos o fabricante
- Não provamos
- Não testamos o tráfego

Offline, dá para conversar, usar seus documentos e rodar um servidor local. Buscar, baixar e atualizar exigem internet.

| Funciona offline | Exige internet |
| --- | --- |
| Conversar com modelo baixado | Buscar modelos |
| Conversar com seus documentos | Baixar modelos e runtimes |
| Rodar um servidor local | Verificar atualizações |

{{still:2}}

Então a ordem importa: baixe com internet, depois desligue o Wi-Fi e só então converse offline.

1. Baixar online
2. Desligar o Wi-Fi
3. Conversar offline

*Rede só para os downloads*

Cuidado com uma armadilha. O Ollama também oferece modelos na nuvem, sem GPU local. Isso não é o seu computador.

- Nuvem: sem GPU local
- Local: seu computador
- Escolha local de propósito

Não achamos nenhuma declaração de privacidade nas páginas do Ollama, então não afirmamos nada sobre isso.

> **SEM PROMESSA**: onde a doc é silenciosa ([fonte](https://docs.ollama.com/))

Confira os documentos de cada ferramenta. A promessa de uma nunca vale para outra.

> Cada uma, sua doc.

## Parte 3: As trocas

*No vídeo: 2:11–3:22*

Há cinco trocas a pesar: tamanho, memória, qualidade, disco e tempo, e por fim a manutenção.

- Tamanho
- Memória
- Qualidade
- Disco e tempo
- Manutenção

Troca um, tamanho. Numa máquina com pouca memória, use modelos menores e contextos modestos, diz o LM Studio.

> Modelos e contextos menores.

Tamanho de contexto é quanto texto o modelo guarda de uma vez. Um contexto maior exige mais memória.

> **CONTEXTO**: texto que o modelo guarda de uma vez ([fonte](https://docs.ollama.com/quickstart))

Troca dois, memória. Pesos e contexto a usam. Com menos memória de vídeo, a RAM ajuda, porém mais lenta.

1. Os pesos do modelo
2. A janela de contexto
3. Sua RAM e VRAM

*Menos memória, respostas lentas*

Troca três, qualidade. As opções de download são o mesmo modelo em níveis diferentes de quantização.

> Mesmo modelo, outra compressão.

A quantização comprime o arquivo do modelo. Ele fica menor, mas a qualidade cai em algum grau.

1. Modelo completo
2. Comprimir
3. Menor, mais fraco

*Quantização troca qualidade por tamanho*

Troca quatro, disco e tempo. O Ollama mostra o tamanho do download bem ao lado do comando run.

> **TAMANHO**: ao lado do comando run ([fonte](https://docs.ollama.com/quickstart))

Antes de começar, confira quatro coisas: o tamanho do arquivo, o disco livre, a memória e a licença.

- Tamanho do arquivo
- Seu disco livre
- Sua memória
- A licença

Troca cinco, manutenção. Runtimes são downloads separados, o app verifica atualizações e você o mantém funcionando.

> Você o mantém funcionando.

Lado a lado: hospedado é fácil e sempre online. Local dá controle e uso offline, em troca de manutenção.

| Hospedado vence em | Local vence em |
| --- | --- |
| Sem hardware | Uso offline |
| Nada a manter | Arquivos no seu disco |
| Funciona em qualquer lugar | Você controla |

{{still:3}}

Nossa opinião, não regra da doc: local vale se o offline importa, se os arquivos ficam em casa ou se você curte mexer.

- Offline importa
- Arquivos ficam em casa
- Você gosta de mexer

## Parte 4: Um caminho para iniciantes

*No vídeo: 3:22–4:29*

O caminho do iniciante tem quatro passos antes de instalar: ler a doc, checar requisitos e as duas licenças.

1. Ler a doc
2. Ver requisitos
3. Licença do software
4. Licença do modelo

*Leia primeiro, instale depois*

Licenças são duas coisas separadas. O código do Ollama no GitHub tem a licença MIT. Isso cobre só o executor.

> **MIT**: licença do software do Ollama ([fonte](https://github.com/ollama/ollama/blob/main/LICENSE))

O modelo tem a sua própria licença. O LM Studio nota que modelos vêm com licenças diferentes e graus variados de abertura.

| O executor | O modelo |
| --- | --- |
| Software, licença própria | Pesos, outra licença |
| Ollama: MIT | Varia por modelo |

{{still:4}}

Então leia as duas licenças, sempre, antes de baixar qualquer coisa.

> Duas licenças, sempre.

Com o Ollama, baixe o app para macOS, Windows ou Linux, rode um modelo e digite barra bye para sair.

1. Baixar o app
2. Rodar um modelo
3. Digitar /bye para sair

*Do início rápido oficial*

Dentro do chat, você digita uma pergunta, lê a resposta e sai com barra bye. De novo, só exemplo.

Com o LM Studio são três passos: a aba Discover baixa, a aba Chat carrega e então você conversa.

- Aba Discover: baixar
- Aba Chat: carregar
- Depois, conversar

Veja primeiro a página de requisitos de sistema do LM Studio, pois ela lista o que cada sistema operacional exige.

> **POR SO**: requisitos para ver primeiro

Seu primeiro teste: com o modelo baixado, desligue o Wi-Fi e faça uma pergunta cuja resposta você já sabe.

> Teste com o Wi-Fi desligado.

Se ele responder, o modelo roda mesmo na sua máquina. Se não, confira de novo qual modelo você escolheu.

1. Wi-Fi desligado
2. Ele responde
3. Roda na sua máquina

*Nossa própria checagem*

## Parte 5: Aprofundando

*No vídeo: 4:29–5:15*

Agora a camada avançada: o que podemos afirmar, o que não podemos e quais erros pegam iniciantes.

Documentado: conversas ficam no dispositivo, modelos baixados rodam offline e modelos locais do Ollama não pedem chave.

| Documentado | Não documentado aqui |
| --- | --- |
| LM Studio: chats no aparelho | Velocidade no seu PC |
| Modelos baixados rodam offline | Qualidade vs. hospedado |
| Ollama local: sem chave | Privacidade do Ollama |

{{still:5}}

Não documentado aqui: velocidade, qualidade frente ao hospedado ou privacidade do Ollama. Por isso não damos nenhuma.

> **NENHUM**: dado de velocidade ou qualidade

Quatro erros comuns: nuvem escolhida sem querer, modelo grande demais, licença não lida, respostas nunca checadas.

- Nuvem escolhida sem querer
- Modelo grande para a memória
- Licença não lida
- Respostas não checadas

O último é opinião nossa: um modelo local ainda pode errar, então confira as respostas dele.

> Local também erra.

Nossa prática: conheça seus limites, teste um modelo pequeno na sua tarefa real e só então suba de tamanho.

1. Conheça seus limites
2. Teste um modelo pequeno
3. Suba se precisar

*Opinião nossa, não regra da doc*

Nomes de modelos mudam rápido, então não citamos nenhum. Seu hardware decide, e o seu teste é o número.

> Seu teste é o número.

## Parte 6: A partir de hoje, converse sem internet

*No vídeo: 5:15–5:56*

Próximo episódio: como escolher um modelo para o seu computador.

> Próximo: escolher um modelo

Resumindo: um modelo é um arquivo, ele carrega na memória, confira as duas licenças e espere manutenção.

- Modelo é um arquivo
- Carrega na memória
- Confira as duas licenças
- Espere manutenção

A troca: você ganha controle e chat offline, paga em memória e manutenção, então escolha local de propósito.

1. Ganhar controle
2. Pagar em memória
3. Escolher de propósito

*Ganha controle, paga em manutenção*

{{still:6}}

Tente hoje: leia a doc e a licença de um executor, baixe um modelo pequeno e teste com o Wi-Fi desligado.

- Leia doc e licença
- Baixe um modelo pequeno
- Teste sem Wi-Fi

Só três tarefas usam internet; com o arquivo do modelo no seu disco, seu próximo chat precisa de zero.

> 3 online, 0 para o chat.

## Para ir mais fundo

### Como verificamos

Todos os links desta página foram verificados automaticamente em 2026-12-22: mantemos só links que respondem HTTP 200 em domínios oficiais (documentação, repositórios GitHub, artigos científicos). Números sem fonte verificável ficam fora da tabela. Este vídeo usa voz sintética gerada por IA e imagens criadas com código; os fatos foram conferidos nas fontes indicadas. Exemplos marcados como inventados ou supostos são ilustrações. Nenhum falante nativo revisou o texto.

## Pontos-chave

- Você precisa dos pesos.
- Fica no seu dispositivo.
- Modelos e contextos menores.
- Leia primeiro, instale depois
- Local também erra.
- Próximo: escolher um modelo

## Perguntas frequentes

### Qual a diferença entre Hospedado e Local?

Normalmente o modelo roda nas máquinas do provedor. No modo local, o arquivo fica no seu disco e o seu computador faz o trabalho.

### Qual a diferença entre Modelos na nuvem e Modelos locais?

A chave pertence ao caminho da nuvem. Separe os dois: nuvem exige login e chave, local não exige chave.

### Qual a diferença entre Funciona offline e Exige internet?

Offline, dá para conversar, usar seus documentos e rodar um servidor local. Buscar, baixar e atualizar exigem internet.

### Qual a diferença entre Hospedado vence em e Local vence em?

Lado a lado: hospedado é fácil e sempre online. Local dá controle e uso offline, em troca de manutenção.

### Qual a diferença entre O executor e O modelo?

O modelo tem a sua própria licença. O LM Studio nota que modelos vêm com licenças diferentes e graus variados de abertura.
