---
id: function-calling
title: Function calling (uso de ferramentas) explicado em Python
description: O modelo não executa sua função: ele pede, seu código executa e devolve o resultado. Um loop de ferramentas em Python com checagens de segurança.
order: 208
category: agents-tools
tags: function calling|uso de ferramentas|agente de IA
tagkeys: function-calling|tool-use|ai-agent
flow: Descreva as ferramentas>O modelo pede uma chamada>Confira o pedido>Execute seu código>Devolva o resultado
glance: Quem executa o código=sua aplicação|Ligação entre chamada e resultado=um id de chamada|Obrigatório=checagens e limite de turnos
anchors: o que é function calling|uso de ferramentas em LLM|como funciona function calling|IA chamar uma função
sources: Claude: visão geral do uso de ferramentas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: definir ferramentas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: tratar chamadas de ferramentas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Intermediate
value: Um loop de ferramentas testado offline que trata chamadas paralelas, ferramentas desconhecidas, buscas com falha e ações de escrita recusadas, além de um mapa dos nomes de campos em três APIs.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function calling, também chamado de uso de ferramentas, permite que um modelo de linguagem **peça** ao seu programa para executar uma função. Não permite que o modelo a execute. Você descreve as funções, o modelo responde com um nome e argumentos, seu código decide se executa e você devolve o resultado para o modelo terminar a resposta.

Essa diferença importa. O modelo propõe; sua aplicação age, e sua aplicação é responsável pelo que acontece.

## A ida e volta em palavras simples

Imagine que um cliente pergunta a um bot de suporte onde está o pedido A100. O modelo nunca viu seu banco de dados. A troca acontece assim:

1. Seu app envia a pergunta junto com a descrição de uma ferramenta `get_order`.
2. O modelo responde, na prática, "chame `get_order` com `order_id` A100".
3. Seu código procura o pedido.
4. Seu app envia uma nova requisição com as mensagens anteriores e o resultado.
5. O modelo escreve a resposta ou pede outra ferramenta.

Os passos 2 a 4 podem se repetir. Um loop que continua até o modelo parar de pedir é o núcleo da maioria dos [agentes de IA](@guide:agents).

Isso é diferente de [saída JSON estruturada](@guide:structured-output). A saída estruturada molda a **resposta** que você recebe. Function calling é um **pedido de ação** no meio de uma conversa.

## O que contém a definição de uma ferramenta

Uma definição tem três partes: um nome, uma descrição e um esquema para os parâmetros. Na API do Claude, são `name`, `description` e `input_schema`, e a [documentação](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) afirma que descrições detalhadas são, de longe, o fator mais importante no desempenho das ferramentas.

Uma descrição fraca diz "Obtém um pedido". Uma útil diz o que a ferramenta retorna, quando usá-la, quando não usar e como é cada argumento. Por exemplo:

```text
get_order: Consulta um pedido pelo seu id (uma letra seguida de dígitos).
Retorna o status e a cidade de destino. Use quando o usuário perguntar sobre
um pedido específico. Não busca por nome de cliente e não altera nada.
```

Coloque as regras de comportamento do assistente inteiro no prompt de sistema, e as regras sobre uma função na descrição dessa função.

## A mesma ideia, três conjuntos de nomes

Estes nomes foram lidos nas páginas oficiais em 2026-12-05. Confira a página antes de copiá-los.

| | [API do Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [API do Gemini](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| O modelo pede | bloco `tool_use` | item `function_call` | etapa `function_call` |
| Argumentos | objeto `input` | `arguments`, uma string JSON a ser interpretada | `arguments` |
| Identificador da chamada | `id` | `call_id` | `id` |
| Você responde | `tool_result` com `tool_use_id` | `function_call_output` com `call_id` | `function_result` com `call_id` |

Na API do Claude, uma resposta que quer uma ferramenta de cliente tem `stop_reason: "tool_use"`. Os resultados vão em uma mensagem `user` que vem imediatamente depois da mensagem do assistente, com um resultado para cada chamada e os blocos de resultado colocados antes de qualquer texto.

O Claude também oferece **ferramentas de servidor**, como busca na web, que rodam do lado da Anthropic. Este artigo é sobre ferramentas que rodam no seu código.

## Um loop de ferramentas que você pode executar

O script usa apenas a biblioteca padrão do Python, sem chave e sem rede. Um substituto roteirizado faz o papel do modelo e usa blocos no estilo do Claude. Ele pede duas consultas de uma vez, depois um cancelamento e, por fim, uma ferramenta que não existe.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

Salve como `tool_loop.py` e execute `python3 tool_loop.py`. Nossa execução em 2026-12-05 imprimiu:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Leia a saída linha por linha:

- `t1` funcionou, então os dados voltam como um resultado normal.
- `t2` falhou. O loop não quebra; ele devolve o motivo com `is_error`, para que um modelo possa se corrigir ou avisar o usuário.
- `t3` alteraria dados, e a função `approve` disse não. Nada foi cancelado, o que o `assert` final verifica.
- `t4` não está na lista. Só nomes que você registrou podem rodar.

Isso testa o loop e suas proteções, não o julgamento de modelo algum. Para usar uma API real, troque o `lambda` por uma função que envie `messages` e suas definições de ferramentas e retorne o `content` e o `stop_reason` da resposta. O exemplo lê o primeiro bloco como texto final e só trata `LookupError`; o código real deve procurar blocos de texto, tratar outros motivos de parada e capturar os erros que suas funções realmente podem lançar.

## Regras antes de deixar isso tocar em algo real

O esquema diz ao modelo o que enviar. Seu código ainda precisa conferir.

- **Lista de nomes permitidos.** Procure a função em um dicionário. Nunca passe uma string escolhida pelo modelo para `eval`, `getattr` em um módulo ou um shell.
- **Valide os argumentos.** Confira tipos, faixas e propriedade. Um id de pedido bem formado pode pertencer a outro cliente.
- **Pegue a identidade da sessão, não do modelo.** O id do usuário deve vir do seu sistema de login, nunca de um argumento de ferramenta.
- **Controle as escritas.** Apagar, pagar e enviar precisam de confirmação humana ou de uma regra fixa no código.
- **Limite os turnos.** O exemplo para depois de cinco. Sem um limite, um loop confuso continua gastando.
- **Mantenha os resultados pequenos.** Retorne os campos de que o modelo precisa, não a linha inteira do banco.

Resultados de ferramentas muitas vezes carregam texto de fora, como e-mails ou páginas web. A orientação da Anthropic é tratar esse conteúdo como não confiável, porque pode conter instruções direcionadas ao modelo. Leia sobre [defesa contra prompt injection](@guide:prompt-injection) antes de ligar uma ferramenta que lê texto de outras pessoas a uma ferramenta que pode agir.

Para uma versão imprimível das perguntas de projeto, veja o [checklist de desenho de agentes](@res:agents).

## Quando você não deve usar

Se seu programa já sabe qual função chamar, chame. Um passo fixo como "busque o pedido e depois resuma" não precisa de decisão do modelo: faça a consulta você mesmo e coloque o resultado no prompt. É mais barato de testar e tem menos formas de falhar.

O uso de ferramentas se justifica quando a escolha depende do que a pessoa escreveu. Se quiser compartilhar as mesmas ferramentas entre várias aplicações de IA, veja o [MCP](@guide:mcp), um protocolo para expô-las.

## Para se aprofundar

**Definições custam tokens.** Nomes, descrições e esquemas são enviados como entrada, assim como os blocos de chamada e resultado. Veja [o que são tokens](@guide:tokens) e use o [estimador de custo de agentes](/pt/apps/agent-cost-estimator/) para ver como cresce um loop que reenvia o histórico.

**Ferramentas demais prejudicam a seleção.** A OpenAI sugere, como diretriz flexível, manter menos de 20 funções disponíveis no início de um turno. A página do Gemini diz que a precisão da seleção cai à medida que os candidatos aumentam. Una as quase duplicadas e carregue ferramentas raras só quando necessário.

**Esquemas estritos.** Claude e OpenAI oferecem `strict: true`. Na OpenAI, o modo estrito exige `additionalProperties: false` em cada objeto e todas as propriedades listadas em `required`; um valor opcional é expresso permitindo `null`. O modo estrito restringe o formato, não se os valores fazem sentido. Se os argumentos chegarem como uma string quebrada enquanto você depura à mão, o [corretor de JSON](/pt/apps/llm-json-fixer/) pode ajudar a ver por quê.

**Controlar a escolha.** Cada API tem uma configuração `tool_choice`: automática, forçada ou nenhuma, com grafias diferentes. A Anthropic documenta que alguns modelos rejeitam o uso forçado de ferramentas, então verifique antes de depender disso.

**Chamadas paralelas.** Uma única resposta pode conter várias chamadas. Trate todas. Rode as leituras juntas se quiser, mas pense na ordem antes de rodar escritas em paralelo.

**Novas tentativas.** A API do modelo pode recusar uma requisição no meio de um loop. Repita a requisição à API, não as ferramentas que já rodaram, e veja [como lidar com limites 429](@guide:rate-limit-429). Para ferramentas de escrita, registre quais ids de chamada você já executou, para que um reinício não os repita.

**Meça.** Mantenha uma lista de perguntas com a ferramenta e os argumentos esperados, incluindo perguntas em que nenhuma ferramenta deve ser chamada. Rode de novo após qualquer mudança em descrições ou modelos, como em [avaliação de LLM para iniciantes](@guide:llm-eval).

## Perguntas frequentes

### O modelo executa meu código?

Não nas ferramentas que você define. Ele devolve um pedido e sua aplicação o executa. As ferramentas de servidor oferecidas por um fornecedor são a exceção: rodam na infraestrutura do fornecedor.

### Function calling é o mesmo que um agente?

Não. Uma chamada e uma resposta é function calling. Um agente costuma repetir o loop, escolhendo o próximo passo com base em resultados anteriores até atingir um objetivo ou um limite.

### O que devo retornar quando uma ferramenta falha?

Retorne um erro curto e específico, como qual id não foi encontrado. Na API do Claude, defina `is_error` como true. Não inclua stack traces nem segredos.

### Por que a API rejeita meu resultado de ferramenta?

Na API do Claude, causas comuns são a falta de resultado para uma das chamadas, outra mensagem colocada entre a chamada e o resultado ou texto antes dos blocos de resultado.

### O modelo pode inventar valores de argumentos?

Sim. A Anthropic observa que, quando um valor obrigatório falta no pedido, um modelo pode inferi-lo. Valide e pergunte ao usuário quando for importante.
