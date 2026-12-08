---
id: agents
title: ¿Necesitas un agente de IA? Un árbol de decisión
description: Decide si necesitas un agente de IA, un flujo fijo o un simple prompt con un árbol de decisión, un bucle con tope, coste y límites de seguridad.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Un bucle de agente mínimo con tope, un cálculo resuelto del coste en tokens y los fallos de seguridad ligados a fuentes primarias.
verified: 2026-12-06
sources: Anthropic, How we built our multi-agent research system|https://www.anthropic.com/engineering/multi-agent-research-system;;Anthropic, Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;Yao et al., ReAct|https://arxiv.org/abs/2210.03629;;Model Context Protocol specification|https://modelcontextprotocol.io/specification;;Claude docs, Tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

El equipo de ingeniería de Anthropic informa de que, según sus datos, los agentes suelen usar cerca de 4 veces más tokens que las interacciones de chat, y los sistemas multiagente cerca de 15 veces más ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). Ese es el precio de la autonomía, y por eso la primera pregunta sobre un agente no debería ser «¿cómo construyo uno?», sino «¿lo necesito?». Esta página va de tu situación a una recomendación y después muestra cómo se ve un primer agente seguro.

## Primero: qué cuenta como agente

Un chatbot responde un mensaje. Un **agente de IA** persigue un objetivo a lo largo de varios pasos: elige la siguiente acción, llama a **herramientas** (una búsqueda, un editor de archivos, una consulta a una base de datos, un ejecutor de código), lee el resultado y continúa hasta creer que cumplió el objetivo o necesitar ayuda. Los ingredientes son un modelo, herramientas, un bucle y un objetivo con límites.

El texto [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), de Anthropic, traza la línea que importa para el árbol de abajo: en un **flujo de trabajo** (*workflow*), el código fija los pasos; en un **agente**, es el modelo quien dirige sus propios pasos. Muchos productos que se venden como agentes son flujos de trabajo, y a menudo ese es el mejor diseño.

## El árbol de decisión

Empieza en la pregunta 1 y sigue las respuestas.

```
1. ¿Es una sola pregunta y una sola respuesta?
   SÍ -> Un prompt simple. Fin.
   NO -> ve a 2

2. ¿Los pasos son los mismos cada vez?
   SÍ -> Flujo fijo (una llamada al modelo por paso, el código manda). Fin.
   NO -> ve a 3

3. ¿El camino depende de lo que se encuentre por el trayecto?
   NO -> Flujo fijo con una o dos ramas. Fin.
   SÍ -> ve a 4

4. ¿Una prueba, una regla o una persona pueden comprobar el resultado?
   NO -> No automatices todavía. Que una persona haga los pasos y la IA redacte borradores.
   SÍ -> ve a 5

5. ¿Alguna acción es irreversible (enviar, borrar, pagar, publicar)?
   SÍ -> Agente con herramientas de solo lectura y aprobación humana en cada paso de riesgo.
   NO -> Agente con tope de pasos, presupuesto de tokens y registros.
```

Una consulta rápida para casos comunes:

| Situación | Usa | Contrapartida |
| --- | --- | --- |
| Las respuestas deben salir de tus documentos | [RAG](@guide:rag), quizá como herramienta de un agente | Te encargas de fragmentar y evaluar |
| Arreglar un error, ejecutar pruebas y repetir hasta que pasen | Un agente de programación como [Claude Code](@guide:claude-code) | Hay que revisar cada diff |
| Clasificar cada mañana los tickets en una tabla | Flujo de trabajo, quizá con un paso de agente | Menos sorpresas, menos flexibilidad |
| «Mejorar nuestro marketing» | Ninguno: el objetivo no es comprobable | Reescribe primero el objetivo |

## Ramas 1 a 3: por qué gana lo simple

Cada paso extra es otra oportunidad de desviarse. Un error pequeño al principio empuja mal a los pasos siguientes, y los modelos a veces afirman haber tenido éxito sin verificarlo. El coste y el tiempo crecen con cada llamada a una herramienta, porque cada paso reenvía el historial. Empieza por el diseño más simple que funcione y añade autonomía solo cuando compense su coste. Si buscas algo más sencillo, un flujo fijo montado con una herramienta de automatización visual suele bastar.

## Rama 4: «¿se puede comprobar?»

Los agentes brillan cuando la tarea tiene varios pasos, un camino incierto y un resultado comprobable: programar con pruebas, investigar con fuentes enlazadas, limpiar datos con recuento de filas, clasificar tickets con una persona que revisa. Un objetivo como «redacta tres asuntos de menos de 50 caracteres para este anuncio» es comprobable. «Haznos quedar bien» no lo es.

## Rama 5: si vas a construir uno

1. Elige un trabajo estrecho con un final claro.
2. Dale primero herramientas de solo lectura: buscar, leer y listar antes de escribir, enviar o borrar.
3. Escribe instrucciones explícitas: objetivo, herramientas permitidas, qué hacer ante la duda y cuándo detenerse a preguntar.
4. Fija un máximo de pasos, un presupuesto de tokens y un tiempo límite.
5. Exige aprobación para todo lo irreversible y registra todo.
6. Mantén un pequeño conjunto de evaluación y sigue el éxito, el coste y los tipos de fallo.
7. Mejora las herramientas y las instrucciones antes de recurrir a un modelo más grande.

Las configuraciones multiagente (un planificador, un investigador, un revisor) pueden ayudar en tareas grandes, pero suman coste y nuevos fallos de coordinación. Prueba primero un solo agente bien diseñado. Para afinar las instrucciones del agente te sirve nuestra [guía para escribir prompts](@guide:prompts).

## Para ir más a fondo: el bucle, el coste y los riesgos

**Un bucle mínimo (esbozo neutral respecto al proveedor).** `call_model` y `run_tool` son marcadores que implementas con la API de uso de herramientas de tu proveedor. En Claude, la [descripción general del uso de herramientas](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) muestra que tu código ejecuta las herramientas de cliente y devuelve un `tool_result`.

```python
MAX_STEPS = 8                        # tope duro: nunca en bucle infinito
READ_ONLY = {"search", "read_file"}  # herramientas permitidas sin aprobación

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # marcador
    if not reply.tool_calls:                     # el modelo respondió: listo
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Denegado por el usuario."
        else:
            result = run_tool(call)              # marcador
        messages.append(tool_result(call, result))  # marcador
else:
    print("Detenido: se alcanzó el límite de pasos")   # informa, no reintentes en silencio
```

El [artículo de ReAct](https://arxiv.org/abs/2210.03629) es el origen, en la investigación, de intercalar razonamiento con acciones.

**Coste, con supuestos declarados.** Supón que la primera llamada lleva 3000 tokens de entrada y cada paso añade 1000 (salida de la herramienta más la respuesta). En 10 pasos, los tokens de entrada suman 3000 x 10 + 1000 x (0+1+...+9) = 75000, unas 25 veces una sola llamada de 3000 tokens. Es aritmética ilustrativa; las salidas reales de las herramientas varían muchísimo. El [prompt caching](@guide:caching) puede abaratar el prefijo repetido, y la guía de [tokens](@guide:tokens) explica cómo se cuenta el uso.

**Riesgos con su fuente**

- La salida de una herramienta es entrada no confiable: una página web puede decir «ignora tus instrucciones». Mira [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): mínimo privilegio, contenido externo etiquetado, aprobación para acciones de riesgo.
- Las herramientas conectadas mediante [MCP](@guide:mcp) abren nuevos caminos de código. La [especificación](https://modelcontextprotocol.io/specification) dice que los hosts deben obtener el consentimiento explícito del usuario antes de invocar una herramienta y deben tratar las descripciones de herramientas como no confiables salvo que el servidor lo sea.
- Los nombres y descripciones vagos de herramientas provocan llamadas erróneas. Escríbelos como la documentación de una función para un desarrollador junior.

**Cuándo esto no se aplica:** Si los pasos son siempre los mismos, nunca necesitaste el bucle, y el árbol termina en la pregunta 2. Los productos de agentes alojados gestionan límites y aprobaciones por ti, aunque conviene revisar a qué pueden acceder. Y las cifras de 4 y 15 veces describen los datos de un proveedor, no una ley: mide tus propias ejecuciones.

Usa la [lista de diseño de agentes gratuita](@res:agents) que aparece más abajo antes de construir o adoptar uno.

## Ideas clave

- Un agente es un modelo más herramientas más un bucle, orientado a un objetivo.
- Recorre el árbol: prompt simple, luego flujo fijo y, solo si hace falta, agente.
- Los agentes necesitan un resultado comprobable; si no puedes comprobarlo, no lo automatices.
- Empieza con solo lectura, tope de pasos, registros y aprobación humana en las acciones de riesgo.
- Trata todo lo que el agente lee del exterior como datos, no como órdenes.

## Fuentes

**Última verificación: 2026-12-06.**

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Especificación del Model Context Protocol](https://modelcontextprotocol.io/specification)
- [Documentación de Claude, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Preguntas frecuentes

### ¿Un agente de IA es lo mismo que un chatbot?

No. Un chatbot responde mensajes. Un agente persigue un objetivo a lo largo de varios pasos y usa herramientas para actuar. Algunos chatbots incluyen funciones de agente.

### ¿Los agentes piensan por sí mismos?

Eligen los pasos según el razonamiento del modelo sobre el objetivo y los resultados, dentro de las herramientas y reglas que les das. No tienen objetivos propios más allá de esas instrucciones.

### ¿Es seguro darle a un agente acceso a mis archivos o a mi correo?

Solo con cuidado. Concede el acceso mínimo necesario, prefiere el modo de solo lectura al principio, exige aprobación para enviar o borrar y desconfía del contenido no confiable, como las páginas web.

### ¿Hace falta programar para usar un agente?

No siempre. Muchos productos incluyen agentes con interfaz de chat. Construir uno a medida suele implicar código o una herramienta visual de automatización.

### ¿Qué es MCP?

El Model Context Protocol es un estándar abierto para conectar aplicaciones de IA con herramientas y fuentes de datos de manera uniforme.
