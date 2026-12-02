---
id: context
title: Janela de contexto em IA: a memória de trabalho
description: Entenda a janela de contexto de IA: o que a preenche, por que chats longos pioram e como gerenciá-la no ChatGPT, no Claude ou no Gemini.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
---

Você cola um documento longo em um assistente de IA, faz cinco perguntas e, lá pela sexta, as respostas começam a se desencontrar. Ou o aplicativo avisa que a conversa ficou longa demais. A causa quase sempre é a mesma: a **janela de contexto**. Entender como a janela de contexto de IA funciona transforma uma limitação confusa em algo que você consegue administrar de propósito.

## O que é a janela de contexto?

A janela de contexto é a quantidade máxima de texto, medida em [tokens](/pt/guides/o-que-sao-tokens-em-ia/), que um modelo consegue considerar de uma só vez. Pense nela como a **memória de trabalho** do modelo, ou como uma mesa de tamanho fixo. Tudo de que o modelo precisa para a resposta atual tem de caber na mesa. O que não cabe simplesmente fica invisível para ele.

Um modelo de linguagem não se lembra de você entre conversas do jeito que uma pessoa se lembra. A cada resposta, ele recebe novamente o texto relevante como entrada, e a janela de contexto é o limite de tamanho para essa entrada somada à resposta que ele está prestes a escrever.

## O que entra na conta da janela?

Muita gente acha que só a última mensagem conta. Na verdade, a janela costuma reunir tudo isto:

- **Instruções de sistema**, definidas pelo aplicativo ou por você, como "Você é um tutor atencioso".
- **A conversa inteira até agora**, com as suas mensagens e as respostas anteriores do modelo.
- **Material anexado ou colado**: documentos, código, planilhas, páginas da web, imagens.
- **Resultados de ferramentas e de buscas** que o aplicativo trouxe por você.
- **A resposta que está sendo escrita**, que também precisa de espaço.

Por isso um chat pode funcionar bem por dez turnos e, de repente, bater no limite. Cada turno acrescenta mais à pilha.

## Qual é o tamanho das janelas de contexto?

Os tamanhos cresceram muito ao longo dos anos: de alguns milhares de tokens para centenas de milhares e, em alguns modelos e planos, cerca de um milhão ou mais. Os valores variam conforme o modelo e o plano do produto, e mudam com frequência. Por isso, consulte a documentação do modelo exato que você usa em vez de confiar em um número visto em algum artigo. Como referência aproximada, 100.000 tokens equivalem a algo em torno de 75.000 palavras em inglês, ou seja, um capítulo longo de livro ou vários relatórios extensos.

Uma janela maior ajuda, mas não é mágica.

## O que acontece quando você chega ao limite?

Os produtos lidam de formas diferentes com a janela cheia. Um deles pode:

1. **Recusar a mensagem** e pedem que você encurte a entrada ou abra um chat novo.
2. **Descartar as mensagens mais antigas** sem avisar, e o modelo esquece o começo.
3. **Resumir** as partes mais antigas da conversa e manter só o resumo.

A opção 2 explica uma reclamação comum: "Ele esqueceu o que eu disse no início." Provavelmente a instrução foi empurrada para fora da janela.

## Por que conversas longas pioram mesmo antes do limite

Pesquisadores observaram que os modelos podem usar a informação de forma menos confiável quando ela fica enterrada no meio de entradas muito longas, um padrão muitas vezes chamado de "lost in the middle" ("perdido no meio"). Mesmo sem esse efeito, um chat longo está cheio de texto antigo e pouco relevante que disputa atenção com a sua pergunta atual. Um contexto gigante também pode ser mais lento e mais caro, porque mais tokens precisam ser processados a cada turno.

Ou seja, uma janela grande não significa que você deva enchê-la. Trate-a como um orçamento.

## Como gerenciar a janela na prática

### Coloque as instruções mais importantes onde elas serão vistas

Diga com clareza o seu objetivo, as restrições e o formato da resposta, e repita as regras essenciais em uma mensagem posterior se o chat for longo. Em tarefas com documentos extensos, coloque a pergunta perto do material a que ela se refere ou repita-a no final.

### Recomece quando o assunto mudar

Tarefa nova, chat novo. Você não perde nada de importante, e o modelo começa com a mesa limpa. Se precisar de continuidade, escreva um resumo curto das decisões tomadas e cole no chat novo.

### Resuma em vez de arrastar tudo junto

Peça ao modelo: "Resuma nossas decisões, dúvidas em aberto e restrições em menos de 200 palavras." Depois, comece um chat novo com esse resumo. É uma compressão manual de contexto, e funciona em qualquer aplicativo.

### Envie o trecho relevante, não o arquivo inteiro

Se só o capítulo 3 importa, cole o capítulo 3. No caso de código, compartilhe a função e as dependências diretas dela, em vez do repositório inteiro. Para coleções muito grandes de documentos, considere a [recuperação (RAG)](/pt/guides/rag-para-iniciantes/), que encontra os trechos relevantes automaticamente.

### Reaproveite contexto repetido com baixo custo

Se você envia as mesmas instruções longas ou o mesmo material de referência em toda requisição, o [prompt caching](/pt/guides/prompt-caching-explicado/) pode reduzir o custo e a latência da parte repetida nos provedores que o oferecem.

### Lembre-se do orçamento de saída

A resposta também precisa de espaço. Se você cola uma entrada enorme e pede uma saída enorme, o total pode estourar o limite, mesmo que a entrada sozinha caiba.

## Janela de contexto versus recursos de memória

Muitos assistentes hoje oferecem um recurso de "memória" que guarda fatos sobre você entre os chats. Isso é diferente da janela de contexto. Os recursos de memória salvam informações selecionadas e as inserem em conversas futuras, o que significa que ocupam parte da janela de novo a cada vez. Eles não dão ao modelo uma lembrança ilimitada. A janela continua sendo o limite rígido de qualquer resposta individual.

## Um modelo mental simples

Imagine uma lousa de tamanho fixo. A cada turno, você e o aplicativo escrevem nela. Quando enche, alguém precisa apagar algo ou trocar de lousa. O modelo só consegue raciocinar sobre o que está na lousa agora. O seu papel é manter a lousa organizada: escrever o que importa, apagar o que não importa e deixar os fatos principais em um lugar fácil de achar.

## Pontos-chave

- A janela de contexto é o máximo de tokens que um modelo trata de uma vez, somando entrada e saída.
- Instruções, histórico, arquivos, resultados de ferramentas e a resposta dividem o mesmo espaço.
- Chats longos podem piorar antes de chegar ao limite, então mantenha-os focados.
- Resumos, chats novos, trechos selecionados e cache são as principais ferramentas.
- Os tamanhos de janela mudam com frequência. Confira a documentação do seu modelo exato.

O checklist gratuito logo abaixo traz uma rotina curta para rodar antes de colar um documento grande ou de continuar um chat longo.

## Perguntas frequentes

### A janela de contexto é a mesma coisa que a memória do modelo?

Em linhas gerais, é a memória de trabalho de curto prazo do modelo para a resposta atual. Não é um armazenamento de longo prazo. Os recursos de memória de alguns aplicativos são uma camada separada, que reinsere na janela fatos salvos.

### Uma janela de contexto maior sempre dá respostas melhores?

Não. Uma janela maior permite incluir mais material, mas entradas muito longas podem ser mais lentas, mais caras e, às vezes, menos confiáveis no uso de detalhes que estão no meio. Em geral, um contexto focado vence.

### Por que a IA esqueceu minha primeira instrução?

Ou a conversa ultrapassou a janela e as mensagens mais antigas foram descartadas, ou a instrução ficou soterrada entre muitas mensagens posteriores. Repita as regras essenciais e mantenha os chats curtos.

### Como saber quanto da janela eu já usei?

Alguns aplicativos e APIs mostram o consumo. Caso contrário, estime com a regra de cerca de quatro caracteres por token ou use o contador de tokens do seu provedor.

### Posso aumentar a janela?

Não por conta própria. Ela é uma propriedade do modelo e, às vezes, do seu plano. O que você pode fazer é usá-la com mais eficiência ou escolher um modelo com janela maior.
