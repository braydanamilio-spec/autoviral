---
id: hallucination
title: Alucinaciones de IA: 7 errores comunes y cómo evitarlos
description: Qué son las alucinaciones de la IA, por qué ocurren, dónde hay más riesgo y qué hábitos ayudan a detectar y reducir las respuestas inventadas.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: Una tabla de decisión según lo que está en juego, un fragmento de código para verificar citas y un conjunto de 10 preguntas de prueba que convierten los consejos sobre alucinaciones en una rutina que puedes aplicar hoy.
verified: 2026-12-02
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai y Vempala)|https://arxiv.org/abs/2311.14648;;Reducir las alucinaciones (documentación de Anthropic)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 para aplicaciones LLM|https://genai.owasp.org/llm-top-10/;;NIST: marco de gestión de riesgos de IA|https://www.nist.gov/itl/ai-risk-management-framework
format: mistakes
opening: generic-you-situation

---

Le pides una fuente a un asistente de IA y te da una cita impecable, con autores, una revista y un año. La buscas y el artículo no existe. Eso es una **alucinación**: un resultado que suena fluido y seguro, pero es falso, carece de respaldo o está inventado. Los investigadores lo estudian desde hace años, por ejemplo en este [estudio sobre alucinación en la generación de lenguaje natural](https://arxiv.org/abs/2202.03629). El modelo no tiene intención de engañar: produjo un texto que parecía correcto.

Las alucinaciones siguen patrones, y los errores que cometemos al tratar con ellas también. Estos son siete errores que la gente repite una y otra vez. De cada uno te contamos qué ocurre, por qué ocurre y cómo se corrige.

## Errores sobre lo que «parece correcto» (1-3)

### Error 1: Tomar lo fluido por verdadero

**Qué pasa:** un párrafo suave y seguro de sí mismo se copia a un informe sin comprobarlo.

**Por qué:** un modelo de lenguaje se entrena para predecir texto plausible. Su trabajo central es producir texto **plausible**, no comprobar texto **verdadero**, y usa el mismo tono seguro para datos que conoce bien y para datos que recuerda a medias. Además, el conocimiento se comprime en lugar de guardarse como una base de datos ordenada, así que los detalles raros pueden quedar borrosos o faltar, y existe una fecha de corte del conocimiento.

**Solución:** trata cada respuesta como un borrador que hay que verificar. Empieza por las afirmaciones más fáciles de falsificar: nombres, cifras, fechas, citas textuales y enlaces.

### Error 2: Fiarse de una cita porque parece una cita

**Qué pasa:** conservas una referencia porque tiene un autor, una revista y un formato tipo DOI verosímiles.

**Por qué:** el *formato* de una cita es fácil de imitar sin que exista ningún artículo detrás. Cuando al modelo le falta información, los huecos se rellenan con algo que encaja en el patrón de una respuesta.

**Solución:** busca el título y el autor en una biblioteca, una base de datos o la web de la editorial. Si no lo encuentras, da por hecho que no es real. Abre cada enlace y lee el pasaje que supuestamente respalda la afirmación.

### Error 3: Hacer preguntas que dirigen la respuesta

**Qué pasa:** preguntas «¿Qué decía el informe de 2019 de X sobre Y?» y recibes un resumen detallado de un informe que nunca existió.

**Por qué:** la pregunta da por supuesto el informe, así que el modelo construye sobre esa premisa en vez de cuestionarla.

**Solución:** pregunta en neutro («¿Existe un informe de 2019 de X sobre Y?») y permite que se niegue: «Si no estás seguro, dilo. No inventes fuentes.»

## Errores sobre las repreguntas y las fuentes (4-5)

### Error 4: Confiar en el «¿Estás seguro?»

**Qué pasa:** insistes, el modelo se disculpa y cambia una respuesta correcta, o defiende una equivocada.

**Por qué:** una segunda respuesta es otra generación de texto plausible, no una auditoría de la primera.

**Solución:** pide el fundamento: «Cita la frase del texto que respalda esto.» O vuelve a preguntar de otra manera. Si la respuesta cambia entre intentos, considérala incierta. Mejor todavía: contrasta con una fuente independiente.

### Error 5: No darle al modelo el texto de origen

**Qué pasa:** preguntas por un documento de memoria y recibes un resumen seguro que dice algo que el documento no dice.

**Por qué:** sin material en el que apoyarse, el modelo recurre a patrones generales.

**Solución:** aporta el texto y dile que responda solo a partir de él:

```
Responde usando únicamente el texto entre las etiquetas <documento>.
Si la respuesta no está en el texto, di "No figura en el documento."
Cita la frase que usaste.

<documento>
...pega aquí el texto...
</documento>
```

Cuando la fuente es demasiado grande para pegarla, la [generación aumentada por recuperación](@guide:rag) busca los pasajes relevantes automáticamente. En pegados largos, recuerda el límite de la [ventana de contexto](@guide:context) y que las entradas largas pueden aprovecharse de forma desigual. Una petición vaga también invita al relleno, así que acota la tarea como se explica en [cómo escribir mejores prompts](@guide:prompts).

## Errores sobre cuánto comprobar (6-7)

### Error 6: Creer que la búsqueda web lo hace seguro

**Qué pasa:** el asistente muestra fuentes y dejas de comprobar.

**Por qué:** un asistente con búsqueda puede leer mal una página, resumirla en exceso o citar una fuente que no respalda la afirmación.

**Solución:** abre las fuentes y lee la parte relevante. Prefiere respuestas que muestren sus fuentes y ajusta el esfuerzo a lo que está en juego:

| Situación | Rutina mínima | Contrapartida |
| --- | --- | --- |
| Lluvia de ideas, reescribir tu propio texto | Echar un vistazo | Rápido, poca protección |
| Datos para una nota interna | Abrir todas las fuentes y revisar cifras al azar | Minutos por página |
| Respuestas sobre un documento largo | Prompt que cita primero y comprobación de cadenas (abajo) | Prompts más largos, más [tokens](@guide:tokens) |
| Publicación, temas legales, médicos o financieros | Fuente primaria y una persona cualificada | Lo más lento, la única opción segura |

### Error 7: Comprobar solo la primera afirmación

**Qué pasa:** la frase inicial resulta correcta y las diez siguientes pasan sin revisar.

**Por qué:** en respuestas largas y de varios pasos, los pequeños errores iniciales se arrastran, y las cifras, las estadísticas y los detalles poco conocidos son justo donde se esconden los valores plausibles pero erróneos.

**Solución:** haz una pasada sencilla. Resalta cada afirmación comprobable, márcala como **comprobada**, **sin comprobar** o **eliminada**, verifícala con una fuente primaria, sustituye lo que no puedas verificar por una expresión cautelosa o bórralo, y guarda una nota con las fuentes.

## Para ir más a fondo: el riesgo nunca llega a cero

Un resultado teórico de [Kalai y Vempala](https://arxiv.org/abs/2311.14648) sostiene que un modelo de lenguaje estadísticamente calibrado tiene que alucinar con hechos «arbitrarios» que no se pueden deducir de sus datos de entrenamiento, aproximadamente a un ritmo similar a la proporción de esos hechos que aparecen una sola vez en el entrenamiento. En pocas palabras: **los datos que aparecen una sola vez (la fecha de fundación de una empresa pequeña, el número de página de un artículo menor) son el terreno donde adivinar viene incorporado.** Tómalo como una razón para la cautela, no como una medición de ningún producto.

La [guía sobre alucinaciones](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) de Anthropic recoge las mismas medidas básicas: permitir el «no lo sé», extraer primero citas literales y hacer que cada afirmación cite una de ellas. Aclara que esto reduce las alucinaciones pero no las elimina. El [OWASP Top 10 para aplicaciones LLM](https://genai.owasp.org/llm-top-10/) trata la desinformación como una categoría de riesgo propia y, para hábitos seguros más allá de los datos, consulta [usar la IA con seguridad](@guide:safety).

### Verifica las citas, no las sensaciones

Un modelo puede inventarse una «cita». Este pequeño script (Python normal, sin bibliotecas) marca cualquier cita que no esté en tu texto:

```python
# Marcadores: sustituye documento.txt y la lista de citas.
documento = open("documento.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # ignora espacios y mayúsculas

citas = [
    "pega aquí la cita 1 de la respuesta de la IA",
    "pega aquí la cita 2 de la respuesta de la IA",
]
for c in citas:
    estado = "ENCONTRADA" if norm(c) in norm(documento) else "NO ENCONTRADA - trátala como inventada"
    print(f"{estado}: {c[:60]}")
```

### Un conjunto de 10 preguntas de prueba para tu propio ámbito

Escribe diez preguntas cuya respuesta ya conozcas: cuatro datos comunes, tres poco conocidos, dos con una premisa falsa (un informe que no existe) y una que pida una cita. Pásalas por el asistente que usas, anota acierto, error y «admitió no saber», y repite tras un cambio de modelo. Es una medición propia, así que no necesitas la puntuación de nadie más.

**Cuándo esto no se aplica:** en escritura creativa, ficción o lluvia de ideas, el contenido «inventado» es el objetivo y verificar no tiene sentido. En tareas con un comprobador determinista (código con pruebas, cálculos que puedes rehacer), ejecuta el comprobador en lugar de una rutina manual.

¿Quieres una versión imprimible? Descarga la [lista gratuita de verificación de datos de IA](@res:hallucination) que aparece más abajo.

## Ideas clave

- Una alucinación es una respuesta fluida y segura que es falsa o carece de respaldo.
- Los modelos predicen texto plausible, así que pueden rellenar huecos con detalles inventados.
- El riesgo sube con datos poco conocidos, cifras, citas y hechos recientes.
- Comprueba lo concreto, abre las fuentes y contrasta las afirmaciones importantes.
- Reduce el riesgo aportando el texto de origen, permitiendo el «no lo sé», acotando las tareas y verificando en proporción a lo que está en juego.

## Fuentes

**Última verificación: 2026-12-02.**

- [Survey of Hallucination in Natural Language Generation, Ji et al.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai y Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, Anthropic docs](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Preguntas frecuentes

### ¿Las alucinaciones significan que la IA miente?

No. Mentir requiere intención. El modelo produce texto que encaja con patrones y a veces ese texto es erróneo. El efecto sobre ti es parecido, así que verificar sigue siendo importante.

### ¿Los modelos nuevos dejarán de alucinar del todo?

Los proveedores trabajan para reducirlas, pero no conviene dar por hecho que han desaparecido. Considera que cualquier modelo puede equivocarse y consulta su documentación vigente sobre limitaciones conocidas.

### ¿Preguntar «¿Estás seguro?» corrige una respuesta errónea?

No de forma fiable. El modelo puede cambiar una respuesta correcta o defender una equivocada. Es mejor pedirle que cite el pasaje de tu texto de origen o comprobar la afirmación con una fuente independiente.

### ¿Basta con usar la búsqueda web para evitar las alucinaciones?

Ayuda, pero no es una garantía. El asistente puede leer mal una página o citar una fuente que no respalda la afirmación. Abre las fuentes y lee la parte relevante.

### ¿Puedo fiarme de la IA para resumir mis propios documentos?

Los resúmenes de un texto que tú aportas suelen tener menos riesgo que responder de memoria, pero siguen ocurriendo errores, como perder matices o añadir detalles. Comprueba los puntos clave con el original.
