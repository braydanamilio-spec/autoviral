---
id: claude-code
title: Claude Code para principiantes: guía de la primera sesión
description: Qué es Claude Code, cómo instalarlo y empezar, los comandos y hábitos que más importan y cómo mantener la seguridad mientras edita tus archivos.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
value: Un camino de instalación verificado, una plantilla de CLAUDE.md y reglas de permiso de permitir y denegar con su orden de precedencia.
verified: 2026-12-06
updated: 2026-12-10
sources: Claude Code quickstart|https://code.claude.com/docs/en/quickstart;;How Claude remembers your project (CLAUDE.md)|https://code.claude.com/docs/en/memory;;Configure permissions|https://code.claude.com/docs/en/permissions;;Claude Code commands reference|https://code.claude.com/docs/en/commands
seo_title: Claude Code para principiantes: guía de la 1.ª sesión
format: mini-project
opening: generic-you-situation
---

Tienes una terminal abierta y una carpeta de código que entiendes a medias. Has oído que un asistente de programación puede leer el proyecto, cambiar archivos y ejecutar las pruebas por ti, y quieres probarlo sin arriesgar tu trabajo. Este miniproyecto está pensado para ese momento. En unos 45 minutos instalarás Claude Code, le pedirás que te explique un proyecto, añadirás un cambio pequeño con su prueba y revisarás el resultado tú mismo. Las funciones y los comandos cambian con frecuencia, así que la documentación oficial manda y esta página es solo un mapa.

**Qué vas a construir:** un cambio pequeño y probado en un repositorio Git de usar y tirar, más un CLAUDE.md corto y dos reglas de permisos.

**Tiempo:** de 30 a 60 minutos. **Necesitas:** una terminal (macOS, Linux o Windows con una configuración compatible), Git y una cuenta que incluya Claude Code. Según la [guía de inicio rápido](https://code.claude.com/docs/en/quickstart), eso significa una suscripción de Claude (Pro, Max, Ultra, Team o Enterprise), una cuenta de Claude Console o un proveedor de nube compatible. Los planes y los límites cambian, así que revisa la página vigente.

## El proyecto, hito a hito

### Hito 0: prepara un terreno seguro (5 min)

Usa un proyecto pequeño que no te importe romper: una copia de un proyecto personal o una carpeta nueva con una función y una prueba. Ponlo bajo Git y haz un commit, para que cada cambio sea fácil de revisar y de deshacer.

```
git status          # debe decir: nothing to commit, working tree clean
git switch -c prueba-claude
```

**Resultado esperado:** un árbol de trabajo limpio en una rama nueva. Si `git status` muestra cambios, haz commit o `git stash` antes de seguir.

### Hito 1: instala y arranca (10 min)

A fecha de 2026-12-06, la [guía de inicio rápido](https://code.claude.com/docs/en/quickstart) recomienda un instalador nativo para macOS, Linux y WSL (`curl -fsSL https://claude.ai/install.sh | bash`), además de variantes con Homebrew, WinGet y Windows. Los comandos cambian: confírmalos en esa página antes de copiarlos. Ojo, `curl | bash` ejecuta un script remoto; léelo antes si tu política lo exige.

```
claude --version
cd ruta/a/tu-proyecto
claude
```

**Resultado esperado:** se imprime un número de versión y la primera ejecución te guía para iniciar sesión; después aparece un prompt donde escribes peticiones en lenguaje normal.

### Hito 2: recorrido de solo lectura (5 min)

Pregunta: «Dame una visión general de este proyecto: qué hace, cómo está organizado y cómo se ejecuta.» Compruebas si entiende tu código y ves cómo lee los archivos. No debería cambiar nada en disco.

**Resultado esperado:** un resumen en lenguaje claro. Confirma con `git status` que el árbol sigue limpio.

### Hito 3: crea el CLAUDE.md (5 min)

Ejecuta `/init`. Analiza el proyecto y escribe un **CLAUDE.md** con comandos de compilación y pruebas, convenciones y carpetas importantes. Ábrelo y borra lo que esté mal o sea vago. La [documentación de memoria](https://code.claude.com/docs/en/memory) de Anthropic explica que se trata como contexto, no como una norma obligatoria, y recomienda que cada archivo no pase de unas 200 líneas. Una forma de partida (marcadores entre corchetes):

```markdown
# Notas del proyecto
## Comandos
- Pruebas: [tu comando de pruebas]
- Lint: [tu comando de lint]
## Reglas
- No editar nunca [carpeta generada]/
- Preguntar antes de añadir dependencias
```

**Resultado esperado:** un CLAUDE.md corto en la raíz con un comando que de verdad ejecuta tus pruebas.

### Hito 4: un cambio pequeño, con plan (10 min)

Elige algo de bajo riesgo: «Añade una prueba unitaria para la función que interpreta fechas.» Empieza pidiendo un plan: «Propón un plan con los archivos que cambiarías. No edites nada todavía.» Tu terminal puede ofrecer un modo de planificación en el que Claude propone y espera tu aprobación; con `Shift+Tab` se recorren los modos de permisos, según la guía de inicio rápido. Después aprueba.

Un buen prompt tiene cuatro partes: el objetivo y el síntoma («El inicio de sesión falla con un error 500 cuando el correo lleva un signo +»), cómo verificarlo («Ejecuta las pruebas de `tests/auth`»), los límites («Toca solo archivos de `src/billing`») y los nombres de archivo relevantes. Más en nuestra [guía de prompts](@guide:prompts).

En cada solicitud de permiso, lee lo que pide. Puedes aprobar una vez, aprobar para la sesión o rechazar y explicar qué quieres. Extrema el cuidado con los comandos que borran, instalan paquetes, cambian la configuración del sistema o usan la red.

**Resultado esperado:** un plan que entendiste y después un diff pequeño que toca solo los archivos previstos.

### Hito 5: verifica tú mismo (5 min)

```
git diff
[tu comando de pruebas]
```

Lee el diff. Ejecuta las pruebas tú, en vez de fiarte de un «las pruebas pasan». Pídele que te explique lo que no entiendas. Si algo está mal, di con precisión qué.

**Resultado esperado:** las pruebas pasan en tu propia terminal y puedes explicar cada línea cambiada. Entonces haz `git commit` en tu rama de prueba.

### Hito 6: fija dos reglas (5 min)

La [documentación de permisos](https://code.claude.com/docs/en/permissions) describe reglas allow, ask y deny, evaluadas en el orden deny, ask, allow, de modo que una regla deny siempre gana. Un ejemplo basado en la sintaxis de la propia documentación (la ubicación del archivo y las claves pueden cambiar, así que consúltala):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Pon el `*` después del subcomando: la documentación advierte de que `Bash(git * main)` también coincide con opciones de git que no pretendías permitir.

**Resultado esperado:** los comandos rutinarios dejan de pedir confirmación, mientras que el push y la lectura de `.env` siguen bloqueados.

## Un ejercicio con respuesta comprobable: detecta un arreglo que solo pasa los ejemplos

¿Todavía no tienes un proyecto para probar? Usa este. Una función que reparte una cantidad (un número entero) entre varias personas pierde el resto: 100 entre 3 da tres partes de 33. Guarda `split_v1` en un archivo, haz commit y pide a Claude Code:

```
split_v1 debe devolver una parte por persona, las partes deben sumar la cantidad original y pueden diferir como máximo en 1.
Escribe pruebas para muchos totales y muchos tamaños de grupo, no una por ejemplo. Modifica solo este archivo.
```

Ejecutamos el código de abajo. Las tres versiones están escritas a mano, **no son salida de Claude**: la original, un «arreglo» que solo parchea el ejemplo y uno correcto.

```python
def split_v1(total, people):            # original, con error
    return [round(total / people)] * people

def split_v2(total, people):            # «arreglo» que solo pasa el ejemplo
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # arreglo correcto
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 ejemplos:", "pasa" if examples else "falla", "| casos erróneos:", bad, "/", 501 * 12)
```

```
v1 | 2 ejemplos: falla | casos erróneos: 4452 / 6012
v2 | 2 ejemplos: pasa | casos erróneos: 4451 / 6012
v3 | 2 ejemplos: pasa | casos erróneos: 0 / 6012
```

La lección está en la línea `v2`: pasa los dos ejemplos y aun así falla con muchísimas entradas. Si solo das ejemplos y luego preguntas si las pruebas pasan, no puedes distinguir `v2` de `v3`. Indica las **propiedades** (el total no cambia, las partes difieren como máximo en 1), pega la función que escriba Claude en lugar de `split_v3` y ejecútalo tú mismo.

## No funcionó: arreglos rápidos

- **`claude` no se encuentra tras instalar.** Abre una terminal nueva para que se actualice el PATH y vuelve a comprobar `claude --version` con la guía de inicio rápido.
- **Edita más archivos de los que pediste.** Rechaza, repite el límite («toca solo `src/billing`») y pide un plan primero.
- **Dice que las pruebas pasan, pero a ti te fallan.** Fíate de tu terminal. Pega el fallo y pide una corrección.
- **Las respuestas se desvían en una sesión larga.** Usa `/clear` para una tarea nueva o `/compact` para resumir una larga, siguiendo los hábitos de la [ventana de contexto](@guide:context).
- **Los avisos no paran.** Resiste una regla amplia como `Bash(git *)`: permite todos los subcomandos de git.

## Para ir más a fondo: memoria, coste y límites

Claude Code trabaja dentro de una ventana de contexto que las sesiones largas llenan de contenido de archivos y salida de comandos, y el uso se cuenta en [tokens](@guide:tokens) contra tu plan o tu factura de API. Mantén el CLAUDE.md conciso, porque se carga con frecuencia; los sistemas detrás de estas herramientas se apoyan en el [prompt caching](@guide:caching) para que el contexto repetido salga asequible. La documentación indica que cada sesión empieza con una ventana de contexto nueva, así que las reglas duraderas van en el CLAUDE.md y no en el chat. Claude Code es un [agente de IA](@guide:agents) especializado en software; para un recorrido completo del CLAUDE.md mira CLAUDE.md para tu proyecto y, para conectar herramientas, la [guía de MCP](@guide:mcp).

**Hábitos de seguridad:** no guardes secretos en archivos que la herramienta pueda leer; usa variables de entorno y listas de exclusión. Desconfía del contenido no fiable, como incidencias o páginas web, que puede incluir texto que intente dirigir a la herramienta. Haz los experimentos arriesgados en una rama.

**Cuándo esto no se aplica:** Si no usas terminal, Claude Code también existe en la aplicación de escritorio, en la web y en integraciones con IDE, donde los pasos difieren. Si tu equipo usa configuración gestionada, las reglas de tu administrador pueden prevalecer sobre las tuyas. Trata su resultado como el trabajo de un compañero junior muy rápido: útil, a menudo acertado, siempre digno de revisión.

Descarga la [hoja de referencia gratuita](@res:claude-code) que aparece más abajo para tener lo esencial junto a tu terminal.

## Ideas clave

- Trabaja en una rama de Git, empieza en solo lectura, ejecuta `/init` y haz un único cambio pequeño.
- Pide un plan antes de las ediciones y lee cada solicitud de permiso.
- Verifica con tu propio `git diff` y tu propia ejecución de pruebas.
- Las reglas deny ganan; evita patrones allow amplios solo para silenciar avisos.
- Mantén las sesiones centradas: `/clear` entre tareas y `/compact` para las largas.

## Fuentes

**Última verificación: 2026-12-06.**

- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart)
- [How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configure permissions](https://code.claude.com/docs/en/permissions)
- [Claude Code commands reference](https://code.claude.com/docs/en/commands)

## Preguntas frecuentes

### ¿Necesito saber programar para usar Claude Code?

Tener nociones básicas ayuda mucho, porque debes juzgar si los cambios son correctos y seguros. Los principiantes pueden usarlo para aprender pidiendo explicaciones, pero deben mantener los cambios pequeños y revisados.

### ¿Claude Code es gratis?

El acceso depende de los planes y de los precios de la API vigentes de Anthropic, que cambian. Consulta el sitio oficial para saber qué está incluido y cuáles son los límites de uso.

### ¿Puede Claude Code estropear mi proyecto?

Puede cometer errores como cualquier herramienta. El control de versiones, las solicitudes de permiso y la ejecución de pruebas son tu protección. Haz un commit antes de los cambios grandes para poder revertir.

### ¿Qué es CLAUDE.md?

Un archivo de texto plano en tu proyecto que reúne instrucciones y notas para Claude Code, como la forma de ejecutar las pruebas y qué convenciones seguir. Puedes editarlo como cualquier documento.

### ¿En qué se diferencia de un chatbot que escribe código?

Un chatbot te entrega texto para copiar. Claude Code opera dentro de tu proyecto: lee archivos, hace ediciones, ejecuta comandos y comprueba los resultados en un ciclo, pidiendo permiso por el camino.
