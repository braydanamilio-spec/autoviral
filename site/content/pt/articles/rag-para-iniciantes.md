---
id: rag
title: RAG para iniciantes: as perguntas de um cético
description: RAG explicado pelas perguntas de um colega cético: o que é, quando evitar, como falha e como testar a recuperação antes de confiar nas respostas.
date: 2026-11-22
order: 5
resource: rag
value: Uma checagem mensurável da recuperação, uma tabela de decisão entre colar, RAG e fine-tuning e falhas comuns com fontes.
verified: 2026-12-06
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
related: context, caching, settings, choose-approach, agents
format: qa-interview
opening: mistake
---

O erro mais comum com RAG é montá-lo cedo demais: a equipe sobe um banco de dados vetorial, um pipeline de embeddings e um script de divisão em trechos para uma política de três páginas que cabia no prompt. O erro inverso é igualmente frequente: colar mil páginas em toda requisição e depois estranhar que ficou lento, caro e vago. Esta página é um bate-papo de perguntas e respostas, montado a partir do que um colega cético costuma perguntar antes de aprovar um projeto de RAG. As respostas são curtas de propósito.

## O básico

**P: O que é RAG em uma frase?**
Antes de o modelo responder, o seu software busca texto relevante numa fonte confiável e o coloca no prompt, para que o modelo responda a partir desse material e não só da memória dele. O nome vem de geração aumentada por recuperação (retrieval-augmented generation).

**P: Por que não colar todos os nossos documentos no prompt?**
Se couberem, faça exatamente isso. Todo modelo tem uma [janela de contexto](@guide:context) limitada e, mesmo quando uma coleção grande cabe, enviá-la inteira a cada pergunta é lento, caro e pode enterrar a passagem relevante. O RAG envia só os poucos trechos mais relevantes para cada pergunta.

**P: Quais são as peças?**
Duas fases. Antes, você coleta, limpa, divide em trechos, gera embeddings e guarda os documentos. A cada pergunta, você gera o embedding da pergunta, recupera os trechos mais próximos, monta o prompt e gera a resposta.

```
pergunta -> embedding -> busca no índice -> melhores trechos
                                              |
   prompt = instruções + trechos + pergunta -> modelo -> resposta + fontes
```

**P: O que é, de fato, um embedding?**
Uma lista de números que posiciona um trecho de texto num mapa de significado. “Como redefino minha senha?” e “esqueci meu login” caem perto uma da outra, apesar de terem poucas palavras em comum. Por isso a recuperação acha passagens que a busca por palavra-chave perde. Muitos sistemas em produção combinam as duas, o que se chama busca híbrida, para que termos exatos, como códigos de produto, continuem casando.

## As objeções do cético

**P: Ajustar o modelo (fine-tuning) não é a forma “certa” de ensinar nossos dados?**
Em geral, não para fatos. O fine-tuning muda comportamento e estilo; não entrega conhecimento confiável, citável e fácil de atualizar.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Melhor para | Fatos, documentos, informação que muda | Estilo, formato, comportamento especializado |
| Atualizar o conhecimento | Trocar ou adicionar documentos | Treinar o modelo de novo |
| Mostra as fontes | Sim | Não de forma natural |
| Esforço de montagem | Moderado | Maior |

**P: O RAG acaba com as alucinações?**
Não. Ele as reduz ao ancorar a resposta em texto fornecido. O modelo ainda pode ler mal uma passagem, juntar duas passagens de forma errada ou responder além do que o texto diz. O guia sobre [alucinações](@guide:hallucination) mostra o quadro geral.

**P: Posso confiar na resposta se ela cita uma fonte?**
Só se você conferir que a passagem citada sustenta a afirmação. A citação prova o que foi recuperado, não que o modelo leu corretamente. Faça amostragem manual das citações.

**P: Que instrução usar na etapa de geração?**
Algo bem direto:

```
Responda à pergunta usando apenas as passagens abaixo.
Se as passagens não contiverem a resposta, diga que não encontrou.
Depois de cada afirmação, cite o número da passagem, como [2].

Passagens:
[1] ...
[2] ...

Pergunta: ...
```

**P: É privado?**
Depende de onde ficam os documentos e os embeddings e de quais serviços os processam. Leia a política de dados de cada provedor e mantenha controles de acesso. Veja também o guia de [segurança no uso de IA](@guide:safety).

## Decisões

**P: Quando devo dispensar o RAG?**
Quando o material cabe com folga no prompt (talvez com [prompt caching](@guide:caching) para manter barata a releitura), quando a tarefa é de raciocínio ou redação e não de consulta a fatos, ou quando o conhecimento é pequeno e estável o bastante para morar nas instruções.

**P: Como escolher entre colar, RAG e fine-tuning?**

| Sua situação | Tente primeiro | Contrapartida |
| --- | --- | --- |
| Algumas dezenas de páginas, que quase não mudam | Colar tudo e usar cache | Simples, mas o custo cresce a cada pergunta |
| Centenas de páginas, que mudam toda semana | RAG com busca híbrida | Você cuida de divisão, indexação e avaliação |
| As respostas pedem um estilo da casa, não fatos | Prompts melhores e só depois fine-tuning | O fine-tuning não acrescenta fatos confiáveis e citáveis |

**P: Como o RAG se relaciona com agentes?**
Um [agente de IA](@guide:agents) pode usar a recuperação como uma ferramenta, decidindo quando buscar, o que buscar e se deve buscar de novo quando os resultados vêm fracos. Muitos sistemas modernos misturam os dois.

## Como ele falha

**P: Por que sistemas de RAG dão respostas ruins?**
Sobretudo por cinco motivos, na ordem em que vale conferir:

- Trechos ruins: um trecho corta uma tabela ao meio ou perde o título.
- Recuperação errada: a passagem certa existe, mas não está entre os primeiros resultados. Divisão melhor, busca híbrida e reordenação ajudam.
- Quantidade errada de contexto: dez trechos pouco relacionados distraem; um só pode não ter a resposta.
- O modelo ignora as fontes: diga explicitamente que ele deve responder só a partir delas.
- Documentos velhos ou contraditórios: versões antigas de uma política no índice geram respostas antigas.

**P: E o controle de acesso?**
Filtre pelas permissões de quem pergunta antes da recuperação, não depois da geração. Caso contrário, um usuário pode receber texto que nunca deveria ver.

## Para se aprofundar: torne a recuperação mensurável

**P: Como saber se a minha recuperação é boa?**
Meça antes de mexer no prompt. O esboço abaixo pressupõe `pip install sentence-transformers numpy`; o nome do modelo é uma opção pequena e comum que esta página não confirmou na documentação, então consulte a [documentação do Sentence Transformers](https://www.sbert.net/) para as escolhas atuais.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

trechos = ["...texto do trecho 0...", "...texto do trecho 1..."]   # seus próprios trechos
testes = [("Como redefino minha senha?", 0)]                       # (pergunta, índice do trecho certo)

modelo = SentenceTransformer("all-MiniLM-L6-v2")
emb = modelo.encode(trechos, normalize_embeddings=True)   # vetores unitários: produto escalar = cosseno

acertos = 0
for pergunta, certo in testes:
    q = modelo.encode([pergunta], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    acertos += certo in top3
print(f"taxa de acerto@3: {acertos}/{len(testes)}")
```

Rode com 20 perguntas que você mesmo escreveu. Se o trecho certo não aparece entre os 3 primeiros, conserte a recuperação antes. O número que ele imprime é seu, não um benchmark.

**P: Que falhas preocupam os especialistas?**

- **Trechos órfãos.** Um trecho que diz “a receita cresceu 3%” não nomeia a empresa. O texto da Anthropic sobre [recuperação contextual](https://www.anthropic.com/news/contextual-retrieval) acrescenta uma breve explicação no começo de cada trecho; nos conjuntos de teste dela, combinado com busca por palavra-chave, as falhas na recuperação dos 20 primeiros caíram de 5,7% para 2,9% (os seus resultados serão outros).
- **Viés de posição.** Os modelos usam com menos confiabilidade a informação do meio de entradas longas do que a do início ou do fim ([Liu et al.](https://arxiv.org/abs/2307.03172)). Ponha os melhores trechos primeiro e mantenha a quantidade pequena.
- **Documentos envenenados.** Uma página recuperada pode conter instruções dirigidas ao modelo. Trate o texto recuperado como dado e siga a [orientação da OWASP sobre prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): privilégio mínimo, conteúdo rotulado como não confiável e aprovação humana para ações arriscadas.

**P: Quando nada disso se aplica?**
Se a sua coleção inteira cabe num prompt, dispense o pipeline. Se as perguntas exigem raciocínio sobre muitos documentos de uma vez (por exemplo, “resuma todos os contratos”), a recuperação simples dos k melhores é um mau encaixe; considere busca com agente ou pré-resumos. A ideia original está em [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401); encare-a como contexto histórico, não como receita.

## Sua primeira montagem, em sete passos

1. Escolha um caso pequeno e real, como um FAQ de 30 páginas.
2. Escreva 20 perguntas de teste com as respostas corretas e as páginas em que elas estão.
3. Divida por títulos, gere os embeddings e guarde num índice leve.
4. Recupere os 3 a 5 melhores trechos e use a instrução acima.
5. Marque cada resposta como correta, parcial ou errada e anote se a falha foi na recuperação ou na geração.
6. Mude uma coisa de cada vez: tamanho dos trechos, busca híbrida, reordenação, redação.
7. Mostre as fontes aos usuários e dê a eles um jeito de relatar respostas ruins.

Use o [checklist inicial gratuito de RAG](@res:rag) abaixo ao planejar o seu primeiro projeto.

## Principais pontos
- O RAG recupera o texto relevante primeiro e depois pede ao modelo que responda a partir dele.
- Dispense-o quando o material couber no prompt.
- Ele vence o fine-tuning para fatos que mudam e pode mostrar fontes.
- A qualidade depende sobretudo da divisão em trechos, da recuperação e de instruções diretas.
- Teste com um conjunto fixo de perguntas antes de confiar.

## Fontes

**Última conferência: 2026-12-06.**

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers documentation](https://www.sbert.net/)

## Perguntas frequentes

### O que significa RAG?

Geração aumentada por recuperação (retrieval-augmented generation): a geração do modelo é aumentada com informação recuperada.

### O RAG elimina totalmente as alucinações?

Não. Ele as reduz ao ancorar as respostas no texto fornecido, mas o modelo ainda pode ler mal ou generalizar demais. Citações, instruções rígidas e avaliação ajudam.

### Preciso de um banco de dados vetorial?

Para um protótipo pequeno, não necessariamente: um arquivo simples ou um índice em memória pode bastar. Para coleções grandes ou atualizadas com frequência, um banco de dados vetorial ou um banco com busca vetorial é prático.

### Qual deve ser o tamanho dos trechos?

Não há número universal. Muitos projetos começam com algumas centenas de palavras e ajustam depois de testar. Respeite fronteiras naturais, como os títulos, e teste vários tamanhos contra o seu conjunto de perguntas.

### O RAG é privado?

Depende de onde ficam os seus documentos e embeddings e de quais serviços os processam. Leia as políticas de dados de todos os provedores envolvidos e mantenha controles de acesso.
