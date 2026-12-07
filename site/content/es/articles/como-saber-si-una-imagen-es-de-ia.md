---
id: spot-ai-images
title: Cómo saber si una imagen está generada por IA (y los límites)
seo_title: Cómo saber si una imagen está generada por IA
description: Comprueba si una imagen es de IA: la fuente, Content Credentials, etiquetas IPTC, detectores de marcas de agua y pistas visuales, y sus límites.
order: 218
category: workflows
tags: imágenes con IA|procedencia del contenido|verificación
tagkeys: ai-images|content-provenance|verification
flow: Busca la fuente>Lee la procedencia>Comprueba la marca de agua>Inspecciona los píxeles>Decide
glance: Mejor primer paso=encontrar la fuente|Un resultado negativo prueba=muy poco|Si dudas=no compartas
anchors: cómo saber si una imagen es de IA|detectar imágenes de IA|¿esta foto es de IA?|comprobar Content Credentials
sources: C2PA: documento explicativo|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: preguntas frecuentes|https://c2pa.org/faqs/;;Google: verificar contenido generado por IA en Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: guía de usuario de metadatos de foto|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: IA generativa y fraude|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Principiante
value: Una tabla de resultados positivos y negativos para cada comprobación y un script sin conexión que busca marcas de procedencia, con sus límites explicados.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

No puedes saber de forma fiable si una imagen está generada por IA solo con mirarla. Lo más útil es combinar cuatro comprobaciones, en este orden: **averiguar de dónde salió la imagen**, **leer los datos de procedencia del archivo**, **consultar un detector de marcas de agua que cubra la herramienta probable** y, solo entonces, **buscar fallos visuales**. Un resultado positivo de una señal fiable puede decirte algo. Un resultado negativo casi nunca demuestra que la imagen sea real.

Así que la respuesta honesta a «¿es IA?» suele ser «no lo puedo saber». Eso sigue siendo útil: si una imagen busca que pagues, compartas o entres en pánico, no poder confirmarla es motivo suficiente para esperar.

## Qué puede y qué no puede decirte cada comprobación

| Comprobación | Un positivo significa | Un negativo significa |
| --- | --- | --- |
| Fuente original | Alguien responsable la publicó, con contexto | Todavía no la has encontrado |
| Content Credentials | Existe un registro firmado de origen y ediciones | Nada: son opcionales y se pueden quitar |
| Etiqueta de origen IPTC | El archivo declara una fuente de IA | Nada: las etiquetas pueden faltar o borrarse |
| Detector de marcas de agua | Se encontró la marca que conoce | Solo que esa marca no se detectó |
| Inspección visual | Un motivo para dudar | Nada: una imagen limpia puede ser generada |

Lee la columna de la derecha dos veces. Ahí es donde ocurren la mayoría de los errores.

## Paso 1: busca la fuente antes de ampliar

Pregunta quién la publicó primero, cuándo y qué dice que muestra. Haz una búsqueda inversa de imágenes en un buscador que ya uses. Busca una copia anterior, una versión más grande o un medio de noticias o una cuenta oficial que se haya hecho responsable de ella.

Este paso también detecta un problema que ningún detector de IA verá: una **foto real con un pie falso**. Una foto de una inundación antigua presentada como la de hoy no es sintética en absoluto, y aun así engaña.

Si la afirmación importa, aplica los mismos hábitos que usarías con respuestas de texto. La [lista para comprobar datos de la IA](@res:hallucination) es una lista breve para eso.

## Paso 2: lee los datos de procedencia

Algunas cámaras, editores y generadores adjuntan **Content Credentials**, basadas en el estándar C2PA. El [documento explicativo de C2PA](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) las describe como un registro de la procedencia de un recurso vinculado criptográficamente. Los cambios que rompen el vínculo entre el registro y el archivo se pueden detectar.

El mismo documento es claro sobre los límites:

- La procedencia por sí sola no puede decirte si el contenido es verdadero o exacto.
- El historial puede estar incompleto, por ejemplo tras editar en una herramienta que no lo registra.
- Las credenciales son opcionales, así que su ausencia no hace que una imagen sea poco fiable.

Las [preguntas frecuentes de C2PA](https://c2pa.org/faqs/) también dicen que los datos se pueden separar del archivo. Las marcas de agua o huellas invisibles pueden ayudar a recuperarlos, pero no deberías contar con ello en todas las imágenes.

Una segunda señal, más sencilla, es un campo de metadatos llamado Digital Source Type. La [guía de metadatos de foto de IPTC](https://www.iptc.org/std/photometadata/documentation/userguide/) dice que los medios generados por IA deberían usar el valor `trainedAlgorithmicMedia`. Es una declaración escrita en el archivo, no un hallazgo forense.

## Una comprobación local rápida con Python

Este script busca en un archivo algunas de esas marcas de texto. Funciona sin conexión, usa solo la biblioteca estándar y no sube nada. Eso importa cuando la imagen es privada.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

Guárdalo como `scan_marks.py`. Ejecuta `python3 scan_marks.py photo.jpg` con tu propio archivo, o ejecútalo sin argumentos para la autoprueba, que imprime:

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Ten claro qué es un positivo. El script **no verifica ninguna firma**. Solo observa que ciertas letras aparecen en algún punto del archivo. Cualquiera puede escribir esas letras en un archivo, y los datos comprimidos o guardados en otro sitio se pasarán por alto. Toma un positivo como un motivo para revisar las credenciales con un verificador adecuado.

Trabaja con el archivo original cuando puedas. Una captura de pantalla es una imagen nueva de la pantalla, así que no esperes que lleve los metadatos del archivo original. Pide al remitente el archivo en sí.

## Paso 3: usa un detector de marcas de agua conociendo su alcance

Google inserta una marca de agua invisible llamada SynthID en el contenido de sus modelos de IA, y la app de Gemini puede comprobarla. Según la [página de ayuda de Google](https://support.google.com/gemini/answer/16722517):

- La comprobación de marca de agua solo reconoce contenido hecho con herramientas de IA de Google.
- Si no se detecta SynthID, otro sistema de IA pudo haber hecho la imagen igualmente.
- El resultado puede no ser concluyente, por ejemplo cuando hay muy poco detalle para llevar una marca o la edición fue muy pequeña.
- Gemini también puede leer Content Credentials de la versión 2.2 y posteriores de los productos enumerados; los metadatos almacenados de forma remota no se admiten.
- Hay límites de tamaño de archivo y una cuota diaria.

Así que «Gemini no encontró SynthID» es una afirmación muy acotada, no un certificado de limpieza. Además, subir el archivo lo envía a un tercero. No subas documentos de identidad, imágenes médicas ni fotos privadas de otras personas sin pensarlo; consulta la [lista de ajustes de privacidad en IA](@guide:ai-privacy-checklist).

Las webs que prometen una única puntuación de «probabilidad de IA» merecen cautela. Pregunta con qué generadores se probaron, qué hacen con archivos redimensionados o recomprimidos y dónde está publicada la evidencia. Si no puedes averiguarlo, no tomes la puntuación como prueba.

## Paso 4: mira la imagen, como último paso

El [anuncio público del FBI sobre fraude con IA generativa](https://www.ic3.gov/PSA/2024/PSA241203) sugiere buscar imperfecciones como manos o pies distorsionados, dientes u ojos poco realistas, rostros raros, accesorios inverosímiles, sombras inexactas, marcas de agua y movimientos extraños en vídeo.

Un orden práctico para una imagen fija:

1. Manos, orejas, dientes y ojos.
2. Texto en carteles, placas identificativas y envases.
3. Sombras y reflejos: ¿coinciden con la dirección de la luz?
4. Bordes donde el pelo, las gafas o las joyas se juntan con el fondo.
5. Detalles repetidos o derretidos en multitudes y estampados.

Son pistas, no pruebas. Las fotos reales pueden parecer raras por desenfoque de movimiento, filtros, compresión o ajustes de belleza. Los generadores cambian, así que un fallo que antes era común puede no aparecer en la próxima imagen que veas. Si quieres entender cómo se producen estas imágenes, lee la guía de [generadores de imágenes con IA gratis](@guide:free-ai-image-generators).

## Una decisión resuelta

Imagina una foto reenviada de un puente derrumbado en tu ciudad, con la petición de compartirla ya.

- Buscas y no encuentras ninguna autoridad local ni medio que lo informe.
- El archivo no tiene credenciales, lo que no te dice nada.
- La comprobación de marca de agua no informa de nada, lo que solo descarta lo que esa comprobación puede ver.
- Una barandilla parece doblada de forma extraña, y podría ser daño, compresión o generación.

La conclusión correcta es **sin verificar**. No la compartas. No necesitas demostrar que es falsa para negarte a difundirla.

## Cuando hay dinero o seguridad en juego

Una imagen falsa suele ser solo una parte de una estafa: un «familiar» en el hospital, un «paquete» con una foto de daños, el perfil de alguien a quien nunca has visto. En esos casos, deja de analizar píxeles y verifica a la persona por un canal en el que ya confíes. La guía sobre llamadas de estafa con voz de IA y deepfakes explica cómo organizar eso con tu familia.

Para los hábitos cotidianos con herramientas de IA, la [guía para usar la IA con seguridad](@guide:safety) y la [lista imprimible de uso seguro de la IA](@res:safety) son buenos compañeros. Si publicas imágenes tú mismo, di cuándo las ha hecho o cambiado la IA; nuestra [divulgación de contenido de IA](@page:ai) muestra una forma de declararlo.

## Para ir más a fondo: verificar firmas frente a adivinar

Es fácil confundir dos tipos de herramienta. Un **verificador de procedencia** comprueba una firma: ¿se firmó este registro y sigue coincidiendo con el archivo? Un **detector** estima algo a partir del contenido o busca una marca oculta. El primero puede ser rotundo sobre el registro y no decir nada de los archivos que no tienen ninguno. El segundo puede cubrir archivos sin metadatos, pero solo hasta donde llegue su método.

Incluso una firma válida deja una pregunta: ¿confías en quien firma y qué afirmó exactamente? El documento explicativo de C2PA atribuye a un firmante solo ciertas afirmaciones enumeradas, y dice que la identidad no está cubierta por la especificación principal por sí sola. Lee lo que dice el registro en lugar de quedarte en una insignia.

## Ideas clave

- Empieza por la fuente, no por los píxeles.
- Un positivo puede informarte; un negativo prueba muy poco.
- Averigua qué generadores cubre un detector.
- Cuando alguien quiera dinero o una acción urgente, verifica a la persona en vez de la imagen.

## Preguntas frecuentes

### ¿Alguna herramienta puede decir con certeza que una foto es real?

No a partir de la ausencia de señales. Una procedencia válida de un firmante en quien confías puede respaldar de dónde vino un archivo. Aun así, no demuestra que la escena signifique lo que dice el pie.

### ¿Quitar los metadatos significa que alguien oculta algo?

No necesariamente. Los metadatos pueden perderse por copias corrientes, capturas de pantalla o procesamiento. Los datos que faltan simplemente faltan.

### ¿Debo fiarme de mis ojos con las caras?

Úsalos para generar dudas, no para resolverlas. Verifica la fuente y, ante peticiones de personas que conoces, llámalas a un número guardado.

### ¿Qué escribo si no puedo decidir?

Di «No he podido verificar esta imagen» y enumera lo que comprobaste. Es más útil que una suposición segura de sí misma.
