---
id: prompts
title: Modelo de prompt e desmontagem: de um prompt fraco a um forte
description: Desmonte um prompt fraco, reconstrua-o com um modelo de seis linhas e sete hábitos, e aprenda a diagnosticar respostas fracas da IA com uma tabela de sintomas e correções.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: prompts | modelo de prompt | engenharia de prompts | escrita com IA | solução de problemas
value: Uma desmontagem real de um prompt, antes e depois, que mostra qual mudança corrige qual sintoma, mais um modelo reutilizável de seis linhas.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: Comparação lado a lado de um prompt fraco de uma linha e de um prompt melhorado, com as quatro mudanças que mais importam.
---

A maioria das respostas fracas da IA vem de um prompt magro, não de um modelo fraco. “Escreva um post sobre o nosso novo app” tem oito palavras, e o modelo precisa adivinhar o público, o tamanho, o tom e os recursos. Esta página desmonta esse prompt, reconstrói-o em quatro movimentos e mostra o que cada movimento corrige.

![Um prompt de uma linha, reconstruído em quatro movimentos|Antes e depois. O prompt da direita traz fatos, público, formato e uma saída para informações que faltam.](/img/resources/prompt-template-cheat-sheet.svg)

## A desmontagem

### Antes

```
Write a post about our new app.
```

O que o modelo precisa adivinhar: quem lê, o que o app faz, quanto o post deve ter, qual tom usar, quais afirmações são permitidas. Um modelo que precisa adivinhar costuma produzir um post longo e genérico, com recursos que você nunca criou. Isso é um problema do prompt, e dá para corrigi-lo sem trocar a ferramenta.

### Depois

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

Este é um exemplo nosso, escrito para esta página. O prompt tem cerca de 100 palavras, então custa algumas centenas de tokens a mais que o prompt de uma linha. Veja o nosso [guia de tokens](@res:tokens) para saber como contá-los.

### O que mudou e por quê

| Mudança | Onde aparece | Por que ajuda |
| --- | --- | --- |
| Fatos fornecidos | o bloco “Facts” | O modelo não pode conhecer o seu produto. Sem fatos, ele inventa alguns. |
| Público nomeado | “small shops, not technical” | A escolha de palavras, o tamanho e o detalhe seguem o leitor. |
| Formato e limite | “90 words, three bullet points” | Você recebe algo que dá para conferir em segundos. |
| Uma saída para fatos que faltam | “write UNKNOWN” | O modelo tem uma opção segura além de inventar. |

A linha de papel é a menor mudança da lista. Ela ajuda um pouco no tom. Os fatos e a saída fazem o trabalho pesado.

## O modelo, linha por linha

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Papel (Role).** O que é: uma descrição curta de quem o modelo deve ser. Por quê: define o vocabulário e o nível. Como verificar: leia as duas primeiras frases da resposta; elas soam como essa pessoa?
- **Objetivo (Goal).** O que é: a finalidade do resultado. Por quê: “anunciar” e “convencer” levam a rascunhos diferentes. Como verificar: você consegue dizer em uma frase para que serve a saída?
- **Contexto (Context).** O que é: os fatos e o material que o modelo não pode conhecer. Por quê: troca palpites pelos seus dados. Como verificar: marque cada afirmação da resposta e encontre-a no seu contexto.
- **Tarefa (Task).** O que é: a única coisa a fazer. Por quê: tarefas misturadas dão resultados misturados. Como verificar: a resposta faz exatamente um trabalho?
- **Formato (Format).** O que é: estrutura, tamanho, tom. Por quê: torna a saída verificável e reutilizável. Como verificar: conte palavras e tópicos.
- **Padrão de qualidade (Quality bar).** O que é: regras, mais a permissão para dizer “desconhecido”. Por quê: reduz fatos inventados. Como verificar: teste com um fato removido de propósito e confira se a resposta diz UNKNOWN.

## Os sete hábitos

1. **Diga o objetivo e o público.** Sem eles, o modelo escreve para ninguém em particular.
2. **Acrescente o contexto que o modelo não pode conhecer.** Nomes, números, políticas, a fonte colada.
3. **Descreva o formato e o tamanho exatos da saída.** “Tabela com três colunas”, “150 palavras”.
4. **Inclua um ou dois exemplos quando o estilo importar.** Uma frase de amostra ensina o tom mais rápido que adjetivos.
5. **Divida a tarefa grande em etapas.** Primeiro o roteiro, depois o rascunho, depois a edição. Confira cada etapa antes da próxima.
6. **Defina como é o bom.** Inclua “diga se tiver dúvida”.
7. **Itere com feedback específico.** “Encurte o segundo tópico e tire a palavra ‘revolucionário’” vale mais que “tente de novo”. O nosso guia de engenharia de prompts vai mais longe.

## Diagnostique uma resposta fraca

| Sintoma | Correção |
| --- | --- |
| Genérica demais | Acrescente o público e um cenário concreto |
| Formato errado | Especifique a estrutura e o tamanho |
| Longa demais | Defina um número de palavras ou de itens |
| Fatos inventados | Forneça o texto-fonte; permita “desconhecido” |
| Ignora uma regra | Coloque-a no final, curta e explícita |
| Inconsistente | Acrescente um exemplo e uma checklist |

## Erros comuns

- Colar um documento longo e fazer uma pergunta vaga sobre ele.
- Dar cinco objetivos em um só prompt.
- Descrever o estilo só com adjetivos (“profissional, mas divertido”) e sem exemplo.
- Pedir fatos que o modelo não pode conhecer e depois confiar na resposta.
- Tentar o mesmo prompt várias vezes em vez de mudá-lo.
- Tratar uma resposta de sorte como prova. Rode um prompt algumas vezes antes de depender dele.

## Para se aprofundar

**A ordem importa.** Colocar um texto-fonte longo primeiro e a pergunta depois costuma funcionar melhor que o contrário. A [visão geral de engenharia de prompts](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) da Anthropic é a referência principal para padrões como instruções claras, exemplos e tags estruturadas.

**Instruções reutilizáveis pertencem a um prompt do sistema.** Se você cola o mesmo papel e as mesmas regras toda vez, mova-os para um prompt do sistema. Veja prompts do sistema explicados. Um texto estável também pode ficar em cache; veja [prompt caching](@guide:caching).

**Teste prompts como código.** Guarde cinco entradas reais e a saída esperada. Rode-as de novo depois de cada edição do prompt. Uma mudança que corrige um caso pode quebrar outro, e você só percebe isso com um conjunto de teste fixo.

**Quando este conselho não se aplica:** perguntas curtas e factuais não precisam de modelo. Para um rápido “o que este erro significa?”, uma frase simples basta. Especificar demais também pode deixar a saída rígida, então tire as linhas que não ajudam.

## Perguntas frequentes

### Preciso de uma linha de papel toda vez?

Não. Ela costuma ajudar no tom, mas os fatos, o formato e a saída para informações que faltam normalmente importam mais.

### Qual deve ser o tamanho de um prompt?

O que for preciso para levar os fatos e as restrições, e nada além. O exemplo acima tem cerca de 100 palavras.

### Por que o modelo ainda acrescenta fatos que não dei?

Os modelos preenchem lacunas por padrão. Diga “use somente os fatos acima” e permita UNKNOWN. Depois verifique você mesmo as afirmações importantes. O nosso [guia de alucinações](@guide:hallucination) explica por que isso acontece.

### Posso usar o mesmo modelo em qualquer ferramenta de IA?

Sim, é texto simples. Ferramentas diferentes tratam entradas longas e instruções de forma um pouco diferente, então teste com um exemplo real.

### É seguro colar dados da empresa em um prompt?

Nem sempre. Confira como a sua ferramenta usa as suas conversas antes de colar qualquer coisa privada. O nosso [guia de segurança](@guide:safety) cobre o básico.

## Fontes

Última conferência: 2026-12-02.

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## Relacionados

- [Escreva prompts melhores](@guide:prompts)
- Guia de engenharia de prompts
- Prompts do sistema explicados
- [Mitos e contagem de tokens](@res:tokens)
- [Alucinações de IA explicadas](@guide:hallucination)

## Checklist para imprimir {#print}

### Modelo para preencher

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Sete hábitos

- [ ] Disse o objetivo e o público.
- [ ] Acrescentei o contexto que o modelo não pode conhecer.
- [ ] Descrevi o formato e o tamanho exatos da saída.
- [ ] Incluí um ou dois exemplos quando o estilo importa.
- [ ] Dividi a tarefa grande em etapas.
- [ ] Defini como é o bom, incluindo “diga se tiver dúvida”.
- [ ] Vou iterar com feedback específico, não só com “tente de novo”.

### Diagnostique uma resposta fraca

- [ ] Genérica demais: acrescentei o público e um cenário concreto.
- [ ] Formato errado: especifiquei a estrutura e o tamanho.
- [ ] Longa demais: defini um número de palavras ou de itens.
- [ ] Fatos inventados: forneci o texto-fonte e permiti “desconhecido”.
- [ ] Ignora uma regra: coloquei-a no final, curta e explícita.
- [ ] Inconsistente: acrescentei um exemplo e uma checklist.

### Antes de enviar

- [ ] Sem senhas, dados privados de clientes nem arquivos confidenciais.
- [ ] Sei como esta ferramenta usa as minhas conversas.
- [ ] Vou verificar eu mesmo os fatos importantes.
