---
id: context
title: Ventana de contexto: por qué tu IA «olvida» y qué hacer
description: Diagnostica los problemas de la ventana de contexto: instrucciones olvidadas, respuestas que se desvían, errores de «demasiado largo» y datos ignorados.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Añade una fórmula de presupuesto de contexto, una plantilla de prompt para documentos largos, una autoprueba de posición y una lista de modos de fallo, todo con fuentes primarias.
verified: 2026-12-06
format: troubleshooting
opening: mistake
---

El error más común con los chats largos de IA es culpar al modelo. «Se le olvidó lo que le dije» suena a descuido, y entonces repites la instrucción más fuerte, en mayúsculas. Casi siempre el modelo no olvidó nada: el texto nunca estuvo sobre su escritorio, o quedó tan enterrado que apenas pesó. Ese escritorio es la **ventana de contexto**: la cantidad máxima de texto, medida en [tokens](@guide:tokens), que un modelo puede considerar a la vez. El modelo no te recuerda entre turnos. Cada respuesta se escribe a partir del texto que recibe de nuevo como entrada, y la ventana es el límite de tamaño de esa entrada más la respuesta que va a escribir.

Esta página está organizada por síntoma. Busca el tuyo, lee las causas probables en orden, haz la comprobación rápida y aplica el arreglo.

## Índice de síntomas

| Lo que ves | Causa más probable | Ir a |
| --- | --- | --- |
| Ignoró mi primera instrucción | Se descartaron mensajes viejos o quedaron enterrados | Síntoma 1 |
| Las respuestas se vuelven vagas conforme crece el chat | Atención diluida en una ventana saturada | Síntoma 2 |
| Error de «demasiado largo» o un 400 | Entrada más respuesta superan la ventana | Síntoma 3 |
| No encuentra un dato que pegué | El dato está en medio de una entrada muy larga | Síntoma 4 |
| El chat va lento y sale caro | Se reenvía todo en cada turno | Síntoma 5 |

## Síntoma 1: «Se olvidó de lo que le dije al principio»

**Causas probables, en orden**

1. La aplicación descartó en silencio los mensajes más antiguos cuando la ventana se llenó. Los productos tratan una ventana llena de tres maneras: se niegan a seguir, eliminan mensajes viejos o resumen las partes antiguas y conservan el resumen.
2. La instrucción sigue ahí, pero quedó enterrada bajo muchos mensajes posteriores.
3. Una función de «memoria» insertó otro texto que compite con ella. La memoria guarda datos seleccionados y los reinserta en chats futuros, así que vuelve a usar la ventana cada vez.

**Cómo confirmarlo:** Pregunta: «Cita palabra por palabra mi primera instrucción». Si no puede, el texto ya no está (causa 1). Si la cita pero no la sigue, sospecha de la causa 2.

**Solución:** Repite las reglas clave en un mensaje reciente y mantenlas cortas y, si el producto lo permite, pon las reglas fijas en un [prompt del sistema](@guide:system-prompts). Para un proyecto largo, abre un chat nuevo con un resumen: «Resume nuestras decisiones, dudas abiertas y restricciones en menos de 200 palabras». Es compresión manual de contexto y funciona en cualquier aplicación.

## Síntoma 2: «Las respuestas empeoran cuanto más largo es el chat»

**Causas probables, en orden**

1. Desorden. Texto viejo y a medias relevante compite con tu pregunta actual. La documentación de Anthropic lo llama «context rot»: a medida que crece el número de tokens, bajan la precisión y la capacidad de recuperar datos.
2. Contradicciones entre instrucciones tempranas y tardías.
3. Resultados enormes de herramientas o búsquedas pegados en el chat y nunca retirados.

**Cómo confirmarlo:** Pega tu última pregunta en un chat totalmente nuevo, con solo los datos que necesita. Si la respuesta mejora de forma clara, el desorden era el problema.

**Solución:** Tarea nueva, chat nuevo, y arrastra solo un resumen corto. No llenes la ventana solo porque puedes: una ventana grande te permite incluir más, pero cada turno puede salir más lento y más caro.

## Síntoma 3: «Mensaje demasiado largo» o un error 400 de la API

**Causas probables, en orden**

1. Solo la entrada ya supera la ventana.
2. La entrada cabe, pero entrada más la respuesta reservada no caben.
3. Entrada oculta que no contaste: prompt del sistema, definiciones de herramientas, documentos recuperados, imágenes, tokens de razonamiento.

**Cómo confirmarlo:** Cuenta con la herramienta de tu proveedor en vez de adivinar. Como orientación, el [artículo de ayuda de OpenAI sobre tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) equipara 100 tokens a unas 75 palabras en inglés, así que 100.000 tokens son del orden de 75.000 palabras. Los tamaños cambian según modelo y plan: la [documentación de ventanas de contexto de Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) habla de hasta 1 millón de tokens en algunos modelos y 200.000 en otros. Comprueba el modelo exacto que usas.

**Solución:** Envía la porción relevante, no el archivo entero: pega el capítulo 3 si solo importa el capítulo 3, o comparte una función y sus dependencias directas en vez de todo el repositorio. Para colecciones grandes de documentos, la [recuperación (RAG)](@guide:rag) localiza los pasajes relevantes por ti. Reduce la longitud pedida de la respuesta si es ella la que desborda el límite.

## Síntoma 4: «Ignoró un dato que pegué»

**Causas probables, en orden**

1. La posición. Liu et al., en [«Lost in the Middle»](https://arxiv.org/abs/2307.03172), encontraron que los modelos usan con menos fiabilidad la información situada en medio de una entrada larga que la del principio o del final.
2. La pregunta está lejos del material al que se refiere.
3. El dato era ambiguo o estaba formulado distinto a la pregunta.

**Cómo confirmarlo:** Haz la autoprueba de posición de la sección «Para ir más a fondo». Lleva unos 10 minutos y te da evidencia sobre tu propio modelo.

**Solución:** Pon primero el material largo y al final la pregunta, repite la pregunta al cierre y pídele al modelo que cite el pasaje en el que se apoya. Abajo tienes una plantilla.

## Síntoma 5: «El chat va lento y sale caro»

**Causas probables, en orden**

1. Toda la conversación se reenvía en cada turno, así que el coste y la espera crecen con la longitud del chat.
2. Resultados grandes de herramientas se reenvían en cada vuelta de un bucle de agente (mira nuestra [guía de agentes](@guide:agents)).
3. Un prefijo largo e inalterado se recalcula cada vez.

**Cómo confirmarlo:** Mira las cifras de uso que devuelve la API o muestra tu aplicación. Si los tokens de entrada crecen en cada turno, queda confirmada la causa 1.

**Solución:** Resume el historial, recorta los resultados de herramientas y reutiliza el texto estable con [prompt caching](@guide:caching) cuando el proveedor lo ofrezca. El prompt caching cambia lo que pagas, no si el texto cuenta para la ventana.

## Para ir más a fondo

**Fórmula de presupuesto.** Entrada utilizable = ventana - salida reservada - prompt del sistema - definiciones de herramientas. Todo lo que va en la petición cuenta: resultados de herramientas, imágenes y, en muchos modelos, tokens de razonamiento. Ejemplo con cifras supuestas: ventana de 200.000, 8000 reservados para la respuesta, 2000 de prompt del sistema y 3000 de herramientas dejan unos 187.000 para documentos e historial.

**Qué pasa en el límite (API de Anthropic, según su documentación).** Si solo la entrada ya excede la ventana, la API devuelve un error 400. En modelos más nuevos, entrada más salida máxima pueden exceder la ventana y la generación se detiene con un motivo de parada específico. Otros proveedores se comportan distinto, así que prueba.

**Plantilla para documentos largos.** Material primero, pregunta al final:

```
<documents>
  <document><source>[nombre del archivo]</source><document_content>[texto]</document_content></document>
</documents>
<instructions>[reglas, formato de salida, "cita el pasaje en el que te apoyas"]</instructions>
<question>[tu pregunta, repetida aquí al final]</question>
```

La [guía de prompts de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recomienda este orden para entradas de 20.000 tokens o más, e indica que poner la consulta al final puede mejorar la calidad en sus pruebas. Tómalo como una pista que debes verificar con tu tarea.

**Autoprueba de posición (10 minutos).** Elige un documento largo y un dato que conozcas. Haz la misma pregunta con el dato cerca del inicio, del medio y del final. Repite cada caso tres veces y anota los aciertos.

| Posición del dato | Prueba 1 | Prueba 2 | Prueba 3 |
| --- | --- | --- | --- |
| Inicio | | | |
| Medio | | | |
| Final | | | |

Es tu propia evidencia sobre tu propio modelo. Este artículo no publica ningún benchmark.

**Fallos típicos:**

- Truncamiento silencioso en las aplicaciones de chat, de modo que las reglas desaparecen.
- Reenviar resultados enormes de herramientas en cada vuelta de un agente.
- Funciones de memoria que añaden texto oculto.

**Cuándo esto no se aplica:** En chats cortos y archivos pequeños nada de esto importa. Y si el proveedor resume por su cuenta los turnos viejos, revisa cómo funciona antes de montar tu propio sistema. Para sesiones de programación, cómo usan la ventana los archivos de proyecto y las sesiones se explica en nuestra [guía de Claude Code](@guide:claude-code).

Nuestra [lista de verificación gratuita sobre la ventana de contexto](@res:context) te da una rutina corta para ejecutar antes de pegar un documento grande o de seguir con un chat largo. Para la estructura del prompt, mira nuestros [hábitos de prompts](@guide:prompts).

## Ideas clave

- La ventana de contexto es el máximo de tokens que un modelo maneja a la vez, entrada y salida juntas.
- Instrucciones, historial, archivos, resultados de herramientas y respuesta comparten ese espacio.
- Los chats largos pueden degradarse antes de llegar al límite: mantenlos enfocados.
- Resúmenes, chats nuevos, extractos precisos y caching son los arreglos principales.
- Los tamaños de ventana cambian a menudo: consulta la documentación de tu modelo exacto.

## Fuentes

Última verificación: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Preguntas frecuentes

### ¿La ventana de contexto es lo mismo que la memoria del modelo?

En términos generales, es la memoria de trabajo a corto plazo del modelo para la respuesta en curso. No es almacenamiento a largo plazo. Las funciones de memoria de algunas aplicaciones son una capa aparte que reinserta datos guardados en la ventana.

### ¿Una ventana más grande siempre da mejores respuestas?

No. Una ventana mayor permite incluir más material, pero las entradas muy largas pueden ser más lentas, más caras y a veces menos fiables con los detalles del medio. Un contexto enfocado suele ganar.

### ¿Por qué la IA ignoró mi primera instrucción?

O la conversación superó la ventana y se descartaron los mensajes más antiguos, o la instrucción quedó enterrada entre muchos mensajes posteriores. Repite las reglas clave y mantén los chats cortos.

### ¿Cómo sé cuánto de la ventana he usado?

Algunas aplicaciones y API muestran el uso. Si no, estima con la regla de unos cuatro caracteres por token o usa el contador de tokens de tu proveedor.

### ¿Puedo hacer la ventana más grande?

Por tu cuenta, no. Es una propiedad del modelo y a veces de tu plan. Lo que sí puedes es aprovecharla mejor o elegir un modelo con una ventana mayor.
