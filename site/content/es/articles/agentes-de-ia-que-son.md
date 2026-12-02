---
id: agents
title: Agentes de IA: qué son y cómo funcionan, explicado fácil
description: Qué son los agentes de IA, cómo funciona el bucle de herramientas, dónde ayudan, dónde fallan y cómo empezar con seguridad con un primer agente.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
---

"Agente de IA" es uno de los términos más manoseados de la tecnología actual. Los proveedores lo aplican a todo, desde un chatbot con un nombre vistoso hasta software capaz de navegar por la web, editar archivos y ejecutar programas. Esta guía sobre los **agentes de IA** despeja el ruido con una definición práctica, una imagen clara de cómo funcionan, una mirada honesta a sus límites y una manera segura de empezar.

## Una definición práctica

Un chatbot responde a un mensaje. Un **agente de IA** persigue un objetivo a lo largo de varios pasos. Decide qué hacer a continuación, usa **herramientas** para actuar sobre el mundo, observa los resultados y continúa hasta que cree haber cumplido el objetivo o necesita ayuda.

Los ingredientes clave:

1. **Un modelo** que razona y decide, como un modelo de lenguaje grande.
2. **Herramientas** que el modelo puede invocar: búsqueda web, una calculadora, una consulta a una base de datos, un editor de archivos, un ejecutor de código, una función para redactar correos.
3. **Un bucle** que devuelve los resultados de las herramientas al modelo para que elija el siguiente paso.
4. **Un objetivo e instrucciones** que definen cómo se ve el éxito y qué está fuera de los límites.

No ocurre nada místico. La guía de ingeniería de Anthropic sobre el tema, muy leída, traza una línea útil entre los **flujos de trabajo** (*workflows*), donde el código fija los pasos, y los **agentes**, donde el modelo dirige sus propios pasos. Muchos productos reales son flujos de trabajo, y con frecuencia esa es la mejor opción.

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

En cada paso el modelo ve todo el historial, por eso los agentes consumen muchos [tokens](@guide:tokens) y requieren una [gestión cuidadosa del contexto](@guide:context).

## Cómo funcionan las herramientas

Una herramienta es una función que el modelo puede solicitar. La describes con un nombre, una descripción breve y las entradas que acepta. El modelo no ejecuta la herramienta por sí mismo. Produce una solicitud estructurada, tu software ejecuta la herramienta y el resultado vuelve al modelo como texto. El buen diseño de las herramientas es una parte importante de la calidad del agente: nombres claros, descripciones claras, acciones pequeñas y enfocadas, y mensajes de error útiles.

Muchas herramientas pueden conectarse mediante estándares abiertos como el **Model Context Protocol (MCP)**, que define una forma común de que las aplicaciones de IA se comuniquen con herramientas y fuentes de datos externas. No necesitas conocer los detalles para beneficiarte de las herramientas que lo admiten.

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
| Las respuestas deben salir de tus documentos | [RAG](@guide:rag), posiblemente como herramienta de un agente |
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

Los asistentes de programación que editan archivos y ejecutan pruebas, los modos de investigación de las aplicaciones de chat que navegan y compilan informes, y las herramientas de automatización que llaman a modelos dentro de sus flujos se parecen todos a agentes. Si quieres probar un agente de programación en la práctica, consulta nuestra [guía de Claude Code para principiantes](@guide:claude-code).

## Ideas clave

- Un agente es un modelo más herramientas más un bucle, dirigidos a un objetivo.
- Los flujos de trabajo fijos suelen ser más simples y fiables que los agentes abiertos.
- Los agentes rinden mejor en tareas de varios pasos y verificables.
- Riesgos: errores que se acumulan, costo, acciones de riesgo e inyección de prompts.
- Empieza con algo acotado, de solo lectura, con registros, límites y aprobación humana.

Usa la lista de verificación de diseño de agentes gratuita de más abajo antes de construir o adoptar uno.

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

El [Model Context Protocol](@guide:mcp) es un estándar abierto para conectar aplicaciones de IA con herramientas y fuentes de datos de manera consistente.
