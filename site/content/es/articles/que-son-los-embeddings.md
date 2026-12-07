---
id: embeddings
title: ¿Qué son los embeddings? Una mini búsqueda por similitud ejecutable
seo_title: ¿Qué son los embeddings? Búsqueda por similitud
description: Los embeddings convierten texto en listas de números para comparar significados. Mira la similitud del coseno en Python puro, dónde falla y cómo probarla.
order: 215
category: basics
tags: embeddings|búsqueda semántica|similitud del coseno
tagkeys: embeddings|semantic-search|how-ai-works
flow: Texto>Modelo de embeddings>Vector>Comparar vectores>Resultados ordenados
glance: Embedding=una lista de números|Se compara con=similitud del coseno|Regla=el mismo modelo para todos los vectores
anchors: qué son los embeddings|embeddings explicados|ejemplo de similitud del coseno|búsqueda semántica para principiantes
sources: Curso intensivo de ML de Google: espacio de embeddings|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;Documentación de la API de OpenAI: embeddings vectoriales|https://developers.openai.com/api/docs/guides/embeddings;;Documentación de Claude: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: búsqueda semántica|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: modelos preentrenados|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Principiante
value: Un experimento ejecutable que contrasta embeddings de significado con vectores solo de ortografía, mostrando por qué compartir palabras no es significado, más un método para probar un modelo real.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un **embedding** es una lista de números que representa un fragmento de texto (o una imagen, u otro elemento), producida por un modelo de modo que los elementos con significado relacionado reciben listas cercanas entre sí. No es un resumen ni son las palabras mismas. Comparas dos listas con un poco de aritmética, y la puntuación te dice cuán relacionadas las considera el modelo. Ese es el motor de la búsqueda por significado.

El contraste con la búsqueda corriente es lo esencial. La búsqueda por palabras clave pregunta «¿comparten palabras estos textos?». La búsqueda con embeddings pregunta «¿el modelo ha colocado estos textos cerca?». «No puedo iniciar sesión» y «Restablece tu contraseña» no comparten ninguna palabra significativa, pero una persona ve la relación de inmediato.

## Un mapa, en palabras sencillas

Imagina clavar frases con chinchetas en un mapa. Las frases sobre contraseñas se agrupan en una esquina y las frases sobre reembolsos en otra. Un embedding son las coordenadas de una chincheta. Los mapas reales tienen dos coordenadas; los embeddings tienen muchas más, a menudo cientos o miles.

El [curso intensivo de Machine Learning de Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) describe un embedding como un vector en un espacio de embeddings, donde la distancia entre dos elementos se puede leer como su similitud relativa. También advierte de que las dimensiones individuales rara vez son tan comprensibles como etiquetas del tipo «grado de postre». Así que no esperes que la posición 17 signifique «dinero».

Los modelos de embeddings son parientes de los [grandes modelos de lenguaje](@guide:llm-explained), pero la salida es distinta. Un modelo de chat escribe texto. Un modelo de embeddings devuelve números. Ambos leen primero el texto como [tokens](@guide:tokens).

## Para qué se usan

La [guía de embeddings de OpenAI](https://developers.openai.com/api/docs/guides/embeddings) enumera usos como estos:

| Uso | Pregunta que responde |
| --- | --- |
| Búsqueda | ¿Qué textos están más relacionados con mi consulta? |
| Agrupamiento | ¿Qué mensajes forman grupos? |
| Recomendaciones | ¿Qué más se parece a este elemento? |
| Detección de anomalías | ¿Qué elemento no se parece al resto? |
| Clasificación | ¿A qué etiqueta se acerca más este texto? |

Las cinco son la misma jugada: convertir cosas en vectores y comparar distancias.

## La similitud del coseno, explicada de una vez

La puntuación habitual es la **similitud del coseno**: cuánto apuntan dos flechas en la misma dirección. Multiplica las posiciones correspondientes, súmalas y divide por las dos longitudes. La misma dirección da 1. Un ángulo recto da 0. La longitud se ignora, así que `[1, 2]` y `[10, 20]` puntúan 1.

Un ejemplo resuelto con dos posiciones: toma `a = [3, 4]` y `b = [4, 3]`. Los productos correspondientes son 12 y 12, en total 24. Cada flecha tiene longitud 5. Así que la puntuación es 24 dividido entre 25, o 0,96.

OpenAI recomienda la similitud del coseno para sus embeddings y señala que están normalizados a longitud 1, de modo que un simple producto escalar da el mismo valor. La [documentación de Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) dice lo mismo de los embeddings de Voyage AI y afirma que Anthropic no ofrece su propio modelo de embeddings.

## El experimento: significado frente a ortografía

Esta es una búsqueda diminuta que puedes ejecutar solo con Python. Tiene dos partes:

- **Vectores de estilo significado** que fijé a mano, con tres posiciones etiquetadas. Ningún modelo los hizo. Muestran lo que un buen modelo de embeddings intenta lograr.
- **Vectores solo de ortografía** calculados a partir del texto: recuentos de fragmentos de tres letras. Son cálculos reales y no saben nada del significado.

Guárdalo como `embed_demo.py` y ejecuta `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

Imprime:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## Lo que muestra el resultado

El primer bloque acierta porque yo escribí la respuesta dentro de los números. Eso no es prueba sobre ningún modelo. Solo muestra la mecánica: una vez que los textos relacionados tienen vectores cercanos, buscar es ordenar por puntuación.

El segundo bloque es la verdadera lección. Usando solo la ortografía, las tres consultas eligen la frase equivocada, con puntuaciones cercanas a cero. Los pares que van juntos comparten muy pocos fragmentos de tres letras. Cerrar esa brecha es el trabajo de un modelo de embeddings entrenado: aprende de grandes cantidades de texto qué expresiones van juntas, así que no etiquetas las posiciones tú.

Fíjate también en que toda búsqueda devuelve algo. Incluso una puntuación de 0,07 produce una «mejor coincidencia». Un sistema que nunca dice «nada relevante» mostrará tonterías con total seguridad. Fija una puntuación mínima y elígela a partir de tus propias preguntas de prueba, porque los rangos de puntuación difieren entre modelos.

## Cambia a un modelo real

Sustituye los vectores hechos a mano por una llamada a un modelo. Todo lo demás (`cosine` y `search`) se queda. Tienes dos opciones generales:

- **Una API alojada.** Envías texto y recibes vectores. Revisa los términos de datos y los precios actuales del proveedor antes de enviar nada privado.
- **Una biblioteca local** como Sentence Transformers. Su [página de búsqueda semántica](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) explica cómo representar una colección y una consulta en el mismo espacio. Los archivos del modelo se descargan una vez y la calidad varía.

Para idiomas distintos del inglés, busca un modelo multilingüe. La [página de modelos preentrenados](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) enumera algunos que cubren el vietnamita entre muchos idiomas y aconseja probar los candidatos en tu propia tarea en lugar de fiarse de una clasificación.

Hay una regla sin excepciones: convierte los documentos y la consulta con el **mismo modelo**. Los vectores de modelos distintos viven en mapas distintos. Si cambias de modelo, vuelve a generar todo.

Algunos modelos quieren saber si un texto es una consulta o un documento. La [página de Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) llama «asimétrica» a la búsqueda de pregunta corta a pasaje largo y ofrece métodos separados para consulta y documento. El parámetro `input_type` de Voyage cumple una función parecida.

## Prueba antes de confiar

Escribe 20 consultas reales y marca qué texto debería salir primero en cada una. Ejecuta la búsqueda y cuenta cuántas veces el texto correcto queda primero y cuántas entre los tres primeros. Añade algunas consultas que no deberían coincidir con nada. Después compara dos modelos con la misma lista. Es el mismo hábito que cualquier [evaluación pequeña](@guide:llm-eval).

Lee los fallos. Las causas típicas son textos muy cortos, textos largos que mezclan varios temas, jerga interna y códigos exactos. Para códigos como `ERR-4012`, añade al lado una búsqueda corriente por palabras clave.

## Dónde encaja esto con RAG

La generación aumentada por recuperación usa la búsqueda con embeddings para encontrar pasajes y se los entrega a un modelo de chat. Esta página se detiene en el paso de búsqueda. Para el flujo completo, lee [RAG para principiantes](@guide:rag) y después construye el [tutorial práctico de RAG](@guide:rag-hands-on-tutorial). Si no sabes si necesitas recuperación siquiera, compárala con otras opciones: prompting, RAG o fine-tuning. La [lista para empezar con RAG](@res:rag) ayuda a planificar un primer proyecto.

Muchos proyectos útiles con embeddings no necesitan un modelo de chat: agrupar tickets de soporte, detectar preguntas casi duplicadas o sugerir artículos relacionados. Cada uno produce una lista que puedes inspeccionar.

## Para ir más a fondo

**Normaliza una vez.** Divide cada vector por su longitud al guardarlo. Después, la similitud del coseno es solo un producto escalar, que es más barato.

**Las dimensiones cuestan memoria.** Un cálculo simple: 100.000 vectores por 1024 números por 4 bytes son unos 410 megabytes, antes de cualquier índice. Los vectores más cortos ahorran espacio; mide cuánta precisión pierdes. Si acortas tú mismo vectores de OpenAI, su guía dice que vuelvas a normalizar.

**Buscar a escala.** Comparar la consulta con cada vector es simple y exacto. La página de Sentence Transformers sugiere este enfoque para colecciones de hasta cerca de un millón de entradas; más allá, mira los índices de vecinos más cercanos aproximados, que cambian un poco de precisión por velocidad.

**Parecido no es verdadero.** «La tienda abre el domingo» y «La tienda cierra el domingo» tratan de lo mismo y pueden puntuar muy cerca. La similitud no es acuerdo ni verificación de hechos.

**Los vectores guardados son datos.** Trátalos con el mismo cuidado y las mismas reglas de acceso que el texto del que proceden.

## Límites de esta página

Los vectores fijados a mano ilustran solo la geometría. Aquí no ejecuté un modelo real de embeddings, así que esta página no afirma nada sobre cómo puntúa ningún modelo tus frases. Ejecuta tu propia lista de pruebas antes de fiarte de uno.

## Ideas clave

- Un embedding es una lista de números colocada para que los elementos relacionados queden cerca.
- La similitud del coseno compara la dirección, no la longitud.
- Usa un único modelo para documentos y consultas.
- Toda búsqueda devuelve un primer resultado, así que fija y prueba un umbral.
- Parecido no significa correcto.

## Preguntas frecuentes

### ¿Es un embedding lo mismo que un token?

No. Un token es un fragmento de texto que el modelo lee. Un embedding es un vector que describe un elemento, que puede ser una frase o un documento entero.

### ¿Necesito una base de datos vectorial?

No para una colección pequeña. Una lista en memoria y la función `search` de arriba bastan para aprender y probar.

### ¿Puedo recuperar el texto a partir de un embedding?

Un embedding no está diseñado para descodificarse, pero no lo trates como anónimo. Protégelo como el texto de origen.

### ¿Por qué está mal mi mejor coincidencia?

A menudo el fragmento de texto cubre varios temas, el modelo es flojo en tu idioma o la consulta usa un código exacto. Mira los fallos y añade búsqueda por palabras clave donde los términos deban coincidir exactamente.

Siguiente: [cómo usa RAG esta búsqueda](@guide:rag).
