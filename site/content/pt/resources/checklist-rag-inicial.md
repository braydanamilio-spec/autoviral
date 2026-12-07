---
id: rag
title: Construa um RAG minúsculo com seus próprios documentos e teste-o
description: Construa um RAG minúsculo em cerca de 25 linhas de Python, rode um conjunto de teste de 17 perguntas e veja onde a recuperação falha: 11 de 12 perguntas literais acertam, 0 de 5 paráfrases.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: rag | recuperação | conjunto de teste | divisão em trechos | embeddings | avaliação
value: Um recuperador executável de 25 linhas, um conjunto de teste de 17 perguntas com os nossos resultados reais e um jeito de distinguir falhas de recuperação de falhas de geração.
image: /img/resources/rag-starter-checklist.svg
image_alt: Fluxo de documentos para trechos, índice e melhores resultados, com notas de teste de 11 de 12 para perguntas literais e 0 de 5 para perguntas parafraseadas.
---

Construímos um RAG pequeno sobre três documentos curtos e fizemos 17 perguntas a ele. Nas 12 perguntas que reutilizavam as palavras dos próprios documentos, o trecho certo apareceu em primeiro lugar 11 vezes. Nas 5 perguntas que diziam a mesma coisa com outras palavras, ele apareceu em primeiro lugar **0 vezes**. Essa diferença é a verdadeira lição do RAG: o pipeline é fácil, e o conjunto de teste é o que mostra se ele funciona.

![Pipeline do RAG minúsculo e os nossos resultados de teste|Documentos, trechos, índice, melhores resultados e a nota das 17 perguntas](/img/resources/rag-starter-checklist.svg)

Este é um mini-projeto. Você vai construir o recuperador, escrever um conjunto de teste, ler os resultados e decidir o que mudar. Se prefere ver o conceito primeiro, leia [RAG para iniciantes](@guide:rag). Se quer um tutorial completo com um manual, veja [o tutorial de RAG passo a passo](@guide:rag-hands-on-tutorial).

## Por que começar com uma versão minúscula

RAG significa: antes de o modelo responder, o seu código busca o texto mais relevante e o coloca no prompt. A maioria das falhas acontece nessa busca, não no modelo. Uma versão minúscula deixa você ver a busca falhar, com dados pequenos o bastante para você mesmo lê-los.

**Nosso conjunto de documentos.** As três checklists originais desta família de recursos (RAG, janela de contexto, prompt caching), como eram antes desta reescrita. Depois de dividir nos títulos `##` e descartar as seções com menos de 8 palavras, ficamos com **16 trechos** e cerca de 450 palavras de conteúdo. É pouco, mas é texto real, com sobreposição real entre os assuntos (os três mencionam “prompt”, “pergunta” e “resposta”), e é isso que torna a recuperação difícil.

## Passo 1: Decida se você precisa de RAG

- **O material é grande demais para colar em todo prompt.** Por quê: colar é mais simples e muitas vezes melhor. Como verificar: conte os tokens (cerca de 100 tokens para 75 palavras em inglês, segundo o [artigo de ajuda da OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Se tudo cabe na janela do seu modelo com espaço para a resposta, cole e pare por aí. Veja [prompting vs RAG vs fine-tuning](@res:choose-approach).
- **Um caso de uso pequeno e real.** Por quê: “conversar com todos os nossos documentos” não dá para testar. Como verificar: você consegue escrever 20 perguntas para ele.
- **Quem pode ver quais documentos.** Por quê: a recuperação ignora permissões, a menos que você as adicione. Como verificar: escolha dois usuários com direitos diferentes e confira que um trecho de um arquivo restrito nunca chega ao prompt do outro usuário.

## Passo 2: Prepare e divida

Primeiro limpe: remova menus, duplicatas e versões antigas. Depois divida ao longo dos títulos e parágrafos, com um pouco de sobreposição se as seções forem longas. Cada trecho mantém o nome do arquivo e o título, para que uma resposta possa citá-lo. Nosso script faz isso em poucas linhas.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Rodamos isso em 2026-12-02 com Python 3. Ele pontua os trechos pelas palavras em comum, ponderadas pela raridade (uma pontuação no estilo TF-IDF). Ele **não usa embeddings**, então é um recuperador por palavras-chave. Isso é de propósito: é a linha de base que um modelo de embeddings precisa superar.

## Passo 3: Gere embeddings e armazene (a versão real)

Num RAG de produção, você troca `score` por isto: gere o embedding de cada trecho uma vez, com um único modelo de embeddings, guarde os vetores num índice, gere o embedding de cada pergunta com **o mesmo modelo** e pegue os trechos mais próximos. Misturar dois modelos dá distâncias sem sentido. Como verificar: guarde o nome do modelo ao lado do índice e recuse consultas feitas com outro.

## Passo 4: Responda a partir dos trechos

Envie os 3 a 5 melhores trechos ao modelo com instruções rígidas. Use busca híbrida (palavras-chave mais vetores) se termos exatos, como códigos de produto, forem importantes. O prompt:

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

Como verificar: faça uma pergunta cuja resposta não está nos seus documentos. A resposta certa é “Não encontrei”. Se o modelo responder mesmo assim, aperte o prompt antes de mexer em qualquer outra coisa.

## Passo 5: O conjunto de teste e os nossos resultados

Escreva 20 perguntas com resposta conhecida e fonte conhecida. Nós escrevemos 17: 12 que reutilizam as palavras dos documentos e 5 paráfrases. Para cada uma, registramos a posição do trecho correto.

| Conjunto de perguntas | Perguntas | Trecho certo em 1º lugar | Trecho certo entre os 3 primeiros |
| --- | --- | --- | --- |
| Literais (reutilizam palavras do documento) | 12 | 11 | 12 |
| Parafraseadas (mesmo sentido, outras palavras) | 5 | 0 | 1 |

Quatro das paráfrases e onde elas ficaram:

| Pergunta | Trecho correto | Posição que obtivemos (de 16) |
| --- | --- | --- |
| Which things get billed against my token budget? | What fills the window | 6 |
| My bill did not drop after the change, what now? | Verify (caching) | 12 |
| How do I stop the bot from making things up? | Prompt for the generation step | 16 |
| Is it safe to ship this to customers? | Launch | 15 |

Posição 16 de 16: o trecho correto veio por último. Esses são **problemas de recuperação**: a passagem certa nunca chegou ao modelo, então nenhuma mudança no prompt resolve. Marque cada erro como recuperação (trechos errados) ou geração (trechos certos, resposta ruim). A correção depende de qual dos dois foi.

**Ressalva.** Escrevemos as 12 perguntas literais depois de ler os trechos, então essa nota é otimista. Usuários reais falam mais como as paráfrases.

## Passo 6: Mude uma coisa de cada vez

Próximos experimentos, nesta ordem, cada um rodado de novo nas mesmas 17 perguntas:

1. Troque a pontuação por palavras-chave por embeddings. As paráfrases devem melhorar.
2. Adicione busca híbrida, para que termos exatos ainda encontrem correspondência.
3. Teste tamanhos de trecho. Pequenos demais perdem contexto; grandes demais diluem a correspondência.
4. Adicione um re-ranker sobre os 10 primeiros para escolher os 3 melhores.
5. Só então edite o prompt.

Se uma mudança ajuda um conjunto e prejudica outro, mantenha a configuração antiga. Se mudar duas coisas ao mesmo tempo, você não saberá qual funcionou.

## Antes de lançar

Mostre as fontes aos usuários, dê a eles um jeito de reportar uma resposta ruim, remova ou rotule versões antigas de documentos e confira a política de privacidade de cada provedor envolvido. A lista para imprimir abaixo traz o conjunto completo.

## Erros comuns

- Testar com perguntas copiadas dos documentos e depois confiar na nota.
- Mudar a divisão em trechos e o prompt na mesma rodada.
- Deixar versões antigas dos documentos no índice.
- Esconder as fontes: sem citação, ninguém consegue conferir uma resposta.
- Pular o teste de “não encontrado”, e o bot inventa respostas.

## Para se aprofundar

**Métricas.** Os números acima são taxa de acerto em k (o trecho certo está entre os k primeiros). Para vários trechos relevantes por pergunta, acrescente o recall em k e uma pontuação que leve em conta a posição. Mantenha-os separados da qualidade da resposta, que exige avaliação humana ou por rubrica.

**Recuperação contextual.** O [post sobre recuperação contextual](https://www.anthropic.com/news/contextual-retrieval) da Anthropic descreve como acrescentar um breve contexto específico de cada trecho antes de gerar o embedding, para reduzir erros por perda de contexto. Teste isso no seu próprio conjunto; não presuma que os ganhos se repitam.

**Segurança.** O texto recuperado é entrada não confiável. Um documento pode conter instruções dirigidas ao modelo, e os trechos de arquivos restritos devem ser filtrados antes de chegarem ao prompt.

**Quando o nosso conselho não se aplica.** Se os seus dados cabem na janela, se você precisa de respostas exatas de um banco de dados (use SQL) ou se você precisa de uma habilidade nova em vez de fatos novos, o RAG provavelmente é a ferramenta errada.

## Perguntas frequentes

### De quantas perguntas de teste eu preciso?

Comece com 20: o bastante para ver um padrão, pouco o bastante para corrigir à mão. Depois, acrescente ao conjunto cada falha real de usuário.

### Um recuperador por palavras-chave é RAG “de verdade”?

A etapa de recuperação pode ser por palavras-chave, vetorial ou híbrida. Nossa versão por palavras-chave é uma linha de base a superar, não uma recomendação.

### Por que a recuperação falhou se a resposta estava nos documentos?

A pergunta e a passagem têm o mesmo sentido, mas não as mesmas palavras. Embeddings, busca híbrida e títulos de trecho melhores costumam ajudar. Meça em vez de adivinhar.

### Preciso de um banco de dados vetorial?

Para algumas centenas de trechos, um arquivo e um índice em memória bastam. Passe para um armazenamento vetorial quando o tamanho ou a velocidade exigirem.

### O RAG consegue acabar com as alucinações por completo?

Não. Ele as reduz ao dar fontes ao modelo, mas o modelo ainda pode ler mal as passagens. As citações permitem que os leitores confiram. Veja [alucinações de IA explicadas](@guide:hallucination).

## Fontes

Última conferência: 2026-12-02.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OpenAI API docs: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Nossos números de teste vêm da nossa própria execução do script acima em 2026-12-02. Eles valem apenas para aquele conjunto minúsculo de documentos.

## Relacionados

- [RAG para iniciantes: as perguntas do cético respondidas](@guide:rag)
- [Tutorial de RAG passo a passo](@guide:rag-hands-on-tutorial)
- [Prompting vs RAG vs fine-tuning](@res:choose-approach)
- [Janela de contexto explicada](@guide:context)
- [Solução de problemas da janela de contexto](@res:context)

## Checklist para imprimir {#print}

### Decida

- [ ] O material é grande demais para colar em todo prompt.
- [ ] Escolhi um caso de uso pequeno e real (por exemplo, um FAQ ou um manual).
- [ ] Sei quem pode ver quais documentos (regras de acesso).

### Prepare o conhecimento

- [ ] Documentos reunidos e limpos (menus e duplicatas removidos).
- [ ] Divididos em trechos ao longo dos títulos e parágrafos, com um pouco de sobreposição.
- [ ] Cada trecho mantém o título e a fonte, para poder ser citado.
- [ ] Embeddings gerados com um único modelo de embeddings, usado tanto para os trechos quanto para as perguntas.
- [ ] Trechos e embeddings guardados num índice (armazenamento vetorial ou banco de dados com busca vetorial).

### Responda

- [ ] O embedding da pergunta é gerado com o mesmo modelo.
- [ ] Os 3 a 5 melhores trechos são recuperados (teste busca híbrida para termos exatos).
- [ ] O prompt diz: responda só com base nas passagens, cite [n], diga se não encontrou.

### Teste

- [ ] 20 perguntas de teste com respostas e páginas de origem conhecidas.
- [ ] Cada resultado marcado como correto, parcialmente correto ou errado.
- [ ] Para cada falha, anotei: problema de recuperação ou problema de geração.
- [ ] Mudo uma coisa de cada vez: tamanho do trecho, busca híbrida, re-ranking, prompt.

### Lançamento

- [ ] As fontes estão visíveis para os usuários.
- [ ] Existe um jeito de reportar uma resposta ruim.
- [ ] Versões antigas de documentos foram removidas ou rotuladas.
- [ ] As políticas de privacidade de todos os provedores envolvidos foram conferidas.
