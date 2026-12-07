---
id: embeddings
title: O que são embeddings? Uma busca por similaridade que você pode rodar
seo_title: O que são embeddings? Busca por similaridade
description: Embeddings transformam texto em listas de números para comparar significados. Veja a similaridade de cosseno em Python puro, onde falha e como testar.
order: 215
category: basics
tags: embeddings|busca semântica|similaridade de cosseno
tagkeys: embeddings|semantic-search|how-ai-works
flow: Texto>Modelo de embeddings>Vetor>Comparar vetores>Resultados ordenados
glance: Embedding=uma lista de números|Compare com=similaridade de cosseno|Regra=o mesmo modelo para todos os vetores
anchors: o que são embeddings|embeddings explicados|exemplo de similaridade de cosseno|busca semântica para iniciantes
sources: Curso intensivo de ML do Google: espaço de embeddings|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;Documentação da API da OpenAI: embeddings vetoriais|https://developers.openai.com/api/docs/guides/embeddings;;Documentação do Claude: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: busca semântica|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: modelos pré-treinados|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Iniciante
value: Um experimento executável que contrasta vetores que representam significado com vetores só de grafia, mostrando por que palavras em comum não são significado, mais um método para testar um modelo real.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um **embedding** é uma lista de números que representa um trecho de texto (ou uma imagem, ou outro item), produzida por um modelo de forma que itens com significado relacionado recebam listas próximas entre si. Não é um resumo, nem as próprias palavras. Você compara duas listas com um pouco de aritmética, e a pontuação diz o quanto o modelo as considera relacionadas. Esse é o motor da busca por significado.

O contraste com a busca comum é o ponto principal. A busca por palavra-chave pergunta “esses textos têm palavras em comum?”. A busca por embeddings pergunta “o modelo colocou esses textos perto um do outro?”. “Não consigo entrar na conta” e “Redefina sua senha” não têm nenhuma palavra relevante em comum, mas uma pessoa vê a ligação na hora.

## Um mapa, em palavras simples

Imagine alfinetar frases em um mapa. As frases sobre senhas se agrupam em um canto, as sobre reembolso em outro. Um embedding são as coordenadas de um alfinete. Mapas reais têm duas coordenadas; embeddings têm muitas mais, frequentemente centenas ou milhares.

O [curso intensivo de Machine Learning do Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) descreve um embedding como um vetor em um espaço de embeddings, no qual a distância entre dois itens pode ser lida como a similaridade relativa entre eles. Ele também avisa que dimensões isoladas raramente são tão compreensíveis quanto rótulos do tipo “grau de sobremesa”. Portanto, não espere que a posição 17 signifique “dinheiro”.

Modelos de embeddings são parentes dos [grandes modelos de linguagem](@guide:llm-explained), mas a saída é diferente. Um modelo de chat escreve texto. Um modelo de embeddings devolve números. Ambos leem o texto primeiro como [tokens](@guide:tokens).

## Para que as pessoas usam

O [guia de embeddings da OpenAI](https://developers.openai.com/api/docs/guides/embeddings) lista usos como estes:

| Uso | Pergunta que responde |
| --- | --- |
| Busca | Quais textos são mais relacionados à minha consulta? |
| Agrupamento | Quais mensagens formam grupos? |
| Recomendações | O que mais se parece com este item? |
| Detecção de anomalias | Qual item é diferente dos outros? |
| Classificação | De qual rótulo este texto mais se aproxima? |

Os cinco são o mesmo movimento: transformar coisas em vetores e depois comparar distâncias.

## Similaridade de cosseno, de uma vez

A pontuação comum é a **similaridade de cosseno**: o quanto duas setas apontam na mesma direção. Multiplique as posições correspondentes, some tudo e divida pelos dois comprimentos. Mesma direção dá 1. Ângulo reto dá 0. O comprimento é ignorado, então `[1, 2]` e `[10, 20]` pontuam 1.

Um exemplo resolvido com duas posições: tome `a = [3, 4]` e `b = [4, 3]`. Os produtos correspondentes são 12 e 12, total 24. Cada seta tem comprimento 5. Então a pontuação é 24 dividido por 25, ou 0,96.

A OpenAI recomenda a similaridade de cosseno para seus embeddings e observa que eles são normalizados para comprimento 1, de modo que um simples produto escalar dá o mesmo valor. A [documentação do Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) diz o mesmo sobre os embeddings da Voyage AI e afirma que a Anthropic não oferece modelo próprio de embeddings.

## O experimento: significado contra grafia

Aqui está uma busca minúscula que você roda só com Python. Ela tem duas partes:

- **Vetores que simulam significado**, definidos por mim à mão, com três posições rotuladas. Nenhum modelo os fez. Eles mostram o que um bom modelo de embeddings tenta fazer.
- **Vetores só de grafia** calculados a partir do texto: contagens de pedaços de três letras. São cálculos de verdade, e não sabem nada de significado.

Salve como `embed_demo.py` e execute `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

Ele imprime:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## O que o resultado mostra

O primeiro bloco acerta porque eu escrevi a resposta dentro dos números. Isso não é evidência sobre modelo nenhum. Mostra apenas a mecânica: quando textos relacionados têm vetores próximos, buscar é ordenar por pontuação.

O segundo bloco é a lição de verdade. Usando só a grafia, as três consultas escolhem a frase errada, com pontuações perto de zero. Os pares que combinam têm pouquíssimos pedaços de três letras em comum. Fechar essa lacuna é o trabalho de um modelo de embeddings treinado: ele aprende, com grandes quantidades de texto, quais expressões andam juntas, então você não rotula as posições.

Repare também que toda busca devolve algo. Mesmo uma pontuação de 0,07 gera uma “melhor correspondência”. Um sistema que nunca diz “nada relevante” vai mostrar bobagem com toda a confiança. Defina uma pontuação mínima e escolha-a a partir das suas próprias perguntas de teste, porque as faixas de pontuação variam entre modelos.

## Troque por um modelo real

Substitua os vetores feitos à mão por uma chamada a um modelo. Todo o resto (`cosine` e `search`) continua. Você tem duas grandes opções:

- **Uma API hospedada.** Você envia texto e recebe vetores. Confira os termos de dados e os preços atuais do provedor antes de enviar qualquer coisa privada.
- **Uma biblioteca local** como a Sentence Transformers. A [página de busca semântica](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) explica como converter uma coleção e uma consulta para o mesmo espaço. Os arquivos do modelo precisam ser baixados uma vez, e a qualidade varia.

Para idiomas além do inglês, procure um modelo multilíngue. A [página de modelos pré-treinados](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) lista alguns que cobrem o vietnamita entre muitos idiomas e aconselha testar os candidatos na sua própria tarefa em vez de confiar em um ranking.

Há uma regra sem exceções: converta os documentos e a consulta com o **mesmo modelo**. Vetores de modelos diferentes vivem em mapas diferentes. Se você trocar de modelo, gere tudo de novo.

Alguns modelos querem saber se um texto é uma consulta ou um documento. A [página da Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) chama de “assimétrica” a busca de pergunta curta para trecho longo e oferece métodos separados para consulta e documento. O parâmetro `input_type` da Voyage tem finalidade parecida.

## Teste antes de confiar

Escreva 20 consultas reais e marque qual texto deveria vir primeiro em cada uma. Rode a busca e conte quantas vezes o texto certo fica em primeiro e quantas vezes entre os três primeiros. Acrescente algumas consultas que não deveriam corresponder a nada. Depois compare dois modelos na mesma lista. É o mesmo hábito de qualquer [avaliação pequena](@guide:llm-eval).

Leia os erros. Causas típicas são textos muito curtos, textos longos que misturam vários assuntos, jargão interno e códigos exatos. Para códigos como `ERR-4012`, acrescente ao lado uma busca comum por palavra-chave.

## Onde isso se encaixa no RAG

A geração aumentada por recuperação usa a busca com embeddings para encontrar trechos e os entrega a um modelo de chat. Esta página para na etapa de busca. Para o fluxo completo, leia [RAG para iniciantes](@guide:rag) e depois construa o [tutorial prático de RAG](@guide:rag-hands-on-tutorial). Se não tiver certeza de que precisa de recuperação, compare com outras opções: prompting, RAG ou fine-tuning. O [checklist para começar com RAG](@res:rag) ajuda a planejar um primeiro projeto.

Muitos projetos úteis com embeddings não precisam de modelo de chat: agrupar chamados de suporte, achar perguntas quase duplicadas ou sugerir artigos relacionados. Cada um gera uma lista que você pode inspecionar.

## Para se aprofundar

**Normalize uma vez.** Divida cada vetor pelo próprio comprimento ao armazená-lo. Depois, a similaridade de cosseno é só um produto escalar, que sai mais barato.

**Dimensões custam memória.** Uma conta simples: 100.000 vetores vezes 1.024 números vezes 4 bytes dão cerca de 410 megabytes, antes de qualquer índice. Vetores mais curtos economizam espaço; meça quanta precisão você perde. Se você mesmo encurtar vetores da OpenAI, o guia diz para normalizar de novo.

**Busca em escala.** Comparar a consulta com todos os vetores é simples e exato. A página da Sentence Transformers sugere essa abordagem para coleções de até cerca de um milhão de itens; acima disso, veja índices de vizinhos mais próximos aproximados, que trocam um pouco de precisão por velocidade.

**Parecido não é verdadeiro.** “A loja abre no domingo” e “A loja fecha no domingo” tratam do mesmo assunto e podem pontuar bem perto. Similaridade não é concordância nem checagem de fatos.

**Vetores armazenados são dados.** Trate-os com o mesmo cuidado e as mesmas regras de acesso do texto de onde vieram.

## Limites desta página

Os vetores definidos à mão ilustram apenas a geometria. Não rodei aqui um modelo real de embeddings, então esta página não faz nenhuma afirmação sobre como qualquer modelo pontua as suas frases. Rode a sua própria lista de testes antes de depender de um.

## Principais pontos
- Um embedding é uma lista de números disposta para que itens relacionados fiquem perto.
- A similaridade de cosseno compara direção, não comprimento.
- Use um único modelo para documentos e consultas.
- Toda busca devolve um primeiro resultado, então defina e teste um limiar.
- Parecido não significa correto.

## Perguntas frequentes

### Embedding é a mesma coisa que token?

Não. Um token é um pedaço de texto que o modelo lê. Um embedding é um vetor que descreve um item, que pode ser uma frase ou um documento inteiro.

### Preciso de um banco de dados vetorial?

Não para uma coleção pequena. Uma lista na memória e a função `search` acima bastam para aprender e testar.

### Dá para recuperar o texto a partir de um embedding?

Um embedding não foi feito para ser decodificado, mas não o trate como anônimo. Proteja-o como o texto de origem.

### Por que a minha melhor correspondência está errada?

Muitas vezes o trecho de texto cobre vários assuntos, o modelo é fraco no seu idioma ou a consulta usa um código exato. Olhe os erros e acrescente busca por palavra-chave onde os termos precisam bater exatamente.

A seguir: [como o RAG usa essa busca](@guide:rag).
