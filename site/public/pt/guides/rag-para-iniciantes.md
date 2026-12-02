# RAG IA para iniciantes: use seus próprios documentos

> RAG IA explicado: como funciona a geração aumentada por recuperação, quando usar em vez de ajuste fino e como montar a primeira versão.

Os assistentes de IA sabem muita coisa, mas não conhecem os **seus** documentos: o manual da empresa, os manuais de produto, as suas anotações. Eles também param de aprender na data de corte do treinamento. A **geração aumentada por recuperação** (*retrieval-augmented generation*), quase sempre abreviada como **RAG**, é a forma mais comum de preencher essa lacuna. Neste guia de **RAG IA** para iniciantes, você vê como ele funciona, quais são as peças, onde costuma dar errado e como montar uma primeira versão pequena.

## A ideia em uma frase

RAG significa: **antes de o modelo responder, buscar informações relevantes em uma fonte confiável e colocá-las no prompt**, para que o modelo responda com base nesse material e não apenas na memória.

É como uma prova com consulta. O aluno (o modelo) continua sendo quem escreve a resposta, mas pode consultar o livro antes, e você consegue ver quais páginas ele usou.

## Por que não colar tudo no prompt?

Se o seu material é curto, pode colar, e deve. Para uma política de 3 páginas, colar é mais simples do que construir qualquer coisa. O problema aparece quando o material é grande. Todo modelo tem uma [janela de contexto](https://aistepguide.com/pt/guides/janela-de-contexto-explicada/) limitada e, mesmo quando uma coleção grande cabe, enviar tudo a cada pergunta é lento, caro e pode soterrar a parte relevante. O RAG resolve isso enviando só os **poucos trechos mais relevantes** para cada pergunta.

## Como o RAG funciona: o pipeline

Um sistema RAG típico tem duas fases. A ideia original está no artigo de [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401); leia-o como contexto histórico, não como receita.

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

Esse único prompt evita muitas [alucinações](https://aistepguide.com/pt/guides/alucinacoes-de-ia-o-que-sao/) e deixa as respostas mais fáceis de conferir.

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

- O seu material cabe com folga no prompt, talvez com [prompt caching](https://aistepguide.com/pt/guides/prompt-caching-explicado/) para manter barata a leitura repetida.
- A tarefa exige raciocínio ou escrita, não busca de fatos.
- O conhecimento é pequeno e estável o bastante para entrar nas instruções.

## RAG e agentes de IA

Um [agente de IA](https://aistepguide.com/pt/guides/agentes-de-ia-explicados/) pode usar a recuperação como uma de suas ferramentas, decidindo quando buscar, o que buscar e se deve buscar de novo quando os primeiros resultados são fracos. Muitos sistemas modernos misturam as duas ideias.

## Para ir mais fundo: torne a recuperação mensurável

Este artigo é o guia conceitual; aqui o foco é decidir e conferir.

**Quadro de decisão**

| Sua situação | Tente primeiro | Contrapartida |
| --- | --- | --- |
| Algumas dezenas de páginas, que quase não mudam | Cole tudo e use cache ([prompt caching](https://aistepguide.com/pt/guides/prompt-caching-explicado/)) | Simples, mas o custo cresce a cada pergunta |
| Centenas de páginas, que mudam toda semana | RAG com busca híbrida | Você cuida de chunking, indexação e avaliação |
| As respostas pedem um estilo da casa, não fatos | Prompts melhores e, depois, ajuste fino | O ajuste fino não acrescenta fatos confiáveis e citáveis |

**Uma checagem mínima de recuperação (cerca de 15 linhas).** Pressupõe `pip install sentence-transformers numpy`; o nome do modelo é uma opção pequena e comum, então veja a [documentação do Sentence Transformers](https://www.sbert.net/) para as escolhas atuais.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...texto do chunk 0...", "...texto do chunk 1..."]   # seus próprios chunks
testes = [("Como redefinir minha senha?", 0)]                   # (pergunta, índice do chunk certo)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # vetores unitários: produto escalar = cosseno

acertos = 0
for pergunta, certo in testes:
    q = model.encode([pergunta], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    acertos += certo in top3
print(f"taxa de acerto@3: {acertos}/{len(testes)}")
```

Rode com as suas 20 perguntas. Se o chunk certo não aparece entre os 3 primeiros, conserte a recuperação antes de mexer no prompt. O número impresso é seu, não um benchmark.

**Falhas que vale conhecer**

- **Chunks órfãos.** Um chunk que diz "a receita cresceu 3%" não cita a empresa. O texto sobre [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval), da Anthropic, acrescenta uma breve explicação a cada chunk; nos conjuntos de teste dela, as falhas de recuperação nos 20 primeiros resultados caem de 5,7% para 2,9% quando combinado com busca por palavras-chave (os seus resultados serão diferentes).
- **Viés de posição.** Os modelos usam a informação do meio de entradas longas de forma menos confiável do que a do começo ou do fim ([Liu et al.](https://arxiv.org/abs/2307.03172)). Ponha os melhores chunks primeiro e mantenha poucos.
- **Documentos envenenados.** Uma página recuperada pode conter instruções dirigidas ao modelo. Trate o texto recuperado como dado e siga a [orientação da OWASP sobre injeção de prompt](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilégio mínimo, conteúdo externo identificado como não confiável e aprovação humana para ações de risco.
- **Vazamento de acesso.** Filtre pelas permissões de quem pergunta antes da recuperação, não depois da geração.

**Quando este conselho NÃO se aplica.** Se o seu acervo inteiro cabe em um prompt, dispense o pipeline. Se as perguntas exigem raciocinar sobre muitos documentos ao mesmo tempo (por exemplo, "resuma todos os contratos"), a recuperação simples dos top-k serve mal; pense em busca com agente ou em resumos prévios.

## Pontos-chave

- O RAG recupera primeiro o texto relevante e depois pede ao modelo que responda com base nele.
- O pipeline: dividir, gerar embeddings, armazenar, recuperar e gerar com citações.
- É melhor que o ajuste fino para fatos que mudam, e consegue mostrar fontes.
- A qualidade depende sobretudo da divisão em chunks, da recuperação e de instruções claras.
- Teste com um conjunto fixo de perguntas antes de confiar.

Use o [checklist inicial gratuito de RAG](https://aistepguide.com/pt/resources/checklist-rag-inicial/) logo abaixo ao planejar o seu primeiro projeto.

**Fontes (conferidas em 02/12/2026)**

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Documentação do Sentence Transformers](https://www.sbert.net/)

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

---
AI Step Guide · https://aistepguide.com/pt/guides/rag-para-iniciantes/
