---
id: denoise-audio
title: Cómo quitar gratis el ruido de fondo de una grabación
seo_title: Quitar el ruido de fondo de una grabación gratis
description: Quita siseo, zumbido y ruido de sala gratis con Audacity o FFmpeg, mide qué ha cambiado y aprende qué ruidos no se pueden eliminar limpiamente.
order: 217
category: workflows
tags: reducción de ruido|audio|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Conserva el original>Identifica el ruido>Toma una muestra>Reduce con suavidad>Escucha>Exporta
glance: Coste=gratis|Herramientas=Audacity o FFmpeg|Vigila=voz acuosa o hueca
anchors: quitar ruido de fondo de un audio|reducción de ruido gratis|ffmpeg afftdn|perfil de ruido en audacity
sources: Filtros de FFmpeg: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy (copia de flujos)|https://ffmpeg.org/ffmpeg.html;;Manual de Audacity: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: restricción noiseSuppression|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Principiante
value: Una tabla de síntomas, una ejecución medida de afftdn que muestra por qué importa el suelo de ruido y un medidor del suelo de ruido con la biblioteca estándar.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

La reducción de ruido baja un sonido no deseado que está **detrás** del que sí quieres; no es lo mismo que reparar una voz distorsionada, saturada o lejos del micrófono. Para quitar gratis un ruido constante: en Audacity, selecciona un tramo que contenga solo ruido, toma su perfil y aplica Noise Reduction a toda la pista; o ejecuta el filtro `afftdn` de FFmpeg. Empieza con suavidad, escucha y conserva el original.

## Primero identifica el ruido

| Qué oyes | Tipo | Qué probar | Resultado realista |
| --- | --- | --- | --- |
| Siseo o ventilador constante | Estable, de banda ancha | Noise Reduction de Audacity o `afftdn` | A menudo claramente mejor |
| Retumbo grave, golpes en la mesa a través del soporte | Baja frecuencia | Filtro paso alto | Ayuda con el retumbo por debajo de la voz |
| Zumbido de red eléctrica o un pitido | Tonos estrechos | Primero un filtro de muesca | Depende de los armónicos |
| Tráfico, gente, teclado, chasquidos | Cambiante | Editar a mano o volver a grabar | Mal con métodos de perfil |
| Sala con eco | Reverberación | Acercarse y amortiguar la sala | La reducción de ruido no es la herramienta |
| Distorsión con crujidos | Saturación (clipping) | Bajar el nivel de entrada y volver a grabar | No es un problema de ruido |

El [manual de Audacity](https://manual.audacityteam.org/man/noise_reduction.html) dice que su efecto no es adecuado para chasquidos, golpes secos ni ruido irregular como el tráfico o el público. También avisa de que los resultados pueden decepcionar cuando el ruido es fuerte o variable, o cuando la voz no es mucho más fuerte que el ruido.

## Ruta 1: Audacity

Siguiendo el manual (no ejecutamos Audacity para esta guía):

1. Abre una copia de tu grabación.
2. Selecciona una parte con **solo ruido**, por ejemplo una pausa antes de hablar. El manual pide al menos 2048 muestras; cuanto más larga, mejor.
3. Abre **Effect > Noise Removal and Repair > Noise Reduction** y pulsa **Get Noise Profile**.
4. Selecciona el audio que quieres limpiar y vuelve a abrir el efecto.
5. Ajusta, pulsa **Preview** y luego aplica.
6. Exporta como un archivo nuevo.

El manual enumera tres controles: reducción de ruido en dB, sensibilidad y suavizado de frecuencias. Aconseja usar los valores más bajos que den un resultado aceptable. La opción **Residue** reproduce lo que se eliminaría. Si oyes palabras ahí, estás cortando la voz.

## Ruta 2: FFmpeg

Para una grabación o un archivo de vídeo:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` deja la imagen intacta, ya que la [copia de flujos](https://ffmpeg.org/ffmpeg.html) no la descodifica ni la codifica. Para un archivo de audio, usa `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

La [documentación de filtros](https://ffmpeg.org/ffmpeg-filters.html) da estos datos para `afftdn`:

- `nr`: cantidad de reducción en dB; por defecto 12, de 0,01 a 97.
- `nf`: suelo de ruido estimado; por defecto -50, de -80 a -20.
- `tn`: sigue un suelo de ruido cambiante; desactivado por defecto.
- `om`: modo de salida; `om=n` entrega solo el ruido eliminado, útil como comprobación de escucha.

El filtro `highpass` elimina el contenido por debajo de una frecuencia de corte. Su valor documentado por defecto es 3000 Hz, que arruinaría la voz, así que define siempre `f` tú mismo. Los 80 Hz que usamos aquí son nuestro valor de partida prudente; escucha con atención las voces graves.

FFmpeg también tiene `anlmdn`, para ruido de banda ancha mediante medias no locales, y `arnndn`, un eliminador de ruido de voz con red neuronal. `arnndn` necesita un archivo de modelo que debes aportar tú; usa solo uno de una fuente en la que confíes. No probamos ninguno de los dos.

## Qué pasó cuando lo ejecutamos

Creamos un archivo sintético con FFmpeg 8.1.2: dos segundos de ruido blanco solo y luego un tono de 300 Hz con el mismo ruido. El tono hace de sustituto de una voz; no es habla. Guarda esto como `n.sh` en una carpeta vacía y ejecuta `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

Nuestra ejecución imprimió:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

Los valores son niveles RMS en dBFS; cuanto más negativo, más silencioso.

| Ajuste | La parte solo con ruido bajó | La parte con tono cambió |
| --- | --- | --- |
| Paso alto a 80 Hz | casi nada | casi nada |
| `afftdn`, suelo por defecto | alrededor de 1 dB | casi nada |
| `nf=-40`, `nr=12` | alrededor de 9 dB | menos de 0,1 dB |
| `nf=-40`, `nr=24` | alrededor de 12 dB | menos de 0,1 dB |

La lección: con el suelo por defecto de -50, el filtro hizo muy poco, porque nuestro ruido estaba cerca de -39. Decirle dónde está el suelo importó más que cualquier otra cosa. Además, duplicar `nr` no duplicó el beneficio. Un tono puro es mucho más fácil de conservar que una voz, así que esto no dice nada sobre lo natural que sonará el habla.

## Mide tu propio suelo de ruido

Este script con la biblioteca estándar busca el medio segundo más silencioso y el más fuerte de un archivo WAV de 16 bits y sugiere un `nf` de partida.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

Ejecuta `python3 floor.py`. Genera su propia señal de prueba e imprimió:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Para tu grabación, conviértela con `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav` y luego ejecuta:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

Supone que tu archivo tiene al menos medio segundo sin habla. Si no es así, el «suelo» es en realidad habla en voz baja y la sugerencia sale demasiado alta. Un archivo con silencio digital dará un suelo irrealmente bajo. Toma el número como una primera estimación.

## Escucha como un crítico

Usa auriculares y compara los mismos diez segundos antes y después. Señales de que te has pasado:

- la voz suena acuosa o metálica;
- desaparecen los finales de palabra o las consonantes suaves;
- el fondo sube y baja entre palabras como si bombeara;
- el silencio es tan muerto que los cortes se notan.

Si oyes esto, baja la reducción. Un poco de siseo constante suele ser más fácil de escuchar que una voz dañada. Esa es nuestra preferencia editorial.

## Evítalo la próxima vez

Acerca el micrófono a la boca, apaga los ventiladores cuando sea seguro, cierra las ventanas, añade muebles blandos y graba unos segundos de ambiente de la sala al principio. Cuando grabas con micrófono en nuestro [Grabador de pantalla](/es/apps/screen-recorder/), este pide al navegador cancelación de eco y supresión de ruido. Son peticiones: [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) explica que un simple `true` es una preferencia y que la compatibilidad es limitada. No limpia archivos que ya tienes, y ninguna de nuestras herramientas de navegador lo hace.

## Dónde encaja la reducción de ruido en el orden de trabajo

Limpia primero el ruido y ajusta después el nivel, porque subir el volumen de una grabación sube también su ruido. Consulta [cómo normalizar el volumen](@guide:audio-loudness). Luego [haz los subtítulos](@guide:srt-subtitles) y, solo al final, [comprime el vídeo](@guide:compress-video). Para llamadas, mira [notas de reuniones con IA](@guide:ai-meeting-notes); para el conjunto de herramientas, [herramientas de vídeo con IA gratis](@guide:free-ai-video-tools) y la [lista de verificación gratuita del flujo de trabajo](@res:free-workflow). [Revisor de vídeo](/es/apps/video-checker/) puede medir el volumen percibido del resultado, aunque no mide el ruido.

## Para ir más a fondo

**Por qué ayuda una muestra de ruido.** Los métodos de perfil estiman cómo es el ruido en las distintas frecuencias y luego atenúan las partes que se le parecen. Cuando la voz y el ruido comparten frecuencias, atenuar uno afecta al otro.

**Muestrear dentro de FFmpeg.** `afftdn` tiene un comando `sample_noise` para empezar y parar el aprendizaje de un perfil a partir de la entrada; la documentación lo muestra con `asendcmd`. Aquí no lo usamos.

**Estéreo.** Si cada canal tiene un ruido distinto, revisa los dos. El script solo lee el primero.

## Preguntas frecuentes

### ¿Se puede eliminar el ruido por completo?

Normalmente no sin dañar el sonido que quieres conservar. Aspira a que no moleste.

### ¿Debo quitar el ruido antes de transcribir?

Prueba las dos formas y compara el texto. No hemos medido si ayuda.

### ¿Puedo quitar la música que suena detrás de una voz?

Eso es separación de fuentes, una tarea distinta de los métodos de aquí.

### ¿Esto reduce la calidad del vídeo?

No con `-c:v copy`. El audio sí se vuelve a codificar, así que conserva el original.

### ¿Es seguro subir grabaciones a un limpiador en línea?

Comprueba quién las procesa y qué conserva, y pide el consentimiento de las personas grabadas. Las dos rutas anteriores se ejecutan en tu ordenador.
