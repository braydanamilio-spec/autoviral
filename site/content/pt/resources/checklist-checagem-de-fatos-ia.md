---
id: hallucination
title: Checklist de checagem de fatos de IA: como verificar uma resposta da IA
description: Como checar uma resposta de IA em 20 minutos: um caso prático com seis afirmações, os oito tipos de afirmação que você sempre deve verificar e uma checklist para imprimir.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: alucinações de IA | checagem de fatos | verificar respostas de IA | citações | prompts para mais precisão
value: Um caso prático que mostra exatamente como seis afirmações de uma resposta de IA foram checadas, corrigidas ou cortadas, mais os tipos de afirmação que merecem checagem sempre.
image: /img/resources/ai-fact-check-checklist.svg
image_alt: Tabela com seis afirmações de uma resposta de IA, cada uma com a checagem feita e o resultado: duas mantidas, duas corrigidas, duas removidas.
---

Uma resposta de IA com seis fatos costuma ter dois que estão errados ou que não se encontram em lugar nenhum. Isso não é uma promessa sobre um modelo específico. É um motivo para checar antes de publicar. Abaixo está um caso prático e, depois, a checklist por trás dele.

![Seis afirmações de uma resposta de IA e o que a checagem encontrou|Cenário ilustrativo: números inventados, método real.](/img/resources/ai-fact-check-checklist.svg)

## O caso: uma apresentação com seis “fatos”

**Aviso claro: este é um cenário ilustrativo, não um acontecimento real. A empresa, os nomes e os números são inventados para mostrar o método.**

Mai tem uma loja pequena que vende bicicletas elétricas. Na sexta-feira ela tem uma reunião no banco. Na quarta à noite, pede a um assistente de IA: “Faça um panorama curto do mercado de bicicletas elétricas, com estatísticas, uma fonte acadêmica e uma citação de especialista.”

A resposta chega em segundos. Parece caprichada. Traz seis afirmações que dá para checar:

1. O mercado de bicicletas elétricas cresceu 38% em 2023.
2. Um artigo de 2022 de “Chen e Ruiz” mostra que as bicicletas elétricas reduzem as viagens de carro no trajeto para o trabalho.
3. Uma citação do CEO de uma marca conhecida: “Os ciclistas querem autonomia acima de tudo.”
4. Um link para um relatório do setor.
5. A marca líder foi fundada em 2015.
6. Uma bateria típica dura 80 km.

Mai não confia no tom. Ela faz o que a checklist manda: destaca todas as afirmações que podem ser checadas e abre cada fonte.

### O que ela encontrou (cerca de 20 minutos)

| # | Afirmação | O que ela fez | Resultado |
| --- | --- | --- | --- |
| 1 | Crescimento de 38% | Buscou o relatório de mercado original | O relatório diz 12%. **Corrigida.** |
| 2 | Chen e Ruiz, 2022 | Buscou título e autores numa base de artigos | Esse artigo não existe. **Removida.** |
| 3 | Citação do CEO | Buscou a transcrição da entrevista | Não está lá. **Removida.** |
| 4 | Link do relatório do setor | Abriu e leu a página correspondente | Funciona e diz o que a resposta diz. **Mantida.** |
| 5 | Fundada em 2015 | Conferiu o site oficial da marca | Correto. **Mantida.** |
| 6 | Bateria de 80 km | Leu a ficha técnica do fabricante | 60 km para esse modelo. **Corrigida.** |

Duas mantidas, duas corrigidas, duas removidas. Repare no padrão. A resposta acertou onde era *geral* (um ano de fundação, um link fácil). Errou onde era *preciso e difícil de achar*: uma porcentagem, um artigo, uma citação.

Mai enviou um resumo mais limpo, com três fatos sólidos e uma nota sobre a origem de cada um. O banco perguntou sobre os 12%. Ela estava com o relatório aberto.

## Por que isso continua acontecendo

Um modelo de linguagem escreve as próximas palavras mais prováveis. Ele não consulta fatos, a menos que você dê uma ferramenta de busca ou o seu próprio texto. Quando não sabe, um palpite fluente é tão fácil de produzir quanto uma afirmação verdadeira. Por isso uma resposta errada soa exatamente como uma certa. É por isso que dizemos: fluente não significa verdadeiro.

## Passo 1: antes de perguntar

Estes quatro hábitos eliminam muitos erros antes de eles existirem.

- **Cole o texto-fonte** quando a resposta precisa vir de um documento. Assim o modelo resume o seu texto em vez da própria memória. Verifique: pergunte “Qual frase sustenta isto?” e encontre-a.
- **Diga “Se você não tiver certeza, diga.”** Isso dá ao modelo uma saída segura. Verifique: teste com uma pergunta que você sabe que não tem resposta; uma boa resposta admite isso.
- **Peça que ele não invente fontes, links nem citações.** Isso não impede tudo, mas o número de itens falsos cai. Verifique: confira se todos os links abrem.
- **Mantenha a tarefa estreita.** “Resuma esta página em cinco tópicos” é mais seguro do que “conte tudo sobre bicicletas elétricas”. Verifique: conte quantas afirmações você agora precisa checar; quanto menos, melhor.

## Passo 2: os oito tipos de afirmação que você sempre deve checar

| Tipo de afirmação | Por que falha | Como verificar |
| --- | --- | --- |
| Nomes, títulos, cargos | As pessoas mudam de cargo; os nomes se misturam | Site oficial ou diretório confiável |
| Números e estatísticas | Dígitos plausíveis são fáceis de produzir | Relatório ou conjunto de dados original |
| Datas e acontecimentos recentes | Os dados de treinamento têm uma data de corte | Notícia confiável ou comunicado oficial |
| Citações e artigos | Títulos podem ser montados com palavras reais | Busque título e autor numa biblioteca ou base de dados |
| Links | Endereços podem parecer certos e não levar a lugar nenhum | Abra e leia o trecho relevante |
| Citações literais | O modelo parafraseia e depois põe aspas | Encontre o texto original |
| Código, comandos, configurações | As opções mudam conforme a versão | Documentação oficial e um teste de execução |
| Pontos jurídicos, médicos e financeiros | As regras dependem do lugar e da pessoa | Profissional qualificado ou fonte oficial |

## Passo 3: depois da resposta

Siga esta ordem. É a mesma que Mai usou.

1. **Destaque toda afirmação que pode ser checada.** Se você não consegue dizer o que a provaria errada, é uma opinião, não um fato.
2. **Abra cada fonte e confirme que ela diz o que a resposta afirma.** Uma fonte real ainda pode ser citada de forma errada.
3. **Confira os pontos importantes com uma segunda fonte independente.** Duas páginas que copiam uma à outra são uma fonte só.
4. **Para respostas sobre documentos, pergunte “Que parte do meu texto sustenta isto?”** Depois encontre essa parte você mesmo.
5. **Faça a pergunta de novo, de outro jeito, e compare.** Se as respostas divergem, trate as duas como não verificadas.
6. **Remova ou suavize o que você não conseguiu verificar.** “Relatos sugerem” só é honesto se existir um relato.
7. **Anote as fontes que você usou.** Na semana que vem você não vai se lembrar.
8. **Peça a uma pessoa qualificada que revise conteúdo de alto risco.** Saúde, direito, dinheiro e segurança entram aqui.

## Erros comuns

- **Checar só a afirmação que parece estranha.** As alucinações muitas vezes parecem comuns.
- **Perguntar ao mesmo modelo “você tem certeza?”** Ele pode concordar ou mudar de resposta sem nenhuma evidência nova. Use uma fonte externa.
- **Confiar numa fonte só porque ela existe.** Leia a página; muitas afirmações erradas citam documentos reais.
- **Pular a checagem porque a ferramenta tem busca na web.** A busca ajuda, mas o resumo do que ela encontrou ainda pode estar errado.

## Para se aprofundar

Os pesquisadores descrevem dois grandes tipos de alucinação: a saída que contradiz a fonte fornecida e a saída que nenhuma fonte consegue sustentar. A primeira correção muda de um caso para o outro. No primeiro, reforce o contexto e as instruções. No segundo, acrescente recuperação de informação ou verificação. Um levantamento da área apresenta a taxonomia, e a OpenAI publicou uma análise que defende que o treinamento e a avaliação premiam o palpite em vez de admitir incerteza, o que ajuda a explicar por que os modelos chutam com confiança.

A geração aumentada por recuperação (veja [RAG para iniciantes](@guide:rag)) reduz as respostas sem sustentação, mas não as elimina: o modelo pode ignorar, interpretar mal ou confiar demais no texto recuperado. No seu próprio pipeline, registre cada afirmação com a sua fonte e teste um conjunto fixo de perguntas depois de cada mudança.

**Quando isto não se aplica:** para brainstorming, nomes ou primeiros rascunhos, uma checagem completa é perda de tempo. Ajuste o esforço ao que está em jogo. Uma piada errada custa pouco; uma dose errada, não.

## Perguntas frequentes

### Dá para fazer uma IA parar de alucinar?

Não. Você pode reduzir com texto-fonte, tarefas estreitas e permissão para dizer “não sei”, mas não dá para eliminar. Planeje verificar tudo o que importa.

### As citações de uma IA com busca na web contam como verificadas?

Não. Abra o link e leia o trecho correspondente. A citação mostra onde a ferramenta olhou, não que o resumo está certo.

### Quanto tempo a checagem deve levar?

Ajuste ao que está em jogo. No caso acima, seis afirmações levaram cerca de 20 minutos. Um rascunho informal pode pedir dois minutos de leitura rápida.

## Fontes

Última conferência: 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (documentação da Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Relacionados

- [Alucinações de IA explicadas](@guide:hallucination)
- [Como usar IA com segurança](@guide:safety)
- [RAG para iniciantes](@guide:rag)
- [Checklist de uso seguro de IA](@res:safety)
- [Escreva prompts melhores](@guide:prompts)

## Checklist para imprimir {#print}

### Antes de perguntar

- [ ] Colei o texto-fonte quando a resposta precisa vir de um documento.
- [ ] Disse ao modelo: “Se você não tiver certeza, diga.”
- [ ] Pedi que ele não invente fontes, links nem citações.
- [ ] Mantive a tarefa estreita e específica.

### Afirmações de alto risco: sempre confira

| Tipo de afirmação | Como verificar |
| --- | --- |
| Nomes, títulos, cargos | Site oficial ou diretório confiável |
| Números e estatísticas | Relatório ou conjunto de dados original |
| Datas e acontecimentos recentes | Notícia confiável ou comunicado oficial |
| Citações e artigos | Busque o título e o autor numa biblioteca ou base de dados |
| Links | Abra e leia o trecho relevante |
| Citações literais | Encontre o texto original |
| Código, comandos, configurações | Documentação oficial e um teste de execução |
| Pontos jurídicos, médicos e financeiros | Profissional qualificado ou fonte oficial |

### Depois da resposta

- [ ] Destaquei toda afirmação que pode ser checada.
- [ ] Abri cada fonte e confirmei que ela diz o que a resposta afirma.
- [ ] Conferi os pontos importantes com uma segunda fonte independente.
- [ ] Perguntei “Que parte do meu texto sustenta isto?” nas respostas baseadas em documentos.
- [ ] Fiz a pergunta de novo, de outro jeito, e comparei as respostas.
- [ ] Removi ou suavizei o que não consegui verificar.
- [ ] Anotei as fontes que usei.
- [ ] Pedi a uma pessoa qualificada que revisasse conteúdo de alto risco.

### Sinais de alerta

- Detalhes muito precisos sobre um tema obscuro
- Fontes que você não consegue encontrar
- Respostas que mudam quando você pergunta de novo
- Tom confiante sem nenhuma base declarada

### Lembre-se

A saída da IA é um rascunho. Fluente não significa verdadeiro.
