---
id: hallucination
title: Alucinação de IA: o que é e como evitar erros
description: Entenda o que é alucinação de IA, por que acontece, onde o risco é maior e quais hábitos ajudam a detectar e reduzir respostas inventadas.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
seo_title: Alucinação de IA: o que é e como evitar
---

Você pede uma fonte a um assistente de IA e ele devolve uma citação impecável, com autores, revista e ano. Você pesquisa e o artigo não existe. Isso é uma **alucinação**: uma resposta que soa fluente e confiante, mas é falsa, sem sustentação ou inventada. A **alucinação de IA** é um dos limites mais importantes de entender para quem usa essas ferramentas em qualquer coisa que importe.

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

Quando a fonte é grande demais para colar, uma técnica chamada **geração aumentada por recuperação** (RAG) busca os trechos relevantes automaticamente. Nosso guia de [RAG para iniciantes](/pt/guides/rag-para-iniciantes/) explica como funciona.

### Permita que ele diga "não sei"

Os modelos muitas vezes tentam ser prestativos respondendo sempre. Você pode mudar isso:

- "Se você não tiver certeza, diga e explique o que é incerto."
- "Separe o que você sabe com confiança do que está supondo."
- "Não invente fontes. Se não conseguir citar uma real, diga isso."

Isso não deixa o modelo perfeitamente calibrado, mas reduz o chute forçado.

### Torne a tarefa mais estreita

Prompts vagos convidam enrolação. Pedidos claros e específicos ajudam, como mostra o nosso guia de [como escrever melhores prompts](/pt/guides/como-escrever-melhores-prompts/). Divida tarefas longas em etapas e confira cada uma.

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

## Pontos-chave

- Uma alucinação é uma resposta fluente e confiante, porém falsa ou sem sustentação.
- Os modelos preveem texto plausível, então podem preencher lacunas com detalhes inventados.
- O risco aumenta com fatos obscuros, números, citações e eventos recentes.
- Confira os detalhes específicos, abra as fontes e cruze as afirmações importantes.
- Reduza o risco fornecendo o texto-fonte, permitindo o "não sei", estreitando as tarefas e verificando na proporção do que está em jogo.

Quer uma versão para imprimir? Baixe o checklist gratuito de checagem de fatos de IA logo abaixo.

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
