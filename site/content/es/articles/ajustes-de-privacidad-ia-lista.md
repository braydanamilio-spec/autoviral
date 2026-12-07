---
id: ai-privacy-checklist
title: Ajustes de privacidad en IA: lista de verificación de 10 minutos
description: Lista de ajustes de privacidad en IA para ChatGPT, Claude y Gemini. Revisa entrenamiento, memoria, historial y enlaces compartidos en unos diez minutos.
date: 2027-01-18
publish_at: 2027-01-18T11:00
order: 126
category: basics
tags: privacidad|ajustes|seguridad
tagkeys: privacy|settings|safety
flow: Abre los ajustes>Revisa el entrenamiento>Revisa la memoria>Limpia el historial>Fija hábitos
glance: Tiempo necesario=Unos diez minutos|Cubre=ChatGPT, Claude, Gemini|Idea clave=Ajustes más hábitos
anchors: lista de ajustes de privacidad en IA|ajustes de privacidad de la IA|privacidad en ChatGPT|lista de verificación de privacidad en IA
sources: Ayuda de OpenAI: controles de datos en ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Centro de privacidad de Claude: ¿se usan mis datos para entrenar modelos?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Ayuda de Google Gemini: actividad de las aplicaciones de Gemini|https://support.google.com/gemini/answer/13278892;;Marco de gestión de riesgos de IA del NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: Principiante
verified: 2026-12-02
value: Un script de anonimización local listo para copiar y una tabla verde/ámbar/rojo de clasificación de datos, basados en detalles de ajustes que volvimos a verificar en las páginas de ayuda de los proveedores el 2026-12-02.
format: checklist
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

El mito: «Desactivé el entrenamiento, así que mis chats son privados». Desactivar la mejora del modelo cambia cómo pueden usarse las conversaciones futuras. No borra los chats guardados, no los oculta de todos los sistemas ni protege una cuenta en la que otra persona puede iniciar sesión. Esta **lista de verificación de ajustes de privacidad en IA** es una puesta a punto de diez minutos para las cuentas que ya tienes, agrupada para que puedas ir marcando puntos. Los nombres de los menús y los valores predeterminados cambian, así que toma los pasos como términos de búsqueda y confirma cada uno en la página de ayuda vigente del proveedor.

Ningún ajuste hace que compartir datos sensibles esté libre de riesgo. La mejor medida de privacidad sigue siendo no pegar nada cuya filtración no puedas permitirte. Nuestra guía sobre [usar la IA con seguridad](@guide:safety) y el artículo [¿es seguro ChatGPT?](@guide:is-chatgpt-safe) tratan esa mentalidad.

## La lista de verificación

Pon un temporizador y recorre cada grupo para cada asistente que uses.

### Grupo 1: Cuenta

- [ ] Sé si es una cuenta personal, de trabajo o escolar. Los planes empresariales suelen regirse por condiciones aparte, y un administrador puede controlar algunos ajustes.
- [ ] La cuenta tiene una contraseña fuerte y única y verificación en dos pasos.
- [ ] Eliminé los enlaces compartidos que ya no necesito.
- [ ] Revisé las aplicaciones conectadas, los plugins y las extensiones del navegador, y quité los que no uso.

### Grupo 2: Entrenamiento y memoria

- [ ] Encontré el ajuste de entrenamiento o de «mejorar el modelo» y elegí a propósito.
- [ ] Encontré el ajuste de memoria y decidí si quiero personalización entre chats.
- [ ] Sé qué modo de chat es temporal o de incógnito, y lo uso para preguntas sensibles puntuales.

### Grupo 3: Historial

- [ ] Decidí cuánto tiempo deben conservarse los chats y activé el borrado automático donde el producto lo ofrece.
- [ ] Borré chats antiguos que contienen datos personales.
- [ ] Entiendo que borrar un chat lo quita de mi vista, no necesariamente de todas partes a la vez.

### Grupo 4: Hábitos

- [ ] Anoté mi lista de cosas que no pego: contraseñas, números de tarjeta y de identidad, datos de salud y todo lo que estoy obligado a proteger.
- [ ] Oculto nombres, direcciones y números de cuenta antes de pegar (script más abajo).
- [ ] Pego solo el párrafo que importa, no el archivo entero.
- [ ] Puse un recordatorio para repetir esto en unos meses.

## Dónde están los ajustes, por asistente

Los nombres salen de las páginas de ayuda de los proveedores en el momento de escribir, pero ya han cambiado antes. Las etiquetas de la interfaz se muestran en inglés.

| Asistente | Dónde mirar | Qué dice la página de ayuda | Fuente |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | En los espacios personales Free, Plus y Pro, compartir para mejorar el modelo está activado por defecto; desactiva «Improve the model for everyone» y conservas el historial. La memoria es un control aparte. Los chats temporales no usan historial, memorias ni mejora del modelo, pero pueden conservarse hasta 30 días por seguridad. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Privacy settings | En los planes de consumo (Free, Pro, Max) tú eliges si los chats y las sesiones de programación pueden mejorar Claude (llamado Model Improvement). Los chats de incógnito no se usan aunque esté activado. Las conversaciones marcadas aún pueden usarse para trabajo de seguridad. Claude for Work y la API tienen condiciones aparte. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | Controla si las conversaciones se guardan en tu cuenta de Google. Los valores predeterminados dependen de la cuenta y la región. Con la opción desactivada, las conversaciones aún pueden conservarse un periodo limitado. Existen el borrado automático y «desactivar y borrar». Las cuentas de trabajo y escolares pueden no permitir cambios. | [Google](https://support.google.com/gemini/answer/13278892) |

## Qué hace y qué no hace cada control

| Control | Qué suele hacer | Qué no hace |
| --- | --- | --- |
| Exclusión del entrenamiento | Impide que los chats futuros se usen para mejorar modelos | Eliminar datos ya usados o almacenados |
| Memoria desactivada | Detiene la personalización entre chats | Borrar chats pasados por sí sola |
| Chat temporal o de incógnito | Omite la memoria y el uso para entrenamiento | Hacer el contenido invisible para todos los sistemas |
| Borrar un chat | Lo quita de tu vista y tu historial | Garantizar un borrado instantáneo en todas partes |
| Seguridad fuerte de la cuenta | Protege contra que alguien inicie sesión como tú | Controlar lo que el proveedor hace con los datos |

## Para ir más a fondo: primero clasifica, luego limpia

Los ajustes solo ayudan si sabes qué estás protegiendo. Una regla de tres colores permite decidir en segundos.

| Color | Ejemplos | Regla |
| --- | --- | --- |
| Verde | Texto público, tus propios escritos publicados | Pega libremente |
| Ámbar | Notas internas, nombres, borradores, cualquier cosa sobre clientes | Oculta datos, usa el modo temporal o una cuenta de trabajo aprobada |
| Rojo | Contraseñas, números de tarjeta y de identidad, datos de salud, datos regulados o protegidos por contrato | Nunca lo pegues en un chat de consumo |

Este script de Python enmascara patrones evidentes en tu propio ordenador antes de pegar. Guárdalo como `scrub.py` y ejecuta `python3 scrub.py < draft.txt`.

```python
import re, sys

# El orden importa: primero las tarjetas, para que el patrón de teléfono no se las coma.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

No detecta nombres, direcciones postales ni secretos escritos en texto libre, así que lee el resultado antes de pegar. Es una red de seguridad, no una garantía.

Detalles que sorprenden, tomados de las páginas de los proveedores citadas arriba y comprobados el 2026-12-02 (las condiciones cambian):

- **Temporal no significa retención cero.** OpenAI dice que los chats temporales pueden conservarse hasta 30 días por motivos de seguridad, aunque no se usan para mejorar los modelos.
- **Los botones de valoración pueden copiar una conversación entera.** La página de Anthropic dice que el pulgar arriba o abajo guarda la conversación relacionada durante un máximo de cinco años.
- **Guardar un chat temporal cambia su estado.** OpenAI señala que un chat temporal guardado sigue tus ajustes normales.
- **El contenido pegado puede traer instrucciones.** El texto oculto en documentos o páginas web puede desviar a un asistente, un riesgo llamado inyección de prompts. Revisa también las respuestas; la [guía de alucinaciones](@guide:hallucination) muestra cómo, y lo que escribiste antes permanece en el contexto de la conversación ([guía de la ventana de contexto](@guide:context)).

Si usas IA en el trabajo, sigue primero la política de tu empresa. Para prompts que evitan por completo los datos privados, consulta la [guía de prompts](@guide:prompts) y la guía de ingeniería de prompts. El artículo sobre [las mejores herramientas de IA gratis](@guide:best-free-ai-tools) señala lo que los planes gratuitos suelen sacrificar. El [Marco de gestión de riesgos de IA del NIST](https://www.nist.gov/itl/ai-risk-management-framework) es una referencia neutral para pensar en los riesgos.

**Cuándo esto no se aplica:** En una cuenta de trabajo o escolar administrada, la política y el contrato de tu administrador prevalecen sobre los interruptores personales, así que pregúntale primero. Y ningún ajuste ayuda si alguien entra en tu cuenta, así que la verificación en dos pasos va primero.

## Haz tu puesta a punto ahora

Imprime o guarda la [lista de verificación de seguridad](@res:safety) gratuita, abre los ajustes de cada asistente y marca los grupos mientras corre el temporizador.

## Ideas clave

- La privacidad tiene dos mitades: los ajustes del proveedor y lo que tú decides pegar.
- Busca en cada asistente el ajuste de entrenamiento, la memoria, el historial y el modo de chat temporal.
- Excluirte del entrenamiento afecta al uso futuro y no lo borra todo.
- El tipo de cuenta importa: las cuentas de trabajo y escolares siguen otras reglas.
- Oculta los datos personales antes de pegar y revisa tus ajustes cada pocos meses.

## Preguntas frecuentes

### ¿Cómo evito que ChatGPT entrene con mis chats?
En los ajustes de Data controls de ChatGPT, desactiva la opción sobre mejorar el modelo para todos. También se describe que los chats temporales no se usan para entrenamiento. Consulta la página de ayuda vigente de OpenAI, ya que los nombres de los menús cambian.

### ¿Desactivar el entrenamiento borra mis conversaciones pasadas?
No. En general afecta a cómo se usan las conversaciones futuras, y tus chats guardados permanecen hasta que los borres. Borrar es un paso aparte.

### ¿El chat de incógnito o temporal es totalmente privado?
No. Estos modos suelen omitir la memoria y el uso para mejorar el modelo, pero los proveedores pueden seguir procesando la conversación para responder, y pueden aplicarse reglas de revisión de seguridad. No los tomes como permiso para pegar secretos.

### ¿Son distintas las cuentas de IA de trabajo o escolares?
A menudo sí. Los planes empresariales y educativos suelen tener condiciones de datos aparte, y los administradores pueden controlar los ajustes. Pregunta a tu equipo de informática o lee la documentación del plan.

### ¿Qué no debería pegar nunca en un chat de IA?
Contraseñas, números de cuentas financieras, números de identificación oficiales, datos confidenciales de clientes y todo lo que estés obligado a proteger por ley o por contrato. En caso de duda, ocúltalo o déjalo fuera.
