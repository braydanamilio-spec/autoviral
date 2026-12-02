---
id: caching
title: Prompt caching: qué es y cómo pagar menos por texto repetido
description: Qué es el prompt caching: cómo los proveedores de IA reutilizan la entrada repetida, por qué reduce costo y latencia y cómo estructurar tus prompts.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
---

Si desarrollas con API de IA, o usas herramientas construidas sobre ellas, quizá hayas notado que la mayoría de las solicitudes repiten el mismo bloque grande de texto: instrucciones largas, una guía de estilo, un resumen de un código fuente, un documento de referencia. Pagas por procesar ese texto idéntico una y otra vez. El **prompt caching** es una función que ofrecen varios proveedores para que la parte repetida se reutilice en lugar de recalcularse, lo que puede reducir tanto el costo como el tiempo de espera.

Esta guía explica la idea sin suponer que eres desarrollador y después muestra qué cambia si lo eres.

## El problema que resuelve el caching

Un modelo de lenguaje lee toda su entrada cada vez que le envías una solicitud. Imagina un bot de atención al cliente cuyas instrucciones ocupan 6000 tokens, seguidas de una pregunta de cliente de 50 tokens. Sin caching, cada una de las mil preguntas diarias obliga al modelo a procesar unos 6050 tokens, y el 99 por ciento de ellos es idéntico en todas.

Esa repetición cuesta dinero, porque la entrada se factura por [token](@guide:tokens), y cuesta tiempo, porque procesar una entrada larga tarda más que procesar una corta.

## Qué hace realmente el prompt caching

Cuando el proveedor procesa tu prompt, construye una representación interna de ese texto. Con el caching, el proveedor puede **guardar ese estado ya procesado para el comienzo de tu prompt** durante un período breve. Si tu siguiente solicitud empieza exactamente con el mismo texto, el proveedor carga el estado guardado en lugar de recalcularlo y solo procesa la parte nueva.

Puntos clave:

- La coincidencia debe producirse al **comienzo** del prompt y ser **idéntica**, carácter por carácter. Esto se llama coincidencia de prefijo.
- El estado guardado es temporal. Los proveedores lo conservan durante un tiempo limitado, a menudo minutos, y renuevan ese plazo cuando se reutiliza. Las duraciones exactas varían y a veces son configurables, así que lee la documentación.
- La respuesta que obtienes es del mismo tipo que la que obtendrías sin caching. El caching es una optimización de cómo se procesa la entrada, no un cambio en el comportamiento del modelo.

## Cómo suelen funcionar los precios

Los detalles de precios cambian, así que toma esto como un patrón y confirma las cifras en la página de precios de tu proveedor.

- La documentación de Anthropic describe un **recargo por escribir** un prefijo de prompt en la caché y un precio **mucho menor por leer** de ella. Las lecturas de caché se cobran a una pequeña fracción del precio normal de entrada.
- OpenAI aplica el caching de forma automática en los modelos compatibles para prompts suficientemente largos y ofrece un descuento sobre la parte de la entrada que viene de la caché.
- Google ofrece context caching para Gemini, con sus propias reglas de almacenamiento y precios.

Como escribir puede costar un poco más, el caching compensa cuando el mismo prefijo se reutiliza varias veces dentro de la vida útil de la caché. Para un prompt que envías una sola vez, no sirve de nada.

## Cuándo vale la pena usar caching

Buenos candidatos:

1. **Prompts de sistema largos** compartidos por todos los usuarios, como políticas, guías de tono y descripciones de herramientas.
2. **Documentos de referencia** sobre los que se hacen muchas preguntas: un manual, un contrato, un artículo científico.
3. **Ejemplos few-shot**, las entradas y salidas de muestra que incluyes para enseñar un formato.
4. **Conversaciones de varios turnos y agentes**, donde la parte anterior de la conversación se repite en cada turno.
5. **Grandes bases de código o de conocimiento** entregadas como contexto a un asistente de programación.

Malos candidatos: prompts cortos, prompts que cambian por completo en cada solicitud y tareas puntuales.

## Cómo estructurar los prompts para el caching

Como solo se puede reutilizar un **prefijo** idéntico, el orden importa.

**Pon primero el contenido estable y al final el contenido cambiante.**

```
[ estable ] instrucciones del sistema
[ estable ] documentos de referencia
[ estable ] ejemplos
[ cambiante ] la pregunta actual del usuario
```

Errores comunes que rompen la caché:

- Poner una marca de tiempo, un nombre de usuario o un ID aleatorio al principio del prompt.
- Cambiar el orden de los ejemplos o de las herramientas entre solicitudes.
- Hacer pequeñas ediciones en las instrucciones, que alteran el prefijo e inician una nueva entrada de caché.
- Insertar un elemento cambiante en el medio y esperar que el texto posterior se reutilice. Todo lo que sigue a la primera diferencia se recalcula.

## Longitud mínima y otros límites

Los proveedores suelen exigir una longitud mínima del prompt para que el caching se aplique, y ese mínimo varía según el proveedor y el modelo. Los prompts muy cortos simplemente no se almacenan en caché. Los proveedores también limitan cuántos puntos de caché separados puedes marcar y cuánto tiempo viven las entradas. Consulta siempre la documentación vigente del modelo que usas, porque estos detalles se actualizan a menudo.

## Caching en las herramientas que ya usas

No hace falta llamar a una API para beneficiarte. Muchos asistentes de programación y herramientas basadas en chat usan caching entre bastidores para que las conversaciones largas y los contextos de proyecto grandes sigan siendo asequibles y ágiles. Incluso así, tus hábitos cuentan: mantener una descripción estable del proyecto al comienzo de tu contexto y evitar ediciones innecesarias en ella ayuda a esos sistemas a reutilizar lo que ya han procesado. Si usas un asistente como Claude Code, nuestra [guía para principiantes](@guide:claude-code) explica cómo encajan los archivos de proyecto y las sesiones.

## Caching frente a otras ideas para ahorrar

| Técnica | Qué ahorra | Contrapartida |
| --- | --- | --- |
| Prompt caching | Costo y tiempo de la entrada repetida | Requiere prefijos estables y almacenamiento temporal |
| Prompts más cortos | Tokens de todo tipo | Menos detalle para el modelo |
| Modelos más pequeños | Precio por token | Puede bajar la calidad en tareas difíciles |
| [RAG](@guide:rag) | Evita enviar documentos enteros | Requiere montar un sistema de recuperación |
| Resumir el historial | Tokens en chats largos | Se pierde algo de detalle |

Estos enfoques se combinan bien. Un diseño habitual es un prompt de sistema en caché, recuperación para los documentos relevantes y un resumen breve de los turnos anteriores.

## Cómo comprobar que funciona

Si usas una API, lee la información de uso que se devuelve con cada respuesta. Los proveedores indican cuántos tokens de entrada se escribieron en la caché, cuántos se leyeron de ella y cuántos se procesaron de forma normal. Si el número de "lectura" se queda en cero cuando esperas aciertos, lo más probable es que el prefijo cambie entre solicitudes o que el prompt sea más corto que el mínimo.

## Ideas clave

- El prompt caching reutiliza la forma ya procesada de un prefijo de prompt idéntico.
- Reduce el costo y la latencia del contenido repetido, no de los prompts únicos.
- Pon el contenido estable primero y el variable al final.
- No te fíes de precios ni límites de tiempo exactos que veas en un artículo. Consulta la documentación actual del proveedor.
- Verifica con los informes de uso que realmente se producen aciertos de caché.

Descarga la lista de verificación gratuita de más abajo para revisar tus propios prompts antes de ponerlos en producción.

## Preguntas frecuentes

### ¿El prompt caching cambia las respuestas que obtengo?

No. Cambia cómo se procesa y se factura la entrada, no lo que se le pregunta al modelo. No se pretende que afecte a la calidad de la salida.

### ¿Cuánto dura un prompt en caché?

Depende del proveedor y de la configuración. Muchas cachés duran unos minutos y se renuevan cada vez que se usan, y algunos proveedores ofrecen opciones más largas. Consulta la documentación para conocer las cifras exactas.

### ¿Necesito ser desarrollador para usarlo?

El control directo requiere acceso a la API. Las personas que no programan se benefician de forma indirecta, porque muchos productos de IA usan caching internamente.

### ¿El caching es lo mismo que el modelo recordándome?

No. El caching es una optimización temporal del rendimiento sobre texto idéntico. No es una memoria sobre ti ni sobre tus chats anteriores.

### ¿Qué rompe un acierto de caché?

Cualquier cambio en el prefijo: una redacción distinta, contenido reordenado, una marca de tiempo nueva o un modelo o una lista de herramientas diferente. Mantén estable el comienzo del prompt.
