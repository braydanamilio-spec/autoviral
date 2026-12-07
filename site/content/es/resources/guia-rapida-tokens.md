---
id: tokens
title: Los tokens de la IA, explicados: mitos, hechos y cómo contarlos
description: Qué es un token de IA, cómo estimarlo (unos 4 caracteres o 0,75 palabras) y seis mitos que hacen que los chats cuesten más, con ejemplos de recuento resueltos.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: tokens | ventana de contexto | coste | prompt caching | recuento
value: Seis mitos comunes sobre los tokens, cada uno con un recuento resuelto que puedes repetir, más una lista de verificación de diez puntos para ahorrar.
image: /img/resources/tokens-cheat-sheet.svg
image_alt: Gráfico de barras que muestra cómo los tokens de entrada crecen de 3050 a 3750 a lo largo de tres turnos de un mismo chat, con la regla práctica de tokens en inglés.
---

Una amiga pega un informe de tres páginas en un chat y hace tres preguntas cortas. Cree que gastó unos cientos de tokens. En muchas configuraciones de chat envió unos 10.200 tokens de entrada, porque cada turno llevaba el informe otra vez. Las cifras de abajo son un ejemplo con supuestos declarados, no una medición de ningún producto concreto.

![Los tokens de entrada crecen con cada turno de un chat|Ejemplo: un informe de 3000 tokens más tres preguntas cortas. Ilustración, no una medición.](/img/resources/tokens-cheat-sheet.svg)

Esta página repasa seis mitos sobre los tokens. Cada uno tiene el hecho, un recuento que puedes repetir y cómo comprobarlo tú mismo. Al final hay una lista imprimible.

## Primero, qué es un token

Un token es un trozo de texto que el modelo lee o escribe. Puede ser una palabra entera, parte de una palabra, un signo de puntuación o un fragmento de código. Un programa llamado tokenizador corta tu texto en estos trozos antes de que el modelo lo vea. Consulta nuestra [guía de los LLM en lenguaje sencillo](@guide:llm-explained) para ver dónde encaja.

Para el inglés corriente, una regla aproximada basta para planificar:

| Elemento | Tokens aproximados |
| --- | --- |
| 1 token | unos 4 caracteres o 0,75 palabras |
| 100 palabras | de 130 a 140 |
| 1 página (500 palabras) | de 650 a 700 |
| 1000 palabras | de 1300 a 1400 |

Son estimaciones. Los recuentos exactos dependen del modelo, porque cada familia de modelos tiene su propio tokenizador.

## Mito 1: «Un token es una palabra»

**Lo cierto:** un token suele ser más pequeño o más grande que una palabra. Las palabras cortas comunes suelen ser un solo token. Las palabras largas o raras se dividen en varias piezas. Los números, los emojis y el código se dividen mucho a menudo.

**Cuéntalo:** toma 1000 palabras en inglés. Con 0,75 palabras por token, divide: 1000 / 0,75 = unos 1333 tokens. Coincide con la tabla.

**Verifica:** pega tu propio texto en el contador de tokens de tu proveedor. Anthropic documenta el [recuento de tokens](https://docs.anthropic.com/en/docs/build-with-claude/token-counting) y OpenAI ofrece una [página de tokenizador](https://platform.openai.com/tokenizer) para sus modelos.

## Mito 2: «Solo cuenta lo que escribo yo»

**Lo cierto:** cuentan los dos lados: los tokens de entrada (lo que envías) y los tokens de salida (lo que escribe el modelo). Los proveedores suelen tarifarlos por separado. Consulta la página de precios vigente de tu proveedor para ver las tarifas reales.

**Cuéntalo:** envías un encargo de 500 palabras (unos 675 tokens) y recibes una respuesta de 800 palabras (unos 1075 tokens). Ese turno usó unos 1750 tokens en total, y más de la mitad fueron la respuesta.

**Verifica:** la mayoría de las API devuelven un campo de uso con los recuentos de entrada y de salida de cada llamada. En una app de chat, busca un indicador de uso o de contexto si existe.

## Mito 3: «Cada mensaje nuevo empieza de cero»

**Lo cierto:** el modelo no tiene memoria entre llamadas. Para mantener una conversación, la app vuelve a enviar los mensajes anteriores. Por eso cada turno tiende a ser mayor que el anterior.

**Ejemplo resuelto (nuestros supuestos).** Un informe de 3000 tokens. Cada pregunta tiene 50 tokens. Cada respuesta tiene 300 tokens. La app reenvía todo en cada turno y no acorta el historial.

| Turno | Qué se envía | Tokens de entrada | Salida |
| --- | --- | --- | --- |
| 1 | informe + pregunta | 3050 | 300 |
| 2 | turno 1 (entrada + respuesta) + pregunta nueva | 3400 | 300 |
| 3 | turno 2 (entrada + respuesta) + pregunta nueva | 3750 | 300 |
| Total | | 10.200 | 900 |

Si hubieras empezado un chat nuevo con solo la sección que necesitabas (digamos 500 tokens), tres turnos costarían mucho menos. Algunas apps recortan o comprimen los mensajes antiguos, así que tus totales reales pueden ser distintos.

**Verifica:** llama a la API dos veces y compara los recuentos de entrada que informa, o mira el medidor de contexto si tu app lo tiene.

## Mito 4: «Una ventana de contexto más grande significa que debo llenarla»

**Lo cierto:** la ventana de contexto es el máximo que un modelo puede manejar en una conversación, entrada y salida juntas. Es un límite, no un objetivo. Una ventana más llena cuesta más y es más lenta, y el pasaje relevante puede perderse entre el resto. La [documentación sobre ventanas de contexto](https://platform.claude.com/docs/en/build-with-claude/context-windows) de Anthropic explica qué llena la ventana. Nuestra [guía de la ventana de contexto](@guide:context) cubre el lado práctico.

**Cuéntalo:** supón que tu ventana es de 200.000 tokens. Un libro de 600 páginas, a unos 650 tokens por página, tiene unos 390.000 tokens. No cabe. Un capítulo de 10 páginas (unos 6500 tokens) cabe de sobra y suele dar una respuesta más precisa.

**Verifica:** haz una pregunta cuya respuesta esté en medio de un texto largo pegado y comprueba si el modelo la encuentra. Después repite con solo la parte relevante.

## Mito 5: «Otros idiomas y el código cuestan lo mismo»

**Lo cierto:** la regla de los 4 caracteres es para prosa en inglés. Muchos otros idiomas, el código fuente, el JSON y las tablas suelen necesitar más tokens para el mismo significado. El tamaño de la diferencia depende del tokenizador, así que no damos un multiplicador fijo.

**Cuéntalo:** no adivines. Toma el mismo párrafo en dos idiomas y pasa ambos por el contador. Compara los totales.

**Verifica:** cuenta siempre tus datos reales cuando el trabajo sea grande o se repita.

## Mito 6: «El razonamiento y las herramientas son gratis»

**Lo cierto:** algunos modelos gastan tokens en razonamiento interno antes de la respuesta visible. Las llamadas a herramientas y sus resultados también entran en el contexto. Consulta la documentación de tu proveedor para ver cómo se facturan y se cuentan en el modelo que uses.

**Cuéntalo:** un agente que llama cinco veces a una herramienta de búsqueda, con unos 800 tokens por resultado, añade unos 4000 tokens antes de escribir nada. Consulta nuestra [guía de los agentes de IA](@guide:agents) para ver cómo crecen los bucles.

**Verifica:** lee los campos de uso tras una ejecución con herramientas, no solo el texto visible.

## Errores comunes

- Estimar solo a partir de la respuesta visible y olvidar el historial reenviado.
- Pegar un documento completo cuando hace falta una sola sección.
- Mantener un chat abierto durante días con temas sin relación.
- Fiarse de la regla de los 4 caracteres para código, tablas o texto que no está en inglés.
- Recortar tokens con tanta dureza que el prompt pierde contexto que el modelo necesita. Menos tokens no siempre es mejor; mejor es menos tokens, pero mejores.

## Para ir más a fondo

**Los tokenizadores son distintos.** El mismo texto da recuentos diferentes con modelos diferentes, así que un presupuesto hecho con un tokenizador puede desviarse con otro. Cuenta con el tokenizador del modelo al que vas a llamar.

**El caching cambia el precio de la entrada repetida.** Si envías las mismas instrucciones o el mismo documento largo en cada llamada, el [prompt caching](@guide:caching) puede rebajar el coste de la parte repetida. La compatibilidad, los tamaños mínimos y los límites de tiempo varían según el proveedor, así que lee la documentación vigente. Consulta la [documentación de prompt caching de Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Recuperación en lugar de pegar.** Si la fuente es grande, la [recuperación (RAG)](@guide:rag) envía solo los pasajes que importan para cada pregunta.

**Elección del modelo.** Un modelo más pequeño suele bastar para tareas simples. Nuestra [guía para elegir un modelo](@guide:choosing-an-ai-model) ofrece un método de decisión.

**Cuándo este consejo no se aplica.** Si usas un plan de chat de tarifa plana y nunca llamas a una API, puede que no pagues por token. El límite de contexto y la velocidad siguen aplicándose.

## Preguntas frecuentes

### ¿Cuántos tokens son 1000 palabras?

En prosa en inglés, de 1300 a 1400. Tómalo como una estimación y cuenta con la herramienta de tu proveedor cuando importe.

### ¿Pago por tokens que no veo?

Posiblemente. El historial reenviado, las instrucciones del sistema, los resultados de herramientas y el razonamiento pueden contar. Revisa los campos de uso que devuelve tu proveedor.

### ¿Un prompt más corto da siempre una mejor respuesta?

No. Recorta el texto repetido e irrelevante, pero conserva los datos que el modelo no puede conocer. Nuestra [guía de hábitos de prompts](@guide:prompts) muestra qué conservar.

### ¿Por qué mi chat largo empeora con el tiempo?

El contexto se llena de material antiguo y los datos clave pueden perderse. Resume el hilo y después empieza un chat nuevo con el resumen.

### ¿Un token es lo mismo en todos los modelos?

No. Cada familia de modelos tiene su propio tokenizador y sus propias reglas de recuento.

## Fuentes

Última verificación: 2026-12-02.

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## Relacionado

- [¿Qué son los tokens? El artículo completo](@guide:tokens)
- [La ventana de contexto, explicada](@guide:context)
- [El prompt caching, explicado](@guide:caching)
- [Análisis de un prompt: de malo a bueno](@res:prompts)
- [RAG para principiantes](@guide:rag)

## Lista imprimible {#print}

### Qué es un token

- [ ] Un token es un trozo de texto: una palabra, parte de una palabra, un signo de puntuación o un fragmento de código.
- [ ] Se cuentan tanto los tokens de entrada (lo que envío) como los de salida (lo que escribe el modelo).
- [ ] Ventana de contexto = el máximo de tokens en una conversación, sumando entrada y salida.

### Regla práctica (texto en inglés)

- [ ] 1 token son unos 4 caracteres o 0,75 palabras.
- [ ] 100 palabras son de 130 a 140 tokens; 1 página (500 palabras), de 650 a 700; 1000 palabras, de 1300 a 1400.
- [ ] Otros idiomas, el código y los datos con mucho formato suelen necesitar más; uso el contador de tokens de mi proveedor para obtener cifras exactas.

### Ahorro

- [ ] Empiezo un chat nuevo cuando cambia el tema.
- [ ] Pido un formato y una longitud de salida concretos.
- [ ] Pego solo la parte relevante de un documento.
- [ ] Quité firmas, encabezados repetidos y texto de relleno.
- [ ] Sustituí las explicaciones largas por una lista breve de puntos.
- [ ] Reutilizo las instrucciones estables con prompt caching cuando mi proveedor lo admite.
- [ ] Uso un modelo más pequeño para las tareas simples.
- [ ] Comprobé el recuento real de tokens en los trabajos importantes o costosos.
- [ ] Sé que el razonamiento y los resultados de herramientas pueden añadir tokens.
- [ ] Le pedí al modelo que resumiera los hilos largos antes de continuar.

### Recuerda

- [ ] Menos tokens, pero mejores: un prompt centrado suele costar menos y dar una respuesta mejor.
