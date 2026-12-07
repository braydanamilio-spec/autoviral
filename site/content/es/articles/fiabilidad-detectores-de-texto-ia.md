---
id: ai-writing-detectors
title: Fiabilidad de los detectores de texto IA: qué prueba una nota
seo_title: Detector de texto IA: ¿es realmente fiable?
description: Un detector de texto IA da una estimación, no una prueba. Qué hallaron las pruebas publicadas, el riesgo de falsos positivos y cómo revisar con justicia.
order: 235
category: basics
tags: detectores de IA|falsos positivos|integridad académica
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Obtén una puntuación>Trátala como una pista>Reúne otras pruebas>Habla con quien escribió>Decide con justicia
glance: Una puntuación es=una estimación, no una prueba|Riesgo principal=acusar a un autor real|Mejores pruebas=borradores, fuentes, conversación
anchors: detector de texto IA|qué tan fiables son los detectores de IA|falso positivo de un detector de IA|fiabilidad de la detección de texto IA
sources: OpenAI: clasificador para señalar texto escrito por IA|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;Ayuda de OpenAI: docentes y contenido generado por IA|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff y otros: pruebas de herramientas de detección|https://arxiv.org/abs/2306.15666;;Liang y otros: detectores GPT y escritores no nativos|https://arxiv.org/abs/2304.02819;;Universidad de Sídney: uso responsable de la IA para estudiantes|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Universidad Vanderbilt: desactivación del detector de IA de Turnitin|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Principiante
value: Una calculadora ejecutable de tasas base que muestra cuántas alertas recaen en autores reales con tasas de error supuestas, más una lista de revisión justa.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

26 % y 9 %. Son las cifras que OpenAI publicó sobre su propio clasificador con un conjunto de pruebas en inglés. Etiquetó el 26 % de los textos escritos por IA como «likely AI-written» (probablemente escrito por IA) y puso esa misma etiqueta al 9 % de los textos escritos por personas. OpenAI retiró la herramienta el 20 de julio de 2023 citando su baja tasa de acierto.

Era una herramienta antigua, así que las cifras no describen todos los productos actuales. La lección sigue en pie: un **detector de texto IA** devuelve una conjetura sobre un texto. No observa quién lo escribió. Usa la puntuación como motivo para mirar más a fondo, nunca como la prueba misma.

## Qué puede y qué no puede saber un detector

Un detector lee el texto terminado y compara sus patrones con los que aprendió a partir de ejemplos. No estaba presente cuando se escribió. No puede ver los borradores, las notas ni a quien escribe.

| Un resultado puede sugerir | Un resultado no demuestra |
|---|---|
| La redacción se parece a texto que la herramienta considera hecho por máquina | Quién tecleó las palabras |
| Este pasaje quizá merezca una segunda mirada | Que se haya incumplido una norma |
| La estimación de la herramienta para esta versión del texto | Si la ayuda de IA estaba permitida en esta tarea |
| Nada seguro cuando la puntuación es baja | Que lo escribió una persona |

Las dos últimas filas se olvidan con facilidad. Un estudiante puede haber usado una herramienta permitida y haberlo declarado. Una puntuación baja tampoco es un certificado.

## Qué hallaron las pruebas publicadas

- **Una prueba con muchas herramientas.** Weber-Wulff y colaboradores probaron 12 herramientas públicas y dos sistemas comerciales con textos de la época de ChatGPT. Concluyeron que las herramientas no eran precisas ni fiables y que tendían a etiquetar el texto como escrito por personas.
- **Escritores no nativos.** Liang y colaboradores probaron varios detectores muy usados. Los textos de personas cuyo inglés no es nativo se clasificaban sistemáticamente mal como generados por IA, mientras que los textos de nativos se identificaban correctamente. Los autores pidieron cautela en contextos de evaluación o educativos.
- **El creador de ChatGPT.** Un artículo de ayuda de OpenAI para docentes dice que su investigación no mostró que los detectores fueran lo bastante fiables para juzgar a estudiantes. También advierte que a veces se marca como generado por IA un texto humano.
- **Textos cortos o poco habituales.** OpenAI informó de que su clasificador no era fiable con textos breves, funcionaba peor fuera del inglés y no era fiable con código.

Estos estudios son de 2023. Desde entonces las herramientas y los modelos han cambiado, en ambos sentidos. Toma los resultados como evidencia de tipos de fallo conocidos, no como una clasificación actual. Ante cualquier herramienta que valores, pregunta en qué idiomas, longitudes de texto y grupos de escritores se probó su cifra de precisión.

## Por qué un error pequeño sigue dañando a personas

Importan dos números. La **tasa de falsos positivos** es la proporción de textos humanos que quedan marcados. La **tasa de detección** es la proporción de textos de IA que quedan marcados. Ninguna te dice la probabilidad de que un texto marcado concreto sea realmente de IA. Eso depende además de lo común que sea el texto de IA en el montón.

La Universidad Vanderbilt señaló esto cuando desactivó el detector de IA de Turnitin en 2023. Observó que Turnitin afirmaba tener una tasa de falsos positivos del 1 %. Aplicada a los 75.000 trabajos que la universidad había enviado en 2022, esa tasa podría haber supuesto unos 750 trabajos mal etiquetados.

Puedes probar tus propios supuestos con este breve script. Todos los datos de entrada son inventados a modo de ejemplo. Ninguno mide un producto.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

La salida es:

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

La herramienta es idéntica en las tres líneas. Solo cambió la proporción de texto de IA. En la última línea, más de la mitad de las personas marcadas no hizo nada de eso. En la vida real casi nunca conoces esa proporción, así que no puedes calcular las probabilidades para una persona concreta.

## Una forma justa de tratar una alerta

Para docentes, editores y responsables de equipo, una alerta debe iniciar un proceso, no cerrarlo.

1. Anota la herramienta, la fecha, el texto revisado y la redacción exacta del resultado.
2. Comprueba qué norma se aplicaba. ¿La ayuda de IA estaba prohibida, limitada o permitida con declaración?
3. Abre las fuentes citadas. Las referencias inventadas son algo que puedes verificar directamente. Mira [por qué la IA se inventa cosas](@guide:hallucination).
4. Pide borradores, notas o historial de versiones, recordando que no todo el mundo los conserva.
5. Habla con quien escribió sobre el argumento y cómo lo construyó. Deja que responda antes de decidir nada.
6. Sigue el procedimiento publicado, incluida la apelación. No bases la conclusión solo en la puntuación.

La página para estudiantes de la Universidad de Sídney dice que la puntuación de un detector no es la única prueba que se usa en sus casos de integridad. Otras instituciones tienen sus propios procedimientos, así que lee el tuyo.

Piensa también en la privacidad. Pegar el trabajo de alguien en una web de terceros lo envía a esa empresa. Vanderbilt incluyó entre sus preocupaciones un tratamiento de datos poco claro. Consulta primero las herramientas aprobadas por tu institución y la [lista de verificación de privacidad en IA](@guide:ai-privacy-checklist).

## Si han marcado tu propio texto

No entres en pánico ni inventes nada. Pregunta qué herramienta se usó, qué dijo el resultado y qué otras pruebas existen. Reúne tus borradores, notas, fuentes e historial de archivos. Explica tu razonamiento en voz alta. Si usaste IA de cualquier manera, di exactamente cómo.

No pases tu texto por un detector tras otro reescribiéndolo hasta que baje la puntuación. Eso altera las pruebas y no enseña nada sobre la autoría. Para trabajos futuros, aprende las normas de tu curso y guarda un registro, como se explica en [cómo usar la IA en ensayos sin saltarte las normas](@guide:ai-essay-rules).

## Para ir más a fondo

**La precisión no es un solo número.** Una herramienta se puede ajustar para marcar menos. Entonces acusa a menos autores reales y deja pasar más texto de IA. Un proveedor que cita solo una cara te cuenta media historia.

**Autoría mixta.** Muchos textos son en parte humanos y en parte de una herramienta: una sugerencia gramatical aquí, una frase traducida allá. La pregunta «¿esto lo escribió una IA?» puede no tener respuesta de sí o no. Una política clara sobre la ayuda permitida funciona mejor que un veredicto sobre el estilo.

**Diseño de la evaluación.** Los borradores por etapas, las breves preguntas orales de seguimiento y las consignas ligadas al trabajo de clase dan pruebas directas de aprendizaje. Se puede avisar de ellas al alumnado de antemano.

**Chatbots como jueces.** Preguntarle a ChatGPT si escribió un pasaje no es una prueba. OpenAI dice que esas respuestas no tienen base fiable y pueden ser inventadas.

**Las imágenes son otro problema.** Los detectores de texto no dicen nada sobre fotos. Mira [cómo saber si una imagen está generada por IA](@guide:spot-ai-images). Para los hábitos cotidianos, lee [usar la IA con seguridad](@guide:safety), y para estudiar, [IA para estudiantes](@guide:ai-tools-for-students).

## Preguntas frecuentes

### ¿Puede un detector de IA demostrar que alguien usó IA?

No. Estima solo a partir del texto. Una prueba o una conclusión justa necesita otras evidencias, como el relato de la propia persona, borradores o errores comprobables, dentro de un procedimiento publicado.

### ¿Por qué marcaron mi propio texto?

Normalmente no puedes saberlo, porque muchas herramientas no explican su resultado. La investigación publicada halló que los textos en inglés de no nativos se clasificaban mal con más frecuencia. OpenAI menciona además como posible factor una escritura formulaica o muy concisa.

### ¿Son más precisos los detectores de pago que los gratuitos?

El precio por sí solo no lo indica. El estudio de 2023 con varias herramientas incluyó dos sistemas comerciales y aun así llegó a una conclusión global crítica. Pide pruebas independientes con textos como los tuyos.

### ¿Funciona un detector en vietnamita u otros idiomas?

No lo des por hecho. OpenAI informó de un rendimiento más débil fuera del inglés en su propio clasificador. Con cualquier otra herramienta, busca pruebas en tu idioma antes de confiar en ella.
