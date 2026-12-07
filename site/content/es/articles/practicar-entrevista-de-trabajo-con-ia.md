---
id: ai-interview-practice
title: Practica una entrevista de trabajo con IA
seo_title: Practica una entrevista de trabajo con IA
description: Ensaya una entrevista con una IA: crea un banco de historias, haz un simulacro pregunta a pregunta y revisa tus respuestas con un script en Python.
order: 233
category: workflows
tags: simulacro de entrevista|práctica de entrevistas con IA|búsqueda de empleo
tagkeys: interview-practice|mock-interview|job-search
flow: Lee la oferta>Escribe historias reales>Haz un simulacro>Revisa respuestas>Repite en voz alta
glance: Tiempo=una tarde, más o menos|Necesitas=una oferta y 4 historias reales|Riesgo=respuestas memorizadas o inventadas
anchors: practicar una entrevista de trabajo con IA|simulacro de entrevista con IA|prompt para practicar entrevistas|práctica del método STAR
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Principiante
value: Un prompt de entrevistador simulado que puedes copiar y un comprobador ejecutable sin conexión que marca partes STAR ausentes, respuestas solo en «nosotros» y cifras que no puedes respaldar.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tienes una entrevista dentro de unos días, nadie libre para ensayar y la sensación de que tus respuestas saldrán en el orden equivocado. Puedes **practicar una entrevista de trabajo con IA** así: dale la oferta, pídele que haga de entrevistador y plantee una pregunta cada vez, responde en voz alta y solo después pide comentarios. Usa únicamente historias reales. La IA es un compañero de entrenamiento, no un juez que decida si te contratarán.

Este miniproyecto lleva una tarde, más o menos. Al final tienes un pequeño banco de historias, la transcripción de una entrevista simulada y un script que revisa tus respuestas escritas.

## Qué vas a construir

| Pieza | Qué es | Está lista cuando |
| --- | --- | --- |
| Lista de preguntas | Preguntas sacadas de la oferta | Cada una enlaza con un requisito |
| Banco de historias | Cuatro ejemplos reales de tu vida | Cada uno tiene cuatro partes breves |
| Sesión simulada | Un chat que hace una pregunta cada vez | Respondiste cinco en voz alta |
| Comprobador | Un script de Python sin conexión | Cada aviso está resuelto o explicado |

Tu currículum es otro trabajo. Si aún necesita mejoras, hazlas primero con la guía sobre la [edición honesta del currículum con IA](@guide:ai-resume-builder). Aquí solo practicamos hablar de lo que ya es cierto.

## Paso 1: convierte la oferta en preguntas

Copia la oferta en un chat nuevo con esta petición:

```text
Aquí tienes una oferta de empleo. Enumera las cinco habilidades que pide con más claridad.
Para cada una, cita las palabras de la oferta y luego plantea una pregunta
de entrevista que la ponga a prueba. No inventes requisitos.
```

Comprueba tú las citas contra la oferta. Un modelo puede añadir un requisito que suena habitual pero no está, que es una forma de [alucinación de IA](@guide:hallucination). Añade también las preguntas básicas: por qué este puesto, por qué te vas o por qué tienes tiempo libre y qué te gustaría preguntarles.

## Paso 2: escribe un banco de historias antes de chatear

Muchas preguntas de entrevista piden un ejemplo. Una estructura habitual es STAR. El [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) la describe así:

- **Situación:** el contexto al que te enfrentaste.
- **Tarea:** de qué eras responsable.
- **Acción:** los pasos concretos que diste.
- **Resultado:** qué pasó y qué aprendiste.

La misma página sugiere ajustar los ejemplos a la descripción del puesto y recurrir al trabajo, al hogar o al voluntariado. La [oficina de orientación profesional del MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) sugiere preparar de tres a cinco historias adaptables. También sugiere dedicar la mayor parte de la respuesta a tus acciones, con un 60 % aproximadamente como guía, y decir «yo» para tu parte.

Escribe cada historia como cuatro notas breves, no como un guion. Si no tienes experiencia remunerada, usa un proyecto de un curso, un club o una responsabilidad familiar. Si un resultado no tiene cifra, di con palabras qué cambió. Nunca te inventes una.

## Paso 3: haz la entrevista simulada

Pega esto en un chat nuevo y luego añade la oferta y tus notas:

```text
Actúa como entrevistador para la oferta de abajo.
Reglas:
1. Haz UNA pregunta, para y espera mi respuesta.
2. Tras mi respuesta, haz una repregunta que sondee un punto débil.
3. No elogies, reescribas ni puntúes hasta que yo escriba FEEDBACK.
4. Nunca añadas hechos a mi experiencia.
5. Tras cinco preguntas, da tus comentarios: cita mis palabras,
   nombra lo que no quedó claro y pregunta qué falta.
Oferta de empleo: [pegar]
Mis notas de historias: [pegar, sin nombres]
```

Asignar un papel y dar instrucciones claras y concretas sigue el [consejo de Anthropic sobre prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), y la idea vale para otros asistentes. Cualquier asistente de chat puede intentarlo. Si aun así hace tres preguntas a la vez, repite la regla 1. Para entender por qué la redacción cambia el comportamiento, mira [cómo escribir mejores prompts](@guide:prompts).

Responde en voz alta con un temporizador y luego teclea o dicta aproximadamente lo que dijiste. Leer en pantalla una respuesta pulida entrena la habilidad equivocada. Un modo de voz ayuda si tu herramienta lo tiene, pero revisa aparte sus ajustes de privacidad.

## Paso 4: revisa tus respuestas sin conexión

Un script no puede saber si una historia convence. Sí puede detectar huecos mecánicos sin enviar nada a ningún sitio. Guarda esto como `interview_check.py` y ejecuta `python3 interview_check.py`. La historia de ejemplo está **inventada para demostrar el código**. Sustitúyela por la tuya. Ojo: el patrón `[a-z0-9']+` y el recuento de «i» y «we» solo sirven para texto en inglés; en español parte las palabras con tildes o eñe, distorsiona los recuentos y no compara «yo» con «nosotros».

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

Imprime:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

La velocidad al hablar de 130 palabras por minuto y el límite de dos minutos son supuestos de este ejercicio, no normas. Cronométrate una vez y cámbialos. El umbral del 40 % es deliberadamente más laxo que la guía del MIT, así que solo marca las partes de acción claramente escasas.

## Paso 5: pide comentarios que puedas aprovechar

Escribe FEEDBACK y luego exige concreción:

```text
Para cada una de mis respuestas: cita una frase que no quedara clara,
di qué parte de la pregunta no respondí y hazme
una pregunta cuya respuesta la haría más sólida.
No escribas una respuesta modelo.
```

Pedir preguntas en vez de una respuesta modelo mantiene las palabras como tuyas. Si el asistente reescribe de todos modos, compara línea por línea y borra toda afirmación que no le hayas dado.

Toma con precaución los comentarios sobre el tono o la seguridad. Un chat de texto no ha oído tu voz. Grábate con el teléfono y escúchate una vez para fijarte en la velocidad, las muletillas y los finales que se apagan.

## Paso 6: repite en una versión más difícil

Haz una segunda ronda con cambios:

1. Quita tus notas de la vista.
2. Pide a la IA que mezcle el orden de las preguntas.
3. Pide una pregunta sobre un error que hayas cometido.
4. Pide una pregunta que no sepas responder y practica decirlo con honestidad.
5. Termina haciendo tus dos preguntas sobre el puesto.

Para el «no lo sé», funciona un patrón sencillo: di lo que no sabes, lo que sí sabes que se le acerca y cómo lo averiguarías.

## Protege tu privacidad

Quita tu dirección, número de teléfono, números de identificación y nombres de otras personas antes de pegar. Deja fuera todo lo que tu empleador actual o anterior consideraría confidencial. En ChatGPT, la [página de controles de datos de OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) describe un ajuste para que los chats nuevos no se usen en el entrenamiento y una opción de chat temporal. Otras herramientas son distintas, así que revisa cada una. La [lista de verificación de ajustes de privacidad](@guide:ai-privacy-checklist) y la [lista de uso seguro de la IA](@res:safety) cubren el resto.

## Para ir más a fondo

**Pide un entrevistador escéptico.** Un modelo amable puede aceptar respuestas vagas. Dile que pregunte «¿qué hiciste exactamente?» siempre que una acción no esté clara.

**Compara dos sesiones.** Usa las mismas cinco preguntas con un día de diferencia. Anota qué repreguntas todavía te pillan.

**Practica el idioma de la entrevista.** Si será en una segunda lengua, responde en ese idioma y pide correcciones al terminar la ronda, no durante.

**Conoce los límites.** La IA no sabe cómo puntúa este empleador, y la información pública que afirme sobre una empresa puede estar desfasada o ser errónea. Verifícala en las páginas de la propia empresa. Un amigo, un mentor o un orientador profesional pueden notar cosas que un chat no puede.

## Ideas clave

- Escribe primero historias reales y deja que la IA las cuestione.
- Una pregunta cada vez, respondida en voz alta, y comentarios después.
- Quita las cifras que no puedas respaldar.
- Para antes de que tus respuestas suenen memorizadas.

Si el simulacro destapó una carencia, planifícala con la [hoja de ruta de aprendizaje de 30 días](@guide:ai-learning-roadmap). Para más plantillas de prompts reutilizables, mira la [hoja de referencia de plantillas de prompts](@res:prompts).

## Preguntas frecuentes

### ¿Puede la IA decirme si superaré la entrevista?

No. No conoce a los demás candidatos ni cómo decide el empleador. Úsala para encontrar respuestas poco claras.

### ¿Es hacer trampa practicar con IA?

Ensayar de antemano es prepararse. Usar ayuda oculta durante una entrevista en directo es otra cosa, así que sigue las normas del empleador.

### ¿Debo memorizar la mejor respuesta?

No. El National Careers Service aconseja hablar con naturalidad, y el MIT desaconseja los guiones memorizados. Recuerda los puntos, no las frases.

### ¿Y si tengo poca experiencia laboral?

Usa ejemplos reales de los estudios, el voluntariado o el hogar, y di claramente de dónde vienen.
