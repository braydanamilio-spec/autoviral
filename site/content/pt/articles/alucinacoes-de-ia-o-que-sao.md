---
id: hallucination
title: Alucinação de IA: 7 erros que cometemos e como corrigir
description: Entenda o que é alucinação de IA, por que acontece, onde o risco é maior e quais hábitos ajudam a detectar e reduzir respostas inventadas.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: Uma tabela de decisão por nível de risco, um trecho de código que verifica citações e um conjunto de 10 perguntas de teste que transformam o conselho sobre alucinações numa rotina que você pode rodar hoje.
verified: 2026-12-02
format: mistakes
opening: generic-you-situation
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai e Vempala)|https://arxiv.org/abs/2311.14648;;Reduzir alucinações (docs da Anthropic)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 para aplicações com LLM|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
seo_title: Alucinação de IA: o que é e como evitar
---

Você pede uma fonte a um assistente de IA e ele devolve uma citação impecável, com autores, revista e ano. Você pesquisa e o artigo não existe. Isso é uma **alucinação**: uma resposta que soa fluente e confiante, mas é falsa, sem sustentação ou inventada. Pesquisadores estudam o problema há anos, como na [revisão sobre alucinação em geração de linguagem natural](https://arxiv.org/abs/2202.03629). O modelo não tem intenção de enganar: ele produziu um texto que parecia certo.

As alucinações seguem padrões, e os erros que cometemos ao lidar com elas também. Abaixo estão sete erros que repetimos o tempo todo. Para cada um: o que acontece, por que acontece e como corrigir.

## Erros sobre o que parece certo (1 a 3)

### Erro 1: tratar o fluente como verdadeiro

**O que acontece:** um parágrafo liso e confiante vai parar em um relatório sem nenhuma conferência.

**Por quê:** um modelo de linguagem é treinado para prever o próximo texto plausível. O trabalho central dele é produzir texto **plausível**, não conferir texto **verdadeiro**, e ele usa o mesmo tom seguro para fatos que conhece bem e para fatos que lembra pela metade. O conhecimento também é comprimido, não guardado como um banco de dados organizado, então detalhes raros podem ficar borrados ou faltar, e existe uma data de corte do conhecimento.

**Correção:** trate toda resposta como um rascunho a verificar. Comece pelas afirmações mais fáceis de forjar: nomes, números, datas, citações e links.

### Erro 2: confiar numa referência só porque ela parece uma referência

**O que acontece:** guardamos uma referência porque ela tem autor, revista e formato de DOI plausíveis.

**Por quê:** o *formato* de uma citação é fácil de imitar sem nenhum artigo de verdade por trás. Quando falta informação ao modelo, as lacunas são preenchidas com algo que se encaixa no padrão de uma resposta.

**Correção:** pesquise o título e o autor em uma biblioteca, base de dados ou no site da editora (no Brasil, o Google Acadêmico, o SciELO ou o Portal de Periódicos da Capes ajudam). Se não achar, presuma que não é real. Abra cada link e leia o trecho que deveria sustentar a afirmação.

### Erro 3: fazer perguntas indutoras

**O que acontece:** perguntamos “O que dizia o relatório de 2019 de X sobre Y?” e recebemos um resumo detalhado de um relatório que nunca existiu.

**Por quê:** a pergunta já pressupõe o relatório, então o modelo constrói em cima da premissa em vez de contestá-la.

**Correção:** pergunte de forma neutra (“Existe um relatório de 2019 de X sobre Y?”) e permita a recusa: “Se você não tiver certeza, diga. Não invente fontes.”

## Erros sobre acompanhamento e fontes (4 e 5)

### Erro 4: contar com o “Você tem certeza?”

**O que acontece:** insistimos, e o modelo pede desculpas e muda uma resposta correta, ou defende uma errada.

**Por quê:** uma segunda resposta é outra geração de texto plausível, não uma auditoria da primeira.

**Correção:** peça a base: “Cite a frase do texto que sustenta isso.” Ou refaça a pergunta de outro jeito. Se a resposta muda entre as tentativas, trate-a como incerta. Melhor ainda: confira em uma fonte independente.

### Erro 5: não entregar o texto-fonte ao modelo

**O que acontece:** perguntamos sobre um documento de memória e recebemos um resumo confiante que diz algo que o documento não diz.

**Por quê:** sem material em que se apoiar, o modelo recorre a padrões gerais.

**Correção:** forneça o texto e mande o modelo responder só a partir dele:

```
Responda usando somente o texto entre as tags <documento>.
Se a resposta não estiver no texto, diga "Não consta no documento."
Cite a frase que você usou.

<documento>
...cole o texto aqui...
</documento>
```

Quando a fonte é grande demais para colar, a [geração aumentada por recuperação (RAG)](@guide:rag) busca os trechos relevantes automaticamente. Em colagens longas, lembre-se do limite da [janela de contexto](@guide:context) e de que entradas longas podem ser aproveitadas de forma desigual. Um pedido vago também convida ao enchimento, então estreite a tarefa como explicamos em [como escrever melhores prompts](@guide:prompts).

## Erros sobre quanto conferir (6 e 7)

### Erro 6: achar que a busca na web torna tudo seguro

**O que acontece:** o assistente mostra fontes e paramos de conferir.

**Por quê:** um assistente com busca pode ler errado uma página, resumir demais ou citar uma fonte que não sustenta a afirmação.

**Correção:** abra as fontes e leia o trecho relevante. Prefira respostas que mostram as fontes e ajuste o esforço ao que está em jogo:

| Situação | Rotina mínima | Contrapartida |
| --- | --- | --- |
| Ideias, reescrita de um texto seu | Passar o olho | Rápido, pouca proteção |
| Fatos para uma nota interna | Abrir todas as fontes, conferir números por amostragem | Minutos por página |
| Respostas sobre um documento longo | Pedido com citação primeiro mais checagem de texto (abaixo) | Prompts maiores, mais [tokens](@guide:tokens) |
| Publicação, tema jurídico, médico ou financeiro | Fonte primária mais uma pessoa qualificada | O mais lento, e o único seguro |

### Erro 7: conferir só a primeira afirmação

**O que acontece:** a frase de abertura confere, então as dez seguintes passam sem checagem.

**Por quê:** em respostas longas e de vários passos, pequenos erros do início se propagam, e números, estatísticas e detalhes obscuros são justamente onde valores plausíveis, porém errados, se escondem.

**Correção:** use uma passada simples. Marque cada afirmação verificável como **conferida**, **não conferida** ou **removida**, verifique em uma fonte primária, troque o que não der para verificar por uma ressalva ou apague, e guarde uma anotação das fontes.

## Para se aprofundar: o piso não é zero

Um resultado teórico de [Kalai e Vempala](https://arxiv.org/abs/2311.14648) argumenta que um modelo de linguagem estatisticamente calibrado precisa alucinar em fatos “arbitrários”, que não podem ser deduzidos dos dados de treinamento, em uma taxa próxima à dos fatos que aparecem uma única vez no treinamento. Em palavras simples: **fatos isolados (a data de fundação de uma empresa pequena, o número de página de um artigo menor) são o ponto em que o chute já vem embutido.** Veja isso como motivo de cautela, não como uma medição de qualquer produto.

O [guia de alucinações da Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) lista os mesmos movimentos centrais: permitir o “não sei”, extrair primeiro citações literais e fazer cada afirmação citar uma passagem. Ele afirma que isso reduz as alucinações, mas não as elimina. O [OWASP Top 10 para aplicações com LLM](https://genai.owasp.org/llm-top-10/) trata a desinformação como uma categoria de risco própria, e, para hábitos seguros além dos fatos, veja [como usar IA com segurança](@guide:safety).

### Verifique as citações, não a impressão

Um modelo pode inventar uma “citação”. Este pequeno script (Python puro, sem bibliotecas) aponta qualquer citação que não esteja no seu texto:

```python
# Substitua documento.txt e a lista de citações.
documento = open("documento.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # ignora espaços e maiúsculas

citacoes = [
    "cole a citação 1 da resposta da IA",
    "cole a citação 2 da resposta da IA",
]
for c in citacoes:
    status = "ENCONTRADA" if norm(c) in norm(documento) else "NÃO ENCONTRADA - trate como inventada"
    print(f"{status}: {c[:60]}")
```

### Um conjunto de 10 perguntas-teste para a sua área

Escreva dez perguntas cujas respostas você já conhece: quatro fatos comuns, três obscuros, duas com premissa falsa (um relatório que não existe) e uma que peça uma citação. Rode no assistente que você usa, registre certo, errado e “admitiu não saber”, e repita depois de uma troca de modelo. Essa é a sua própria medição, então você não precisa da nota de ninguém.

**Quando isto não se aplica:** na escrita criativa, na ficção ou no brainstorming, o conteúdo “inventado” é o objetivo e verificar não tem sentido. Em tarefas com um verificador determinístico (código com testes, contas que você pode refazer), rode o verificador em vez de uma rotina manual.

Quer uma versão para imprimir? Baixe o [checklist gratuito de checagem de fatos de IA](@res:hallucination) logo abaixo.

## Principais pontos

- Alucinação é uma saída fluente e confiante que é falsa ou sem sustentação.
- Os modelos preveem texto plausível, então podem preencher lacunas com detalhes inventados.
- O risco cresce em fatos obscuros, números, citações e eventos recentes.
- Confira os detalhes, abra as fontes e cruze as afirmações importantes.
- Reduza o risco fornecendo o texto-fonte, permitindo o “não sei”, estreitando as tarefas e verificando na proporção do que está em jogo.

## Fontes

**Última conferência: 2026-12-02.**

- [Survey of Hallucination in Natural Language Generation, Ji et al.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai e Vempala](https://arxiv.org/abs/2311.14648)
- [Reduzir alucinações, docs da Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 para aplicações com LLM (LLM09 Desinformação)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Perguntas frequentes

### Alucinação significa que a IA está mentindo?

Não. Mentir exige intenção. O modelo produz um texto que se encaixa em padrões, e às vezes esse texto está errado. O efeito para você é parecido, porém, e por isso a verificação continua importante.

### Os modelos novos vão parar de alucinar por completo?

As empresas trabalham para reduzir as alucinações, mas não é prudente presumir que elas acabaram. Trate qualquer modelo como capaz de errar e consulte a documentação atual para conhecer as limitações já reconhecidas.

### Perguntar “Você tem certeza?” corrige uma resposta errada?

Não de forma confiável. O modelo pode mudar uma resposta certa ou defender uma errada. É melhor pedir que ele cite o trecho do seu texto-fonte ou conferir a afirmação em uma fonte independente.

### Usar a pesquisa na web basta para evitar alucinações?

Ajuda, mas não é garantia. O assistente pode ler errado uma página ou citar uma fonte que não sustenta a afirmação. Abra as fontes e leia o trecho relevante.

### Posso confiar na IA para resumir os meus próprios documentos?

Resumos de um texto que você fornece costumam ter risco menor do que respostas dadas de memória, mas erros acontecem, como perder nuances ou acrescentar detalhes. Confira os pontos principais com o original.
