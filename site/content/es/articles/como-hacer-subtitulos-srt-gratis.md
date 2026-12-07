---
id: srt-subtitles
title: Cómo hacer subtítulos SRT gratis y corregirlos
seo_title: Cómo hacer subtítulos SRT gratis (y corregirlos)
description: Haz subtítulos SRT gratis con voz a texto en tu navegador y corrige palabras erróneas, líneas largas y tiempos, con un verificador en Python.
order: 205
category: workflows
tags: subtítulos SRT|voz a texto|vídeo
tagkeys: subtitles|speech-to-text|video
flow: Transcribir>Corregir palabras>Ajustar líneas>Ajustar tiempos>Comprobar>Subir
glance: Coste=gratis, funciona en tu navegador|Archivo=.srt en UTF-8 plano|Imprescindible=leer cada línea tú
anchors: cómo hacer subtítulos SRT|generador de SRT gratis|corregir tiempos de subtítulos|subtítulos de voz a texto
sources: Ayuda de YouTube: archivos de subtítulos admitidos|https://support.google.com/youtube/answer/2734698;;Netflix: requisitos generales de Timed Text|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: guía de estilo de subtítulos en inglés (EE. UU.)|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;Ficha del modelo Whisper de OpenAI|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: formato WebVTT|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;Ayuda de YouTube: añadir subtítulos|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Principiante
value: Un script probado, solo con la biblioteca estándar, que encuentra solapamientos y subtítulos difíciles de leer y desplaza los tiempos, más una tabla de reparación síntoma por síntoma.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-30
publish_at: 2026-12-30T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para hacer subtítulos SRT gratis, abre el [Estudio de subtítulos](/es/apps/subtitle-studio/), añade tu vídeo o audio en «Subtítulos automáticos desde audio o vídeo», elige el idioma hablado, pulsa **Crear subtítulos**, corrige el texto en el cuadro de entrada y descarga el archivo `.srt`. El reconocimiento de voz (Whisper) se ejecuta en tu navegador: se descarga el modelo, tu grabación no se sube. El borrador seguirá necesitando una lectura humana.

## Qué hay dentro de un archivo SRT

Un archivo SRT es texto plano. Cada subtítulo (un bloque o «cue») tiene un número, un intervalo de tiempo, una o más líneas de texto y después una línea en blanco:

```text
1
00:00:01,000 --> 00:00:03,500
Hola y bienvenidos.

2
00:00:03,600 --> 00:00:06,000
Hoy hacemos subtítulos.
```

El tiempo son horas, minutos, segundos, luego una **coma** y los milisegundos. [La página de ayuda de YouTube](https://support.google.com/youtube/answer/2734698) incluye SubRip (.srt) entre sus formatos básicos, dice que el archivo debe ser UTF-8 plano y que no reconoce marcas de estilo. WebVTT es un pariente cercano, pero empieza con la línea `WEBVTT` y usa un [punto antes de los milisegundos](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). Por tanto, renombrar `.vtt` a `.srt` no lo convierte.

## Haz el primer borrador

Dos de nuestras herramientas gratuitas pueden producir un SRT. Elige según lo que necesites hacer después.

| | [Voz a texto](/es/apps/speech-to-text/) | [Estudio de subtítulos](/es/apps/subtitle-studio/) |
| --- | --- | --- |
| Entrada | Archivo de audio, de vídeo o micrófono | Archivo de audio o vídeo, o un .srt, .vtt, .ass existente |
| Origen de los tiempos | Marcas de segmento de Whisper | Marcas por palabra de Whisper, agrupadas en bloques |
| Modelos | tiny (unos 44 MB), base (unos 80 MB) | tiny (unos 41 MB), base (unos 77 MB) |
| Descargas | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Control de longitud de línea | No | 32, 37, 42 caracteres o desactivado; 1 o 2 líneas |
| Ideal para | Una transcripción con un archivo de subtítulos rápido | Subtítulos que piensas reparar |

Pasos en el Estudio de subtítulos:

1. Baja hasta la sección de subtítulos automáticos y añade tu archivo.
2. Elige un modelo. Prueba primero base si tu dispositivo puede con él, y tiny si va demasiado lento.
3. Elige el idioma hablado en vez de la detección automática cuando lo sepas.
4. Pulsa **Crear subtítulos** y espera. La primera vez se descarga el modelo.
5. Los bloques aparecen en el cuadro de entrada. El cuadro de salida de debajo sigue tus cambios.
6. Pulsa **Descargar**.

Una trampa en Voz a texto: sus botones `.srt` y `.vtt` construyen el archivo a partir de los segmentos reconocidos, **no** del cuadro de transcripción. Las palabras que corrijas en ese cuadro llegan al texto copiado y al archivo `.txt`, pero no al de subtítulos. Para corregir subtítulos, descarga el SRT, ábrelo en el Estudio de subtítulos y edítalo allí.

## Corrige las palabras

La [ficha del modelo Whisper](https://github.com/openai/whisper/blob/main/model-card.md) advierte que el modelo puede escribir texto que nunca se dijo, puede repetirse y es menos preciso en algunos idiomas, acentos y dialectos. Así que reproduce el vídeo y lee a la vez. Fíjate sobre todo en:

- nombres propios, nombres de productos y términos técnicos;
- números, precios, fechas y negaciones («puede» frente a «no puede»);
- frases que aparecen durante silencios o música;
- la misma frase repetida varias veces.

Si quieres que un chatbot ayude con la puntuación, dile que mantenga sin cambios los números y los intervalos de tiempo, y luego ejecuta el verificador de abajo. No pegues grabaciones privadas en un servicio que no hayas revisado.

## Ajusta la longitud de línea y la velocidad de lectura

Netflix publica normas de entrega para sus propias producciones. Son una vara de medir útil, no una ley para tu canal. Los [requisitos generales](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) permiten como máximo dos líneas y un subtítulo que dure entre cinco sextos de segundo y 7 segundos. La [guía de estilo en inglés](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) fija 42 caracteres por línea y hasta 20 caracteres por segundo para programas de adultos.

El Estudio de subtítulos usa por defecto 42 caracteres y 2 líneas. Un bloque que no cabe se corta en varios, y el tiempo se reparte en proporción a los caracteres cuando no hay tiempos por palabra. Comprueba de oído los nuevos puntos de corte. La herramienta no arregla un subtítulo demasiado rápido de leer: acorta la frase o alarga el bloque.

## Ajusta los tiempos

| Síntoma | Causa probable | Reparación |
| --- | --- | --- |
| Todas las líneas llegan con el mismo retraso | Desfase constante, por ejemplo se quitó una intro nueva | Número negativo en **Desplazar** |
| Todas las líneas llegan con el mismo adelanto | Se añadió algo al principio | Número positivo en **Desplazar** |
| Bien al principio, cada vez peor después | Distinta frecuencia de fotogramas o velocidad de reproducción | Estirar todos los tiempos por un factor |
| Una sección se desfasa tras un corte | El vídeo fue editado | Reajustar desde el corte o transcribir de nuevo |
| Dos subtítulos en pantalla a la vez | Tiempos solapados | Terminar el primero antes de que empiece el siguiente |
| Caracteres extraños | Codificación de texto equivocada | Guardar como UTF-8 |

**Desplazar** se expresa en segundos. Positivo hace que los subtítulos aparezcan más tarde, negativo antes, y los tiempos nunca bajan de cero.

El menú de fotogramas multiplica cada tiempo por una proporción fija. La entrada etiquetada «23,976 → 25» multiplica por aproximadamente 1,0427, lo que retrasa los tiempos. «25 → 23,976» multiplica por unos 0,959. No te fíes solo de la etiqueta: después de elegir, prueba una línea cerca del **final** del vídeo. Si la deriva se ha duplicado, usa la entrada contraria.

## Comprueba el archivo con Python

Las herramientas anteriores no informan de solapamientos ni de la velocidad de lectura. Este script usa solo la biblioteca estándar, no necesita red y además desplaza o estira los tiempos.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Guárdalo como `srtcheck.py` y ejecuta `python3 srtcheck.py`. Cuando ejecutamos este bloque, imprimió:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Para usarlo con tu propio archivo, sustituye `SAMPLE` por `open("video.srt", encoding="utf-8-sig").read()`, borra las líneas `assert` (describen la muestra) y guarda el resultado en un archivo nuevo con `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. Sin `encoding`, algunos sistemas (a menudo Windows) fallan con el texto acentuado o lo guardan con la codificación equivocada. Conserva el original.

El analizador es estricto a propósito: se detiene ante una línea en blanco que falte o un punto usado en vez de coma. Un lector permisivo puede saltarse en silencio ese bloque, así que aquí es más útil un error ruidoso. Los números de bloque de su informe cuentan desde el principio del archivo.

## Súbelo a YouTube

En YouTube Studio, [los pasos documentados](https://support.google.com/youtube/answer/2734796) son: abre **Subtítulos** (Subtitles), elige el vídeo, añade el idioma, pulsa **Añadir** (Add), elige **Subir archivo** (Upload file), selecciona **Con tiempos** (With timing), pulsa **Continuar** (Continue), selecciona el archivo y guarda. Después mira el vídeo con los subtítulos activados.

Si además editas el propio vídeo, consulta las [herramientas de IA para vídeo gratis](@guide:free-ai-video-tools), la IA para creadores de YouTube y un [flujo con herramientas de IA gratis](@guide:free-workflow). Para grabaciones de llamadas, [notas de reuniones con IA](@guide:ai-meeting-notes) cubre la parte del resumen, y [qué son los tokens](@guide:tokens) explica cómo los modelos cortan el texto en piezas.

## Para ir más a fondo

**Cómo surgen las marcas de tiempo.** Ambas herramientas decodifican el audio a 16 kHz en el navegador y lo transcriben en ventanas de 30 segundos con solapamiento. Voz a texto pide a Whisper marcas por segmento. El Estudio de subtítulos pide marcas por palabra y empieza un bloque nuevo en una pausa, tras la puntuación final, al superar una duración máxima o cuando el texto ya no cabe. Son estimaciones del modelo, así que un subtítulo puede empezar un poco antes o después de la voz.

**Los tiempos por palabra no se guardan en SRT.** SRT solo almacena el intervalo del bloque. Tras los subtítulos automáticos, el estudio trabaja con el texto SRT del cuadro de entrada, así que un ASS de karaoke creado a partir de él debe revisarse palabra por palabra.

**Archivos estéreo.** Las herramientas promedian los dos primeros canales. Si un hablante está en un canal muy bajo, corrige la mezcla de audio antes de transcribir.

**Elección del modelo.** El [repositorio de Whisper](https://github.com/openai/whisper) enumera modelos más grandes que tiny y base y dice que el rendimiento varía mucho según el idioma. Las herramientas del navegador solo ofrecen los dos pequeños. Si el borrador es pobre, ejecutar en local un modelo mayor es una opción, a costa de configuración y memoria.

**Límites del verificador.** No puede saber si las palabras son correctas ni si un subtítulo coincide con la voz. Cuenta los caracteres como puntos de código de Python, así que normaliza primero (NFC) el texto con acentos descompuestos.

→ [Mejores herramientas de IA gratis](@guide:best-free-ai-tools) · [IA para estudiantes](@guide:ai-tools-for-students)

## Preguntas frecuentes

### ¿Puedo hacer subtítulos sin subir mi vídeo?

Sí. En ambas herramientas la grabación se procesa en tu dispositivo. Solo se descargan el modelo y los archivos de ejecución.

### ¿Los subtítulos quedan incrustados en la imagen?

No. Obtienes un archivo aparte. El Estudio de subtítulos no puede incrustar subtítulos en el vídeo; importa el archivo en un editor de vídeo si lo necesitas.

### ¿SRT o VTT?

Usa el que pida el destino. YouTube acepta ambos. Las páginas web que usan el elemento HTML `track` usan WebVTT.

### ¿Puede traducir los subtítulos?

Estas herramientas transcriben el idioma hablado; están configuradas para transcribir, no para traducir. Traduce el texto por separado, conserva los tiempos y pide a alguien que conozca el idioma que lo lea.

### ¿Cuánto tarda?

Depende de la duración de la grabación, del modelo y de tu dispositivo. No damos ninguna cifra; prueba primero con un fragmento de un minuto.
