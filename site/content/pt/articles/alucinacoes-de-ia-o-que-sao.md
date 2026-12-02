---
id: hallucination
title: Alucinação de IA: o que é e como evitar erros
description: Entenda o que é alucinação de IA, por que acontece, onde o risco é maior e quais hábitos ajudam a detectar e reduzir respostas inventadas.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
value: A stakes-based decision table, a quote-verification snippet and a 10-question probe set that turn hallucination advice into a routine you can run today.
verified: 2026-12-02
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai e Vempala)|https://arxiv.org/abs/2311.14648;;Reduzir alucinações (docs da Anthropic)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 para aplicações com LLM|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
seo_title: Alucinação de IA: o que é e como evitar
---

Você pede uma fonte a um assistente de IA e ele devolve uma citação impecável, com autores, revista e ano. Você pesquisa e o artigo não existe. Isso é uma **alucinação**: uma resposta que soa fluente e confiante, mas é falsa, sem sustentação ou inventada. Pesquisadores estudam o problema há anos, como na [revisão sobre alucinação em geração de linguagem natural](https://arxiv.org/abs/2202.03629). A **alucinação de IA** é um dos limites mais importantes de entender para quem usa essas ferramentas em qualquer coisa que importe.

A boa notícia é que alucinações não são mágica aleatória. Elas seguem padrões, e alguns hábitos pegam a maioria delas. Este guia explica em termos simples o que está acontecendo e traz uma rotina prática para detectá-las e reduzi-las.

## O que é uma alucinação de IA?

Uma alucinação é uma resposta que não se baseia na realidade nem no material que você forneceu, mas é apresentada como se fosse verdadeira. As formas mais comuns são:

- um fato, uma data ou um nome inventado
- uma citação, um link ou uma frase falsa ou errada
- uma função, uma configuração ou um comando inexistente em um software
- um resumo confiante de um documento que diz algo que o documento não diz
- uma afirmação sobre um evento que o modelo não tinha como conhecer

Note que alucinações não são mentiras no sentido humano. O modelo não tem intenção de enganar. Ele apenas produziu um texto com aparência de correto.

## Por que as alucinações acontecem

Em termos conceituais, um modelo de linguagem é treinado para prever qual texto tem mais chance de vir a seguir. Ao longo de quantidades enormes de texto, ele aprende padrões da linguagem e muito conhecimento geral. Mas a tarefa central dele é produzir um texto **plausível**, não conferir se o texto é **verdadeiro**.

Daí decorrem várias consequências:

- **Fluência não é evidência.** Uma frase bem escrita pode estar errada. O modelo usa o mesmo estilo confiante para fatos que domina e para fatos que lembra pela metade.
- **Lacunas são preenchidas.** Quando falta informação, o modelo ainda pode produzir algo que se encaixa no formato de uma resposta, como uma citação com cara de citação.
- **O conhecimento é comprimido.** O treinamento não guarda um banco de dados organizado de fatos. Detalhes raros podem ficar borrados ou ausentes.
- **O conhecimento tem data de corte.** O modelo pode não saber de eventos recentes, a menos que consiga pesquisar ou que você forneça a informação.
- **A pergunta pode empurrar para a resposta.** Se você pergunta "O que dizia o relatório de 2019 de fulano sobre tal assunto?", o modelo pode supor que o relatório existe e inventar os detalhes.

Nada disso significa que os modelos são inúteis. Significa que você deve tratar o resultado como um **rascunho a verificar**, principalmente quando há muito em jogo.

## Onde o risco é maior

Alucinações não são igualmente prováveis em todo lugar. Redobre o cuidado com:

| Área de maior risco | Por quê |
| --- | --- |
| Fatos pouco conhecidos | Há pouco material de treinamento, então o modelo chuta |
| Números, estatísticas e datas | É fácil produzir valores plausíveis, mas errados |
| Citações, links e frases | O formato é fácil de imitar sem ser real |
| Eventos recentes | O conhecimento pode estar desatualizado |
| Detalhes técnicos de nicho | Nomes exatos, parâmetros e versões se confundem com facilidade |
| Pontos jurídicos, médicos e financeiros | Erros podem causar danos reais |
| Raciocínios longos, em várias etapas | Pequenos erros iniciais se propagam |

Têm risco menor, embora nunca zero, tarefas como reescrever um texto que você forneceu, gerar ideias, formatar e explicar conceitos amplamente conhecidos.

## Como detectar alucinações

Incorpore estes hábitos à sua rotina:

1. **Procure os detalhes específicos.** Nomes, números, datas, citações e links são as afirmações que você confere primeiro.
2. **Verifique as citações você mesmo.** Pesquise o título e o autor em uma biblioteca, em uma base de dados ou no site da editora. Se não encontrar, presuma que não é real.
3. **Abra os links.** Veja se a página existe e se diz mesmo o que a resposta afirma.
4. **Cruze com uma segunda fonte.** Use uma referência confiável, a documentação oficial ou um especialista.
5. **Peça ao modelo que mostre a base.** "Que trecho do texto sustenta isso?" pode revelar uma afirmação sem apoio.
6. **Pergunte de outro jeito.** Se a resposta muda entre as tentativas, trate-a como incerta.
7. **Desconfie de respostas boas demais.** Uma resposta arrumadinha para uma pergunta vaga ou obscura merece suspeita.

Para uma rotina que dá para imprimir, use o nosso checklist gratuito de checagem de fatos no fim deste guia.

## Como reduzir as alucinações

Você não consegue eliminá-las, mas pode diminuir as chances.

### Entregue o texto-fonte ao modelo

A técnica mais forte é fornecer o material e pedir que o modelo responda **somente com base nele**. Por exemplo:

```
Responda usando apenas o texto entre as tags <documento>.
Se a resposta não estiver no texto, diga "Não encontrado no documento."
Cite a frase que você usou.

<documento>
...cole o texto aqui...
</documento>
```

Quando a fonte é grande demais para colar, uma técnica chamada **geração aumentada por recuperação** (RAG) busca os trechos relevantes automaticamente. Nosso guia de [RAG para iniciantes](@guide:rag) explica como funciona.

### Permita que ele diga "não sei"

Os modelos muitas vezes tentam ser prestativos respondendo sempre. Você pode mudar isso:

- "Se você não tiver certeza, diga e explique o que é incerto."
- "Separe o que você sabe com confiança do que está supondo."
- "Não invente fontes. Se não conseguir citar uma real, diga isso."

Isso não deixa o modelo perfeitamente calibrado, mas reduz o chute forçado.

### Torne a tarefa mais estreita

Prompts vagos convidam enrolação. Pedidos claros e específicos ajudam, como mostra o nosso guia de [como escrever melhores prompts](@guide:prompts). Divida tarefas longas em etapas e confira cada uma.

### Use ferramentas que consultam fontes

Alguns assistentes conseguem pesquisar na web ou abrir arquivos. Essas respostas podem ter base melhor, mas ainda assim confira: o modelo pode ler errado ou resumir demais uma página. Prefira respostas que mostram as fontes e abra essas fontes.

### Verifique na proporção do que está em jogo

Um brainstorm casual precisa de pouca checagem. Uma afirmação médica, jurídica, financeira ou destinada à publicação exige verificação completa e, muitas vezes, uma pessoa qualificada.

## Um fluxo rápido de verificação

1. Destaque toda afirmação que pode ser conferida: nomes, números, datas, citações e links.
2. Marque cada uma como **conferida**, **não conferida** ou **removida**.
3. Verifique em uma fonte primária ou de autoridade.
4. Troque por uma formulação cautelosa, ou apague, o que você não conseguir verificar.
5. Guarde uma anotação das fontes que usou.

## Para ir mais fundo: por que o piso não é zero e como trabalhar com isso

Um resultado teórico de [Kalai e Vempala](https://arxiv.org/abs/2311.14648) argumenta que um modelo de linguagem estatisticamente calibrado precisa alucinar em fatos "arbitrários", que não podem ser deduzidos dos dados de treinamento, mais ou menos na taxa em que esses fatos aparecem uma única vez no treino. Em linguagem simples: **fatos que aparecem uma só vez (a data de fundação de uma empresa pequena, o número de página de um artigo secundário) são o terreno onde o chute já vem embutido.** Leia isso como motivo de cautela, não como medição de nenhum produto específico.

### Escolha a técnica conforme o que está em jogo

| Situação | Rotina mínima | Contrapartida |
| --- | --- | --- |
| Brainstorm, reescrever um texto seu | Passar o olho | Rápido, pouca proteção |
| Fatos para uma nota interna | Abrir todas as fontes, conferir os números por amostragem | Minutos por página |
| Respostas sobre um documento longo | Prompt com citação primeiro, mais a checagem por texto (abaixo) | Prompts mais longos, mais tokens |
| Publicação, jurídico, médico, financeiro | Fonte primária mais uma pessoa qualificada | O mais lento, e o único seguro |

A própria [orientação da Anthropic sobre alucinações](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) lista os mesmos movimentos centrais: permitir o "não sei", extrair citações literais antes e fazer cada afirmação apontar para uma citação. O texto afirma que isso reduz as alucinações, mas não as elimina.

### Verifique as citações, não a impressão

Um modelo também pode inventar uma "citação". Se você pediu trechos de um documento, confira se eles existem. Este pequeno script (Python puro, sem bibliotecas) aponta qualquer citação que não esteja no seu texto:

```python
# Substitua document.txt e a lista quotes pelos seus dados.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # ignora espaços e maiúsculas

quotes = [
    "cole aqui a citação 1 da resposta da IA",
    "cole aqui a citação 2 da resposta da IA",
]
for q in quotes:
    status = "FOUND" if norm(q) in norm(document) else "NOT FOUND - trate como inventada"
    print(f"{status}: {q[:60]}")
```

### Um conjunto de 10 perguntas-teste para o seu domínio

Escreva dez perguntas cujas respostas você já conhece: quatro fatos comuns, três obscuros, duas com premissa falsa ("O que dizia o relatório de 2019 de fulano?" quando esse relatório não existe) e uma que pede uma citação. Rode no assistente que você usa, registre quantas respostas saíram certas, erradas ou com admissão de que não sabia, e repita depois de qualquer troca de modelo. A medição é sua, então você não depende da nota de ninguém. Para uso mais intenso, veja os [hábitos para usar IA com segurança](@guide:safety) e os limites da [janela de contexto](@guide:context) que afetam documentos longos.

### Falhas comuns

- Confiar numa citação só porque ela tem formato de DOI.
- Perguntar "tem certeza?" e tratar a nova resposta como verificada.
- Colar um documento enorme e supor que todas as partes foram usadas por igual.
- Conferir apenas a primeira afirmação de uma resposta longa.

**Quando este conselho NÃO se aplica:** em escrita criativa, ficção ou brainstorming, o conteúdo "inventado" é justamente o objetivo, e verificar não faz sentido. Em tarefas com um verificador determinístico (código com testes, contas que você pode refazer), rode o verificador em vez de uma rotina manual.

## Pontos-chave

- Uma alucinação é uma resposta fluente e confiante, porém falsa ou sem sustentação.
- Os modelos preveem texto plausível, então podem preencher lacunas com detalhes inventados.
- O risco aumenta com fatos obscuros, números, citações e eventos recentes.
- Confira os detalhes específicos, abra as fontes e cruze as afirmações importantes.
- Reduza o risco fornecendo o texto-fonte, permitindo o "não sei", estreitando as tarefas e verificando na proporção do que está em jogo.

Quer uma versão para imprimir? Baixe o [checklist gratuito de checagem de fatos de IA](@res:hallucination) logo abaixo.

**Fontes (conferidas em 2026-12-02)**

- [Survey of Hallucination in Natural Language Generation, Ji et al.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai e Vempala](https://arxiv.org/abs/2311.14648)
- [Reduzir alucinações, docs da Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 para aplicações com LLM (LLM09, desinformação)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Perguntas frequentes

### Alucinação significa que a IA está mentindo?

Não. Mentir exige intenção. O modelo produz um texto que se encaixa em padrões, e às vezes esse texto está errado. O efeito para você é parecido, porém, e por isso a verificação continua importante.

### Os modelos novos vão parar de alucinar por completo?

As empresas trabalham para reduzir as alucinações, mas não é prudente presumir que elas acabaram. Trate qualquer modelo como capaz de errar e consulte a documentação atual para conhecer as limitações já reconhecidas.

### Perguntar "Você tem certeza?" corrige uma resposta errada?

Não de forma confiável. O modelo pode mudar uma resposta certa ou defender uma errada. É melhor pedir que ele cite o trecho do seu texto-fonte ou conferir a afirmação em uma fonte independente.

### Usar a pesquisa na web basta para evitar alucinações?

Ajuda, mas não é garantia. O assistente pode ler errado uma página ou citar uma fonte que não sustenta a afirmação. Abra as fontes e leia o trecho relevante.

### Posso confiar na IA para resumir os meus próprios documentos?

Resumos de um texto que você fornece costumam ter risco menor do que respostas dadas de memória, mas erros acontecem, como perder nuances ou acrescentar detalhes. Confira os pontos principais com o original.
