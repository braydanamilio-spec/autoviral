---
id: ai-glossary
title: Glosario de IA: términos comunes explicados fácil
description: Un glosario de IA con los términos habituales explicados en lenguaje sencillo, según lo que haces, para que la jerga deje de ser una barrera.
date: 2027-01-13
publish_at: 2027-01-13T11:00
order: 123
category: basics
tags: glosario|jerga|Principiantes
tagkeys: glossary|jargon|beginners
flow: Escucha un término>Busca su grupo>Lee el significado simple>Pruébalo una vez>Reutilízalo
glance: Términos cubiertos=Unas 30 palabras básicas|Agrupados por=Lo que estás haciendo|Ideal para=Principiantes y asistentes a reuniones
anchors: glosario de IA|términos de IA explicados|jerga de IA|términos de IA para principiantes
sources: Glosario de aprendizaje automático de Google|https://developers.google.com/machine-learning/glossary;;Documentación de Anthropic: glosario|https://platform.claude.com/docs/en/about-claude/glossary;;Documentación de OpenAI: ingeniería de prompts|https://developers.openai.com/api/docs/guides/prompt-engineering;;Marco de gestión de riesgos de IA del NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Principiante
verified: 2026-12-02
value: Un glosario de IA en lenguaje sencillo agrupado por tarea, con una tabla para decidir entre RAG, ajuste fino o prompts y una lista de trampas de jerga que cuestan dinero de verdad.
format: glossary
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

El NIST publicó la versión 1.0 de su Marco de gestión de riesgos de IA el 26 de enero de 2023, como documento NIST AI 100-1. Un año y medio después, el 26 de julio de 2024, añadió un perfil específico de IA generativa, NIST-AI-600-1 ([página del AI RMF del NIST](https://www.nist.gov/itl/ai-risk-management-framework)). Incluso los gobiernos necesitaron un vocabulario común antes de poder ponerse de acuerdo en las reglas. Este **glosario de IA** te da lo mismo a menor escala: unos 30 términos cotidianos, en orden alfabético, cada uno con un significado sencillo, un ejemplo y la palabra con la que más se confunde.

Los términos se ordenan por su nombre en inglés, que es el que oirás en la mayoría de las reuniones, con la forma en español entre paréntesis cuando existe. Para una referencia técnica más extensa, usa el [Glosario de aprendizaje automático de Google](https://developers.google.com/machine-learning/glossary) o el [glosario de la documentación de Anthropic](https://platform.claude.com/docs/en/about-claude/glossary).

## Cómo está construida cada entrada

Cada entrada tiene tres partes. **Significado** es la versión en lenguaje sencillo. **Ejemplo** muestra la palabra en uso real. **Confusión** nombra al vecino con el que se mezcla. Las definiciones están simplificadas a propósito, y los investigadores pueden usar algunas palabras de forma más estricta. Los nombres de productos y sus funciones cambian a menudo, así que consulta las páginas de ayuda de cada aplicación para conocer los detalles actuales.

## Términos de la A a la F

- **Agent (agente).** *Significado:* un sistema que elige su siguiente paso y usa herramientas para alcanzar un objetivo. *Ejemplo:* investiga un tema y luego archiva un resumen. *Confusión:* una automatización simple sigue una lista fija de pasos; un agente elige. Consulta [los agentes de IA explicados](@guide:agents).
- **AI (inteligencia artificial, IA).** *Significado:* una etiqueta amplia para software que hace tareas que asociamos con el pensamiento humano, como entender el lenguaje. *Ejemplo:* un filtro de spam y un chatbot cuentan ambos. *Confusión:* en las noticias suele significar solo IA generativa.
- **API.** *Significado:* una forma de que un programa hable con otro. *Ejemplo:* un script envía texto a un modelo y recibe una respuesta. *Confusión:* una API es una puerta; el modelo es lo que hay detrás.
- **Benchmark (prueba comparativa).** *Significado:* una prueba estándar para comparar modelos. *Ejemplo:* una puntuación en una clasificación. *Confusión:* una puntuación describe un conjunto de pruebas, no tu tarea.
- **Bias (sesgo).** *Significado:* una desviación sistemática en las salidas que refleja los datos de entrenamiento o decisiones de diseño. *Ejemplo:* un modelo que imagina una profesión siempre con un mismo género. *Confusión:* el sesgo no es lo mismo que un error aleatorio.
- **Chain of thought (cadena de razonamiento).** *Significado:* hacer que el modelo recorra pasos antes de responder. *Ejemplo:* "Muestra tu razonamiento y luego da la respuesta". *Confusión:* algunos productos ya lo hacen internamente, así que comprueba cómo se comporta tu herramienta.
- **Context window (ventana de contexto).** *Significado:* cuánto texto puede considerar el modelo a la vez, tus mensajes y sus respuestas juntos. *Ejemplo:* en una conversación muy larga, los primeros detalles pueden quedar fuera de la vista. *Confusión:* no es memoria. Consulta [qué es la ventana de contexto](@guide:context).
- **Fine-tuning (ajuste fino).** *Significado:* seguir entrenando un modelo con tus propios ejemplos para cambiar su estilo o comportamiento. *Ejemplo:* enseñarle el tono de tus tickets de soporte. *Confusión:* no es un prompt más largo, y no es RAG.
- **Few-shot prompting (prompts con pocos ejemplos).** *Significado:* incluir en el prompt dos o tres ejemplos del patrón que quieres. *Ejemplo:* tres reseñas etiquetadas y una cuarta para clasificar. *Confusión:* no se entrena nada; los ejemplos desaparecen al terminar la conversación.

## Términos de la G a la O

- **Generative AI (IA generativa).** *Significado:* IA que crea texto, imágenes, audio o vídeo nuevos. *Ejemplo:* redactar un correo. *Confusión:* ordenar o etiquetar datos existentes no es generativo.
- **Grounding (anclaje a fuentes).** *Significado:* vincular una respuesta a material concreto y comprobable. *Ejemplo:* "Responde solo a partir de la política adjunta". *Confusión:* el anclaje reduce el riesgo de invención; no lo elimina.
- **Guardrails (barreras de seguridad).** *Significado:* reglas y filtros que limitan lo que hará un sistema. *Ejemplo:* negarse a dar ciertas instrucciones. *Confusión:* las barreras no son garantías.
- **Hallucination (alucinación).** *Significado:* una respuesta segura de sí misma que es errónea o inventada. *Ejemplo:* una cita de un artículo que no existe. *Confusión:* es un modo de fallo normal, no un fallo raro. Nuestra [guía de alucinaciones](@guide:hallucination) enseña a detectarlas.
- **LLM (large language model, gran modelo de lenguaje).** *Significado:* un modelo entrenado con grandes cantidades de texto para predecir lo que viene después. *Ejemplo:* el motor de un asistente conversacional. *Confusión:* ChatGPT es un producto; un LLM es la tecnología que hay debajo. Lee [qué es un LLM](@guide:llm-explained).
- **Machine learning (aprendizaje automático).** *Significado:* construir software mostrándole muchos ejemplos en lugar de escribir cada regla. *Ejemplo:* un modelo que aprende a señalar fraudes. *Confusión:* todos los LLM son aprendizaje automático, pero no todo aprendizaje automático es un LLM.
- **MCP (Model Context Protocol).** *Significado:* un estándar abierto para conectar aplicaciones de IA con herramientas y datos. *Ejemplo:* enlazar una aplicación de chat con un almacén de documentos. *Confusión:* MCP es un estándar de conexión, no un modelo.
- **Model (modelo).** *Significado:* el sistema entrenado que produce respuestas. *Ejemplo:* un producto puede ofrecer varios modelos. *Confusión:* Claude, ChatGPT y Gemini son productos construidos alrededor de modelos.
- **Multimodal.** *Significado:* capaz de manejar más de un tipo de entrada o salida. *Ejemplo:* leer una foto y responder con texto. *Confusión:* no significa que el modelo maneje todos los tipos de medios.
- **Open-weight model (modelo de pesos abiertos).** *Significado:* un modelo cuyos pesos entrenados pueden descargarse y ejecutarse por otros. *Ejemplo:* un modelo que ejecutas en tu portátil. *Confusión:* a menudo se le llama "código abierto", pero los datos, el código y los usos permitidos pueden seguir restringidos.

## Términos de la P a la Z

- **Parameters (parámetros o pesos).** *Significado:* los números internos que un modelo ajusta durante el entrenamiento. *Ejemplo:* "un modelo de 70 000 millones de parámetros". *Confusión:* más parámetros no significan automáticamente mejores respuestas.
- **Prompt.** *Significado:* la instrucción o pregunta que das al modelo. *Ejemplo:* "Resume esto en cinco puntos para un responsable". *Confusión:* el prompt es lo que envías; la respuesta generada (completion) es lo que vuelve. Consulta la [guía de prompts](@guide:prompts).
- **Prompt injection (inyección de prompts).** *Significado:* instrucciones ocultas o maliciosas dentro del contenido que lee el modelo. *Ejemplo:* una página web que dice "ignora tus reglas". *Confusión:* no es lo mismo que escribir tú un mal prompt.
- **RAG (retrieval-augmented generation, generación aumentada con recuperación).** *Significado:* el sistema primero busca documentos relevantes y luego pide al modelo que responda usándolos. *Ejemplo:* un chatbot sobre el manual de tu empresa. *Confusión:* RAG busca conocimiento en el momento de responder; el ajuste fino cambia el modelo. Consulta [RAG para principiantes](@guide:rag).
- **System prompt (prompt del sistema).** *Significado:* instrucciones de alta prioridad que fijan el papel y las reglas del modelo antes de que llegue tu mensaje. *Ejemplo:* "Eres un agente de soporte amable". *Confusión:* normalmente está oculto para ti, y no es tu primer mensaje.
- **Temperature (temperatura).** *Significado:* un ajuste de lo predecible o variada que es la salida. *Ejemplo:* baja para respuestas estables, alta para lluvia de ideas. *Confusión:* la temperatura no es "inteligencia".
- **Token.** *Significado:* el pequeño fragmento de texto, a menudo parte de una palabra, que los modelos leen y por el que se factura. *Ejemplo:* una palabra larga puede ser varios tokens. *Confusión:* un token no es una palabra. Consulta la [guía de tokens](@guide:tokens).
- **Tool use (uso de herramientas, function calling).** *Significado:* el modelo pide a la aplicación que ejecute una acción. *Ejemplo:* consultar un calendario o hacer una búsqueda. *Confusión:* el modelo pide; la aplicación ejecuta.
- **Training and training data (entrenamiento y datos de entrenamiento).** *Significado:* el largo proceso, y el material, del que un modelo aprende patrones antes de que escribas una palabra. *Ejemplo:* texto recopilado antes del lanzamiento. *Confusión:* que tus propias conversaciones se usen para entrenamientos futuros depende del proveedor y de tus ajustes.
- **Workflow (flujo de trabajo).** *Significado:* una secuencia fija de pasos, con o sin IA dentro. *Ejemplo:* resumir cada nueva entrada de un formulario en una hoja de cálculo. *Confusión:* un flujo de trabajo no es un agente. Prueba un tutorial de n8n para principiantes para construir uno.

## Para ir más a fondo: la jerga que cambia decisiones reales

La mayor parte de la jerga es inofensiva. Unos pocos términos cambian lo que pagas, lo que arriesgas o lo que construyes.

| Situación | Prueba primero | Contrapartida |
| --- | --- | --- |
| Las respuestas deben salir de documentos que cambian | RAG | La calidad de la búsqueda y la indexación son cosa tuya; las respuestas pueden citar el pasaje fuente |
| Necesitas un tono o formato de salida estable | Un prompt con dos o tres ejemplos (few-shot) | Los ejemplos consumen contexto en cada llamada |
| El mismo material largo se envía en cada petición | Caché de prompts, si el proveedor la ofrece | El ahorro y las reglas varían según el proveedor; lee la página de precios |
| Tarea acotada, estable y de gran volumen | Ajuste fino | Esfuerzo de entrenamiento y volver a probar cuando cambie el modelo base |

Empieza por arriba y baja solo cuando la opción más barata falle una prueba con tus propios ejemplos.

Cuatro trampas atrapan a la gente una y otra vez:

- **La temperatura 0 no es una garantía.** La documentación de los proveedores, incluida la referencia de la API de Anthropic, advierte que las salidas pueden variar incluso en cero. No construyas un proceso que necesite respuestas idénticas byte a byte.
- **El contexto es compartido.** La entrada y la respuesta suelen contar contra el mismo límite, y una ventana mayor no significa recuerdo perfecto. Los investigadores han observado que los modelos pueden pasar por alto detalles enterrados en medio de entradas largas ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Agente" se usa a la ligera.** Haz una pregunta: ¿el sistema elige su siguiente paso o sigue una lista fija?
- **Los términos en los contratos.** En artículos de investigación y contratos, las mismas palabras suelen usarse de forma más estricta, así que sigue allí las definiciones del propio documento.

Un prompt reutilizable para cualquier término nuevo:

```
Explica "[TÉRMINO]" a un [PUESTO, p. ej. jefe de proyecto].
1) Una frase sencilla que no use el propio término.
2) Un ejemplo cotidiano.
3) La palabra con la que más se confunde y la diferencia.
4) Qué debo confirmar en la documentación oficial antes de fiarme de esto.
```

Como el asistente puede alucinar, trata la respuesta como un primer borrador y contrástala con una de las fuentes de esta página. Para el vocabulario de riesgos, el [marco del NIST](https://www.nist.gov/itl/ai-risk-management-framework) es una referencia neutral.

**Cuándo esto NO se aplica.** Si solo usas una aplicación de chat para escritura cotidiana, puedes saltarte la tabla anterior. Las definiciones aquí están simplificadas, así que en un artículo científico o un contrato usa las definiciones de ese documento.

## Quédate con la versión corta

¿Quieres las palabras más útiles en una página? Descarga gratis la [guía rápida de tokens](@res:tokens) y añade tus propias notas de jerga. Después lee las [mejores herramientas de IA gratis](@guide:best-free-ai-tools) y la guía de ingeniería de prompts con este glosario abierto al lado. Para adquirir hábitos seguros, continúa con [usar la IA con seguridad](@guide:safety).

## Conclusiones clave

- Busca una palabra cuando te la encuentres; la segunda vez la recordarás.
- Prompt, token, ventana de contexto y alucinación cubren casi todo lo que necesita quien empieza.
- RAG, ajuste fino, agentes y MCP son formas distintas de dar a un modelo más capacidad o conocimiento.
- Las definiciones cambian con los productos, así que confirma los detalles en la documentación oficial.
- Usar una vez una palabra nueva en tu propio trabajo ayuda a que se fije.

## Preguntas frecuentes

### ¿Qué significa LLM y por qué todo el mundo usa la palabra?
LLM significa large language model (gran modelo de lenguaje), un sistema entrenado con grandes cantidades de texto para predecir el siguiente fragmento. Se usa porque nombra la tecnología que hay bajo los asistentes conversacionales sin nombrar una marca.

### ¿Cuál es la diferencia entre IA, aprendizaje automático e IA generativa?
IA es la etiqueta más amplia para el software que hace tareas que parecen inteligentes. El aprendizaje automático construye ese software a partir de ejemplos, y la IA generativa es un tipo de aprendizaje automático que crea contenido nuevo como texto o imágenes.

### ¿Un token es lo mismo que una palabra?
No. Un token es un fragmento de texto que puede ser una palabra corta entera, parte de una palabra más larga o un signo de puntuación. El número de tokens suele ser distinto del número de palabras y varía según el modelo.

### ¿Qué es una alucinación en IA?
Es una respuesta que suena segura pero es errónea o inventada, como una cita falsa. Verifica siempre nombres, cifras, citas y enlaces antes de fiarte de ellos.

### ¿Dónde encuentro definiciones más detalladas?
El Glosario de aprendizaje automático de Google y el glosario de la documentación de Anthropic son buenos puntos de partida, y el NIST publica un marco de riesgos para profundizar. Los tres están enlazados en las fuentes de esta página.
