---
id: ai-crawlers
title: Bloquear rastreadores de IA sin salir de la búsqueda con IA
description: Qué bots de IA entrenan y cuáles buscan, un robots.txt para copiar y una comprobación en Python: la biblioteca estándar varía según la versión.
order: 201
category: workflows
tags: robots.txt|rastreadores de IA|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Elige tu objetivo>Busca los nombres de los bots>Escribe robots.txt>Ejecuta la comprobación>Lee los registros del servidor
glance: Entrenamiento=GPTBot, ClaudeBot|Búsqueda=OAI-SearchBot, Claude-SearchBot|No es=una barrera de seguridad
anchors: bloquear rastreadores de IA|robots.txt para bots de IA|bloquear GPTBot|qué es llms.txt
sources: OpenAI: resumen de sus rastreadores|https://developers.openai.com/api/docs/bots;;Anthropic: rastreo web y cómo bloquearlo|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: rastreadores comunes|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: rastreadores|https://docs.perplexity.ai/guides/bots;;RFC 9309: Protocolo de exclusión de robots|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: funciones de IA y tu sitio web|https://developers.google.com/search/docs/appearance/ai-features;;La propuesta llms.txt|https://llmstxt.org/
related: safety, mcp, tokens
level: Beginner
value: Un robots.txt que separa los bots de entrenamiento de los de búsqueda, un comparador RFC 9309 ejecutable y la medición de que Python 3.9.6 y 3.15.2 leen el mismo archivo de forma distinta.
format: mini-project
opening: question
date: 2026-12-10
publish_at: 2026-12-10T11:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

¿Cómo evitas que tus textos acaben en los datos de entrenamiento de la IA sin dejar de aparecer citado cuando alguien pregunta a ChatGPT o Claude? Respuesta corta: en `robots.txt`, **bloquea los bots de entrenamiento** (`GPTBot`, `ClaudeBot`, el token `Google-Extended`) y **deja en paz a los bots de búsqueda** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Coloca este archivo en la raíz de tu dominio:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Cambia `/private/` y la dirección del sitemap por las tuyas. Si prefieres un formulario, usa nuestro [generador de robots.txt y llms.txt](/es/apps/llms-txt-robots-generator/).

## Qué hace cada bot

Esta tabla resume la documentación de cada empresa, leída el 5 de diciembre de 2026. Los nombres y las políticas cambian, así que abre la fuente antes de editar un archivo en producción.

| Nombre en robots.txt | Empresa | Finalidad documentada | Nota |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Contenido que puede usarse para entrenamiento | Se configura aparte del bot de búsqueda |
| `OAI-SearchBot` | OpenAI | Mostrar páginas en la búsqueda de ChatGPT | Si lo excluyes, sales de las respuestas de búsqueda; pueden quedar enlaces de navegación |
| `ChatGPT-User` | OpenAI | Descargas que pide un usuario | robots.txt "puede no aplicarse" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Contenido que puede contribuir al entrenamiento | Admite `Crawl-delay` |
| `Claude-SearchBot` | Anthropic | Mejorar los resultados de búsqueda | Bloquearlo puede reducir la visibilidad |
| `Claude-User` | Anthropic | Descargar páginas para responder a un usuario | Bloquearlo impide esa recuperación |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Entrenamiento de futuros modelos Gemini y [grounding en productos Gemini](https://developers.google.com/crawling/docs/google-extended); sin efecto en la Búsqueda de Google | No tiene un user agent HTTP propio; bloquearlo puede eliminarte como fuente allí |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Resultados de búsqueda de Perplexity | Declaran que no se usa para entrenar modelos fundacionales |
| `Perplexity-User` | Perplexity | Descargas que pide un usuario | Declaran que por lo general ignora robots.txt |

Las filas de peticiones iniciadas por el usuario muestran el límite: robots.txt no garantiza que ninguna máquina lea jamás una página.

## Tres cosas que robots.txt no puede hacer

- **No es seguridad.** El [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) dice que estas reglas no son una forma de autorización de acceso. El material privado va detrás de un inicio de sesión.
- **No elimina páginas de Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) indica que una URL bloqueada aún puede indexarse si otros la enlazan. Para eso usa `noindex` o una contraseña.
- **No recupera datos ya recogidos.** Anthropic describe el bloqueo de `ClaudeBot` como una señal para excluir material **futuro** de los conjuntos de entrenamiento.

## La trampa del orden de las reglas

El RFC 9309 dice que gana la **regla coincidente más larga**, y que cuando un `Allow` y un `Disallow` son equivalentes se debería usar `Allow`. Mucha gente da por hecho que gana la primera línea.

Pasamos un mismo archivo por `urllib.robotparser`, de la [biblioteca estándar de Python](https://docs.python.org/3/library/urllib.robotparser.html). En él, `Disallow: /private/` va antes que `Allow: /private/press/`:

| Python | ¿Puede un bot de búsqueda leer `/private/press/a`? |
| --- | --- |
| 3.9.6 | No (gana la regla anterior) |
| 3.15.2 | Sí (coincidencia más larga) |

Solo probamos estas dos versiones, en macOS. La lección práctica: no te fíes de un verificador hasta saber cómo compara las reglas. Para ir seguro con ambas lecturas, pon la línea `Allow` específica **antes** del `Disallow` amplio.

## Comprueba tu archivo en cinco minutos

El script siguiente solo usa la biblioteca estándar. Sustituye `ROBOTS` por tu archivo y ejecuta `python3 check_robots.py`. La columna `rfc` es un comparador breve que escribimos a partir del RFC 9309 (suficiente para `*` y `$`). La columna `stdlib` es lo que responda tu Python.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

Qué mirar con el archivo de ejemplo (tus valores dependen de tus reglas): `GPTBot` debe ser `False` en todas las rutas y `OAI-SearchBot` debe ser `True` en `/guide/`. Si las dos columnas difieren, tu archivo depende de quién lo lea, así que reordena las líneas.

Un error fácil: cuando un bot tiene su propio grupo, usa **solo** ese grupo y no suma las reglas de `*`. En el ejemplo, `GPTBot` está bloqueado en todas partes, así que no se pierde nada. Si creas un grupo solo para añadir `Crawl-delay`, copia dentro tus líneas `Disallow`.

## ¿Necesitas llms.txt?

[llms.txt](https://llmstxt.org/) es una **propuesta** publicada en septiembre de 2024: un archivo Markdown, normalmente en la raíz del sitio, con un título H1 obligatorio y después un resumen y listas de enlaces opcionales. No bloquea nada.

Para la Búsqueda de Google, la [documentación oficial](https://developers.google.com/search/docs/appearance/ai-features) dice que estos archivos no se usan y que ni ayudan ni perjudican el posicionamiento. Trátalo como un extra para las herramientas que decidan leerlo, no como un truco de SEO.

## Para ir más a fondo

Tras publicar, abre `https://example.com/robots.txt` (con tu dominio) y confirma que el servidor devuelve el texto correcto. Según el RFC 9309, los rastreadores no deberían usar una copia en caché durante más de 24 horas salvo que el archivo sea inaccesible, y OpenAI señala que los cambios en búsqueda tardan unas 24 horas.

Después lee los registros del servidor. Una cadena user-agent se puede falsificar, así que si filtras en el firewall, compara la dirección IP con las listas que publica cada empresa (OpenAI y Perplexity lo hacen). Anthropic advierte que el bloqueo por IP quizá no preserve tu exclusión de forma fiable.

Lecturas relacionadas: [usar la IA con seguridad](@guide:safety), [qué son los tokens](@guide:tokens), [qué es MCP](@guide:mcp), ajustes de privacidad de la IA y [alucinaciones de la IA](@guide:hallucination).

→ [¿Necesitas un agente de IA? Un árbol de decisión](@guide:agents)

## Preguntas frecuentes

### ¿Bloquear GPTBot me quita tráfico de ChatGPT?

OpenAI documenta `GPTBot` y `OAI-SearchBot` como ajustes independientes. Bloquear el primero y permitir el segundo es una configuración válida.

### ¿Bloquear Google-Extended perjudica mi posición en Google?

Google describe `Google-Extended` como un token de control, separado de `Googlebot`, que sirve a la Búsqueda. No bloquees `Googlebot` si quieres seguir en Google.

### ¿Y si quiero bloquear todos los bots de IA?

La tabla solo cubre OpenAI, Anthropic, Google y Perplexity. Añade esos nombres a un grupo con `Disallow: /`, más los que encuentres en tus registros; robots.txt no puede garantizar que se bloqueen todos los bots de IA. Renuncias a las citas en la búsqueda con IA, y las descargas iniciadas por usuarios pueden seguir ocurriendo.

### ¿Cada cuánto debo revisar el archivo?

Cada pocos meses. Las empresas pueden añadir nombres de bots, y un nombre que no listaste cae en el grupo `*`.
