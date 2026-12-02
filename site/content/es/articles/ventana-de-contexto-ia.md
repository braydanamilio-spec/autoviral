---
id: context
title: Ventana de contexto en IA: la memoria de trabajo del modelo
description: Qué es la ventana de contexto en IA, qué la llena, por qué los chats largos empeoran y cómo gestionarla con ChatGPT, Claude o Gemini.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
---

Pegas un documento largo en un asistente de IA, le haces cinco preguntas y, hacia la sexta, las respuestas empiezan a desviarse. O la aplicación te avisa de que la conversación es demasiado larga. Casi siempre la causa es la misma: la **ventana de contexto**. Entenderla convierte una limitación confusa en algo que puedes gestionar a propósito.

## ¿Qué es la ventana de contexto en IA?

La ventana de contexto es la cantidad máxima de texto, medida en [tokens](@guide:tokens), que un modelo puede considerar a la vez. Piensa en ella como la **memoria de trabajo** del modelo, o como un escritorio de tamaño fijo. Todo lo que el modelo necesita para la respuesta actual tiene que caber sobre el escritorio. Lo que no cabe, simplemente es invisible para él.

Un modelo de lenguaje no te recuerda entre conversaciones como lo haría una persona. Cada vez que responde, recibe de nuevo el texto relevante como entrada, y la ventana de contexto es el límite de tamaño para esa entrada más la respuesta que está a punto de escribir.

## ¿Qué cuenta dentro de la ventana?

Mucha gente supone que solo cuenta su último mensaje. En realidad, la ventana suele contener todo esto:

- **Las instrucciones del sistema**, definidas por la aplicación o por ti, como "Eres un tutor atento".
- **Toda la conversación hasta el momento**: tus mensajes y las respuestas anteriores del modelo.
- **El material adjunto o pegado**: documentos, código, hojas de cálculo, páginas web, imágenes.
- **Los resultados de herramientas y búsquedas** que la aplicación obtuvo por ti.
- **La respuesta que se está escribiendo**, que también necesita espacio.

Por eso un chat puede ir bien durante diez turnos y de pronto chocar con el límite. Cada turno añade algo al montón.

## ¿Qué tamaño tienen las ventanas de contexto?

Los tamaños han crecido mucho con los años: de unos pocos miles de tokens a cientos de miles y, en algunos modelos y planes, alrededor de un millón o más. Varían según el modelo y el nivel del producto, y cambian con frecuencia, así que consulta la documentación del modelo exacto que usas en lugar de fiarte de una cifra que viste en un artículo. Como referencia aproximada, 100 000 tokens equivalen más o menos a 75 000 palabras en inglés, es decir, un capítulo largo de un libro o varios informes extensos.

Una ventana grande es útil, pero no es magia.

## ¿Qué pasa cuando llegas al límite?

Los distintos productos manejan una ventana llena de maneras diferentes:

1. **Se niegan a seguir** y te piden que acortes la entrada o abras un chat nuevo.
2. **Descartan los mensajes más antiguos** en silencio, de modo que el modelo olvida el principio.
3. **Resumen** las partes anteriores de la conversación y conservan el resumen en su lugar.

La opción 2 explica una queja habitual: "Se olvidó de lo que le dije al principio". Lo más probable es que la instrucción haya salido de la ventana.

## Por qué las conversaciones largas empeoran incluso antes del límite

Los investigadores han observado que los modelos pueden aprovechar con menos fiabilidad la información que queda enterrada en medio de entradas muy largas, un patrón conocido a menudo como "lost in the middle" (perdido en el medio). Aun sin ese efecto, un chat largo está lleno de texto viejo y solo a medias relevante que compite por la atención con tu pregunta actual. Un contexto gigantesco también puede ser más lento y más caro, porque en cada turno hay que procesar más tokens.

Que una ventana sea grande no significa que debas llenarla. Trátala como un presupuesto.

## Formas prácticas de gestionar la ventana

### Coloca las instrucciones más importantes donde se vean

Expresa con claridad tu objetivo, tus restricciones y el formato de salida, y repite las reglas clave en un mensaje posterior si el chat es largo. En una tarea con un documento extenso, coloca la pregunta cerca del material al que se refiere, o vuelve a formularla al final.

### Empieza de nuevo cuando cambie el tema

Tarea nueva, chat nuevo. No pierdes nada importante y el modelo empieza con el escritorio despejado. Si necesitas continuidad, escribe un resumen breve de las decisiones tomadas hasta ahora y pégalo en el chat nuevo.

### Resume en lugar de arrastrarlo todo

Pídele al modelo: "Resume nuestras decisiones, dudas pendientes y restricciones en menos de 200 palabras". Después abre un chat nuevo con ese resumen. Es una compresión manual del contexto y funciona en cualquier aplicación.

### Envía el fragmento relevante, no el archivo entero

Si solo importa el capítulo 3, pega el capítulo 3. En el caso del código, comparte la función y sus dependencias directas en lugar de todo el repositorio. Para colecciones muy grandes de documentos, considera la [recuperación (RAG)](@guide:rag), que encuentra los pasajes relevantes de forma automática.

### Reutiliza el contexto repetido de forma económica

Si envías las mismas instrucciones largas o el mismo material de referencia en cada solicitud, el [prompt caching](@guide:caching) puede reducir el costo y la latencia de la parte repetida en los proveedores que lo admiten.

### Ten presente el presupuesto de salida

La respuesta también necesita espacio. Si pegas una entrada muy larga y pides una salida muy larga, el total puede superar el límite aunque la entrada por sí sola quepa.

## Ventana de contexto frente a funciones de memoria

Muchos asistentes ofrecen hoy una función de "memoria" que guarda datos sobre ti entre chats. Es algo distinto de la ventana de contexto. Las funciones de memoria guardan información seleccionada y la insertan en conversaciones futuras, lo que significa que vuelve a ocupar parte de la ventana cada vez. No le da al modelo un recuerdo ilimitado. La ventana sigue siendo el límite estricto para cualquier respuesta individual.

## Un modelo mental sencillo

Imagina una pizarra de tamaño fijo. En cada turno, tú y la aplicación escriben en ella. Cuando se llena, alguien tiene que borrar algo o empezar una pizarra nueva. El modelo solo puede razonar sobre lo que hay en la pizarra en ese momento. Tu trabajo es mantenerla ordenada: escribir lo que importa, borrar lo que no y poner los datos clave donde sean fáciles de encontrar.

## Ideas clave

- La ventana de contexto es el máximo de tokens que un modelo puede manejar a la vez, sumando entrada y salida.
- Las instrucciones, el historial, los archivos, los resultados de herramientas y la respuesta comparten ese espacio.
- Los chats largos pueden empeorar antes de llegar al límite, así que mantenlos enfocados.
- Los resúmenes, los chats nuevos, los fragmentos selectivos y el caching son las herramientas principales.
- Los tamaños de ventana cambian a menudo. Consulta la documentación de tu modelo exacto.

Nuestra lista de verificación gratuita, más abajo, te da una rutina breve para aplicar antes de pegar un documento grande o de seguir con un chat largo.

## Preguntas frecuentes

### ¿La ventana de contexto es lo mismo que la memoria del modelo?

En términos generales, es la memoria de trabajo a corto plazo del modelo para la respuesta actual. No es un almacenamiento a largo plazo. Las funciones de memoria de algunas aplicaciones son una capa aparte que vuelve a insertar datos guardados en la ventana.

### ¿Una ventana de contexto mayor siempre da mejores respuestas?

No. Una ventana mayor permite incluir más material, pero las entradas muy largas pueden ser más lentas, más costosas y a veces menos fiables al usar detalles que están en el medio. Un contexto enfocado suele ganar.

### ¿Por qué la IA olvidó mi primera instrucción?

O bien la conversación superó la ventana y se descartaron los mensajes más antiguos, o bien la instrucción quedó enterrada entre muchos mensajes posteriores. Vuelve a formular las reglas clave y mantén los chats cortos.

### ¿Cómo puedo saber cuánto de la ventana he usado?

Algunas aplicaciones y API muestran el consumo. Si no, estima con la regla de unos cuatro caracteres por token o usa el contador de tokens de tu proveedor.

### ¿Puedo hacer la ventana más grande?

No por tu cuenta. Es una propiedad del modelo y, a veces, de tu plan. Lo que sí puedes hacer es usarla con más eficiencia o elegir un modelo con una ventana mayor.
