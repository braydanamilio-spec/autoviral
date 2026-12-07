---
id: rag-hands-on-tutorial
title: Tutorial de RAG passo a passo: ensine a IA seu manual
description: Tutorial de RAG passo a passo: divida seu manual em trechos, gere embeddings, recupere-os e faça a IA responder com seus documentos e fontes.
date: 2026-12-25
publish_at: 2026-12-25T12:00
order: 111
category: agents-tools
tags: tutorial de RAG|embeddings|base de conhecimento
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: Reúna documentos>Divida em trechos>Gere embeddings e armazene>Recupere os melhores>Responda com fontes
glance: Ideia central=Primeiro recuperar, depois responder|Parte mais difícil=Bons trechos e documentos limpos|Checagem de segurança=Citar e verificar fontes
anchors: tutorial de RAG|RAG passo a passo|criar um sistema RAG|como fazer RAG|tutorial de geração aumentada por recuperação
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;Documentação da API da OpenAI: embeddings vetoriais|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: boas práticas de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: Intermediário
verified: 2026-12-02
value: Um script executável e sem dependências para dividir e recuperar trechos, com um teste de recall@k, uma tabela de decisão para divisão e recuperação e as falhas de segurança (prompt injection, controle de acesso) que a maioria dos tutoriais ignora.
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O artigo científico que deu nome ao RAG, de [Lewis e colegas](https://arxiv.org/abs/2005.11401), combina um gerador de texto pré-treinado com uma memória pesquisável de documentos, de modo que o modelo pode consultar informações em vez de depender só do que memorizou (essa é a nossa paráfrase do resumo do artigo). Essa é toda a ideia da geração aumentada por recuperação, e você consegue montar uma miniatura funcional em menos de uma hora. Este **tutorial de RAG passo a passo** é um miniprojeto: cinco marcos, cada um com um resultado que você pode conferir.

Se quiser o conceito antes, leia nossa [explicação de RAG para iniciantes](@guide:rag).

## O que você vai construir e do que precisa

Você vai construir um pequeno assistente que responde perguntas sobre um manual de funcionários e cita a seção usada. Ele tem duas fases: **indexação** (dividir o documento em trechos, transformar cada um em uma impressão digital numérica chamada embedding e armazená-los) e **resposta** (gerar o embedding da pergunta, achar os trechos mais próximos, colá-los no prompt e dizer ao modelo para responder só com base neles).

Você precisa de Python 3 (apenas a biblioteca padrão), um editor de texto e, se quiser, um assistente de chat onde colar o prompt final. Tempo: de 30 a 60 minutos. A etapa de embedding deste projeto é um substituto de brinquedo, do tipo saco de palavras, para que tudo rode offline; o Marco 5 mostra onde entra um modelo de embeddings real. Se você não tem certeza de que RAG é a ferramenta certa, veja a nota sobre quando não se aplica, perto do fim.

Tudo abaixo foi executado por nós em um ambiente Python 3 em 2026-12-02. As saídas mostradas são o que observamos no pequeno arquivo de exemplo, não afirmações sobre os seus documentos.

## Marcos

### Marco 1: crie um arquivo-fonte pequeno e limpo

Salve isto como `handbook.md`. É um manual de exemplo inventado, escrito em inglês para este tutorial:

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

Resultado esperado: um arquivo de quatro seções. Com os seus próprios documentos, mantenha os títulos (eles carregam significado), remova duplicatas e versões antigas, converta digitalizações em texto de verdade com OCR e anote nome do arquivo, seção e data para as citações. Verifique antes a confidencialidade; veja [como usar IA com segurança](@guide:safety).

### Marco 2: divida pelos títulos

Salve isto como `rag.py`. Ele divide pelos títulos de markdown, depois em janelas de palavras sobrepostas, e guarda o título como metadado:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Acrescente isto ao final e rode `python3 rag.py`:

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

Resultado esperado (o que vimos): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. Cada seção tem menos de 120 palavras, então há um trecho para cada uma. Em seções longas você veria vários trechos por título.

### Marco 3: busque e leia o primeiro resultado

Acrescente ao final do arquivo:

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

Resultado esperado (o que vimos): a primeira linha começa com `[Remote work]` e contém “up to 3 days per week”. O segundo resultado foi `[Annual leave]`, um lembrete de que a posição 2 costuma ser ruído.

### Marco 4: teste como um cético

A recuperação é onde a maioria dos sistemas RAG falha, então meça-a antes de mexer no prompt. Adicione perguntas com seção de origem conhecida:

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Resultado esperado (o que vimos): `recall@1 0.8` e `recall@3 1.0`. Uma pergunta errou na posição 1: a das refeições foi para “Security”, porque o embedding de brinquedo casa palavras em comum e “meals”, “business” e “trip” não aparecem no texto de Expenses, que diz “travelling”. Esse erro é a lição, não um bug na sua cópia. Um modelo de embeddings real captura o significado e deve lidar melhor com isso; meça para descobrir em vez de presumir. Use de 15 a 30 perguntas reais sobre os seus documentos e inclua algumas sem resposta nenhuma. Verifique a recuperação, a fidelidade, as recusas, as citações e como você vai atualizar o índice quando uma regra mudar.

### Marco 5: monte o prompt de resposta

Cole os melhores trechos neste modelo e envie a qualquer assistente de chat. Nosso [guia para escrever prompts](@guide:prompts) e o [guia de engenharia de prompts](@guide:prompt-engineering-guide) explicam por que cada parte está ali, assim como as [boas práticas de prompting da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):

```text
You are an assistant for our staff handbook. Answer the question using only the
excerpts below. If the answer is not in the excerpts, say "I could not find this
in the handbook." After each claim, cite the source in brackets with section name.

Excerpts:
[Remote work] Staff may work from home up to 3 days per week. ...

Question: How many days can I work from home?
```

Resultado esperado: uma resposta como “Up to 3 days per week [Remote work]”. Depois pergunte algo que o manual não cobre, como a política de licença parental. Esperado: a frase de recusa. Se o modelo responder de memória, aperte a instrução de usar “somente os trechos”. Para ir além, troque `embed` por uma chamada a um modelo de embeddings real; use o mesmo modelo para trechos e perguntas, registre o nome dele e gere novamente todos os embeddings se trocar. O [guia de embeddings da OpenAI](https://developers.openai.com/api/docs/guides/embeddings) é uma referência fácil de ler.

## Não funcionou

| Sintoma | Causa provável | Tente |
| --- | --- | --- |
| Documento certo, parágrafo errado | Trechos grandes demais | Trechos menores seguindo os títulos |
| Resposta cortada no meio da ideia | Trechos pequenos demais, sem sobreposição | Mais sobreposição, manter o título no trecho |
| Não acha códigos e termos exatos | Os embeddings os borram | Adicionar busca por palavra-chave (híbrida) |
| Trecho certo aparece em 6º | Ranqueamento fraco | Reranking, ou aumentar k |
| O modelo ignora os trechos | Falta um limite no prompt | Adicionar “somente os trechos” e a frase de recusa |
| `FileNotFoundError` | Pasta errada | Rodar a partir da pasta que contém `handbook.md` |

Adicione busca híbrida ou reranking só depois que a versão básica funcionar e você puder medir a diferença.

## Para se aprofundar: contexto do trecho, segurança, custo e limites

**Contexto perdido.** Um trecho pode perder o contexto do documento de onde veio. O texto da Anthropic sobre [recuperação contextual](https://www.anthropic.com/news/contextual-retrieval) acrescenta, antes da indexação, uma breve explicação de onde o trecho se encaixa. Ele relata que adicionar contexto e combinar busca por palavra-chave e por embeddings reduziu as recuperações falhas nos testes da própria Anthropic (por exemplo, de 5,7% para 2,9% nos 20 primeiros trechos, e ainda menos com reranking). Trate isso como resultados da empresa sobre os dados dela e meça nos seus.

**Segurança.** Trate o texto recuperado como não confiável: um documento pode conter instruções dirigidas ao modelo (prompt injection). Aplique o controle de acesso na hora da recuperação, para que cada pessoa receba só os trechos que pode ler. Registre quais trechos foram usados em cada resposta.

**Custo como cálculo.** O custo dos embeddings é aproximadamente (total de tokens em todos os trechos) x (preço do provedor por token), uma vez, mais o que for preciso gerar de novo quando houver mudanças. Conte os tokens com um tokenizador (veja [tokens](@guide:tokens)) e confira o preço atual. O custo de responder cresce com k x tamanho do trecho por pergunta, e os trechos ocupam a [janela de contexto](@guide:context).

**Dados ao vivo.** Se quiser que o assistente busque dados em ferramentas em vez de uma pasta estática, veja nosso [tutorial de servidor MCP](@guide:mcp-server-tutorial). O RAG reduz alucinações, mas não as elimina; veja [alucinação de IA](@guide:hallucination).

**Quando isto não se aplica:** Se o seu manual inteiro cabe com folga na janela de contexto do modelo e raramente muda, colá-lo pode ser melhor do que montar um pipeline. Se você precisa de respostas exatas e estruturadas, como totais, uma consulta a banco de dados é a ferramenta melhor. Um caminho sem código, como enviar arquivos a um assistente baseado em fontes, serve para experimentos pessoais, mas dá menos controle sobre a divisão e a recuperação; custos e limites variam, então confira os preços e veja as [melhores ferramentas de IA grátis](@guide:best-free-ai-tools).

## Comece com um checklist

Antes de apontar isto para documentos reais, passe pelo nosso [checklist inicial de RAG](@res:rag), gratuito. Ele transforma os marcos acima em um plano de uma página sobre documentos, divisão, testes e segurança, para você pegar os problemas no papel e não na frente dos colegas.

## Principais pontos

- O RAG encontra primeiro as partes relevantes dos seus documentos e depois pede ao modelo que responda com elas.
- O pipeline é: documentos limpos, trechos, embeddings, busca, prompt com citações, teste.
- Meça a recuperação com um teste de recall antes de editar o prompt.
- Diga ao modelo para responder só a partir dos trechos e avisar quando não encontrar algo.
- Teste também com perguntas sem resposta; o RAG reduz alucinações, mas não as elimina.

## Perguntas frequentes

### O que é RAG em termos simples?

RAG significa geração aumentada por recuperação. O sistema busca nos seus documentos os trechos mais relacionados à pergunta e os entrega à IA para que ela responda a partir deles, em vez de depender só do que aprendeu no treinamento.

### Preciso programar para montar um sistema RAG?

Não para um primeiro experimento. Alguns assistentes permitem enviar arquivos e fazer perguntas com citações. Para ter mais controle sobre a divisão, a busca e os custos, o próximo passo é um pequeno script ou um fluxo low-code.

### Qual é a diferença entre RAG e fine-tuning?

O RAG dá ao modelo informação atualizada no momento da pergunta e é fácil de atualizar mudando os documentos. O fine-tuning altera o comportamento do modelo com treinamento extra e combina mais com estilo ou formato do que com fatos que mudam.

### De que tamanho devem ser meus trechos?

Não existe um tamanho ideal único. Comece com trechos que contenham, cada um, uma ideia completa, como uma seção ou alguns parágrafos, adicione uma pequena sobreposição e teste a recuperação com perguntas reais antes de ajustar.

### O RAG impede a IA de alucinar?

Ele reduz o risco, porque o modelo tem o texto certo à frente, mas não o elimina. Recuperação ruim, documentos ausentes ou um prompt fraco ainda podem gerar respostas erradas, então exija citações e verifique as afirmações importantes.
