---
id: hallucination
title: Alucinaciones de IA: por qué los modelos inventan datos
description: Qué son las alucinaciones de la IA, por qué ocurren, dónde es mayor el riesgo y los hábitos que te ayudan a detectar y reducir las respuestas inventadas.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
---

Le pides una fuente a un asistente de IA y te da una cita impecable, con autores, una revista y un año. La buscas y el artículo no existe. Eso es una **alucinación**: un resultado que suena fluido y seguro, pero es falso, carece de respaldo o está inventado. Es uno de los límites más importantes que debes entender si usas la IA para algo que importa.

La buena noticia es que las **alucinaciones de la IA** no son magia aleatoria. Siguen patrones y unos cuantos hábitos permiten detectar la mayoría. Esta guía explica con palabras sencillas lo que está pasando y te da una rutina práctica para detectarlas y reducirlas.

## ¿Qué es una alucinación de la IA?

Una alucinación es una respuesta que no se apoya en la realidad ni en el material que proporcionaste, pero que se presenta como si fuera verdadera. Estas son algunas formas habituales:

- un dato, una fecha o un nombre inventados
- una cita, un enlace o una frase textual falsos o erróneos
- una función, un ajuste o un comando inexistentes en un programa
- un resumen seguro de sí mismo de un documento que dice algo que el documento no dice
- una afirmación sobre un suceso que el modelo no podía conocer

Ten en cuenta que las alucinaciones no son mentiras en el sentido humano. El modelo no tiene intención de engañar. Simplemente produjo un texto que parecía correcto.

## Por qué ocurren las alucinaciones

En un plano conceptual, un modelo de lenguaje se entrena para predecir qué texto es probable que venga a continuación. A partir de cantidades enormes de texto aprende patrones del lenguaje y mucho conocimiento general. Pero su tarea esencial es producir texto **plausible**, no comprobar que sea **verdadero**.

De ahí se derivan varias consecuencias:

- **La fluidez no es una prueba.** Una frase pulida puede ser falsa. El modelo usa el mismo estilo seguro para los datos que domina y para los que recuerda a medias.
- **Los huecos se rellenan.** Cuando al modelo le falta información, aún puede producir algo que encaje con el patrón de una respuesta, como una cita que parece una cita.
- **El conocimiento está comprimido.** El entrenamiento no almacena una base de datos ordenada de hechos. Los detalles poco frecuentes pueden estar borrosos o faltar.
- **El conocimiento tiene una fecha de corte.** Puede que el modelo no conozca los sucesos recientes, salvo que pueda buscar o que tú le des la información.
- **Las preguntas pueden empujar hacia una respuesta.** Si preguntas "¿Qué decía el informe de 2019 de X sobre Y?", el modelo puede dar por hecho que el informe existe y rellenar los detalles.

Nada de esto significa que los modelos sean inútiles. Significa que debes tratar el resultado como un **borrador que hay que verificar**, sobre todo cuando hay mucho en juego.

## Dónde es mayor el riesgo

Las alucinaciones no son igual de probables en todas partes. Ten un cuidado extra con:

| Área de mayor riesgo | Por qué |
| --- | --- |
| Datos poco conocidos | Hay poco material de entrenamiento, así que el modelo adivina |
| Cifras, estadísticas y fechas | Es fácil producir valores plausibles pero erróneos |
| Citas, enlaces y frases textuales | El formato es fácil de imitar sin que sea real |
| Sucesos recientes | El conocimiento puede estar desactualizado |
| Detalles técnicos especializados | Los nombres, parámetros y versiones exactos se desdibujan con facilidad |
| Aspectos legales, médicos y financieros | Los errores pueden causar daños reales |
| Razonamientos largos de varios pasos | Los pequeños errores iniciales se arrastran |

Entre los casos de menor riesgo, aunque nunca nulo, están reescribir un texto que tú aportas, generar ideas, dar formato y explicar conceptos muy conocidos.

## Cómo detectar las alucinaciones

Incorpora estos hábitos a tu rutina:

1. **Busca lo específico.** Los nombres, las cifras, las fechas, las citas y los enlaces son las afirmaciones que debes comprobar primero.
2. **Verifica tú mismo las citas.** Busca el título y el autor en una biblioteca, una base de datos o la web de la editorial. Si no lo encuentras, da por hecho que no es real.
3. **Abre los enlaces.** Comprueba que la página existe y que de verdad dice lo que la respuesta afirma.
4. **Contrasta con una segunda fuente.** Usa una referencia fiable, documentación oficial o a un experto.
5. **Pídele al modelo que muestre su base.** "¿Qué parte del texto respalda esto?" puede revelar una afirmación sin sustento.
6. **Repite la pregunta de otra manera.** Si la respuesta cambia entre intentos, considérala incierta.
7. **Desconfía de las respuestas demasiado perfectas.** Una respuesta ordenada a una pregunta vaga o poco conocida merece sospecha.

Para tener una rutina imprimible, usa nuestra lista de verificación gratuita de comprobación de datos que encontrarás al final de esta guía.

## Cómo reducir las alucinaciones

No puedes eliminarlas, pero sí bajar las probabilidades.

### Dale al modelo el texto de origen

La técnica más eficaz es aportar el material y pedirle al modelo que responda **solo a partir de él**. Por ejemplo:

```
Responde usando solo el texto que está entre las etiquetas <documento>.
Si la respuesta no está en el texto, di "No se encuentra en el documento".
Cita la frase que usaste.

<documento>
...pega aquí el texto...
</documento>
```

Cuando la fuente es demasiado grande para pegarla, una técnica llamada **generación aumentada por recuperación** obtiene automáticamente los pasajes relevantes. Nuestra guía de [RAG para principiantes](@guide:rag) la explica.

### Pide que exprese incertidumbre y dale permiso para decir "no lo sé"

Los modelos suelen intentar ser útiles respondiendo siempre. Puedes cambiarlo:

- "Si no estás seguro, dilo y explica qué es incierto".
- "Separa lo que sabes con seguridad de lo que estás suponiendo".
- "No inventes fuentes. Si no puedes nombrar una real, dilo".

Esto no hace que el modelo quede perfectamente calibrado, pero reduce las conjeturas forzadas.

### Acota la tarea

Los prompts vagos invitan a rellenar con paja. Las peticiones claras y específicas ayudan, como vimos en nuestra guía para [escribir mejores prompts](@guide:prompts). Divide los trabajos largos en pasos y comprueba cada uno.

### Usa herramientas que consulten información

Algunos asistentes pueden buscar en la web o abrir archivos. Esas respuestas pueden estar mejor fundamentadas, pero aun así compruébalas: el modelo puede leer mal una página o resumirla en exceso. Prefiere las respuestas que muestran sus fuentes y abre esas fuentes.

### Verifica en proporción a lo que está en juego

Una lluvia de ideas informal necesita poca comprobación. Una afirmación médica, legal, financiera o destinada a publicarse necesita una verificación completa y, a menudo, una persona cualificada.

## Un flujo rápido de verificación

1. Resalta cada afirmación que se pueda comprobar: nombres, cifras, fechas, citas, enlaces.
2. Marca cada una como **comprobada**, **sin comprobar** o **eliminada**.
3. Verifica con una fuente primaria o autorizada.
4. Sustituye lo que no puedas verificar por una expresión matizada o bórralo.
5. Guarda una nota con las fuentes que usaste.

## Conclusiones clave

- Una alucinación es un resultado fluido y seguro que es falso o carece de respaldo.
- Los modelos predicen texto plausible, así que pueden rellenar los huecos con detalles inventados.
- El riesgo aumenta con los datos poco conocidos, las cifras, las citas y los sucesos recientes.
- Comprueba lo específico, abre las fuentes y contrasta las afirmaciones importantes.
- Reduce el riesgo aportando el texto de origen, permitiendo el "no lo sé", acotando las tareas y verificando en proporción a lo que está en juego.

¿Quieres una versión imprimible? Descarga la lista de verificación gratuita de comprobación de datos de IA que aparece más abajo.

## Preguntas frecuentes

### ¿Las alucinaciones significan que la IA miente?

No. Mentir requiere intención. El modelo produce texto que encaja con patrones y a veces ese texto es erróneo. Aun así, el efecto sobre ti es parecido, por lo que verificar sigue siendo importante.

### ¿Los modelos más nuevos dejarán de alucinar por completo?

Los proveedores trabajan para reducir las alucinaciones, pero no conviene suponer que han desaparecido. Considera que cualquier modelo puede cometer errores y consulta su documentación vigente para conocer las limitaciones conocidas.

### ¿Preguntar "¿Estás seguro?" corrige una respuesta equivocada?

No de forma fiable. El modelo puede cambiar una respuesta correcta o defender una equivocada. Es mejor pedirle que cite el pasaje de tu texto de origen o comprobar la afirmación con una fuente independiente.

### ¿Basta con la búsqueda web para evitar las alucinaciones?

Ayuda, pero no es una garantía. El asistente puede leer mal una página o citar una fuente que no respalda la afirmación. Abre las fuentes y lee la parte relevante.

### ¿Puedo fiarme de la IA para resumir mis propios documentos?

Los resúmenes de un texto que tú aportas suelen tener menos riesgo que las respuestas de memoria, pero los errores siguen ocurriendo, como perder matices o añadir detalles. Comprueba por muestreo los puntos clave con el original.
