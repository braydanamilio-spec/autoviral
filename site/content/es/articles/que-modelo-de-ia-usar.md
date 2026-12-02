---
id: choosing-an-ai-model
title: Qué modelo de IA usar: un camino de decisión práctico
description: Qué modelo de IA usar según tu tarea: un camino de decisión con pasos claros para elegir sin perseguir cada novedad ni gastar de más.
date: 2026-12-19
publish_at: 2026-12-19T11:00
order: 129
category: basics
tags: modelos de IA|elegir modelo|coste
tagkeys: models|choosing|cost
flow: Define la tarea>Elige el nivel de modelo>Prueba con tus ejemplos>Mide calidad y coste>Revisa cada trimestre
glance: Criterio principal=la tarea, no la última novedad|Niveles=potente, equilibrado y rápido|Prueba=tus propios ejemplos reales
anchors: qué modelo de IA usar|elegir un modelo de IA|qué modelo elegir|modelo de IA adecuado|cómo elegir un modelo
sources: Anthropic: panorama de modelos|https://platform.claude.com/docs/en/about-claude/models/overview;;Anthropic: cómo elegir un modelo|https://platform.claude.com/docs/en/about-claude/models/choosing-a-model;;OpenAI: documentación de modelos|https://developers.openai.com/api/docs/models
related: compare, tokens, caching, context
level: Intermedio
verified: 2026-12-02
value: A copy-paste blind-evaluation sheet and a stated-assumptions cost formula, plus the effort-versus-model lever and a when-not-to-bother rule.
---

Camila lleva un equipo pequeño de atención al cliente y cada semana alguien le pasa un enlace con la misma noticia: «ha salido un modelo nuevo, ¿lo cambiamos?». Hace dos meses cambió de modelo y las respuestas mejoraron un poco, pero la factura subió bastante. El mes pasado volvió al anterior y nadie notó la diferencia. Se pregunta si hay una forma de decidir sin vivir pendiente de cada lanzamiento.

La hay. Saber **qué modelo de IA usar** no consiste en memorizar nombres, sino en seguir un camino corto: partir de la tarea, elegir un nivel de modelo, probarlo con tus propios ejemplos y medir calidad frente a coste. En esta guía lo recorremos paso a paso, con criterios que siguen valiendo cuando cambian los nombres.

## Por qué los nombres de modelos no son una buena brújula

Los fabricantes lanzan versiones nuevas con frecuencia, retiran otras y cambian los precios. Cualquier tabla con nombres y cifras queda anticuada pronto, y por eso en esta guía no verás ninguna. Lo que sí se mantiene es la **estructura**: casi todos los proveedores ofrecen varios niveles de modelo, desde uno muy capaz y más lento hasta otro pequeño, rápido y barato.

La [documentación de Anthropic sobre sus modelos](https://platform.claude.com/docs/en/about-claude/models/overview), por ejemplo, presenta una familia con descripciones distintas según el nivel: unos modelos pensados para razonamiento exigente y tareas largas, otros para un equilibrio entre velocidad e inteligencia, y otros para tareas de alto volumen y baja latencia, como clasificar, extraer datos o enrutar mensajes. La [documentación de modelos de OpenAI](https://developers.openai.com/api/docs/models) también orienta la elección por tipo de tarea: un modelo insignia para razonamiento y programación complejos, uno para el trabajo cotidiano y otro, más eficiente, para tareas enfocadas de gran volumen. Lo que importa es la idea, no los nombres, que cambian.

## Paso 1: describe la tarea con precisión

Antes de mirar modelos, responde por escrito a estas preguntas:

1. **¿Qué entra y qué sale?** Texto corto, documentos largos, imágenes, código.
2. **¿Qué tan difícil es?** Clasificar un correo es distinto de razonar sobre un contrato.
3. **¿Cuánto error tolero?** No es lo mismo un borrador interno que un texto legal.
4. **¿Con qué frecuencia se repite?** Diez veces al día o diez mil.
5. **¿Qué velocidad necesito?** Una respuesta en tiempo real o un proceso nocturno.

Con eso ya sabes más de lo que parece. Una tarea sencilla, repetitiva y tolerante a errores pequeños pide un modelo ligero. Una tarea de razonamiento complejo, con poco margen de error y poco volumen, justifica uno potente.

## Paso 2: elige un nivel, no una marca

Piensa en tres niveles y empieza por el que parezca suficiente:

| Nivel | Se le da bien | Ejemplos de tarea | Ten en cuenta |
| --- | --- | --- | --- |
| Potente | Razonamiento complejo, tareas largas, código difícil | Análisis de documentos densos, planificación de varios pasos | Suele costar más y tardar más |
| Equilibrado | Trabajo cotidiano con buena calidad y velocidad razonable | Redacción, resúmenes, programación general | Es un buen punto de partida |
| Rápido y económico | Alto volumen y tareas acotadas | Clasificar, extraer campos, enrutar consultas | Puede fallar en matices o razonamientos largos |

Esta tabla es una orientación general, no una promesa sobre ningún modelo concreto: las capacidades reales deben comprobarse en la documentación vigente del proveedor y, sobre todo, con tus propias pruebas.

Si dudas, la recomendación habitual es **empezar por el nivel equilibrado** y subir o bajar según lo que veas. Subir de nivel tiene sentido cuando el modelo falla en razonamiento o en seguir instrucciones largas; bajar tiene sentido cuando los resultados son iguales de buenos y quieres reducir coste o latencia.

## Paso 3: prueba con tus propios ejemplos

Las clasificaciones públicas son una pista, pero no conocen tu tarea. Lo único fiable es una pequeña prueba propia:

1. Reúne entre diez y treinta ejemplos reales de tu trabajo, incluyendo casos difíciles.
2. Escribe a mano, para cada uno, cómo sería una buena respuesta.
3. Ejecuta el mismo prompt en dos o tres niveles de modelo.
4. Compara los resultados a ciegas, sin saber qué modelo respondió cada vez.
5. Puntúa con criterios simples: correcto, útil, tono adecuado, errores graves.

Fíjate en que no hace falta un laboratorio. Una hoja de cálculo basta. Si en tus pruebas el modelo más económico acierta lo mismo que el potente, ya tienes tu respuesta. Para mejorar los prompts de prueba, repasa nuestra guía de [cómo escribir prompts](@guide:prompts).

### Cuidado con los casos que no se ven en la prueba

Un modelo puede brillar en veinte ejemplos y fallar en el vigésimo primero. Incluye al menos algunos ejemplos raros: datos incompletos, entradas ambiguas, textos largos o con errores. Y revisa siempre si hay [alucinaciones](@guide:hallucination), porque un modelo más potente no está libre de ellas.

## Paso 4: mide calidad, coste y velocidad juntos

Elegir solo por calidad lleva a gastar de más; elegir solo por precio lleva a rehacer trabajo. Para decidir con cabeza, mide los tres factores:

- **Calidad**: porcentaje de respuestas aceptables según tus criterios.
- **Coste**: la mayoría de las API cobran por [token](@guide:tokens), tanto de entrada como de salida. Consulta la página de precios vigente del proveedor y calcula con tu volumen real.
- **Velocidad**: el tiempo de respuesta importa si hay una persona esperando.

Dos ideas ayudan a reducir el coste sin cambiar de modelo. La primera es acortar lo que envías: cuanto más texto mandas, más tokens consumes, y la [ventana de contexto](@guide:context) no se llena gratis. La segunda es aprovechar el [prompt caching](@guide:caching) cuando repites un mismo bloque largo de instrucciones o documentos: los proveedores que lo ofrecen describen en su documentación cómo funciona y cuánto afecta al precio.

## Paso 5: combina modelos cuando tiene sentido

No tienes que usar un único modelo. Un patrón habitual es dividir el trabajo:

- Un modelo rápido clasifica y filtra las consultas entrantes.
- Un modelo equilibrado redacta las respuestas habituales.
- Un modelo potente se reserva para los casos complejos o delicados.

Este enfoque reduce coste y mantiene la calidad donde importa, aunque añade complejidad: más piezas que probar y mantener. Empieza simple y añade niveles solo si los números lo justifican.

## Paso 6: decide cuándo cambiar de modelo

Aquí vuelve Camila. Para no perseguir cada lanzamiento, fija una regla:

1. Revisa novedades **una vez por trimestre** (Anthropic ofrece una [guía para elegir modelo](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)), o cuando un modelo que usas vaya a retirarse. Los proveedores publican sus calendarios de retirada en su documentación.
2. Si hay un candidato interesante, pásalo por tu mismo conjunto de pruebas.
3. Cambia solo si mejora calidad, coste o velocidad de forma clara para tu tarea.
4. Guarda los resultados con fecha para poder comparar la próxima vez.

Así conviertes una decisión emocional («ha salido uno nuevo») en una decisión de datos. Si quieres criterios generales para comparar asistentes de chat de uso cotidiano, lee nuestra comparativa de [ChatGPT, Claude y Gemini](@guide:compare).

## Errores frecuentes al elegir un modelo

- Usar siempre el más potente «por si acaso» y pagar de más.
- Cambiar de modelo sin repetir las pruebas.
- Fiarse de una sola clasificación pública.
- Olvidar que los modelos pueden retirarse y no tener plan B.
- Probar con ejemplos demasiado fáciles.
- No medir el coste real con el volumen de producción.

Para saber más sobre cómo trabajamos y verificamos la información, visita la página [sobre nosotros](@page:about).

## Para ir más a fondo: hoja de evaluación, fórmula de coste y la palanca del esfuerzo

**Hoja de evaluación a ciegas** (una fila por ejemplo; la columna «modelo» la rellena otra persona o un script después de puntuar):

```text
id | entrada (resumen) | respuesta ideal | respuesta A | respuesta B | puntos A (0-2) | puntos B (0-2) | error grave (s/n) | modelo A/B
```

Puntuación: 2 = correcta y útil, 1 = utilizable con retoques, 0 = incorrecta. Un solo «error grave» en un caso crítico descarta al modelo aunque la media sea buena.

**Fórmula de coste con supuestos declarados.** Coste mensual = peticiones × (tokens de entrada × precio de entrada + tokens de salida × precio de salida) / 1.000.000. Los precios por millón de tokens salen de la página oficial del proveedor el día que calculas; no los copies de un artículo. Ejemplo con números inventados solo para ilustrar el cálculo: 10.000 peticiones, 800 tokens de entrada, 200 de salida, 1 € por millón de entrada y 5 € por millón de salida dan 10.000 × (800 × 1 + 200 × 5) / 1.000.000 = 18 € al mes. Con ese mismo volumen, un modelo diez veces más caro costaría diez veces más: por eso importa medir si de verdad lo necesitas.

**La palanca que se olvida: el esfuerzo.** La [guía de Anthropic para elegir modelo](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) señala que algunos modelos tienen un parámetro de esfuerzo que cambia inteligencia por latencia y coste dentro del mismo modelo, y que ajustarlo suele ser mejor palanca que cambiar de modelo (comprobado el 2026-12-02). Antes de saltar de nivel, prueba el mismo modelo con menos o más esfuerzo en tu hoja de evaluación. La misma guía describe dos puntos de partida: empezar por un modelo rápido y subir solo si hace falta, o empezar por uno potente y optimizar después.

**Marco de decisión resumido:**

| Señal en tus pruebas | Acción |
| --- | --- |
| Los tres niveles aciertan igual | Quédate con el más barato |
| Falla en razonamiento largo o instrucciones complejas | Sube de nivel o de esfuerzo |
| Acierta pero tarda demasiado | Baja de nivel o de esfuerzo; considera caché |
| Falla solo en casos raros | Mejora el prompt o añade un revisor antes de pagar más |

**Cuándo estos consejos NO se aplican.** Si solo usas un chat de forma ocasional, no necesitas hojas ni fórmulas: usa lo que ofrezca tu aplicación. Y si el proveedor decide por ti qué modelo responde (como en muchas aplicaciones de chat), la elección real es de plan, no de modelo.

## Tu primera tabla de decisión en 30 minutos

Crea una hoja con cuatro columnas: tarea, nivel elegido, motivo y fecha de revisión. Rellénala con las cinco tareas de IA que más usas. Probablemente descubras que la mayoría funciona con un nivel equilibrado o ligero, y que solo una o dos justifican un modelo potente.

Para calcular con criterio la parte del coste, descarga la [guía rápida de tokens](@res:tokens) y úsala como punto de partida para tus propias pruebas.

## Conclusiones clave

- Elige por tarea y por nivel de modelo, no por el nombre del último lanzamiento.
- Empieza por un nivel equilibrado y sube o baja según tus propias pruebas.
- Prueba con diez o treinta ejemplos reales, a ciegas y con criterios simples.
- Mide calidad, coste y velocidad juntos, y consulta siempre los precios vigentes.
- Revisa novedades con una frecuencia fija y cambia solo si los datos lo justifican.

## Preguntas frecuentes

### ¿Qué modelo de IA es el mejor en general?

No existe uno mejor para todo. Depende de la tarea, del presupuesto y de la velocidad que necesites. Un modelo potente puede ser excesivo para clasificar mensajes, y uno ligero puede quedarse corto en razonamientos largos. Lo más fiable es probar con tus propios ejemplos.

### ¿Me conviene siempre el modelo más nuevo?

No necesariamente. Los modelos nuevos suelen mejorar en algunos aspectos, pero pueden cambiar de coste o de comportamiento. Pásalos por tus pruebas y cambia solo si hay una mejora clara para tu caso.

### ¿Cómo sé si un modelo más barato es suficiente?

Compáralo con uno más potente usando los mismos ejemplos reales y puntuando a ciegas. Si el resultado es igual de bueno para tu tarea, el más económico es suficiente. Repite la prueba de vez en cuando.

### ¿Qué diferencia hay entre usar un chat y una API para elegir modelo?

En el chat, la aplicación suele decidir qué modelos ofrece y con qué límites; en la API eliges tú el modelo y pagas normalmente por tokens. La lógica de elegir por tarea y probar es la misma en ambos casos.

### ¿Con qué frecuencia debo revisar mi elección?

Una revisión trimestral suele bastar, además de cuando un proveedor anuncie la retirada de un modelo que uses. Así evitas perseguir cada novedad sin quedarte con una opción obsoleta.
