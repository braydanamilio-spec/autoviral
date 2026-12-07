---
id: local-llm
title: Ejecuta un modelo de IA sin internet con Ollama
description: Ejecuta IA sin conexión con Ollama: instala, descarga un modelo, apaga la nube, revisa la memoria y llama a la API local desde Python.
order: 210
category: basics
tags: Ollama|Principiantes|IA sin conexión
tagkeys: local-llm|beginners
flow: Instala Ollama>Descarga un modelo>Apaga la nube>Desconecta y prueba>Llama a la API local
glance: Dirección local=127.0.0.1:11434|Necesita internet=para las descargas|Revisar memoria=ollama ps
anchors: ejecutar IA sin internet|LLM local|Ollama|ejecutar un modelo de IA en tu ordenador
sources: Inicio rápido de Ollama|https://docs.ollama.com/quickstart;;Preguntas frecuentes de Ollama|https://docs.ollama.com/faq;;Referencia de la CLI de Ollama|https://docs.ollama.com/cli;;API de Ollama: generate|https://docs.ollama.com/api/generate;;API de Ollama: listar modelos|https://docs.ollama.com/api/tags;;API de Ollama: autenticación|https://docs.ollama.com/api/authentication;;Ollama: longitud de contexto|https://docs.ollama.com/context-length;;Ollama en GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Principiante
value: Un cliente de Python con la biblioteca estándar que rechaza los modelos remotos y mide la velocidad, más una estimación de memoria y una prueba de funcionamiento sin conexión.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para ejecutar un modelo de IA sin conexión, **instala Ollama, descarga un modelo mientras tienes internet, desactiva sus funciones en la nube y después chatea con ese modelo en tu propio ordenador**. La descarga necesita internet. Ejecutar un modelo local ya descargado no envía tus prompts a Ollama, según sus [preguntas frecuentes](https://docs.ollama.com/faq). El resto de esta página muestra los pasos, cómo demostrar que funciona sin conexión y dónde un modelo local te va a decepcionar.

¿Es nueva para ti la idea de un modelo? Lee antes [qué es un gran modelo de lenguaje](@guide:llm-explained). Explica por qué un solo archivo en disco puede responder preguntas.

## Cuándo un modelo local es la opción correcta

Un modelo local implica un compromiso. Ganas control sobre adónde va el texto. Renuncias a comodidad y, a menudo, a calidad de respuesta.

| Tu situación | Modelo local | Asistente alojado |
| --- | --- | --- |
| Sin conexión fiable | Funciona tras la configuración | No funciona |
| El texto debe quedarse en la máquina | Buen encaje, si la nube está desactivada | Necesita un acuerdo aprobado |
| Necesitas las mejores respuestas | A menudo más débil | Normalmente la mejor apuesta |
| Ordenador viejo o pequeño | Puede ir lento o no cargar | Funciona bien |
| Quieres noticias actuales | Por sí solo no sabe nada nuevo | Depende del producto |

Buenas tareas para empezar son reescribir un párrafo, resumir notas breves, redactar un mensaje de commit o explicar un fragmento de código. Son tareas cuyo resultado puedes comprobar tú. Para una comparación más amplia, mira [qué modelo de IA usar](@guide:choosing-an-ai-model).

## Instala Ollama y descarga un modelo

1. Descarga la app para macOS, Windows o Linux siguiendo el [inicio rápido](https://docs.ollama.com/quickstart). El [repositorio de GitHub](https://github.com/ollama/ollama) también enumera comandos de instalación por terminal. Lee cualquier script de instalación antes de canalizarlo a una shell.
2. Abre la app o inícialo desde tu terminal.
3. Elige un modelo en la biblioteca de Ollama. Empieza con uno pequeño.
4. Descárgalo y ejecútalo. Sustituye `MODEL_NAME` por el nombre exacto de la biblioteca.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Escribe `/bye` para salir del chat. Estos comandos te ayudan a gestionar lo que tienes:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` lista los modelos instalados. `ps` muestra los modelos cargados en memoria ahora mismo. `stop` descarga uno de la memoria y `rm` lo borra del disco. La lista completa está en la [referencia de la CLI](https://docs.ollama.com/cli).

Cada modelo tiene su propia licencia. Que Ollama sea de código abierto no decide qué puedes hacer con la salida de un modelo. Lee la licencia del modelo antes de cualquier uso laboral.

## ¿Cabrá en tu ordenador?

Una estimación aproximada necesita dos números: cuántos parámetros tiene el modelo y cuántos bits almacena cada uno. Los pesos ocupan aproximadamente `parámetros × bits ÷ 8` bytes.

Como ejemplo, toma 7000 millones de parámetros almacenados con 4 bits cada uno. Son 7.000.000.000 × 4 ÷ 8, unos 3,5 GB. Con 8 bits el mismo modelo necesita unos 7 GB. Es aritmética, no una medición. El uso real es mayor, porque el programa en ejecución y la conversación también necesitan memoria.

Usar menos bits se llama cuantización. Encoge el archivo y puede costar algo de precisión. Compara las respuestas en tus propias tareas antes de elegir.

Tras cargar un modelo, ejecuta `ollama ps` y lee la columna del procesador. Las preguntas frecuentes lo explican: todo GPU significa que el modelo está por completo en la memoria gráfica, todo CPU, que está en la memoria del sistema, y un reparto entre ambos, que usa las dos memorias. Una ejecución repartida o en CPU suele ser más lenta.

## Desactiva la nube y luego demuéstralo

Ollama también puede ejecutar modelos en la nube. Esos no son sin conexión y tu prompt sale de tu ordenador. Para usar el modo solo local, las preguntas frecuentes dan dos opciones. Define `OLLAMA_NO_CLOUD=1`, o pon esto en `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

Si el archivo ya tiene ajustes, añade la clave junto a ellos en lugar de sustituir el archivo. Reinicia Ollama después. Pierdes los modelos en la nube y la búsqueda web.

Definir una variable en una terminal no siempre llega a una app iniciada desde un menú o como servicio. Sigue las instrucciones de las preguntas frecuentes para tu sistema operativo.

Ahora comprueba la afirmación por ti mismo:

- Descarga el modelo con conexión y ejecútalo una vez.
- Cierra Ollama por completo, apaga el Wi-Fi y desconecta cualquier cable de red.
- Vuelve a iniciar Ollama y ejecuta `ollama ls`. Tu modelo debería aparecer.
- Haz una pregunta con `ollama run`. Una respuesta significa que esta configuración funciona sin red.
- Reconéctate solo después de haber comprobado cada función que piensas usar.

Local no significa secreto. Otro software de tu ordenador, las copias de seguridad y el historial de la shell pueden seguir guardando tu texto. Los hábitos de [usar la IA con seguridad](@guide:safety) y la [lista de uso seguro de la IA](@res:safety) siguen vigentes.

## Llama al modelo local desde Python

Ollama ofrece una API HTTP en tu máquina. Por defecto escucha en `127.0.0.1`, puerto `11434`. El script siguiente usa solo la biblioteca estándar. Lista los modelos locales, omite las entradas que apuntan a un host remoto, hace una pregunta e informa de la velocidad.

Guárdalo como `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Ejecútalo primero sin argumentos. Este modo usa respuestas inventadas, así que funciona sin Ollama y sin red:

```bash
python3 local_llm.py
```

Esta es la salida de nuestra ejecución:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

El 25 sale de los números falsos del script. No dice nada sobre tu hardware. Con Ollama en marcha, usa los comandos reales:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

La velocidad es `eval_count` dividido entre `eval_duration`. La [API generate](https://docs.ollama.com/api/generate) informa la duración en nanosegundos, así que el script divide por mil millones. La API transmite en streaming por defecto. El script pone `stream` en false para obtener una sola respuesta JSON. La comprobación de remotos se basa en los campos `remote_host` y `remote_model` de la [lista de modelos](https://docs.ollama.com/api/tags). Es una red de seguridad, no un sustituto del modo solo local.

## Para ir más a fondo

**Longitud de contexto.** Es cuánto texto puede considerar el modelo a la vez, contado en [tokens](@guide:tokens). La [página de longitud de contexto](https://docs.ollama.com/context-length) de Ollama dice que el valor por defecto depende de la memoria gráfica disponible y que una ventana mayor necesita más memoria. Si parece que se ignora un documento largo, esta es una causa probable. Revisa allí el valor actual, porque puede cambiar. Nuestra guía sobre [problemas de la ventana de contexto](@guide:context) explica los síntomas.

Puedes definirlo al iniciar el servidor:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Memoria tras una respuesta.** Las preguntas frecuentes dicen que un modelo permanece cargado unos minutos por defecto. El ajuste `keep_alive` lo cambia, y `ollama stop` lo descarga de inmediato.

**Quién puede llegar a la API.** La [página de autenticación](https://docs.ollama.com/api/authentication) indica que la API local no requiere autenticación. La dirección por defecto solo acepta conexiones desde tu propio ordenador. Cambiar `OLLAMA_HOST` a `0.0.0.0` la expone a tu red. No lo hagas salvo que hayas puesto un control de acceso delante.

**Espacio en disco.** Los modelos son grandes. Las preguntas frecuentes indican la carpeta por defecto de cada sistema y la variable `OLLAMA_MODELS` para moverla.

**Juzga la calidad con tus propios casos.** Escribe diez entradas reales y cómo sería una buena respuesta. Ejecútalas en dos modelos. Nuestra guía de [evaluación de LLM](@guide:llm-eval) muestra cómo hacerlo de forma justa.

## Solución de problemas

- **No hay respuesta en el puerto 11434.** Ollama no se está ejecutando. Abre la app o ejecuta `ollama serve`.
- **Modelo no encontrado.** Ejecuta `ollama ls` y copia el nombre exacto, incluida la parte tras los dos puntos.
- **Respuestas muy lentas.** Revisa `ollama ps`. Prueba un modelo más pequeño o un contexto más corto.
- **La descarga falla detrás de la red de una empresa.** Puede que necesites un proxy. Mira las preguntas frecuentes y consulta antes a tu equipo de informática.
- **Respuestas convincentes pero erróneas.** Los modelos pequeños pueden inventar datos. Comprueba lo importante en una fuente primaria.

## Cuándo esto no se aplica

Esta página trata de una persona en un ordenador. Un servidor compartido por un equipo necesita autenticación, registros, actualizaciones y un responsable. Un entorno de trabajo regulado puede prohibir software no aprobado, aunque funcione sin conexión. Solo probamos el modo sin conexión del script. No hicimos pruebas de rendimiento de modelos ni de hardware para esta página, así que no afirmamos nada sobre velocidad.

## Preguntas frecuentes

### ¿Necesito internet para usar Ollama?

Lo necesitas para descargar Ollama y los modelos. Después, los modelos locales se ejecutan en tu máquina. Pruébalo con la red desconectada, como se muestra arriba.

### ¿Necesito una tarjeta gráfica?

No. Las preguntas frecuentes describen modelos ejecutándose por completo en la CPU. Cuenta con que será más lento que en una GPU.

### ¿Necesito una cuenta o una clave de API?

No para la API local. Iniciar sesión es para los modelos en la nube y algunas funciones de publicación o descarga.

### ¿Puede un modelo local leer mis archivos?

No por sí solo. Un modelo solo ve el texto que le envías. Una herramienta o un agente que le conectes puede leer archivos, así que revisa sus permisos.

### ¿Cómo lo actualizo o lo elimino?

Las preguntas frecuentes dicen que las apps de macOS y Windows descargan las actualizaciones automáticamente, y que en Linux se vuelve a ejecutar el script de instalación. Borra modelos con `ollama rm`.
