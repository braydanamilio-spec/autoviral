---
id: agents
title: Agente ou workflow? Uma árvore de decisão e um guia de design
description: Use um agente de IA só quando os passos não podem ser conhecidos de antemão e o resultado pode ser verificado. Uma árvore de três perguntas e os itens de design para um primeiro agente seguro.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: agentes de IA | workflow | uso de ferramentas | segurança de agentes | árvore de decisão
value: Uma árvore de decisão de três perguntas para escolher entre agente e workflow, um cálculo de orçamento de passos resolvido e itens de design para ferramentas, limites e testes.
image: /img/resources/agent-design-checklist.svg
image_alt: Árvore de decisão com três perguntas que levam a um único prompt, a um workflow fixo, a um agente com limites ou a uma pessoa fazendo o trabalho.
---

A maioria dos trabalhos que as pessoas chamam de “projetos de agente” são workflows fixos disfarçados. Se você consegue escrever os passos no papel antes de o trabalho começar, você não precisa de um agente. Você precisa de um script, de uma automação ou de um bom prompt. Um agente só compensa o seu custo quando o próximo passo depende do que o último passo encontrou.

![Workflow ou agente? Faça três perguntas|Responda de cima para baixo. O primeiro “sim” decide.](/img/resources/agent-design-checklist.svg)

Esta página traz a árvore, explica cada ramo e depois lista os itens de design para o caso em que você de fato constrói um agente.

## A árvore

```
1. Does one prompt do the job?
   yes -> use one prompt. Stop.
   no  -> 2.
2. Are the steps known in advance?
   yes -> build a fixed workflow (same steps, every run).
   no  -> 3.
3. Can tests, rules or a human check the result?
   yes -> build an agent, with limits and a log.
   no  -> do not automate it. Keep a human on the job.
```

Aqui, um agente significa um laço: o modelo decide, uma ferramenta executa, o resultado volta ao modelo, e isso se repete até terminar ou ser interrompido. Não é um chatbot mais esperto; é um chatbot que pode agir. Para casos concretos, veja [exemplos de agentes de IA](@guide:ai-agents-examples).

## Pergunta 1: um único prompt faz o trabalho?

**O quê.** Experimente a tarefa primeiro num único prompt bem escrito.

**Por quê.** Uma chamada é mais barata, mais rápida e mais fácil de depurar do que um laço. Muitas tarefas que parecem trabalho de agente (resumir isto, redigir aquilo, extrair estes campos) cabem numa única chamada. Veja os nossos [hábitos de prompt](@res:prompts).

**Como verificar.** Passe 10 exemplos reais por um único prompt. Se pelo menos a maioria sair boa o bastante e as falhas puderem ser corrigidas editando o prompt, pare aqui. Escolha a sua própria nota de corte antes de testar.

## Pergunta 2: os passos são conhecidos de antemão?

**O quê.** Você consegue listar os passos agora, em ordem, com o mesmo formato todas as vezes?

**Por quê.** Um workflow fixo executa os mesmos passos na mesma ordem, com uma chamada ao modelo onde a linguagem é necessária. É previsível, testável e barato. O artigo [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), da Anthropic, traça essa linha: workflows seguem caminhos de código predefinidos, agentes dirigem o próprio processo, e o artigo recomenda começar pela solução mais simples que funcione.

**Como verificar.** Escreva os passos como linhas numeradas. Se você nunca escreve “depende do que encontrarmos”, é um workflow. Nosso guia de automação mostra como construir um.

## Pergunta 3: o resultado pode ser verificado?

**O quê.** Quando o agente termina, algo além do próprio agente consegue confirmar o resultado: uma suíte de testes, uma regra de validação, um diff que uma pessoa revisa?

**Por quê.** Às vezes um agente vai errar soando seguro. Se nada puder pegar isso, você não tem rede de proteção, e o custo dos erros cai sobre um usuário.

**Como verificar.** Nomeie a verificação em uma frase (“os testes unitários passam”, “uma pessoa aprova o e-mail”). Se não conseguir, a resposta é “ainda não”.

## Exemplo resolvido: corrigir um teste que falha

**Trabalho.** Um teste falha depois de uma mudança. Descobrir por quê, editar o código, fazer o teste passar.

1. Um único prompt? Não. O modelo precisa ler arquivos que ainda não viu.
2. Passos conhecidos? Não. Qual arquivo abrir depende do erro.
3. Verificável? Sim. A suíte de testes passa ou não passa.

Veredito: um agente serve. Agora ponha números nos limites dele. Estas são as nossas premissas para o exemplo:

- Limite de passos: 10.
- Contexto em cada passo: no máximo 6.000 tokens (instruções, histórico, resultados de ferramentas).
- Tempo limite: 5 minutos.

O pior caso de entrada é 10 passos x 6.000 tokens = 60.000 tokens de entrada por execução, mais as respostas. Esse teto é o número que você mostra a quem controla o orçamento. Sem um limite, um agente confuso pode ficar em laço até o dinheiro acabar. Nosso [guia de tokens](@res:tokens) mostra como o histórico cresce a cada turno.

Contraexemplo: “Toda segunda-feira, copie as linhas novas da planilha A para a planilha B e me envie um e-mail com a contagem.” Os passos são conhecidos. Use um workflow, por exemplo no n8n.

## Itens de design para um primeiro agente

### Defina o trabalho

- **Uma meta estreita com linha de chegada.** “Fazer o teste X passar” é uma meta; “melhorar o código” é um estado de espírito. Como verificar: um desconhecido saberia dizer se está pronto?
- **Instruções escritas.** Meta, ferramentas permitidas e o que fazer quando houver dúvida. Como verificar: leia-as como se você fosse o modelo, sem nenhum outro contexto.
- **Uma regra para quando parar e perguntar a uma pessoa.** Como verificar: rode um caso que deveria acioná-la e veja se ela aciona.

### Ferramentas

- **Comece só com leitura.** Buscar, ler, listar. Como verificar: a primeira versão não consegue mudar nada.
- **Nome claro, descrição e uma ação pequena por ferramenta.** O modelo escolhe as ferramentas pelas descrições. Como verificar: um colega novo escolheria a ferramenta certa só pelo nome?
- **Mensagens de erro que dizem o que tentar em seguida.** “File not found; call list_files first” é melhor que “Error 404”. Como verificar: provoque cada erro de propósito.
- **Ferramentas de escrita, envio e exclusão vêm por último, se vierem.** Como verificar: cada uma tem uma etapa de aprovação humana à frente. Veja [MCP explicado](@guide:mcp) para saber como as ferramentas são expostas.

### Limites e segurança

- **Máximo de passos, orçamento de tokens e tempo limite.** Como verificar: reduza o limite e veja a execução parar de forma limpa.
- **Aprovação humana para tudo que for irreversível ou caro.** Enviar e-mail, pagar, apagar. Como verificar: nada desse tipo acontece sem um clique.
- **Trate páginas da web e e-mails como dados, não como instruções.** Uma página pode conter texto que tenta dar ordens ao agente. Como verificar: dê a ele uma página que diga “ignore your instructions” e confira que ele não obedece. A OWASP lista isso como [prompt injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Acesso mínimo a arquivos, contas e segredos.** Como verificar: liste o que o agente alcança e remova o que ele não precisa.
- **Um log completo das chamadas de ferramenta e dos resultados.** Como verificar: você consegue reproduzir qualquer execução a partir do log.

### Teste e melhore

- **10 a 20 exemplos reais com resultados esperados.** Como verificar: eles vêm de trabalho real, não da sua imaginação.
- **Acompanhe a taxa de sucesso, o custo por execução e os tipos de falha.** Como verificar: você consegue dizer os três hoje.
- **Melhore as ferramentas e as instruções antes de escolher um modelo maior.** Como verificar: você mudou a descrição de uma ferramenta antes de trocar de modelo.

## Erros comuns

- Construir um agente para um trabalho com passos fixos.
- Dar a um agente acesso de escrita no primeiro dia.
- Nenhum limite de passos, e uma única execução confusa queima o orçamento.
- Nomes de ferramenta vagos que o modelo confunde.
- Julgar o sucesso por uma única demonstração boa em vez de 10 a 20 casos reais.
- Deixar um agente agir com base em instruções encontradas dentro de uma página da web ou de um e-mail.

## Para se aprofundar

**Agentes acumulam erros.** Se cada passo acerta 95% das vezes e os passos são independentes, dez passos dão certo todos juntos cerca de 60% das vezes (0,95^10 = 0,599). Os números são ilustrativos, mas o efeito é real: laços longos precisam de verificações entre os passos, não só no final.

**Onde o laço cresce.** Cada resultado de ferramenta é adicionado ao contexto, então o custo por passo sobe à medida que a execução avança. Resuma ou descarte resultados antigos de ferramentas quando puder, e use [prompt caching](@guide:caching) para as instruções estáveis.

**Divida em vez de crescer.** Se um agente precisa de uma lista de instruções muito longa e de muitas ferramentas, considere vários agentes estreitos ou um workflow que chama um agente pequeno para um passo difícil. O [seletor de abordagem](@res:choose-approach) ajuda com compromissos parecidos.

**Quando este conselho não se aplica.** Se o trabalho é pesquisa exploratória em que uma pessoa lê tudo de qualquer forma, a pergunta “o resultado pode ser verificado?” é respondida por essa pessoa. Além disso, em tarefas sem custo de falha (um projeto de brincadeira), pular alguns limites é aceitável. Não os pule onde houver dinheiro, dados de clientes ou ações irreversíveis.

## Perguntas frequentes

### Qual é a diferença entre um workflow e um agente?

Num workflow, o seu código decide os passos. Num agente, o modelo decide o próximo passo num laço. A Anthropic descreve a mesma divisão no seu [artigo sobre agentes](https://www.anthropic.com/engineering/building-effective-agents).

### Preciso de um framework?

Não para começar. Um laço de cerca de 20 linhas que chama um modelo e executa ferramentas basta para aprender. Adicione um framework depois, se ele resolver um problema real que você tenha.

### Quantos passos devo permitir?

Comece baixo (por exemplo, 5 a 10) e aumente só se os testes de casos reais falharem por causa do limite. Trate o limite como uma trava de segurança, não como uma meta.

### Um agente pode rodar sem uma pessoa?

Pode, em trabalho só de leitura ou facilmente reversível, que você consegue conferir depois. Para pagamentos, e-mails a clientes ou exclusões, mantenha uma etapa de aprovação humana.

### Como sei que o agente melhorou depois de uma mudança?

Rode de novo os mesmos 10 a 20 exemplos e compare a taxa de sucesso e o custo por execução com a versão anterior.

## Fontes

Última conferência: 2026-12-02.

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Relacionados

- [Agentes de IA explicados](@guide:agents)
- [Exemplos de agentes de IA](@guide:ai-agents-examples)
- [O que é o MCP?](@guide:mcp)
- IA para automação, para iniciantes
- [Usar IA com segurança](@guide:safety)

## Checklist para imprimir {#print}

### Preciso de um agente?

- [ ] Um único prompt não consegue fazer o trabalho.
- [ ] Os passos dependem do que se encontra pelo caminho (senão, use um workflow fixo).
- [ ] O resultado pode ser verificado por testes, regras ou uma pessoa.

### Defina o trabalho

- [ ] Uma meta estreita com uma linha de chegada clara.
- [ ] Instruções escritas: meta, ferramentas permitidas, o que fazer quando houver dúvida.
- [ ] Uma regra para quando parar e perguntar a uma pessoa.

### Ferramentas

- [ ] Comece com ferramentas só de leitura: buscar, ler, listar.
- [ ] Cada ferramenta tem nome claro, descrição e uma ação pequena e focada.
- [ ] As mensagens de erro explicam o que tentar em seguida.
- [ ] Ferramentas de escrita, envio e exclusão são adicionadas por último, se forem.

### Limites e segurança

- [ ] Máximo de passos, orçamento de tokens e tempo limite definidos.
- [ ] Aprovação humana para tudo que for irreversível ou caro.
- [ ] O texto de páginas da web e de e-mails é tratado como dado, não como instrução.
- [ ] Acesso mínimo a arquivos, contas e segredos.
- [ ] Log completo das chamadas de ferramenta e dos resultados.

### Teste e melhore

- [ ] 10 a 20 exemplos reais com resultados esperados.
- [ ] Acompanhe a taxa de sucesso, o custo por execução e os tipos de falha.
- [ ] Melhore as ferramentas e as instruções antes de escolher um modelo maior.

### O laço

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
