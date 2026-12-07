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
value: Una hoja de evaluación a ciegas lista para copiar y pegar, una fórmula de coste con los supuestos a la vista, la palanca del esfuerzo frente al modelo y una regla para saber cuándo no merece la pena.
format: decision-tree
opening: definition-contrast
---

Elegir un modelo no es elegir una marca. Una marca es un logotipo y una suscripción. Un modelo es una combinación concreta de calidad, velocidad, precio, cantidad de texto que puede considerar, herramientas que puede usar y política de datos aplicable, y todo eso varía según el nivel incluso dentro de una misma empresa. Preguntar «¿cuál es el mejor modelo?» mezcla ambas cosas, y ninguna clasificación puede responder por tu tarea de un martes cualquiera.

Por eso esta guía parte de tu situación. Responde las preguntas de abajo en orden, sigue la rama y acabarás en un nivel y una pequeña prueba, no en el nombre de un producto. Los nombres cambian cada pocas semanas; para ver las gamas vigentes ve a las páginas de los propios fabricantes: el [panorama de modelos de Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview) y su guía para [elegir un modelo](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model), la [página de modelos de OpenAI](https://developers.openai.com/api/docs/models) y la [de modelos Gemini de Google](https://aistudio.google.com/docs/models). Los benchmarks públicos sirven para armar una lista corta, pero miden cosas concretas en condiciones concretas y rara vez se parecen a tus documentos, tu tono o tu tolerancia al riesgo.

## El árbol

Léelo de arriba abajo. Detente en la primera rama que se cumpla.

```
P1  ¿La entrada contendrá datos privados o confidenciales?
 |- SÍ -> Revisa PRIMERO el tipo de cuenta y las condiciones de datos. ¿No son
 |        aceptables? Para, o quita los datos. ¿Lo son? Pasa a P2 solo con
 |        herramientas aprobadas.
 '- NO -> P2

P2  ¿Una respuesta errónea te cuesta más de una hora de arreglos?
 |- SÍ -> Hoja C (el más capaz) + verificación independiente
 '- NO -> P3

P3  ¿La entrada es larga (un informe entero, un contrato, muchas páginas)?
 |- SÍ -> Modelo con contexto suficiente; hoja B o C. Verifica con la fuente.
 '- NO -> P4

P4  ¿Lo ejecutarás cientos o miles de veces (clasificar, etiquetar, extraer)?
 |- SÍ -> Hoja A (rápido y barato) + lista clara de etiquetas + prueba con una muestra
 '- NO -> P5

P5  ¿Necesitas búsqueda web, archivos, imágenes, hojas de cálculo o ejecutar código?
 |- SÍ -> Elige la app o el plan que ofrezca la herramienta, y su nivel equilibrado (hoja B)
 '- NO -> Hoja B (equilibrado); baja a A si es más de lo que necesitas
```

## Cómo leer cada rama

### P1: primero la sensibilidad

Probar la calidad es tiempo perdido si el tipo de cuenta o las condiciones de datos descartan la herramienta, así que resuelve esto antes que nada. Nuestra guía de [uso seguro de la IA](@guide:safety) detalla qué mirar. Si no puedes confirmar las condiciones, quita los datos sensibles o usa otra herramienta aprobada.

### P2: el coste esperado de un error

Una regla sencilla: si una respuesta errónea te cuesta una hora de arreglos aunque solo sea en unos pocos casos de cada cien, un nivel más capaz puede salir rentable. Para una decisión de mucho riesgo, usa la opción más capaz a tu alcance, verifica por otra vía e involucra a una persona cualificada. La guía de [alucinaciones](@guide:hallucination) muestra cómo comprobar los resultados.

### P3: la longitud

¿Cuánto texto tiene que sostener el modelo a la vez? Lee sobre la [ventana de contexto](@guide:context) y los [tokens](@guide:tokens): las entradas largas cuestan más y pueden poner a prueba a los modelos. Con un informe largo, entrega el texto completo y comprueba los puntos clave contra el original.

### P4: el volumen

¿Una pregunta al día o diez mil peticiones al mes? A gran volumen mandan el coste y la caché; mira [qué es el prompt caching](@guide:caching).

### P5: herramientas y el resto

No todos los modelos ni todas las apps ofrecen todas las herramientas. La velocidad y el presupuesto (gratis, suscripción o pago por uso; consulta la página de precios vigente) desempatan. Algunas apps eligen el modelo por ti automáticamente; en ese caso, los niveles de abajo siguen describiendo el patrón.

## Las hojas: qué eliges y qué te cuesta

La mayoría de los proveedores ofrece más o menos tres niveles. Los nombres difieren, pero las contrapartidas son estables.

| Hoja | Nivel | Bueno para | Contrapartida |
| --- | --- | --- | --- |
| A | Rápido y pequeño | Reescribir, etiquetar, resúmenes cortos, borradores que vas a editar | Puede decepcionar en razonamiento sutil o documentos largos |
| B | Equilibrado | Redacción cotidiana, análisis, ayuda con código | Una opción por defecto razonable, ni la más barata ni la más potente |
| C | El más capaz (a menudo con razonamiento extendido) | Problemas difíciles, documentos largos, errores caros | Más lento y más caro |

La regla práctica: **empieza por el medio, baja si es más de lo que necesitas y sube solo si los resultados se quedan cortos en tu prueba.** Subir debe responder a evidencia, no a publicidad.

Dónde suelen caer las tareas comunes: reescribir un párrafo con un tono más cercano es A o B. Resumir un informe largo es B o C con verificación. Depurar un script es B o C, idealmente con ejecución de código o integración en el editor. Las preguntas cotidianas y el aprendizaje caben en un asistente gratuito. Clasificar cientos de mensajes de soporte es A con una lista clara de etiquetas. Para ver los grandes asistentes lado a lado, lee nuestra [comparativa de ChatGPT, Claude y Gemini](@guide:compare).

## Prueba antes de comprometerte

El árbol te da un candidato. Una prueba de diez minutos lo confirma.

1. Reúne **de tres a cinco ejemplos reales** de tu tarea, sin datos sensibles.
2. Escribe **un solo prompt claro**, con la misma redacción para todos los modelos (mira la guía de [prompts](@guide:prompts)).
3. Pasa cada ejemplo por dos o tres modelos o niveles candidatos.
4. **Puntúa los resultados** por exactitud, utilidad, tono y esfuerzo para corregirlos.
5. Anota la **velocidad y el coste** junto a la calidad.
6. **Quédate con la opción más barata que alcance tu listón** y apunta por qué.

Puntúa tú mismo, o al menos comprueba por muestreo, en lugar de dejar que un modelo califique sus propias respuestas. Después ponle fecha de caducidad a la decisión: revísala cada mes o cuando cambie un precio, una política, un nivel o la tarea, e ignora los anuncios de lanzamientos entre medias. Cambiar constantemente te cuesta hábitos de prompts e instrucciones guardadas.

## Para ir más a fondo: pon números a la decisión

### Estima el coste con supuestos explícitos

Con una API o cualquier plan de pago por uso, el coste mensual es aproximadamente peticiones x (tokens de entrada x precio de entrada + tokens de salida x precio de salida). Los precios de abajo son **marcadores hipotéticos**, no los precios reales de ningún fabricante. Sustitúyelos por las cifras de la página de precios vigente.

| | Nivel A (marcador) | Nivel B (marcador) |
| --- | --- | --- |
| Precio de entrada por millón de tokens | 1 | 5 |
| Precio de salida por millón de tokens | 4 | 20 |
| Carga: 10.000 peticiones, 2.000 tokens de entrada y 500 de salida cada una (20 M de entrada, 5 M de salida) | 20 + 20 = 40 al mes | 100 + 100 = 200 al mes |

La diferencia es de 160 al mes. Sube de nivel solo si los mejores resultados valen más que eso. Si las mismas instrucciones largas se repiten en cada petición, el [prompt caching](@guide:caching) puede cambiar la cuenta.

### Una hoja de puntuación para copiar

```
tarea: [UNA FRASE]        regla obligatoria: [p. ej. ninguna cifra inventada]
ejemplo | modelo/nivel | ¿correcto? (0-2) | ¿tono ok? (0-2) | min. para corregir | seg. de respuesta
1       | [A]          |                  |                 |                    |
1       | [B]          |                  |                 |                    |
```

Usa el mismo prompt en todas las filas. Si un modelo incumple la regla obligatoria, queda descalificado, sean cuales sean sus demás notas.

### Trampas habituales

- **Juzgar con un solo ejemplo:** usa al menos tres a cinco.
- **Prompt afinado para un solo modelo:** una hora puliendo el prompt de A y luego una comparación injusta con un prompt B sin afinar.
- **Ignorar las retiradas:** los fabricantes retiran versiones antiguas según calendarios publicados (mira la [página de retiradas de Anthropic](https://platform.claude.com/docs/en/about-claude/model-deprecations)); fija una versión en tus automatizaciones y pon un recordatorio.
- **Dejar la política de datos para el final:** por eso P1 está arriba del árbol.

**Cuándo esto no se aplica:** si tu aplicación elige el modelo por ti, o tu empresa impone uno, no puedes escoger nivel, y lo útil es la prueba: aprende en qué falla y compénsalo en tu prompt. Los precios de este artículo no son cifras reales a propósito, así que consulta siempre las páginas de los fabricantes.

## Descarga la hoja de comparación

¿Quieres una estructura para tus propias pruebas? Usa el [recurso gratuito](@res:free-workflow) para anotar en un solo sitio tu tarea, tus restricciones, las puntuaciones y la elección final.

## Ideas clave

- Empieza por la tarea y las restricciones, no por una clasificación ni una marca.
- Resuelve primero la sensibilidad de los datos; luego el coste del error, la longitud, el volumen y las herramientas.
- Piensa en niveles (rápido, equilibrado, el más capaz) y sube solo cuando tu prueba lo exija.
- Prueba dos o tres opciones con tres a cinco ejemplos reales antes de decidir.
- Fija una fecha de revisión e ignora el ruido de los lanzamientos entre tanto.

## Preguntas frecuentes

### ¿Cuál es el mejor modelo de IA en general?

No existe un único mejor modelo para todas las tareas. La calidad, la velocidad, el coste y las herramientas varían, así que la mejor elección depende de tu trabajo, tus restricciones y una prueba rápida con tus propios ejemplos.

### ¿Necesito siempre el modelo más reciente?

Normalmente no. El más nuevo o más capaz puede ser más lento y más caro, y uno más pequeño puede resolver tareas simples perfectamente. Cambia cuando tu propia prueba muestre una diferencia real.

### ¿Son fiables las puntuaciones de los benchmarks para elegir?

Sirven para armar una lista corta, pero miden tareas concretas en condiciones concretas. Tus propios documentos y tus criterios son mejor guía.

### ¿Uso un asistente para todo o varios?

Uno es más sencillo, y a mucha gente le basta con un único asistente equilibrado. Usar un segundo para trabajos concretos, como documentos largos o código, tiene sentido cuando tienes pruebas de que ayuda.

### ¿Cada cuánto debo revisar mi elección?

Una revisión mensual o trimestral basta para la mayoría. Hazla antes si cambian los precios, las políticas o tus tareas.
