---
id: compress-video
title: Cómo comprimir un vídeo gratis sin pérdida visible de calidad
seo_title: Comprimir un vídeo sin pérdida visible de calidad
description: Reduce un vídeo gratis con FFmpeg: elige la calidad, prueba una muestra corta, compara a ojo y con SSIM y conserva siempre el archivo original.
order: 216
category: workflows
tags: compresión|FFmpeg|vídeo
tagkeys: compression|ffmpeg|video
flow: Conserva el original>Prueba una muestra>Elige la calidad>Codifica>Compara>Comparte
glance: Coste=gratis|Herramienta=FFmpeg con libx264|Regla=juzga con tus propios ojos
anchors: comprimir vídeo sin perder calidad|reducir el tamaño de un vídeo gratis|ffmpeg crf|hacer un vídeo más pequeño
sources: FFmpeg: streamcopy (copia de flujos)|https://ffmpeg.org/ffmpeg.html;;Códecs de FFmpeg: opciones de libx264|https://ffmpeg.org/ffmpeg-codecs.html;;Formatos de FFmpeg: faststart en mov/mp4|https://ffmpeg.org/ffmpeg-formats.html;;Filtros de FFmpeg: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;Ayuda de YouTube: codificación recomendada para subidas|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Principiante
value: Una prueba reproducible que muestra cómo el grano cambia el tamaño del archivo y el SSIM con el mismo CRF, más un script con la biblioteca estándar para ajustarse a un límite de tamaño.
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Esta es la respuesta corta: conserva el original, vuelve a codificar la imagen con un ajuste de calidad constante (CRF), copia el sonido y luego mira el resultado. Un número CRF más alto da un archivo más pequeño y menor calidad. Ninguna recodificación con pérdida es matemáticamente sin pérdida, así que el objetivo honesto es una pérdida que no puedas ver al tamaño al que realmente vas a verlo. El valor 20 que aparece aquí es nuestro punto de partida para una prueba, no una respuesta universal.

## Antes de comprimir: ¿hace falta?

La compresión siempre sacrifica algo. Revisa esto primero:

- **Recorta lo que no necesitas.** Quitar un comienzo largo y silencioso ahorra espacio sin tocar el resto.
- **Comprueba la resolución.** [Revisor de vídeo](/es/apps/video-checker/) muestra la resolución y la duración en tu navegador, sin subir el archivo.
- **Pregunta qué acepta el destino.** Puede que una plataforma vuelva a codificar tu subida de todos modos, así que enviarle un archivo muy pequeño puede suponer dos rondas de pérdida.
- **¿Solo cambias el contenedor?** Usa la copia de flujos. La [documentación de FFmpeg](https://ffmpeg.org/ffmpeg.html) dice que copia los paquetes sin descodificarlos ni codificarlos, así que no hay pérdida de calidad y también hay poco o ningún ahorro de tamaño.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Esto falla si el contenedor de destino no admite el códec de tu archivo. No tenemos ningún compresor de vídeo entre nuestras herramientas de navegador: el [Compresor de imágenes](/es/apps/image-compressor/) es solo para fotos. Para vídeo, esta guía usa FFmpeg en un ordenador.

## Tres formas de hacer un archivo más pequeño

| Método | Qué controlas | Útil cuando | Punto débil |
| --- | --- | --- | --- |
| Calidad constante (CRF) | El nivel de calidad | Quieres que se vea bien | El tamaño final no se sabe de antemano |
| Tasa de bits objetivo | El tamaño aproximado | Hay un límite estricto de subida | Las escenas difíciles pueden verse peor |
| Menor resolución | El número de píxeles | El público usa pantallas pequeñas | Sufren el detalle fino y el texto pequeño |

La [documentación de códecs de FFmpeg](https://ffmpeg.org/ffmpeg-codecs.html) describe `crf` como el ajuste de calidad en el modo de calidad constante, y `preset` y `tune` como el ajuste preestablecido de codificación y el de afinado. Un preset más lento dedica más tiempo de cálculo a comprimir. No des por hecho cuánto ahorra con tu material: prueba dos presets con la misma muestra.

## El comando, opción por opción

- `-c:v libx264` codifica en H.264, una opción ampliamente compatible. La [página de subida de YouTube](https://support.google.com/youtube/answer/1722171) recomienda H.264 en MP4 con croma 4:2:0 y la misma frecuencia de fotogramas que la grabación.
- `-crf 20` fija el nivel de calidad.
- `-preset slow` cambia tiempo por eficiencia.
- `-pix_fmt yuv420p` produce vídeo 4:2:0.
- `-c:a copy` deja el audio exactamente como estaba. Si MP4 no admite tu códec de audio, usa `-c:a aac -b:a 192k`.
- `-movflags +faststart` mueve el índice al principio del archivo después de codificar, como describe la [documentación de formatos](https://ffmpeg.org/ffmpeg-formats.html). La página de YouTube también lo pide.

No añadas `-r` para cambiar la frecuencia de fotogramas salvo que quieras hacerlo.

## Prueba primero con una muestra corta

Codificar un vídeo largo para descubrir que se ve mal es una pérdida de tiempo. Corta un fragmento de 20 segundos con el material más difícil: movimiento rápido, zonas oscuras, grano, follaje, confeti o texto pequeño.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Repite con varios números, por ejemplo 18, 23 y 28. Luego míralos a pantalla completa, a velocidad normal, en la pantalla que usa tu público. Detén cada uno en el mismo fotograma. Quédate con el número más alto cuyo resultado no puedas distinguir del original.

## Qué pasó cuando lo ejecutamos

Creamos dos vídeos sintéticos de 4 segundos a 720p con FFmpeg 8.1.2: una carta de ajuste limpia y la misma carta con grano aleatorio añadido. Guarda esto como `c.sh` en una carpeta vacía y ejecuta `bash c.sh`. Sobrescribe `clean.mp4`, `grainy.mp4` y `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

Nuestra ejecución imprimió:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Los tamaños están en bytes. SSIM compara la salida con su fuente; 1 significa idénticos según esa medida. Tus cifras pueden variar con otra compilación u otro equipo.

Hay tres cosas que sacar de aquí. Primera, el mismo CRF dio tamaños muy distintos: a 18, el archivo con grano era unas diez veces mayor que el limpio. Segunda, el archivo con grano se redujo bruscamente entre 18 y 23, y su SSIM cayó mucho en ese mismo paso: gran parte de lo que se descartó era grano. Tercera, es material artificial con ruido artificial. Muestra un comportamiento, no las cifras que obtendrás tú.

SSIM es un número para cribar, no un veredicto. No sabe qué le importa a tu público. FFmpeg también tiene un [filtro libvmaf](https://ffmpeg.org/ffmpeg-filters.html) para la medida VMAF, si tu compilación lo incluye; aquí no lo usamos.

## Cuando hay un límite estricto de tamaño

Si un formulario o un chat rechaza todo lo que supere cierto tamaño, calcula hacia atrás: el tamaño dividido por la duración da la tasa de bits total. Resta el audio y lo que queda es para el vídeo. Este script usa solo la biblioteca estándar.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Ejecuta `python3 budget.py`. Nuestra salida:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

Los 100 MB son solo un ejemplo; usa el límite real y comprueba si cuenta un megabyte como 1.000.000 o como 1.048.576 bytes. El script deja un margen del 3 % para la sobrecarga del contenedor, que es una suposición nuestra. A medida que bajan los bits por píxel, espera daños visibles y plantéate una resolución menor.

Después codifica en dos pasadas, sustituyendo 2458 por tu cifra (sintaxis de macOS y Linux; en Windows escribe `NUL` en lugar de `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Comprueba después el tamaño real; el codificador apunta a una media y no la garantiza.

Para reducir también la resolución, añade `-vf "scale=-2:720"` a las dos pasadas. El `-2` mantiene la relación de aspecto con una anchura par.

## Errores habituales

- Recomprimir una y otra vez una exportación ya comprimida. Vuelve al original.
- Sobrescribir el archivo fuente.
- Ejecutar estos comandos con material HDR sin comprobarlo. Escriben vídeo de 8 bits y no hacen mapeo de tonos de HDR a SDR, así que los colores pueden verse mal. Prueba antes una muestra.
- Juzgar en una vista previa del tamaño de un móvil cuando el público usa un televisor.
- Subir la tasa de bits de una fuente mala y esperar que vuelva el detalle.
- Comprimir antes de editar. Edita primero y comprime al final.

Si el problema es el sonido, comprimir no lo arreglará. Consulta [cómo quitar el ruido de fondo](@guide:denoise-audio) y [cómo normalizar el volumen](@guide:audio-loudness). Para el encuadre, mira [de vídeo horizontal a vertical](@guide:vertical-video), y para los subtítulos, [cómo hacer subtítulos SRT](@guide:srt-subtitles). Nuestra guía de [herramientas de vídeo con IA gratis](@guide:free-ai-video-tools), la de [IA para creadores de YouTube](@guide:ai-for-youtube-creators) y la [lista de verificación gratuita del flujo de trabajo](@res:free-workflow) cubren el resto del proceso.

## Para ir más a fondo

**Por qué el grano sale caro.** Un codificador de vídeo ahorra espacio reutilizando lo que se parece entre fotogramas y dentro de ellos. El grano aleatorio cambia en cada fotograma, así que hay poco que reutilizar. Quitar el ruido antes de codificar produce archivos más pequeños, pero cambia la imagen, y esa es una decisión creativa.

**Comparar con justicia.** Ejecuta SSIM solo con archivos de la misma resolución y con los fotogramas alineados. Si redujiste la salida, vuelve a escalarla antes de comparar y di que lo has hecho.

**Códecs más nuevos.** Tu FFmpeg puede incluir codificadores H.265 o AV1. Sus números CRF no son intercambiables con los de H.264, y conviene confirmar la reproducción en los dispositivos de destino. Aquí no los probamos.

**Límites de la prueba.** Cuatro segundos, contenido sintético, un preset y una sola máquina. No hicimos ninguna prueba de visionado formal.

## Preguntas frecuentes

### ¿Se puede comprimir un vídeo sin ninguna pérdida?

Rara vez con un ahorro útil. La copia de flujos no pierde nada, pero apenas cambia el tamaño. La recodificación con pérdida ahorra espacio y pierde algo.

### ¿Qué CRF debo usar?

El número más alto que siga pareciéndote igual en tu propia muestra. El material varía demasiado para una sola respuesta.

### ¿Por qué mi archivo se hizo más grande?

Probablemente la fuente ya estaba más comprimida de lo que pide tu ajuste. Quédate con la fuente o prueba un CRF más alto.

### ¿`-c:a copy` afecta a la calidad?

No. Los paquetes de audio pasan sin cambios.

### ¿Sirve un compresor gratuito en línea?

Puede que sí, pero subes tu archivo a terceros. Lee antes sus condiciones de privacidad. FFmpeg funciona en tu propio ordenador.
