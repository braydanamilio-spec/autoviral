---
id: claude-code
title: Hoja de referencia de Claude Code (imprimible)
description: Pasos de la primera sesión, comandos con barra más usados, hábitos seguros y un modelo de prompt para tareas de programación.
date: 2026-11-24
---

## Primera sesión

- [ ] El proyecto está en un repositorio Git y con el commit hecho.
- [ ] Instalé Claude Code siguiendo las instrucciones oficiales y vigentes.
- [ ] Lo inicié desde la carpeta del proyecto con `claude`.
- [ ] Pedí primero una visión general del proyecto, solo con lectura.
- [ ] Ejecuté `/init` y edité el CLAUDE.md generado.
- [ ] Hice un cambio pequeño y revisé la diferencia.

## Comandos (escribe `/help` para ver la lista actual)

| Comando | Uso |
| --- | --- |
| `/help` | Muestra los comandos |
| `/init` | Crea un CLAUDE.md inicial |
| `/clear` | Empieza de cero con una nueva tarea |
| `/compact` | Resume una sesión larga |
| `/model` | Elige un modelo |

## Modelo de prompt para código

```
Objetivo: [qué debe funcionar]
Síntoma o contexto: [qué ocurre ahora]
Archivos: [rutas relevantes]
Límites: [qué no se debe tocar]
Verificar: [qué pruebas o comandos ejecutar]
```

Para los trabajos grandes añade: "Propón primero un plan. No edites nada todavía".

## Seguridad

- [ ] Hago commit antes de los cambios grandes y uso una rama para los experimentos.
- [ ] Leo cada comando antes de aprobarlo, sobre todo los de borrar, sudo e instalaciones.
- [ ] No hay secretos en archivos que la herramienta pueda leer; uso variables de entorno.
- [ ] Ejecuto las pruebas y leo `git diff` antes de hacer commit.
- [ ] Tengo cuidado con el texto no confiable de incidencias y páginas web.

## Mantén el contexto ligero

- [ ] `/clear` entre tareas que no tienen relación.
- [ ] `/compact` cuando una tarea larga tiene un historial voluminoso.
- [ ] Mantengo CLAUDE.md corto y exacto.

Los comandos y las funciones cambian. La documentación oficial es la fuente de referencia.
