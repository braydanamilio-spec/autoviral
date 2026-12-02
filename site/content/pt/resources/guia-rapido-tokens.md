---
id: tokens
title: Guia rápido de tokens (para imprimir)
description: Uma página com regras práticas sobre tokens, uma tabela de tamanhos e um checklist de 10 pontos para gastar menos tokens.
date: 2026-11-18
---

## O que é um token

- Um token é um pedaço de texto: uma palavra, parte de uma palavra, um sinal de pontuação ou um trecho de código.
- Tokens de entrada (o que você envia) e tokens de saída (o que o modelo escreve) são contados.
- Janela de contexto = o máximo de tokens que um modelo consegue tratar em uma conversa, somando entrada e saída.

## Regras práticas (texto em inglês)

| Item | Tokens aproximados |
| --- | --- |
| 1 token | cerca de 4 caracteres ou 0,75 palavra |
| 100 palavras | 130 a 140 |
| 1 página (500 palavras) | 650 a 700 |
| 1.000 palavras | 1.300 a 1.400 |

Outros idiomas, código e dados muito formatados costumam exigir mais. Para números exatos, use o contador de tokens do seu provedor.

## Checklist de economia

- [ ] Abro um chat novo quando o assunto muda.
- [ ] Peço um formato e um tamanho de saída específicos.
- [ ] Colo apenas a parte relevante de um documento.
- [ ] Removi assinaturas, cabeçalhos repetidos e texto de enfeite.
- [ ] Troquei explicações longas por uma lista curta de tópicos.
- [ ] Reaproveito instruções fixas com prompt caching quando meu provedor oferece.
- [ ] Uso um modelo menor para tarefas simples.
- [ ] Conferi a contagem real de tokens em trabalhos importantes ou caros.
- [ ] Sei que raciocínio e resultados de ferramentas podem somar tokens.
- [ ] Pedi ao modelo que resumisse conversas longas antes de continuar.

## Lembre-se

Menos tokens, e melhores: um prompt focado costuma custar menos e render uma resposta melhor.
