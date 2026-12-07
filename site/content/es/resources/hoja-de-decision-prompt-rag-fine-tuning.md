---
id: choose-approach
title: Prompting, RAG o fine-tuning: cómo elegir
description: Prompting, RAG y fine-tuning comparados cara a cara: una tabla de decisión con puntuación, una guía por síntomas y una prueba de 30 casos que puedes ejecutar antes de gastar dinero.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompting | rag | fine-tuning | evaluación | guía de decisión
value: Una tabla de puntuación ponderada y un método con un pequeño conjunto de pruebas que te permiten elegir entre prompting, RAG y fine-tuning con evidencia en lugar de por costumbre.
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: Gráfico de barras con la puntuación ponderada de prompting, RAG y fine-tuning en un proyecto de ejemplo de bot de soporte
---

Un equipo crea un bot de soporte. Las respuestas son educadas, pero erróneas sobre la política de reembolsos. Alguien dice «necesitamos fine-tuning». Otra persona dice «necesitamos una base de datos vectorial». Las dos adivinan. Las respuestas erróneas vienen de datos que faltan, y una de las tres opciones lo resuelve mucho mejor que las otras. Esta página pone las tres opciones lado a lado y después te enseña a puntuarlas con tus propios números.

![Puntuaciones ponderadas de ejemplo: prompting 33, RAG 45, fine-tuning 20 (proyecto hipotético)|Puntuación ponderada de un proyecto de ejemplo. Tus pesos serán distintos.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## Las tres opciones en una frase

- **Prompting** cambia lo que preguntas. Escribes instrucciones más claras, añades ejemplos, fijas un formato.
- **RAG** (generación aumentada por recuperación) cambia lo que ve el modelo. Tu software busca el texto adecuado y lo coloca en el prompt. Consulta [RAG para principiantes](@guide:rag).
- **Fine-tuning** cambia cómo se comporta el modelo. Lo entrenas un poco más con ejemplos de la salida que quieres.

Una regla útil de la guía de precisión de OpenAI: separa los problemas en **problemas de contexto** (al modelo le falta conocimiento) y **problemas de comportamiento** (el formato, el tono o el razonamiento son inconsistentes). Los problemas de contexto apuntan al RAG. Los de comportamiento apuntan al fine-tuning. Ambos empiezan con prompting, porque escribir un buen prompt te obliga a definir qué significa «bueno».

## Cara a cara

| Criterio | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Qué cambia | La pregunta | Las pruebas que hay en el prompt | Los hábitos del modelo |
| Resuelve los datos que faltan | Solo si los pegas | Sí, es su trabajo | Mal; los datos quedan obsoletos |
| Datos que cambian cada semana | Pegar de nuevo | Reindexar el documento | Volver a entrenar |
| Puede mostrar fuentes | Solo si las pegas | Sí, sabes qué fragmento se usó | No |
| Corrige tono, formato y estilo estricto | A menudo, con ejemplos | No es su trabajo | Sí, a gran escala |
| Tiempo para probarlo | Minutos | De horas a días | Días o más |
| Quién lo mantiene | Quien es dueño del prompt | Quien es dueño de los documentos | Quien es dueño de los datos de entrenamiento |
| Fallo típico | El prompt crece sin control y se vuelve frágil | El recuperador devuelve el fragmento equivocado | Datos de entrenamiento escasos o distintos de la entrada real |

Toma esta tabla como punto de partida. Las funciones y los límites de los proveedores cambian, así que consulta la documentación actual antes de comprometerte (consulta Fuentes).

## Puntúalo para tu propio proyecto

Elige de 4 a 6 criterios que te importen. Dale a cada uno un peso de 1 a 3. Puntúa cada opción de 1 (mala) a 5 (buena). Multiplica y suma.

Este es un bot de soporte hipotético. Los pesos y las puntuaciones son supuestos a modo de ilustración, no mediciones.

| Criterio | Peso | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| Las respuestas se mantienen al día | 3 | 2 | 5 | 1 |
| Debe citar una fuente | 3 | 2 | 5 | 1 |
| Estilo propio consistente | 2 | 3 | 3 | 5 |
| Poco esfuerzo de puesta en marcha | 2 | 5 | 3 | 1 |
| Poco mantenimiento | 1 | 5 | 3 | 2 |

Totales ponderados: prompting = 3 x 2 + 3 x 2 + 2 x 3 + 2 x 5 + 1 x 5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

Aquí gana el RAG porque la actualidad y las citas son lo que más pesa. Cambia los pesos y cambia la respuesta. Si este bot necesitara una sola voz rígida para millones de respuestas y sus datos fueran estáticos, el fine-tuning subiría puestos. Lo importante no es quién gana. Lo importante es que ahora la elección está por escrito y se puede discutir.

## ¿Qué síntoma ves?

| Qué ves | Causa probable | Primer paso |
| --- | --- | --- |
| Respuestas vagas o con el formato equivocado | Petición poco clara | Un prompt mejor, 2 o 3 ejemplos |
| No conoce tus documentos | Falta de contexto | RAG, o pégalos si caben |
| Los datos cambian a menudo | Conocimiento obsoleto | RAG |
| Necesita mostrar de dónde sale una respuesta | Sin trazabilidad | RAG con nombres de fuente |
| La misma voz estricta con mucho volumen y el prompt no deja de crecer | Comportamiento | Fine-tuning, o simplifica antes el prompt |

## Una prueba de 30 casos que puedes ejecutar esta semana

Antes de cualquier paso costoso, mide. La guía de OpenAI sugiere un conjunto de evaluación de 20 preguntas o más con respuestas buenas conocidas. La documentación de Anthropic añade que las evaluaciones deben reflejar la tarea real e incluir casos límite.

1. Escribe **30 preguntas realistas** a partir de tickets o correos reales. Incluye 5 difíciles y 3 en las que la respuesta correcta sea «no lo sé».
2. Para cada una, escribe la respuesta esperada en una línea.
3. Define tres comprobaciones, de 1 punto cada una: **correcta**, **formato adecuado**, **tono adecuado**. Puntuación máxima = 90.
4. Aparta 10 casos. No ajustes nada contra ellos. Son tu comprobación final.
5. Ejecuta el prompt actual. Anota la puntuación y, por cada fallo, la causa: dato que falta, formato equivocado, tono equivocado, detalle inventado.
6. Cambia **una** cosa. Ejecuta de nuevo los mismos 30.

Un recorrido práctico con números inventados: el prompt de partida puntúa correcta 18/30, formato 21/30, tono 27/30 = 66/90 (73 %). De las 12 respuestas incorrectas, 10 se deben a datos que faltan. Es un problema de contexto, así que añades recuperación sobre los documentos de política. La nueva ejecución da correcta 27/30, formato 21/30, tono 27/30 = 75/90 (83 %). El formato no se movió, lo que indica que la recuperación no era la solución para esos 9 fallos. Un prompt más ajustado con dos ejemplos es el siguiente paso barato, no el fine-tuning.

## Errores frecuentes

- **Hacer fine-tuning para añadir datos.** Enseña bien los hábitos y retiene mal los datos que cambian. Usa recuperación para los datos.
- **Montar un RAG para tres páginas.** Si el texto cabe en el prompt, pégalo.
- **Sin punto de partida.** Sin una primera puntuación no puedes saber si un cambio ayudó.
- **Probar con los casos con los que ajustaste.** Guarda un conjunto aparte.
- **Cambiar tres cosas a la vez.** No sabrás qué funcionó.

## Para ir más a fondo

**La recuperación necesita su propia puntuación.** Si el fragmento correcto nunca llega al modelo, ningún prompt puede salvarte. Registra, para cada pregunta de prueba, si el pasaje correcto estaba entre los primeros resultados. Arregla la fragmentación y la búsqueda antes de tocar el generador.

**Combinar es lo normal.** Una configuración madura habitual es un buen prompt, recuperación para el conocimiento y, a veces, un pequeño fine-tuning para el formato o el estilo. La guía de OpenAI dice que solo se combine el fine-tuning con RAG cuando tanto el contexto como el comportamiento necesitan trabajo.

**La calidad de los datos de fine-tuning pesa más que el volumen.** Los ejemplos de entrenamiento deben parecerse a la entrada de producción, y necesitas un conjunto de validación aparte. Planifica quién actualizará los datos cuando cambie tu producto.

**El coste es un supuesto, no una constante.** Compara el coste por petición (prompts más largos por la recuperación) con el coste único del entrenamiento y las reglas de alojamiento de tu proveedor. Usa la página de precios actual de tu proveedor, no una cifra de esta guía.

**Cuándo esto no se aplica:** los ámbitos críticos para la seguridad necesitan una revisión experta más allá de estas pruebas. Las tareas muy pequeñas no necesitan nada de esto: escribe el prompt y publícalo.

## Preguntas frecuentes

### ¿Debo empezar siempre con prompting?
Sí, en casi todos los casos. Es barato, rápido y te obliga a definir el éxito. Pasa a otra opción solo cuando tu prueba muestre una brecha que el prompting no puede cerrar.

### ¿Es mejor el RAG que el fine-tuning?
Resuelven problemas distintos. El RAG aporta conocimiento en el momento de la pregunta. El fine-tuning moldea el comportamiento. Elige por síntoma, no por moda.

### ¿Cuántos casos de prueba bastan?
De veinte a cincuenta casos realistas es un buen comienzo, como en la guía de OpenAI. Cuantos más, mejor, si los tienes. Cubre también los casos difíciles y los de «no lo sé».

### ¿Puedo hacer fine-tuning de un modelo para que conozca mis documentos?
Puede asimilar parte del contenido, pero las actualizaciones son lentas y no puedes señalar una fuente. Para documentos que cambian, la recuperación es la opción más segura.

### ¿Y si la prueba muestra que el prompting ya basta?
Entonces para. La opción más barata que supera tu prueba es la correcta.

## Fuentes

Última verificación: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Relacionados

- [RAG para principiantes](@guide:rag)
- [Tutorial práctico de RAG](@guide:rag-hands-on-tutorial)
- Guía de ingeniería de prompts
- [Por qué la IA se inventa cosas](@guide:hallucination)
- [La ventana de contexto explicada](@guide:context)

## Lista para imprimir {#print}

### El orden a seguir

- [ ] Define cómo es una buena respuesta.
- [ ] Prueba primero el prompting.
- [ ] Añade RAG si al modelo le falta conocimiento.
- [ ] Plantea el fine-tuning para el comportamiento, el estilo o el formato a gran escala.

### Evaluación

- [ ] Escribí de 20 a 50 casos de prueba realistas.
- [ ] Incluí casos difíciles y casos de «no lo sé».
- [ ] Definí la puntuación: correcta, formato adecuado, tono adecuado.
- [ ] Aparté algunos casos como comprobación final.
- [ ] Medí antes de hacer cualquier cambio.
- [ ] Cambié una sola cosa cada vez y volví a ejecutar los mismos casos.

### Antes de elegir una opción costosa

- [ ] Demostré que el prompting no basta.
- [ ] Sé quién mantendrá los documentos o los datos de entrenamiento.
- [ ] Revisé la documentación actual del proveedor para ver el soporte y los límites.

Primero el prompt, recuperación para el conocimiento, fine-tuning para el comportamiento, y que decida la evidencia.
