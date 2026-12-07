---
title: Crea un chatbot de preguntas frecuentes para una tienda, con paso a humano
seo_title: Chatbot de preguntas frecuentes sencillo para tu tienda
description: Crea un chatbot de preguntas frecuentes en Python para una tienda o web: respuestas aprobadas, paso claro a una persona, pruebas y límites honestos.
tags: chatbot de preguntas frecuentes|pequeñas empresas|Python
tagkeys: chatbot|small-business|python
flow: Reúne preguntas>Define el paso a humano>Ejecuta el código>Rómpelo>Publica
glance: Necesita=biblioteca estándar de Python|Responde=solo texto aprobado|Si duda=pregunta o pasa a una persona
anchors: chatbot de preguntas frecuentes|chatbot sencillo para una web|chatbot de atención al cliente para tienda pequeña|chatbot con traspaso a humano
level: Principiante
value: Un comparador ejecutable con pruebas, incluidos los casos de empate y de paso a humano, y una explicación honesta de dónde falla la búsqueda por palabras clave.
format: mini-project
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T11:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Un cliente escribe de noche preguntando si hacéis envíos, y nadie responde hasta la mañana. Para una tienda pequeña, un **chatbot de preguntas frecuentes** sencillo puede cubrirlo: guarda una lista corta de respuestas aprobadas, relaciona la pregunta con una de ellas y pasa todo lo demás a una persona. No necesita un modelo de lenguaje y no puede inventarse una política de devoluciones, porque solo repite el texto que tú escribiste.

A continuación construyes uno en Python puro, lo pruebas y decides cómo ponerlo delante de los clientes.

## Elige el tipo de bot

| Tipo | Cómo responde | Riesgo principal |
| --- | --- | --- |
| Botones de menú | El cliente toca una opción | No admite texto libre |
| Comparador de palabras clave (este proyecto) | Busca la respuesta aprobada más cercana | Malinterpreta formulaciones raras |
| Modelo de lenguaje sobre tus documentos | Escribe una frase nueva | Puede afirmar cosas que no son ciertas |

Empieza por el más simple que cubra tus preguntas habituales. Si más adelante añades un modelo, lee primero por qué [la IA se inventa cosas](@guide:hallucination).

## Paso 1: reúne preguntas reales

Revisa los mensajes que tengas permiso para usar y agrúpalos. Quita nombres, teléfonos y direcciones. Horarios, envíos, devoluciones y pagos son grupos típicos, pero usa lo que preguntan tus propios clientes.

Para cada grupo escribe una respuesta que apruebe el responsable del negocio. Que sea corta y contenga los datos. Todo lo que cambie a menudo, como las existencias o el estado de un pedido, no debería ser una respuesta fija.

## Paso 2: decide qué va a una persona

Escribe esta lista antes de cualquier código:

- disputas de dinero y reembolsos;
- productos dañados o que faltan;
- enfado o quejas;
- cualquier cosa relacionada con salud, seguridad o asuntos legales;
- un cliente que pide hablar con una persona;
- cualquier pregunta que el bot no pueda relacionar claramente.

El traspaso tiene que llegar a alguien. Di cuándo se puede esperar respuesta y revisa la cola.

## Paso 3: ejecuta el código

Guarda esto como `faq_bot.py` y ejecuta `python3 faq_bot.py`. Usa solo la biblioteca estándar. La tienda y sus políticas son inventadas. El código y sus mensajes están en inglés; al adaptarlo, escribe tus respuestas y palabras clave en tu idioma.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

La función `words` pasa el mensaje a minúsculas y quita las tildes con el módulo [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) de Python. `reply` busca primero palabras de traspaso. Si no las hay, cuenta las palabras clave compartidas y solo responde cuando gana un tema. Un empate o cero coincidencias dan «unsure» (duda). En este script, «unsure» solo envía un mensaje, así que tu versión real debería además meter esa conversación en la cola del personal. Las palabras de traspaso deben coincidir exactamente: «refunds» no coincide con «refund» hasta que la añadas.

## Paso 4: rómpelo a propósito

Las ocho pruebas solo demuestran que esos ocho mensajes se comportan como se espera. No dicen nada sobre cuántas veces acierta el bot con clientes reales. Prueba erratas, dos preguntas en un mensaje, jerga y negaciones como «I do not want to return it» (no quiero devolverlo). Esta última seguirá recibiendo la respuesta de devoluciones, porque contar palabras ignora el significado.

Cada vez que encuentres un fallo, añade el mensaje a `TESTS` y cambia las palabras clave hasta que todas las pruebas vuelvan a pasar. Es la misma costumbre que en [un pequeño conjunto de evaluación](@guide:llm-eval). Revisa con regularidad los mensajes sin coincidencia: muestran qué respuestas faltan.

Resiste la tentación de añadir como palabras clave términos muy comunes como «the» o «you». Suben la puntuación de temas equivocados.

## Paso 5: ponlo delante de los clientes

El script no tiene ventana de chat. Las vías habituales son las funciones de respuesta automática de la plataforma donde tus clientes ya te escriben, un servicio de widget de chat o tu propio pequeño servicio web que llame a `reply`. Comprueba qué permite tu plataforma y qué dicen sus reglas antes de conectar nada. Si lo montas tú, lo siguiente que conviene aprender es [qué es una API](@guide:what-is-api) y cómo [verificar webhooks](@guide:webhook).

Sea cual sea la vía:

- di al principio que es un asistente automático;
- ofrece una forma visible de llegar a una persona;
- no pidas contraseñas, números de tarjeta ni documentos de identidad en el chat;
- guarda solo los mensajes que necesites y limita quién puede leerlos.

Sobre la transparencia, el [artículo 50 del Reglamento de IA de la UE](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) dice que los proveedores deben diseñar los sistemas de IA que interactúan directamente con personas de modo que estas sepan que están tratando con un sistema de IA, salvo que sea evidente. Si un comparador basado en reglas cuenta como sistema de IA, y qué normas se aplican donde vendes, son preguntas que esta guía no responde. Avisar a los clientes de que es automático es de todos modos una práctica sensata, y esto no es asesoramiento jurídico.

## Si más adelante añades un modelo de lenguaje

Un modelo maneja mejor las distintas formas de decir las cosas, pero trae nuevos modos de fallo. La guía de Anthropic para [reducir las alucinaciones](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) sugiere permitir explícitamente que el modelo diga que no lo sabe. OWASP describe la [inyección de prompts](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), en la que una entrada cambia el comportamiento del modelo de formas no previstas, y dice que no está claro que exista una prevención infalible. Sus mitigaciones incluyen limitar los privilegios del modelo y exigir aprobación humana para las acciones de alto riesgo.

Un diseño prudente mantiene tus respuestas aprobadas como única fuente, deja que el modelo elija entre ellas en lugar de escribir libremente y nunca le permite emitir reembolsos ni cambiar pedidos. Consulta [cómo limitar la inyección de prompts](@guide:prompt-injection) para saber más.

## Para ir más a fondo

Relacionar por significado en vez de por palabras exactas es posible con [embeddings](@guide:embeddings). Responder a partir de documentos más largos lleva a la [recuperación, construida paso a paso](@guide:rag-hands-on-tutorial). Antes de cualquiera de las dos, comprueba que la versión simple está fallando de verdad: el registro de mensajes sin coincidencia te lo dirá. Para otros usos en los que la IA puede ayudar a una tienda, mira [IA para pequeñas empresas](@guide:ai-for-small-business).

## Mantenlo correcto

Nombra a una persona responsable de las respuestas. Cuando cambie una regla de precios, la empresa de reparto o el calendario de festivos, actualiza el bot ese mismo día y vuelve a ejecutar las pruebas. Una respuesta automática equivocada puede costar más que una tardía. Ten una forma fácil de apagar el bot.

## Preguntas frecuentes

### ¿Tengo que pagar un modelo de IA?

Para esta versión no. El comparador funciona sin modelo ni red. El alojamiento y las plataformas de chat tienen sus propias condiciones.

### ¿Puede consultar el estado de un pedido?

Tal como está escrito, no. Eso necesita una conexión con tu sistema de pedidos y una forma de confirmar quién pregunta, así que al principio pásalo a una persona.

### ¿Con cuántas respuestas debe empezar?

Solo las preguntas que recibes a menudo y que puedes contestar igual cada vez. Una lista corta y correcta es más fácil de mantener.

### ¿Y si coinciden dos temas?

El código responde que no está seguro y enumera los temas. Adivinar entre dos respuestas es peor que volver a preguntar.
