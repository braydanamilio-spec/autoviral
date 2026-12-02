---
id: agents
title: Checklist de design de agentes de IA (para imprimir)
description: Um checklist para escolher entre fluxo de trabalho e agente de IA e para lançar um primeiro agente com segurança.
date: 2026-11-23
---

## Preciso de um agente?

- [ ] Um único prompt não dá conta do trabalho.
- [ ] As etapas dependem do que se encontra pelo caminho (senão, use um fluxo de trabalho fixo).
- [ ] O resultado pode ser verificado por testes, regras ou uma pessoa.

## Defina a tarefa

- [ ] Um objetivo estreito com linha de chegada clara.
- [ ] Instruções por escrito: objetivo, ferramentas permitidas, o que fazer em caso de dúvida.
- [ ] Uma regra para quando parar e perguntar a um humano.

## Ferramentas

- [ ] Começo com ferramentas de leitura: buscar, ler, listar.
- [ ] Cada ferramenta tem nome e descrição claros e uma ação pequena e focada.
- [ ] As mensagens de erro explicam o que tentar em seguida.
- [ ] Ferramentas de escrever, enviar e apagar entram por último, se entrarem.

## Limites e segurança

- [ ] Número máximo de etapas, orçamento de tokens e tempo limite definidos.
- [ ] Aprovação humana para qualquer coisa irreversível ou cara.
- [ ] Texto de páginas da web e de e-mails é tratado como dado, não como instrução.
- [ ] Acesso mínimo a arquivos, contas e segredos.
- [ ] Registro completo das chamadas de ferramentas e dos resultados.

## Teste e melhore

- [ ] De 10 a 20 exemplos reais com resultados esperados.
- [ ] Acompanho taxa de sucesso, custo por execução e tipos de falha.
- [ ] Melhoro ferramentas e instruções antes de escolher um modelo maior.

## Ciclo

```
objetivo -> modelo decide -> ferramenta roda -> resultado volta ao modelo -> repete até terminar
```
