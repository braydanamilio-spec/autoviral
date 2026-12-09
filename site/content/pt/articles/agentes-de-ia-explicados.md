---
id: agents
title: Você precisa de um agente de IA? Árvore de decisão
description: Agente de IA, workflow fixo ou prompt simples? Árvore de decisão, ciclo protegido executável, contas de tokens e confiabilidade e limites de segurança.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Um ciclo de agente executável, com um modelo simulado por script, que mostra a aprovação, a parada por chamadas repetidas e o orçamento de tokens em ação, mais as contas de crescimento de tokens e de confiabilidade por passo que rodamos.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

A equipe de engenharia da Anthropic relata que, nos dados dela, agentes costumam usar cerca de 4 vezes mais tokens do que interações de chat, e sistemas multiagente, cerca de 15 vezes mais ([sistema de pesquisa multiagente](https://www.anthropic.com/research/multi-agent-research-system)). Isso faz parte do preço da autonomia, e é por isso que a primeira pergunta não deveria ser “como construo um agente?”, e sim “eu preciso de um?”. Esta página leva da sua situação a uma recomendação e depois deixa você ver as proteções de um pequeno agente funcionando.

## Primeiro, o que conta como agente

Um chatbot responde a uma mensagem. Um **agente de IA** trabalha rumo a um objetivo em vários passos: o modelo escolhe a próxima ação, o seu software executa uma **ferramenta** (busca, leitor de arquivos, consulta a banco de dados, e-mail), o modelo lê o resultado e decide de novo, até terminar ou ser interrompido.

O texto [Building effective agents](https://www.anthropic.com/research/building-effective-agents), da Anthropic, traça a linha útil: num **workflow (fluxo de trabalho)**, modelos e ferramentas seguem caminhos de código predefinidos; num **agente**, o modelo dirige dinamicamente o próprio processo e o uso de ferramentas. O mesmo texto recomenda a solução mais simples possível, o que pode significar nenhum sistema de agentes.

## A árvore de decisão

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| Situação | Use | Por quê |
| --- | --- | --- |
| As respostas precisam vir dos seus documentos | [RAG](@guide:rag) | Uma única busca costuma ser um passo fixo |
| Corrigir um bug, rodar os testes, repetir | Um agente de programação como o [Claude Code](@guide:claude-code) | Os testes conferem o resultado; você revisa as alterações |
| Classificar tickets numa tabela toda manhã | Workflow | Os passos nunca mudam |
| “Melhorar o nosso marketing” | Nenhum dos dois | Nada consegue conferir isso; reescreva o objetivo |

Para versões sem código do ramo 2, veja [automação para iniciantes](@guide:automation). Para casos práticos, veja [exemplos de agentes](@guide:ai-agents-examples).

## Veja as proteções funcionando

O ciclo abaixo é uma **simulação**: `scripted` faz o papel do modelo com uma lista fixa de chamadas de ferramenta, então você pode rodá-lo offline e nada é enviado a lugar nenhum. O assunto de verdade são as proteções: um limite de passos, um orçamento de tokens, aprovação para ferramentas que não são só de leitura e uma parada para chamadas repetidas. Os tamanhos em tokens são premissas: 3.000 na primeira chamada e mais 1.000 a cada passo.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

Na segunda execução, programamos o modelo para obedecer a uma instrução plantada numa página web. A etapa de aprovação barrou o e-mail sem precisar reconhecer o ataque. Na última execução, o orçamento disparou antes do limite de passos, e é por isso que você quer os dois.

Para torná-lo real, troque `scripted` por uma chamada ao modelo. Com o Claude, a [documentação de uso de ferramentas](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) mostra a ida e volta: o modelo devolve um bloco `tool_use`, o seu código executa a operação e envia de volta um `tool_result`.

## Se você for construir um

Escolha uma tarefa estreita, com um fim claro. Comece com ferramentas só de leitura. Declare o objetivo, as ferramentas permitidas, o que fazer na dúvida e quando perguntar. Registre cada chamada. Mantenha um pequeno conjunto de tarefas de teste e anote sucesso, custo e tipo de falha antes de trocar o modelo. Vários agentes somam custo e coordenação, então tente primeiro com um só.

## Para se aprofundar

**Crescimento de tokens, com as mesmas premissas.** E uma segunda conta: se cada passo dá certo de forma independente com probabilidade p, uma cadeia de n passos dá certo com p elevado a n. Passos reais não são independentes e agentes conseguem se recuperar de erros, então trate isso como intuição, não como previsão.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

Aqui, dobrar os passos de 10 para 20 mais do que triplica os tokens de entrada. O [prompt caching](@guide:caching) pode baratear o prefixo repetido; o guia de [tokens](@guide:tokens) explica como o uso é contado.

**De onde vem o padrão.** O [artigo do ReAct](https://arxiv.org/abs/2210.03629) estudou a alternância entre raciocínio e ações, que é o formato da maioria dos ciclos de agente hoje.

**Segurança.** Trate a saída das ferramentas como dado. O [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) observa que não está claro se existe prevenção infalível contra prompt injection e recomenda privilégio mínimo e aprovação humana para ações privilegiadas. Para conexões [MCP](@guide:mcp), a [especificação](https://modelcontextprotocol.io/specification) diz que os hosts devem obter o consentimento explícito do usuário antes de invocar qualquer ferramenta e devem tratar as descrições de ferramentas como não confiáveis, a menos que venham de um servidor confiável.

**Onde esta simulação é simples demais.** Ela confia nos *nomes* das ferramentas. Uma ferramenta “de leitura” que busca qualquer URL ainda pode vazar dados pelo endereço que solicita, então restrinja também os argumentos. E [instruções curtas e bem escritas](@guide:prompts) ajudam, mas não são uma barreira de segurança.

**Quando isto não se aplica:** Se os passos nunca mudam, você nunca precisou de um ciclo. Produtos de agente hospedados cuidam dos limites por você, mas confira a que eles têm acesso.

Use o checklist gratuito de projeto de agentes (@res:agents) antes de construir ou adotar um.

## Fontes

**Última conferência: 2026-12-04.**

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Perguntas frequentes

### Agente de IA é a mesma coisa que chatbot?

Não. Um chatbot responde. Um agente dá vários passos e usa ferramentas para agir. Alguns apps de chat incluem recursos de agente.

### Agentes são seguros com meus arquivos ou e-mail?

Só com limites que você controla: acesso mínimo, só leitura no começo, aprovação antes de enviar ou apagar.

### Preciso programar para usar um?

Não para produtos prontos. Construir o seu próprio costuma exigir código ou uma ferramenta visual de automação.

### O que é MCP?

O Model Context Protocol é um padrão aberto para conectar aplicações de IA a ferramentas e fontes de dados.
