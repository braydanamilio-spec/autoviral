---
id: llm-explained
title: O que é um LLM? Grandes modelos de linguagem, simples
description: O que é um LLM? Entenda em linguagem clara como um grande modelo de linguagem prevê a próxima palavra, aprende com textos e escreve redações e código.
date: 2026-12-31
publish_at: 2026-12-31T12:00
order: 113
category: basics
tags: o que é um LLM|grandes modelos de linguagem|como a IA funciona
tagkeys: llm|language-models|how-ai-works
flow: O texto vira tokens>O modelo prevê o próximo token>Repete muitas vezes>O treinamento molda os palpites>Ferramentas e verificações
glance: Truque central=prever o próximo token|Aprende com=enormes quantidades de texto|Principal limite=fluente não é o mesmo que verdadeiro
anchors: o que é um LLM|grande modelo de linguagem|LLM explicado|como funcionam os LLMs|grandes modelos de linguagem
sources: Vaswani et al., Attention Is All You Need (arXiv)|https://arxiv.org/abs/1706.03762;;Ouyang et al., Training language models to follow instructions with human feedback (arXiv)|https://arxiv.org/abs/2203.02155;;Google for Developers: Machine Learning Crash Course|https://developers.google.com/machine-learning/crash-course;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: tokens, context, hallucination, prompts
level: Iniciante
verified: 2026-12-02
value: Uma demonstração executável de 15 linhas sobre temperatura e softmax que torna palpável a amostragem do próximo token, além de uma tabela para decidir quando a ferramenta certa é um LLM, um buscador ou código comum.
format: explainer-deep
opening: question
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Se um grande modelo de linguagem apenas adivinha a próxima palavra, como ele consegue escrever uma redação inteira? A resposta honesta é que "adivinhar a próxima palavra" é uma tarefa muito mais rica do que parece, e este guia explica **o que é um LLM** desmontando a máquina em camadas. Um LLM (*large language model*), ou grande modelo de linguagem, é a tecnologia por trás do ChatGPT, do Claude, do Gemini e de muitos outros assistentes. Você não precisa de matemática, mas vamos até uma demonstração que dá para rodar.

## Uma analogia: um autocompletar que leu uma biblioteca

Imagine a barra de sugestões acima do teclado do celular. Depois de "até" ela oferece três palavras. Agora imagine uma versão treinada não com as suas mensagens, mas com uma enorme coleção de livros, artigos, código e conversas, e treinada para seguir instruções em vez de apenas continuar frases. Dê a ela "O gato sentou no" e ela vai preferir "tapete" ou "chão". Dê um parágrafo, peça para continuar, e ela segue escolhendo o próximo pedaço, de novo e de novo.

A analogia tem limites, e vamos apontá-los pelo caminho. O teclado do celular olha a última ou as duas últimas palavras. Um LLM olha tudo o que há na conversa até ali. É dessa diferença que sai a redação.

## A máquina inteira em um diagrama

```text
seu texto
   |
   v
[ 1. Tokenizador ]  "The cat sat" -> [The][ cat][ sat]  -> números
   |
   v
[ 2. Transformer ]  muitas camadas; a atenção decide quais tokens
   |                anteriores importam para o próximo
   v
[ 3. Pontuações ]   uma pontuação para cada próximo token possível
   |
   v
[ 4. Amostragem ]   softmax -> probabilidades -> escolher um (temperatura)
   |
   v
token novo --> anexado ao texto --> volta ao passo 1 (repetir)
```

Cada resposta é esse ciclo executado muitas vezes. O treinamento decide os números dentro do passo 2. Todo o resto é contabilidade.

## Por dentro, camada por camada

### Tokens: o que o modelo realmente lê

Os modelos não leem palavras como você. O texto é cortado em **tokens**: às vezes uma palavra inteira, às vezes parte de uma palavra, um sinal de pontuação ou um espaço. Cada token vira uma lista de números. Limites, velocidade e cobrança costumam ser contados em tokens, não em palavras. Nosso guia sobre [o que são tokens](@guide:tokens) traz exemplos, e a [folha de referência gratuita sobre tokens](@res:tokens) ajuda a estimar custos e limites.

### Atenção: como um pronome encontra o seu substantivo

A invenção central é o **transformer**, apresentado no artigo de 2017 [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Seu mecanismo de atenção permite ao modelo pesar quais tokens anteriores importam mais para o próximo. Em "O troféu não coube na mala porque ele era grande demais", a atenção ajuda a ligar "ele" a "troféu", e não a "mala". Empilhar muitas camadas desse tipo permite ao modelo manter o fio de uma redação por vários parágrafos. É essa a parte que a analogia do teclado não consegue explicar.

### Treinamento: de onde vêm os números

O treinamento acontece em etapas, e os detalhes variam de empresa para empresa.

| Etapa | O que acontece | Efeito |
| --- | --- | --- |
| Pré-treinamento | Lê um volume muito grande de texto e aprende a prever os próximos tokens | Habilidade com a língua, conhecimento amplo |
| Ajuste por instruções | É treinado com exemplos de perguntas e boas respostas | Atende pedidos em vez de só continuar o texto |
| Treinamento por feedback | Feedback humano ou automatizado classifica as respostas; o modelo é empurrado para as preferidas | Mais útil, mais seguro, melhor formatado |
| Avaliação | Equipes testam erros, vieses e mau uso | Correções e novas versões |

O artigo sobre [treinar modelos de linguagem para seguir instruções com feedback humano](https://arxiv.org/abs/2203.02155) descreve uma forma influente de fazer a etapa de feedback. O [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) gratuito do Google é um próximo passo bem estruturado.

### Por que surge uma redação

Para prever bem o próximo token em bilhões de frases, um modelo precisa captar gramática, estilo, fatos comuns, como os argumentos se estruturam e como o código é formatado. Uma redação não é planejada como um plano humano. Ela emerge de milhares de escolhas bem informadas do próximo token, cada uma condicionada a tudo o que veio antes. Isso também explica por que um modelo pode começar uma frase com confiança e se encurralar no próprio argumento: ele nem sempre conhece o final quando escreve o começo.

## Veja a amostragem com os próprios olhos

O modelo gera uma pontuação (um *logit*) para cada próximo token possível. Uma função softmax transforma as pontuações em probabilidades, e a temperatura as reescala antes de um token ser escolhido. Isto roda em qualquer Python 3. As pontuações são inventadas para ilustrar, não foram tiradas de um modelo real:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # subtract max for numeric stability
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["mat", "floor", "sofa", "democracy"]
logits = [4.0, 3.0, 2.5, -2.0]          # made-up scores
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

Com temperatura 0,2, "mat" recebe cerca de 0,99; com 2,0, cai para cerca de 0,47 e as palavras improváveis ganham espaço. Temperatura baixa deixa a saída mais estável; alta, mais variada. Mesmo em ajustes muito baixos, modelos hospedados muitas vezes não são perfeitamente reproduzíveis, então não crie um teste que exija texto idêntico duas vezes. Nosso [guia de prompts](@guide:prompts) mostra como experimentar esses ajustes, e as [boas práticas de prompting da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) cobrem o lado das instruções.

## Onde a analogia quebra: limites e a ferramenta certa

**O que um LLM não é.** Não é um buscador: a menos que esteja conectado a uma ferramenta de busca ou de documentos, ele gera texto a partir de padrões em vez de consultar. Não é um banco de dados de fatos: ele armazena padrões estatísticos, então pode misturar ou inventar detalhes. E a fluência é uma propriedade da escrita, não uma garantia de exatidão.

**Por que ele inventa coisas.** O objetivo é uma continuação plausível; quando falta informação confiável, o texto mais plausível pode ser falso. Isso é mais provável com fatos obscuros, acontecimentos recentes, citações exatas, números e referências. Veja [alucinação de IA](@guide:hallucination).

**A memória é a janela de contexto.** O modelo só "vê" os tokens dentro da janela: suas mensagens, as respostas dele e quaisquer arquivos ou resultados de ferramentas. Ele não carrega memória escondida de conversas passadas, a menos que um recurso de memória esteja ligado. Veja o [guia da janela de contexto](@guide:context).

**Custo e limites de conhecimento.** No desenho transformer padrão, o trabalho de atenção cresce mais que linearmente com o tamanho da entrada, e essa é uma das razões pelas quais entradas longas custam mais e ficam mais lentas. Os provedores cobram por token e publicam os preços atuais. O modelo também não sabe nada posterior ao fim dos seus dados de treinamento, a menos que uma ferramenta forneça.

| Tarefa | Melhor opção | Por quê |
| --- | --- | --- |
| Redigir, reescrever, resumir um texto fornecido | LLM | Linguagem é o forte dele |
| Consultar um fato atual | Buscador, ou um LLM com busca | Precisa de fontes recentes e citáveis |
| Aritmética exata, datas, contagens | Código ou calculadora | Determinístico e testável |
| Respostas a partir dos seus documentos | LLM com recuperação de documentos | Entrega a ele o texto certo para ler |

Os hábitos práticos decorrem do mecanismo: seja específico (veja [como escrever melhores prompts](@guide:prompts) e o guia de engenharia de prompts), forneça o texto de origem quando os fatos importam, confira nomes, números, datas e citações, e trate a primeira resposta como rascunho. Nossa lista das [melhores ferramentas de IA grátis](@guide:best-free-ai-tools) mostra como os assistentes se diferenciam.

**Quando isto NÃO se aplica.** A imagem de "prever o próximo token" é precisa para o mecanismo central, mas os produtos reais acrescentam etapas de treinamento, ferramentas, busca e às vezes passos extras de raciocínio. Para esses sistemas, "ele só adivinha a próxima palavra" subestima o que o produto inteiro faz, enquanto "ele entende" exagera. O tamanho dos modelos muitas vezes não é publicado, então desconfie de qualquer contagem única de parâmetros que você vir citada.

## Pratique com tokens

O jeito mais rápido de sentir como um LLM funciona é olhar tokens e contexto na prática. Abra nossa [folha de referência gratuita sobre tokens](@res:tokens), teste um prompt seu e veja como uma mensagem mais longa ocupa mais da janela. Depois de ver isso, a previsão do próximo token deixa de ser uma abstração.

## Pontos-chave

- Um LLM é um grande modelo de linguagem treinado para prever o próximo token em um texto.
- A atenção sobre os tokens anteriores, repetida em ciclo, é o que transforma previsão em redações, código e conversa.
- O treinamento combina a leitura de grandes quantidades de texto com exemplos de instruções e feedback.
- Não é um buscador nem um banco de dados, e texto fluente ainda pode ser falso.
- Dê contexto e texto de origem, e confira os detalhes importantes.

## Perguntas frequentes

### O que é um LLM em palavras simples?

Um LLM é um programa de computador treinado com uma quantidade enorme de texto para prever o que vem depois em uma frase. Fazendo isso muitas vezes, ele consegue responder perguntas, resumir, traduzir e escrever. Ele não consulta respostas, a menos que esteja conectado a ferramentas.

### O ChatGPT é um LLM?

O ChatGPT é um produto de chat construído sobre grandes modelos de linguagem. O modelo é o motor; o aplicativo acrescenta a interface de conversa, as regras de segurança e às vezes ferramentas como busca ou leitura de arquivos. Claude e Gemini funcionam de forma parecida.

### Como os LLMs aprendem?

Primeiro aprendem padrões da língua prevendo texto em conjuntos de dados muito grandes. Depois são ajustados com exemplos de boas respostas e com feedback, para seguir instruções e se comportar de forma mais útil. As empresas usam métodos diferentes e raramente publicam todos os detalhes.

### Por que os LLMs erram fatos?

Eles geram texto plausível em vez de recuperar fatos verificados. Quando a informação é rara, ausente ou ambígua, a continuação mais plausível pode ser falsa. Forneça material de origem ao modelo e confira tudo o que for importante.

### Um LLM pensa ou entende?

Isso é debatido. Ele consegue realizar tarefas que parecem raciocínio, mas funciona processando números aprendidos a partir de texto e pode falhar de formas surpreendentes. O mais seguro é tratá-lo como uma ferramenta poderosa de texto cuja saída você revisa, não como uma mente infalível.
