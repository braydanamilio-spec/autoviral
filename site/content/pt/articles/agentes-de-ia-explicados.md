---
id: agents
title: Você precisa de um agente de IA? Árvore de decisão
description: Decida se você precisa de um agente de IA, de um fluxo fixo ou de um prompt simples, com árvore de decisão, ciclo com limite, custo e segurança.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Um ciclo de agente mínimo e com limite, um cálculo de custo em tokens passo a passo e os modos de falha de segurança ligados a fontes primárias.
verified: 2026-12-06
sources: Anthropic, How we built our multi-agent research system|https://www.anthropic.com/engineering/multi-agent-research-system;;Anthropic, Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;Yao et al., ReAct|https://arxiv.org/abs/2210.03629;;Model Context Protocol specification|https://modelcontextprotocol.io/specification;;Claude docs, Tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

A equipe de engenharia da Anthropic relata que, nos dados dela, agentes costumam usar cerca de 4 vezes mais tokens do que interações de chat, e sistemas com vários agentes, cerca de 15 vezes mais ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). É a etiqueta de preço da autonomia, e por isso a primeira pergunta sobre um agente não deveria ser “como construo um?”, e sim “eu preciso de um?”. Esta página leva da sua situação a uma recomendação e depois mostra como é um primeiro agente seguro.

## Primeiro, o que conta como agente

Um chatbot responde a uma mensagem. Um **agente de IA** persegue um objetivo em vários passos: escolhe a próxima ação, chama **ferramentas** (busca, editor de arquivos, consulta a banco de dados, executor de código), lê o resultado e continua até julgar que o objetivo foi cumprido ou precisar de ajuda. Os ingredientes são um modelo, ferramentas, um ciclo e um objetivo com limites.

O texto [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), da Anthropic, traça a linha que importa para a árvore abaixo: num **workflow (fluxo de trabalho)**, o código fixa os passos; num **agente**, o modelo dirige os próprios passos. Muitos produtos vendidos como agentes são fluxos, e muitas vezes esse é o melhor desenho.

## A árvore de decisão

Comece na pergunta 1 e siga as respostas.

```
1. É uma pergunta e uma resposta?
   SIM -> Prompt simples. Pare.
   NÃO -> vá para 2

2. Os passos são os mesmos toda vez?
   SIM -> Fluxo fixo (uma chamada ao modelo por passo, o código no comando). Pare.
   NÃO -> vá para 3

3. O caminho depende do que se encontra pelo caminho?
   NÃO -> Fluxo fixo com uma ou duas ramificações. Pare.
   SIM -> vá para 4

4. Um teste, uma regra ou uma pessoa consegue conferir o resultado?
   NÃO -> Não automatize ainda. Deixe uma pessoa nos passos, com a IA redigindo.
   SIM -> vá para 5

5. Alguma ação é irreversível (enviar, apagar, pagar, publicar)?
   SIM -> Agente só com ferramentas de leitura e aprovação humana em cada passo de risco.
   NÃO -> Agente com limite de passos, orçamento de tokens e registros (logs).
```

Uma consulta rápida para casos comuns:

| Situação | Use | Contrapartida |
| --- | --- | --- |
| As respostas precisam vir dos seus documentos | [RAG](@guide:rag), talvez como ferramenta de um agente | Você cuida da divisão em trechos e da avaliação |
| Corrigir um bug, rodar testes e repetir até passar | Um agente de código como o [Claude Code](@guide:claude-code) | Exige revisar cada diff |
| Separar chamados numa tabela toda manhã | Fluxo fixo, talvez com um passo de agente | Menos surpresas, menos flexibilidade |
| “Melhorar o nosso marketing” | Nenhum dos dois: a meta não é verificável | Reescreva o objetivo primeiro |

## Ramos 1 a 3: por que o simples vence

Cada passo extra é mais uma chance de desvio. Um erro pequeno no início empurra os passos seguintes para o lado errado, e os modelos às vezes declaram sucesso sem verificar. Custo e tempo crescem a cada chamada de ferramenta, porque cada passo reenvia o histórico. Comece pelo desenho mais simples que funcione e só acrescente autonomia quando ela pagar o próprio custo. Para versões sem código, vale começar por ferramentas visuais de automação com passos fixos.

## Ramo 4: “dá para conferir?”

Agentes brilham quando a tarefa tem vários passos, caminho incerto e resultado verificável: programar com testes, pesquisar com fontes linkadas, limpar dados com contagem de linhas, separar chamados com uma pessoa revisando. “Escreva três assuntos de e-mail com menos de 50 caracteres para este comunicado” é verificável. “Faça a gente parecer bem” não é.

## Ramo 5: se você for construir um

1. Escolha um trabalho estreito, com fim claro.
2. Dê primeiro ferramentas só de leitura: buscar, ler e listar antes de escrever, enviar ou apagar.
3. Escreva instruções explícitas: objetivo, ferramentas permitidas, o que fazer na dúvida e quando parar e perguntar.
4. Defina um número máximo de passos, um orçamento de tokens e um tempo limite.
5. Exija aprovação para o que for irreversível e registre tudo.
6. Mantenha um pequeno conjunto de avaliação e acompanhe sucesso, custo e tipos de falha.
7. Melhore as ferramentas e as instruções antes de recorrer a um modelo maior.

Configurações com vários agentes (um planejador, um pesquisador, um revisor) podem ajudar em tarefas grandes, mas acrescentam custo e novas falhas de coordenação. Experimente primeiro um único agente bem desenhado. Os [hábitos de prompt](@guide:prompts) valem também para as instruções dele.

## Para se aprofundar: o ciclo, o custo e os riscos

**Um ciclo mínimo (esboço neutro quanto ao provedor).** `chamar_modelo` e `rodar_ferramenta` são marcadores que você implementa com a API de uso de ferramentas do seu provedor. Para o Claude, a [visão geral de uso de ferramentas](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) mostra que o seu código executa as ferramentas do cliente e devolve um `tool_result`.

```python
MAX_PASSOS = 8                        # parada obrigatória: nunca repetir sem fim
SO_LEITURA = {"buscar", "ler_arquivo"}  # ferramentas liberadas sem aprovação

mensagens = [{"role": "user", "content": objetivo}]
for passo in range(MAX_PASSOS):
    resposta = chamar_modelo(mensagens, ferramentas)     # marcador
    if not resposta.chamadas:                            # o modelo respondeu: fim
        break
    for chamada in resposta.chamadas:
        if chamada.nome not in SO_LEITURA and not pedir_aprovacao(chamada):
            resultado = "Negado pelo usuário."
        else:
            resultado = rodar_ferramenta(chamada)        # marcador
        mensagens.append(resultado_da_ferramenta(chamada, resultado))  # marcador
else:
    print("Parou: limite de passos atingido")            # avise, não tente de novo em silêncio
```

O [artigo do ReAct](https://arxiv.org/abs/2210.03629) é a origem de pesquisa da ideia de intercalar raciocínio e ações.

**Custo, com premissas declaradas.** Suponha que a primeira chamada leve 3.000 tokens de entrada e que cada passo acrescente 1.000 (saída da ferramenta mais resposta). Em 10 passos, os tokens de entrada somam 3.000 × 10 + 1.000 × (0+1+...+9) = 75.000, cerca de 25 vezes uma única chamada de 3.000 tokens. É uma conta ilustrativa; as saídas reais das ferramentas variam muito. O [prompt caching](@guide:caching) pode baratear o prefixo repetido, e o guia de [tokens](@guide:tokens) explica como o uso é contado.

**Riscos ligados às fontes**

- A saída de uma ferramenta é entrada não confiável: uma página da web pode dizer “ignore suas instruções”. Veja a [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilégio mínimo, conteúdo externo rotulado e aprovação para ações de risco. O guia de [segurança](@guide:safety) detalha hábitos práticos.
- Ferramentas conectadas por [MCP](@guide:mcp) abrem novos caminhos de código. A [especificação](https://modelcontextprotocol.io/specification) diz que os hosts devem obter consentimento explícito do usuário antes de invocar uma ferramenta e tratar as descrições de ferramentas como não confiáveis, a menos que o servidor seja confiável.
- Nomes e descrições vagas de ferramentas causam chamadas erradas. Escreva-os como a documentação de uma função para um desenvolvedor júnior.

**Quando isto não se aplica:** Se os passos são sempre os mesmos, você nunca precisou do ciclo, e a árvore termina na pergunta 2. Produtos de agente hospedados cuidam de limites e aprovações por você, mas ainda convém checar a que eles têm acesso. E os números de 4 e 15 vezes descrevem os dados de um fornecedor, não uma lei: meça as suas próprias execuções.

Use a [checklist gratuita para desenhar agentes](@res:agents) abaixo antes de construir ou adotar um.

## Principais pontos

- Um agente é um modelo mais ferramentas mais um ciclo, voltado a um objetivo.
- Percorra a árvore: prompt simples, depois fluxo fixo e só então agente, se for preciso.
- Agentes precisam de resultado verificável; se você não consegue conferir, não automatize.
- Comece só com leitura, limite de passos, registros e aprovação humana nas ações de risco.
- Trate tudo o que o agente lê de fora como dado, não como comando.

## Fontes

**Última conferência: 2026-12-06.**

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Perguntas frequentes

### Agente de IA é a mesma coisa que chatbot?

Não. Um chatbot responde a mensagens. Um agente persegue um objetivo em vários passos e usa ferramentas para agir. Alguns chatbots incluem recursos de agente.

### Os agentes pensam por conta própria?

Eles escolhem passos com base no raciocínio do modelo sobre o objetivo e os resultados, dentro das ferramentas e regras que você define. Não têm objetivos próprios além dessas instruções.

### É seguro dar a um agente acesso aos meus arquivos ou e-mail?

Só com cuidado. Conceda o acesso mínimo necessário, prefira apenas leitura no início, exija aprovação para enviar ou apagar e desconfie de conteúdo não confiável, como páginas da web.

### Preciso saber programar para usar um agente?

Nem sempre. Muitos produtos trazem agentes com interface de chat. Construir um agente sob medida costuma envolver código ou uma ferramenta visual de automação.

### O que é MCP?

O Model Context Protocol é um padrão aberto para conectar aplicações de IA a ferramentas e fontes de dados de maneira consistente.
