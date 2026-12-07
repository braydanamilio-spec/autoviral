---
id: context
title: Por que a IA esqueceu as suas instruções: solução de problemas da janela de contexto
description: Por que um chat longo piora: cinco sintomas, causas e correções, mais um prompt de transição de 200 palavras e a conta de tokens de um chat típico de 20 turnos.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: janela de contexto | chat longo | esquecimento | resumo de transição | tokens | documentos longos
value: Uma tabela de sintoma e correção para chats longos e colagens grandes, um prompt de transição pronto para copiar e a conta de tokens que mostra por que a maior parte do “esquecimento” não é uma janela cheia.
image: /img/resources/context-window-checklist.svg
image_alt: Tabela que liga cinco sintomas de um chat longo com IA, como regra ignorada ou resposta cortada, à causa provável e à correção.
---

O seu chat ia ótimo havia dez minutos. Então a IA parou de seguir o seu formato, passou a se repetir ou ignorou a última página do seu documento. O palpite de sempre é “a janela encheu”. Muitas vezes não encheu. Um chat de 20 turnos com um documento de 6.000 palavras colado dá cerca de 17.000 tokens (mostramos a conta abaixo), muito longe dos limites da maioria dos modelos atuais. A causa costuma ser bagunça, posição ou deriva, e cada uma tem uma correção diferente.

![Sintomas de um chat longo, suas causas e correções|Cinco sintomas ligados a causa e correção](/img/resources/context-window-checklist.svg)

Use esta página como um manual de conserto: ache o sintoma, confira a causa, aplique a correção e depois verifique. Para entender o contexto, leia [a janela de contexto explicada](@guide:context).

## Primeiro, o que há na janela

A janela de contexto é tudo o que o modelo lê para uma resposta. Cada parte abaixo conta, e a resposta que você espera também ocupa espaço.

| Parte | Conta? |
| --- | --- |
| Instruções do sistema | Sim |
| Todas as mensagens anteriores | Sim |
| Arquivos colados ou anexados | Sim |
| Resultados de ferramentas e de busca | Sim |
| A resposta que está sendo escrita | Sim |

Os tamanhos de janela variam conforme o modelo e o plano e mudam com frequência. A [documentação sobre janelas de contexto](https://platform.claude.com/docs/en/build-with-claude/context-windows) da Anthropic lista limites diferentes para modelos diferentes, então confira o modelo exato que você usa. Alguns apps também cortam ou resumem mensagens antigas sem avisar; se o comportamento mudar de repente, suspeite disso também.

## Sintoma 1: “Ele ignorou a última parte do meu documento”

**Causa provável.** Você colou muito mais do que a tarefa precisava, então a parte útil ficou no meio de uma entrada longa. Liu et al. ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) constataram que os modelos usam as informações de forma menos confiável quando elas estão no meio de uma entrada longa do que no início ou no fim.

**Correção:**

- Pergunte-se: preciso do documento inteiro ou de uma seção? Cole a seção.
- Tire o que é texto de enchimento: cabeçalhos, assinaturas, texto repetido.
- Diga o objetivo e o formato da saída em uma ou duas frases.
- Ponha a pergunta junto do material, ou repita-a depois. O [guia de prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) da Anthropic sugere colocar os documentos longos primeiro e a consulta no final, em entradas longas, e diz que isso pode melhorar a qualidade nos testes dela. Trate isso como uma dica para verificar na sua tarefa.

**Verifique.** Faça uma pergunta cuja resposta esteja só na seção do meio. Se ele ainda errar, divida o documento e pergunte uma vez por seção.

## Sintoma 2: “Ele parou de seguir a minha instrução do início”

**Causa provável.** As instruções do turno 1 competem com tudo o que foi dito depois. Uma regra dada uma vez, lá atrás, é fácil de perder.

**Correção:** Repita a regra em uma linha curta no começo da sua próxima mensagem. Para regras de que você precisa sempre, coloque-as em um prompt do sistema ou nas instruções do projeto, e não no chat. Veja prompts do sistema explicados.

**Verifique.** Depois de repetir, peça uma saída de teste e confira. Se a regra voltar a funcionar por alguns turnos, a causa era deriva.

## Sintoma 3: “O chat ficou mais longo e a qualidade piorou”

**Causa provável.** Deriva de assunto. O chat guarda três assuntos, e detalhes antigos puxam as respostas para o lado.

**Correção:**

- O assunto ainda é o mesmo? Se não for, comece um chat novo.
- Passou de uns 20 turnos? Peça um resumo e continue em um chat novo. Os 20 são a nossa regra prática, não um limite documentado.
- Use o prompt de transição abaixo.

**Verifique.** No chat novo, faça uma pergunta que dependa das decisões antigas. Se o resumo for bom, a resposta bate.

### O resumo de transição de 200 palavras

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Cole o resultado como a primeira mensagem de um chat novo. Leia antes de colar: um resumo errado leva um fato errado para o chat novo.

## Sintoma 4: “A resposta parou no meio”

**Causa provável.** A entrada e a saída dividem a janela. Uma colagem enorme deixa pouco espaço para uma resposta longa.

**Correção:** Deixe espaço para uma resposta longa: encurte a entrada ou peça a saída em partes (“escreva primeiro as seções 1 a 3”). **Verifique:** a resposta agora termina de forma normal, não no meio de uma frase.

## Sintoma 5: “Ele se repete ou se contradiz”

**Causa provável.** As mensagens anteriores contêm as duas versões de uma decisão (rascunho um e rascunho dois), e o modelo não tem motivo para preferir a mais recente.

**Correção:** Diga qual é a final: “Ignore o rascunho 1. A versão 3 é a atual.” Ou comece um chat novo só com o texto final.

## Exemplo resolvido: qual o tamanho de um chat de 20 turnos?

Suposições (nossas, para ilustrar): as suas mensagens têm em média 80 palavras, as respostas têm em média 250 palavras, você colou um documento de 6.000 palavras, e 100 tokens equivalem a cerca de 75 palavras em inglês (o [artigo de ajuda](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) da OpenAI). Os tokenizadores reais variam, então trate como uma estimativa.

- Palavras por turno: 80 + 250 = 330, então 20 turnos dão 6.600 palavras.
- Some o documento: 6.600 + 6.000 = 12.600 palavras.
- Tokens: 12.600 / 0,75 = **16.800 tokens**.

Se a janela do seu modelo for de 200.000 tokens, isso é 8,4%. Nada saiu da janela. Então o “esqueceu” aqui é questão de atenção e bagunça, não de capacidade. Reduzir o documento à única seção relevante, de 1.500 palavras, cortaria o total para 8.100 palavras, cerca de 10.800 tokens.

## Erros comuns

- Começar a resposta com “a janela encheu” antes de medir.
- Continuar um chat que mistura vários trabalhos.
- Colar um relatório inteiro para uma pergunta sobre uma tabela.
- Confiar em um resumo de transição sem lê-lo.
- Supor que uma janela grande anunciada significa qualidade igual em toda ela.

## Para se aprofundar

**Custo e velocidade.** Cada turno reenvia todo o histórico, então um chat longo custa mais a cada turno e responde mais devagar. Se a parte inicial é idêntica entre as requisições, o [prompt caching](@guide:caching) pode baratear esse prefixo repetido.

**Ferramentas e resultados de busca.** Os agentes enchem a janela com a saída das ferramentas. Peça resultados pequenos às ferramentas e apague ou resuma os antigos.

**Recuperação em vez de colar.** Se você continua precisando de partes de um grande conjunto de textos, o [RAG](@guide:rag) envia só os trechos relevantes a cada vez.

**Quando o nosso conselho não se aplica:** se a sua ferramenta gerencia o contexto por você (resumos automáticos, recursos de memória), alguns passos já estão feitos. Consulte a documentação dela. O número de 20 turnos e o limite de 200 palavras são hábitos que funcionam para nós, não especificações.

## Perguntas frequentes

### Como sei quantos tokens usei?

Use o contador de tokens do seu provedor ou o campo de uso na resposta da API. Os apps de chat muitas vezes não mostram nada, então estime: 100 tokens equivalem a cerca de 75 palavras em inglês.

### Devo sempre começar um chat novo para cada tarefa?

Para tarefas sem relação, sim. Para uma tarefa conectada, mantenha um só chat e resuma quando ele ficar longo.

### Uma janela maior resolve o esquecimento?

Ela tira o limite rígido, não os problemas de atenção. Posição e bagunça ainda importam, então mantenha as entradas focadas.

### Onde devo pôr a minha pergunta em um prompt longo?

Junto do material, ou repetida depois dele. Confira qual funciona melhor na sua própria tarefa.

### O resumo de transição é seguro para dados privados?

Ele copia tudo o que o chat continha. Retire o que você não colaria em uma ferramenta nova. Veja [como usar IA com segurança](@guide:safety).

## Fontes

Última conferência: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

A conta de tokens é uma estimativa nossa a partir das suposições indicadas, não uma medição.

## Relacionados

- [Janela de contexto explicada](@guide:context)
- [O que são tokens](@guide:tokens)
- [Prompt caching explicado](@guide:caching)
- [RAG para iniciantes](@guide:rag)
- [Monte um RAG pequeno e teste](@res:rag)

## Checklist para imprimir {#print}

### Antes de colar

- [ ] Preciso do documento inteiro ou só de uma seção?
- [ ] Tirei o texto de enchimento (cabeçalhos, assinaturas, texto repetido)?
- [ ] Escrevi o objetivo e o formato da saída em uma ou duas frases?
- [ ] A pergunta está junto do material, ou repetida depois dele?

### Durante um chat longo

- [ ] O assunto ainda é o mesmo? Se não for, comece um chat novo.
- [ ] O modelo parou de seguir uma instrução do início? Repita-a.
- [ ] Já passei de uns 20 turnos? Peça um resumo.
- [ ] Estou deixando espaço para uma resposta longa?

### Quando fica longo

- [ ] Usei o resumo de transição de 200 palavras e o colei como a primeira mensagem de um chat novo.
- [ ] Lembro o que enche a janela: instruções, mensagens anteriores, arquivos, resultados de ferramentas e a resposta.
- [ ] Conferi a documentação do meu modelo, porque os tamanhos de janela variam e mudam com frequência.
