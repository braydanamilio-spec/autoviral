---
id: ai-for-excel
title: IA para Excel: corrija fórmulas e confira o resultado
description: Aprenda a usar IA para Excel e Google Planilhas: explicar e corrigir fórmulas, limpar dados e conferir cada resultado antes de confiar nele.
date: 2026-12-18
publish_at: 2026-12-18T12:00
order: 114
category: workflows
tags: Excel|planilhas|fórmulas
tagkeys: excel|spreadsheets|formulas
flow: Descrever o problema>Pedir explicação da fórmula>Aplicar a correção>Testar numa amostra>Documentar
glance: Melhor uso=explicar, corrigir e documentar fórmulas|Risco=fórmula que parece certa e calcula errado|Regra=testar com casos que você sabe o resultado
anchors: IA para Excel|IA no Excel|IA para planilhas|corrigir fórmulas com IA
sources: Perguntas frequentes sobre o Copilot no Excel (Microsoft)|https://support.microsoft.com/pt-br/excel/copilot/frequently-asked-questions-about-copilot-in-excel;;Gemini no Google Planilhas (ajuda do Google)|https://support.google.com/docs/answer/14356410;;Perguntas frequentes do plano gratuito do ChatGPT|https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq
related: prompts, hallucination, free-workflow, safety
level: Iniciante
value: A lookup decision table (PROCV vs PROCX vs INDICE/CORRESP) with copy-paste pt-BR formulas, three reconciliation checks, and the silent-failure cases (approximate match, text numbers, SEERRO) where AI formulas look right but are wrong.
verified: 2026-12-02
---

O Thiago recebeu uma planilha de vendas que o antigo responsável deixou para trás. Na coluna de preços, uma fórmula de PROCV devolvia valores que "pareciam ok", mas o total do mês não batia com o relatório do financeiro. Em vez de passar a tarde caçando o erro, ele colou a fórmula em um assistente de IA e pediu duas coisas: que explicasse o que ela fazia e onde podia estar errada. Em um minuto, apareceu o culpado: faltava o último argumento do PROCV, e a busca estava sendo feita de forma aproximada.

Esse é o uso mais valioso de **IA para Excel**: não adivinhar números por você, mas explicar, corrigir e documentar fórmulas que você consegue testar. Neste guia, você vai ver como pedir bem, como validar o resultado, o que mudou com os recursos de IA dentro do próprio Excel e do Google Planilhas e quais cuidados tomar com dados sensíveis.

## O que a IA faz bem em planilhas

Assistentes de IA são bons em tarefas de linguagem, e fórmulas são, em boa parte, linguagem. Em geral, ajudam em:

- **Explicar** uma fórmula longa em português simples, passo a passo.
- **Escrever** uma fórmula a partir de uma descrição ("some as vendas do vendedor da coluna A quando o mês for janeiro").
- **Corrigir** erros como `#N/D`, `#VALOR!`, `#REF!` e `#DIV/0!`.
- **Sugerir alternativas**, como trocar PROCV por PROCX ou por ÍNDICE com CORRESP.
- **Documentar** a lógica da planilha para o próximo usuário.
- **Planejar a limpeza** de dados: separar nomes, padronizar datas, remover espaços extras.

Onde ela é fraca: fazer contas grandes de cabeça, "enxergar" uma planilha que você não mostrou, e afirmar com confiança uma fórmula que parece certa e calcula errado. É a mesma [alucinação](@guide:hallucination) de sempre, só que com cara de matemática.

## Dois caminhos: dentro da planilha ou no chat

### IA integrada ao programa

O Microsoft Excel tem o Copilot, e o Google Planilhas tem o Gemini. Ambos funcionam dentro da planilha, mas **a disponibilidade depende de assinatura, tipo de conta e país**. Segundo a [ajuda da Microsoft](https://support.microsoft.com/pt-br/excel/copilot/frequently-asked-questions-about-copilot-in-excel) (verificada em 2026-12-02), o Copilot no Excel exige uma assinatura qualificada, como certos planos do Microsoft 365 com créditos de IA, o Microsoft 365 Premium ou uma assinatura comercial do Copilot, e a disponibilidade varia conforme a licença. No Google, a [página de ajuda do Gemini no Planilhas](https://support.google.com/docs/answer/14356410) explica como pedir fórmulas pelo painel. Como esses requisitos mudam, confirme na página oficial o que vale para a sua conta.

### Assistente de chat

Qualquer assistente de chat consegue ajudar se você colar a fórmula, descrever as colunas e dar alguns exemplos de linhas. A vantagem é que funciona com qualquer versão do programa e você controla o que compartilha. A desvantagem é que a IA não vê o arquivo, então depende da qualidade da sua descrição. Há opções gratuitas nos assistentes mais conhecidos, como o plano gratuito do [ChatGPT](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq); veja nossa lista de [ferramentas de IA grátis](@guide:free-workflow).

## Passo a passo: corrigindo uma fórmula quebrada

Siga este roteiro, usando o caso do Thiago como exemplo.

1. **Isole o problema.** Identifique a célula e anote o que ela deveria mostrar e o que mostra.
2. **Copie a fórmula como texto.** Por exemplo, `=PROCV(A2;Preços!A:B;2)`. No Excel em português do Brasil, os argumentos são separados por ponto e vírgula.
3. **Descreva a estrutura.** Diga quais colunas existem, em que aba estão os dados e como as informações são organizadas. Use dados fictícios se os reais forem sensíveis.
4. **Peça duas coisas: explicação e hipóteses de erro.** "Explique esta fórmula e liste as causas mais prováveis de o resultado estar errado."
5. **Peça a correção com justificativa.** "Mostre a fórmula corrigida e explique o que mudou."
6. **Teste em uma amostra.** Aplique a nova fórmula em poucas linhas cujo resultado você conhece.
7. **Documente.** Anote em um comentário da célula o que a fórmula faz.

No exemplo, a correção foi acrescentar o argumento que exige correspondência exata (`FALSO`) ao PROCV. Sem ele, a função usa correspondência aproximada, que pressupõe a primeira coluna ordenada e pode devolver valores errados sem avisar. Essa é uma característica documentada do PROCV e justamente o tipo de armadilha que a IA costuma explicar bem.

### Modelo de pedido

Um pedido bem montado economiza várias rodadas. Para aprender a estruturar, veja nosso guia de [como escrever melhores prompts](@guide:prompts):

> Atue como especialista em Excel. Tenho uma aba "Vendas" com colunas A (código do produto), B (quantidade) e C (preço). Na aba "Preços" a coluna A tem o código e a B o preço. Esta fórmula está devolvendo valores errados: `=PROCV(A2;Preços!A:B;2)`. Explique o que ela faz, aponte o que pode estar errado e sugira uma versão corrigida. Use ponto e vírgula como separador.

## Como conferir o resultado (sem pular essa parte)

A fórmula "rodar sem erro" não significa "estar certa". Faça pelo menos três verificações:

- **Teste de bolso.** Escolha três linhas, calcule o resultado à mão e compare.
- **Teste de total.** Some o resultado por outro caminho (uma tabela dinâmica, por exemplo) e veja se os totais batem.
- **Teste de borda.** Veja o que acontece com célula vazia, texto no lugar de número e valor repetido.

Desconfie especialmente de números armazenados como texto, de datas em formatos misturados (dia/mês versus mês/dia) e de separadores decimais diferentes, comuns em arquivos vindos de outros sistemas.

## Tabela: tipo de problema e como a IA ajuda

| Problema | Exemplo | Como pedir | Como conferir |
| --- | --- | --- | --- |
| Fórmula confusa | SE aninhado enorme | "Explique em etapas" | Testar cada condição isolada |
| Erro #N/D | PROCV não encontra | "Liste causas do #N/D" | Conferir espaços e tipos de dados |
| Limpeza de dados | Nomes juntos em uma coluna | "Sugira fórmulas para separar" | Comparar com linhas conhecidas |
| Soma condicional | Total por vendedor | "Use SOMASES" | Comparar com tabela dinâmica |
| Documentação | Planilha herdada | "Descreva a lógica das abas" | Revisar com quem conhece o processo |

## Boas práticas de segurança e privacidade

Planilhas guardam dados de clientes, salários e números de negócios. Antes de colar qualquer coisa em um assistente, pergunte-se se esses dados poderiam estar ali. Prefira:

- trocar nomes e valores reais por exemplos fictícios;
- enviar apenas as linhas e colunas necessárias;
- ler a política de dados do serviço e as configurações de privacidade;
- seguir as regras da sua empresa sobre ferramentas de IA.

Mais orientações em nosso guia de [uso seguro de IA](@guide:safety). Em caso de dúvida sobre o que este site cobre e o que não cobre, consulte o [aviso legal](@page:disclaimer).

## Limitações para manter em mente

- A IA pode inventar funções que não existem ou misturar nomes em inglês e em português. Se o Excel disser que o nome é inválido, confira o nome da função na ajuda oficial.
- Fórmulas novas, como as de matrizes dinâmicas, podem não existir em versões antigas do programa.
- Recursos de IA integrados mudam e podem demorar a chegar a todos os países, idiomas e planos.
- Decisões financeiras e relatórios oficiais exigem revisão humana.

## Para ir mais fundo: a busca que parece certa e erra em silêncio

O erro do Thiago é o mais caro de todos porque não mostra `#N/D`: devolve um número plausível. Estas são as quatro formas de buscar um preço, em português do Brasil (separador `;`). Troque abas e colunas pelas suas.

```
PROCV exato:    =PROCV(A2;Preços!A:B;2;FALSO)
PROCX:          =PROCX(A2;Preços!A:A;Preços!B:B;"sem preço")
ÍNDICE/CORRESP: =ÍNDICE(Preços!B:B;CORRESP(A2;Preços!A:A;0))
Só trata o #N/D: =SE.NÃO.DISP(PROCV(A2;Preços!A:B;2;FALSO);"sem preço")
```

| Situação | Melhor escolha | Troca |
| --- | --- | --- |
| Arquivo será aberto em versões antigas do Excel | ÍNDICE/CORRESP | Mais longa de ler |
| Excel recente, busca simples | PROCX (correspondência exata por padrão) | Pode não existir em versão antiga |
| Coluna de retorno fica à esquerda da chave | PROCX ou ÍNDICE/CORRESP | PROCV só olha para a direita |
| Tabela pequena e fixa | PROCV com `FALSO` | Quebra se alguém inserir colunas |

**Três conferências de conciliação** (rode depois de qualquer fórmula que a IA escreveu):

1. **Total por outro caminho:** `=SOMARPRODUTO(B2:B100;C2:C100)` deve bater com a soma das linhas calculadas.
2. **Números gravados como texto:** `=CONT.VALORES(B2:B100)-CONT.NÚM(B2:B100)` deve dar 0. Qualquer valor acima de zero indica texto onde deveria haver número.
3. **Chaves sem correspondência:** filtre as linhas que retornam "sem preço" e olhe espaços extras ou códigos digitados diferente.

**Falhas silenciosas a procurar:**

- **Correspondência aproximada.** PROCV sem o quarto argumento assume aproximada e exige a primeira coluna ordenada.
- **SEERRO como tapete.** `SEERRO` esconde qualquer erro, inclusive os que você precisava ver. Prefira `SE.NÃO.DISP`, que só trata o `#N/D`.
- **Intervalo que não acompanha os dados.** A IA escreve `B2:B100`, mas a planilha tem 400 linhas. Use tabelas do Excel ou confira o final do intervalo.
- **Nomes de função em inglês** (`VLOOKUP`, `SUMIFS`): no Excel em português eles dão `#NOME?`.

**Quando este conselho NÃO se aplica.** Para modelos financeiros, folha de pagamento, conciliação contábil ou qualquer planilha auditada, a fórmula da IA é só um rascunho: ela precisa de revisão por quem responde pelo número e, se a sua empresa exigir, de registro da mudança. E em planilhas com milhares de linhas e regras complexas, o melhor caminho pode ser Power Query ou banco de dados, não uma fórmula mais esperta.

Sempre que usar IA em números que importam, consulte o [checklist de checagem de fatos em IA](@res:hallucination) e adapte-o à sua rotina de conferência de planilhas.

## Principais pontos

- A IA é ótima para explicar, corrigir e documentar fórmulas, mas não substitui a conferência.
- Dentro do Excel ou do Planilhas, os recursos dependem de assinatura e requisitos: confirme na página oficial.
- Descreva a estrutura da planilha e dê exemplos de linhas para obter respostas melhores.
- Teste sempre com casos cujo resultado você conhece.
- Não cole dados sensíveis; troque por exemplos fictícios.

## FAQ

### A IA consegue corrigir fórmulas do Excel?

Na maioria dos casos ela explica bem o que a fórmula faz e sugere correções plausíveis. Ainda assim, a sugestão pode estar errada, por isso teste com linhas cujo resultado você conhece antes de aplicar em toda a planilha.

### O Copilot no Excel é gratuito?

O Copilot no Excel depende de assinatura e de requisitos do arquivo, conforme a página de ajuda da Microsoft. Como as condições mudam, confirme na página oficial o que vale para a sua conta e o seu país.

### Posso usar IA grátis com planilhas?

Sim. Você pode colar a fórmula e uma descrição das colunas em um assistente de chat que tenha plano gratuito. O Google Planilhas também oferece ajuda do Gemini, cuja disponibilidade depende da conta.

### Posso enviar minha planilha inteira para a IA?

Só se os dados não forem sensíveis e as regras da sua empresa e do serviço permitirem. Em geral, é melhor enviar um trecho com dados fictícios ou anonimizados, o suficiente para a IA entender a estrutura.

### Por que a fórmula da IA deu erro no meu Excel?

As causas mais comuns são separador errado (vírgula em vez de ponto e vírgula no Excel em português do Brasil), nome de função em inglês, função inexistente na sua versão e descrição incompleta da planilha. Informe sua versão e o separador ao pedir a fórmula.
