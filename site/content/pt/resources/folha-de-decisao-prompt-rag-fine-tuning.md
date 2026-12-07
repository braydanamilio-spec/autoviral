---
id: choose-approach
title: Prompting, RAG ou fine-tuning: como escolher
description: Prompting, RAG e fine-tuning lado a lado: uma tabela de decisão com pontuação, um guia por sintoma e um teste de 30 casos que você pode rodar antes de gastar dinheiro.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompting | rag | fine-tuning | avaliação | guia de decisão
value: Uma tabela de pontuação ponderada e um método de teste com poucos casos que permitem escolher entre prompting, RAG e fine-tuning com evidências, e não por hábito.
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: Gráfico de barras com a pontuação ponderada de prompting, RAG e fine-tuning em um projeto de exemplo de bot de suporte
---

Uma equipe monta um bot de suporte. As respostas são educadas, mas erradas sobre a política de reembolso. Alguém diz: “precisamos de fine-tuning”. Outra pessoa diz: “precisamos de um banco de dados vetorial”. As duas estão chutando. As respostas erradas vêm de fatos que faltam, e uma das três opções resolve isso muito melhor que as outras. Esta página coloca as três opções lado a lado e depois mostra como pontuá-las com os seus próprios números.

![Pontuações ponderadas de exemplo: prompting 33, RAG 45, fine-tuning 20 (projeto hipotético)|Pontuação ponderada de um projeto de exemplo. Os seus pesos serão diferentes.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## As três opções em um fôlego

- **Prompting** muda o que você pede. Você escreve instruções mais claras, acrescenta exemplos, define um formato.
- **RAG** (geração aumentada por recuperação) muda o que o modelo enxerga. O seu software busca o texto certo e o coloca no prompt. Veja [RAG para iniciantes](@guide:rag).
- **Fine-tuning** muda o comportamento do modelo. Você o treina mais um pouco com exemplos da saída que quer.

Uma regra útil do guia de precisão da OpenAI: separe os problemas em **problemas de contexto** (o modelo não tem o conhecimento) e **problemas de comportamento** (formato, tom e raciocínio saem inconsistentes). Problemas de contexto apontam para o RAG. Problemas de comportamento apontam para o fine-tuning. Os dois começam pelo prompting, porque escrever um bom prompt obriga você a definir o que significa “bom”.

## Lado a lado

| Critério | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| O que muda | A pergunta | As evidências no prompt | Os hábitos do modelo |
| Resolve fatos que faltam | Só se você colar os fatos | Sim, é a função dele | Mal; os fatos ficam desatualizados |
| Lida com fatos que mudam toda semana | Cole de novo | Reindexe o documento | Treine de novo |
| Pode mostrar fontes | Só se você as colar | Sim, você sabe qual trecho foi usado | Não |
| Resolve tom, formato e estilo rígido | Muitas vezes, com exemplos | Não é a função dele | Sim, em grande escala |
| Tempo para testar | Minutos | De horas a dias | Dias ou mais |
| Quem mantém | O dono do prompt | Quem cuida dos documentos | Quem cuida dos dados de treinamento |
| Falha típica | O prompt cresce demais e fica frágil | O recuperador devolve o trecho errado | Dados de treinamento poucos demais ou diferentes da entrada real |

Use esta tabela como ponto de partida. Os recursos e limites dos provedores mudam, então confira a documentação atual antes de se comprometer (veja Fontes).

## Pontue para o seu projeto

Escolha de 4 a 6 critérios que importam para você. Dê a cada um um peso de 1 a 3. Dê a cada opção uma nota de 1 (ruim) a 5 (bom). Multiplique e some.

Aqui vai um bot de suporte hipotético. Os pesos e as notas são suposições para ilustrar, não medições.

| Critério | Peso | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| As respostas ficam atualizadas | 3 | 2 | 5 | 1 |
| Precisa citar uma fonte | 3 | 2 | 5 | 1 |
| Estilo da casa consistente | 2 | 3 | 3 | 5 |
| Pouco esforço de configuração | 2 | 5 | 3 | 1 |
| Pouca manutenção | 1 | 5 | 3 | 2 |

Totais ponderados: prompting = 3x2 + 3x2 + 2x3 + 2x5 + 1x5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

O RAG vence aqui porque atualidade e citações têm o maior peso. Mude os pesos e a resposta muda. Se este bot precisasse de uma única voz rígida para milhões de respostas e tivesse fatos estáticos, o fine-tuning subiria na tabela. O ponto não é o vencedor. O ponto é que agora a escolha está escrita e pode ser discutida.

## Qual sintoma você vê?

| O que você vê | Causa provável | Primeiro passo |
| --- | --- | --- |
| Respostas vagas ou no formato errado | Pedido pouco claro | Prompt melhor, 2 ou 3 exemplos |
| Não conhece os seus documentos | Falta de contexto | RAG, ou cole os documentos se couberem |
| Os fatos mudam com frequência | Conhecimento desatualizado | RAG |
| Precisa mostrar de onde veio a resposta | Sem rastreabilidade | RAG com nomes das fontes |
| Mesma voz rígida em alto volume, e o prompt só cresce | Comportamento | Fine-tuning, ou simplifique o prompt antes |

## Um teste de 30 casos que você pode rodar esta semana

Antes de qualquer passo caro, meça. O guia da OpenAI sugere um conjunto de avaliação com 20 ou mais perguntas com boas respostas conhecidas. A documentação da Anthropic acrescenta que as avaliações devem espelhar a tarefa real e incluir casos de borda.

1. Escreva **30 perguntas realistas** a partir de chamados ou e-mails reais. Inclua 5 difíceis e 3 em que a resposta certa é “não sei”.
2. Para cada uma, escreva a resposta esperada em uma linha.
3. Defina três verificações, valendo 1 ponto cada: **correta**, **formato certo**, **tom certo**. Pontuação máxima = 90.
4. Separe 10 casos. Não ajuste nada com base neles. Eles são a sua verificação final.
5. Rode o prompt atual. Registre a pontuação e, para cada erro, a causa: fato que faltava, formato errado, tom errado, detalhe inventado.
6. Mude **uma** coisa. Rode as mesmas 30 de novo.

Uma passagem de exemplo com números inventados: o prompt de base pontua correta 18/30, formato 21/30, tom 27/30 = 66/90 (73%). Das 12 respostas incorretas, 10 têm fatos faltando. É um problema de contexto, então você adiciona recuperação sobre os documentos de política. A nova rodada dá correta 27/30, formato 21/30, tom 27/30 = 75/90 (83%). O formato não mexeu, o que mostra que a recuperação não era a solução para esses 9 erros. Um prompt mais enxuto com dois exemplos é o próximo passo barato, e não o fine-tuning.

## Erros comuns

- **Fazer fine-tuning para acrescentar fatos.** Ele ensina hábitos bem e acompanha mal fatos que mudam. Use recuperação para fatos.
- **Montar um RAG para três páginas.** Se o texto cabe no prompt, cole-o.
- **Não ter uma linha de base.** Sem uma primeira pontuação você não sabe se uma mudança ajudou.
- **Testar nos casos em que você ajustou.** Guarde um conjunto separado.
- **Mudar três coisas de uma vez.** Você não vai saber o que funcionou.

## Para se aprofundar

**A recuperação precisa da própria pontuação.** Se o trecho certo nunca chega ao modelo, nenhum prompt salva você. Registre, para cada pergunta de teste, se a passagem correta estava entre os primeiros resultados. Corrija a divisão em trechos e a busca antes de mexer no gerador.

**Combinar é normal.** Uma configuração madura comum é um bom prompt, recuperação para o conhecimento e, às vezes, um pequeno fine-tuning para formato ou estilo. O guia da OpenAI diz para combinar fine-tuning com RAG só quando o contexto e o comportamento precisam de trabalho.

**A qualidade dos dados de fine-tuning vale mais que o volume.** Os exemplos de treinamento devem se parecer com a entrada em produção, e você precisa de um conjunto de validação separado. Planeje quem vai atualizar os dados quando o seu produto mudar.

**O custo é uma suposição, não uma constante.** Compare o custo por requisição (prompts mais longos por causa da recuperação) com o custo único de treinamento e as regras de hospedagem do seu provedor. Use a página de preços atual do provedor, não um número deste guia.

**Quando este conselho não se aplica:** domínios críticos para a segurança exigem revisão especializada além destes testes. Tarefas muito pequenas não precisam de nada disso: escreva o prompt e publique.

## Perguntas frequentes

### Devo sempre começar pelo prompting?
Sim, em quase todos os casos. É barato, rápido e obriga você a definir o que é sucesso. Avance só quando o seu teste mostrar uma lacuna que o prompting não consegue fechar.

### O RAG é melhor que o fine-tuning?
Eles resolvem problemas diferentes. O RAG fornece conhecimento na hora da pergunta. O fine-tuning molda o comportamento. Escolha pelo sintoma, não pela moda.

### Quantos casos de teste bastam?
De vinte a cinquenta casos realistas é um bom começo prático, como no guia da OpenAI. Mais é melhor quando você tem. Cubra também os casos difíceis e os de “não sei”.

### Posso fazer fine-tuning de um modelo para ele conhecer os meus documentos?
Ele pode absorver parte do conteúdo, mas as atualizações são lentas e você não consegue apontar uma fonte. Para documentos que mudam, a recuperação é a opção mais segura.

### E se o teste mostrar que o prompting já basta?
Então pare. A opção mais barata que passa no seu teste é a certa.

## Fontes

Última conferência: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Relacionados

- [RAG para iniciantes](@guide:rag)
- [Tutorial prático de RAG](@guide:rag-hands-on-tutorial)
- Guia de engenharia de prompts
- [Por que a IA inventa coisas](@guide:hallucination)
- [Janela de contexto explicada](@guide:context)

## Checklist para imprimir {#print}

### A ordem a seguir

- [ ] Defina como é uma boa resposta.
- [ ] Tente o prompting primeiro.
- [ ] Adicione RAG se o modelo não tiver o conhecimento.
- [ ] Considere o fine-tuning para comportamento, estilo ou formato em grande escala.

### Avaliação

- [ ] Escrevi de 20 a 50 casos de teste realistas.
- [ ] Incluí casos difíceis e casos de “não sei”.
- [ ] Defini a pontuação: correta, formato certo, tom certo.
- [ ] Separei alguns casos como verificação final.
- [ ] Medi antes de fazer qualquer mudança.
- [ ] Mudei uma coisa de cada vez e rodei de novo os mesmos casos.

### Antes de escolher uma opção cara

- [ ] Comprovei que o prompting não basta.
- [ ] Sei quem vai manter os documentos ou os dados de treinamento.
- [ ] Conferi na documentação atual do provedor o suporte e os limites.

Prompt primeiro, recuperação para o conhecimento, fine-tuning para o comportamento, e deixe as evidências decidirem.
