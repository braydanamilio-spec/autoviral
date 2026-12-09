---
id: agents
title: ¿Necesitas un agente de IA? Un árbol de decisión
description: ¿Agente de IA, flujo de trabajo fijo o un simple prompt? Un árbol de decisión, un bucle con salvaguardas ejecutable, cálculos de tokens y fiabilidad.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Un bucle de agente ejecutable con un modelo sustituto guionizado que muestra cómo saltan la aprobación, el freno a llamadas repetidas y el presupuesto de tokens, además de los cálculos de crecimiento de tokens y fiabilidad por paso que ejecutamos.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: sistema de investigación multiagente|https://www.anthropic.com/research/multi-agent-research-system;;Documentación de Claude: uso de herramientas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;Especificación de MCP|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

El equipo de ingeniería de Anthropic informa de que, según sus datos, los agentes suelen usar unas 4 veces más tokens que las interacciones de chat, y los sistemas multiagente unas 15 veces más que los chats ([sistema de investigación multiagente](https://www.anthropic.com/research/multi-agent-research-system)). Eso forma parte del precio de la autonomía, y por eso la primera pregunta no debería ser «¿cómo construyo un agente?», sino «¿necesito uno?». Esta página te lleva de tu situación a una recomendación y después te deja ver cómo funcionan las salvaguardas de un agente pequeño.

## Primero: qué cuenta como agente

Un chatbot responde a un mensaje. Un **agente de IA** trabaja hacia un objetivo a lo largo de varios pasos: el modelo elige la siguiente acción, tu software ejecuta una **herramienta** (búsqueda, lector de archivos, consulta a una base de datos, correo), el modelo lee el resultado y vuelve a decidir, hasta que termina o se le detiene.

El artículo de Anthropic [Building effective agents](https://www.anthropic.com/research/building-effective-agents) traza la línea útil: en un **flujo de trabajo**, los modelos y las herramientas siguen rutas de código predefinidas; en un **agente**, el modelo dirige de forma dinámica su propio proceso y el uso de herramientas. El mismo artículo recomienda la solución más simple posible, que puede significar no usar ningún sistema agéntico.

## El árbol de decisión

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

| Situación | Usa | Por qué |
| --- | --- | --- |
| Las respuestas deben salir de tus documentos | [RAG](@guide:rag) | Una búsqueda suele ser un paso fijo |
| Corregir un error, ejecutar pruebas, repetir | Un agente de programación como [Claude Code](@guide:claude-code) | Las pruebas comprueban el resultado; tú revisas los cambios |
| Clasificar tickets en una tabla cada mañana | Flujo de trabajo | Los pasos nunca cambian |
| «Mejora nuestro marketing» | Ninguno | Nada puede comprobarlo; reformula el objetivo |

Para versiones sin código de la rama 2, consulta [automatización para principiantes](@guide:automation). Para casos resueltos, mira los [ejemplos de agentes de IA](@guide:ai-agents-examples).

## Mira cómo actúan las salvaguardas

El bucle de abajo es una **simulación**: `scripted` hace el papel del modelo con una lista fija de llamadas a herramientas, así que puedes ejecutarlo sin conexión y no se envía nada a ninguna parte. Lo importante son las salvaguardas: un tope de pasos, un presupuesto de tokens, aprobación para las herramientas que no son de solo lectura y un freno a las llamadas repetidas. Los tamaños en tokens son supuestos: 3000 para la primera llamada y 1000 más por paso.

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

En la segunda ejecución programamos el modelo para que obedeciera una instrucción plantada en una página web. La puerta de aprobación detuvo el correo sin necesidad de reconocer el ataque. En la última, el presupuesto saltó antes que el tope de pasos, y por eso conviene tener ambos.

Para hacerlo real, sustituye `scripted` por una llamada al modelo. Con Claude, la [documentación sobre uso de herramientas](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) muestra el viaje de ida y vuelta: el modelo devuelve un bloque `tool_use`, tu código ejecuta la operación y envía de vuelta un `tool_result`.

## Si vas a construir uno

Elige una sola tarea acotada con un final claro. Empieza con herramientas de solo lectura. Indica el objetivo, las herramientas permitidas, qué hacer ante la duda y cuándo preguntar. Registra cada llamada. Mantén un pequeño conjunto de tareas de prueba y anota el éxito, el coste y el tipo de fallo antes de cambiar de modelo. Varios agentes suman coste y coordinación, así que prueba primero con uno.

## Para ir más a fondo

**Crecimiento de tokens con los mismos supuestos.** Y un segundo cálculo: si cada paso sale bien de forma independiente con probabilidad p, una cadena de n pasos sale bien con p elevado a n. Los pasos reales no son independientes y los agentes pueden recuperarse de los errores, así que tómalo como intuición, no como pronóstico.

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

Duplicar los pasos de 10 a 20 multiplica aquí por más de tres los tokens de entrada. El [prompt caching](@guide:caching) puede abaratar el prefijo repetido; [tokens](@guide:tokens) explica cómo se cuenta el uso.

**De dónde viene el patrón.** El [artículo de ReAct](https://arxiv.org/abs/2210.03629) estudió cómo intercalar razonamiento y acciones, que es la forma de la mayoría de los bucles de agentes actuales.

**Seguridad.** Trata la salida de las herramientas como datos. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) señala que no está claro que exista una prevención infalible de la inyección de prompts, y aconseja el mínimo privilegio y la aprobación humana para las acciones privilegiadas. Para las conexiones [MCP](@guide:mcp), la [especificación](https://modelcontextprotocol.io/specification) dice que los hosts deben obtener el consentimiento explícito del usuario antes de invocar cualquier herramienta, y que deberían tratar las descripciones de las herramientas como no fiables salvo que procedan de un servidor de confianza.

**Dónde se queda corta esta simulación.** Confía en los *nombres* de las herramientas. Una herramienta «de lectura» que descarga cualquier URL puede filtrar datos a través de la dirección que solicita, así que limita también los argumentos. Y unas [instrucciones breves y claras](@guide:prompts) ayudan, pero no son una barrera de seguridad.

**Cuándo esto no se aplica:** Si los pasos nunca cambian, nunca necesitaste un bucle. Los productos de agentes alojados gestionan los límites por ti, pero comprueba a qué pueden acceder.

Usa la lista de verificación gratuita para diseñar agentes (@res:agents) antes de construir o adoptar uno.

### Fuentes

**Última verificación: 2026-12-04.**

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Documentación de Claude, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Especificación del Model Context Protocol](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Preguntas frecuentes

### ¿Un agente de IA es lo mismo que un chatbot?

No. Un chatbot responde. Un agente da varios pasos y usa herramientas para actuar. Algunas aplicaciones de chat incluyen funciones de agente.

### ¿Son seguros los agentes con mis archivos o mi correo?

Solo con límites que tú controles: acceso mínimo, primero solo lectura y aprobación antes de enviar o borrar.

### ¿Necesito programar para usar uno?

No con productos ya hechos. Construir el tuyo suele requerir código o una herramienta visual de automatización.

### ¿Qué es MCP?

El Model Context Protocol es un estándar abierto para conectar aplicaciones de IA con herramientas y fuentes de datos.
