---
id: notebooklm-guide
title: Tutorial de NotebookLM: estudia con tus propios PDF
description: Tutorial de NotebookLM para principiantes: añade PDF y apuntes como fuentes, haz preguntas con citas, crea guías y comprueba tú las respuestas.
date: 2026-12-15
publish_at: 2026-12-15T11:00
order: 103
category: workflows
tags: NotebookLM|Investigación|Herramientas gratis
tagkeys: notebooklm|research|free-tools
flow: Reúne las fuentes>Súbelas a un cuaderno>Haz preguntas con citas>Genera material de estudio>Verifica las citas
glance: Ideal para=Preguntas sobre tus archivos|Función clave=Citas en línea|Cuidado=Comprueba cada cita
anchors: tutorial de NotebookLM|NotebookLM|guía de NotebookLM|cuaderno basado en fuentes|chatear con tus PDF
sources: Ayuda de NotebookLM|https://support.google.com/notebooklm/answer/16164461;;Google: NotebookLM ahora es Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM ahora es Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Principiante
value: Una plantilla de registro de afirmaciones y una lista de fallos por deriva de citas que hacen verificables las respuestas basadas en fuentes, no solo citadas.
format: story-case
opening: definition-contrast
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

NotebookLM no es un chatbot que sabe cosas. Es un lector que solo sabe lo que tú le entregas. Esa diferencia decide cómo usarlo, cuánto fiarte de él y qué puede fallar todavía, y este **tutorial de NotebookLM** se construye sobre un caso ilustrativo que muestra las tres cosas.

Antes, una nota sobre el nombre. Google anunció en julio de 2026 que NotebookLM pasa a llamarse Gemini Notebook. Artículos, vídeos y algunas páginas de ayuda anteriores siguen diciendo NotebookLM, y esta guía usa ambos nombres para la misma familia de producto.

## Qué es y qué no es

La [página de ayuda](https://support.google.com/notebooklm/answer/16164461) de Google describe cómo añadir a un cuaderno fuentes como PDF, sitios web, vídeos de YouTube, archivos de audio, Documentos y Presentaciones de Google. Las respuestas del chat se basan en esas fuentes y muestran citas en línea. Es, por tanto, un cuaderno basado en fuentes, no un asistente general que además acepta archivos.

El cambio de nombre se explica en la propia publicación de Google, [NotebookLM ahora es Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), y en una [nota de Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) que dice que los cuadernos compartidos y los enlaces existentes siguen funcionando. Los menús, planes y disponibilidad varían según la cuenta y la región. Trata cualquier lista de pasos, incluida la nuestra, como un patrón y sigue lo que muestre tu pantalla.

El mecanismo de fondo es la recuperación: encontrar pasajes en tus archivos y responder a partir de ellos. Nuestra [guía de RAG](@guide:rag) explica la idea, y la [guía de la ventana de contexto](@guide:context) explica por qué un modelo no puede leer sin más una cantidad ilimitada de texto de una vez.

## Caso ilustrativo: doce PDF y una revisión bibliográfica

Este escenario es ilustrativo, no el informe de una prueba real. Una estudiante tiene doce archivos para una revisión bibliográfica: tres artículos de revista, un informe de políticas, diapositivas de clase y varios apuntes escaneados. Ha leído dos. Un chatbot general no puede ver los archivos, y recorrer otros diez buscando una estadística que recuerda es lento.

La historia como cronología:

```text
1. Crea un cuaderno solo para esta revisión. Añade los doce archivos. Cámbiales el nombre ("Encuesta Smith 2023", no "scan_0034").
2. Pregunta amplio: "¿Cuáles son los argumentos principales de estas fuentes y en qué discrepan?"
3. Respuesta:       cuatro temas, cada uno con citas.
4. Pulsa la cita del tema 2. El pasaje describe una visión CONTRARIA.
   -> la respuesta exageraba el acuerdo.
5. Pregunta de nuevo: "Reescribe el tema 2 usando solo fuentes que lo apoyen y enumera las fuentes que defienden lo contrario."
6. Pregunta:        "Define <término clave> en cada fuente. Cita las palabras exactas."
   -> dos autores usan el término de forma distinta. Eso se convierte en un párrafo de la revisión.
7. Ella escribe su propio análisis y cita las obras originales. La herramienta le dijo dónde leer; no escribió el trabajo.
```

## Qué muestra el caso

Hay tres cosas que sirven para tu propio trabajo.

**La primera respuesta es un mapa, no un hallazgo.** El paso 4 es la lección entera: una cita junto a una frase no demuestra la frase. Trata la primera respuesta como una lista de sitios que leer.

**Acotar funciona mejor que volver a preguntar.** El paso 5 cambió la instrucción, no solo las palabras. Pedir las fuentes contrarias obliga a la herramienta a mostrar lo que dejó fuera. Los buenos prompts para buscar evidencia son así:

- «Enumera cada afirmación sobre X, con la fuente de cada una.»
- «Compara cómo definen Y la fuente A y la fuente B. Cita las palabras exactas.»
- «¿Qué dice este documento sobre Z? Si no lo dice, indícamelo.»

El último es el más importante. Una herramienta basada en fuentes reduce el riesgo de datos inventados, pero no puede eliminarlo. Para afinar tus peticiones, consulta nuestra guía de ingeniería de prompts.

**El material generado son borradores.** La página de ayuda enumera tipos de salida como guías de estudio, informes, resúmenes en audio y mapas mentales, y páginas relacionadas tratan las tarjetas y los cuestionarios. La disponibilidad cambia, así que mira las opciones dentro de tu propio cuaderno.

| Salida | Comprueba antes de confiar |
| --- | --- |
| Guía de estudio | Puntos que faltan o están distorsionados |
| Tarjetas y cuestionarios | Preguntas erróneas o ambiguas |
| Resumen en audio | Los resúmenes hablados pueden suavizar matices |
| Informe | Citas y fechas |
| Mapa mental | Si los vínculos entre ideas son reales |

## Dónde pudo torcerse el caso

Si la estudiante hubiera estado en alguna de estas situaciones, el mismo flujo habría fallado sin avisar.

- Una fuente que falta, está desfasada o es errónea da respuestas incompletas, desfasadas o erróneas. La herramienta no puede saber que existe una edición más nueva.
- Los apuntes escaneados con columnas, tablas o notas al pie pueden extraerse mal. Coteja al azar una tabla con el PDF.
- Los documentos confidenciales o personales requieren revisar antes las normas. Lee las condiciones de Google y las reglas de tu organización, y consulta nuestra guía para [usar la IA con seguridad](@guide:safety).
- Los trabajos de clase tienen sus propias reglas. Sigue la política de tu centro; nuestra guía de [herramientas de IA para estudiantes](@guide:ai-tools-for-students) lo trata.

Para alternativas y complementos gratuitos, consulta las [mejores herramientas de IA gratis](@guide:best-free-ai-tools). Si alcanzas un límite de fuentes o de tamaño de archivo, mira las páginas de ayuda actuales de Google, porque los límites y las funciones de cada plan cambian.

## Para ir más a fondo: registro de afirmaciones y deriva de citas

Nunca copies la salida de la herramienta directamente en tu trabajo. Anota cada afirmación que uses de verdad.

```text
| Afirmación (con mis palabras) | Archivo fuente | Página / sección | ¿Verificada abriendo el pasaje? | Notas |
| ----------------------------- | -------------- | ---------------- | ------------------------------- | ----- |
| <afirmación>                  | <archivo>      | <p. 12>          | sí / no                         |       |
```

Un prompt que lo alimenta:

```text
Enumera las cinco afirmaciones más importantes sobre <tema>. Para cada una indica: la afirmación en una frase,
el nombre de la fuente y la frase exacta que la apoya. Si una afirmación no tiene apoyo directo, di "sin apoyo directo".
```

El fallo que hay que vigilar es la **deriva de citas**: el pasaje citado está cerca de la afirmación, pero no la apoya. Lee la frase, no solo el número de página. La recuperación también tiene un punto ciego: si el pasaje correcto nunca se recupera, la respuesta puede omitirlo sin decírtelo. Pide al cuaderno que enumere lo que no ha podido encontrar.

Qué herramienta encaja en cada situación:

| Situación | Mejor opción | Contrapartida |
| --- | --- | --- |
| Muchos archivos, necesitas respuestas con citas | Cuaderno basado en fuentes | Comprueba los límites actuales de fuentes del plan |
| Un documento corto | Pégalo en cualquier asistente | Rápido, pero sin interfaz de citas |
| Datos que no están en tus archivos | Asistente general más búsquedas en la web | Más riesgo de detalles inventados |
| Material confidencial | Ninguna, hasta revisar las normas | Anonimiza o descarta |

**Cuándo esto no se aplica:** Si tus fuentes son minúsculas o necesitas una respuesta que no está en ellas, un cuaderno añade fricción. Y un registro de afirmaciones es excesivo para una lectura informal; úsalo cuando vayas a citar, mencionar o decidir con el resultado.

Antes de fiarte de cualquier respuesta, repasa la [lista de verificación contra alucinaciones](@res:hallucination), que te da una rutina sencilla para detectar afirmaciones seguras pero erróneas.

## Ideas clave

- NotebookLM, ahora llamado Gemini Notebook, responde a partir de las fuentes que añades y muestra citas en línea.
- Un cuaderno por tema da respuestas más claras que una mezcla de archivos.
- Pide la evidencia y lo que falta, y abre tú las citas.
- Las guías de estudio, los cuestionarios y los resúmenes en audio son borradores que revisar, no hechos cerrados.
- Los límites, funciones y nombres cambian, así que toma como referencia las páginas de ayuda actuales de Google.

## Preguntas frecuentes

### ¿Para qué se usa NotebookLM?

Sirve para hacer preguntas, resumir y organizar tus propios documentos, como PDF, páginas web y notas. Las respuestas salen de tus fuentes e incluyen citas. Estudiantes, investigadores y profesionales lo usan para entender más rápido grandes colecciones de lecturas.

### ¿NotebookLM es lo mismo que Gemini Notebook?

Google anunció en julio de 2026 que NotebookLM pasa a llamarse Gemini Notebook. Según la empresa, los cuadernos y enlaces existentes siguen funcionando, y algunas páginas de ayuda y tutoriales aún usan el nombre antiguo. Consulta las páginas actuales de Google para los detalles de tu cuenta.

### ¿NotebookLM es gratis?

La disponibilidad y los límites dependen del tipo de cuenta de Google y cambian con el tiempo, por lo que aquí no damos cifras. Consulta las páginas de ayuda actuales de Google y los detalles de tu plan para ver qué incluye.

### ¿Puede equivocarse NotebookLM?

Sí. Basarse en fuentes reduce las respuestas inventadas, pero no elimina las malas lecturas, la falta de contexto ni los errores por texto mal extraído. Abre las citas y compáralas con el documento original.

### ¿Puedo subir documentos privados o confidenciales?

Solo si tienes derecho a compartirlos y has leído las condiciones de privacidad del producto y las normas de tu organización. Si dudas, no subas el archivo. Usa material público o anonimizado mientras aprendes a manejar la herramienta.
