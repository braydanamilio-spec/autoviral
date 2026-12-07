---
id: ai-learning-roadmap
title: Hoja de ruta para aprender IA: tu plan de 30 días en 1 h
description: Crea tu hoja de ruta para aprender IA en menos de una hora: seis hitos dan un plan de 30 días, un diario de aprendizaje y un primer paso hecho.
date: 2027-01-22
publish_at: 2027-01-22T11:00
order: 130
category: basics
tags: hoja de ruta|aprendizaje|Principiantes
tagkeys: roadmap|learning|beginners
flow: Semana 1 Bases>Semana 2 Prompts>Semana 3 Herramientas>Semana 4 Flujo de trabajo>Sigue practicando
glance: Duración=30 días, unos 20 minutos al día|Resultado=Un flujo de trabajo propio que funciona|Nivel=Sin programar
anchors: hoja de ruta para aprender IA|aprender IA desde cero para principiantes|aprender IA paso a paso|cómo aprender inteligencia artificial
sources: Google Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Glosario de Machine Learning de Google|https://developers.google.com/machine-learning/glossary;;OpenAI Docs: ingeniería de prompts|https://developers.openai.com/api/docs/guides/prompt-engineering;;Marco de gestión de riesgos de IA del NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, prompts, agents, free-workflow
level: Principiante
verified: 2026-12-02
value: Un cálculo de presupuesto de tiempo, un diario de aprendizaje para copiar y pegar con una columna de comprobación y una tabla de decisión para los 30 días siguientes (usar, automatizar o construir).
format: mini-project
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Por qué seis pestañas abiertas, tres cursos a medias y un montón de boletines te dejan sabiendo menos de IA que antes de empezar? Porque la información no es un camino. Lo que ayuda es un plan corto con un orden, un sitio donde anotar lo aprendido y una forma de demostrar que funcionó.

Este miniproyecto construye justo eso, en 45 a 60 minutos. Terminarás con una **hoja de ruta para aprender IA** de una página para los próximos 30 días (unos veinte minutos al día, sin programar), un diario de aprendizaje y el día 1 ya hecho. No serás experto al acabar el mes, pero entenderás las ideas clave, escribirás prompts útiles, usarás las herramientas con seguridad y tendrás un flujo de trabajo propio.

## Qué vas a construir

Necesitas una aplicación de notas o un archivo de texto, un calendario y una cuenta gratuita de un asistente. La hoja de ruta terminada es una sola nota con cuatro partes: un presupuesto de tiempo, una tabla de cuatro semanas, un diario que rellenas cada día y una dirección elegida para después del día 30.

Te conviene si has usado un asistente de chat unas cuantas veces y quieres usarlo mejor, si quieres el vocabulario sin una carrera de informática y si prefieres proyectos pequeños y prácticos a las clases largas. Si quieres construir modelos de aprendizaje automático desde cero, necesitas un camino más profundo en matemáticas y programación, y el [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) de Google es un sitio respetado por donde empezar más adelante. Esta hoja de ruta es para **usar** bien la IA.

## La construcción: seis hitos

### Hito 1 (5 minutos): fija tu presupuesto de tiempo

Veinte minutos durante 30 días son 600 minutos, o 10 horas. Escribe esa cifra al principio de tu nota. Si fallas cuatro días, son 26 sesiones, unas 8,7 horas, que siguen bastando porque los proyectos son pequeños. Si tu calendario solo permite dos huecos de 20 minutos a la semana, estira el plan a unas 15 semanas en vez de correr, ya que el orden de los temas importa más que el ritmo.

**Resultado esperado:** una línea en tu nota, como «20 min x 30 días = 600 min», y un número de sesiones que de verdad creas que puedes cumplir.

### Hito 2 (10 minutos): crea el diario de aprendizaje

Haz una segunda nota y pega este encabezado:

```
fecha | qué hice (guía / ejercicio) | una cosa que ya puedo explicar | cómo comprobé que funcionaba
[FECHA] | [p. ej. ejercicio de alucinaciones del día 5] | [una frase] | [p. ej. busqué las 3 fuentes, 1 no existía]
```

La última columna es lo esencial. «Lo comprobé» convierte la lectura en evidencia y crea el hábito de verificar las respuestas.

**Resultado esperado:** un diario vacío con las cuatro columnas, guardado donde lo veas a diario.

### Hito 3 (20 minutos): rellena las cuatro semanas

Copia esta tabla en tu nota de la hoja de ruta, abre cada guía una vez para confirmar que es la que quieres y borra lo que prefieras saltarte. No te preocupes por la asistencia perfecta: si fallas tres días, retoma donde lo dejaste.

| Semana | Tema y pasos diarios | Proyecto de la semana |
| --- | --- | --- |
| 1 (días 1 a 7) | Bases. Hojea el [glosario de IA](@guide:ai-glossary) y marca diez términos desconocidos; lee [qué son los tokens](@guide:tokens) y calcula los tokens de un correo; lee [cómo funciona un LLM](@guide:llm-explained); lee sobre la [ventana de contexto](@guide:context) y pruébala en un chat largo; lee la [guía de alucinaciones](@guide:hallucination) y comprueba tres fuentes que te dé un asistente; explica un chatbot en un párrafo; repasa | Una hoja de referencia de una página con tus diez términos |
| 2 (días 8 a 14) | Prompts. Lee la guía de ingeniería de prompts y anota objetivo, contexto, restricciones y formato; reescribe un prompt vago con los cuatro; haz una pregunta de tres maneras; prueba la [guía de prompts para principiantes](@guide:prompts); monta un esqueleto a partir de las [plantillas de prompts para el trabajo](@guide:prompt-templates-for-work); pide al asistente que cuestione tu plan; quédate con tus cinco mejores | Cinco prompts reutilizables para tareas que de verdad haces (la [guía de ingeniería de prompts](https://developers.openai.com/api/docs/guides/prompt-engineering) de OpenAI ayuda cuando uno rinde poco) |
| 3 (días 15 a 21) | Herramientas y confianza. Lee las [mejores herramientas de IA gratis](@guide:best-free-ai-tools) y elige dos; haz una misma tarea en ambas (nuestra [guía para elegir modelo](@guide:choosing-an-ai-model) da un método); revisa los ajustes de privacidad con la [lista de verificación de privacidad en IA](@guide:ai-privacy-checklist); lee [usar la IA con seguridad](@guide:safety) y escribe tu lista de «nunca pegar»; combina herramientas en una tarea; lee sobre los [agentes de IA](@guide:agents); ordena tus notas | Una hoja de «herramientas y confianza» de una página: herramientas, puntos fuertes, ajustes revisados y datos que nunca pegarás |
| 4 (días 22 a 28) | Flujo de trabajo. Elige una tarea semanal, como convertir notas de reunión en tareas pendientes; dibuja entrada, prompt, comprobación, salida y dónde revisa una persona; ejecútala a mano; arregla el paso más débil; escribe una guía paso a paso; si quieres, mira cómo n8n para principiantes podría automatizar un paso; cronométrala frente a la forma antigua | Un flujo de trabajo documentado |

Los días 29 y 30 son la revisión (ver el hito 6).

**Resultado esperado:** una nota con la hoja de ruta y cuatro semanas, cada una con un tema y un proyecto, y enlaces que puedes pulsar.

### Hito 4 (5 minutos): ponlo en el calendario

Programa 30 huecos de veinte minutos, o el número del hito 1, a la misma hora cada día. Nombra cada hueco con su número de día. Las sesiones cortas y repetidas ganan a un atracón de fin de semana, y practicar con tareas reales (correos, notas, planes que ya tienes) gana a los ejemplos de juguete.

**Resultado esperado:** entradas de calendario de «IA día 1» a «IA día 30», la primera para mañana.

### Hito 5 (15 minutos): haz el día 1 ahora

Abre el glosario, marca diez términos que no conocías y añade la primera fila a tu diario, incluyendo cómo lo comprobaste (por ejemplo, «volví a explicar tres términos en voz alta sin mirar»).

**Resultado esperado:** una fila rellenada en el diario y una lista de diez términos. Si te llevó más de veinte minutos, tus pasos diarios son demasiado grandes: divídelos.

### Hito 6 (5 minutos): decide qué viene después del día 30

Los días 29 y 30 mirarás atrás y preguntarás: qué ideas puedo explicar ya, qué prompts y herramientas reutilicé, dónde me falló la IA y cómo lo detecté, qué automatizaría después y qué sigo sin entender. Elige la dirección ahora para poder ajustarla más tarde:

| Tu objetivo | Próximos 30 días | Contrapartida |
| --- | --- | --- |
| Usar mejor la IA en el trabajo | Profundizar en prompts y construir dos flujos de trabajo más | El beneficio más rápido, poca profundidad técnica |
| Crear contenido | [IA para creadores de YouTube](@guide:ai-for-youtube-creators) o un [flujo de escritura de contenido](@guide:ai-content-writing-workflow) | Práctico, pero exige el hábito de verificar datos |
| Automatizar tareas repetitivas | Una herramienta sin código como n8n, una automatización cada vez | Requiere cuidado con permisos y datos |
| Construir productos o modelos | Programación y el Machine Learning Crash Course de Google | Mucho más largo; matemáticas y código de verdad |
| Liderar o gobernar el uso de la IA | Lecturas sobre riesgo y políticas, como el [marco de gestión de riesgos de IA del NIST](https://www.nist.gov/itl/ai-risk-management-framework) | Menos práctica directa, más criterio |

**Resultado esperado:** una fila elegida, escrita al final de tu nota de la hoja de ruta.

## Si no ha funcionado

- **Te saltaste tres días y te sientes atrasado.** Retoma en el siguiente número de día. El plan no penaliza los huecos, y el orden importa más que las fechas.
- **Veinte minutos no bastan para los pasos de un día.** Reparte el día en dos sesiones y pasa el plan a unas 15 semanas, como en el hito 1.
- **No paras de añadir vídeos y herramientas nuevas.** Termina primero el proyecto de esta semana y compara herramientas una sola vez, en la semana 3. Nuestra [guía para elegir modelo](@guide:choosing-an-ai-model) explica por qué cambiar constantemente cuesta más de lo que aporta.
- **No sabes decir cómo comprobaste algo.** No lo anotes todavía. Una respuesta fluida no es una respuesta verificada, así que vuelve atrás y compruébala.
- **No tienes claro qué es seguro pegar.** Haz pronto la lista de «nunca pegar» y practica con material ficticio o público.

## Para ir más a fondo: por qué esta estructura

El orden es deliberado: primero el vocabulario, para que tokens, ventanas de contexto y alucinaciones expliquen la mayoría de las sorpresas posteriores; luego los prompts, la habilidad con más impacto porque mejora todos los demás pasos; después las herramientas y la privacidad; y por último un flujo de trabajo que documentas. El [glosario de Machine Learning](https://developers.google.com/machine-learning/glossary) de Google es una buena referencia cuando no conozcas un término de cualquier guía.

**Cuándo esto no se aplica:** Si estás cambiando de carrera hacia la ingeniería de aprendizaje automático, 30 días usando herramientas son solo el primer paso, y necesitarás matemáticas y programación. Si tu empresa restringe las herramientas de IA, sigue su política y practica solo con material público. Si ya escribes buenos prompts, sáltate la semana 2 y dedica ese tiempo a la semana 4.

## Empieza hoy tu primera semana

Abre el [recurso gratuito de flujo de trabajo](@res:free-workflow), copia la plantilla en una aplicación de notas junto a tu diario y programa para mañana tu primera sesión de veinte minutos.

## Ideas clave

- Un plan corto y estructurado gana a un flujo interminable de contenido.
- Primero las bases, luego los prompts, después las herramientas y la confianza, y al final un flujo documentado.
- Lleva un diario con una columna «cómo comprobé que funcionaba» y verifica antes de fiarte.
- Crea pronto hábitos de privacidad y compara herramientas una vez, no cada semana.
- Elige tu próxima dirección antes de que termine el día 30.

## Preguntas frecuentes

### ¿Cuánto se tarda en aprender IA siendo principiante?
Puedes aprender a usar bien las herramientas de IA en aproximadamente un mes de sesiones diarias cortas. Llegar a ser ingeniero o investigador de IA lleva mucho más tiempo y exige más matemáticas y programación.

### ¿Necesito saber programar para aprender IA?
No para usar asistentes, escribir prompts o montar flujos de trabajo sencillos. Programar se vuelve importante si quieres construir modelos o aplicaciones a medida.

### ¿Qué debo aprender primero sobre IA?
Empieza por el vocabulario básico: tokens, ventanas de contexto y alucinaciones. Después pasa a los prompts, que mejoran casi cualquier otra tarea.

### ¿Con qué herramienta de IA debería empezar un principiante?
Cualquier asistente importante con plan gratuito es un buen punto de partida. Prueba dos, compáralos en una tarea que te importe y revisa los límites actuales del plan y los ajustes de privacidad antes de comprometerte.

### ¿Cómo sigo unas noticias de IA que cambian tan rápido?
No necesitas seguirlas a diario. Aprende los fundamentos, revisa tus herramientas una vez al mes y consulta la documentación oficial de cada proveedor para las funciones y precios actuales.
