---
id: hallucination
title: Lista de verificación de datos de la IA: cómo comprobar una respuesta
description: Cómo comprobar una respuesta de la IA en 20 minutos: un caso resuelto con seis afirmaciones, los ocho tipos de afirmación que conviene verificar siempre y una lista imprimible.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: alucinaciones de la IA | verificación de datos | comprobar respuestas de la IA | citas | prompts para mayor precisión
value: Un caso resuelto que muestra cómo se comprobaron, corrigieron o eliminaron seis afirmaciones de una respuesta de la IA, más los tipos de afirmación que merecen una comprobación cada vez.
image: /img/resources/ai-fact-check-checklist.svg
image_alt: Tabla de seis afirmaciones de una misma respuesta de la IA, cada una con la comprobación realizada y el resultado: dos conservadas, dos corregidas y dos eliminadas.
---

Una respuesta de la IA con seis datos suele tener dos que son erróneos o imposibles de encontrar. Esto no es una promesa sobre ningún modelo en concreto. Es una razón para comprobar antes de publicar. A continuación verás un caso resuelto y, después, la lista que hay detrás.

![Seis afirmaciones de una respuesta de la IA y lo que encontró la comprobación|Escenario ilustrativo: cifras inventadas, método real.](/img/resources/ai-fact-check-checklist.svg)

## El caso: una presentación con seis «datos»

**Aviso claro: este es un escenario ilustrativo, no un hecho real. La empresa, los nombres y las cifras son inventados para mostrar el método.**

Mai lleva una pequeña tienda que vende bicicletas eléctricas. El viernes tiene una reunión en el banco. El miércoles por la tarde le pide a un asistente de IA: «Dame un resumen breve del mercado de bicicletas eléctricas, con estadísticas, una fuente académica y una cita de un experto».

La respuesta llega en segundos. Parece pulida. Contiene seis afirmaciones comprobables:

1. El mercado de bicicletas eléctricas creció un 38 % en 2023.
2. Un artículo de 2022 de «Chen y Ruiz» demuestra que las bicicletas eléctricas reducen los trayectos en coche al trabajo.
3. Una cita del director general de una marca conocida: «Los usuarios quieren autonomía por encima de todo».
4. Un enlace a un informe del sector.
5. La marca líder se fundó en 2015.
6. Una batería típica dura 80 km.

Mai no se fía del tono. Hace lo que dice la lista: marca cada afirmación que se puede comprobar y abre cada fuente.

### Lo que encontró (unos 20 minutos)

| # | Afirmación | Qué hizo | Resultado |
| --- | --- | --- | --- |
| 1 | Crecimiento del 38 % | Buscó el informe de mercado original | El informe dice 12 %. **Corregida.** |
| 2 | Chen y Ruiz, 2022 | Buscó título y autores en una base de datos de artículos | Ese artículo no existe. **Eliminada.** |
| 3 | Cita del director general | Buscó la transcripción de la entrevista | No aparece. **Eliminada.** |
| 4 | Enlace al informe del sector | Lo abrió y leyó la página correspondiente | Funciona y dice lo que dice la respuesta. **Conservada.** |
| 5 | Fundada en 2015 | Consultó el sitio oficial de la marca | Correcto. **Conservada.** |
| 6 | Batería de 80 km | Leyó la ficha técnica del fabricante | 60 km para ese modelo. **Corregida.** |

Dos conservadas, dos corregidas, dos eliminadas. Fíjate en el patrón. La respuesta acertó en lo *general* (un año de fundación, un enlace fácil). Falló en lo *preciso y difícil de buscar*: un porcentaje, un artículo, una cita.

Mai envió un informe más limpio, con tres datos sólidos y una nota sobre el origen de cada uno. El banco preguntó por el 12 %. Ella tenía el informe abierto.

## Por qué ocurre una y otra vez

Un modelo de lenguaje escribe las palabras siguientes más probables. No busca datos a menos que le des una herramienta de búsqueda o un texto tuyo. Cuando no sabe algo, producir una suposición fluida es tan fácil como producir una afirmación verdadera. Por eso una respuesta errónea suena exactamente igual que una correcta. De ahí la idea: fluido no significa verdadero.

## Paso 1: antes de preguntar

Estos cuatro hábitos eliminan muchos errores antes de que existan.

- **Pega el texto de origen** cuando la respuesta deba salir de un documento. Así el modelo resume tu texto en lugar de su memoria. Cómo comprobarlo: pregunta «¿Qué frase respalda esto?» y encuéntrala.
- **Di «Si no estás seguro, dilo».** Le da al modelo una salida segura. Cómo comprobarlo: pruébalo con una pregunta que sepas que no tiene respuesta; una buena respuesta lo admite.
- **Pídele que no invente fuentes, enlaces ni citas.** No lo evitará del todo, pero baja el número de elementos falsos. Cómo comprobarlo: comprueba que todos los enlaces se abren.
- **Mantén la tarea acotada.** «Resume esta página en cinco puntos» es más seguro que «cuéntame todo sobre las bicicletas eléctricas». Cómo comprobarlo: cuenta cuántas afirmaciones tienes que comprobar ahora; cuantas menos, mejor.

## Paso 2: los ocho tipos de afirmación que hay que comprobar siempre

| Tipo de afirmación | Por qué falla | Cómo verificarla |
| --- | --- | --- |
| Nombres, títulos, cargos | Las personas cambian de puesto; los nombres se mezclan | Sitio web oficial o directorio de confianza |
| Números y estadísticas | Es fácil producir cifras verosímiles | Informe o conjunto de datos original |
| Fechas y acontecimientos recientes | Los datos de entrenamiento tienen una fecha de corte | Noticias fiables o anuncio oficial |
| Citas y artículos | Los títulos pueden armarse con palabras reales | Busca título y autor en una biblioteca o base de datos |
| Enlaces | Las direcciones pueden parecer correctas y no llevar a ninguna parte | Ábrelos y lee la parte relevante |
| Citas textuales | El modelo parafrasea y después añade comillas | Encuentra el texto original |
| Código, comandos, ajustes | Las opciones cambian según la versión | Documentación oficial y una prueba de ejecución |
| Asuntos legales, médicos y financieros | Las normas dependen del lugar y de la persona | Profesional cualificado o fuente oficial |

## Paso 3: después de la respuesta

Sigue este orden. Es el mismo que usó Mai.

1. **Marca cada afirmación que se pueda comprobar.** Si no puedes decir qué la demostraría falsa, es una opinión, no un dato.
2. **Abre cada fuente y confirma que dice lo que afirma la respuesta.** Una fuente real también puede citarse mal.
3. **Contrasta los puntos importantes con una segunda fuente independiente.** Dos páginas que se copian entre sí son una sola fuente.
4. **En respuestas basadas en documentos, pregunta «¿Qué parte de mi texto respalda esto?».** Después busca esa parte tú mismo.
5. **Repite la pregunta de otra manera y compara.** Si las respuestas no coinciden, trata ambas como no verificadas.
6. **Elimina o suaviza todo lo que no pudiste verificar.** «Según algunos informes» solo es honesto si el informe existe.
7. **Anota las fuentes que usaste.** La semana que viene no te acordarás.
8. **Pide a una persona cualificada que revise el contenido de alto riesgo.** La salud, el derecho, el dinero y la seguridad entran aquí.

## Errores frecuentes

- **Comprobar solo la afirmación que parece rara.** Las alucinaciones suelen parecer normales.
- **Preguntarle al mismo modelo «¿estás seguro?».** Puede darte la razón o cambiar de respuesta sin ninguna prueba nueva. Usa una fuente externa.
- **Fiarte de una fuente porque existe.** Lee la página; muchas afirmaciones erróneas citan documentos reales.
- **Saltarte la comprobación porque la herramienta tiene búsqueda web.** La búsqueda ayuda, pero el resumen de lo que encontró también puede ser erróneo.

## Para ir más a fondo

Los investigadores describen dos grandes tipos de alucinación: una salida que contradice la fuente proporcionada y una salida que ninguna fuente puede respaldar. Tu primer arreglo es distinto en cada caso. En el primero, afina el contexto y las instrucciones. En el segundo, añade recuperación o verificación. Un estudio del campo ofrece la taxonomía, y OpenAI ha publicado un análisis que sostiene que el entrenamiento y la evaluación premian adivinar frente a admitir la incertidumbre, lo que ayuda a explicar por qué los modelos adivinan con aplomo.

La generación aumentada por recuperación (consulta [RAG para principiantes](@guide:rag)) reduce las respuestas sin respaldo, pero no las elimina: el modelo puede ignorar, malinterpretar o fiarse demasiado del texto recuperado. En tu propio flujo, registra cada afirmación con su fuente y prueba un conjunto fijo de preguntas después de cada cambio.

**Cuándo esto no se aplica.** Para lluvia de ideas, ponerle nombre a algo o primeros borradores, una verificación completa es perder el tiempo. Ajusta el esfuerzo a lo que está en juego. Un chiste equivocado sale barato; una dosis equivocada, no.

## Preguntas frecuentes

### ¿Puedo conseguir que una IA deje de alucinar?

No. Puedes reducirlo con texto de origen, tareas acotadas y permiso para decir «no lo sé», pero no puedes eliminarlo. Cuenta con verificar todo lo que importe.

### ¿Las citas de una IA con búsqueda web cuentan como verificadas?

No. Abre el enlace y lee el pasaje correspondiente. La cita muestra dónde miró la herramienta, no que el resumen sea correcto.

### ¿Cuánto debe durar la comprobación?

Ajústala a lo que está en juego. En el caso anterior, seis afirmaciones llevaron unos 20 minutos. Un borrador informal puede necesitar dos minutos de lectura rápida.

## Fuentes

Última verificación: 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (documentación de Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Relacionado

- [Las alucinaciones de la IA, explicadas](@guide:hallucination)
- [Usar la IA con seguridad](@guide:safety)
- [RAG para principiantes](@guide:rag)
- [Lista de uso seguro de la IA](@res:safety)
- [Escribe mejores prompts](@guide:prompts)

## Lista imprimible {#print}

### Antes de preguntar

- [ ] Pegué el texto de origen cuando la respuesta debe salir de un documento.
- [ ] Le dije al modelo: «Si no estás seguro, dilo».
- [ ] Le pedí que no inventara fuentes, enlaces ni citas.
- [ ] Mantuve la tarea acotada y concreta.

### Afirmaciones de alto riesgo: comprueba siempre

| Tipo de afirmación | Cómo verificarla |
| --- | --- |
| Nombres, títulos, cargos | Sitio web oficial o directorio de confianza |
| Números y estadísticas | Informe o conjunto de datos original |
| Fechas y acontecimientos recientes | Noticias fiables o anuncio oficial |
| Citas y artículos | Busca el título y el autor en una biblioteca o base de datos |
| Enlaces | Ábrelos y lee la parte relevante |
| Citas textuales | Encuentra el texto original |
| Código, comandos, ajustes | Documentación oficial y una prueba de ejecución |
| Asuntos legales, médicos y financieros | Profesional cualificado o fuente oficial |

### Después de la respuesta

- [ ] Marqué cada afirmación que se puede comprobar.
- [ ] Abrí cada fuente y confirmé que dice lo que afirma la respuesta.
- [ ] Contrasté los puntos importantes con una segunda fuente independiente.
- [ ] Pregunté «¿Qué parte de mi texto respalda esto?» en las respuestas basadas en documentos.
- [ ] Repetí la pregunta de otra manera y comparé las respuestas.
- [ ] Eliminé o suavicé todo lo que no pude verificar.
- [ ] Anoté las fuentes que usé.
- [ ] Pedí a una persona cualificada que revisara el contenido de alto riesgo.

### Señales de alerta

- Detalles muy precisos sobre un tema poco conocido
- Fuentes que no encuentras
- Respuestas que cambian cuando vuelves a preguntar
- Tono seguro sin ninguna base declarada

### Recuerda

La salida de la IA es un borrador. Fluido no significa verdadero.
