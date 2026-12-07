---
id: ai-summarize-documents
title: Resumir PDF con IA: resúmenes en los que confiar
description: Aprende a resumir PDF con IA en un informe de una página, con prompts, comprobaciones y hábitos que detectan errores antes de que te fíes.
date: 2027-01-07
publish_at: 2027-01-07T11:00
order: 118
category: prompting
tags: Resúmenes|PDF|Verificación de datos
tagkeys: summarizing|pdf|fact-checking
flow: Prepara el archivo>Pide estructura>Exige citas>Comprueba al azar>Escribe el informe
glance: Ideal para=Informes y artículos largos|Regla clave=Citar y verificar|Cuidado con=Detalles omitidos o inventados
anchors: resumir PDF con IA|IA para resumir PDF|resumen de documentos con IA|resumir un informe largo con IA
sources: Límites de subida de archivos en Gemini|https://support.google.com/gemini/answer/14903178;;Información sobre Gemini Notebook (antes NotebookLM)|https://support.google.com/notebooklm/answer/16164461;;Marco de gestión de riesgos de IA del NIST|https://www.nist.gov/itl/ai-risk-management-framework;;Ayuda de las aplicaciones de Gemini|https://support.google.com/gemini/answer/13275745
related: context, hallucination, ai-email-writer, notebooklm-guide, ai-for-research-papers
level: Principiante
verified: 2026-12-02
value: Un prompt de resumen que cita y luego verifica, un pequeño script que comprueba mecánicamente cada cita de la IA contra el texto de tu PDF y una estimación del tiempo de verificación con los supuestos a la vista.
format: experiment
opening: definition-contrast
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un resumen fluido no es un resumen exacto. Un modelo de lenguaje lee tu texto y genera otro más corto que suena como un buen resumen; no conoce el documento como lo conoce una persona que lo ha leído con atención. Está hecho para producir fluidez; la exactitud es algo que tienes que comprobar.

Así que, en lugar de decirte que un método funciona, esta página te da un experimento para hacer con tu propio PDF. No lo hemos hecho por ti y aquí no publicamos resultados. Tienes una hipótesis, un montaje, unos pasos, una forma de leer el desenlace y una tabla en blanco para rellenar. Si quieres saber qué hay detrás del método, los fallos habituales al resumir un PDF con IA son la distorsión (cambia una cifra o un sentido), la omisión (desaparece la salvedad), la invención (un detalle verosímil que no está en la fuente, el problema que explica nuestra guía sobre las [alucinaciones de IA](@guide:hallucination)), las partes centrales leídas por encima en archivos largos y la mala extracción de escaneos, tablas y gráficos.

## La hipótesis

Pedir números de página y citas literales, y luego comprobar esas citas, detecta más errores de resumen que leer un resumen simple y juzgarlo a ojo.

Vas a comparar dos condiciones sobre el mismo PDF: un prompt simple de «resume esto» frente a un prompt estructurado con citas y páginas. Lo que mides es cuántos errores encuentras y cuánto tardas en encontrarlos.

## Montaje

1. **Elige un PDF que conozcas bien**, de 10 a 40 páginas y con cifras. Conocerlo es lo que te permite detectar errores.
2. **Mejor un archivo basado en texto.** Si puedes seleccionar y copiar palabras, el texto probablemente se puede leer. Un escaneo obliga a la herramienta a leer imágenes, que es menos fiable.
3. **Comprueba los límites de tamaño** de tu herramienta. Por ejemplo, Google documenta los límites de subida de Gemini en su [página de ayuda sobre límites de archivos](https://support.google.com/gemini/answer/14903178) (hasta 10 archivos por prompt y 100 MB por archivo que no sea vídeo cuando lo comprobamos el 2026-12-02); los límites cambian, así que lee la página actual de la herramienta que uses.
4. **Quita lo que no debe salir de tu ordenador:** datos personales, contraseñas, secciones confidenciales, salvo que hayas revisado las condiciones de privacidad de la herramienta.
5. **Abre un chat nuevo para cada condición** para que una no influya en la otra.

## Pasos

**Ejecución A (control).** Sube el PDF y envía: «Resume este documento».

**Ejecución B (tratamiento).** En un chat nuevo, envía:

> Resume el informe adjunto para un responsable con poco tiempo. Dame: (1) la conclusión principal en dos frases, (2) cinco hallazgos clave, cada uno con número de página y una cita literal de menos de 15 palabras, (3) las limitaciones o salvedades que mencionen los autores, (4) las decisiones o acciones que recomienda el informe. Si algo no está en el documento, escribe «no consta». No añadas información externa.

Por qué está cada parte: el público y la extensión lo mantienen enfocado, los números de página y las citas hacen que cada afirmación se pueda buscar, la línea de las salvedades contrarresta la costumbre de soltar los detalles incómodos y «no consta» le da al modelo una alternativa segura a inventar. Para más sobre cómo construir prompts así, mira nuestra guía para [escribir mejores prompts](@guide:prompts) y la guía de ingeniería de prompts.

**Audita las dos salidas.** Copia las citas de la ejecución B en un archivo de texto, una por línea, y compruébalas con el script de abajo. Después haz la auditoría de diez minutos en ambas ejecuciones:

| Comprobación | Cómo |
| --- | --- |
| Cifras | Verifica cada número, porcentaje y fecha contra la fuente |
| Sentido | Confirma palabras como aumento, descenso, más, menos |
| Nombres y términos | Asegúrate de que personas, lugares y términos técnicos son correctos |
| Piezas que faltan | Repasa el índice y pregunta «¿qué no está en el resumen?» |
| Conclusión | Lee la conclusión de los propios autores y compara |

Por último, en cada chat pide: «Enumera todo lo que en el documento contradiga o limite las conclusiones de tu resumen». Esto suele sacar a la luz salvedades omitidas.

## El script para comprobar citas

Es un esbozo; pruébalo primero con un PDF y una cita que sepas que son correctos. Necesita un PDF basado en texto y el paquete `pypdf` (`pip install pypdf`), y solo demuestra que una cita existe en el archivo, no que respalde la afirmación.

```python
# check_quotes.py  -  usage: python check_quotes.py report.pdf quotes.txt
# quotes.txt: one quote per line, copied from the AI's answer
import re, sys
from pypdf import PdfReader

def norm(t):  # ignore case, hyphenation and spacing differences
    return re.sub(r"\s+", " ", t.replace("-\n", "")).lower().strip()

pages = [norm(p.extract_text() or "") for p in PdfReader(sys.argv[1]).pages]
for q in open(sys.argv[2], encoding="utf-8"):
    q = norm(q)
    if not q:
        continue
    hits = [i + 1 for i, p in enumerate(pages) if q in p]
    print(("FOUND p." + ",".join(map(str, hits))) if hits else "NOT FOUND", "|", q[:60])
```

## Cómo leer los resultados

- **FOUND en la página indicada, y la cita respalda la afirmación:** bien. Consérvala.
- **FOUND, pero la cita no respalda la afirmación:** el resumen la distorsionó. Cuéntalo como error.
- **FOUND en una página distinta de la indicada:** una referencia descuidada. Corrige el número de página.
- **NOT FOUND:** paráfrasis o invención. Compruébalo a mano y retira la afirmación hasta que lo hagas.
- **Todo NOT FOUND en un archivo escaneado:** el PDF no tiene capa de texto y el script no puede ayudar.

Una herramienta basada en fuentes puede facilitar el rastreo. Gemini Notebook de Google, antes llamado NotebookLM, te permite subir PDF y conversar con ellos con citas en línea, como describe su [página de ayuda](https://support.google.com/notebooklm/answer/16164461), y nuestra [guía de NotebookLM](@guide:notebooklm-guide) muestra cómo usarlo. Aun así, abre el pasaje citado; una cita es un indicador, no una garantía.

## Tu tabla de resultados

Rellénala tú. La hemos dejado en blanco a propósito: las cifras tienen que salir de tu documento y tu herramienta.

| Medida | Ejecución A (simple) | Ejecución B (citas + páginas) |
| --- | --- | --- |
| Afirmaciones clave comprobadas | | |
| Cifras o sentidos erróneos | | |
| Salvedades omitidas encontradas | | |
| Citas NOT FOUND | n/a | |
| Minutos dedicados a auditar | | |
| ¿Enviaría este informe? (sí/no) | | |

Si la ejecución B muestra menos afirmaciones erróneas o te permite encontrarlas más rápido, la hipótesis se cumple para ese documento. Un PDF es un solo dato, así que repite con un segundo documento de otro tipo antes de generalizar.

## Para ir más a fondo: ampliar la prueba y trampas habituales

En archivos largos, divídelos en secciones, resume cada una y luego resume los resúmenes. Así se saltan menos partes centrales, pero los errores pueden acumularse y las salvedades caerse sin avisar, así que conserva las citas en cada fase. Las entradas muy largas pueden sobrecargar la memoria de trabajo del modelo, algo que cubre nuestra explicación sobre la [ventana de contexto](@guide:context).

| Situación | Enfoque | Contrapartida |
| --- | --- | --- |
| Menos de unas 30 páginas, PDF de texto | Una pasada con citas y números de página | Rápido, pero sigue haciendo falta comprobar al azar |
| Informe largo | Sección por sección y luego combinar | Más pasos; conserva las citas en cada fase |
| Muchas fuentes, hacen falta referencias | Una herramienta basada en fuentes | Rastreo más fácil; aun así abres el pasaje |
| Contrato o texto regulado | Resumen solo para preparar preguntas | Decide una persona cualificada |

Un presupuesto de tiempo aproximado, con supuestos nuestros y no con mediciones: si un resumen tiene 8 afirmaciones clave y comprobar cada cita lleva alrededor de 1 minuto, verificar cuesta unos 8 minutos. Si eso es más que leer tú la sección correspondiente, sáltate el resumen en esa parte.

La propia [Ayuda de las aplicaciones de Gemini](https://support.google.com/gemini/answer/13275745) de Google recuerda a los usuarios que comprueben las respuestas. Trampas vistas en la práctica: las cifras de tablas y gráficos son las que más fallan, los porcentajes sin su base se confunden, y el texto subido puede contener instrucciones dirigidas al modelo, así que no des a una herramienta de resumen la capacidad de enviar ni borrar nada. El [Marco de gestión de riesgos de IA del NIST](https://www.nist.gov/itl/ai-risk-management-framework) es una referencia pública útil sobre por qué importa verificar.

Ajusta el prompt al documento. En artículos científicos pide pregunta, método, muestra, hallazgos y limitaciones (mira [IA para leer artículos científicos](@guide:ai-for-research-papers)). En informes financieros pide las cifras exactamente como están escritas, con unidades y periodos. En transcripciones pide decisiones, tareas y preguntas abiertas ([notas de reuniones con IA](@guide:ai-meeting-notes)). Con hojas de cálculo exportadas a PDF, valora usar los datos originales ([IA para Excel](@guide:ai-for-excel)). Los estudiantes pueden sumar consejos de estudio en [IA para estudiantes](@guide:ai-tools-for-students). Para automatizar partes más adelante, prueba el tutorial de n8n para principiantes o nuestra selección de [herramientas de IA gratis](@guide:best-free-ai-tools).

**Cuándo esto no se aplica:** Si el documento es corto, simplemente léelo. Si un resumen erróneo puede perjudicar a alguien, como en un texto médico o legal, usa la salida de la IA solo para localizar pasajes que luego leas tú. Escribe tú la recomendación final de tu informe; la decisión es trabajo humano.

Antes de compartir cualquier informe hecho con ayuda de IA, pásalo por nuestra [lista gratuita de alucinaciones y verificación de datos](@res:hallucination) para que cada cifra y afirmación se verifique antes.

## Ideas clave

- Un resumen rápido no es un resumen fiable; el trabajo de verdad es verificar.
- Prepara el archivo: texto legible, límites de tamaño respetados y datos sensibles eliminados.
- Pide público, estructura, números de página y «no consta» para lo que falte.
- Exige una cita breve para cada afirmación clave y búscala en el PDF.
- Comprueba al azar cifras, palabras de sentido, nombres y lo que el resumen dejó fuera.
- Haz el experimento con tu documento y anota tus propios resultados.

## Preguntas frecuentes

### ¿Puede la IA resumir un PDF con exactitud?

Puede producir un borrador útil, pero la exactitud varía según la herramienta, el documento y tu prompt. Las cifras, las salvedades y las tablas son los puntos débiles habituales. Pide referencias de página y citas, y verifica las afirmaciones clave en el original.

### ¿Cuál es el mejor prompt para resumir un PDF?

Un buen prompt indica el público, la estructura que quieres, la regla de escribir «no consta» cuando falte información y la petición de números de página. Añadir «no uses información externa» reduce la invención. Adapta las secciones al tipo de documento.

### ¿Es seguro subir documentos confidenciales a una herramienta de IA?

No automáticamente. Lee las condiciones de privacidad y tratamiento de datos de la herramienta, elimina los detalles sensibles cuando puedas y sigue la política de tu organización. Si un documento debe seguir siendo privado, valora si hay una herramienta interna aprobada.

### ¿Por qué la IA se salta partes de un PDF largo?

Los documentos largos pueden superar o sobrecargar la memoria de trabajo del modelo, y las páginas escaneadas o las tablas complejas pueden no leerse bien. Dividir el archivo en secciones y resumir cada una por separado suele dar mejor cobertura.

### ¿Cómo compruebo rápido un resumen hecho con IA?

Pide una cita breve con cada punto clave, busca esas citas en el PDF y verifica cada cifra y cada palabra de sentido. Después lee la conclusión de los autores y pide al asistente que enumere lo que limite o contradiga su resumen.
