---
id: rag
title: Checklist inicial de RAG (para imprimir)
description: Um checklist passo a passo para planejar, montar e testar o seu primeiro projeto de geração aumentada por recuperação (RAG).
date: 2026-11-22
---

## Decida

- [ ] O material é grande demais para colar em todo prompt.
- [ ] Escolhi um caso de uso pequeno e real (por exemplo, um FAQ ou um manual).
- [ ] Sei quem pode ver quais documentos (regras de acesso).

## Prepare o conhecimento

- [ ] Documentos reunidos e limpos (menus e duplicatas removidos).
- [ ] Divididos em chunks por títulos e parágrafos, com uma pequena sobreposição.
- [ ] Cada chunk mantém o título e a fonte para poder ser citado.
- [ ] Embeddings criados com um único modelo de embeddings, usado tanto nos chunks quanto nas perguntas.
- [ ] Chunks e embeddings guardados em um índice (repositório vetorial ou banco de dados com busca vetorial).

## Responda

- [ ] O embedding da pergunta é gerado com o mesmo modelo.
- [ ] De 3 a 5 chunks recuperados (teste a busca híbrida para termos exatos).
- [ ] O prompt diz: responda apenas com base nos trechos, cite [n] e avise se não encontrar.

## Teste

- [ ] 20 perguntas de teste com respostas e páginas de origem conhecidas.
- [ ] Cada resultado marcado como correto, parcialmente correto ou errado.
- [ ] Em cada falha, anotei: problema de recuperação ou de geração.
- [ ] Mudo uma coisa por vez: tamanho dos chunks, busca híbrida, re-ranking, prompt.

## Lançamento

- [ ] As fontes estão visíveis para os usuários.
- [ ] Existe um jeito de reportar uma resposta ruim.
- [ ] Versões antigas de documentos foram removidas ou identificadas.
- [ ] As políticas de privacidade de todos os provedores envolvidos foram conferidas.

## Prompt para a etapa de geração

```
Responda à pergunta usando somente os trechos abaixo.
Se os trechos não contiverem a resposta, diga que não a encontrou.
Depois de cada afirmação, cite o número do trecho, como [2].
```
