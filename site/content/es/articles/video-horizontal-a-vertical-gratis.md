---
id: vertical-video
title: Cómo convertir gratis un vídeo horizontal en vertical 9:16
seo_title: Vídeo horizontal a vertical 9:16, gratis
description: Pasa un vídeo 16:9 a 9:16 gratis para Shorts, Reels o TikTok: elige recorte, fondo desenfocado o barras, con tu navegador o con FFmpeg.
order: 213
category: workflows
tags: vídeo vertical|Shorts de YouTube|vídeo
tagkeys: vertical-video|shorts|video
flow: Elige el encuadre>Corta el clip>Reencuadra>Añade subtítulos>Míralo en un móvil
glance: Coste=gratis|Salida habitual=1080 x 1920|Contrapartida=recortar conserva cerca de un tercio de la anchura
anchors: vídeo horizontal a vertical|16:9 a 9:16|hacer Shorts de un vídeo largo|ffmpeg recortar 9:16
sources: Ayuda de YouTube: Shorts de tres minutos|https://support.google.com/youtube/answer/15424877;;Ayuda de YouTube: primeros pasos con Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: especificaciones de anuncios in-feed de subasta|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (especificaciones de Reels)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;Filtros de FFmpeg: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy (copia de flujos)|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Principiante
value: Una tabla de decisión entre recorte, desenfoque o rediseño, comandos de FFmpeg probados y un script con la biblioteca estándar que calcula la ventana de recorte y cuánta imagen pierdes.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tienes un buen vídeo panorámico y lo quieres en un móvil, en vertical. Formas gratuitas de hacerlo: **recortar** una ventana 9:16 si lo importante se queda en una zona, o **encajar** la imagen completa sobre un fondo desenfocado si los bordes importan. [Clips verticales](/es/apps/vertical-clipper/) hace ambas cosas en tu navegador sin subir el archivo; FFmpeg hace ambas desde la línea de comandos. Un tamaño de salida habitual es 1080 x 1920.

## Elige primero el encuadre

Adaptar el vídeo a la forma de un móvil no es un simple cambio de tamaño. Conservar toda la altura de un fotograma 16:9 y cortarlo a 9:16 mantiene solo alrededor del 31,6 % de la anchura. Decide qué te puedes permitir perder.

| Tu material | Usa | Por qué |
| --- | --- | --- |
| Una persona, bastante quieta | Recorte | La cara llena la pantalla |
| Un orador que se mueve entre dos puntos | Recorte, dividido en varios clips | Cada clip tiene su propia posición |
| Grabación de pantalla, diapositivas, gráfico | Encajar con fondo desenfocado | Recortar eliminaría palabras |
| Dos personas muy separadas | Encajar, o clips separados por orador | Una ventana estrecha no abarca a las dos |
| Texto pequeño que hay que leer | Volver a grabar o rehacer en vertical | El texto reducido puede ser ilegible en un móvil |

Un camino rápido para decidir:

1. Pausa en varios momentos. Dibuja (o imagina) una ventana estrecha de un tercio de la anchura.
2. ¿Todo lo que importa cabe en una sola posición de la ventana? Recorta.
3. ¿Cabe solo si la ventana salta en ciertos momentos? Divide el vídeo en esos momentos.
4. En caso contrario, encaja la imagen completa y usa el espacio vacío para un título o subtítulos.

## Qué dicen las plataformas

Comprobado el 2026-12-05, y las páginas de las plataformas cambian:

- **YouTube:** su [página de ayuda sobre Shorts](https://support.google.com/youtube/answer/15424877) dice que los vídeos subidos después de las fechas indicadas con una relación de aspecto **cuadrada o vertical**, de hasta **tres minutos**, se clasifican como Shorts. Otra [página de ayuda](https://support.google.com/youtube/answer/10059070) indica una resolución máxima de 1080p para Shorts.
- **Anuncios de TikTok:** la [especificación de anuncios in-feed de subasta](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) recomienda vertical 9:16, al menos 540 x 960 para anuncios que no sean Spark. Es una especificación publicitaria, no una norma para las publicaciones normales.
- **Instagram Reels mediante la API:** la [referencia de publicación](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) recomienda 9:16 para evitar recortes o espacios en blanco, con de 23 a 60 FPS. La subida desde la app puede seguir otros límites.

No publicamos cifras en píxeles de «zonas seguras». Los botones y los textos tapan partes de la pantalla de forma distinta según la app y el formato, así que previsualiza en un móvil real.

## Opción 1: en el navegador con Clips verticales

1. Abre [Clips verticales](/es/apps/vertical-clipper/) y elige un archivo de vídeo de tu dispositivo. No se aceptan enlaces a YouTube ni a publicaciones en redes.
2. Define **Inicio (segundos)** y **Final (segundos)** del clip. Empieza con los primeros 30 segundos; puedes tener hasta 20 clips.
3. En **Encuadre**, elige **Recortar para llenar** y ajusta la posición horizontal, la posición vertical y el zoom (hasta 4 veces), o elige **Imagen completa con fondo desenfocado**.
4. Si quieres, adjunta un archivo SRT o WebVTT. Los tiempos de las entradas cuentan desde el inicio del clip, así que usa el desfase si tu archivo está sincronizado con el vídeo completo.
5. Elige el tamaño de salida, 720 x 1280 (por defecto) o 1080 x 1920, y pulsa **Exportar este clip** o **Exportar todos**.
6. Descarga y mira cada archivo.

Antes de empezar, conviene saber que:

- la exportación es en **tiempo real**: un clip de un minuto tarda más o menos un minuto, y la pestaña debe permanecer visible;
- la posición del recorte es fija en cada clip; no sigue las caras;
- el vídeo se vuelve a codificar, así que se pierde algo de calidad;
- el resultado es MP4 o WebM según tu navegador; comprueba que tu destino lo acepte;
- el recuadro discontinuo de zona segura es una guía aproximada de la herramienta, no una especificación de ninguna plataforma, y no se exporta.

## Opción 2: con FFmpeg

Estos tres comandos se ejecutaron en FFmpeg 8.1.2 con un vídeo de prueba sintético de 1920 x 1080, y cada uno produjo un archivo de 1080 x 1920. La [documentación de filtros](https://ffmpeg.org/ffmpeg-filters.html) explica cada filtro utilizado.

**Recorte centrado:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Imagen completa con barras negras:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Imagen completa sobre una copia desenfocada:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

La imagen se tiene que volver a codificar; `-c:a copy` mantiene el [flujo de audio tal cual](https://ffmpeg.org/ffmpeg.html). Si tu formato de audio no puede ir en MP4, sustitúyelo por `-c:a aac`. Añade `-ss 60 -t 30` antes del nombre de salida para exportar 30 segundos a partir del minuto uno.

## Calcula el recorte para un sujeto descentrado

Si el orador está a la izquierda del centro, indica su posición con un número de 0 (borde izquierdo) a 1 (borde derecho). Este script con la biblioteca estándar calcula la ventana e imprime el comando. No necesita FFmpeg para ejecutarse y no abre ningún vídeo.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Guárdalo como `vertical.py` y ejecuta `python3 vertical.py`. Nuestra ejecución imprimió:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Lee las cifras como una advertencia de calidad. Un recorte desde 720p se amplía 2,67 veces y desde 1080p 1,78 veces, mientras que desde 4K se reduce. Ampliar no añade detalle. Al encajar, la imagen completa ocupa solo el 31,6 % del fotograma vertical, así que su texto queda pequeño.

## Trampas que conviene revisar

- **Los subtítulos incrustados** en la fuente pueden quedar cortados por el recorte. Parte de un máster limpio y añade los subtítulos después de reencuadrar. Consulta [cómo hacer subtítulos SRT](@guide:srt-subtitles).
- **Logotipos y rótulos** en los bordes desaparecen o quedan partidos por la mitad.
- **El movimiento rápido** puede salirse del encuadre. Mira el clip entero, no solo la miniatura.
- **El sonido** no mejora al reencuadrar. Revísalo con [nuestra guía de volumen](@guide:audio-loudness).
- **Derechos.** Reutiliza solo material y música que sean tuyos o que tengas permiso para usar.

Un buen clip también necesita un comienzo que se entienda por sí solo. Para planificar, lee [IA para creadores de YouTube](@guide:ai-for-youtube-creators), [herramientas de vídeo con IA gratuitas](@guide:free-ai-video-tools) y la [lista de verificación gratuita del flujo de trabajo de IA](@res:free-workflow). Antes de publicar cualquier cosa con voces o imágenes sintéticas, mira cómo tratamos la [divulgación de contenido de IA](@page:ai).

## Para ir más a fondo

**Por qué números pares.** El script redondea los tamaños y desplazamientos hacia abajo a valores pares, una opción segura para el formato de píxel 4:2:0, que es el habitual. Eso hace que la ventana tenga 606 píxeles en vez de los 607,5 exactos, un estiramiento muy leve al escalar a 1080 x 1920.

**Relación de aspecto del píxel (SAR).** `setsar=1` marca los píxeles como cuadrados, para que los reproductores no estiren el resultado. En nuestra prueba de recorte, la herramienta de análisis informó de una relación de visualización de 9:16.

**Cómo graba la herramienta del navegador.** Reproduce tu archivo, dibuja cada fotograma en un lienzo y graba ese lienzo con el audio mediante MediaRecorder, pidiendo 8 Mbps para 1080p y 5 Mbps para 720p. El navegador decide la codificación real.

**Sujetos en movimiento.** Ninguno de estos dos métodos sigue una cara. Dividir en clips es el sustituto manual. Para un movimiento continuo, usa un editor de vídeo con fotogramas clave.

**Límites de nuestra prueba.** Comprobamos las dimensiones de salida con material sintético. No comparamos la calidad de imagen, no probamos archivos de móvil girados ni fuentes HDR, y no subimos los resultados a ninguna plataforma.

## Preguntas frecuentes

### ¿Basta con el formato cuadrado 1:1 para Shorts?

La página de YouTube cuenta los vídeos cuadrados o verticales de hasta tres minutos. El cuadrado no llena la pantalla alta de un móvil.

### ¿Debo exportar a 720 x 1280 o a 1080 x 1920?

Usa 1080 x 1920 cuando tu fuente tenga suficiente detalle y tu dispositivo pueda grabarlo con fluidez; si no, prueba 720 x 1280.

### ¿Clips verticales sube mi vídeo?

No. Se lee, se reproduce y se graba dentro de la pestaña del navegador.

### ¿Puedo girar el vídeo 90 grados en vez de reencuadrarlo?

Eso obliga a verlo todo de lado. Gíralo solo si el material se grabó en vertical y se guardó de lado.

### ¿Puedo tener subtítulos sin escribirlos?

[Estudio de subtítulos](/es/apps/subtitle-studio/) puede crear un borrador a partir del habla en tu navegador. Léelo antes de incrustarlo.
