---
id: rag-hands-on-tutorial
title: Tutorial de RAG paso a paso: enseña a la IA tu manual
description: Tutorial de RAG paso a paso: divide tu manual en fragmentos, crea embeddings, recupéralos y haz que la IA responda con tus documentos y sus fuentes.
date: 2026-12-23
publish_at: 2026-12-23T11:00
order: 111
category: agents-tools
tags: tutorial de RAG|embeddings|base de conocimiento
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: Reúne documentos>Divide en fragmentos>Crea embeddings y guárdalos>Recupera los mejores>Responde con fuentes
glance: Idea central=Primero recuperar, luego responder|Lo más difícil=Buenos fragmentos y documentos limpios|Control de seguridad=Citar y verificar fuentes
anchors: tutorial de RAG|RAG paso a paso|crear un sistema RAG|cómo hacer RAG|tutorial de generación aumentada por recuperación
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;Documentación de la API de OpenAI: embeddings vectoriales|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: buenas prácticas de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: Intermedio
verified: 2026-12-02
value: Un script ejecutable y sin dependencias para fragmentar y recuperar, con un banco de pruebas de recall@k, una tabla de decisión para fragmentación y recuperación y los fallos de seguridad (inyección de prompts, control de acceso) que la mayoría de tutoriales omite.
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

El artículo de investigación que dio nombre a RAG, de [Lewis y colaboradores](https://arxiv.org/abs/2005.11401), combina un generador de texto preentrenado con una memoria de documentos en la que se puede buscar, de modo que el modelo puede consultar cosas en lugar de depender solo de lo que memorizó (es nuestra paráfrasis del resumen del artículo). Esa es toda la idea de la generación aumentada por recuperación, y puedes construir una miniatura que funcione en menos de una hora. Este **tutorial de RAG paso a paso** es un miniproyecto: cinco hitos, cada uno con un resultado que puedes comprobar.

Si antes quieres el concepto, lee nuestra [explicación de RAG para principiantes](@guide:rag).

## Qué vas a construir y qué necesitas

Construirás un pequeño asistente que responde preguntas sobre un manual del personal y cita la sección que usó. Tiene dos fases: **indexación** (dividir el documento en fragmentos, convertir cada uno en una huella numérica llamada embedding y guardarlos) y **respuesta** (convertir la pregunta en embedding, encontrar los fragmentos más cercanos, pegarlos en el prompt y decir al modelo que responda solo con ellos).

Necesitas Python 3 (solo la biblioteca estándar), un editor de texto y, opcionalmente, un asistente de chat donde pegar el prompt final. Tiempo: de 30 a 60 minutos. El paso de embeddings de este proyecto es un sustituto de juguete tipo bolsa de palabras para que todo funcione sin conexión; el hito 5 muestra dónde se conecta un modelo de embeddings real. Si no tienes claro que RAG sea la herramienta adecuada, mira la nota «cuándo esto no se aplica» cerca del final.

Todo lo que sigue lo ejecutamos en un entorno de Python 3 el 2026-12-02. Las salidas mostradas son las que observamos en el pequeño archivo de muestra, no afirmaciones sobre tus documentos.

## Hitos

### Hito 1: crea un archivo fuente pequeño y limpio

Guarda esto como `handbook.md`. Es un manual de ejemplo inventado, escrito en inglés para este tutorial:

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

Resultado esperado: un archivo de cuatro secciones. Con tus propios documentos, conserva los encabezados (aportan significado), elimina duplicados y versiones antiguas, convierte los escaneos en texto real con OCR y anota nombre de archivo, sección y fecha para las citas. Revisa primero la confidencialidad; consulta [usar la IA con seguridad](@guide:safety).

### Hito 2: fragmenta por encabezados

Guarda esto como `rag.py`. Divide por encabezados de markdown, luego en ventanas de palabras solapadas, y conserva el encabezado como metadato:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Añade esto al final y ejecuta `python3 rag.py`:

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

Resultado esperado (lo que vimos): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. Cada sección tiene menos de 120 palabras, así que hay un fragmento por cada una. En secciones largas verías varios fragmentos por encabezado.

### Hito 3: busca y lee el primer resultado

Añade al final del archivo:

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

Resultado esperado (lo que vimos): la primera línea empieza con `[Remote work]` y contiene «up to 3 days per week». El segundo resultado fue `[Annual leave]`, un recordatorio de que el puesto 2 suele ser ruido.

### Hito 4: prueba como un escéptico

La recuperación es donde fallan la mayoría de sistemas RAG, así que mídela antes de tocar el prompt. Añade preguntas cuya sección de origen conozcas:

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Resultado esperado (lo que vimos): `recall@1 0.8` y `recall@3 1.0`. Una pregunta falló en el puesto 1: la de las comidas fue a «Security», porque el embedding de juguete empareja palabras compartidas y «meals», «business» y «trip» no aparecen en el texto de Expenses, que dice «travelling». Ese fallo es la lección, no un error en tu copia. Un modelo de embeddings real capta el significado y debería manejarlo mejor; mide para averiguarlo en lugar de suponerlo. Usa de 15 a 30 preguntas reales sobre tus documentos e incluye algunas sin respuesta alguna. Comprueba la recuperación, la fidelidad, las negativas, las citas y cómo actualizarás el índice cuando cambie una norma.

### Hito 5: monta el prompt de respuesta

Pega los mejores fragmentos en esta plantilla y envíala a cualquier asistente de chat. Nuestra [guía para escribir prompts](@guide:prompts) y la [guía de ingeniería de prompts](@guide:prompt-engineering-guide) explican por qué está cada parte, igual que las [buenas prácticas de prompting de Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):

```text
You are an assistant for our staff handbook. Answer the question using only the
excerpts below. If the answer is not in the excerpts, say "I could not find this
in the handbook." After each claim, cite the source in brackets with section name.

Excerpts:
[Remote work] Staff may work from home up to 3 days per week. ...

Question: How many days can I work from home?
```

Resultado esperado: una respuesta como «Up to 3 days per week [Remote work]». Después pregunta algo que el manual no cubra, como la política de permiso parental. Esperado: la frase de negativa. Si el modelo responde de memoria, endurece la instrucción de usar «solo los extractos». Para ir más allá, sustituye `embed` por una llamada a un modelo de embeddings real; usa el mismo modelo para fragmentos y preguntas, anota su nombre y vuelve a calcular todos los embeddings si lo cambias. La [guía de embeddings de OpenAI](https://developers.openai.com/api/docs/guides/embeddings) es una referencia legible.

## No ha funcionado

| Síntoma | Causa probable | Qué probar |
| --- | --- | --- |
| Documento correcto, párrafo equivocado | Fragmentos demasiado grandes | Fragmentos más pequeños siguiendo los encabezados |
| Respuesta cortada a media idea | Fragmentos demasiado pequeños, sin solapamiento | Más solapamiento, conservar el encabezado en el fragmento |
| No encuentra códigos y términos exactos | Los embeddings los difuminan | Añadir búsqueda por palabras clave (híbrida) |
| El fragmento correcto queda 6.º | Clasificación débil | Reordenado (reranking) o subir k |
| El modelo ignora los extractos | Al prompt le falta un límite | Añadir «solo los extractos» y la frase de negativa |
| `FileNotFoundError` | Carpeta equivocada | Ejecutar desde la carpeta que contiene `handbook.md` |

Añade búsqueda híbrida o reranking solo cuando la versión básica funcione y puedas medir la diferencia.

## Para ir más a fondo: contexto del fragmento, seguridad, coste y límites

**Contexto perdido.** Un fragmento puede perder el contexto del documento del que salió. La entrada de Anthropic sobre [recuperación contextual](https://www.anthropic.com/news/contextual-retrieval) añade, antes de indexarlo, una breve explicación de dónde encaja el fragmento. Informa de que añadir contexto y combinar búsqueda por palabras clave y por embeddings redujo las recuperaciones fallidas en las pruebas de la propia Anthropic (por ejemplo, del 5,7 % al 2,9 % para los 20 primeros fragmentos, y aún menos con reranking). Tómalo como resultados de la empresa sobre sus propios datos y mide con los tuyos.

**Seguridad.** Trata el texto recuperado como no fiable: un documento puede contener instrucciones dirigidas al modelo (inyección de prompts). Aplica el control de acceso en el momento de la recuperación para que cada persona solo obtenga fragmentos que puede leer. Registra qué fragmentos se usaron en cada respuesta.

**El coste como cálculo.** El coste de los embeddings es aproximadamente (tokens totales de todos los fragmentos) x (precio del proveedor por token), una vez, más lo que haya que recalcular al cambiar. Cuenta los tokens con un tokenizador (ver [tokens](@guide:tokens)) y consulta el precio actual. El coste de responder crece con k x tamaño del fragmento por pregunta, y los fragmentos ocupan la [ventana de contexto](@guide:context).

**Datos en vivo.** Si quieres que el asistente obtenga datos de herramientas en lugar de una carpeta estática, mira nuestro [tutorial de servidor MCP](@guide:mcp-server-tutorial). RAG reduce las alucinaciones, pero no las elimina; consulta las [alucinaciones de la IA](@guide:hallucination).

**Cuándo esto no se aplica:** Si todo tu manual cabe holgadamente en la ventana de contexto del modelo y rara vez cambia, pegarlo puede ser mejor que montar una canalización. Si necesitas respuestas exactas y estructuradas, como totales, una consulta a una base de datos es mejor herramienta. Una vía sin código, como subir archivos a un asistente basado en fuentes, está bien para experimentos personales, pero te da menos control sobre la fragmentación y la recuperación; los costes y límites varían, así que consulta los precios y mira nuestras [mejores herramientas de IA gratuitas](@guide:best-free-ai-tools).

## Empieza con una lista de verificación

Antes de apuntar esto a documentos reales, repasa nuestra [lista de verificación inicial de RAG](@res:rag), gratuita. Convierte los hitos anteriores en un plan de una página que cubre documentos, fragmentación, pruebas y seguridad, para que detectes los problemas sobre el papel y no delante de tus colegas.

## Ideas clave

- RAG busca primero las partes relevantes de tus documentos y luego pide al modelo que responda con ellas.
- La canalización es: documentos limpios, fragmentos, embeddings, búsqueda, prompt con citas, pruebas.
- Mide la recuperación con una prueba de recall antes de editar el prompt.
- Di al modelo que responda solo con los extractos y que avise cuando no encuentre algo.
- Prueba también con preguntas sin respuesta; RAG reduce las alucinaciones, pero no las elimina.

## Preguntas frecuentes

### ¿Qué es RAG en palabras sencillas?

RAG significa generación aumentada por recuperación. El sistema busca en tus documentos los fragmentos más relacionados con una pregunta y se los da a la IA para que responda a partir de ellos, en lugar de depender solo de lo que aprendió en el entrenamiento.

### ¿Necesito programar para construir un sistema RAG?

No para un primer experimento. Algunos asistentes permiten subir archivos y preguntar con citas. Para tener más control sobre la fragmentación, la búsqueda y los costes, el siguiente paso es un pequeño script o un flujo de trabajo de poco código.

### ¿Cuál es la diferencia entre RAG y el fine-tuning?

RAG da al modelo información fresca en el momento de preguntar y es fácil de actualizar cambiando documentos. El fine-tuning modifica el comportamiento del modelo con entrenamiento adicional y encaja mejor para el estilo o el formato que para datos que cambian.

### ¿De qué tamaño deben ser mis fragmentos?

No hay un único tamaño ideal. Empieza con fragmentos que contengan cada uno una idea completa, como una sección o unos pocos párrafos, añade un pequeño solapamiento y prueba la recuperación con preguntas reales antes de ajustar.

### ¿RAG evita que la IA alucine?

Reduce el riesgo porque el modelo tiene delante el texto correcto, pero no lo elimina. Una mala recuperación, documentos ausentes o un prompt débil aún pueden producir respuestas erróneas, así que exige citas y verifica las afirmaciones importantes.
