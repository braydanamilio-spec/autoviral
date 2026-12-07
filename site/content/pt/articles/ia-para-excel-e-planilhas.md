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
value: Uma tabela de decisão para buscas (PROCV, PROCX e ÍNDICE/CORRESP) com fórmulas em português do Brasil prontas para copiar, três verificações de conciliação e os casos de falha silenciosa (correspondência aproximada, números como texto, SEERRO) em que fórmulas de IA parecem certas e estão erradas.
verified: 2026-12-02
format: troubleshooting
opening: myth
---

**Mito: se a IA escreveu a fórmula e o Excel mostrou um número, o número está certo.** Não está. O Excel só confere se a fórmula é válida, não se ela significa o que você queria dizer. Uma fórmula pode rodar sem erro e ainda assim somar as linhas erradas, ignorar nomes com espaço no fim ou arredondar cedo demais. **IA para Excel** é ótima para explicar e rascunhar, e pouco confiável como juíza do próprio trabalho.

Por isso esta página segue o jeito como o problema chega: por sintoma. Ache o que você está vendo, percorra as causas prováveis em ordem, confirme cada uma com um teste rápido e só então aplique a correção. Vale para Excel, Google Planilhas e programas parecidos.

| O que você vê | Vá para |
| --- | --- |
| `#VALOR!` em muitas linhas | Sintoma 1 |
| Total que está errado em silêncio, ou certo só na linha 2 | Sintoma 2 |
| `#N/D`, `#NOME?` ou fórmula colada que o Excel recusa | Sintoma 3 |
| Nenhum erro, mas você não confia no resultado | Prove a correção |

## Antes de tudo: o que entregar ao assistente

O modelo não enxerga o seu arquivo. Sem contexto, ele chuta colunas, intervalos e tipos de dado. Entregue isto, com valores fictícios no lugar dos reais:

```text
Uso o Excel do Microsoft 365 em português do Brasil (separador de argumentos: ponto e vírgula).
Aba "Vendas": coluna A com código do produto (texto), coluna B com quantidade (número, algumas vazias).
Aba "Preços": código na A, preço unitário na B. A coluna C deve mostrar quantidade x preço
e ficar vazia quando a quantidade estiver em branco.
Fórmula atual: [cole aqui]. Erro exibido: [mensagem exata].
Explique o que está errado, dê a fórmula corrigida para a linha 2 e três casos de teste que eu consiga conferir de cabeça.
```

A última frase é a mais importante: ela obriga o assistente a dizer como é uma resposta certa. Envie no máximo dez linhas anonimizadas, troque nomes, e-mails e valores, veja as configurações de dados da ferramenta (a OpenAI explica as opções no [FAQ do plano gratuito do ChatGPT](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq)) e siga as regras da sua empresa; o guia de [uso seguro de IA](@guide:safety) detalha o que nunca colar. Para entender por que contexto muda o resultado, veja [como escrever melhores prompts](@guide:prompts).

Sobre IA dentro do programa: o [Copilot no Excel](https://support.microsoft.com/pt-br/excel/copilot/frequently-asked-questions-about-copilot-in-excel) exige assinatura qualificada, e a [ajuda do Gemini no Google Planilhas](https://support.google.com/docs/answer/14356410) mostra como pedir fórmulas pelo painel. As condições mudam por plano, conta e país (verificado em 2026-12-02), então confirme nas páginas oficiais. Sem nenhum dos dois, um chat gratuito resolve: veja o [fluxo com ferramentas grátis](@guide:free-workflow).

## Sintoma 1: `#VALOR!` em muitas linhas

**Causas prováveis, das mais comuns para as menos**

1. Uma fórmula anterior devolve `""` (texto vazio). Texto não multiplica, e o resultado é `#VALOR!`. Uma coluna inteira com erro, num relatório mensal, muitas vezes se resume a isso.
2. Números gravados como texto, típico de arquivo CSV importado de outro sistema.
3. Espaço comum ou espaço não separável dentro da célula do número.
4. Um intervalo onde a função esperava um valor único.

**Como confirmar:** Clique numa célula com erro e use Fórmulas > Avaliar Fórmula (a Microsoft descreve o recurso em [Evaluate a nested formula one step at a time](https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time)), que executa a conta por etapas e mostra em que ponto aparece o texto ou o erro. Para contar números gravados como texto (ajuste o intervalo):

```
=SOMARPRODUTO((B2:B100<>"")*NÃO(ÉNÚM(B2:B100)))
```

Qualquer resultado acima de 0 indica texto onde deveria haver número.

**Correção:** Na causa 1, devolva 0 em vez de `""` e esconda os zeros com formato de número, ou proteja quem consome: `=SE(C2="";"";C2*D2)`. Nas causas 2 e 3, converta numa coluna auxiliar (`=VALOR(ARRUMAR(SUBSTITUIR(B2;CARACT(160);"")))`) e aponte a fórmula para ela. Se o arquivo veio com vírgula decimal diferente da sua configuração, a conversão também falha: confira o separador.

## Sintoma 2: o total está errado, ou só a linha 2 parece certa

Não aparece erro nenhum, e é por isso que este é o perigoso.

**Causas prováveis**

1. Nomes com espaço no fim: `SOMASES` não casa “Padaria Central ” com “Padaria Central”.
2. Intervalo que para antes das linhas novas, ou referências de coluna inteira misturadas com intervalos fixos.
3. Arredondamento feito cedo demais, acumulando pequenas diferenças.
4. Duplicatas contadas duas vezes, ou células vazias tratadas como zero quando deveriam ser ignoradas.
5. Busca com `PROCV` sem o quarto argumento: sem `FALSO`, a correspondência é aproximada e exige a primeira coluna ordenada, então o valor devolvido parece plausível e está errado.

**Como confirmar:** Filtre um cliente e some os valores à mão. Depois teste as linhas de borda: uma célula vazia, uma duplicata, um valor negativo, um texto, um cliente sem pedidos (aparece 0 ou um erro?).

**Correção:** Limpe os nomes numa coluna auxiliar com `=ARRUMAR(A2)`, converta a base numa Tabela (Ctrl+T) para que linhas novas entrem sozinhas, arredonde uma vez só, no fim, e acrescente `FALSO` ao `PROCV`. Peça ao assistente “uma versão que um iniciante consiga manter” em vez de uma fórmula de uma linha só, cheia de truques.

## Sintoma 3: `#N/D`, `#NOME?` ou a fórmula é recusada

**Causas prováveis**

1. **`#NOME?` ou recusa** por função que a sua versão não tem. O `PROCX` existe no Microsoft 365 e no Excel 2021, mas não no 2016 nem no 2019.
2. **Nome em inglês.** `VLOOKUP` e `SUMIFS` colados num Excel em português dão `#NOME?`; o programa espera `PROCV` e `SOMASES`.
3. **Separador.** No Excel em português do Brasil, os argumentos vão separados por ponto e vírgula. Fórmula colada com vírgulas é rejeitada só por isso.
4. **`#N/D`** em busca exata que não acha a chave: espaço no fim, ou número de um lado e texto do outro.
5. Argumentos em ordem trocada, erro que os modelos às vezes cometem.

**Como confirmar:** Diga ao assistente a sua versão e o separador, e peça uma alternativa com `ÍNDICE`/`CORRESP` se o `PROCX` for o problema. Teste a chave dos dois lados com `=ÉNÚM(A2)`.

**Correção:** Use a função compatível, troque vírgulas por ponto e vírgula, limpe as colunas de chave. Esta é a equivalência que mais salva tempo:

```
PROCV exato:     =PROCV(A2;Preços!A:B;2;FALSO)
PROCX:           =PROCX(A2;Preços!A:A;Preços!B:B;"sem preço")
ÍNDICE/CORRESP:  =ÍNDICE(Preços!B:B;CORRESP(A2;Preços!A:A;0))
Só trata o #N/D: =SE.NÃO.DISP(PROCV(A2;Preços!A:B;2;FALSO);"sem preço")
```

Evite embrulhar tudo em `SEERRO`: ele esconde qualquer erro, inclusive os que você precisava ver. `SE.NÃO.DISP` só trata o `#N/D`.

## Prove a correção: células que não confiam no autor

Não importa quem escreveu a fórmula, acrescente um segundo método independente. Se a coluna F traz o total por cliente calculado com `SOMASES` a partir da aba Pedidos:

```
=SE(ARRED(SOMA(Pedidos!C:C)-SOMA(F2:F50);2)=0;"OK";"DIVERGE")
```

Cliente faltando na lista ou nome com espaço sobrando faz a célula mostrar DIVERGE. Mantenha uma aba de dados brutos que você nunca edita, monte as fórmulas em outra, pinte entradas e fórmulas de cores diferentes e registre em um comentário o propósito das fórmulas complexas. Se, depois de a IA explicar, você não consegue explicar a fórmula a um colega, simplifique.

## Para se aprofundar: qual ferramenta, e quando isto não vale

Pergunte ao assistente qual abordagem cabe antes de ele escrever uma fórmula de 400 caracteres; dar função, formato e regras claras ao pedido é prática padrão, descrita nas [boas práticas de prompt da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices). Contexto demais ou de menos também pesa, tema de [janela de contexto](@guide:context).

| Necessidade | Use | Troca |
| --- | --- | --- |
| Cálculo pontual | Fórmula | Rápido, mas a lógica fica escondida nas células |
| Limpeza repetida de importações bagunçadas | Power Query (Obter e Transformar) | Passos repetíveis; exige aprender |
| Rotinas grandes ou recorrentes | Script ou banco de dados | Mais preparo, teste mais fácil |

Outros riscos: funções voláteis que deixam arquivos grandes lentos e “correções” da IA que mudam um intervalo ou um arredondamento sem avisar. Resposta confiante e errada é exatamente o padrão das [alucinações](@guide:hallucination).

**Quando isto não se aplica:** Se a planilha alimenta balanço, auditoria ou números regulados, o processo de revisão e controle de mudanças da sua empresa vem primeiro, e a sugestão da IA é só rascunho. Para uma lista pessoal feita uma vez, esse nível de conferência é exagero.

## Próximo passo

Salve o nosso [checklist de checagem de fatos em IA](@res:hallucination) e deixe ao lado da planilha em que você está trabalhando. As perguntas são as que mantêm honestas as fórmulas feitas com IA: de onde isso veio, dá para confirmar por um segundo caminho e o que acontece nas bordas.

## Principais pontos

- Fórmula que devolve número não prova que o número está certo.
- Parta do sintoma, siga as causas em ordem e confirme cada uma com um teste rápido.
- Informe versão, idioma, conteúdo das colunas e a mensagem de erro exata, e peça casos de teste.
- Acrescente uma célula de conciliação e anonimize os dados que enviar.

## Perguntas frequentes
### A IA consegue corrigir fórmulas do Excel?

Em geral, sim: se você enviar a fórmula, o erro e a descrição das colunas, ela explica por que falha e sugere uma versão corrigida. Ela não vê o seu arquivo, então teste o resultado em linhas que você consegue calcular à mão.

### É seguro enviar minha planilha para uma ferramenta de IA?

Não sem pensar. Planilhas costumam ter dados pessoais ou confidenciais. Use amostras anonimizadas, confira as configurações de dados da ferramenta e siga a política da sua empresa. Para arquivos sensíveis, use só ferramentas aprovadas pela organização.

### Qual é a melhor IA para Excel?

Depende do seu caso. Assistentes integrados, como o Copilot, atuam na pasta de trabalho real quando estão disponíveis; chats gerais são flexíveis e bons para explicar fórmulas. Disponibilidade e limites mudam, então consulte a ajuda oficial e teste com um exemplo pequeno.

### Por que a fórmula da IA não funciona no meu Excel?

Motivos comuns: falta de contexto sobre o layout, função que a sua versão não tem, nome em inglês, vírgula no lugar de ponto e vírgula, argumentos em ordem trocada ou dados gravados como texto. Dê mais detalhes e peça casos de teste.

### A IA limpa dados bagunçados no Excel?

Ela sugere fórmulas, funções de texto ou passos para separar, aparar e padronizar colunas. Aplique primeiro numa cópia e compare uma amostra com o original antes de substituir qualquer coisa.
