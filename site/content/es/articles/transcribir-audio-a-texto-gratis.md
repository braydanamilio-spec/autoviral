---
id: transcribe-audio
title: Cómo transcribir una grabación a texto gratis
seo_title: Cómo transcribir una grabación a texto gratis
description: Convierte una grabación en texto gratis con Whisper en tu navegador y revisa el borrador: errores, nombres, números, repeticiones y párrafos.
order: 226
category: workflows
tags: voz a texto|transcripción|audio
tagkeys: speech-to-text|audio
flow: Graba>Transcribe>Lee contra el audio>Corrige números y nombres>Divide en párrafos>Guarda
glance: Coste=herramienta gratis en tu navegador|Subida=tu grabación se queda en tu dispositivo|Obligatorio=comprobar el borrador con el audio
anchors: transcribir audio a texto gratis|pasar una grabación a texto|transcripción gratis en el navegador|nota de voz a texto
sources: Ficha del modelo Whisper de OpenAI|https://github.com/openai/whisper/blob/main/model-card.md;;Repositorio de Whisper de OpenAI|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Ayuda de Documentos de Google: escribir con la voz|https://support.google.com/docs/answer/4492226;;Soporte de Microsoft: transcribir grabaciones|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Principiante
value: Un análisis parte por parte de una transcripción en bruto y un script probado, solo con la biblioteca estándar, que lista los números y las frases repetidas que hay que revisar.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para pasar una grabación a texto gratis, abre [Voz a texto](/es/apps/speech-to-text/), añade tu archivo de audio o vídeo, elige el idioma hablado, pulsa **Transcribir** y luego copia el texto o descárgalo como `.txt`. La herramienta ejecuta el modelo Whisper de OpenAI en tu navegador. Los archivos del modelo se descargan, pero tu audio no se sube. Lo que obtienes es un borrador, y el trabajo útil es revisarlo.

Si lo que buscas es un archivo de subtítulos, lee [cómo hacer subtítulos SRT](@guide:srt-subtitles). Si buscas decisiones y tareas de una llamada, mira [notas de reuniones con IA](@guide:ai-meeting-notes). Esta página trata de una sola cosa: texto legible y fiable.

## Haz la primera pasada

1. Abre [Voz a texto](/es/apps/speech-to-text/).
2. Elige un modelo. Tiny figura con unos 44 MB y base con unos 80 MB. Base es el más preciso de los dos, y tiny es más rápido.
3. Revisa **Idioma hablado**. El menú puede estar ya en el idioma de la página, o en tu última elección. Cámbialo al idioma que realmente se habla, o elige la detección automática.
4. Añade un archivo de audio o vídeo. Si un archivo no se puede leer, la página sugiere MP3, WAV, M4A o MP4. También puedes pulsar **Grabar con el micrófono**.
5. Pulsa **Transcribir**. La primera ejecución descarga el modelo y un archivo de motor de ejecución, así que usa una conexión en la que no te importe gastar datos.
6. Cuando aparezca el texto, cópialo o descárgalo antes de salir. Iniciar una nueva ejecución vacía el cuadro.

El botón del micrófono graba solo para que la herramienta pueda transcribir. La página no ofrece ningún botón para guardar ese audio, así que usa antes una grabadora si necesitas conservarlo. Nuestro [grabador de pantalla](/es/apps/screen-recorder/) tiene un modo de solo micrófono con botón de descarga.

El navegador debe leer y decodificar el [archivo completo](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) antes de que empiece la transcripción. Por eso una grabación muy larga necesita mucha memoria. Córtala en partes si la página tiene dificultades, y prueba con un minuto antes de comprometerte con una hora.

## Análisis de una transcripción en bruto

Este es un ejemplo inventado del tipo de borrador que puedes obtener. Está escrito para esta guía, no es la salida de una prueba:

```text
bueno la reunión pasa a las 14:30 el viernes necesitamos 25 sillas gracias por ver el vídeo
gracias por ver el vídeo el presupuesto ya está aprobado todavía pregunta a lan antes del 12
```

Desmóntalo pieza a pieza.

**La forma de bloque.** La herramienta muestra la transcripción como un solo bloque de texto. No añade encabezados ni nombres de hablantes. La puntuación y las mayúsculas vienen del modelo y pueden ser irregulares. Los párrafos son cosa tuya.

**Las horas y las cantidades.** «14:30» y «25» parecen precisos, lo que hace fácil fiarse de ellos. Vuelve a reproducir esos momentos. Un dígito erróneo se lee con la misma fluidez que uno correcto.

**La frase intrusa.** «Gracias por ver el vídeo» no encaja en una reunión. La [ficha del modelo Whisper](https://github.com/openai/whisper/blob/main/model-card.md) dice que la salida puede incluir texto que en realidad no se dijo, y que puede haber texto repetido. Escucha ese punto. Si nadie lo dijo, borra las dos copias.

**El sentido invertido.** «El presupuesto ya está aprobado todavía» es raro. Probablemente quien hablaba dijo «no». Una palabra corta invierte la decisión, así que comprueba de oído cada negación.

**Los nombres.** Un modelo solo puede adivinar cómo se escribe el nombre de una persona o de un producto. Ten a mano una lista con las grafías correctas y busca cada una.

**El hablante.** Nada muestra quién dijo «pregunta a Lan». La misma ficha del modelo dice que la clasificación de hablantes y la diarización no se han evaluado de forma robusta. Añade los nombres tú, y solo donde estés seguro.

## Compara las vías gratuitas

| Vía | ¿Admite un archivo? | Adónde va el audio | Conviene saber |
| --- | --- | --- | --- |
| [Voz a texto](/es/apps/speech-to-text/) | Sí, audio o vídeo | Se procesa en tu dispositivo | Dos modelos pequeños; sin etiquetas de hablante |
| [Escritura por voz de Documentos de Google](https://support.google.com/docs/answer/4492226) | La página de ayuda solo describe voz en directo por micrófono | Consulta las condiciones de Google | Necesita Chrome, Edge o Safari |
| [Transcripción de Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Sí: WAV, MP4, M4A, MP3 | Se guarda en tu OneDrive | Necesita una suscripción a Microsoft 365, así que es gratis solo si ya la tienes |

Word separa a los hablantes como «Speaker 1», «Speaker 2» y así sucesivamente, y su página indica un límite mensual de audio subido. Los planes cambian, así que lee la página enlazada antes de confiar en ello. Reproducir un archivo por los altavoces hacia un cuadro de escritura por voz se puede probar, pero añade ruido de la sala y no lo recomendamos.

## Mejora el audio antes de repetir

Cuando un borrador es malo, corregirlo palabra por palabra puede ser más lento que arreglar la entrada.

- Elimina el siseo o zumbido constante con el método de [quitar el ruido de fondo](@guide:denoise-audio) y compara de oído.
- Sube una grabación muy baja con los pasos de [volumen del audio](@guide:audio-loudness).
- Prueba el modelo base si usaste tiny.
- Fija a mano el idioma hablado si la detección automática eligió mal.
- Si una persona está lejos del micrófono, espera más errores en sus intervenciones y revísalas primero.

El [repositorio de Whisper](https://github.com/openai/whisper) señala que el rendimiento varía mucho entre idiomas. Un buen resultado en una grabación te dice poco sobre otra.

## Lista con Python lo que hay que revisar

Este script usa solo la biblioteca estándar y no necesita red. Agrupa las frases en párrafos, lista los números que hay que verificar e informa de las frases que aparecen más de una vez. Depende de la puntuación final, así que añade antes los puntos si tu borrador no tiene ninguno.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

Guárdalo como `review.py` y ejecuta `python3 review.py`. Cuando ejecutamos este bloque, imprimió:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Para tu propia transcripción, sustituye `SAMPLE` por `open("transcript.txt", encoding="utf-8").read()` y borra las líneas `assert`. El script solo señala lugares que revisar. No puede saber qué se dijo, y los números escritos con palabras no se listan.

## Termina y guárdalo

Lee todo el texto una vez con el audio sonando. Marca lo que no consigas entender como «[ininteligible 12:40]» en lugar de adivinar. Conserva la grabación original hasta que el texto haya sido aceptado.

En un ordenador compartido, ten en cuenta que este sitio también guarda los primeros 80 caracteres de un resultado en el almacenamiento local de tu navegador, para mostrar lo último que hiciste. Borra los datos del sitio si eso importa.

Piensa en las personas de la grabación. Pide permiso antes de grabarlas o transcribirlas. Si piensas pegar el texto en un chatbot para ordenarlo, repasa la [lista de uso seguro de la IA](@res:safety) y la [guía de ajustes de privacidad en IA](@guide:ai-privacy-checklist). Pídele que no cambie los nombres ni los números, y compara después con tu borrador usando la [lista de verificación de datos](@res:hallucination). Nuestra [Política de Privacidad](@page:privacy) explica cómo trata los datos este sitio.

## Para ir más a fondo

**Qué pasa con el audio.** La herramienta decodifica a 16 kHz en el navegador. En un archivo con dos o más canales, promedia los dos primeros. Después transcribe en ventanas de 30 segundos con un paso de 5 segundos, en un proceso en segundo plano. Un hablante en un tercer canal quedaría fuera.

**Qué contiene cada descarga.** El archivo `.txt` recoge lo que haya en el cuadro de transcripción, incluidas tus correcciones. Los botones `.srt` y `.vtt` se generan a partir de los segmentos reconocidos, así que las ediciones del cuadro no llegan a ellos.

**Transcribir, no traducir.** La herramienta está configurada para transcribir. Elegir un idioma distinto del hablado no es una forma fiable de traducir.

## Preguntas frecuentes

### ¿Se sube mi grabación?

No. Se descargan los archivos del modelo y del motor de ejecución, y el audio se procesa en tu dispositivo.

### ¿Puede distinguir a los hablantes?

No. La herramienta devuelve texto sin etiquetas de hablante. Añádelas mientras escuchas.

### ¿Puedo usar un archivo de vídeo?

Sí. El selector de archivos acepta audio y vídeo. Que un archivo concreto se decodifique depende de tu navegador.

### ¿Qué precisión tiene?

No damos ninguna cifra. Depende de la grabación, el idioma, las voces y el modelo. Prueba con un fragmento corto y cuenta tú los errores.
