---
id: ai-glossary
title: Glossário de IA: termos comuns explicados
description: Um glossário de IA com os termos do dia a dia explicados em linguagem simples, conforme o que você faz, para o jargão deixar de ser barreira.
date: 2027-01-12
publish_at: 2027-01-12T12:00
order: 123
category: basics
tags: glossário|jargão|Iniciantes
tagkeys: glossary|jargon|beginners
flow: Ouça um termo>Ache o grupo>Leia o significado simples>Experimente uma vez>Reutilize
glance: Termos cobertos=Cerca de 30 palavras essenciais|Agrupados por=O que você está fazendo|Ideal para=Iniciantes e quem vai a reuniões
anchors: glossário de IA|termos de IA explicados|jargão de IA|termos de IA para iniciantes
sources: Glossário de aprendizado de máquina do Google|https://developers.google.com/machine-learning/glossary;;Documentação da Anthropic: glossário|https://platform.claude.com/docs/en/about-claude/glossary;;Documentação da OpenAI: engenharia de prompts|https://developers.openai.com/api/docs/guides/prompt-engineering;;Estrutura de gestão de riscos de IA do NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Iniciante
verified: 2026-12-02
value: Um glossário de IA em linguagem simples agrupado por tarefa, com uma tabela para decidir entre RAG, fine-tuning ou prompts e uma lista de armadilhas do jargão que custam dinheiro de verdade.
format: glossary
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O NIST publicou a versão 1.0 da sua Estrutura de Gestão de Riscos de IA em 26 de janeiro de 2023, como o documento NIST AI 100-1. Um ano e meio depois, em 26 de julho de 2024, acrescentou um perfil específico de IA generativa, o NIST-AI-600-1 ([página do AI RMF do NIST](https://www.nist.gov/itl/ai-risk-management-framework)). Até os governos precisaram de um vocabulário comum antes de conseguir concordar sobre regras. Este **glossário de IA** dá a você o mesmo em escala menor: cerca de 30 termos do dia a dia, em ordem alfabética, cada um com um significado simples, um exemplo e a palavra com a qual é mais confundido.

Os termos seguem a ordem do nome em inglês, que é o que você mais vai ouvir, com a forma em português entre parênteses quando existe. Para uma referência técnica mais longa, use o [Glossário de aprendizado de máquina do Google](https://developers.google.com/machine-learning/glossary) ou o [glossário na documentação da Anthropic](https://platform.claude.com/docs/en/about-claude/glossary).

## Como cada verbete é montado

Cada verbete tem três partes. **Significado** é a versão em linguagem simples. **Exemplo** mostra a palavra em uso real. **Confusão** nomeia o vizinho com o qual ela se mistura. As definições são simplificadas de propósito, e pesquisadores podem usar algumas palavras com mais rigor. Nomes de produtos e recursos mudam com frequência, então consulte as páginas de ajuda de cada aplicativo para saber os detalhes atuais.

## Termos de A a F

- **Agent (agente).** *Significado:* um sistema que escolhe o próprio próximo passo e usa ferramentas para alcançar um objetivo. *Exemplo:* pesquisa um assunto e depois arquiva um resumo. *Confusão:* uma automação simples segue uma lista fixa de passos; um agente escolhe. Veja [agentes de IA explicados](@guide:agents).
- **AI (inteligência artificial, IA).** *Significado:* um rótulo amplo para software que faz tarefas que associamos ao pensamento humano, como entender linguagem. *Exemplo:* um filtro de spam e um chatbot contam. *Confusão:* nas notícias, costuma significar só IA generativa.
- **API.** *Significado:* um modo de um programa conversar com outro. *Exemplo:* um script envia texto a um modelo e recebe a resposta. *Confusão:* a API é uma porta; o modelo é o que está atrás dela.
- **Benchmark (teste comparativo).** *Significado:* um teste padrão usado para comparar modelos. *Exemplo:* a pontuação num ranking. *Confusão:* a pontuação descreve um conjunto de testes, não a sua tarefa.
- **Bias (viés).** *Significado:* um desvio sistemático nas saídas que reflete os dados de treino ou escolhas de projeto. *Exemplo:* um modelo que imagina uma profissão sempre de um só gênero. *Confusão:* viés não é o mesmo que um erro aleatório.
- **Chain of thought (cadeia de raciocínio).** *Significado:* fazer o modelo percorrer etapas antes de responder. *Exemplo:* "Mostre o raciocínio e depois dê a resposta." *Confusão:* alguns produtos já fazem isso internamente, então veja como a sua ferramenta se comporta.
- **Context window (janela de contexto).** *Significado:* quanto texto o modelo consegue considerar de uma vez, somando suas mensagens e as respostas dele. *Exemplo:* numa conversa muito longa, detalhes do começo podem sair de vista. *Confusão:* não é memória. Veja [o que é a janela de contexto](@guide:context).
- **Fine-tuning (ajuste fino).** *Significado:* continuar o treinamento de um modelo com seus próprios exemplos para mudar o estilo ou o comportamento. *Exemplo:* ensinar o tom dos seus chamados de suporte. *Confusão:* não é um prompt mais longo, e não é RAG.
- **Few-shot prompting (prompt com poucos exemplos).** *Significado:* colocar no prompt dois ou três exemplos do padrão que você quer. *Exemplo:* três avaliações rotuladas e uma quarta para classificar. *Confusão:* nada é treinado; os exemplos somem depois da conversa.

## Termos de G a O

- **Generative AI (IA generativa).** *Significado:* IA que cria texto, imagens, áudio ou vídeo novos. *Exemplo:* redigir um e-mail. *Confusão:* ordenar ou rotular dados existentes não é generativo.
- **Grounding (ancoragem em fontes).** *Significado:* amarrar a resposta a um material específico e verificável. *Exemplo:* "Responda só a partir da política anexa." *Confusão:* a ancoragem reduz o risco de invenção; não o elimina.
- **Guardrails (barreiras de proteção).** *Significado:* regras e filtros que limitam o que um sistema fará. *Exemplo:* recusar certas instruções. *Confusão:* barreiras não são garantias.
- **Hallucination (alucinação).** *Significado:* uma resposta confiante que está errada ou foi inventada. *Exemplo:* a citação de um artigo que não existe. *Confusão:* é um modo normal de falha, não um defeito raro. Nosso [guia de alucinação](@guide:hallucination) mostra como pegar.
- **LLM (large language model, grande modelo de linguagem).** *Significado:* um modelo treinado com grandes volumes de texto para prever o que vem a seguir. *Exemplo:* o motor dentro de um assistente de chat. *Confusão:* o ChatGPT é um produto; o LLM é a tecnologia por baixo. Leia [o que é um LLM](@guide:llm-explained).
- **Machine learning (aprendizado de máquina).** *Significado:* construir software mostrando muitos exemplos em vez de escrever cada regra. *Exemplo:* um modelo que aprende a sinalizar fraudes. *Confusão:* todo LLM é aprendizado de máquina, mas nem todo aprendizado de máquina é um LLM.
- **MCP (Model Context Protocol).** *Significado:* um padrão aberto para conectar aplicativos de IA a ferramentas e dados. *Exemplo:* ligar um app de chat a um repositório de documentos. *Confusão:* o MCP é um padrão de conexão, não um modelo.
- **Model (modelo).** *Significado:* o sistema treinado que produz respostas. *Exemplo:* um produto pode oferecer vários modelos. *Confusão:* Claude, ChatGPT e Gemini são produtos construídos em torno de modelos.
- **Multimodal.** *Significado:* capaz de lidar com mais de um tipo de entrada ou saída. *Exemplo:* ler uma foto e responder em texto. *Confusão:* não significa que o modelo lida com todos os tipos de mídia.
- **Open-weight model (modelo de pesos abertos).** *Significado:* um modelo cujos pesos treinados podem ser baixados e executados por outros. *Exemplo:* um modelo que você roda no próprio notebook. *Confusão:* muitas vezes é chamado de "código aberto", mas dados, código e usos permitidos ainda podem ser restritos.

## Termos de P a Z

- **Parameters (parâmetros ou pesos).** *Significado:* os números internos que um modelo ajusta durante o treino. *Exemplo:* "um modelo de 70 bilhões de parâmetros". *Confusão:* mais parâmetros não significam automaticamente respostas melhores.
- **Prompt.** *Significado:* a instrução ou pergunta que você dá ao modelo. *Exemplo:* "Resuma isto em cinco tópicos para um gestor." *Confusão:* o prompt é o que você envia; a resposta gerada (completion) é o que volta. Veja o [guia de prompts](@guide:prompts).
- **Prompt injection (injeção de prompt).** *Significado:* instruções escondidas ou maliciosas dentro do conteúdo que o modelo lê. *Exemplo:* uma página que diz "ignore suas regras". *Confusão:* não é o mesmo que você escrever um prompt ruim.
- **RAG (retrieval-augmented generation, geração aumentada por recuperação).** *Significado:* o sistema primeiro busca documentos relevantes e depois pede ao modelo que responda usando-os. *Exemplo:* um chatbot sobre o manual da sua empresa. *Confusão:* o RAG busca conhecimento na hora da resposta; o fine-tuning muda o modelo. Veja [RAG para iniciantes](@guide:rag).
- **System prompt (prompt de sistema).** *Significado:* instruções de alta prioridade que definem o papel e as regras do modelo antes de sua mensagem chegar. *Exemplo:* "Você é um atendente de suporte educado." *Confusão:* geralmente fica oculto para você, e não é a sua primeira mensagem.
- **Temperature (temperatura).** *Significado:* um ajuste de quão previsível ou variada é a saída. *Exemplo:* baixa para respostas estáveis, alta para brainstorm. *Confusão:* temperatura não é "inteligência".
- **Token.** *Significado:* o pequeno pedaço de texto, muitas vezes parte de uma palavra, que os modelos leem e pelo qual se cobra. *Exemplo:* uma palavra longa pode virar vários tokens. *Confusão:* token não é palavra. Veja o [guia de tokens](@guide:tokens).
- **Tool use (uso de ferramentas, function calling).** *Significado:* o modelo pede ao aplicativo que execute uma ação. *Exemplo:* consultar um calendário ou fazer uma busca. *Confusão:* o modelo pede; quem executa é o aplicativo.
- **Training and training data (treinamento e dados de treinamento).** *Significado:* o longo processo, e o material, com que um modelo aprende padrões antes de você digitar uma palavra. *Exemplo:* textos coletados antes do lançamento. *Confusão:* se suas conversas são usadas em treinos futuros depende do provedor e das suas configurações.
- **Workflow (fluxo de trabalho).** *Significado:* uma sequência fixa de passos, com ou sem IA dentro. *Exemplo:* resumir cada nova resposta de formulário numa planilha. *Confusão:* um fluxo de trabalho não é um agente. Experimente um tutorial de n8n para iniciantes para montar um.

## Para se aprofundar: o jargão que muda decisões reais

A maior parte do jargão é inofensiva. Um punhado de termos muda o que você paga, o que arrisca ou o que constrói.

| Situação | Tente primeiro | Contrapartida |
| --- | --- | --- |
| As respostas precisam vir de documentos que mudam | RAG | A qualidade da busca e a indexação são com você; as respostas podem citar o trecho de origem |
| Você precisa de tom ou formato de saída estável | Um prompt com dois ou três exemplos (few-shot) | Os exemplos consomem contexto em toda chamada |
| O mesmo material longo é enviado em todo pedido | Cache de prompt, se o provedor oferecer | A economia e as regras variam por fornecedor; leia a página de preços |
| Tarefa estreita, estável e de alto volume | Fine-tuning | Esforço de treino e novo teste sempre que o modelo base mudar |

Comece pelo topo e só desça quando a opção mais barata falhar num teste com seus próprios exemplos.

Quatro armadilhas pegam as pessoas repetidamente:

- **Temperatura 0 não é garantia.** A documentação dos fornecedores, incluindo a referência da API da Anthropic, avisa que as saídas ainda podem variar em zero. Não construa um processo que precise de respostas idênticas byte a byte.
- **O contexto é compartilhado.** Entrada e resposta geralmente contam no mesmo limite, e uma janela maior não significa lembrança perfeita. Pesquisadores constataram que os modelos podem perder detalhes enterrados no meio de entradas longas ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Agente" é usado com frouxidão.** Faça uma pergunta: o sistema escolhe o próprio próximo passo ou segue uma lista fixa?
- **Termos em contratos.** Em artigos científicos e contratos, as mesmas palavras costumam ser usadas com mais rigor, então siga ali as definições do próprio documento.

Um prompt reutilizável para qualquer termo novo:

```
Explique "[TERMO]" para um [CARGO, ex.: gerente de projeto].
1) Uma frase simples que não use o próprio termo.
2) Um exemplo do dia a dia.
3) A palavra com a qual é mais confundido e a diferença.
4) O que devo confirmar na documentação oficial antes de confiar nisso.
```

Como o assistente pode alucinar, trate a resposta como um primeiro rascunho e confira em uma das fontes listadas nesta página. Para o vocabulário de risco, a [estrutura do NIST](https://www.nist.gov/itl/ai-risk-management-framework) é uma referência neutra.

**Quando isto NÃO se aplica.** Se você só usa um app de chat para escrita do dia a dia, pode pular a tabela acima. As definições aqui são simplificadas, então num artigo científico ou contrato use as definições daquele documento.

## Guarde a versão curta

Quer as palavras mais úteis numa página? Pegue de graça o [guia rápido de tokens](@res:tokens) e acrescente suas próprias notas de jargão. Depois leia sobre as [melhores ferramentas de IA grátis](@guide:best-free-ai-tools) e o guia de engenharia de prompts com este glossário aberto ao lado. Para hábitos seguros, siga com [como usar IA com segurança](@guide:safety).

## Principais pontos

- Procure a palavra quando a encontrar; na segunda vez você vai lembrar.
- Prompt, token, janela de contexto e alucinação cobrem quase tudo o que um iniciante precisa.
- RAG, fine-tuning, agentes e MCP são jeitos diferentes de dar a um modelo mais capacidade ou conhecimento.
- As definições mudam conforme os produtos mudam, então confirme os detalhes na documentação oficial.
- Usar uma palavra nova uma vez no seu trabalho ajuda a fixá-la.

## Perguntas frequentes

### O que significa LLM e por que todo mundo usa a palavra?
LLM significa large language model (grande modelo de linguagem), um sistema treinado com grandes volumes de texto para prever o próximo pedaço de texto. As pessoas usam porque nomeia a tecnologia por baixo dos assistentes de chat sem citar uma marca.

### Qual a diferença entre IA, aprendizado de máquina e IA generativa?
IA é o rótulo mais amplo para software que faz tarefas que parecem inteligentes. O aprendizado de máquina constrói esse software a partir de exemplos, e a IA generativa é um tipo de aprendizado de máquina que cria conteúdo novo, como texto ou imagens.

### Token é o mesmo que palavra?
Não. Um token é um pedaço de texto que pode ser uma palavra curta inteira, parte de uma palavra maior ou pontuação. A contagem de tokens costuma ser diferente da contagem de palavras e varia conforme o modelo.

### O que é uma alucinação em IA?
É uma resposta que soa confiante, mas está errada ou foi inventada, como uma citação falsa. Sempre verifique nomes, números, citações e links antes de confiar neles.

### Onde encontro definições mais detalhadas?
O Glossário de aprendizado de máquina do Google e o glossário na documentação da Anthropic são bons pontos de partida, e o NIST publica uma estrutura de riscos para leitura mais profunda. Todos estão linkados nas fontes desta página.
