---
id: ai-summarize-documents
title: Resumir PDF com IA: de relatório longo a resumo confiável
description: Aprenda a resumir PDF com IA em etapas: preparar o arquivo, pedir o formato certo, checar números e transformar um relatório em um resumo de uma página.
date: 2026-12-23
publish_at: 2026-12-23T12:00
order: 118
category: prompting
tags: resumir PDF|documentos|prompts
tagkeys: summarize|documents|prompts
flow: Preparar o arquivo>Definir o público>Resumir por partes>Conferir com o original>Entregar em uma página
glance: Método=resumir por partes e depois juntar|Risco=número trocado ou ressalva omitida|Regra=cada afirmação importante volta ao original
anchors: resumir PDF com IA|resumir documentos com IA|resumo de PDF|resumir relatórios com IA
sources: Envio de arquivos ao Claude (ajuda)|https://support.claude.com/en/articles/8241126;;Suporte a PDF na API do Claude|https://platform.claude.com/docs/en/build-with-claude/pdf-support;;Lost in the Middle: How Language Models Use Long Contexts (arXiv)|https://arxiv.org/abs/2307.03172;;NotebookLM|https://notebooklm.google/
related: context, hallucination, prompts, rag
level: Iniciante
value: A map-reduce summarization prompt pair plus a tested shell loop that checks every number in an AI summary against the PDF text, and a rule for when not to summarize at all.
verified: 2026-12-02
---

A Patrícia tinha uma reunião às nove da manhã e um relatório anual de muitas páginas sem ter lido. Na noite anterior, ela enviou o PDF a um assistente e pediu "um resumo". Saiu um texto bonito, mas genérico: dizia que a empresa "teve um bom ano" e que havia "desafios pela frente". Ela refez o pedido, desta vez dizendo para quem era o resumo, o que importava e como queria o formato, e conseguiu algo bem diferente: uma página com decisões, números-chave e dúvidas para levar à reunião.

É isso que muda quando você aprende a **resumir PDF com IA** do jeito certo. Neste guia, você vai ver como preparar o arquivo, escolher o método (inteiro ou por partes), montar um bom pedido, conferir o resultado e entregar um resumo em que você realmente possa confiar.

## Por que resumos de IA decepcionam

Os resumos ruins quase sempre têm a mesma origem: pedidos vagos. "Resuma este documento" não diz quem vai ler, o que é importante nem quanto detalhe é necessário. A IA preenche essas lacunas sozinha e produz um texto médio.

Os outros problemas vêm da natureza dos modelos:

- **Omissão.** Em textos longos, partes do meio podem receber menos atenção e ficar de fora, efeito descrito no estudo [Lost in the Middle](https://arxiv.org/abs/2307.03172).
- **Distorção.** O resumo simplifica e, ao simplificar, pode perder ressalvas, condições e exceções.
- **Número trocado.** Valores, datas e percentuais podem ser copiados errado, principalmente de tabelas.
- **Invenção.** Quando falta informação, o modelo pode "completar" com algo plausível, o que chamamos de [alucinação](@guide:hallucination).

A boa notícia é que um processo simples reduz todos esses riscos.

## Passo 1: prepare o arquivo

Antes de enviar, olhe o PDF por um minuto.

- **O texto é selecionável?** Se você consegue marcar palavras com o mouse, ótimo. Se for um escaneamento (uma imagem de páginas), o resultado pode piorar, a menos que o serviço leia imagens. Verifique na ajuda do serviço: a [documentação do Claude sobre PDFs](https://platform.claude.com/docs/en/build-with-claude/pdf-support), por exemplo, trata de como o arquivo é processado, e esses detalhes mudam.
- **Há partes dispensáveis?** Capas, índices, anexos e avisos legais repetidos gastam espaço. Se possível, envie só o trecho que importa.
- **Há dados sensíveis?** Nomes, documentos pessoais, informações de clientes e dados confidenciais não devem ir a serviços que você não avaliou. Leia nosso guia de [uso seguro de IA](@guide:safety).
- **Você tem o direito de usar o material?** Respeite licenças e acordos de confidencialidade.

## Passo 2: escolha o método

Documentos pequenos podem ser enviados inteiros. Documentos grandes pedem outra estratégia, porque todo assistente tem um limite do que cabe de uma vez, a chamada [janela de contexto](@guide:context). Mesmo quando o arquivo cabe, respostas sobre textos muito longos podem perder detalhes.

| Situação | Método recomendado |
| --- | --- |
| Documento curto (algumas páginas) | Enviar inteiro e pedir o resumo |
| Documento médio | Enviar inteiro, mas pedir um roteiro por seções |
| Documento longo | Resumir capítulo a capítulo e depois resumir os resumos |
| Vários documentos | Resumir cada um com o mesmo modelo de pedido e comparar |

O método "por partes" tem duas etapas: primeiro você resume cada seção com o mesmo formato; depois, junta os resumos parciais e pede uma síntese. Isso dá mais controle e facilita a conferência, porque cada resumo parcial corresponde a um trecho que você sabe onde encontrar.

## Passo 3: monte um bom pedido

Um pedido eficiente tem cinco elementos: **público, objetivo, formato, limites e regra de honestidade**. Veja um modelo para adaptar. Para mais técnicas, consulte nosso guia de [prompts](@guide:prompts).

> Você vai ler um relatório e preparar um resumo para um diretor que tem cinco minutos. Com base apenas no texto enviado, entregue: (1) resumo em até cinco linhas; (2) os cinco pontos mais importantes, cada um com a página ou a seção de onde saiu; (3) decisões que o documento pede; (4) riscos e ressalvas mencionados; (5) o que o documento não esclarece. Se uma informação não estiver no texto, escreva "não informado". Não use conhecimento externo.

Repare nos detalhes: pedir a página ou a seção torna a conferência rápida; o item "o que o documento não esclarece" expõe lacunas; e a instrução "não informado" reduz invenções.

### Variações úteis

- **Para estudo:** "Crie um resumo em tópicos e cinco perguntas de revisão com gabarito."
- **Para decisão:** "Liste prós, contras e perguntas que eu deveria fazer antes de aprovar."
- **Para contratos:** "Liste prazos, valores, obrigações e condições de rescisão, citando a cláusula." Para contratos, o resumo serve apenas de apoio: a decisão exige leitura e, quando for o caso, orientação profissional.

## Passo 4: confira antes de confiar

Esta é a etapa que separa um resumo "bonito" de um resumo confiável. Use a lista abaixo:

1. **Números.** Confira cada valor, data e percentual citados contra o original.
2. **Afirmações centrais.** Para os três pontos mais importantes, abra a página indicada e leia o trecho.
3. **Ressalvas.** Procure palavras como "exceto", "desde que", "estimativa" e "sujeito a" no original e veja se o resumo manteve essas condições.
4. **Ausências.** Percorra o sumário e verifique se alguma seção relevante ficou de fora.
5. **Coerência.** Se algo parecer bom demais ou vago demais, pergunte "em que trecho está isso?"

Quando o assistente indicar uma página que não corresponde ao conteúdo, trate o resumo inteiro com mais desconfiança e refaça por partes.

## Passo 5: transforme em um brief de uma página

Com o conteúdo conferido, peça um formato final. Uma estrutura que funciona bem:

- **Contexto** (duas linhas).
- **Conclusões principais** (até cinco tópicos).
- **Números-chave** (com a fonte e a página).
- **Riscos e pontos de atenção.**
- **Próximos passos ou perguntas.**

Revise o texto com a sua voz. O resumo final é seu: se alguém perguntar de onde veio um dado, você precisa saber responder.

## Ferramentas: o que procurar

Vários assistentes aceitam envio de PDF, e algumas ferramentas, como o [NotebookLM](https://notebooklm.google/), trabalham a partir de fontes que você adiciona. Os formatos aceitos, o tamanho máximo e os recursos dependem do serviço e do plano e mudam com frequência; confira a ajuda oficial, como a [página do Claude sobre envio de arquivos](https://support.claude.com/en/articles/8241126). Para entender por que responder a partir dos seus documentos ajuda, leia sobre [RAG](@guide:rag). Outras opções sem custo estão em nosso guia de [ferramentas de IA grátis](@guide:free-workflow).

## Erros comuns

- Pedir "resuma" sem dizer para quem e para quê.
- Enviar o documento inteiro quando só um capítulo importava.
- Não pedir a localização das informações.
- Aceitar números sem conferir.
- Usar o resumo como base para decisões jurídicas, financeiras ou de saúde sem revisão humana.

## Para ir mais fundo: resumo em duas etapas e conferência automática de números

**Etapa 1, resumir cada parte (repita por capítulo, sempre com o mesmo molde):**

```
Texto da seção [NOME DA SEÇÃO, páginas X a Y] abaixo.
Com base apenas nele, devolva em tópicos: (a) afirmações centrais,
(b) todos os números com unidade e período, (c) ressalvas e condições
("exceto", "desde que", "estimativa"), (d) o que a seção deixa em aberto.
Cada tópico termina com [página]. Se não estiver no texto: "não informado".
```

**Etapa 2, juntar:** cole só os resumos parciais e peça: "Una em um brief de uma página para [PÚBLICO]. Preserve os números e as ressalvas exatamente como estão. Aponte contradições entre as seções." Manter as ressalvas dos parciais evita que a síntese as apague.

**Conferência dos números por script.** Extraia o texto do PDF (com `pdftotext -layout relatorio.pdf relatorio.txt`, do pacote Poppler), escreva em `numeros.txt` um número do resumo por linha, exatamente como aparece no relatório, e rode:

```bash
# conta quantas vezes cada número do resumo aparece no texto do PDF
while read -r n; do printf '%s -> ' "$n"; grep -c -F -- "$n" relatorio.txt; done < numeros.txt
```

Testamos esse laço com um arquivo de exemplo: número presente devolve 1 ou mais, número ausente devolve 0. Um 0 não prova erro (o formato pode diferir, como "12,5 %"), mas manda você ao trecho certo. Se `relatorio.txt` sair vazio, o PDF é imagem: o texto precisa de OCR ou de um serviço que leia imagens, e o resumo só vale depois de conferido à vista.

**Quando não resumir.** Cláusulas contratuais, bulas, laudos, normas e qualquer texto em que uma exceção muda o sentido: leia o original e use a IA só para explicar trechos específicos. Documentos de duas ou três páginas costumam ser mais rápidos de ler do que de conferir.

**Armadilhas frequentes:** tabelas extraídas em ordem errada (números trocados de coluna); notas de rodapé que contêm a condição mais importante; relatórios em que o resumo executivo diz uma coisa e o anexo outra (peça para apontar contradições); limites de arquivo e de páginas que variam por serviço e plano (veja a [ajuda do Claude sobre arquivos](https://support.claude.com/en/articles/8241126), verificada em 2026-12-02, que informa limites de tamanho e de páginas por tipo de uso).

**Quando este conselho NÃO se aplica.** Se o documento é confidencial e o serviço não está aprovado pela sua organização, nenhum método de resumo compensa o risco de enviá-lo. E se a decisão depende de um único número ou de uma única cláusula, vá direto ao trecho.

Quando a confiança no resumo importa, passe o resultado pelo [checklist de checagem de fatos em IA](@res:hallucination) antes de compartilhar com outras pessoas.

## Principais pontos

- Um bom resumo começa por um bom pedido: público, objetivo, formato, limites e regra de honestidade.
- Em documentos longos, resuma por partes e depois junte os resumos.
- Peça sempre a página ou a seção de cada ponto importante.
- Confira números, ressalvas e ausências no original.
- Não envie dados sensíveis e não use o resumo como substituto da leitura em decisões de risco.

## FAQ

### Como resumir um PDF com IA de graça?

Vários assistentes têm plano gratuito e aceitam o envio de arquivos, com limites próprios de tamanho e de uso. Confira na ajuda de cada serviço o que o plano grátis inclui, porque as regras mudam.

### A IA consegue resumir um PDF muito grande?

Depende do serviço e do tamanho do arquivo. Quando o documento ultrapassa o que cabe de uma vez, o melhor caminho é resumir por capítulos e depois pedir uma síntese dos resumos parciais.

### O resumo da IA é confiável?

Ele é um ponto de partida, não uma garantia. Pode omitir ressalvas e trocar números, por isso confira os pontos importantes no original, principalmente em decisões de risco.

### Posso enviar documentos confidenciais para a IA?

Só se as regras da sua organização e a política de dados do serviço permitirem. Na dúvida, não envie, ou remova nomes e dados sensíveis antes.

### Qual é o melhor pedido para resumir documentos?

Informe quem vai ler, o objetivo, o formato e o limite de tamanho, e peça a indicação da página de cada ponto. Inclua a regra "se não estiver no texto, escreva não informado" para reduzir invenções.
