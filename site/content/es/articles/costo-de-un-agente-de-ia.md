---
id: agent-cost
title: Coste de un agente de IA: por qué crece y cómo estimarlo
description: Una fórmula y un script en Python que ponen precio a una ejecución de agente según sus pasos, con tarifas de la API de Claude y con o sin caché.
order: 202
category: agents-tools
tags: agente de IA|coste de API|prompt caching
tagkeys: ai-agent|cost|prompt-caching
flow: Cuenta los tokens fijos>Cuenta los tokens por paso>Elige el número de pasos>Calcula con y sin caché>Pon límites
glance: Causa de fondo=el historial se reenvía en cada paso|20 pasos=595.000 tokens de entrada (supuesto)|Primera solución=limitar los pasos
anchors: coste de un agente de IA|cuánto cuesta ejecutar un agente de IA|calculadora de costes de la API de Claude|ahorro con prompt caching
sources: Precios de la API de Claude|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: uso de herramientas|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: recuento de tokens|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Intermedio
value: Un modelo de costes ejecutable según el número de pasos, una tabla para tres modelos Claude con y sin caché y las palancas ordenadas por efecto.
format: experiment
opening: number-from-a-source
date: 2026-12-07
publish_at: 2026-12-07T11:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5 cuesta 2 USD por millón de tokens de entrada y 10 USD por millón de tokens de salida ([página de precios](https://platform.claude.com/docs/en/about-claude/pricing), consultada el 2026-12-06). Suena barato. Sin embargo, una ejecución de agente de 20 pasos con los supuestos de abajo lee **595.000 tokens de entrada** y cuesta cerca de **1,29 USD** sin caché, o **0,29 USD** con ella. Con cien ejecuciones al día, la diferencia ronda los 100 USD.

Es un cálculo a partir de supuestos declarados, no una factura real. Abajo tienes la fórmula para poner tus propias cifras. Para un formulario rápido, usa la [calculadora de costes de agentes](/es/apps/agent-cost-estimator/).

## Por qué la factura crece más rápido que los pasos

La API no recuerda por ti. En cada paso, un [agente](@guide:agents) reenvía el prompt del sistema, las definiciones de herramientas y todas las llamadas y resultados anteriores. El paso 20 paga por todo lo de los 19 previos.

Sea `S` la parte fija, `H` lo que cada paso añade al historial y `n` el número de pasos. Tokens de entrada totales:

```text
n × S + H × n × (n − 1) / 2
```

El segundo término crece con el cuadrado. Con `S` = 6000 y `H` = 2500: 5 pasos leen 55.000 tokens, 20 pasos leen 595.000 y 40 pasos leen 2.190.000. Duplicar los pasos de 20 a 40 multiplica la entrada por unas 3,7 veces.

## Los supuestos

| Supuesto | Valor | De dónde sale tu cifra real |
| --- | --- | --- |
| Prompt del sistema y herramientas | 6000 tokens | [Recuento de tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting) antes de enviar |
| Resultado de herramienta por paso | 2000 tokens | Recuento de tokens, o el aumento de la entrada total entre pasos menos la salida anterior |
| Salida por paso | 500 tokens | El campo `usage` |
| Caché | Escrituras de 5 minutos, cada paso dentro de 5 minutos | Campos de lectura y escritura de caché en `usage` |

Las definiciones de herramientas también son tokens de entrada. La página de precios menciona además un prompt del sistema para el uso de herramientas que añade la API, por ejemplo 286 tokens en Sonnet 5.5 con `auto`. Lo contamos dentro de los 6000.

## Precios usados aquí

USD por millón de tokens, según la [página de precios de Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) el 2026-12-06:

| Modelo | Entrada | Escritura de caché de 5 minutos | Lectura de caché | Salida |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompts de hasta 100.000 tokens) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Las lecturas de caché cuestan 0,05 veces el precio de entrada en Sonnet 5.5 y Opus 5.5, y 0,1 veces en Haiku 5.5, según la página de precios. Haiku 5.5 tiene un tramo superior para prompts de más de 100.000 tokens (0,50 USD de entrada, 2,50 USD de salida). Una ejecución larga de agente puede superarlo con facilidad.

## Haz los números

Guarda como `agent_cost.py`, edita `SYSTEM`, `PER_STEP`, `OUT` y los pasos en el bucle `(5, 20, 40)`, y ejecuta `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Nuestra salida, en USD por ejecución:

| Modelo | 5 pasos | 20 pasos | 40 pasos |
| --- | --- | --- | --- |
| Haiku 5.5, sin caché / con caché | 0,0067 / 0,0036 | 0,0645 / 0,0171 | más de 100.000 tokens, otro tramo |
| Sonnet 5.5, sin caché / con caché | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, sin caché / con caché | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

En Sonnet 5.5 con 40 pasos, la caché sale casi 7 veces más barata. Con 5 pasos es solo unas 2 veces, porque hay poco que releer.

## Palancas, por orden

1. **Limita los pasos.** Pon `max_steps` en tu bucle. Detiene a un agente atascado.
2. **Activa la [prompt caching](@guide:caching).** Mantén intacto el inicio del prompt: una marca de hora al principio de las instrucciones basta para romperla. Consulta en la [documentación](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) la longitud mínima y la duración.
3. **Recorta los resultados de herramientas.** Devuelve las 20 líneas relevantes, no el archivo entero. `H` está en el término al cuadrado.
4. **Resume el historial antiguo** cuando se llene la [ventana de contexto](@guide:context), y asume que la caché se vuelve a escribir después.
5. **Ajusta el modelo a la tarea.** La clasificación o la extracción pueden ir a un modelo más barato, una vez que hayas medido la calidad. Mira [cómo elegir modelo](@guide:choosing-an-ai-model).

Comprobación rápida de la palanca 3 con la fórmula: bajar los resultados de herramientas de 2000 a 500 tokens en 20 pasos reduce la entrada de 595.000 a 310.000, casi la mitad.

## Mide antes de fiarte

Cada respuesta de la API tiene un campo `usage`. Registra por ejecución: pasos, tokens de entrada, escrituras de caché, lecturas de caché y tokens de salida. Si las lecturas de caché son cero a partir del segundo paso, la caché no está funcionando.

Compara la estimación con los registros tras 20 a 50 ejecuciones reales. La dispersión importa más que la media: unas pocas ejecuciones de 60 pasos pueden ser la mayor parte de la factura.

## Para ir más a fondo

El modelo deja cosas fuera: las escrituras de caché de 1 hora cuestan más y las herramientas del lado del servidor añaden tarifas (la página de precios indica la búsqueda web a 10 USD por 1000 búsquedas, más tokens). También están los reintentos tras errores y los [tokens de razonamiento](https://platform.claude.com/docs/en/build-with-claude/thinking), activos por defecto en estos tres modelos y facturados como salida (los 500 tokens de salida por paso deben incluirlos). Si el intervalo entre pasos supera la vida de la caché, pagas por escribirla otra vez.

Lecturas relacionadas: [qué son los tokens](@guide:tokens), [si necesitas un agente](@guide:agents) y la [calculadora de prompt caching](/es/apps/prompt-caching-calculator/).

## Preguntas frecuentes

### ¿Los agentes dentro de una app de suscripción cuestan igual?

No. Este artículo calcula la API de pago por token. Los planes de suscripción tienen sus propios límites y reglas.

### ¿Qué pesa más, la entrada o la salida?

La salida cuesta 5 veces más por token en los modelos de arriba, pero un agente de varios pasos lee muchísimo. En la ejecución de Sonnet de 20 pasos sin caché, la entrada son 1,19 USD y la salida 0,10 USD.

### ¿La caché empeora las respuestas?

La caché reutiliza texto del prompt ya procesado y no cambia lo que envías. El trabajo consiste en mantener idéntico el prefijo.

### ¿Cómo evito una factura sorpresa?

Fija límites de pasos y tokens en el código, pon un límite de gasto en la consola de la API y activa una alerta cuando una ejecución supere el umbral que elijas.
