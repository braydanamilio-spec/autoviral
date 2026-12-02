---
id: claude-code
title: Guia rápido do Claude Code para iniciantes (para imprimir)
description: Passos da primeira sessão, comandos com barra mais usados, hábitos seguros e um modelo de prompt para tarefas de programação.
date: 2026-11-24
---

## Primeira sessão

- [ ] O projeto está em um repositório Git e com commit feito.
- [ ] Instalei o Claude Code seguindo as instruções oficiais e atuais.
- [ ] Iniciei o programa na pasta do projeto com `claude`.
- [ ] Pedi primeiro uma visão geral do projeto, só com leitura.
- [ ] Rodei `/init` e editei o CLAUDE.md gerado.
- [ ] Fiz uma única mudança pequena e revisei o diff.

## Comandos (digite `/help` para ver a lista atual)

| Comando | Uso |
| --- | --- |
| `/help` | Lista os comandos |
| `/init` | Cria um CLAUDE.md inicial |
| `/clear` | Recomeça do zero em uma nova tarefa |
| `/compact` | Resume uma sessão longa |
| `/model` | Escolhe um modelo |

## Modelo de prompt para código

```
Objetivo: [o que deve funcionar]
Sintoma ou contexto: [o que acontece hoje]
Arquivos: [caminhos relevantes]
Limites: [o que não pode ser alterado]
Verificação: [quais testes ou comandos rodar]
```

Para tarefas grandes, acrescente: "Proponha um plano primeiro. Não edite nada ainda."

## Segurança

- [ ] Fazer commit antes de mudanças grandes; usar uma branch para experimentos.
- [ ] Ler cada comando antes de aprovar, principalmente apagar, sudo e instalações.
- [ ] Nenhum segredo em arquivos que a ferramenta consegue ler; usar variáveis de ambiente.
- [ ] Rodar os testes e ler o `git diff` antes de fazer commit.
- [ ] Ter cuidado com textos não confiáveis vindos de issues e páginas da web.

## Manter o contexto enxuto

- [ ] `/clear` entre tarefas sem relação.
- [ ] `/compact` quando uma tarefa longa acumula muito histórico.
- [ ] Manter o CLAUDE.md curto e correto.

Comandos e recursos mudam. A documentação oficial é a fonte da verdade.
