---
id: context
title: Por qué la IA olvidó tus instrucciones: solución de problemas de la ventana de contexto
description: Por qué un chat largo empeora: cinco síntomas, sus causas y soluciones, además de un prompt de traspaso de 200 palabras y la aritmética de tokens de un chat típico de 20 turnos.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: ventana de contexto | chat largo | olvido | resumen de traspaso | tokens | documentos largos
value: Una tabla de síntomas y soluciones para chats largos y pegados grandes, un prompt de traspaso listo para copiar y la aritmética de tokens que muestra por qué la mayoría de los «olvidos» no son una ventana llena.
image: /img/resources/context-window-checklist.svg
image_alt: Tabla que relaciona cinco síntomas de un chat largo con la IA, como una regla ignorada o una respuesta cortada, con su causa probable y su solución.
---

Tu chat fue genial durante diez minutos. Luego la IA dejó de seguir tu formato, se repitió o ignoró la última página de tu documento. La suposición habitual es «la ventana está llena». A menudo no lo está. Un chat de 20 turnos con un documento de 6000 palabras pegado suma unos 17.000 tokens (mostramos la aritmética más abajo), muy por debajo de los límites de la mayoría de los modelos actuales. La causa suele ser el desorden, la posición o la deriva, y cada una tiene una solución distinta.

![Síntomas de un chat largo, sus causas y soluciones|Cinco síntomas con su causa y su solución](/img/resources/context-window-checklist.svg)

Usa esta página como un manual de reparación: busca el síntoma, comprueba la causa, aplica la solución y después verifica. Para el contexto general, lee [la ventana de contexto explicada](@guide:context).

## Primero, qué hay en la ventana

La ventana de contexto es todo lo que el modelo lee para una respuesta. Cada parte de abajo cuenta, y la respuesta que esperas también ocupa espacio.

| Parte | ¿Cuenta? |
| --- | --- |
| Instrucciones del sistema | Sí |
| Todos los mensajes anteriores | Sí |
| Archivos pegados o adjuntos | Sí |
| Resultados de herramientas y de búsqueda | Sí |
| La respuesta que se está escribiendo | Sí |

El tamaño de la ventana varía según el modelo y el plan, y cambia a menudo. La [documentación sobre ventanas de contexto](https://platform.claude.com/docs/en/build-with-claude/context-windows) de Anthropic indica límites distintos para modelos distintos, así que comprueba el modelo exacto que usas. Algunas apps también recortan o resumen los mensajes antiguos sin avisarte; si el comportamiento cambia de golpe, sospecha también de eso.

## Síntoma 1: «Ignoró la última parte de mi documento»

**Causa probable:** pegaste mucho más de lo que la tarea necesitaba, así que la parte útil queda en medio de una entrada larga. Liu et al. ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) comprobaron que los modelos usan la información de forma menos fiable cuando está en medio de una entrada larga que al principio o al final.

**Solución:**

- Pregúntate: ¿necesito todo el documento o una sola sección? Pega la sección.
- Quita el relleno: encabezados, firmas, texto repetido.
- Indica el objetivo y el formato de salida en una o dos frases.
- Pon la pregunta junto al material, o repítela después. La [guía de prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) de Anthropic sugiere, para entradas largas, colocar primero los documentos largos y la consulta al final, y dice que esto puede mejorar la calidad en sus pruebas. Tómalo como una pista que debes verificar en tu tarea.

**Cómo confirmarlo:** haz una pregunta cuya respuesta esté solo en la sección del medio. Si sigue fallando, divide el documento y pregunta una vez por sección.

## Síntoma 2: «Dejó de seguir mi instrucción inicial»

**Causa probable:** las instrucciones del turno 1 compiten con todo lo que se ha dicho después. Una regla dada una sola vez, mucho antes, se pierde con facilidad.

**Solución:** repite la regla en una línea corta al principio de tu siguiente mensaje. Para las reglas que necesitas siempre, ponlas en un prompt del sistema o en las instrucciones de un proyecto en lugar de en el chat. Consulta los prompts del sistema explicados.

**Cómo confirmarlo:** tras repetirla, pide un resultado de prueba y compruébalo. Si la regla vuelve a funcionar durante unos turnos, la causa era la deriva.

## Síntoma 3: «El chat se alargó y la calidad empeoró»

**Causa probable:** deriva de tema. El chat contiene tres asuntos, y el detalle antiguo desvía las respuestas.

**Solución:**

- ¿Sigue siendo el mismo tema? Si no, empieza un chat nuevo.
- ¿Pasaste de unos 20 turnos? Pide un resumen y continúa en un chat nuevo. Los 20 son nuestra regla empírica, no un límite documentado.
- Usa el prompt de traspaso de abajo.

**Cómo confirmarlo:** en el chat nuevo, haz una pregunta que necesite las decisiones antiguas. Si el resumen es bueno, la respuesta coincide.

### El resumen de traspaso de 200 palabras

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Pega el resultado como primer mensaje de un chat nuevo. Léelo antes de pegarlo: un resumen erróneo lleva un dato erróneo al chat nuevo.

## Síntoma 4: «La respuesta se cortó a la mitad»

**Causa probable:** la entrada y la salida comparten la ventana. Un pegado enorme deja poco espacio para una respuesta larga.

**Solución:** deja espacio para una respuesta larga: acorta la entrada o pide la salida por partes («escribe primero las secciones 1 a 3»). **Cómo confirmarlo:** la respuesta ahora termina con un final normal, no a mitad de frase.

## Síntoma 5: «Se repite o se contradice»

**Causa probable:** los mensajes anteriores contienen las dos versiones de una decisión (el borrador uno y el borrador dos), y el modelo no tiene motivo para preferir la última.

**Solución:** di cuál es la definitiva: «Ignora el borrador 1. La versión 3 es la vigente». O empieza un chat nuevo solo con el texto final.

## Ejemplo resuelto: ¿cuánto pesa un chat de 20 turnos?

Supuestos (nuestros, a modo de ilustración): tus mensajes tienen de media 80 palabras, las respuestas 250 palabras, pegaste un documento de 6000 palabras, y 100 tokens son unas 75 palabras en inglés (el [artículo de ayuda](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) de OpenAI). Los tokenizadores reales varían, así que tómalo como una estimación.

- Palabras por turno: 80 + 250 = 330, así que 20 turnos son 6600 palabras.
- Suma el documento: 6600 + 6000 = 12.600 palabras.
- Tokens: 12.600 / 0,75 = **16.800 tokens**.

Si la ventana de tu modelo es de 200.000 tokens, eso es un 8,4 %. No se ha caído nada de la ventana. Así que aquí el «se olvidó» tiene que ver con la atención y el desorden, no con la capacidad. Recortar el documento a la única sección relevante de 1500 palabras reduciría el total a 8100 palabras, unos 10.800 tokens.

## Errores frecuentes

- Empezar la respuesta con «la ventana está llena» antes de medir.
- Seguir con un chat que mezcla varios trabajos.
- Pegar un informe entero para una pregunta sobre una sola tabla.
- Fiarse de un resumen de traspaso sin leerlo.
- Suponer que una ventana grande anunciada implica la misma calidad en toda ella.

## Para ir más a fondo

**Coste y velocidad.** Cada turno reenvía todo el historial, así que un chat largo cuesta más en cada turno y responde más despacio. Si la parte inicial es idéntica entre peticiones, [prompt caching](@guide:caching) puede abaratar ese prefijo repetido.

**Herramientas y resultados de búsqueda.** Los agentes llenan la ventana con la salida de las herramientas. Pide a las herramientas resultados pequeños, y borra o resume los antiguos.

**Recuperación en lugar de pegar.** Si sigues necesitando partes de un corpus grande, el [RAG](@guide:rag) envía solo los fragmentos relevantes cada vez.

**Cuándo esto no se aplica:** si tu herramienta gestiona el contexto por ti (resúmenes automáticos, funciones de memoria), algunos pasos ya están hechos. Consulta su documentación. La cifra de 20 turnos y el límite de 200 palabras son hábitos que nos funcionan, no especificaciones.

## Preguntas frecuentes

### ¿Cómo sé cuántos tokens he usado?

Usa el contador de tokens de tu proveedor o el campo de uso en la respuesta de la API. Las apps de chat a menudo no muestran nada, así que estima: 100 tokens son unas 75 palabras en inglés.

### ¿Debo empezar siempre un chat nuevo para cada tarea?

Para tareas no relacionadas, sí. Para una sola tarea conectada, mantén un chat y resume cuando se alargue.

### ¿Una ventana más grande arregla el olvido?

Elimina el límite duro, no los problemas de atención. La posición y el desorden siguen importando, así que mantén las entradas centradas.

### ¿Dónde pongo mi pregunta en un prompt largo?

Junto al material, o repetida después. Comprueba qué funciona mejor en tu propia tarea.

### ¿Es seguro el resumen de traspaso con datos privados?

Copia todo lo que contenía el chat. Quita lo que no pegarías en una herramienta nueva. Consulta [usar la IA de forma segura](@guide:safety).

## Fuentes

Última verificación: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

La aritmética de tokens es una estimación nuestra a partir de los supuestos indicados, no una medición.

## Relacionado

- [La ventana de contexto explicada](@guide:context)
- [Qué son los tokens](@guide:tokens)
- [Prompt caching explicado](@guide:caching)
- [RAG para principiantes](@guide:rag)
- [Crea un RAG diminuto y pruébalo](@res:rag)

## Lista imprimible {#print}

### Antes de pegar

- [ ] ¿Necesito todo el documento o solo una sección?
- [ ] ¿Quité el relleno (encabezados, firmas, texto repetido)?
- [ ] ¿Escribí el objetivo y el formato de salida en una o dos frases?
- [ ] ¿La pregunta está junto al material o repetida después?

### Durante un chat largo

- [ ] ¿Sigue siendo el mismo tema? Si no, empieza un chat nuevo.
- [ ] ¿El modelo dejó de seguir una instrucción inicial? Repítela.
- [ ] ¿He usado más de unos 20 turnos? Pide un resumen.
- [ ] ¿Estoy dejando espacio para una respuesta larga?

### Cuando se alarga

- [ ] Usé el resumen de traspaso de 200 palabras y lo pegué como primer mensaje de un chat nuevo.
- [ ] Recuerdo qué llena la ventana: instrucciones, mensajes anteriores, archivos, resultados de herramientas y la respuesta.
- [ ] Revisé la documentación de mi modelo, porque el tamaño de la ventana varía y cambia a menudo.
