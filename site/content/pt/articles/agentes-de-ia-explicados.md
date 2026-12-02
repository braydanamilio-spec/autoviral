---
id: agents
title: Agentes de IA: o que são e como funcionam
description: Agentes de IA na prática: como funciona o ciclo de ferramentas, onde ajudam, onde falham e como criar seu primeiro agente com segurança.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
---

"Agente de IA" é um dos termos mais desgastados da tecnologia hoje. Fornecedores aplicam a expressão a tudo, de um chatbot com nome sofisticado a um software capaz de navegar na web, editar arquivos e executar programas. Este guia sobre **agentes de IA** corta o ruído com uma definição prática, uma imagem clara de como eles funcionam, uma visão honesta dos limites e um jeito seguro de começar.

## Uma definição prática

Um chatbot responde a uma mensagem. Um **agente de IA** persegue um objetivo ao longo de várias etapas. Ele decide o que fazer em seguida, usa **ferramentas** para agir no mundo, observa os resultados e continua até achar que o objetivo foi cumprido ou até precisar de ajuda.

Os ingredientes principais:

1. **Um modelo** que raciocina e decide, como um modelo de linguagem de grande porte.
2. **Ferramentas** que o modelo pode chamar: busca na web, calculadora, consulta a um banco de dados, editor de arquivos, executor de código, função de rascunho de e-mail.
3. **Um ciclo** que devolve os resultados das ferramentas ao modelo para que ele escolha o próximo passo.
4. **Um objetivo e instruções** que definem como é o sucesso e o que é proibido.

Não há nada de místico nisso. Um guia de engenharia da Anthropic sobre o tema, bastante lido, traça uma linha útil entre **fluxos de trabalho** (*workflows*), em que as etapas são fixadas por código, e **agentes**, em que o próprio modelo dirige as suas etapas. Muitos produtos reais são fluxos de trabalho, e muitas vezes essa é a melhor escolha.

## O ciclo do agente

```
objetivo -> modelo pensa -> escolhe uma ferramenta -> ferramenta roda -> resultado volta
              ^                                                            |
              +----------------- repete até terminar ----------------------+
```

Um exemplo concreto: você pede a um agente, "Encontre os três cartuchos de impressora mais baratos compatíveis com o modelo X e coloque numa planilha."

1. O modelo decide fazer uma busca na web.
2. Lê os resultados e conclui que precisa de uma página de compatibilidade.
3. Abre a página, extrai os códigos das peças e pesquisa preços.
4. Chama uma ferramenta de planilha para escrever as linhas.
5. Confere o próprio trabalho e responde com as fontes.

A cada etapa o modelo enxerga todo o histórico, e é por isso que os agentes consomem muitos [tokens](/pt/guides/o-que-sao-tokens-em-ia/) e exigem um [gerenciamento cuidadoso do contexto](/pt/guides/janela-de-contexto-explicada/).

## Como as ferramentas funcionam

Uma ferramenta é uma função que o modelo pode solicitar. Você a descreve com um nome, uma descrição curta e as entradas que ela aceita. O modelo não executa a ferramenta por conta própria. Ele gera um pedido estruturado, o seu software executa a ferramenta e o resultado volta ao modelo como texto. O bom desenho das ferramentas é grande parte da qualidade de um agente: nomes claros, descrições claras, ações pequenas e focadas e mensagens de erro úteis.

Muitas ferramentas podem ser conectadas por padrões abertos, como o **Model Context Protocol (MCP)**, que define um jeito comum de aplicativos de IA conversarem com ferramentas e fontes de dados externas. Você não precisa conhecer os detalhes para aproveitar ferramentas que o suportam. Se quiser entender melhor, leia [o que é MCP](/pt/guides/o-que-e-mcp/).

## Onde os agentes ajudam

Os agentes brilham quando a tarefa tem **várias etapas, caminho incerto e resultado verificável**:

- Programação: ler uma base de código, fazer uma alteração, rodar testes e corrigir falhas.
- Pesquisa: reunir fontes, compará-las e redigir um resumo com links.
- Tarefas com dados: limpar arquivos, juntar planilhas, gerar relatórios.
- Operações: fazer a triagem de tickets e redigir respostas para aprovação humana.

Funcionam melhor quando o resultado pode ser verificado por testes, regras ou um revisor humano.

## Onde os agentes têm dificuldade

- **Erros que se acumulam.** Um pequeno erro no início pode desviar as etapas seguintes. Cadeias mais longas dão mais chances de se perder.
- **Custo e tempo.** Muitas etapas e chamadas de ferramentas significam muitos tokens e resultados mais lentos do que uma única resposta.
- **Excesso de confiança.** Os modelos podem declarar sucesso sem verificar direito.
- **Objetivos vagos.** "Melhore o nosso marketing" não é uma tarefa que um agente consiga concluir. "Redija três assuntos de e-mail com menos de 50 caracteres para este comunicado" é.
- **Ações arriscadas.** Apagar dados, enviar mensagens ou gastar dinheiro não deve acontecer sem aprovação.
- **Injeção de prompt.** Se um agente lê páginas da web ou e-mails, textos escondidos neles podem tentar dar a ele novas instruções. Trate o conteúdo externo como dado, não como comando, e limite o que o agente pode fazer.

## Fluxo de trabalho ou agente? Um guia de decisão simples

| Situação | Use |
| --- | --- |
| As etapas são sempre as mesmas | Um fluxo de trabalho fixo, possivelmente com uma chamada ao modelo por etapa |
| As etapas dependem do que se encontra pelo caminho | Um agente |
| Uma pergunta, uma resposta | Um prompt simples, sem agente |
| As respostas precisam vir dos seus documentos | [RAG](/pt/guides/rag-para-iniciantes/), possivelmente como ferramenta do agente |
| Ações de alto risco | Aprovação humana em cada etapa arriscada |

Comece pelo desenho mais simples que funciona. Acrescente autonomia só quando ela compensar o custo.

## Como projetar um primeiro agente seguro

1. **Escolha uma tarefa estreita** com fim claro: "resumir os novos tickets de suporte em uma tabela toda manhã."
2. **Dê a ele apenas ferramentas de leitura no começo.** Buscar, ler e listar antes de escrever, enviar ou apagar.
3. **Escreva instruções explícitas**: o objetivo, as ferramentas permitidas, o que fazer em caso de dúvida e quando parar e perguntar a um humano.
4. **Defina limites**: um número máximo de etapas, um orçamento de tokens e um tempo limite.
5. **Exija aprovação** para qualquer coisa irreversível.
6. **Registre tudo** para poder revisar o que o agente fez e por quê.
7. **Teste com exemplos reais** e mantenha um pequeno conjunto de avaliação. Acompanhe sucesso, custo e tipos de falha.
8. **Melhore as ferramentas e as instruções** antes de recorrer a um modelo maior.

## Sistemas com vários agentes

Alguns sistemas usam vários agentes, por exemplo um que planeja, um que pesquisa e um que revisa. Isso pode ajudar em tarefas grandes, mas aumenta o custo e a complexidade, e os erros de coordenação viram novos pontos de falha. Experimente primeiro um único agente bem projetado.

## Exemplos do dia a dia que você talvez já use

Assistentes de programação que editam arquivos e rodam testes, modos de pesquisa de aplicativos de chat que navegam e compilam relatórios e ferramentas de fluxo que chamam modelos dentro de automações têm características de agente. Se quiser testar na prática um agente de programação, veja o nosso [guia do Claude Code para iniciantes](/pt/guides/claude-code-para-iniciantes/).

## Pontos-chave

- Um agente é um modelo, mais ferramentas, mais um ciclo, voltado a um objetivo.
- Fluxos de trabalho fixos costumam ser mais simples e confiáveis do que agentes abertos.
- Os agentes são melhores em tarefas de várias etapas e verificáveis.
- Riscos: erros que se acumulam, custo, ações arriscadas e injeção de prompt.
- Comece pequeno, só com leitura, com registros, limites e aprovação humana.

Use o checklist gratuito de design de agentes logo abaixo antes de criar ou adotar um.

## Perguntas frequentes

### Agente de IA é a mesma coisa que chatbot?

Não. Um chatbot responde a mensagens. Um agente persegue um objetivo em várias etapas e usa ferramentas para agir. Alguns chatbots incluem recursos de agente.

### Os agentes pensam por conta própria?

Eles escolhem as etapas com base no raciocínio do modelo sobre o objetivo e os resultados, dentro das ferramentas e das regras que você fornece. Não têm objetivos próprios além dessas instruções.

### É seguro dar a um agente acesso aos meus arquivos ou e-mails?

Só com cuidado. Conceda o mínimo de acesso necessário, prefira apenas leitura no início, exija aprovação para enviar ou apagar e tenha cautela com conteúdo não confiável, como páginas da web.

### Preciso saber programar para usar um agente?

Nem sempre. Muitos produtos já incluem agentes com interface de chat. Criar um agente personalizado costuma envolver código ou uma ferramenta visual de automação.

### O que é MCP?

O Model Context Protocol é um padrão aberto para conectar aplicativos de IA a ferramentas e fontes de dados de maneira consistente.
