---
id: caching
title: Checklist de prompt caching (para imprimir)
description: Um checklist de pré-lançamento para estruturar prompts, reaproveitar texto repetido e manter os custos de IA mais baixos.
date: 2026-11-20
---

## O cache é indicado para este prompt?

- [ ] O mesmo texto longo (instruções, documentos, exemplos) é enviado muitas vezes.
- [ ] As requisições chegam com frequência suficiente para reaproveitar o cache antes de ele expirar.
- [ ] O prompt é maior que o tamanho mínimo que o provedor permite colocar em cache.

Se as três condições forem verdadeiras, o cache provavelmente vai ajudar.

## Estrutura

- [ ] O conteúdo estável vem primeiro: instruções, material de referência, exemplos.
- [ ] O conteúdo variável vem por último: a pergunta atual do usuário.
- [ ] Sem data e hora, nomes de usuário ou IDs aleatórios perto do topo.
- [ ] Ferramentas, exemplos e documentos aparecem sempre na mesma ordem.
- [ ] Evito pequenas edições de redação na parte estável.

## Verificação

- [ ] Li o relatório de uso: gravação no cache, leitura do cache e tokens de entrada normais.
- [ ] As leituras do cache estão acima de zero a partir da segunda requisição.
- [ ] Se as leituras são zero, comparo dois prompts consecutivos para achar a primeira diferença.

## Visão do prefixo

```
[ estável ]   instruções de sistema
[ estável ]   documentos de referência
[ estável ]   exemplos
[ variável ]  pergunta atual   <- só esta parte é nova
```

## Lembretes

- Preços, tamanhos mínimos e prazos mudam. Consulte a documentação atual do seu provedor.
- O cache não muda as respostas. Ele muda como a entrada repetida é processada e cobrada.
