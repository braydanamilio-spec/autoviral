# RAG en IA para principiantes: dale tus documentos a la IA

> Qué es el RAG en IA: cómo funciona la generación aumentada por recuperación, cuándo usarla en vez del fine-tuning y cómo montar una primera versión.

Los asistentes de IA saben mucho, pero no conocen **tus** documentos: el manual de tu empresa, los manuales de tus productos, tus notas. Además, dejan de aprender en una fecha de corte del entrenamiento. La **generación aumentada por recuperación** (en inglés, *retrieval-augmented generation*), casi siempre abreviada como **RAG**, es la forma más habitual de salvar esa brecha. Esta guía sobre el RAG en IA explica cómo funciona, cuáles son sus piezas, dónde falla y cómo construir una pequeña primera versión.

## La idea en una frase

RAG significa: **antes de que el modelo responda, busca información relevante en una fuente confiable y colócala dentro del prompt**, para que el modelo conteste con ese material y no solo con su memoria.

Es como un examen a libro abierto. El estudiante (el modelo) sigue siendo quien escribe la respuesta, pero se le permite consultar el libro de texto antes, y tú puedes ver qué páginas utilizó.

## ¿Por qué no pegar todo en el prompt?

Si tu material es corto, puedes hacerlo, y deberías. Para una política de 3 páginas, pegarla es más sencillo que construir cualquier cosa. El problema aparece cuando el material es grande. Todo modelo tiene una [ventana de contexto](https://aistepguide.com/es/guides/ventana-de-contexto-ia/) limitada, e incluso cuando una colección grande cabe, enviarla entera con cada pregunta es lento y caro, y puede enterrar la parte relevante. El RAG lo resuelve enviando solo los **pocos fragmentos más relevantes** para cada pregunta.

## Cómo funciona el RAG: el flujo

Un sistema RAG típico tiene dos fases.

### Fase 1: Preparar el conocimiento (se hace con antelación)

1. **Reúne** tus documentos: PDF, páginas web, páginas de wiki, tickets de soporte, notas.
2. **Límpialos**: elimina menús, duplicados y ruido evidente.
3. **Divídelos en fragmentos** (*chunks*): parte cada documento en pasajes, por ejemplo de unos cientos de palabras, a menudo con un pequeño solapamiento para que las ideas no queden cortadas por la mitad. Dividir por límites naturales como títulos y párrafos suele funcionar mejor que cortar a una longitud fija.
4. **Crea embeddings**: un modelo de embeddings convierte cada fragmento en una lista de números que capta su significado. Los fragmentos sobre temas parecidos acaban con números parecidos.
5. **Almacena** los embeddings y el texto original en una **base de datos vectorial** o en un índice de búsqueda. Muchas bases de datos de propósito general ya admiten también la búsqueda vectorial.

### Fase 2: Responder una pregunta (cada vez que alguien pregunta)

1. **Convierte la pregunta en un embedding** con el mismo modelo de embeddings.
2. **Recupera** los fragmentos cuyos embeddings estén más cerca de la pregunta. Esto se llama búsqueda por similitud.
3. **Construye el prompt**: instrucciones, los fragmentos recuperados y la pregunta.
4. **Genera** la respuesta, idealmente con referencias a los fragmentos utilizados.

```
pregunta -> embedding -> búsqueda en el índice -> mejores fragmentos
                                                   |
   prompt = instrucciones + fragmentos + pregunta -> modelo -> respuesta + fuentes
```

## Los embeddings en palabras sencillas

Un embedding es una forma de colocar el texto en un enorme mapa invisible, de modo que los textos con significados parecidos queden cerca unos de otros. "¿Cómo restablezco mi contraseña?" y "Olvidé mi clave de acceso" quedan próximos aunque compartan pocas palabras. Por eso el RAG puede encontrar pasajes relevantes aunque la redacción sea distinta, algo que la búsqueda por palabras clave por sí sola suele pasar por alto.

Muchos sistemas en producción combinan ambas: búsqueda por palabras clave para términos exactos como códigos de producto, y búsqueda por embeddings para el significado. Esto suele llamarse **búsqueda híbrida**.

## RAG frente a fine-tuning

Con frecuencia la gente pregunta si debería "entrenar el modelo con nuestros datos". El fine-tuning (ajuste fino) y el RAG resuelven problemas distintos.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Ideal para | Datos, documentos e información que cambia a menudo | Estilo, formato y comportamientos especializados |
| Actualizar el conocimiento | Reemplazar o añadir documentos | Volver a entrenar el modelo |
| Puede mostrar fuentes | Sí | No de forma natural |
| Esfuerzo de puesta en marcha | Moderado | Mayor |
| Riesgo de respuestas desactualizadas | Bajo si el índice se actualiza | Mayor |

Para "responder preguntas a partir de nuestros documentos", el RAG suele ser la primera opción correcta.

## Dónde falla el RAG

El RAG no garantiza la exactitud de forma automática. La mayoría de los fallos vienen de unas pocas causas:

- **Fragmentos defectuosos.** Si un fragmento corta una tabla por la mitad o pierde su título, el modelo ve un texto confuso.
- **Recuperación equivocada.** El pasaje correcto existe, pero no está entre los primeros resultados. Las soluciones incluyen mejorar la división en fragmentos, usar búsqueda híbrida y reordenar los resultados con otro modelo (*re-ranking*).
- **Demasiado o muy poco contexto.** Recuperar diez fragmentos apenas relacionados puede distraer al modelo. Recuperar uno solo puede dejar fuera la respuesta.
- **El modelo ignora las fuentes.** Díselo de forma explícita: responde solo con los pasajes proporcionados y di "no lo sé" si la respuesta no está ahí.
- **Documentos obsoletos o contradictorios.** Las versiones antiguas de una política en el índice llevan a respuestas antiguas. Mantén el índice al día y etiqueta las versiones.
- **Exposición de datos sensibles.** Si las preguntas de todos los usuarios buscan en el mismo índice, asegúrate de que se respeten las reglas de acceso, para que cada persona solo recupere lo que tiene permiso de ver.

## Una instrucción sencilla para el paso de generación

```
Responde a la pregunta usando solo los pasajes de abajo.
Si los pasajes no contienen la respuesta, di que no la encontraste.
Después de cada afirmación, cita el número del pasaje así: [2].

Pasajes:
[1] ...
[2] ...

Pregunta: ...
```

Este único prompt evita muchas alucinaciones y hace que las respuestas sean más fáciles de comprobar.

## Cómo construir tu primer RAG, paso a paso

1. **Elige un caso de uso pequeño y real**: por ejemplo, unas preguntas frecuentes de 30 páginas o una carpeta de manuales de producto.
2. **Escribe 20 preguntas de prueba** con las respuestas correctas y las páginas donde se encuentran. Ese es tu conjunto de evaluación.
3. **Empieza con una configuración simple**: divide por títulos, genera embeddings con un modelo alojado, y guarda en un almacén vectorial ligero o incluso en un archivo local para un prototipo.
4. **Recupera los 3 a 5 mejores fragmentos** y usa la instrucción anterior.
5. **Ejecuta tus 20 preguntas** y marca cada respuesta como correcta, parcialmente correcta o incorrecta. Anota si el fallo fue de recuperación o de generación.
6. **Mejora una sola cosa a la vez**: tamaño de los fragmentos, búsqueda híbrida, re-ranking, redacción del prompt.
7. **Muestra las fuentes a los usuarios** y añade una forma de reportar respuestas erróneas.

Existen frameworks y servicios gestionados que automatizan buena parte de esto, y varios productos de IA incluyen funciones integradas de "chatear con tus archivos". Son una buena forma de aprender el concepto antes de escribir código.

## Cuándo no necesitas RAG

- Tu material cabe cómodamente en el prompt, posiblemente con [prompt caching](https://aistepguide.com/es/guides/prompt-caching-que-es/) para que las lecturas repetidas salgan baratas.
- La tarea requiere razonar o redactar, no consultar datos.
- El conocimiento es lo bastante pequeño y estable como para incluirlo en las instrucciones.

## RAG y agentes

Un [agente de IA](https://aistepguide.com/es/guides/agentes-de-ia-que-son/) puede usar la recuperación como una de sus herramientas: decide cuándo buscar, qué buscar y si debe volver a buscar cuando los primeros resultados son flojos. Muchos sistemas modernos son una mezcla de ambas ideas.

## Para ir más a fondo: haz medible la recuperación

Este artículo es la guía conceptual. Esta sección trata de decidir y de comprobar.

**Marco de decisión**

| Tu situación | Prueba primero | Contrapartida |
| --- | --- | --- |
| Pocas decenas de páginas que casi no cambian | Pégalo todo y cachéalo ([prompt caching](https://aistepguide.com/es/guides/prompt-caching-que-es/)) | Es simple, pero el costo crece con cada pregunta |
| Cientos de páginas que cambian cada semana | RAG con búsqueda híbrida | Te encargas tú de fragmentar, indexar y evaluar |
| Las respuestas necesitan un estilo de la casa, no datos | Mejores prompts y después fine-tuning | El fine-tuning no añade datos fiables ni citables |

**Una comprobación mínima de recuperación (unas 15 líneas).** Supone `pip install sentence-transformers numpy`; el nombre del modelo es una opción pequeña habitual, así que mira la [documentación de Sentence Transformers](https://www.sbert.net/) para ver las opciones vigentes.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...texto del fragmento 0...", "...texto del fragmento 1..."]   # tus propios fragmentos
tests = [("¿Cómo restablezco mi contraseña?", 0)]   # (pregunta, índice del fragmento correcto)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # vectores unitarios: producto escalar = coseno

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"hit rate@3: {hits}/{len(tests)}")
```

Ejecútalo con tus 20 preguntas. Si el fragmento correcto no aparece entre los 3 primeros, arregla la recuperación antes de tocar el prompt. El número que imprime es tuyo, no un benchmark.

**Fallos que conviene conocer**

- **Fragmentos huérfanos.** Un fragmento que dice "los ingresos subieron un 3 %" no nombra la empresa. El artículo de Anthropic sobre [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) antepone una breve explicación a cada fragmento; en sus propios conjuntos de prueba, informa de que los fallos de recuperación en el top 20 bajan del 5,7 % al 2,9 % al combinarlo con búsqueda por palabras clave (tus resultados serán distintos).
- **Sesgo de posición.** Los modelos usan con menos fiabilidad la información del medio de entradas largas que la del principio o el final ([Liu et al.](https://arxiv.org/abs/2307.03172)). Pon primero los mejores fragmentos y no pases de pocos.
- **Documentos envenenados.** Una página recuperada puede traer instrucciones dirigidas al modelo. Trata el texto recuperado como datos y sigue la [guía de OWASP sobre prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilegios mínimos, contenido no fiable etiquetado y aprobación humana para acciones de riesgo (más en [usar IA de forma segura](https://aistepguide.com/es/guides/usar-ia-de-forma-segura/)).
- **Fugas de acceso.** Filtra según los permisos de quien pregunta antes de recuperar, no después de generar.

**Cuándo este consejo NO aplica.** Si todo tu corpus cabe en un solo prompt, sáltate el flujo. Si tus preguntas exigen razonar sobre muchos documentos a la vez (por ejemplo, "resume todos los contratos"), la recuperación top-k simple encaja mal; valora la búsqueda con agentes o resumir antes. La idea original está en [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401); tómala como contexto, no como receta.

## Ideas clave

- El RAG primero recupera texto relevante y luego pide al modelo que responda a partir de él.
- El flujo: dividir, crear embeddings, almacenar, recuperar y generar con citas.
- Es mejor que el fine-tuning para datos cambiantes y puede mostrar las fuentes.
- La calidad depende sobre todo de la división en fragmentos, la recuperación y las instrucciones claras.
- Pruébalo con un conjunto fijo de preguntas antes de confiar en él.

Usa la [lista de verificación inicial gratuita](https://aistepguide.com/es/resources/checklist-rag-inicial/) de más abajo cuando planifiques tu primer proyecto.

### Fuentes (revisadas el 2026-12-02)

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers documentation](https://www.sbert.net/)

## Preguntas frecuentes

### ¿Qué significa RAG?

Retrieval-augmented generation, o generación aumentada por recuperación: la generación del modelo se refuerza con información recuperada.

### ¿El RAG elimina por completo las alucinaciones?

No. Las reduce al apoyar las respuestas en el texto proporcionado, pero los modelos aún pueden interpretar mal o generalizar en exceso. Las citas, las instrucciones estrictas y la evaluación ayudan.

### ¿Necesito una base de datos vectorial?

Para un prototipo pequeño, no necesariamente. Un archivo simple o un índice en memoria puede bastar. Para colecciones grandes o que se actualizan con frecuencia, resulta práctico usar una base de datos vectorial o una con búsqueda vectorial.

### ¿De qué tamaño deben ser los fragmentos?

No hay un número universal. Muchos proyectos empiezan con unos cientos de palabras y ajustan tras probar. Respeta los límites naturales, como los títulos, y prueba varios tamaños con tu conjunto de preguntas.

### ¿El RAG es privado?

Depende de dónde se almacenen tus documentos y embeddings y de qué servicios los procesen. Lee las políticas de datos de todos los proveedores implicados y mantén los controles de acceso.

---
AI Step Guide · https://aistepguide.com/es/guides/rag-ia-para-principiantes/
