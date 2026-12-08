---
id: rag
title: RAG para principiantes: las preguntas del escéptico
description: El RAG explicado con las preguntas que haría un colega escéptico: qué es, cuándo evitarlo, cómo falla y cómo medir si tu recuperación funciona.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, settings, choose-approach, agents
value: Una comprobación medible de la recuperación, una tabla de decisión entre pegar el texto, usar RAG o hacer fine-tuning, y modos de fallo con fuentes.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
format: qa-interview
opening: mistake
---

El error más común con el RAG es construirlo demasiado pronto: un equipo monta una base de datos vectorial, una canalización de embeddings y un script de fragmentación para un reglamento de tres páginas que cabía perfectamente en el prompt. El error contrario es igual de frecuente: pegar mil páginas en cada petición y luego extrañarse de que sea lento, caro y vago. Esta página es un cuestionario con las preguntas que suele hacer un colega escéptico antes de aprobar un proyecto de RAG. Las respuestas son cortas a propósito.

## Lo básico

**P: ¿Qué es el RAG en una frase?**
Antes de que el modelo responda, tu software busca texto relevante en una fuente de confianza y lo mete en el prompt, de modo que el modelo conteste a partir de ese material y no solo de memoria. El nombre completo es generación aumentada por recuperación (*retrieval-augmented generation*).

**P: ¿Por qué no pegamos todos nuestros documentos en el prompt?**
Si caben, hazlo exactamente así. Cada modelo tiene una [ventana de contexto](@guide:context) limitada y, aunque una colección grande quepa, enviarla entera con cada pregunta es lento, caro y puede enterrar el pasaje relevante. El RAG envía solo las pocas piezas más relevantes para cada pregunta.

**P: ¿Cuáles son las piezas?**
Dos fases. De antemano recopilas, limpias, divides en fragmentos, conviertes en embeddings y almacenas los documentos. Por cada pregunta conviertes la pregunta en un embedding, recuperas los fragmentos más cercanos, armas un prompt y generas.

```
pregunta -> embedding -> búsqueda en el índice -> mejores fragmentos
                                                   |
        prompt = instrucciones + fragmentos + pregunta -> modelo -> respuesta + fuentes
```

**P: ¿Qué es un embedding, de verdad?**
Una lista de números que coloca un texto en un mapa de significado. «¿Cómo restablezco mi contraseña?» y «Olvidé mi clave de acceso» quedan cerca aunque compartan pocas palabras. Por eso la recuperación encuentra pasajes que una búsqueda por palabras clave no ve. Muchos sistemas en producción combinan ambas, lo que suele llamarse búsqueda híbrida, para que términos exactos como los códigos de producto sigan coincidiendo.

## Las objeciones del escéptico

**P: ¿No es el fine-tuning la forma «correcta» de enseñarle nuestros datos al modelo?**
Normalmente no para datos factuales. El fine-tuning cambia el comportamiento y el estilo; no te da conocimiento fiable, citable y fácil de actualizar.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Mejor para | Datos, documentos, información cambiante | Estilo, formato, comportamiento especializado |
| Actualizar el conocimiento | Reemplazar o añadir documentos | Reentrenar el modelo |
| Puede mostrar fuentes | Sí | No de forma natural |
| Esfuerzo de puesta en marcha | Moderado | Mayor |

**P: ¿El RAG elimina las alucinaciones?**
No. Las reduce al anclar la respuesta en texto aportado. Los modelos aún pueden interpretar mal un pasaje, fusionar dos pasajes de forma errónea o responder más allá de lo que dice el texto. Mira la [guía sobre alucinaciones](@guide:hallucination) para el panorama general.

**P: ¿Puedo fiarme de la respuesta si cita una fuente?**
Solo si compruebas que el pasaje citado respalda la afirmación. Una cita prueba lo que se recuperó, no que el modelo lo leyó bien. Revisa algunas citas a mano.

**P: ¿Qué instrucción debe usar el paso de generación?**
Algo tajante:

```
Responde la pregunta usando únicamente los pasajes de abajo.
Si los pasajes no contienen la respuesta, di que no la encontraste.
Tras cada afirmación, cita el número del pasaje, por ejemplo [2].

Pasajes:
[1] ...
[2] ...

Pregunta: ...
```

**P: ¿Es privado?**
Depende de dónde se almacenen los documentos y los embeddings y de qué servicios los procesen. Lee la política de datos de cada proveedor y mantén los controles de acceso. En nuestra [guía de seguridad](@guide:safety) tienes una lista de verificación para repasar antes de subir documentos reales.

## Decisiones

**P: ¿Cuándo debería evitar el RAG?**
Cuando el material cabe cómodamente en el prompt (quizá con [prompt caching](@guide:caching) para abaratar las lecturas repetidas), cuando la tarea es razonar o escribir en lugar de buscar datos, o cuando el conocimiento es lo bastante pequeño y estable como para vivir en las instrucciones.

**P: ¿Cómo elijo entre pegar, RAG y fine-tuning?**

| Tu situación | Prueba primero | Compensación |
| --- | --- | --- |
| Hasta unas pocas docenas de páginas, que casi no cambian | Pégalo todo y cachéalo | Simple, pero el coste crece con cada pregunta |
| Cientos de páginas, que cambian cada semana | RAG con búsqueda híbrida | Te encargas de fragmentar, indexar y evaluar |
| Las respuestas necesitan un estilo de la casa, no datos | Mejores prompts y después fine-tuning | El fine-tuning no añade datos fiables ni citables |

**P: ¿Cómo se relaciona el RAG con los agentes?**
Un [agente de IA](@guide:agents) puede usar la recuperación como una herramienta más: decide cuándo buscar, qué buscar y si volver a buscar cuando los resultados son flojos. Muchos sistemas modernos mezclan ambos enfoques.

## Cómo falla

**P: ¿Por qué los sistemas RAG dan malas respuestas?**
Sobre todo por cinco razones, más o menos en el orden en que conviene revisarlas:

- Fragmentos malos: un fragmento corta una tabla por la mitad o pierde su encabezado.
- Recuperación equivocada: el pasaje correcto existe pero no está entre los primeros resultados. Ayudan una mejor fragmentación, la búsqueda híbrida y el reordenamiento.
- Cantidad de contexto inadecuada: diez fragmentos poco relacionados distraen; uno solo puede no contener la respuesta.
- El modelo ignora las fuentes: dile de forma explícita que responda solo con ellas.
- Documentos obsoletos o contradictorios: versiones viejas de una política en el índice producen respuestas viejas.

**P: ¿Y el control de acceso?**
Filtra según los permisos de quien pregunta antes de la recuperación, no después de la generación. De lo contrario, un usuario puede recibir texto que nunca debió ver.

## Para ir más a fondo: haz medible la recuperación

**P: ¿Cómo sé si mi recuperación es buena?**
Mídela antes de tocar el prompt. El esquema de abajo supone `pip install sentence-transformers numpy`; el nombre del modelo es una opción pequeña y habitual que esta página no confirmó en la documentación, así que consulta la [documentación de Sentence Transformers](https://www.sbert.net/) para ver las opciones vigentes.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...texto del fragmento 0...", "...texto del fragmento 1..."]   # tus propios fragmentos
tests = [("¿Cómo restablezco mi contraseña?", 0)]   # (pregunta, índice del fragmento correcto)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # vectores unitarios: producto punto = coseno

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"acierto@3: {hits}/{len(tests)}")
```

Ejecútalo con 20 preguntas que hayas escrito tú. Si el fragmento correcto no aparece entre los 3 primeros, arregla primero la recuperación. El número que imprime es tuyo, no un benchmark.

**P: ¿Qué fallos preocupan a los expertos?**

- **Fragmentos huérfanos.** Un fragmento que dice «los ingresos crecieron un 3 %» no nombra la empresa. El texto de Anthropic sobre [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) antepone una breve explicación a cada fragmento; en sus propios conjuntos de prueba informa de que los fallos de recuperación entre los 20 primeros bajan del 5,7 % al 2,9 % al combinarlo con búsqueda por palabras clave (tus resultados serán distintos).
- **Sesgo de posición.** Los modelos usan con menos fiabilidad la información del medio de una entrada larga que la del principio o del final ([Liu et al.](https://arxiv.org/abs/2307.03172)). Pon primero los mejores fragmentos y mantén pocos.
- **Documentos envenenados.** Una página recuperada puede contener instrucciones dirigidas al modelo. Trata el texto recuperado como datos y sigue la [guía de OWASP sobre inyección de prompts](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): mínimo privilegio, contenido no confiable etiquetado, aprobación humana para acciones de riesgo.

**P: ¿Cuándo no se aplica nada de esto?**
Si toda tu colección cabe en un prompt, sáltate la canalización. Si las preguntas exigen razonar sobre muchos documentos a la vez (por ejemplo, «resume todos los contratos»), la recuperación top-k simple encaja mal; considera una búsqueda con agentes o resumir antes. La idea original está en [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401); tómalo como contexto, no como receta.

## Tu primera versión, en siete líneas

1. Elige un caso pequeño y real, como unas preguntas frecuentes de 30 páginas.
2. Escribe 20 preguntas de prueba con la respuesta correcta y la página donde está.
3. Divide por encabezados, calcula los embeddings y guárdalos en un índice ligero.
4. Recupera los 3 a 5 mejores fragmentos y usa la instrucción de arriba.
5. Marca cada respuesta como correcta, parcial o errónea y anota si falló la recuperación o la generación.
6. Cambia una sola cosa a la vez: tamaño de fragmento, búsqueda híbrida, reordenamiento, redacción.
7. Muestra las fuentes a los usuarios y dales una forma de avisar de las respuestas malas.

Usa la [lista de arranque gratuita de RAG](@res:rag) que encontrarás más abajo cuando planifiques tu primer proyecto.

## Ideas clave

- El RAG recupera primero el texto relevante y luego pide al modelo que responda a partir de él.
- Evítalo cuando el material cabe en el prompt.
- Supera al fine-tuning para datos cambiantes y puede mostrar fuentes.
- La calidad depende sobre todo de la fragmentación, la recuperación y las instrucciones tajantes.
- Pruébalo con un conjunto fijo de preguntas antes de fiarte.

## Fuentes

**Última verificación: 2026-12-06.**

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Documentación de Sentence Transformers](https://www.sbert.net/)

## Preguntas frecuentes

### ¿Qué significan las siglas RAG?

Generación aumentada por recuperación (en inglés, *retrieval-augmented generation*): la generación del modelo se aumenta con información recuperada.

### ¿El RAG detiene por completo las alucinaciones?

No. Las reduce al basar las respuestas en el texto aportado, pero los modelos todavía pueden interpretar mal o generalizar de más. Ayudan las citas, las instrucciones estrictas y la evaluación.

### ¿Necesito una base de datos vectorial?

Para un prototipo pequeño, no necesariamente. Un archivo simple o un índice en memoria puede bastar. Para colecciones grandes o que cambian a menudo, resulta práctico una base de datos vectorial o una base de datos con búsqueda vectorial.

### ¿Qué tamaño deben tener los fragmentos?

No hay una cifra universal. Muchos proyectos empiezan con unos cientos de palabras y ajustan tras probar. Respeta los límites naturales, como los encabezados, y prueba varios tamaños con tu conjunto de preguntas.

### ¿El RAG es privado?

Depende de dónde se almacenen tus documentos y embeddings y de qué servicios los procesen. Lee las políticas de datos de todos los proveedores implicados y mantén los controles de acceso.
