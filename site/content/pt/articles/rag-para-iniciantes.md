---
id: rag
title: RAG IA para iniciantes: use seus próprios documentos
description: RAG IA explicado: como funciona a geração aumentada por recuperação, quando usar em vez de ajuste fino e como montar a primeira versão.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, agents
---

Os assistentes de IA sabem muita coisa, mas não conhecem os **seus** documentos: o manual da empresa, os manuais de produto, as suas anotações. Eles também param de aprender na data de corte do treinamento. A **geração aumentada por recuperação** (*retrieval-augmented generation*), quase sempre abreviada como **RAG**, é a forma mais comum de preencher essa lacuna. Neste guia de **RAG IA** para iniciantes, você vê como ele funciona, quais são as peças, onde costuma dar errado e como montar uma primeira versão pequena.

## A ideia em uma frase

RAG significa: **antes de o modelo responder, buscar informações relevantes em uma fonte confiável e colocá-las no prompt**, para que o modelo responda com base nesse material e não apenas na memória.

É como uma prova com consulta. O aluno (o modelo) continua sendo quem escreve a resposta, mas pode consultar o livro antes, e você consegue ver quais páginas ele usou.

## Por que não colar tudo no prompt?

Se o seu material é curto, pode colar, e deve. Para uma política de 3 páginas, colar é mais simples do que construir qualquer coisa. O problema aparece quando o material é grande. Todo modelo tem uma [janela de contexto](/pt/guides/janela-de-contexto-explicada/) limitada e, mesmo quando uma coleção grande cabe, enviar tudo a cada pergunta é lento, caro e pode soterrar a parte relevante. O RAG resolve isso enviando só os **poucos trechos mais relevantes** para cada pergunta.

## Como o RAG funciona: o pipeline

Um sistema RAG típico tem duas fases.

### Fase 1: Preparar o conhecimento (feita com antecedência)

1. **Reúna** os documentos: PDFs, páginas da web, páginas de wiki, tickets de suporte, anotações.
2. **Limpe**: remova menus, duplicatas e ruído evidente.
3. **Divida em chunks**: quebre cada documento em trechos, por exemplo de algumas centenas de palavras, muitas vezes com uma pequena sobreposição para que as ideias não sejam cortadas ao meio. Dividir por limites naturais, como títulos e parágrafos, costuma funcionar melhor do que cortar em um tamanho fixo.
4. **Crie embeddings**: um modelo de embeddings transforma cada chunk em uma lista de números que captura o significado dele. Chunks sobre assuntos parecidos ficam com números parecidos.
5. **Armazene** os embeddings e o texto original em um **banco de dados vetorial** ou em um índice de busca. Muitos bancos de dados de uso geral também já oferecem busca vetorial.

### Fase 2: Responder a uma pergunta (a cada vez que alguém pergunta)

1. **Gere o embedding da pergunta** com o mesmo modelo de embeddings.
2. **Recupere** os chunks cujos embeddings estão mais próximos da pergunta. Isso se chama busca por similaridade.
3. **Monte o prompt**: instruções, os chunks recuperados e a pergunta.
4. **Gere** a resposta, de preferência com referências aos chunks usados.

```
pergunta -> embedding -> busca no índice -> melhores chunks
                                            |
      prompt = instruções + chunks + pergunta -> modelo -> resposta + fontes
```

## Embeddings em palavras simples

Um embedding é um jeito de colocar o texto em um enorme mapa invisível, de modo que textos com significados parecidos fiquem perto uns dos outros. "Como redefinir minha senha?" e "Esqueci meu login" ficam próximos, embora quase não compartilhem palavras. Por isso o RAG consegue achar trechos relevantes mesmo quando a redação é diferente, algo que a busca apenas por palavras-chave muitas vezes perde.

Muitos sistemas em produção combinam as duas: busca por palavras-chave para termos exatos, como códigos de produto, e busca por embeddings para o significado. Isso costuma ser chamado de **busca híbrida**.

## RAG versus ajuste fino

É comum perguntarem se devem "treinar o modelo com os nossos dados". O ajuste fino (*fine-tuning*) e o RAG resolvem problemas diferentes.

| | RAG | Ajuste fino |
| --- | --- | --- |
| Ideal para | Fatos, documentos, informações que mudam com frequência | Estilo, formato, comportamento especializado |
| Atualizar o conhecimento | Trocar ou adicionar documentos | Treinar o modelo de novo |
| Consegue mostrar fontes | Sim | Não naturalmente |
| Esforço de configuração | Moderado | Maior |
| Risco de respostas desatualizadas | Baixo se o índice for atualizado | Maior |

Para "responder perguntas a partir dos nossos documentos", o RAG costuma ser a melhor primeira escolha.

## Onde o RAG dá errado

RAG não é precisão automática. A maioria das falhas vem de poucas causas:

- **Chunks ruins.** Se um chunk corta uma tabela ao meio ou perde o título, o modelo recebe um texto confuso.
- **Recuperação errada.** O trecho certo existe, mas não está entre os primeiros resultados. As soluções incluem dividir melhor, usar busca híbrida e reordenar os resultados com outro modelo (*re-ranking*).
- **Contexto demais ou de menos.** Recuperar dez chunks pouco relacionados pode distrair o modelo. Recuperar só um pode perder a resposta.
- **O modelo ignora as fontes.** Diga isso de forma explícita: responda apenas com base nos trechos fornecidos e diga "não sei" se a resposta não estiver lá.
- **Documentos desatualizados ou contraditórios.** Versões antigas de uma política no índice levam a respostas antigas. Mantenha o índice atualizado e identifique as versões.
- **Exposição de dados sensíveis.** Se as perguntas de todos os usuários consultam o mesmo índice, garanta que as regras de acesso sejam respeitadas, para que cada pessoa recupere só o que pode ver.

## Uma instrução simples para a etapa de geração

```
Responda à pergunta usando somente os trechos abaixo.
Se os trechos não contiverem a resposta, diga que não a encontrou.
Depois de cada afirmação, cite o número do trecho, como [2].

Trechos:
[1] ...
[2] ...

Pergunta: ...
```

Esse único prompt evita muitas alucinações e deixa as respostas mais fáceis de conferir.

## Como montar o seu primeiro RAG, passo a passo

1. **Escolha um caso de uso pequeno e real**: por exemplo, um FAQ de 30 páginas ou uma pasta de manuais de produto.
2. **Escreva 20 perguntas de teste** com as respostas corretas e as páginas em que elas estão. Esse é o seu conjunto de avaliação.
3. **Comece com uma configuração simples**: divida por títulos, gere embeddings com um modelo hospedado e armazene em um repositório vetorial leve ou até em um arquivo local, para um protótipo.
4. **Recupere de 3 a 5 chunks** e use a instrução acima.
5. **Rode as 20 perguntas** e marque cada resposta como correta, parcialmente correta ou errada. Anote se a falha foi de recuperação ou de geração.
6. **Melhore uma coisa por vez**: tamanho dos chunks, busca híbrida, re-ranking, redação do prompt.
7. **Mostre as fontes aos usuários** e crie um jeito de reportar respostas ruins.

Existem frameworks e serviços gerenciados que automatizam boa parte disso, e vários produtos de IA já trazem recursos prontos de "converse com os seus arquivos". É uma boa maneira de aprender o conceito antes de escrever código.

## Quando você não precisa de RAG

- O seu material cabe com folga no prompt, talvez com [prompt caching](/pt/guides/prompt-caching-explicado/) para manter barata a leitura repetida.
- A tarefa exige raciocínio ou escrita, não busca de fatos.
- O conhecimento é pequeno e estável o bastante para entrar nas instruções.

## RAG e agentes de IA

Um [agente de IA](/pt/guides/agentes-de-ia-explicados/) pode usar a recuperação como uma de suas ferramentas, decidindo quando buscar, o que buscar e se deve buscar de novo quando os primeiros resultados são fracos. Muitos sistemas modernos misturam as duas ideias.

## Pontos-chave

- O RAG recupera primeiro o texto relevante e depois pede ao modelo que responda com base nele.
- O pipeline: dividir, gerar embeddings, armazenar, recuperar e gerar com citações.
- É melhor que o ajuste fino para fatos que mudam, e consegue mostrar fontes.
- A qualidade depende sobretudo da divisão em chunks, da recuperação e de instruções claras.
- Teste com um conjunto fixo de perguntas antes de confiar.

Use o checklist inicial gratuito logo abaixo ao planejar o seu primeiro projeto.

## Perguntas frequentes

### O que significa RAG?

Retrieval-augmented generation, em português geração aumentada por recuperação: a geração do modelo é enriquecida com informações recuperadas.

### O RAG acaba de vez com as alucinações?

Não. Ele as reduz ao ancorar as respostas em texto fornecido, mas os modelos ainda podem interpretar mal ou generalizar demais. Citações, instruções rígidas e avaliação ajudam.

### Preciso de um banco de dados vetorial?

Em um protótipo pequeno, não necessariamente. Um arquivo simples ou um índice em memória pode bastar. Para coleções grandes ou atualizadas com frequência, um banco vetorial ou um banco de dados com busca vetorial é prático.

### Qual deve ser o tamanho dos chunks?

Não existe um número universal. Muitos projetos começam com algumas centenas de palavras e ajustam depois de testar. Respeite limites naturais, como títulos, e teste vários tamanhos com o seu conjunto de perguntas.

### O RAG é privado?

Depende de onde os seus documentos e embeddings ficam armazenados e de quais serviços os processam. Leia as políticas de dados de todos os provedores envolvidos e mantenha controles de acesso.
