---
id: ai-flashcards
title: Cómo crear flashcards y un plan de estudio con IA
seo_title: Crear flashcards y plan de estudio con IA
description: Convierte tus apuntes en flashcards con IA verificadas, expórtalas para Anki y arma un plan de repaso espaciado con un script de Python.
order: 225
category: workflows
tags: tarjetas de estudio|estudio|estudiantes
tagkeys: flashcards|study|students
flow: Elige tus apuntes>Pide tarjetas con citas>Revisa cada tarjeta>Importa>Programa repasos
glance: Cada tarjeta necesita=una cita de tus apuntes|Formato=texto separado por tabuladores|Plan=repasos espaciados y recuerdo
anchors: crear flashcards con IA|generador de flashcards con IA|plan de estudio con IA|de apuntes a tarjetas Anki
sources: Manual de Anki: importar archivos de texto|https://docs.ankiweb.net/importing/text-files.html;;Manual de Anki: fundamentos|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Ayuda de Gemini Notebook: tarjetas y cuestionarios|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Principiante
value: Un script ejecutable que rechaza las tarjetas de IA sin apoyo en tus apuntes, exporta un archivo de texto para Anki y encaja rondas de repaso antes de la fecha del examen.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Puede la IA convertir un montón de apuntes en flashcards en las que confiar? Sí, si tratas su resultado como un borrador. La forma corta de **crear flashcards con IA** es: dale solo tus apuntes, pide un dato por tarjeta más la frase exacta que lo respalda, rechaza toda tarjeta cuya frase no esté en tus apuntes, lee tú el resto y reparte los repasos entre los días que faltan para el examen. La IA ahorra tecleo. Recordar sigue siendo cosa tuya.

Esta guía trata solo de las tarjetas y del calendario de repaso. Para saber qué se permite en clase y dónde la IA no debe pensar por ti, lee primero [herramientas de IA para estudiantes](@guide:ai-tools-for-students).

## Qué dice la investigación sobre estudiar con tarjetas

Las flashcards son útiles porque te obligan a recuperar una respuesta en lugar de releerla. En un [artículo de American Educator que resume una revisión de la investigación](https://www.aft.org/ae/fall2013/dunlosky), John Dunlosky sitúa las pruebas de práctica y la práctica distribuida (repartir el estudio en el tiempo) entre las estrategias más eficaces, y señala que releer tiene efectos inconsistentes. El [manual de Anki](https://docs.ankiweb.net/background.html) se apoya en las mismas dos ideas, que llama recuerdo activo y repetición espaciada.

Esa investigación trata de cómo estudian las personas. No trata de tarjetas escritas por IA ni promete una nota.

## Paso 1: elige una fuente pequeña

Toma una clase o una sección de un capítulo. Una fuente corta es fácil de revisar, y revisar es la parte lenta. Usa tus propios apuntes o material que tengas permiso para subir. Quita nombres, números de estudiante y datos de otras personas; la [lista de uso seguro de la IA](@res:safety) lo explica. El tratamiento de datos personales que hace un sitio se describe en su política, como la nuestra en la [página de privacidad](@page:privacy).

Si tu fuente es un PDF largo, [resumirlo con IA](@guide:ai-summarize-documents) puede ayudarte a decidir qué parte importa. Crea las tarjetas a partir del texto original, no del resumen, para que los errores no se acumulen.

## Paso 2: pide tarjetas que puedas comprobar

```text
Crea flashcards a partir de los apuntes entre los marcadores. No uses nada más.
Reglas:
- Un dato por tarjeta. Respuesta de 15 palabras o menos.
- Añade un tercer campo: una cita exacta de los apuntes que respalde la respuesta.
- Omite todo lo que los apuntes no digan. No rellenes huecos.
- Escribe cada línea así: pregunta | respuesta | cita
INICIO DE APUNTES
(pega tus apuntes)
FIN DE APUNTES
```

La cita es la parte importante. Convierte «¿es esto cierto?» en «¿está esta frase en mis apuntes y dice eso?». La primera mitad la puede comprobar un script. La segunda te necesita a ti.

Otra vía es una herramienta anclada en tus fuentes. Según la [página de ayuda de Google](https://support.google.com/gemininotebook/answer/16958963?hl=en), Gemini Notebook (antes NotebookLM) puede generar flashcards a partir de las fuentes que subes, permite ajustar la dificultad y borrar tarjetas, y ofrece descarga en CSV. La descarga puede estar bloqueada en algunas fuentes restringidas. Consulta el [tutorial de NotebookLM](@guide:notebooklm-guide). Anclar en fuentes reduce el riesgo de [contenido inventado](@guide:hallucination); no elimina tu revisión.

## Paso 3: revisa las tarjetas, expórtalas y planifica los repasos

Guarda esto como `cards.py` y ejecuta `python3 cards.py`. Solo usa la biblioteca estándar. Los apuntes y las seis tarjetas en borrador son **datos de ejemplo que escribimos a mano**; ningún modelo los produjo. Copia tu respuesta en `DRAFT` como tuplas de pregunta, respuesta y cita.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Imprime lo siguiente (los tabuladores entre pregunta y respuesta se muestran como espacios):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Sobreviven tres tarjetas. La tarjeta 4 cita una frase que no existe en los apuntes. La tarjeta 5 repite una pregunta. La tarjeta 6 mete demasiado en una sola respuesta.

## Lo que el script no puede detectar

Una tarjeta puede citar tus apuntes a la perfección y aun así estar mal. La cita puede no respaldar la respuesta, la pregunta puede ser ambigua o tus propios apuntes pueden contener un error. Lee cada tarjeta conservada y repasa esta lista:

- ¿La cita responde de verdad a esta pregunta?
- ¿Hay una sola respuesta razonable?
- ¿Entenderás la pregunta dentro de un mes, sin la clase delante?
- ¿Es un solo dato y no una lista de cinco?
- ¿Coinciden la fórmula, la fecha o el nombre con tu libro de texto?

| Tarjeta floja | Problema | Mejor tarjeta |
| --- | --- | --- |
| «Háblame de los tokens» | No hay respuesta clara | «¿Qué es un token?» |
| «¿Es un embedding una lista de números?» | Sí o no que se responde adivinando | «¿De qué está hecho un embedding?» |
| «Enumera todas las propiedades de la ventana de contexto» | Demasiados datos | Una tarjeta por propiedad |

## Paso 4: importa en una app de flashcards

La salida del script es un archivo de texto separado por tabuladores con dos líneas de cabecera. Para escribirlo en disco, guarda el resultado de `to_anki(good)` con codificación UTF-8, por ejemplo `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

El [manual de Anki sobre importación de texto](https://docs.ankiweb.net/importing/text-files.html) indica usar un archivo de texto plano en UTF-8 y documenta líneas de cabecera como `#separator` y `#html` para Anki 2.1.54 y posteriores. También dice que Anki usa el primer campo para detectar duplicados y que, por defecto, actualiza una nota coincidente del mismo tipo. Revisa las opciones de importación antes de confirmar, sobre todo si ya tienes un mazo.

El papel también sirve. Escribe la pregunta en una cara y la respuesta en la otra.

## Paso 5: arma el plan de estudio

La función `plan` da a cada tema cuatro rondas. Cada ronda posterior llega al menos 1, luego 3 y luego 7 días después de la anterior, con un máximo de tres elementos por día. **Esos intervalos son un ejemplo que elegimos, no un resultado de investigación.** Cámbialos según tu calendario. Lo que sí respaldan las fuentes de arriba es que los repasos se reparten en el tiempo e implican recordar.

Si el examen está demasiado cerca, la función enumera lo que no cabe en lugar de ocultarlo. Entonces decide: menos temas, menos rondas o más elementos al día. Llena los días siguiendo el orden de tu lista de temas, así que pon primero los más difíciles o los que más puntúan.

Si usas una app con su propio planificador de repetición espaciada, deja que la app controle el momento de cada tarjeta. Usa el calendario solo para material nuevo y exámenes anteriores.

También puedes pedir a un asistente que redacte el plan, pero dale los datos y luego revisa las cuentas:

```text
Fecha del examen: <fecha>. Días de estudio y minutos: <lista>.
Temas con mi autoevaluación del 1 al 5: <lista>.
Redacta un plan que repase cada tema en días distintos y empiece recordando.
Enumera todo lo que no quepa. No supongas tiempo extra.
```

## Una sesión que aprovecha bien las tarjetas

1. Lee la pregunta y di o escribe tu respuesta antes de darle la vuelta.
2. Márcala con honestidad. «Lo habría sabido» cuenta como fallo.
3. Si fallas, abre los apuntes originales en la frase citada.
4. Reescribe la tarjeta que te confundió en vez de memorizar su redacción.
5. Termina resolviendo un problema o explicando una idea sin ninguna tarjeta.

El último paso importa porque las tarjetas cubren datos pequeños. Los ensayos, las demostraciones y la resolución de problemas necesitan práctica en su propia forma.

## Para ir más a fondo

**Unicode y espacios.** El script normaliza el texto e ignora las mayúsculas y los espacios repetidos antes de comparar citas. Aun así rechazará una cita con puntuación cambiada. Es a propósito: míralo en lugar de relajar la comprobación.

**`#` al principio.** El manual de Anki dice que las líneas que empiezan por `#` se tratan como comentarios. Si una pregunta empieza con ese carácter, reformúlala antes de exportar.

**Citas cortas.** Una cita de una sola palabra pasa la prueba y demuestra poco. Si lo ves a menudo, exige una longitud mínima.

**Ambas direcciones.** Para vocabulario quizá quieras término a definición y definición a término. Añade los pares invertidos después de revisar y asegúrate de que cada pregunta invertida siga teniendo una sola respuesta.

**Guarda una etiqueta de fuente.** Añade el capítulo o la página a cada tarjeta para encontrar luego el pasaje.

**Normas del curso.** Algunos cursos restringen subir material de clase a servicios en línea. Pregunta antes de subirlo y consulta la [divulgación de contenido de IA](@page:ai) de este sitio para ver cómo etiquetamos nuestro propio uso.

## Ideas clave

- Da a la IA solo tus apuntes y pide una cita de respaldo en cada tarjeta.
- Rechaza con el script las tarjetas sin apoyo y lee tú el resto.
- Un dato por tarjeta, con una respuesta clara.
- Reparte los repasos en varios días y responde antes de mirar.
- Trata los intervalos de repaso como ajustables, no como una regla.

## Preguntas frecuentes

### ¿Son exactas las flashcards creadas con IA?

No automáticamente. Pueden tergiversar una fuente o añadir cosas que nunca dijo. La comprobación de citas detecta las fuentes que faltan y tu lectura detecta las equivocadas.

### ¿Cuántas tarjetas debo crear?

No hay un número universal. Crea tantas como puedas revisar y repasar de verdad. Borra las que preguntan trivialidades que tu curso no necesita.

### ¿Necesito Anki?

No. Sirve cualquier app de flashcards, una hoja de cálculo o el papel. El archivo de texto de aquí sigue el formato de importación documentado por Anki.

### ¿Puede la IA planificar todo mi repaso?

Puede hacer un borrador. Tú conoces tus horas reales y tus temas débiles, así que edítalo y rehazlo tras cada examen de práctica.

Siguiente paso: toma diez frases de tus apuntes más recientes y crea cinco tarjetas. Si además quieres una hoja imprimible, el [creador de planes de clase y fichas](/es/apps/worksheet-maker/) te permite escribir en un documento las preguntas que ya revisaste.
