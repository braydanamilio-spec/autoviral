# Agentes de IA: qué son y cómo funcionan, explicado fácil

> Qué son los agentes de IA, cómo funciona el bucle de herramientas, dónde ayudan, dónde fallan y cómo empezar con seguridad con un primer agente.

"Agente de IA" es uno de los términos más manoseados de la tecnología actual. Los proveedores lo aplican a todo, desde un chatbot con un nombre vistoso hasta software capaz de navegar por la web, editar archivos y ejecutar programas. Esta guía sobre los **agentes de IA** despeja el ruido con una definición práctica, una imagen clara de cómo funcionan, una mirada honesta a sus límites y una manera segura de empezar.

## Una definición práctica

Un chatbot responde a un mensaje. Un **agente de IA** persigue un objetivo a lo largo de varios pasos. Decide qué hacer a continuación, usa **herramientas** para actuar sobre el mundo, observa los resultados y continúa hasta que cree haber cumplido el objetivo o necesita ayuda.

Los ingredientes clave:

1. **Un modelo** que razona y decide, como un modelo de lenguaje grande.
2. **Herramientas** que el modelo puede invocar: búsqueda web, una calculadora, una consulta a una base de datos, un editor de archivos, un ejecutor de código, una función para redactar correos.
3. **Un bucle** que devuelve los resultados de las herramientas al modelo para que elija el siguiente paso.
4. **Un objetivo e instrucciones** que definen cómo se ve el éxito y qué está fuera de los límites.

No ocurre nada místico. La guía de ingeniería de Anthropic sobre el tema, muy leída ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)), traza una línea útil entre los **flujos de trabajo** (*workflows*), donde el código fija los pasos, y los **agentes**, donde el modelo dirige sus propios pasos. Muchos productos reales son flujos de trabajo, y con frecuencia esa es la mejor opción.

## El bucle del agente

```
objetivo -> el modelo piensa -> elige una herramienta -> la herramienta se ejecuta -> se devuelve el resultado
              ^                                                                          |
              +------------------------ se repite hasta terminar -----------------------+
```

Un ejemplo concreto: le pides a un agente: "Encuentra los tres cartuchos de impresora más baratos compatibles con el modelo X y ponlos en una hoja de cálculo".

1. El modelo decide buscar en la web.
2. Lee los resultados y decide que necesita una página de compatibilidad.
3. Abre la página, extrae los números de pieza y busca precios.
4. Llama a una herramienta de hojas de cálculo para escribir filas.
5. Revisa su trabajo y te informa con las fuentes.

En cada paso el modelo ve todo el historial, por eso los agentes consumen muchos [tokens](https://aistepguide.com/es/guides/que-son-los-tokens-en-ia/) y requieren una [gestión cuidadosa del contexto](https://aistepguide.com/es/guides/ventana-de-contexto-ia/).

## Cómo funcionan las herramientas

Una herramienta es una función que el modelo puede solicitar. La describes con un nombre, una descripción breve y las entradas que acepta. El modelo no ejecuta la herramienta por sí mismo. Produce una solicitud estructurada, tu software ejecuta la herramienta y el resultado vuelve al modelo como texto. El buen diseño de las herramientas es una parte importante de la calidad del agente: nombres claros, descripciones claras, acciones pequeñas y enfocadas, y mensajes de error útiles.

Muchas herramientas pueden conectarse mediante estándares abiertos como el [**Model Context Protocol (MCP)**](https://modelcontextprotocol.io/specification) (te lo contamos en la [guía de MCP](https://aistepguide.com/es/guides/que-es-mcp/)), que define una forma común de que las aplicaciones de IA se comuniquen con herramientas y fuentes de datos externas. No necesitas conocer los detalles para beneficiarte de las herramientas que lo admiten.

## Dónde ayudan los agentes

Los agentes brillan cuando una tarea es **de varios pasos, de camino incierto y comprobable**:

- Tareas de programación: leer el código fuente, hacer un cambio, ejecutar pruebas y corregir fallos.
- Investigación: reunir fuentes, compararlas y redactar un resumen con enlaces.
- Tareas con datos: limpiar archivos, combinar hojas y generar informes.
- Operaciones: clasificar tickets y redactar respuestas para que las apruebe una persona.

Funcionan mejor cuando el resultado puede verificarse mediante pruebas, reglas o un revisor humano.

## Dónde les cuesta a los agentes

- **Errores que se acumulan.** Un pequeño fallo al principio puede desviar los pasos posteriores. Las cadenas más largas ofrecen más oportunidades de perder el rumbo.
- **Costo y tiempo.** Muchos pasos y llamadas a herramientas significan muchos tokens y resultados más lentos que una única respuesta.
- **Exceso de confianza.** Los modelos pueden afirmar que tuvieron éxito sin verificarlo bien.
- **Objetivos poco claros.** "Mejora nuestro marketing" no es una tarea que un agente pueda terminar. "Redacta tres asuntos de correo de menos de 50 caracteres para este anuncio" sí lo es.
- **Acciones de riesgo.** Borrar datos, enviar mensajes o gastar dinero no debería ocurrir sin aprobación.
- **Inyección de prompts (*prompt injection*).** Si un agente lee páginas web o correos, el texto oculto en ellos puede intentar darle nuevas instrucciones. Trata el contenido externo como datos, no como órdenes, y limita lo que el agente puede hacer.

## ¿Flujo de trabajo o agente? Una guía de decisión sencilla

| Situación | Qué usar |
| --- | --- |
| Los pasos son siempre los mismos | Un flujo de trabajo fijo, posiblemente con una llamada al modelo por paso |
| Los pasos dependen de lo que se va encontrando | Un agente |
| Una pregunta, una respuesta | Un prompt sencillo, sin agente |
| Las respuestas deben salir de tus documentos | [RAG](https://aistepguide.com/es/guides/rag-ia-para-principiantes/), posiblemente como herramienta de un agente |
| Acciones de alto riesgo | Aprobación humana en cada paso arriesgado |

Empieza con el diseño más simple que funcione. Añade autonomía solo cuando justifique su costo.

## Cómo diseñar un primer agente seguro

1. **Elige un trabajo acotado** con un final claro: "resumir cada mañana en una tabla los tickets de soporte nuevos".
2. **Dale primero herramientas de solo lectura.** Buscar, leer y listar antes que escribir, enviar o borrar.
3. **Escribe instrucciones explícitas**: el objetivo, las herramientas permitidas, qué hacer ante la duda y cuándo detenerse a preguntar a una persona.
4. **Fija límites**: un número máximo de pasos, un presupuesto de tokens y un tiempo límite.
5. **Exige aprobación** para todo lo irreversible.
6. **Registra todo** para poder revisar qué hizo el agente y por qué.
7. **Prueba con ejemplos reales** y conserva un pequeño conjunto de evaluación. Sigue el éxito, el costo y los tipos de fallo.
8. **Mejora las herramientas y las instrucciones** antes de recurrir a un modelo más grande.

## Sistemas multiagente

Algunos sistemas usan varios agentes, por ejemplo uno que planifica, otro que investiga y otro que revisa. Esto puede ayudar en tareas grandes, pero añade costo y complejidad, y los errores de coordinación se convierten en nuevos puntos de fallo. Prueba primero con un solo agente bien diseñado.

## Ejemplos cotidianos que quizá ya uses

Los asistentes de programación que editan archivos y ejecutan pruebas, los modos de investigación de las aplicaciones de chat que navegan y compilan informes, y las herramientas de automatización que llaman a modelos dentro de sus flujos se parecen todos a agentes. Si quieres probar un agente de programación en la práctica, consulta nuestra [guía de Claude Code para principiantes](https://aistepguide.com/es/guides/claude-code-para-principiantes/).

## Para ir más a fondo: bucles, costo y seguridad

Esta guía es el mapa de conceptos.

**Un bucle mínimo (esbozo neutral respecto al proveedor).** `call_model` y `run_tool` son marcadores que implementas con la API de uso de herramientas de tu proveedor (revisa la documentación vigente; en el caso de Claude, la [descripción general del uso de herramientas](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) muestra que tu código ejecuta las herramientas de cliente y devuelve un `tool_result`).

```python
MAX_STEPS = 8                      # tope duro: nunca des vueltas sin fin
READ_ONLY = {"search", "read_file"}  # herramientas permitidas sin aprobación

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # marcador
    if not reply.tool_calls:                     # el modelo respondió: fin
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Denegado por el usuario."
        else:
            result = run_tool(call)              # marcador
        messages.append(tool_result(call, result))  # marcador
else:
    print("Detenido: se alcanzó el límite de pasos")  # informa, no reintentes en silencio
```

[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), de Anthropic, recomienda empezar por la solución más simple, poner límites de parada como un máximo de iteraciones y añadir puntos de control humanos. El [artículo de ReAct](https://arxiv.org/abs/2210.03629) es el origen en la investigación de intercalar razonamiento y acciones.

**Costo, con supuestos explícitos.** Cada paso reenvía el historial. Supón que la primera llamada lleva 3000 tokens de entrada y que cada paso añade 1000 (salida de la herramienta más respuesta). En 10 pasos, los tokens de entrada son 3000 x 10 + 1000 x (0+1+...+9) = 75000, unas 25 veces una sola llamada de 3000 tokens. Es solo aritmética ilustrativa; las salidas reales de las herramientas varían muchísimo. El [prompt caching](https://aistepguide.com/es/guides/prompt-caching-que-es/) puede abaratar el prefijo repetido.

**Fallos típicos**

- La salida de una herramienta es entrada no fiable: una página web puede decir "ignora tus instrucciones". Mira [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilegios mínimos, contenido externo etiquetado y aprobación para acciones de riesgo.
- Las herramientas conectadas por [MCP](https://modelcontextprotocol.io/specification) pueden ejecutar rutas de código arbitrarias. La especificación dice que los hosts deben obtener consentimiento explícito del usuario antes de invocar una herramienta y que las descripciones de herramientas se tratan como no fiables salvo que el servidor sea de confianza.
- Los nombres y las descripciones vagas de herramientas provocan llamadas erróneas. Escríbelos como el docstring para un desarrollador junior.

**Cuándo este consejo NO aplica.** Si los pasos son siempre los mismos, un flujo fijo no necesita bucle ni pasos elegidos por el modelo. Los productos de agentes alojados también gestionan por ti límites y aprobaciones, aunque conviene comprobar a qué pueden acceder.

## Ideas clave

- Un agente es un modelo más herramientas más un bucle, dirigidos a un objetivo.
- Los flujos de trabajo fijos suelen ser más simples y fiables que los agentes abiertos.
- Los agentes rinden mejor en tareas de varios pasos y verificables.
- Riesgos: errores que se acumulan, costo, acciones de riesgo e inyección de prompts.
- Empieza con algo acotado, de solo lectura, con registros, límites y aprobación humana.

Usa la [lista de verificación de diseño de agentes](https://aistepguide.com/es/resources/checklist-agentes-de-ia/) gratuita de más abajo antes de construir o adoptar uno.

### Fuentes (revisadas el 2026-12-02)

- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Preguntas frecuentes

### ¿Un agente de IA es lo mismo que un chatbot?

No. Un chatbot responde a mensajes. Un agente persigue un objetivo a lo largo de varios pasos y usa herramientas para actuar. Algunos chatbots incluyen funciones de agente.

### ¿Los agentes piensan por sí mismos?

Eligen los pasos según el razonamiento del modelo sobre el objetivo y los resultados, dentro de las herramientas y reglas que les das. No tienen objetivos propios más allá de esas instrucciones.

### ¿Es seguro dar a un agente acceso a mis archivos o a mi correo?

Solo con cuidado. Concede el acceso mínimo necesario, prefiere el modo de solo lectura al principio, exige aprobación para enviar o borrar y sé cauteloso con el contenido no confiable, como las páginas web.

### ¿Necesito saber programar para usar un agente?

No siempre. Muchos productos incluyen agentes con interfaz de chat. Construir uno a medida suele implicar código o una herramienta visual de automatización.

### ¿Qué es MCP?

El [Model Context Protocol](https://aistepguide.com/es/guides/que-es-mcp/) es un estándar abierto para conectar aplicaciones de IA con herramientas y fuentes de datos de manera consistente.

---
AI Step Guide · https://aistepguide.com/es/guides/agentes-de-ia-que-son/
