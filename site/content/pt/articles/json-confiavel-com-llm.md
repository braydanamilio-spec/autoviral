---
id: structured-output
title: Como obter JSON confiável de um LLM
description: Use saída estruturada com esquema e valide no código. Um validador em Python executável com novas tentativas e as falhas a tratar.
order: 204
category: prompting
tags: saída estruturada|JSON|prompts
tagkeys: structured-output|json|prompting
flow: Defina um esquema>Use saída estruturada>Confira o motivo de parada>Valide no código>Tente de novo com o erro
glance: Melhor opção=esquema imposto pela API|Ainda necessário=checagens no seu código|Fique de olho=recusas e cortes
anchors: saída estruturada de LLM|obter JSON de um LLM|JSON schema LLM|fazer a IA retornar JSON
sources: Claude: saídas estruturadas|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: saídas estruturadas|https://developers.openai.com/api/docs/guides/structured-outputs;;API do Gemini: saída estruturada|https://aistudio.google.com/docs/structured-output;;Python: módulo json|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Intermediário
value: Um validador com a biblioteca padrão e um laço de novas tentativas, testados, que rejeitam entradas que o Python aceita por padrão, mais uma tabela de sintoma e correção.
format: troubleshooting
opening: answer-first
date: 2027-01-07
publish_at: 2027-01-07T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para obter JSON confiável de um LLM, faça três coisas. Primeiro, use o recurso de **saída estruturada** do seu provedor com um JSON Schema, não apenas a frase "responda em JSON". Segundo, verifique por que a resposta parou. Terceiro, **valide o resultado no seu próprio código** e tente de novo um número limitado de vezes, devolvendo o erro exato. Um esquema fixa o formato da resposta. Ele não prova que os valores estão certos.

## Por que "por favor, retorne JSON" quebra

Um prompt é um pedido, não uma restrição. A resposta pode parecer boa numa janela de chat e ainda assim derrubar seu parser. Sintomas e correções típicos:

| Sintoma | Causa provável | Correção |
| --- | --- | --- |
| Texto antes do JSON | O modelo está sendo conversador | Saída estruturada; senão, rejeite e tente de novo |
| JSON dentro de um bloco de código | Hábito de formatação de chat | Remova um único bloco externo, nada mais |
| Termina no meio | Limite de tokens de saída | Confira o motivo de parada e aumente o limite |
| Número chega como string | O tipo nunca foi especificado | Coloque os tipos no esquema e verifique-os |
| Categoria inventada | Campo aberto | Use `enum` |
| Formato válido, valor errado | O modelo chutou | Regras de negócio, revisão humana |

As primeiras linhas são problemas de formato. A última é um problema de [alucinação](@guide:hallucination), e nenhum parser resolve.

## Três níveis de controle

**Nível 1: só prompt.** Descreva os campos, dê um exemplo e diga para retornar apenas o objeto. Funciona em qualquer lugar, inclusive num app de chat, mas não garante nada. [Escrever prompts mais claros](@guide:prompts) ajuda, e o [criador de prompts](/pt/apps/prompt-builder/) é um lugar para redigir a instrução.

**Nível 2: modo JSON.** Algumas APIs oferecem um modo que produz JSON válido sem impor o seu esquema. O [guia da OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) traça essa linha: tanto o modo JSON quanto o Structured Outputs geram JSON válido, mas só o segundo segue o seu esquema, e ele recomenda usar Structured Outputs sempre que possível.

**Nível 3: saída restrita por esquema.** Você envia um JSON Schema junto com a requisição. É a opção padrão a escolher.

## Como cada provedor chama isso

Os nomes abaixo foram lidos em páginas oficiais em 2026-12-05. Eles mudam, então abra a página antes de copiar.

| Provedor | Onde vai o esquema | Vale saber |
| --- | --- | --- |
| [API do Claude](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, tipo `json_schema` | Objetos precisam de `additionalProperties: false`; limites numéricos e de comprimento de string não são aceitos no esquema bruto |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, tipo `json_schema`, `strict: true` | Recusas e respostas incompletas precisam ser tratadas à parte |
| [API do Gemini](https://aistudio.google.com/docs/structured-output) | `response_format` com `mime_type: application/json` e `schema` | Apenas um subconjunto do JSON Schema; algumas palavras-chave não são impostas |

Cada um aceita um **subconjunto** do JSON Schema, e os subconjuntos diferem. Na API do Claude, os auxiliares do SDK podem remover do que é enviado as restrições não suportadas e ainda assim validar as originais; com um esquema bruto, um recurso não suportado retorna erro 400.

Se o modelo deve chamar a sua função em vez de responder a você, use chamada de ferramentas. Esse é o caso comum em montagens com [agentes de IA](@guide:agents) e [MCP](@guide:mcp).

## Projete um esquema que o modelo consiga preencher

- Dê aos campos o nome do que significam: `delivery_date`, não `d1`.
- Use `enum` para escolhas fechadas. Adicione um valor `other` ou `unknown` para o modelo não ser forçado a mentir.
- Permita `null` para informações que podem não estar na entrada.
- Mantenha pouco aninhamento. A página do Gemini avisa que esquemas muito grandes ou muito aninhados podem ser rejeitados.
- Adicione texto em `description` onde um campo for ambíguo.

Coloque as regras da tarefa no seu prompt de sistema e o formato no esquema. Não mantenha duas descrições diferentes dos mesmos campos.

## Valide e tente de novo (executável)

Este script precisa apenas do Python 3.9 ou mais recente. Não usa rede nem chave. Um modelo falso devolve três respostas fixas: uma com conversa fiada, uma com tipo errado e uma cercada por bloco de código, mas correta.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Salve como `check_json.py` e rode `python3 check_json.py`. A saída da nossa execução em 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Isso testa o validador e o laço, não um modelo. Para usar de verdade, troque a lambda por uma função que chame o seu provedor e retorne `(text, stop_reason)`. As strings de motivo `refusal` e `max_tokens` são as que o Claude usa; mapeie para elas os valores de outros provedores.

Numa resposta cortada, tentar de novo com o mesmo limite provavelmente vai falhar outra vez. Aumente o limite de saída dentro da sua função `ask`. Veja [o que são tokens](@guide:tokens) para entender como os limites são contados.

## Armadilhas que sobrevivem a um esquema

**Recusas e truncamento.** A [página da Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) diz que uma recusa retorna status 200 com `stop_reason: "refusal"`, e o texto pode não seguir o esquema. Uma parada por `max_tokens` pode deixá-lo incompleto. A OpenAI descreve um campo `refusal` e um status `incomplete`.

**Maiúsculas em enum.** A mesma página do Claude diz que a capitalização das strings de `enum` e `const` não é garantida. Nesse caso, compare sem diferenciar maiúsculas e depois converta para o seu valor canônico. O exemplo acima é rigoroso de propósito.

**O Python é permissivo.** Segundo a [documentação do módulo json](https://docs.python.org/3/library/json.html), `json.loads` aceita `NaN` e `Infinity` e mantém só o último valor de uma chave repetida. Os dois ganchos do script rejeitam ambos. Um literal enorme como `1e999` ainda é convertido em infinito, e um inteiro de 400 dígitos é aceito mas é grande demais para virar float, daí o limite superior em `price` (defina o seu).

**`True` é um inteiro no Python.** `isinstance(True, int)` é verdadeiro, por isso o script usa `type(...) is int`.

**Entrada não confiável.** Um JSON válido extraído de um e-mail ainda pode carregar valores de um atacante. Leia sobre [defesa contra prompt injection](@guide:prompt-injection) antes de agir sobre ele automaticamente.

## Quando este conselho não serve

Se é uma pessoa que lê a resposta, texto simples costuma ser melhor. Se a saída é um texto longo, colocar tudo numa única string JSON aumenta o risco de escape e agrega pouco. E se uma regra ou expressão regular consegue extrair o campo com exatidão, talvez você nem precise de um modelo.

## Para ir além

A decodificação restrita limita quais tokens o modelo pode produzir para que a saída caiba numa gramática construída a partir do seu esquema. A Anthropic documenta consequências para as quais vale se preparar: o primeiro uso de um esquema adiciona latência de compilação, as gramáticas compiladas ficam em cache por 24 horas desde o último uso e esquemas complexos podem ser rejeitados com erro 400. Campos opcionais e tipos de união aumentam a complexidade.

A ordem também pode importar. Na API do Claude, as propriedades obrigatórias são emitidas primeiro e depois as opcionais. Não dependa da ordem das chaves no seu parser.

O próprio esquema JSON pode ser armazenado em cache separadamente das suas mensagens, então não coloque dados pessoais ou secretos em nomes de propriedades nem em valores de enum.

Por fim, meça nos seus próprios dados. Mantenha um arquivo de entradas reais com as saídas esperadas, rode-o a cada mudança de prompt, esquema ou modelo e conte dois números separadamente: respostas que não passam na validação e respostas que passam, mas estão erradas.

## Perguntas frequentes

### A saída estruturada garante respostas corretas?

Não. Ela restringe o formato. A documentação do Gemini também aconselha validar sempre os valores na sua aplicação.

### Consigo JSON de um app de chat sem API?

Você pode pedir com uma lista de campos e um exemplo. Trate o resultado como não verificado e passe-o por um parser antes de usar.

### Meu código deve consertar JSON quebrado automaticamente?

Com cuidado. Remover um bloco de código externo é de baixo risco. Adivinhar colchetes que faltam pode transformar uma resposta truncada em dados errados que parecem completos. Prefira tentar de novo.

### Quantas tentativas devo permitir?

Escolha um número fixo pequeno; o exemplo usa três. Se continuar falhando, registre a entrada e envie a uma pessoa, porque o esquema ou o prompt provavelmente precisam de ajuste.
