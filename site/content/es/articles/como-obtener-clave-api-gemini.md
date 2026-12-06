---
id: get-api-key
title: Cómo obtener una clave de API de Gemini, o de Claude, con seguridad
seo_title: Cómo obtener una clave de API de Gemini (y de Claude)
description: Cómo obtener una clave de API en Google AI Studio o en la consola de Claude: pasos oficiales, facturación, datos, límites y primeras comprobaciones.
order: 239
category: workflows
tags: claves de API|seguridad de IA|Gemini API
tagkeys: api-keys|ai-security
flow: Elige proveedor>Lee las condiciones>Crea la clave>Restríngela>Define la variable
glance: Dónde=solo la consola oficial|Plan de chat de Claude=se factura aparte de la API|Primera regla=nunca pegues la clave en un chat
anchors: cómo obtener una clave de API de Gemini|clave de API de Gemini|clave de API de Claude|crear una clave de API
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Principiante
value: Los pasos de creación de ambos proveedores, lado a lado, con las decisiones que tomar antes y justo después de crear la clave.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T11:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Así se obtiene una clave de API de Gemini: **inicia sesión en Google AI Studio, abre su [página de claves de API](https://aistudio.google.com/apikey), crea una clave, restríngela y guárdala fuera de tu código**. Para Claude, inicia sesión en la Claude Console, abre la página de claves de API, elige Create key, define su caducidad y alcance, y cópiala enseguida porque solo se muestra una vez. Las secciones siguientes explican qué decidir por el camino para que la clave no te dé sorpresas después.

Los nombres de los botones y las pantallas cambian. Cuando esta página y la del proveedor no coincidan, haz caso al proveedor.

## Decide si de verdad necesitas una clave

Una clave permite que un programa llame a un modelo. La necesitas para ejecutar tu propio script o para conectar una herramienta que la pida. No la necesitas para conversar en una aplicación o en un sitio web. Si la idea es nueva para ti, lee primero [qué es una API](@guide:what-is-api). Si solo quieres probar Gemini en el chat, la [guía de Gemini para principiantes](@guide:gemini-beginner-guide) es un comienzo más fácil.

| Pregunta | API de Gemini | API de Claude |
| --- | --- | --- |
| Dónde se crean las claves | Google AI Studio | Claude Console |
| Variable que leen las herramientas | `GEMINI_API_KEY` o `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Facturación | Hay un nivel gratuito; el de pago requiere facturación | Aparte de los planes de chat de Claude |
| Limitar una clave | Restringirla a la API de Gemini y por origen | Caducidad y alcance de espacio de trabajo |

## Comprueba esto antes de hacer clic

- **Edad y condiciones.** Las [condiciones de la API de Gemini](https://aistudio.google.com/docs/terms) de Google exigen que los usuarios tengan 18 años o más. Lee las condiciones vigentes del proveedor que elijas.
- **Qué pasa con tus prompts.** En los servicios de Gemini no pagados, Google dice que usa los prompts y las respuestas para mejorar sus productos, que revisores humanos pueden leerlos y que no deberías enviar información sensible, confidencial ni personal. Los servicios de pago se tratan de otra forma, y las condiciones tienen sus propias reglas para usuarios del EEE, Suiza y el Reino Unido. Las condiciones también dicen que solo pueden usarse servicios de pago cuando pongas una aplicación o un cliente de API a disposición de usuarios de esos lugares.
- **Quién paga.** El [centro de ayuda de Claude](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) indica que el uso de la API se factura aparte de los planes de chat de pago. Algunos planes pueden incluir crédito de API, así que comprueba qué dice el tuyo.
- **De quién es la cuenta.** Una cuenta del trabajo o de un centro de estudios puede bloquear la creación de claves o exigir aprobación. Pregunta antes, en lugar de usar una clave personal para datos del trabajo.

## Obtén una clave de API de Gemini

1. Ve a Google AI Studio escribiendo la dirección o usando un marcador, e inicia sesión.
2. Abre la página de claves de API. Según la [guía oficial de claves](https://aistudio.google.com/docs/api-key), allí es donde se crean. Si ya tienes un proyecto de Google Cloud, quizá tengas que importarlo primero a AI Studio.
3. Crea una clave y elige o confirma el proyecto. Si la pantalla lo permite, ponle un nombre que diga para qué sirve.
4. Copia la clave en un gestor de contraseñas o de secretos. No la dejes en una aplicación de notas, un borrador de correo o un chat contigo mismo.
5. Revisa sus restricciones.

La guía de Google dice que las claves nuevas creadas en AI Studio son «auth keys», vinculadas a una cuenta de servicio y limitadas por defecto a la API de Gemini. También dice que las claves antiguas sin restricciones se rechazan. Si reutilizas una clave vieja y las llamadas fallan, mira esto antes que nada. Para una clave sin restricciones, la guía muestra cómo restringirla solo a la API de Gemini. Además puedes limitar qué direcciones IP o aplicaciones pueden usar una clave, desde la página de credenciales de Google Cloud.

Sobre el coste, [la página de facturación](https://aistudio.google.com/docs/billing) dice que las cuentas nuevas empiezan en un nivel gratuito con ciertos modelos y límites. Pasar al nivel de pago implica vincular una cuenta de facturación, y cuando se consultó, la página describía un prepago mínimo de 5 dólares estadounidenses o su equivalente. También describe topes de gasto y dice que los cargos pueden superar el tope de un proyecto porque los datos de facturación llegan con retraso. Un tope es un freno con retardo, no un muro.

## Obtén una clave de API de Claude

1. Inicia sesión en la [Claude Console](https://platform.claude.com/) o crea allí una cuenta.
2. Abre la página de claves de API.
3. Elige **Create key**. Los [pasos oficiales](https://platform.claude.com/docs/en/get-api-key) señalan que el cuadro de diálogo puede ofrecer primero otras formas de conectarse.
4. Pon nombre a la clave y luego elige cuánto dura, con qué identidad actúa y qué espacio de trabajo cubre.
5. Cópiala de inmediato. La consola muestra la clave completa una sola vez. Si la pierdes, crea una nueva.

La caducidad no se puede cambiar después de crearla, según la [referencia de claves](https://platform.claude.com/docs/en/manage-claude/api-keys). Para un experimento de fin de semana, elige una corta. Para algo que se ejecuta sin supervisión, decide quién la rotará antes de elegir que no caduque. La misma referencia recomienda una clave personal para una herramienta que solo usas tú y una clave de cuenta de servicio para trabajo compartido o desatendido.

Si el botón Create key no aparece o está desactivado, puede que tu rol no lo permita o que un administrador de la organización haya desactivado la creación de claves. Pregúntale. No pidas prestada la clave de un compañero.

También puede que no necesites en absoluto una clave de larga duración. La [página de autenticación de Anthropic](https://platform.claude.com/docs/en/manage-claude/authentication) dice que en tu propio ordenador puedes iniciar sesión con su herramienta de línea de comandos en lugar de crear una clave. Ten en cuenta que un `ANTHROPIC_API_KEY` definido tiene prioridad sobre ese inicio de sesión.

## Pasa la clave a tu programa

Ambos proveedores documentan variables de entorno. En bash o zsh, esto lee el valor sin mostrarlo en pantalla ni escribirlo en el historial de comandos:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Pega la clave después de la primera línea y pulsa Intro. Para Claude, usa `ANTHROPIC_API_KEY` en las dos líneas. La variable dura solo esa sesión de terminal, lo cual es bueno mientras experimentas. En Windows, defínela en la configuración de variables de entorno y abre un terminal nuevo.

Una trampa del lado de Gemini: Google dice que si están definidas tanto `GOOGLE_API_KEY` como `GEMINI_API_KEY`, gana `GOOGLE_API_KEY`. Un valor antiguo ahí puede hacer que una clave nueva parezca rota.

Para confirmar que la variable existe sin imprimirla, ejecuta:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Esto solo demuestra que la variable no está vacía. No demuestra que la clave sea válida. Para eso, sigue la guía de inicio del propio proveedor, como [Get started with Claude](https://platform.claude.com/docs/en/get-started), con una petición muy pequeña. Instala cualquier biblioteca dentro de un [entorno virtual de Python](@guide:python-venv) para que tu sistema quede limpio.

Guardar la clave más allá de una sesión, usar un archivo `.env`, mantenerla fuera de Git y manejar una filtración son temas aparte. Se explican paso a paso en [cómo guardar claves de API de forma segura](@guide:api-key-safety). Léelo antes de tu primer commit.

## Cuando falla la primera llamada

| Lo que ves | Dónde mirar probablemente |
| --- | --- |
| Error de autenticación | Variable vacía, nombre equivocado, espacio de más, clave caducada o desactivada |
| Error de permisos | Rol, espacio de trabajo o restricciones de la clave |
| Error que menciona una cabecera de espacio de trabajo | Una clave de Claude con alcance a toda la organización |
| Demasiadas peticiones | Límite de frecuencia o cuota de tu nivel |
| Mensaje de facturación o crédito | Configuración de facturación de ese proyecto o cuenta |

Si recibes repetidamente respuestas de «demasiadas peticiones», consulta [los límites 429 y el backoff](@guide:rate-limit-429). Cuando pidas ayuda, envía el tipo de error y el ID de la petición, nunca la clave.

## Para ir más a fondo

**Una clave por uso.** Tener claves separadas para pruebas y para cualquier cosa real te permite apagar una sin romper la otra. El [artículo de buenas prácticas](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) de Anthropic lo sugiere, junto con vigilar las páginas de uso y de registros.

**Herramientas de terceros.** Pegar una clave en el sitio o la aplicación de otra persona le da la capacidad de gastar a cargo de tu cuenta. Anthropic aconseja hacerlo solo si confías en el desarrollador. Las ofertas de claves gratis o baratas de desconocidos son motivo para alejarse.

**Nunca incluyas una clave en una aplicación.** La guía de Google dice que no se escriban claves fijas en aplicaciones web o móviles. Pon tu propio servidor entre la aplicación y el proveedor.

**Calcula antes de hacer bucles.** Un script que reintenta o se ejecuta de forma programada puede consumir muchísimo más que una sola prueba. Aprende [cómo se cuentan los tokens](@guide:tokens) y por qué [crecen los costes de un agente](@guide:agent-cost). Define el límite de gasto que ofrezca tu cuenta antes de dejar nada sin supervisión.

**Elimina lo que no uses.** La Claude Console permite desactivar una clave, lo que se puede deshacer, o borrarla, lo que es permanente. Google aconseja crear y desplegar una sustituta antes de desactivar una clave antigua que siga en servicio. Si una clave se ha filtrado, la rapidez es más importante que la disponibilidad.

## Preguntas frecuentes

### ¿Es gratis una clave de API de Gemini?

Google describe un nivel gratuito con una selección limitada de modelos y de límites de frecuencia. Los límites y los requisitos pueden cambiar, así que lee la página de facturación de tu cuenta antes de depender de él.

### ¿Un plan de chat de pago de Claude incluye una clave de API?

La API se factura aparte de los planes de chat de pago. Las claves se crean en la Claude Console. Comprueba si tu plan incluye algún crédito de API.

### Cerré la ventana sin copiar la clave de Claude. ¿Puedo volver a verla?

No. La clave completa se muestra una sola vez. Borra la que no usaste y crea otra.

### ¿Puedo usar la misma clave en dos ordenadores?

Técnicamente funciona, pero las claves separadas son más fáciles de rastrear y apagar. Da a cada persona su propia clave.

### ¿Debo pegar mi clave en un chatbot para depurar mi código?

No. Sustitúyela por un marcador de posición. Si ya la pegaste, crea una clave nueva y retira la antigua.
