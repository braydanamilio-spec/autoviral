---
id: video-ai-fact-check
title: Como conferir qualquer resposta da IA em 5 minutos
description: Como conferir qualquer resposta da IA em 5 minutos. Resumo por capítulo, números com fonte e dicas para aplicar hoje.
date: 2026-12-16
order: 900
category: basics
flow: Escolha três afirmações>Ache a fonte primária>Nomes, datas, números>Citações e links>Leia lateralmente
glance: Vídeo=6:37, 8 capítulos|Fontes=1 documentos primários|Verificado=2026-12-16
sources: Reduce hallucinations - Claude Platform Docs|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
level: Iniciante
verified: 2026-12-16
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: como-conferir-qualquer-resposta-da-ia-em-5
status: draft_post
---

Uma consulta ao chatbot, cinco mil dólares de multa? Em dois mil e vinte e três, dois advogados confiaram no sim de um chatbot, mas os casos eram falsos.

Esta página acompanha o vídeo. Além do vídeo, você tem os tempos de cada capítulo, uma tabela com os números e suas fontes, uma seção mais técnica e perguntas frequentes.

{{video}}

O chatbot disse que os casos eram reais. Eles não existiam, e um tribunal federal de Nova York multou os advogados.

O erro: ler uma resposta fluida, concordar e colar. O hábito certo: tratar como rascunho, conferir as afirmações-chave e só então usar.

A solução tem cinco passos: escolher três afirmações, achar uma fonte primária, comparar os detalhes, abrir citações e links, e ler lateralmente.

Cinco minutos no total, pela nossa regra prática: um para escolher, dois para achar fontes, dois para comparar.

E no final, aplicamos a rotina inteira numa resposta de IA inventada, passo a passo.

## Parte 1: Escolha três afirmações

*No vídeo: 0:45–1:22*

Passo um: não confira tudo. Confira o que importa, as afirmações que mudariam sua decisão se estivessem erradas.

> Qual afirmação, se errada, muda minha decisão?

Pela nossa regra, em geral são três afirmações, raramente mais. Três bastam para pegar os erros que machucam.

> **3 AFIRMAÇÕES**: nossa regra: em geral basta, raramente mais ([fonte](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Escolha afirmações que dá para conferir e que doem se estiverem erradas: nomes, datas, números e citações.

- Nomes de pessoas e grupos
- Datas e lugares
- Números e preços
- Citações e referências

Confira o que é conferível: um nome, uma data, um número. Uma opinião ou uma previsão não tem fonte para conferir.

| Conferível | Nada a conferir |
| --- | --- |
| Um nome | Uma opinião |
| Uma data | Uma previsão |
| Um número |  |

{{still:1}}

Citações pedem cuidado extra, porque são fáceis de inventar. No caso do tribunal, a parte falsa eram as citações.

1. Citação na resposta
2. Fácil de inventar
3. Confira primeiro

*No tribunal, as citações eram falsas*

## Parte 2: Ache a fonte primária

*No vídeo: 1:22–2:04*

Passo dois: ache uma fonte primária, o lugar onde um fato foi escrito pela primeira vez.

> Vá onde o fato foi escrito pela primeira vez.

Isso significa o texto de uma lei, uma página oficial, um artigo original, uma decisão judicial ou a documentação da própria empresa.

- Texto de lei
- Página oficial
- Artigo original
- Decisão judicial
- Documentação da empresa

Primário: documentação oficial, a decisão judicial, o artigo original. De segunda mão: resumo de blog, resposta de fórum, outra resposta de IA.

| Primário | De segunda mão |
| --- | --- |
| Documentação oficial | Resumo de blog |
| A decisão judicial | Resposta de fórum |
| O artigo original | Outra resposta de IA |

{{still:2}}

Uma fonte de segunda mão pode apontar o caminho até a fonte, mas não é a prova em si.

> Segunda mão aponta o caminho. Não é prova.

Como buscar: pegue uma frase exata da resposta, some o nome da organização e abra a página original.

Não achou nada após uns dois minutos? Marque a afirmação como não verificada, descarte ou diga claramente que não conseguiu confirmar.

1. Sem fonte primária
2. Marque como não verificada
3. Descarte ou avise

*Sem fonte, sem afirmação*

## Parte 3: Nomes, datas, números

*No vídeo: 2:04–2:44*

O passo três parece chato, mas é o mais útil. Compare cada nome, data e número com a fonte.

> Mesmo nome. Mesma data. Mesmo número.

Faça caractere por caractere: copie o detalhe da resposta, ache-o na página e compare lado a lado.

1. Copie da resposta
2. Ache na página
3. Compare lado a lado

*Cada caractere conta*

{{still:3}}

Atenção a pequenos desvios: um nome parecido mas errado, um ano errado por um, um número que mudou, uma unidade trocada.

- Nome parecido, mas errado
- Ano errado por um
- Número que mudou
- Unidade trocada

Como minutos virando horas. Erros pequenos passam, porque a frase continua soando certa.

> Erros pequenos passam.

O próprio guia da Anthropic avisa que suas técnicas reduzem bastante as alucinações, mas não as eliminam.

> **REDUZ, NÃO ELIMINA**: guia da Anthropic sobre alucinações ([fonte](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))

Por isso o conselho do guia é claro: valide sempre as informações críticas, principalmente em decisões de alto risco.

> Valide sempre as informações críticas.

## Parte 4: Citações e links

*No vídeo: 2:44–4:06*

Passo quatro: faça a IA ajudar. Peça a citação exata e o link por trás de cada afirmação.

> Cite a frase exata. Dê o link.

O guia da Anthropic recomenda: o modelo acha uma citação de apoio para cada afirmação e retira as que não consegue sustentar.

1. Cada afirmação
2. Ache uma citação de apoio
3. Sem citação: retire

*Do guia da Anthropic*

{{still:4}}

Copie este prompt. Para cada afirmação, uma citação exata e um link. Se não houver, retire. E permita dizer não tenho certeza.

Mas citação e link são só palavras até você abrir. Então clique em cada link.

> Um link é pista, não prova. Abra.

Clique no link, busque a citação na página e, se a página não disser isso, a afirmação falha.

- Clique no link
- Busque a citação na página
- Não está lá: a afirmação falha

Isso não é teoria. Em junho de dois mil e vinte e três, um tribunal federal de Nova York multou dois advogados e a firma em cinco mil dólares.

> **US$ 5.000**: multa do tribunal federal: dois advogados e a firma

Eles tinham apresentado uma petição citando decisões judiciais que não existiam. A decisão é datada de vinte e dois de junho de dois mil e vinte e três.

> Decisões judiciais que não existiam.

O advogado até perguntou ao chatbot se Varghese era um caso real. Ele disse que sim, que dava para achar em bases jurídicas. Não era.

> Varghese é um caso real?

A lição: perguntar à mesma IA se ela está certa não é conferir. Um sim da IA não é uma fonte.

1. Pergunte à mesma IA
2. Ela diz que sim
3. Não é fonte

*Um sim da IA não é fonte*

O juiz foi justo. Ele escreveu que não há nada de inerentemente impróprio em usar uma ferramenta confiável de inteligência artificial como apoio.

> Nada impróprio em usar uma IA confiável.

Mas os advogados mantêm o papel de guardiões, garantindo que seus documentos sejam precisos. No seu próprio trabalho, o guardião é você.

- Ferramenta de IA: pode usar
- Advogados: guardiões
- Seu trabalho: você confere

## Parte 5: Leia lateralmente

*No vídeo: 4:06–5:05*

O passo cinco é para fontes que você não conhece. Não estude essa página com mais afinco. Saia dela.

> Saia da página. Abra novas abas.

Abra novas abas e veja o que outros dizem sobre quem está por trás. Isso se chama leitura lateral.

1. Saia da página
2. Abra novas abas
3. Quem está por trás?

*Confira a fonte, não só a página*

Pesquisadores de Stanford compararam checadores profissionais com historiadores e universitários. Os checadores foram muito mais difíceis de enganar.

| Historiadores, estudantes | Checadores |
| --- | --- |
| Leem uma página a fundo | Leem lateralmente |
| Mais fáceis de enganar | Mais difíceis de enganar |

O currículo gratuito Civic Online Reasoning faz três perguntas. Quem está por trás? Qual é a evidência? O que os outros dizem?

- Quem está por trás?
- Qual é a evidência?
- O que os outros dizem?

Dá para aprender rápido? Num experimento aleatório com cerca de quinhentos estudantes, seis aulas de cinquenta minutos ajudaram.

> **~500 ESTUDANTES**: experimento aleatório, seis aulas de 50 minutos

Depois dessas aulas, os estudantes tinham o dobro de chance de identificar sites questionáveis.

> **2X**: mais chance de identificar sites questionáveis

A boa notícia: o dobro de chance, após seis aulas, com currículo gratuito. O limite: só metade dos pontos, sobre sites, não sobre IA.

| A boa notícia | O limite |
| --- | --- |
| O dobro de chance | Metade dos pontos |
| Só seis aulas | Sobre sites |
| Currículo gratuito | Não sobre IA |

{{still:5}}

Aplique à IA. A resposta cita uma fonte que você não conhece? Abra uma nova aba, veja quem a mantém e quem concorda.

1. Fonte desconhecida na resposta
2. Abra uma nova aba
3. Quem mantém? Quem concorda?

*Confira a fonte, não só a afirmação*

## Parte 6: Aprofunde: uma conferência na prática

*No vídeo: 5:05–5:59*

Agora, uma conferência na prática. Suponha que uma IA diga que um estudo de Stanford deixou estudantes dez vezes melhores após uma aula. Isso é inventado.

Passo um: escolha as afirmações. Quem fez o estudo, quanto melhor ficaram e após quantas aulas.

- Stanford fez
- Dez vezes melhores
- Após uma aula

A página de Stanford diz cerca de quinhentos estudantes, seis aulas de cinquenta minutos e o dobro de chance. Não dez vezes, não uma aula.

| A IA disse (inventado) | A fonte diz |
| --- | --- |
| Dez vezes melhores | O dobro de chance |
| Uma aula | 6 aulas de 50 min |
| Tamanho desconhecido | Cerca de 500 estudantes |

{{still:6}}

Veredito: duas das três afirmações falham. Só Stanford como fonte se sustenta.

> **2 DE 3**: afirmações falham na conferência

Um truque extra do guia da Anthropic: rode o mesmo prompt várias vezes e compare as respostas.

1. Rode várias vezes
2. Compare as respostas
3. Diferenças: suspeite

*Divergência é um alerta*

Se as respostas divergem num nome ou num número, trate esse ponto como suspeito. Mas só a concordância não prova a verdade.

> Divergência é alerta. Concordância não é prova.

Limites honestos: fatos que mudam, como preços, precisam de data na fonte. Para saúde, direito ou dinheiro, consulte também um profissional.

- Preços mudam: veja a data
- Saúde, direito, dinheiro: consulte um profissional

## Parte 7: A partir de agora, confira antes de colar

*No vídeo: 5:59–6:37*

No próximo episódio: golpes feitos com IA.

> A seguir: golpes feitos com IA

Resumindo: escolha três afirmações, ache uma fonte primária, compare os detalhes, abra citações e links, e leia lateralmente.

- Escolha 3 afirmações
- Ache a fonte primária
- Compare nomes, datas, números
- Abra citações e links
- Fonte desconhecida: leia ao lado

Experimente agora: abra sua última resposta de IA, escolha três afirmações e confira uma numa fonte primária.

1. Abra sua última resposta de IA
2. Escolha 3 afirmações
3. Confira 1 numa fonte

*Cinco minutos, a partir de hoje*

Um sim do chatbot custou cinco mil dólares. Então, da próxima vez, escolha três afirmações, ache a fonte e compare cada detalhe.

> Escolha três afirmações, ache a fonte, confira cada detalhe.

## Para ir mais fundo

### Os números do vídeo e suas fontes

| Número | O que significa | Fonte |
| --- | --- | --- |
| 3 AFIRMAÇÕES | nossa regra: em geral basta, raramente mais | [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) |

### Como verificamos

Todos os links desta página foram verificados automaticamente em 2026-12-16: mantemos só links que respondem HTTP 200 em domínios oficiais (documentação, repositórios GitHub, artigos científicos). Números sem fonte verificável ficam fora da tabela. Este vídeo usa voz sintética gerada por IA e imagens criadas com código; os fatos foram conferidos nas fontes indicadas. Exemplos marcados como inventados ou supostos são ilustrações. Nenhum falante nativo revisou o texto.

## Pontos-chave

- Qual afirmação, se errada, muda minha decisão?
- Vá onde o fato foi escrito pela primeira vez.
- Mesmo nome. Mesma data. Mesmo número.
- Cite a frase exata. Dê o link.
- Saia da página. Abra novas abas.
- Divergência é um alerta

## Perguntas frequentes

### Qual a diferença entre Copiar e colar e Rascunho e conferência?

O erro: ler uma resposta fluida, concordar e colar. O hábito certo: tratar como rascunho, conferir as afirmações-chave e só então usar.

### Qual a diferença entre Conferível e Nada a conferir?

Confira o que é conferível: um nome, uma data, um número. Uma opinião ou uma previsão não tem fonte para conferir.

### Qual a diferença entre Primário e De segunda mão?

Primário: documentação oficial, a decisão judicial, o artigo original. De segunda mão: resumo de blog, resposta de fórum, outra resposta de IA.

### Qual a diferença entre Historiadores, estudantes e Checadores?

Pesquisadores de Stanford compararam checadores profissionais com historiadores e universitários. Os checadores foram muito mais difíceis de enganar.

### Qual a diferença entre A boa notícia e O limite?

A boa notícia: o dobro de chance, após seis aulas, com currículo gratuito. O limite: só metade dos pontos, sobre sites, não sobre IA.
