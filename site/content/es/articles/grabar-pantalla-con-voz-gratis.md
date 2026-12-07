---
id: screen-recording
title: Cómo grabar la pantalla con tu voz gratis
seo_title: Cómo grabar la pantalla con tu voz gratis
description: Graba la pantalla con tu voz gratis y corrige los fallos habituales: sin sonido, sin audio del sistema, permiso bloqueado, saltos y formatos raros.
order: 227
category: workflows
tags: grabación de pantalla|vídeo|audio
tagkeys: video|audio
flow: Elige la fuente>Permite el micrófono>Prueba corta>Graba>Comprueba el sonido>Descarga
glance: Coste=gratis, integrado en tu sistema o navegador|Necesita=un navegador que pueda capturar la pantalla|Obligatorio=una prueba corta antes de la toma real
anchors: grabar pantalla con voz gratis|grabación de pantalla sin sonido|grabador de pantalla gratis con micrófono|grabar pantalla y audio
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Soporte de Apple: grabar la pantalla en Mac|https://support.apple.com/en-us/102618;;Soporte de Apple: permiso de pantalla y audio del sistema|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Soporte de Apple: grabar la pantalla en iPhone|https://support.apple.com/en-us/102653;;Soporte de Microsoft: Herramienta Recortes|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Ayuda de Chrome: permisos de cámara y micrófono|https://support.google.com/chrome/answer/2693767;;Matroska: ID de códecs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: manejadores|https://mp4ra.org/registered-types/handlers;;FFmpeg: documentación de ffprobe|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Principiante
value: Una lista de soluciones, síntoma por síntoma, para grabaciones de pantalla mudas o fallidas, más un script probado, solo con la biblioteca estándar, que busca una pista de audio en el archivo.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Tienes una lección que explicar o un fallo que enseñar, y pulsas grabar. Luego el vídeo se reproduce en silencio. Para grabar la pantalla con tu voz gratis en un navegador, abre el [Grabador de pantalla](/es/apps/screen-recorder/), deja marcado **Grabar micrófono**, pulsa **Empezar a grabar**, elige la pantalla, ventana o pestaña y permite el micrófono. Graba diez segundos, pulsa **Detener** y reprodúcelo antes de la toma real.

## Elige un grabador

| Dónde estás | Opción gratuita | Voz |
| --- | --- | --- |
| Navegador de escritorio | [Grabador de pantalla](/es/apps/screen-recorder/) | Casilla del micrófono, marcada por defecto |
| Mac | [Barra de Captura de Pantalla](https://support.apple.com/en-us/102618), Shift-Command-5 | Elige un micrófono en Options (Opciones) |
| Windows | [Herramienta Recortes](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), tecla Windows + Shift + R | La página de ayuda que leímos no describe los ajustes de audio, así que pruébalo |
| iPhone | [Grabación de pantalla en el Centro de control](https://support.apple.com/en-us/102653) | Mantén pulsado el botón de grabar y activa el micrófono |

Los menús cambian según la versión del sistema. Sigue la página enlazada si los tuyos se ven distintos. La herramienta web no puede capturar la pantalla en iPhone o iPad, porque esos navegadores no ofrecen captura de pantalla a las páginas web.

## Graba con la herramienta del navegador

1. Ajusta **Qué grabar** a pantalla, ventana o pestaña.
2. Deja marcado **Grabar micrófono** para tu voz.
3. **Grabar audio de la pantalla o pestaña** también está marcado. Desmárcalo si solo quieres tu voz.
4. Marca **Webcam superpuesta** si quieres tu cara en una esquina, y elige esquina, tamaño y forma.
5. Mantén la cuenta atrás de tres segundos o elige otra.
6. Pulsa **Empezar a grabar**, elige qué compartir y acepta las peticiones de permiso.
7. Pulsa **Detener**, reproduce el resultado y pulsa **Descargar**.

Si dejas de compartir con el control del propio navegador, la grabación también termina. Descarga antes de cerrar la página, porque la grabación se guarda en memoria. **Probar un ejemplo** hace una grabación corta con una animación dibujada y un tono, sin peticiones de permiso. Así sabrás si tu navegador es capaz de grabar.

## Solución: no hay voz

- Comprueba que **Grabar micrófono** estaba marcado antes de empezar. La casilla se bloquea durante la grabación.
- Comprueba el permiso del sitio en el navegador. En Chrome, la [ruta documentada](https://support.google.com/chrome/answer/2693767) es (nombres en inglés) Settings, Privacy and security, Site settings y luego Microphone.
- Comprueba que tu sistema usa el micrófono al que estás hablando. Puede que esté seleccionado otro, como un auricular conectado o el micrófono de una webcam.
- Cierra las aplicaciones de llamadas que puedan estar ocupando el dispositivo y vuelve a intentarlo.
- Si la página dice que se bloqueó el acceso, permítelo y empieza de nuevo. Si dice que no se encontró ningún micrófono, conecta uno.

La herramienta pide el micrófono con la cancelación de eco y la supresión de ruido activadas. Son peticiones al navegador, que decide qué puede aplicar.

## Solución: no hay sonido del ordenador

Tu voz y el sonido del ordenador son dos fuentes distintas. El navegador decide si puede ofrecer la segunda. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) explica que solo se incluye una pista de audio si el audio es compatible y está disponible para lo que elegiste compartir.

Así que busca en la ventana de compartir un interruptor para compartir el audio. Prueba a compartir una pestaña del navegador en lugar de toda la pantalla, si el sonido viene de una página web. Si no llega audio compartido, la herramienta muestra un aviso de que la grabación no lo incluirá. Lee ese aviso antes de hablar durante veinte minutos.

Si el navegador no puede mezclar dos fuentes, la herramienta graba solo el micrófono y lo indica. Cuando puede, mezcla ambas en una sola pista. Después no se pueden reequilibrar, así que ajusta el volumen del otro sonido lo bastante bajo para que tu voz se entienda.

## Solución: no arranca

| Síntoma | Causa probable | Qué probar |
| --- | --- | --- |
| Mensaje «Se canceló o bloqueó el compartir pantalla» | Cerraste la ventana de compartir, o el sistema lo bloquea | Empieza de nuevo; revisa el permiso del sistema |
| No hay nada que elegir en un Mac | El navegador no tiene permiso de pantalla | Menú Apple, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) (nombres en inglés) |
| Botón de empezar en gris | Al navegador le falta una función necesaria | Lee el aviso encima de los controles; prueba otro navegador actualizado |
| Se rechaza la webcam superpuesta | Grabación de canvas o cámara no disponible | Desmarca la superposición y graba solo la pantalla |
| «No se encontró cámara ni micrófono» | Falta el dispositivo | Conéctalo o desmarca esa opción |

Compartir la pantalla exige un clic para empezar y tienes que conceder el permiso cada vez. Así está diseñada la interfaz del navegador, no es un fallo.

## Solución: el vídeo va a saltos o es raro

Con la webcam superpuesta, la herramienta dibuja ambas imágenes en un canvas unas 30 veces por segundo. Una pestaña oculta o minimizada puede perder fotogramas, así que haz una prueba corta con tus ventanas reales. Sin superposición no hay paso por canvas. Con superposición, la imagen combinada también se limita a 1920 píxeles en su lado más largo.

El archivo puede ser WebM o MP4. La herramienta prueba los formatos en un orden fijo, WebM primero, y se queda con el primero que el navegador declare compatible. Una [respuesta de compatibilidad no es una garantía](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) de que la grabación vaya a funcionar. Algunos reproductores no pueden avanzar ni retroceder en un archivo recién grabado. Si un editor lo rechaza, convertirlo o [comprimir el vídeo](@guide:compress-video) puede ayudar; conserva el original.

## Comprueba si el archivo tiene pista de audio

El silencio tiene dos significados distintos. El archivo puede no tener ninguna pista de audio, o puede tener una pista que no grabó nada. Este script, solo con la biblioteca estándar, busca marcadores de pista en archivos WebM y MP4. Usa los [ID de códecs de Matroska](https://www.matroska.org/technical/codec_specs.html) y los [códigos de manejador de MP4](https://mp4ra.org/registered-types/handlers) `vide` y `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Guárdalo como `tracks.py` y ejecuta `python3 tracks.py`. Cuando ejecutamos este bloque, imprimió:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Para tu propio archivo, sustituye todo desde el comentario de la muestra hacia abajo por `print(report(open("recording.webm", "rb").read()))`. Lee el archivo entero en memoria. Es una búsqueda rápida de marcadores, no un analizador completo, así que puede pasar por alto otros códecs o coincidir con bytes por casualidad. Para una respuesta exhaustiva, [ffprobe con `-show_streams`](https://ffmpeg.org/ffprobe.html) lista cada flujo.

Si no hay pista de audio, la fuente nunca se capturó: vuelve al permiso y a las casillas. Una pista que está en silencio apunta a un micrófono equivocado o silenciado.

## Antes de la toma real

Cierra las notificaciones y todo lo privado. Una grabación de pantalla completa captura lo que aparezca, así que mejor una sola ventana o pestaña. No muestres contraseñas ni claves. Avisa a las personas si se va a grabar su voz o su cara. Nuestra [Política de Privacidad](@page:privacy) cubre este sitio, y la [lista de uso seguro de la IA](@res:safety) ayuda si después envías el archivo a un servicio de IA.

Después puede que quieras [igualar el volumen](@guide:audio-loudness), [reducir el ruido de fondo](@guide:denoise-audio) o [convertir la grabación en texto](@guide:transcribe-audio). Para publicar, mira [IA para creadores de YouTube](@guide:ai-for-youtube-creators) y la [lista del flujo de trabajo gratuito](@res:free-workflow).

## Para ir más a fondo

**Por qué el cronómetro sigue corriendo.** La herramienta mueve su cronómetro y el dibujo de la superposición desde un proceso en segundo plano, porque los temporizadores de las páginas se ralentizan en pestañas ocultas. Esto ayuda, pero no promete la tasa de fotogramas completa.

**Memoria.** La grabadora recoge datos cada segundo y construye un único archivo al final. Las tomas largas necesitan más memoria. Graba por partes cualquier cosa importante.

**Qué se recuerda.** La herramienta guarda en tu dispositivo tus casillas y opciones de menú. No guarda allí la grabación.

## Preguntas frecuentes

### ¿Se sube mi grabación de pantalla?

No. Permanece en la memoria de la página hasta que la descargas.

### ¿Puedo grabar solo mi voz?

Sí. Ajusta **Qué grabar** a solo micrófono.

### ¿Puedo pausar?

Sí, si la grabadora del navegador lo admite. Usa **Pausar** y luego **Reanudar**.

### ¿Puedo grabar la pantalla de un teléfono con esta página?

No en iPhone o iPad, y muchos otros navegadores móviles tampoco ofrecen captura de pantalla. Usa la grabadora del propio teléfono.
