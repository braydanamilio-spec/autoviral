---
id: rag
title: Crea un RAG diminuto con tus propios documentos y pruébalo
description: Crea un RAG diminuto en unas 25 líneas de Python, ejecuta un conjunto de 17 preguntas de prueba y mira dónde falla la recuperación: 11 de 12 preguntas literales aciertan, 0 de 5 paráfrasis.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: rag | recuperación | conjunto de prueba | fragmentación | embeddings | evaluación
value: Un recuperador ejecutable de 25 líneas, un conjunto de 17 preguntas de prueba con nuestros resultados reales y una forma de distinguir los fallos de recuperación de los fallos de generación.
image: /img/resources/rag-starter-checklist.svg
image_alt: Flujo de documentos a fragmentos, índice y mejores resultados, con puntuaciones de prueba de 11 de 12 para las preguntas literales y 0 de 5 para las parafraseadas.
---

Creamos un RAG pequeño sobre tres documentos cortos y le hicimos 17 preguntas. En 12 preguntas que reutilizaban las palabras de los propios documentos, el fragmento correcto salió primero 11 veces. En 5 preguntas que decían lo mismo con otras palabras, salió primero **0 veces**. Esa diferencia es la verdadera lección del RAG: montar el flujo es fácil, y el conjunto de prueba es lo que te dice si funciona.

![Flujo de un RAG diminuto y nuestros resultados de prueba|Documentos, fragmentos, índice, mejores resultados y la puntuación de las 17 preguntas](/img/resources/rag-starter-checklist.svg)

Este es un miniproyecto. Vas a crear el recuperador, escribir un conjunto de prueba, leer los resultados y decidir qué cambiar. Si prefieres empezar por el concepto, lee [RAG para principiantes](@guide:rag). Si quieres un tutorial completo con un manual, consulta [el tutorial paso a paso de RAG](@guide:rag-hands-on-tutorial).

## Por qué empezar con una versión diminuta

RAG significa que, antes de que el modelo responda, tu código busca el texto más relevante y lo pone en el prompt. La mayoría de los fallos ocurren en esa búsqueda, no en el modelo. Una versión diminuta te deja ver cómo falla la búsqueda, con datos tan pequeños que puedes leerlos tú mismo.

**Nuestro conjunto de documentos.** Las tres listas de verificación originales de esta familia de recursos (RAG, ventana de contexto, prompt caching), tal como eran antes de esta reescritura. Tras dividirlas en los encabezados `##` y descartar las secciones de menos de 8 palabras, nos quedaron **16 fragmentos** y unas 450 palabras de contenido. Es poco, pero es texto real con solapamiento real entre temas (los tres mencionan «prompt», «pregunta» y «respuesta»), y eso es lo que hace difícil la recuperación.

## Paso 1: decide si necesitas RAG

- **El material es demasiado grande para pegarlo en cada prompt.** Por qué: pegarlo es más sencillo y a menudo mejor. Cómo comprobarlo: cuenta los tokens (unos 100 tokens por cada 75 palabras en inglés, según el [artículo de ayuda de OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Si todo cabe en la ventana de tu modelo con espacio para la respuesta, pégalo y para ahí. Consulta [prompting frente a RAG frente a fine-tuning](@res:choose-approach).
- **Un caso de uso pequeño y real.** Por qué: «conversar con todos nuestros documentos» no se puede probar. Cómo comprobarlo: puedes escribir 20 preguntas para ese caso.
- **Quién puede ver qué documentos.** Por qué: la recuperación ignora los permisos si no los añades. Cómo comprobarlo: elige dos usuarios con derechos distintos y comprueba que un fragmento de un archivo restringido nunca llega al prompt del otro usuario.

## Paso 2: prepara y divide

Primero limpia: quita menús, duplicados y versiones antiguas. Después divide por encabezados y párrafos, con un pequeño solapamiento si las secciones son largas. Cada fragmento conserva el nombre de su archivo y su encabezado, para que una respuesta pueda citarlo. Nuestro script lo hace en pocas líneas.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Ejecutamos esto el 2026-12-02 con Python 3. Puntúa los fragmentos por las palabras compartidas, ponderadas por su rareza (una puntuación al estilo TF-IDF). **No usa embeddings**, así que es un recuperador por palabras clave. Es deliberado: es la línea base que debe superar un modelo de embeddings.

## Paso 3: crea embeddings y guárdalos (la versión real)

En un RAG de producción sustituyes `score` por esto: conviertes cada fragmento en un embedding una sola vez con un único modelo de embeddings, guardas los vectores en un índice, conviertes cada pregunta en un embedding con **el mismo modelo** y tomas los fragmentos más cercanos. Mezclar dos modelos da distancias sin sentido. Cómo comprobarlo: guarda el nombre del modelo junto al índice y rechaza las consultas hechas con otro distinto.

## Paso 4: responde a partir de los pasajes

Envía al modelo los 3 a 5 mejores fragmentos con instrucciones estrictas. Usa la búsqueda híbrida (palabras clave más vectores) si importan los términos exactos, como los códigos de producto. El prompt:

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

Cómo comprobarlo: haz una pregunta cuya respuesta no esté en tus documentos. La respuesta correcta es «No he podido encontrarlo». Si el modelo responde igualmente, ajusta el prompt antes de tocar nada más.

## Paso 5: el conjunto de prueba y nuestros resultados

Escribe 20 preguntas con una respuesta conocida y una fuente conocida. Nosotros escribimos 17: 12 que reutilizan las palabras de los documentos y 5 paráfrasis. Para cada una anotamos la posición del fragmento correcto.

| Conjunto de preguntas | Preguntas | Fragmento correcto en 1.er lugar | Fragmento correcto entre los 3 primeros |
| --- | --- | --- | --- |
| Literales (reutilizan palabras del documento) | 12 | 11 | 12 |
| Parafraseadas (mismo significado, otras palabras) | 5 | 0 | 1 |

Cuatro de las paráfrasis y dónde quedaron:

| Pregunta | Fragmento correcto | Posición obtenida (de 16) |
| --- | --- | --- |
| ¿Qué cosas se facturan contra mi presupuesto de tokens? | Qué llena la ventana | 6 |
| Mi factura no bajó después del cambio, ¿qué hago ahora? | Comprobar (caching) | 12 |
| ¿Cómo evito que el bot se invente cosas? | Prompt para el paso de generación | 16 |
| ¿Es seguro entregar esto a los clientes? | Lanzamiento | 15 |

Posición 16 de 16: el fragmento correcto quedó el último. Son **problemas de recuperación**: el pasaje correcto nunca llegó al modelo, así que ningún cambio de prompt puede arreglarlos. Marca cada fallo como de recuperación (fragmentos equivocados) o de generación (fragmentos correctos, mala respuesta). La solución depende de cuál sea.

**Salvedad.** Escribimos las 12 preguntas literales después de leer los fragmentos, así que esa puntuación es optimista. Los usuarios reales suenan más como las paráfrasis.

## Paso 6: cambia una sola cosa a la vez

Próximos experimentos, en este orden, cada uno repetido con las mismas 17 preguntas:

1. Sustituye la puntuación por palabras clave por embeddings. Las paráfrasis deberían mejorar.
2. Añade la búsqueda híbrida, para que los términos exactos sigan coincidiendo.
3. Prueba distintos tamaños de fragmento. Demasiado pequeños pierden contexto; demasiado grandes diluyen la coincidencia.
4. Añade un re-ranker sobre los 10 primeros para elegir los 3 mejores.
5. Solo entonces edita el prompt.

Si un cambio ayuda a un conjunto y perjudica a otro, conserva el ajuste anterior. Si cambias dos cosas a la vez, no sabrás cuál funcionó.

## Antes de lanzar

Muestra las fuentes a los usuarios, dales una forma de avisar de una mala respuesta, elimina o etiqueta las versiones antiguas de los documentos y revisa la política de privacidad de cada proveedor implicado. La lista imprimible de abajo tiene el conjunto completo.

## Errores frecuentes

- Probar con preguntas copiadas de los documentos y luego fiarse de la puntuación.
- Cambiar la fragmentación y el prompt en la misma ejecución.
- Dejar versiones antiguas de los documentos en el índice.
- Ocultar las fuentes: sin una cita, nadie puede comprobar una respuesta.
- Saltarse la prueba de «no encontrado», de modo que el bot inventa respuestas.

## Para ir más a fondo

**Métricas.** Los números de arriba son la tasa de acierto en k (si el fragmento correcto está entre los k primeros). Si hay varios fragmentos relevantes por pregunta, añade la exhaustividad (recall) en k y una puntuación sensible a la posición. Mantenlas separadas de la calidad de las respuestas, que requiere evaluación humana o con rúbrica.

**Recuperación contextual.** La [publicación de Anthropic sobre recuperación contextual](https://www.anthropic.com/news/contextual-retrieval) describe cómo añadir un breve contexto específico de cada fragmento antes de calcular el embedding, para reducir los fallos por contexto perdido. Pruébalo con tu propio conjunto; no des por hecho que las mejoras se trasladan.

**Seguridad.** El texto recuperado es una entrada no fiable. Un documento puede contener instrucciones dirigidas al modelo, y los fragmentos de archivos restringidos deben filtrarse antes de que lleguen al prompt.

**Cuándo nuestro consejo no se aplica.** Si tus datos caben en la ventana, si necesitas respuestas exactas de una base de datos (usa SQL) o si necesitas una habilidad nueva en lugar de datos nuevos, probablemente RAG no es la herramienta adecuada.

## Preguntas frecuentes

### ¿Cuántas preguntas de prueba necesito?

Empieza con 20: bastantes para ver un patrón, pocas para corregirlas a mano. Más adelante añade al conjunto cada fallo real de un usuario.

### ¿Un recuperador por palabras clave es RAG «de verdad»?

El paso de recuperación puede ser por palabras clave, vectorial o híbrido. Nuestra versión por palabras clave es una línea base que superar, no una recomendación.

### ¿Por qué falló la recuperación si la respuesta estaba en los documentos?

La pregunta y el pasaje comparten significado, pero no palabras. Los embeddings, la búsqueda híbrida y mejores títulos de fragmento suelen ayudar. Mide en lugar de adivinar.

### ¿Necesito una base de datos vectorial?

Para unos cientos de fragmentos bastan un archivo y un índice en memoria. Pasa a una base de datos vectorial cuando el tamaño o la velocidad te obliguen.

### ¿Puede el RAG acabar por completo con las alucinaciones?

No. Las reduce al darle fuentes al modelo, pero el modelo aún puede interpretar mal los pasajes. Las citas permiten que los lectores lo comprueben. Consulta [las alucinaciones de la IA, explicadas](@guide:hallucination).

## Fuentes

Última verificación: 2026-12-02.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OpenAI API docs: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Nuestros números de prueba proceden de nuestra propia ejecución del script anterior el 2026-12-02. Valen solo para ese conjunto diminuto de documentos.

## Relacionado

- [RAG para principiantes: respuestas a las preguntas de un escéptico](@guide:rag)
- [Tutorial de RAG paso a paso](@guide:rag-hands-on-tutorial)
- [Prompting frente a RAG frente a fine-tuning](@res:choose-approach)
- [La ventana de contexto, explicada](@guide:context)
- [Solución de problemas de la ventana de contexto](@res:context)

## Lista imprimible {#print}

### Decide

- [ ] El material es demasiado grande para pegarlo en cada prompt.
- [ ] Elegí un caso de uso pequeño y real (por ejemplo, unas preguntas frecuentes o un manual).
- [ ] Sé quién puede ver cada documento (reglas de acceso).

### Prepara el conocimiento

- [ ] Documentos reunidos y limpios (sin menús ni duplicados).
- [ ] Divididos en fragmentos por títulos y párrafos, con un pequeño solapamiento.
- [ ] Cada fragmento conserva su título y su fuente para poder citarlo.
- [ ] Embeddings creados con un único modelo de embeddings, usado tanto para los fragmentos como para las preguntas.
- [ ] Fragmentos y embeddings guardados en un índice (base de datos vectorial o base de datos con búsqueda vectorial).

### Responde

- [ ] La pregunta se convierte en embedding con el mismo modelo.
- [ ] Se recuperan los 3 a 5 mejores fragmentos (prueba la búsqueda híbrida para términos exactos).
- [ ] El prompt dice: responde solo con los pasajes, cita [n], avisa si no lo encuentras.

### Prueba

- [ ] 20 preguntas de prueba con respuestas conocidas y páginas de origen.
- [ ] Cada resultado marcado como correcto, parcialmente correcto o incorrecto.
- [ ] En cada fallo anoté si fue un problema de recuperación o de generación.
- [ ] Cambio una sola cosa a la vez: tamaño de fragmento, búsqueda híbrida, re-ranking, prompt.

### Lanzamiento

- [ ] Los usuarios pueden ver las fuentes.
- [ ] Hay una forma de avisar de una mala respuesta.
- [ ] Las versiones antiguas de los documentos están eliminadas o etiquetadas.
- [ ] Revisé las políticas de privacidad de todos los proveedores implicados.
