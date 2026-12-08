---
id: context
title: Janela de contexto: por que a IA esquece o que você disse
description: Guia de problemas da janela de contexto: instruções esquecidas, respostas que pioram, erro de texto longo e fatos ignorados, com causas e correções.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Acrescenta uma fórmula de orçamento de contexto, um modelo de prompt para documentos longos, um autoteste de posição e uma lista de modos de falha, tudo ligado a fontes primárias.
verified: 2026-12-06
sources: Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic, Prompting best practices (long context)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: troubleshooting
opening: mistake
---

O erro mais comum em conversas longas com IA é culpar o modelo. “Ele esqueceu o que eu disse” soa como descuido, e a reação habitual é repetir a mesma coisa em voz mais alta. Na maioria dos casos o modelo não esqueceu nada: o texto nunca estava sobre a mesa dele, ou estava tão enterrado que quase não pesou. A mesa é a **janela de contexto**, a quantidade máxima de texto, medida em [tokens](@guide:tokens), que o modelo consegue considerar de uma vez. Ele não guarda lembrança de você entre um turno e outro. Cada resposta é escrita a partir do texto que chega de novo como entrada, e a janela é o limite de tamanho dessa entrada somada à resposta que está para ser escrita.

Esta página está organizada por sintoma. Ache o seu, leia as causas prováveis em ordem de probabilidade, faça a verificação rápida e aplique a correção.

## Índice de sintomas

| O que você vê | Causa mais provável | Onde ler |
| --- | --- | --- |
| Esqueceu minha primeira instrução | Mensagens antigas foram descartadas ou ficaram enterradas | Sintoma 1 |
| As respostas ficam vagas com o chat longo | Atenção diluída numa janela poluída | Sintoma 2 |
| Erro de “texto longo demais” ou 400 | Entrada mais resposta passam do limite | Sintoma 3 |
| Ignorou um dado que colei | O dado está no meio de uma entrada muito longa | Sintoma 4 |
| O chat está lento e caro | Tudo é reenviado a cada turno | Sintoma 5 |

## Sintoma 1: “Esqueceu o que eu falei no começo”

**Causas prováveis, em ordem**

1. O aplicativo descartou em silêncio as mensagens mais antigas quando a janela encheu. Os produtos lidam com janela cheia de três jeitos: recusam, apagam mensagens velhas ou resumem as partes antigas e guardam só o resumo.
2. A instrução continua lá, mas está soterrada por muitas mensagens posteriores.
3. Um recurso de “memória” inseriu outros textos que competem com ela. A memória guarda fatos selecionados e os reinsere em chats futuros, então ocupa a janela de novo a cada vez.

**Como confirmar:** Peça: “Cite palavra por palavra a minha primeira instrução.” Se ele não consegue, o texto sumiu (causa 1). Se cita mas não obedece, suspeite da causa 2.

**Correção:** Repita as regras principais numa mensagem recente, mantenha as regras curtas e, onde o produto permitir, coloque as regras permanentes num prompt do sistema. Em projetos longos, abra um chat novo com um resumo: “Resuma nossas decisões, dúvidas em aberto e restrições em menos de 200 palavras.” Isso é compressão manual de contexto e funciona em qualquer aplicativo.

## Sintoma 2: “As respostas pioram conforme o chat cresce”

**Causas prováveis, em ordem**

1. Poluição. Texto antigo e pouco relevante disputa atenção com a sua pergunta atual. A documentação da Anthropic chama isso de “context rot”: à medida que a quantidade de tokens cresce, a precisão e a capacidade de recuperar informação caem.
2. Contradição entre instruções do começo e do fim.
3. Saídas enormes de ferramentas ou de buscas coladas no chat e nunca removidas.

**Como confirmar:** Cole a sua última pergunta num chat novo, só com os fatos de que ela precisa. Se a resposta melhorar claramente, o problema era poluição.

**Correção:** Tarefa nova, chat novo, levando só um resumo curto. Não encha a janela só porque ela é grande: uma janela ampla permite incluir mais, mas pode deixar cada turno mais lento e mais caro.

## Sintoma 3: “Mensagem longa demais” ou erro 400 na API

**Causas prováveis, em ordem**

1. A entrada sozinha já passa do tamanho da janela.
2. A entrada cabe, mas entrada mais a resposta reservada não cabem.
3. Entrada escondida que você não contou: prompt do sistema, definições de ferramentas, documentos recuperados, imagens, tokens de raciocínio.

**Como confirmar:** Conte com a ferramenta do provedor em vez de chutar. Como referência, o [artigo de ajuda da OpenAI sobre tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) coloca 100 tokens em cerca de 75 palavras em inglês, de modo que 100.000 tokens ficam na casa das 75.000 palavras. Os tamanhos variam por modelo e plano: a [documentação de janelas de contexto da Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) fala em até 1 milhão de tokens em alguns modelos e 200.000 em outros. Confira o modelo exato que você usa.

**Correção:** Envie o trecho relevante, não o arquivo inteiro: cole o capítulo 3 se só o capítulo 3 importa, ou mostre uma função e suas dependências diretas em vez do repositório todo. Para coleções grandes de documentos, a [recuperação (RAG)](@guide:rag) encontra as passagens certas para você. Reduza o tamanho pedido para a resposta se ela for o que faz estourar.

## Sintoma 4: “Ignorou um dado que eu colei”

**Causas prováveis, em ordem**

1. Posição. O estudo de Liu et al., [“Lost in the Middle”](https://arxiv.org/abs/2307.03172), constatou que os modelos usam a informação com menos confiabilidade quando ela está no meio de uma entrada longa do que no início ou no fim.
2. A pergunta está longe do material a que se refere.
3. O dado era ambíguo ou estava redigido de forma diferente da pergunta.

**Como confirmar:** Rode o autoteste de posição na seção “Para se aprofundar”. Leva uns 10 minutos e dá evidência para o seu modelo.

**Correção:** Coloque o material longo primeiro e a pergunta por último, repita a pergunta no final e peça que o modelo cite o trecho em que se apoiou. Há um modelo de prompt mais abaixo.

## Sintoma 5: “O chat está lento e caro”

**Causas prováveis, em ordem**

1. A conversa inteira é reenviada a cada turno, então custo e atraso crescem com o tamanho do chat.
2. Saídas grandes de ferramentas são reenviadas em todo passo de um ciclo de [agente](@guide:agents).
3. Um prefixo longo e imutável está sendo recalculado toda vez.

**Como confirmar:** Olhe os números de uso devolvidos pela API ou exibidos no aplicativo. Se os tokens de entrada crescem a cada turno, é a causa 1.

**Correção:** Resuma o histórico, enxugue os resultados de ferramentas e reaproveite o texto estável com [prompt caching](@guide:caching) onde o provedor oferecer. O cache muda o que você paga, não se o texto conta para a janela.

## Para se aprofundar

**Fórmula do orçamento.** Entrada útil = janela − saída reservada − prompt do sistema − definições de ferramentas. Tudo o que vai na requisição conta, inclusive resultados de ferramentas, imagens e, em muitos modelos, tokens de raciocínio. Exemplo com números supostos: janela de 200.000, 8.000 reservados para a resposta, 2.000 de prompt do sistema e 3.000 de ferramentas deixam cerca de 187.000 para documentos e histórico.

**Comportamento no limite (API da Anthropic, segundo a documentação).** Se só a entrada já excede a janela, a API devolve erro 400. Em modelos mais novos, entrada mais saída máxima pode exceder a janela, e a geração para com um motivo de parada específico. Outros provedores se comportam de outro jeito, então teste.

**Modelo para documentos longos.** Material primeiro, pergunta por último:

```
<documents>
  <document><source>[nome do arquivo]</source><document_content>[texto]</document_content></document>
</documents>
<instructions>[regras, formato da saída, "cite o trecho em que você se baseou"]</instructions>
<question>[sua pergunta, repetida aqui no final]</question>
```

O [guia de prompts da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recomenda essa ordem para entradas de 20.000 tokens ou mais e relata que a pergunta no fim pode melhorar a qualidade nos testes dela. Encare isso como uma pista a verificar na sua tarefa. Para a estrutura geral do pedido, veja os [hábitos de prompt](@guide:prompts).

**Autoteste de posição (10 minutos).** Escolha um documento longo e um fato que você conhece. Faça a mesma pergunta com o fato perto do início, do meio e do fim. Rode cada caso três vezes e marque os acertos.

| Posição do fato | Rodada 1 | Rodada 2 | Rodada 3 |
| --- | --- | --- | --- |
| Início | | | |
| Meio | | | |
| Fim | | | |

É a sua evidência, para o seu modelo. Este artigo não publica benchmark.

**Falhas típicas:**

- Truncamento silencioso em aplicativos de chat, e as regras somem.
- Reenvio de saídas enormes de ferramentas a cada turno de um agente.
- Recursos de memória acrescentando texto escondido.

**Quando isto não se aplica:** Em chats curtos e arquivos pequenos, nada disso importa. E, se o provedor resume turnos antigos no servidor, entenda como isso funciona antes de montar o seu próprio mecanismo. Em sessões de programação, o uso da janela por arquivos de projeto e sessões é tema do [guia do Claude Code](@guide:claude-code).

Nossa [checklist gratuita da janela de contexto](@res:context) traz uma rotina curta para rodar antes de colar um documento grande ou de continuar um chat comprido.

## Principais pontos
- A janela de contexto é o máximo de tokens que o modelo trata de uma vez, entrada e saída somadas.
- Instruções, histórico, arquivos, resultados de ferramentas e a resposta dividem o mesmo espaço.
- Chats longos podem piorar antes de bater no limite, então mantenha-os focados.
- Resumos, chats novos, trechos escolhidos e cache são as correções principais.
- Os tamanhos de janela mudam com frequência: confira a documentação do modelo exato.

## Fontes

**Última conferência: 2026-12-06.**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Perguntas frequentes

### A janela de contexto é a mesma coisa que a memória do modelo?

Mais ou menos: é a memória de trabalho de curto prazo para a resposta em andamento, não um armazenamento de longo prazo. Os recursos de memória de alguns aplicativos são outra camada, que reinsere fatos salvos na janela.

### Uma janela maior sempre dá respostas melhores?

Não. Uma janela maior permite incluir mais material, mas entradas muito longas podem ser mais lentas, mais caras e, às vezes, menos confiáveis no uso de detalhes do meio. Em geral, contexto focado vence.

### Por que a IA esqueceu minha primeira instrução?

Ou a conversa passou da janela e as mensagens mais antigas foram descartadas, ou a instrução ficou enterrada entre muitas mensagens posteriores. Repita as regras principais e mantenha os chats curtos.

### Como saber quanto da janela eu já usei?

Alguns aplicativos e APIs exibem o uso. Se o seu não exibe, estime com a regra de cerca de quatro caracteres por token ou use o contador de tokens do provedor.

### Dá para aumentar a janela?

Não por conta própria: ela é uma propriedade do modelo e, às vezes, do seu plano. O que você pode fazer é usá-la com mais eficiência ou escolher um modelo com janela maior.
