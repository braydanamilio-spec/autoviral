---
id: audio-loudness
title: Volumen del audio en vídeo (LUFS) y cómo normalizarlo gratis
seo_title: Normalizar el volumen de un vídeo (LUFS) gratis
description: Qué significa LUFS, qué objetivos están realmente publicados y cómo medir y normalizar gratis el sonido de tu vídeo con FFmpeg o Audacity.
order: 212
category: workflows
tags: LUFS|audio|vídeo
tagkeys: loudness|audio|video
flow: Mide>Elige un objetivo>Revisa los picos>Normaliza>Mide otra vez
glance: Coste=herramientas gratis|Unidad=LUFS (integrado)|Ojo con=pico real y frecuencia de muestreo
anchors: normalizar el volumen del audio|qué es LUFS|ffmpeg loudnorm dos pasadas|vídeo con volumen muy bajo
sources: Recomendación ITU-R BS.1770|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: requisitos de audio|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: normalización de volumen|https://support.spotify.com/us/artists/article/loudness-normalization/;;Filtros de FFmpeg: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Manual de Audacity: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;Ayuda de YouTube: codificación de subida recomendada|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Principiante
value: Un medidor de sonoridad y planificador de ganancia probado con la biblioteca estándar, más una ejecución de FFmpeg en dos pasadas que medimos, incluidos los casos en que cambia de modo o de frecuencia de muestreo sin avisar.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify dice que reproduce las pistas a [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/); Apple recomienda a los podcasters mantenerse en [unos -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). Para normalizar gratis tu propio vídeo: mide su sonoridad integrada, elige el objetivo que tu destino publica de verdad, ejecuta dos veces el filtro `loudnorm` de FFmpeg (o Loudness Normalization en Audacity), deja la imagen intacta y mide de nuevo el resultado.

## LUFS en palabras sencillas

LUFS significa «unidades de sonoridad relativas a la escala completa». Es un número que indica lo fuerte que **suena** un programa entero, no lo alta que es su forma de onda. En archivos normales todos los valores son negativos, y cuanto más cerca de cero, más fuerte: -14 suena más fuerte que -23. LKFS es la misma unidad con otro nombre.

La medición está definida en [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770); la versión marcada como en vigor cuando lo comprobamos era la BS.1770-5. En resumen, la señal se filtra para parecerse a cómo oímos, se promedia en bloques cortos y se ignoran los bloques muy silenciosos para que las pausas no arrastren la cifra hacia abajo.

Hay tres cifras fáciles de confundir:

- **Sonoridad integrada (LUFS):** todo el archivo en un solo valor. A esto se refieren los objetivos.
- **Pico real (dBTP):** el nivel más alto de la forma de onda reconstruida, incluido lo que ocurre entre muestras.
- **Pico de muestra (dBFS):** la muestra almacenada más alta. Puede ser inferior al pico real.

## ¿Qué objetivo deberías usar?

Usa la cifra que publique el lugar que recibe el archivo. Estas son las que pudimos confirmar en páginas oficiales el 2026-12-05:

| Publicado por | Se aplica a | Sonoridad | Pico |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Programas de radiodifusión | -23,0 LUFS | -1 dBTP en producción |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Audio de pódcast | en torno a -16 LKFS, ±1 dB | no superior a -1 dB FS de pico real |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Másters musicales y reproducción | -14 LUFS | por debajo de -1 dB de pico real; -2 si es más fuerte que -14 |

**¿Y YouTube, TikTok o Reels?** No damos ninguna cifra. La [página de codificación de subida de YouTube](https://support.google.com/youtube/answer/1722171) que consultamos enumera códec de audio, canales, frecuencia de muestreo y tasa de bits, pero ningún objetivo de sonoridad. Las cifras que repiten los blogs para estas plataformas no son algo que podamos verificar. Si un cliente o una plataforma te da un objetivo por escrito, úsalo. Si nadie lo hace, elige un valor, úsalo en todos tus vídeos y escúchalos junto a vídeos que te resulten cómodos. Eso es un estilo propio, no una norma.

## Mide antes de cambiar nada

La vía más rápida no requiere instalar nada. Nuestro [Revisor de vídeo](/es/apps/video-checker/) lee un archivo de vídeo o audio en tu navegador, sin subirlo, y muestra la sonoridad integrada y el pico de muestra. Conoce sus límites:

- solo mide; no modifica tu archivo;
- la casilla del objetivo empieza en -14 como referencia habitual, no como norma, así que escribe el tuyo;
- informa del **pico de muestra**, no del pico real;
- mide audio solo hasta 15 minutos y 500 MB, después de que el navegador lo remuestree a 48 kHz.

Con FFmpeg instalado, esto imprime las cifras necesarias para el paso siguiente y no escribe ningún archivo:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Aquí -16 es solo un objetivo de ejemplo. Sustitúyelo por el tuyo. Al final del log obtienes `input_i`, `input_tp`, `input_lra`, `input_thresh` y `target_offset`.

## Normaliza con FFmpeg en dos pasadas

La [documentación de loudnorm](https://ffmpeg.org/ffmpeg-filters.html) describe el uso en una y en dos pasadas. Para un archivo terminado, usa dos: devuélvele los valores medidos.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Usa **tus** cifras medidas, no estas. `-c:v copy` [copia el flujo de vídeo](https://ffmpeg.org/ffmpeg.html) sin recodificarlo, así que solo se procesa el sonido. `TP=-1.5` deja un poco más de margen que -1; ese margen es decisión nuestra. Si escribes esto en zsh con variables de shell, pon `${VAR}` dentro de las comillas, porque `$VAR:l` tiene allí un significado especial.

### Qué pasó cuando lo ejecutamos

Creamos un vídeo de prueba de 40 segundos con un tono sintético de 997 Hz que cambia de nivel cada 10 segundos, y usamos FFmpeg 8.1.2. Este comando lo genera, para que puedas repetir la prueba:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

Es un tono, no voz, así que toma los resultados como una demostración de comportamiento. Medimos cada archivo con el comando de medición anterior (`input_i` e `input_tp`) y ejecutamos la segunda pasada una vez por objetivo, cambiando solo `I=`. Otra versión de FFmpeg puede dar cifras ligeramente distintas.

| Ejecución | Modo indicado | Sonoridad medida de nuevo | Pico real medido de nuevo |
| --- | --- | --- | --- |
| Antes | ninguno | -21,57 LUFS | -17,88 dBTP |
| Objetivo -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Objetivo -5 (extremo a propósito) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Dos lecciones. Primera, lee la línea «Normalization Type». La documentación dice que el modo lineal necesita los cuatro valores medidos, un rango de sonoridad objetivo no inferior al del origen y una ganancia que no empuje el pico real por encima de tu límite; en caso contrario vuelve al modo **dinámico**, que cambia el nivel a lo largo del tiempo. Segunda, el modo dinámico no dio exactamente en el objetivo extremo: la salida midió -5,24 LUFS para un objetivo de -5, con el pico real en el límite de -1,5. Mide siempre el archivo de salida.

También ejecutamos una sola pasada a -16 sin `-ar 48000`: el audio de salida quedó a **96.000 Hz**. La documentación explica que el modo dinámico sobremuestrea a 192 kHz para detectar picos reales y te pide que fijes explícitamente la frecuencia de salida.

## Normaliza con Audacity como alternativa

Si prefieres botones y trabajas con un archivo de audio, el [manual de Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) lo sitúa en **Effect > Volume and Compression > Loudness Normalization**. Elige la sonoridad percibida y escribe tu objetivo; el valor por defecto es -23 LUFS. Fíjate en su opción «dual mono»: viene activada y cambia cómo se mide una pista mono, así que otro medidor puede diferir en unos 3 LU. No ejecutamos Audacity para esta guía; este párrafo sigue el manual. Vuelve a poner el audio exportado en tu vídeo con tu editor.

## Comprueba la aritmética con Python

Este script solo necesita la biblioteca estándar, sin FFmpeg. Implementa la medición a 48 kHz y luego pregunta: si simplemente subo el volumen hasta el objetivo, ¿siguen cabiendo los picos?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Guárdalo como `loudness.py` y ejecuta `python3 loudness.py`. Nuestra ejecución imprimió:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

Las dos señales suenan igual de fuerte, pero una no se puede subir sin más: un solo clic ya está cerca de la escala completa. La ganancia es una resta (objetivo menos medido) y todos los picos se mueven la misma cantidad. Cuando no cabe, tienes que reparar el clic, limitar los picos o aceptar un objetivo más bajo.

Para medir tu propio archivo, exporta un WAV de 48 kHz y 16 bits (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`) y llama a `lufs(read_wav("a.wav"))`. Con el archivo de prueba anterior, este script dio -21,44 LUFS y el filtro `ebur128` de FFmpeg indicó -21,4 para el original AAC. Un archivo en silencio hace que `lufs` devuelva `None`. Python puro es lento con archivos largos.

## Arregla los problemas que la normalización no puede resolver

- **La música tapa la voz.** Un único valor de ganancia mueve ambas a la vez. Baja primero la música en tu editor.
- **Una persona habla mucho más bajo.** Ajusta esa parte o pista antes de normalizar el conjunto.
- **El ruido también sube.** Subir una grabación baja sube su siseo en la misma cantidad.
- **Grabación saturada.** La distorsión que ya está en el archivo se queda ahí.

## Dónde encajan nuestras otras herramientas

[Estudio de guion a vídeo](/es/apps/script-to-video-studio/) nivela por **RMS** la locución de IA que genera (objetivo -16 dBFS, pico mantenido en -1 dBFS o por debajo). RMS no es LUFS, así que mide el vídeo exportado si tienes un requisito de sonoridad. [Clips verticales](/es/apps/vertical-clipper/) no tiene control de volumen; ajusta primero el nivel del original y después consulta cómo convertir un vídeo horizontal en vertical.

Para el resto del flujo, lee [herramientas de IA para vídeo gratis](@guide:free-ai-video-tools), [IA para creadores de YouTube](@guide:ai-for-youtube-creators), [cómo hacer subtítulos SRT](@guide:srt-subtitles) y nuestra [lista de flujo de IA gratis](@res:free-workflow). Si tu vídeo incluye voces de IA, consulta [nuestra divulgación de contenido de IA](@page:ai) para ver cómo etiquetamos las nuestras.

## Para ir más a fondo

**Compuerta (gating).** El medidor usa bloques de 400 ms con un 75 % de solapamiento. Se descartan los bloques iguales o inferiores a -70 LKFS y después los que quedan más de 10 LU por debajo del promedio restante. Por eso la última comprobación del script, que añade silencio, apenas mueve el resultado.

**Canales.** La misma señal mono en dos canales mide unos 3 LU más que en uno. Decide cuál estás midiendo antes de comparar herramientas.

**Rango de sonoridad.** LRA describe cuánto varía la sonoridad. En nuestra prueba, un tono constante con un LRA medido de 0,00 se quedó en modo dinámico incluso con un objetivo de -16, con todos los valores medidos y `linear=true`. Lo creamos con `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Si te pasa, no des por hecho el modo lineal: lee el resumen.

**La normalización al reproducir no es tu normalización.** Spotify indica que aplica ganancia durante la reproducción y que puede limitar cuánto sube una pista silenciosa por falta de margen (headroom). Otros servicios pueden comportarse de otra forma, y no afirmamos nada sobre los que no hemos comprobado.

**Límites del script.** Maneja uno o dos canales, solo coeficientes de 48 kHz, solo pico de muestra, y no se ha certificado con señales de prueba oficiales más allá de las aserciones mostradas.

## Preguntas frecuentes

### ¿Más fuerte es siempre mejor?

No. Si un servicio baja los archivos fuertes, la sonoridad extra no aporta nada y una limitación intensa puede costarte calidad.

### ¿Es lo mismo la normalización de picos?

No. Escala según el pico más alto. Dos archivos con picos iguales pueden sonar con una sonoridad muy distinta.

### ¿Normalizar reduce la calidad del vídeo?

Con `-c:v copy` el vídeo no se recodifica. En nuestro comando el audio sí se recodifica a AAC, así que guarda una copia del original.

### ¿Puedo hacerlo en un teléfono?

Puedes medir con Revisor de vídeo en un navegador móvil si puede decodificar tu archivo. La vía de FFmpeg descrita arriba es para ordenador.

### ¿Por qué dos medidores no coinciden?

Comprueba qué archivo leyó cada uno, pico real frente a pico de muestra, el remuestreo y el tratamiento del mono.
