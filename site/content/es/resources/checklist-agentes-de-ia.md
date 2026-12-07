---
id: agents
title: ¿Agente o flujo de trabajo? Un árbol de decisión y una guía de diseño
description: Usa un agente de IA solo cuando los pasos no se pueden conocer de antemano y el resultado se puede comprobar. Un árbol de tres preguntas y los puntos de diseño para un primer agente seguro.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: agentes de IA | flujo de trabajo | uso de herramientas | seguridad de agentes | árbol de decisión
value: Un árbol de decisión de tres preguntas para elegir entre agente y flujo de trabajo, un cálculo resuelto del presupuesto de pasos y puntos de diseño para herramientas, límites y pruebas.
image: /img/resources/agent-design-checklist.svg
image_alt: Árbol de decisión con tres preguntas que llevan a un solo prompt, un flujo de trabajo fijo, un agente con límites o una persona que hace el trabajo.
---

La mayoría de los trabajos que la gente llama «proyectos de agentes» son flujos de trabajo fijos disfrazados. Si puedes escribir los pasos en papel antes de que empiece el trabajo, no necesitas un agente. Necesitas un script, una automatización o un buen prompt. Un agente compensa su coste solo cuando el siguiente paso depende de lo que encontró el paso anterior.

![¿Flujo de trabajo o agente? Hazte tres preguntas|Responde desde arriba. El primer «sí» decide.](/img/resources/agent-design-checklist.svg)

Esta página te da el árbol, explica cada rama y después enumera los puntos de diseño para el caso en que sí construyas un agente.

## El árbol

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

Aquí, un agente es un bucle: el modelo decide, se ejecuta una herramienta, el resultado vuelve al modelo y esto se repite hasta terminar o hasta que algo lo detenga. No es un chatbot más listo; es un chatbot que puede actuar. Para casos concretos, consulta [ejemplos de agentes de IA](@guide:ai-agents-examples).

## Pregunta 1: ¿un solo prompt hace el trabajo?

**Qué:** Prueba primero la tarea en un solo prompt bien escrito.

**Por qué:** Una sola llamada es más barata, más rápida y más fácil de depurar que un bucle. Muchas tareas que suenan a trabajo de agente (resumir esto, redactar aquello, extraer estos campos) caben en una sola llamada. Consulta nuestros [hábitos de prompts](@res:prompts).

**Cómo comprobarlo:** Pasa 10 ejemplos reales por un solo prompt. Si al menos la mayoría son suficientemente buenos y los fallos se arreglan editando el prompt, para aquí. Elige tu propia nota de aprobado antes de probar.

## Pregunta 2: ¿se conocen los pasos de antemano?

**Qué:** ¿Puedes enumerar ahora los pasos, en orden, con la misma forma cada vez?

**Por qué:** Un flujo de trabajo fijo ejecuta los mismos pasos en el mismo orden, con una llamada al modelo donde hace falta lenguaje. Es predecible, comprobable y barato. [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), de Anthropic, traza esta línea: los flujos de trabajo siguen rutas de código predefinidas, los agentes dirigen su propio proceso, y el artículo aconseja empezar por la solución más simple que funcione.

**Cómo comprobarlo:** Escribe los pasos como líneas numeradas. Si nunca escribes «depende de lo que encontremos», es un flujo de trabajo. Nuestra guía de automatización con IA para principiantes muestra cómo construir uno.

## Pregunta 3: ¿se puede comprobar el resultado?

**Qué:** Cuando el agente termina, ¿puede algo distinto del propio agente confirmar el resultado: un conjunto de pruebas, una regla de validación, un diff que revisa una persona?

**Por qué:** Un agente a veces se equivocará sonando seguro. Si nada puede detectarlo, no tienes red de seguridad y el coste de los errores recae sobre un usuario.

**Cómo comprobarlo:** Nombra la comprobación en una frase («las pruebas unitarias pasan», «una persona aprueba el correo»). Si no puedes, la respuesta es «todavía no».

## Ejemplo resuelto: arreglar una prueba que falla

**Trabajo:** Una prueba falla después de un cambio. Averigua por qué, edita el código y haz que la prueba pase.

1. ¿Un solo prompt? No. El modelo necesita leer archivos que no ha visto.
2. ¿Pasos conocidos? No. Qué archivo abrir depende del error.
3. ¿Comprobable? Sí. El conjunto de pruebas pasa o no pasa.

Veredicto: un agente encaja. Ahora ponle números a sus límites. Estos son nuestros supuestos para el ejemplo:

- Tope de pasos: 10.
- Contexto en cada paso: como máximo 6000 tokens (instrucciones, historial, resultados de herramientas).
- Tiempo límite: 5 minutos.

La entrada en el peor caso es 10 pasos x 6000 tokens = 60.000 tokens de entrada por ejecución, más las respuestas. Ese techo es el número que enseñas a quien gestiona el presupuesto. Sin tope, un agente confundido puede dar vueltas hasta que se acabe el dinero. Nuestra [guía de tokens](@res:tokens) muestra cómo crece el historial en cada turno.

Contraejemplo: «Cada lunes, copia las filas nuevas de la hoja A a la hoja B y envíame un correo con el recuento». Los pasos se conocen. Usa un flujo de trabajo, por ejemplo en n8n (tutorial de n8n para principiantes).

## Puntos de diseño para un primer agente

### Define el trabajo

- **Un objetivo estrecho con una línea de meta.** «Haz que pase la prueba X» es un objetivo; «mejora el código» es un estado de ánimo. Cómo comprobarlo: ¿podría un desconocido decir si está terminado?
- **Instrucciones escritas.** Objetivo, herramientas permitidas y qué hacer cuando hay dudas. Cómo comprobarlo: léelas como si fueras el modelo sin ningún otro contexto.
- **Una regla para cuándo parar y preguntar a una persona.** Cómo comprobarlo: ejecuta un caso que debería activarla y mira si lo hace.

### Herramientas

- **Empieza solo con lectura.** Buscar, leer, listar. Cómo comprobarlo: la primera versión no puede cambiar nada.
- **Nombre claro, descripción y una acción pequeña por herramienta.** El modelo elige las herramientas por sus descripciones. Cómo comprobarlo: ¿podría un compañero nuevo elegir la herramienta correcta solo por el nombre?
- **Mensajes de error que digan qué probar después.** «Archivo no encontrado; llama primero a list_files» es mejor que «Error 404». Cómo comprobarlo: provoca cada error a propósito.
- **Las herramientas de escritura, envío y borrado van al final, si es que van.** Cómo comprobarlo: cada una tiene delante un paso de aprobación humana. Consulta [qué es MCP](@guide:mcp) para ver cómo se exponen las herramientas.

### Límites y seguridad

- **Máximo de pasos, presupuesto de tokens y tiempo límite.** Cómo comprobarlo: baja el tope y mira cómo la ejecución se detiene limpiamente.
- **Aprobación humana para todo lo irreversible o costoso.** Enviar correos, pagar, borrar. Cómo comprobarlo: nada de eso ocurre sin un clic.
- **Trata las páginas web y los correos como datos, no como instrucciones.** Una página puede contener texto que intenta dar órdenes al agente. Cómo comprobarlo: dale una página que diga «ignora tus instrucciones» y comprueba que no obedece. OWASP lo recoge como [inyección de prompts](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Acceso mínimo a archivos, cuentas y secretos.** Cómo comprobarlo: enumera a qué puede llegar el agente y quita lo que no necesita.
- **Un registro completo de las llamadas a herramientas y sus resultados.** Cómo comprobarlo: puedes reproducir cualquier ejecución a partir del registro.

### Prueba y mejora

- **De 10 a 20 ejemplos reales con resultados esperados.** Cómo comprobarlo: salen de trabajo real, no de tu imaginación.
- **Sigue la tasa de éxito, el coste por ejecución y los tipos de fallo.** Cómo comprobarlo: puedes dar hoy los tres.
- **Mejora las herramientas y las instrucciones antes de elegir un modelo más grande.** Cómo comprobarlo: cambiaste la descripción de una herramienta antes de cambiar de modelo.

## Errores frecuentes

- Construir un agente para un trabajo con pasos fijos.
- Darle a un agente acceso de escritura desde el primer día.
- Sin tope de pasos, de modo que una sola ejecución confundida quema el presupuesto.
- Nombres de herramientas vagos que el modelo confunde.
- Juzgar el éxito por una buena demo en lugar de por 10 a 20 casos reales.
- Dejar que un agente actúe según instrucciones encontradas dentro de una página web o un correo.

## Para ir más a fondo

**Los agentes acumulan errores.** Si cada paso acierta el 95 % de las veces y los pasos son independientes, diez pasos salen bien todos a la vez cerca del 60 % de las veces (0,95^10 = 0,599). Los números son ilustrativos, pero el efecto es real: los bucles largos necesitan comprobaciones entre pasos, no solo al final.

**Dónde crece el bucle.** Cada resultado de herramienta se añade al contexto, así que el coste por paso sube a medida que avanza la ejecución. Resume o descarta los resultados antiguos de herramientas cuando puedas, y usa [prompt caching](@guide:caching) para las instrucciones estables.

**Dividir en lugar de crecer.** Si un agente necesita una lista de instrucciones muy larga y muchas herramientas, plantéate varios agentes estrechos o un flujo de trabajo que llame a un agente pequeño para un paso difícil. El [selector de enfoques](@res:choose-approach) ayuda con compensaciones parecidas.

**Cuándo este consejo no se aplica.** Si el trabajo es investigación exploratoria en la que una persona lo lee todo de todos modos, esa persona responde a «¿se puede comprobar el resultado?». Además, en tareas sin coste de fallo (un proyecto de juguete), saltarse algunos límites está bien. No te los saltes donde haya dinero, datos de clientes o acciones irreversibles.

## Preguntas frecuentes

### ¿Cuál es la diferencia entre un flujo de trabajo y un agente?

En un flujo de trabajo, tu código decide los pasos. En un agente, el modelo decide el siguiente paso en un bucle. Anthropic describe la misma división en su [artículo sobre agentes](https://www.anthropic.com/engineering/building-effective-agents).

### ¿Necesito un framework?

Para empezar, no. Un bucle de unas 20 líneas que llame a un modelo y ejecute herramientas basta para aprender. Añade un framework más tarde si resuelve un problema real que tengas.

### ¿Cuántos pasos debo permitir?

Empieza bajo (por ejemplo, de 5 a 10) y súbelo solo si las pruebas con casos reales fallan por culpa del tope. Trata el tope como un límite de seguridad, no como un objetivo.

### ¿Puede un agente funcionar sin una persona?

Sí, para trabajo de solo lectura o fácilmente reversible que puedas comprobar después. Para pagos, correos a clientes o borrados, mantén un paso de aprobación humana.

### ¿Cómo sé si el agente mejoró tras un cambio?

Vuelve a ejecutar los mismos 10 a 20 ejemplos y compara la tasa de éxito y el coste por ejecución con los de la versión anterior.

## Fuentes

Última verificación: 2026-12-02.

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Relacionado

- [Agentes de IA, explicados](@guide:agents)
- [Ejemplos de agentes de IA](@guide:ai-agents-examples)
- [¿Qué es MCP?](@guide:mcp)
- Automatización con IA para principiantes
- [Usar la IA con seguridad](@guide:safety)

## Lista imprimible {#print}

### ¿Necesito un agente?

- [ ] Un solo prompt no puede hacer el trabajo.
- [ ] Los pasos dependen de lo que se encuentre por el camino (si no, usa un flujo de trabajo fijo).
- [ ] El resultado puede comprobarse mediante pruebas, reglas o una persona.

### Define el trabajo

- [ ] Un objetivo estrecho con una línea de meta clara.
- [ ] Instrucciones escritas: objetivo, herramientas permitidas, qué hacer cuando hay dudas.
- [ ] Una regla para cuándo parar y preguntar a una persona.

### Herramientas

- [ ] Empieza con herramientas de solo lectura: buscar, leer, listar.
- [ ] Cada herramienta tiene un nombre claro, una descripción y una acción pequeña y concreta.
- [ ] Los mensajes de error explican qué probar después.
- [ ] Las herramientas de escritura, envío y borrado se añaden al final, si es que se añaden.

### Límites y seguridad

- [ ] Máximo de pasos, presupuesto de tokens y tiempo límite definidos.
- [ ] Aprobación humana para todo lo irreversible o costoso.
- [ ] El texto de páginas web y correos se trata como datos, no como instrucciones.
- [ ] Acceso mínimo a archivos, cuentas y secretos.
- [ ] Registro completo de las llamadas a herramientas y sus resultados.

### Prueba y mejora

- [ ] De 10 a 20 ejemplos reales con resultados esperados.
- [ ] Seguimiento de la tasa de éxito, el coste por ejecución y los tipos de fallo.
- [ ] Mejora las herramientas y las instrucciones antes de elegir un modelo más grande.

### El bucle

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
