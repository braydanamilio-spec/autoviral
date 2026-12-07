---
id: prompts
title: Plantilla de prompt y análisis: de un prompt débil a uno sólido
description: Desmonta un prompt débil, reconstrúyelo con una plantilla de seis líneas y siete hábitos, y aprende a diagnosticar respuestas flojas de la IA con una tabla de síntomas y soluciones.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: prompts | plantilla de prompt | ingeniería de prompts | escritura con IA | solución de problemas
value: Un análisis real de un prompt antes y después que muestra qué cambio resuelve qué síntoma, además de una plantilla reutilizable de seis líneas.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: Comparación lado a lado de un prompt débil de una línea y un prompt mejorado, con los cuatro cambios que más importan.
---

La mayoría de las respuestas flojas de la IA vienen de un prompt escaso, no de un modelo débil. «Escribe una publicación sobre nuestra nueva app» son nueve palabras, y el modelo tiene que adivinar el público, la extensión, el tono y las funciones. Esta página desmonta ese prompt, lo reconstruye en cuatro pasos y muestra qué arregla cada uno.

![Un prompt de una línea, reconstruido en cuatro pasos|Antes y después. El prompt de la derecha aporta datos, público, formato y una salida para la información que falta.](/img/resources/prompt-template-cheat-sheet.svg)

## El análisis

### Antes

```
Write a post about our new app.
```

Lo que el modelo tiene que adivinar: quién lo lee, qué hace la app, cuánto dura la publicación, qué tono usar, qué afirmaciones están permitidas. Un modelo que tiene que adivinar suele producir una publicación larga y genérica con funciones que nunca construiste. Es un problema del prompt, y puedes arreglarlo sin cambiar de herramienta.

### Después

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

Es un ejemplo nuestro, escrito para esta página. El prompt tiene unas 100 palabras, así que cuesta unos cientos de tokens más que el de una línea. Consulta nuestra [guía rápida de tokens](@res:tokens) para ver cómo contarlos.

### Qué cambió y por qué

| Cambio | Dónde se ve | Por qué ayuda |
| --- | --- | --- |
| Datos aportados | el bloque «Facts» | El modelo no puede conocer tu producto. Sin datos, se los inventa. |
| Público nombrado | «small shops, not technical» | La elección de palabras, la extensión y el detalle siguen al lector. |
| Formato y límite | «90 words, three bullets» | Obtienes algo que puedes comprobar en segundos. |
| Una salida para los datos que faltan | «write UNKNOWN» | El modelo tiene una opción segura distinta de inventar. |

La línea del rol es el cambio más pequeño de la lista. Ayuda un poco con el tono. Los datos y la salida hacen el trabajo pesado.

## La plantilla, línea a línea

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Rol (Role).** Qué es: una descripción breve de quién debe ser el modelo. Por qué: fija el vocabulario y el nivel. Cómo comprobarlo: lee las dos primeras frases de la respuesta; ¿suenan como esa persona?
- **Objetivo (Goal).** Qué es: el propósito del resultado. Por qué: «anunciar» y «persuadir» llevan a borradores distintos. Cómo comprobarlo: ¿puedes decir en una frase para qué sirve la salida?
- **Contexto (Context).** Qué es: los datos y el material que el modelo no puede conocer. Por qué: sustituye las suposiciones por tus datos. Cómo comprobarlo: subraya cada afirmación de la respuesta y búscala en tu contexto.
- **Tarea (Task).** Qué es: lo único que hay que hacer. Por qué: las tareas mezcladas dan resultados mezclados. Cómo comprobarlo: ¿la respuesta hace exactamente un trabajo?
- **Formato (Format).** Qué es: estructura, extensión, tono. Por qué: hace que la salida se pueda comprobar y reutilizar. Cómo comprobarlo: cuenta las palabras y las viñetas.
- **Listón de calidad (Quality bar).** Qué es: reglas, más permiso para decir «desconocido». Por qué: reduce los datos inventados. Cómo comprobarlo: prueba quitando un dato a propósito y comprueba que la respuesta dice UNKNOWN.

## Los siete hábitos

1. **Indica el objetivo y el público.** Sin ellos, el modelo escribe para nadie en particular.
2. **Añade el contexto que el modelo no puede conocer.** Nombres, cifras, políticas, la fuente pegada.
3. **Describe el formato y la extensión exactos de la salida.** «Tabla de tres columnas», «150 palabras».
4. **Incluye uno o dos ejemplos cuando importe el estilo.** Una frase de muestra enseña el tono más rápido que los adjetivos.
5. **Divide la tarea grande en pasos.** Primero el esquema, luego el borrador, luego la edición. Comprueba cada paso antes del siguiente.
6. **Define cómo es lo bueno.** Incluye «di si no estás seguro».
7. **Itera con comentarios concretos.** «Acorta la segunda viñeta y quita la palabra "revolucionario"» es mejor que «inténtalo otra vez». Nuestra guía de ingeniería de prompts va más allá.

## Diagnostica una respuesta floja

| Síntoma | Solución |
| --- | --- |
| Demasiado genérica | Añade el público y un escenario concreto |
| Formato equivocado | Especifica la estructura y la extensión |
| Demasiado larga | Fija un número de palabras o de elementos |
| Datos inventados | Aporta el texto fuente; permite «desconocido» |
| Ignora una regla | Ponla al final, breve y explícita |
| Inconsistente | Añade un ejemplo y una lista de verificación |

## Errores frecuentes

- Pegar un documento largo y preguntar algo vago sobre él.
- Dar cinco objetivos en un solo prompt.
- Describir el estilo solo con adjetivos («profesional pero divertido») y sin ejemplo.
- Pedir datos que el modelo no puede conocer y luego fiarse de la respuesta.
- Repetir el mismo prompt una y otra vez en lugar de cambiarlo.
- Tomar una respuesta afortunada como prueba. Ejecuta un prompt varias veces antes de confiar en él.

## Para ir más a fondo

**El orden importa.** Poner primero un texto fuente largo y después la pregunta suele funcionar mejor que al revés. La [visión general de ingeniería de prompts](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) de Anthropic es la referencia principal para patrones como instrucciones claras, ejemplos y etiquetas estructuradas.

**Las instrucciones reutilizables van en un prompt del sistema.** Si pegas el mismo rol y las mismas reglas cada vez, pásalos a un prompt del sistema. Consulta los prompts del sistema explicados. El texto estable también se puede guardar en la caché; consulta [prompt caching](@guide:caching).

**Prueba los prompts como código.** Guarda cinco entradas reales y la salida que esperas. Vuelve a ejecutarlas tras cada edición del prompt. Un cambio que arregla un caso puede romper otro, y solo lo ves con un conjunto de pruebas fijo.

**Cuándo esto no se aplica:** las preguntas factuales breves no necesitan plantilla. Para un rápido «¿qué significa este error?», basta una frase normal. Especificar de más también puede volver rígida la salida, así que elimina las líneas que no ayuden.

## Preguntas frecuentes

### ¿Necesito una línea de rol siempre?

No. A menudo ayuda con el tono, pero los datos, el formato y la salida para la información que falta suelen importar más.

### ¿Cuánto debe durar un prompt?

Lo que necesite para llevar los datos y las restricciones, y no más. El ejemplo de arriba tiene unas 100 palabras.

### ¿Por qué el modelo sigue añadiendo datos que no le di?

Los modelos rellenan los huecos por defecto. Di «usa solo los datos de arriba» y permite UNKNOWN. Después verifica tú mismo las afirmaciones importantes. Nuestra [guía de alucinaciones](@guide:hallucination) explica por qué ocurre.

### ¿Puedo usar la misma plantilla en cualquier herramienta de IA?

Sí, es texto plano. Cada herramienta trata las entradas largas y las instrucciones de forma algo distinta, así que prueba con un ejemplo real.

### ¿Es seguro pegar datos de la empresa en un prompt?

No siempre. Comprueba cómo usa tu herramienta tus conversaciones antes de pegar nada privado. Nuestra [guía de seguridad](@guide:safety) cubre lo básico.

## Fuentes

Última verificación: 2026-12-02.

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## Relacionados

- [Escribe mejores prompts](@guide:prompts)
- Guía de ingeniería de prompts
- Los prompts del sistema explicados
- [Mitos sobre los tokens y cómo contarlos](@res:tokens)
- [Las alucinaciones de la IA explicadas](@guide:hallucination)

## Lista para imprimir {#print}

### Plantilla para completar

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Siete hábitos

- [ ] Indiqué el objetivo y el público.
- [ ] Añadí el contexto que el modelo no puede conocer.
- [ ] Describí el formato y la extensión exactos de la salida.
- [ ] Incluí uno o dos ejemplos cuando importa el estilo.
- [ ] Dividí la tarea grande en pasos.
- [ ] Definí cómo es lo bueno, incluido «di si no estás seguro».
- [ ] Iteraré con comentarios concretos, no solo con «inténtalo otra vez».

### Diagnostica una respuesta floja

- [ ] Demasiado genérica: añadí el público y un escenario concreto.
- [ ] Formato equivocado: especifiqué la estructura y la extensión.
- [ ] Demasiado larga: fijé un número de palabras o de elementos.
- [ ] Datos inventados: aporté el texto fuente y permití «desconocido».
- [ ] Ignora una regla: la puse al final, breve y explícita.
- [ ] Inconsistente: añadí un ejemplo y una lista de verificación.

### Antes de enviar

- [ ] Sin contraseñas, datos privados de clientes ni archivos confidenciales.
- [ ] Sé cómo usa esta herramienta mis conversaciones.
- [ ] Verificaré yo mismo los datos importantes.
