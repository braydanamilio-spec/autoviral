---
id: tokens
title: Tokens em IA: 6 mitos que custam dinheiro
description: Seis crenças comuns sobre tokens de IA, o que é verdade e onde conferir nas fontes oficiais, com um jeito simples de contar e orçar tokens.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Acrescenta um script verificado de contagem de tokens, um cálculo de custo passo a passo para chats que crescem e uma lista de falhas comuns com links para fontes primárias.
verified: 2026-12-04
code_test: run
updated: 2026-12-04
sources: OpenAI: What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them;;OpenAI tiktoken|https://github.com/openai/tiktoken;;Anthropic: Token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting;;Anthropic: Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Google Gemini API: Tokens|https://aistudio.google.com/docs/tokens
quiz: Qual destes itens conta nos tokens de uma única requisição de chat?|3|Além da mensagem que você digitou, contam também as mensagens anteriores, o prompt do sistema, os arquivos anexados, os resultados de ferramentas e a própria resposta.|Só a mensagem que você acabou de digitar|Só a sua mensagem e a resposta|Instruções, mensagens anteriores, arquivos, resultados de ferramentas e a resposta;;Por que uma resposta de duas linhas ainda pode custar caro?|1|Alguns modelos gastam tokens de raciocínio (thinking) antes de responder, e eles podem contar como saída.|Tokens de raciocínio ocultos podem contar como saída|O tokenizador cobra por linha|Respostas curtas são cobradas a uma tarifa maior;;Dá para confiar numa única contagem de tokens em todos os provedores?|2|Não: cada família de modelos tem o seu tokenizador e o seu vocabulário, então o mesmo texto rende contagens diferentes.|Sim, o token é uma unidade padrão|Não, cada família tokeniza de um jeito|Só para texto em inglês
format: myth-fact
opening: generic-you-situation
---

Você cola um relatório comprido no chat, pede um resumo, recebe três parágrafos e conclui que a tarefa foi barata. Dias depois aparece um aviso de limite de uso, uma fatura de API maior do que o esperado ou a mensagem “maximum context length exceeded”. Nada quebrou. Você apenas contou em palavras, e o modelo conta em **tokens**.

Token é um pedaço pequeno de texto que o modelo lê e escreve, gerado por um programa chamado tokenizador. Abaixo estão seis suposições comuns que vale a pena conferir. Cada uma vem com o que é verdade e com o lugar onde você pode conferir.

## Seis mitos sobre tokens

### Mito 1: “Um token é igual a uma palavra”

**O que é verdade:** Palavras curtas e comuns costumam ser um token só, mas palavras longas, nomes raros, números e pontuação podem ocupar vários. A regra prática da OpenAI para texto comum em inglês é de cerca de quatro caracteres, ou três quartos de palavra, por token.

**Evidência:** O artigo [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) traz a regra e avisa que as contagens variam. Os tamanhos abaixo são conta nossa a partir dessa regra, não medições; use-os só como ordem de grandeza:

| Texto em inglês | Tamanho aproximado em tokens |
| --- | --- |
| Um parágrafo de cerca de 100 palavras | 130 a 140 |
| Uma página de cerca de 500 palavras | 650 a 700 |
| Um artigo de 5.000 palavras | 6.500 a 7.000 |

### Mito 2: “Token é só o que eu digito”

**O que é verdade:** A conta inclui prompt do sistema, mensagens anteriores, arquivos anexados, resultados de ferramentas e a própria resposta. A maioria das APIs cobra entrada e saída em separado, e a saída costuma ser mais cara por token.

**Evidência:** A documentação de [janelas de contexto da Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) lista o que ocupa a janela, e a página de preços do seu provedor mostra tarifas distintas para entrada e saída. É por isso que a [janela de contexto](@guide:context) enche mais rápido do que se imagina.

### Mito 3: “Resposta curta significa conta pequena”

**O que é verdade:** Alguns modelos gastam tokens extras com raciocínio interno antes de responder, e esses tokens de raciocínio podem contar como saída e ocupar a janela. Uma resposta de duas linhas pode esconder bastante trabalho.

**Evidência:** A página da Anthropic citada acima descreve como os tokens de raciocínio entram na janela. As regras de cobrança mudam por provedor e por modelo, então leia as notas de preço do modelo que você usa em vez de supor.

### Mito 4: “Todo provedor conta do mesmo jeito”

**O que é verdade:** Cada família de modelos tem seu tokenizador e seu vocabulário, e o mesmo texto rende contagens diferentes. Mesmo dentro de uma família, o vocabulário muda de uma geração para outra.

**Evidência:** A [documentação de contagem de tokens da Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) cobre o Claude, a biblioteca de código aberto [tiktoken](https://github.com/openai/tiktoken) cobre as codificações da OpenAI e o Google documenta os [tokens do Gemini](https://aistudio.google.com/docs/tokens) à parte. A Anthropic também informa que os modelos Claude 4.7 e posteriores usam um tokenizador mais novo, que gera cerca de 30% mais tokens para o mesmo texto. Uma estimativa antiga pode ficar errada depois de uma troca de modelo.

### Mito 5: “Outros idiomas e código custam o mesmo que o inglês”

**O que é verdade:** Tokenizadores nascem de grandes coleções de texto em que o inglês costuma dominar. Por isso o vietnamita e muitos outros idiomas muitas vezes são cortados em mais pedaços. Código e JSON bem indentado também engordam a conta com espaços, chaves, aspas e nomes longos de variáveis. Não existe um multiplicador único em que se possa confiar.

**Evidência:** Escrevemos 5 pares de frases em inglês e em vietnamita com o mesmo sentido e as contamos com o tiktoken 0.14.0 (2026-12-03). Totais:

| As mesmas 5 frases | cl100k_base | o200k_base |
| --- | --- | --- |
| Inglês | 53 | 53 |
| Vietnamita (NFC, a forma usual) | 111 (2,09x) | 77 (1,45x) |
| Vietnamita (NFD, acentos como marcas separadas) | 227 (4,28x) | 191 (3,60x) |

As frases e o script estão no [código-fonte do site](https://github.com/braydanamilio-spec/autoviral/blob/main/scripts/measure_vi_tokens.py). É uma amostra pequena, com só duas codificações da OpenAI, então leia como exemplo e meça o seu próprio texto (próxima seção). Se uma contagem parecer alta demais, tente normalizar para NFC com `unicodedata.normalize("NFC", text)`.

### Mito 6: “A contagem é exata”

**O que é verdade:** Contadores são ótimos para planejar, mas não são garantia de fatura. A Anthropic descreve o resultado do seu contador como estimativa, e o número real pode diferir um pouco.

**Evidência:** A própria página de [contagem de tokens da Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) diz isso. Use o contador para planejar e os campos de uso devolvidos a cada resposta para saber o valor verdadeiro.

## Confira em cinco minutos

Instale com `pip install tiktoken` e rode o script abaixo no seu próprio texto. Ele conta apenas codificações da OpenAI.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # ou tiktoken.encoding_for_model("gpt-4o")
amostras = {
    "en": "Where is the nearest train station?",
    "pt": "Onde fica a estação de trem mais próxima?",   # troque pelo seu próprio texto
    "codigo": "def soma(a, b):\n    return a + b",
}
for nome, texto in amostras.items():
    print(nome, len(texto), "caracteres ->", len(enc.encode(texto)), "tokens")
```

Como ler o resultado: compare quantos caracteres cabem em cada token nas três amostras. Se a linha em português ou a de código render menos caracteres por token do que a de inglês, os seus dados confirmam o mito 5 para essa codificação. Para Claude ou Gemini, use os endpoints dos próprios provedores, linkados acima. E rode com os seus prompts reais, não com os nossos exemplos.

## Quanto custa um chat que vai crescendo

Um exemplo com hipóteses declaradas. Você cola um relatório de 3.000 palavras, algo como 4.000 tokens pela regra prática. A sua instrução de 50 palavras vale uns 70 tokens e o resumo de 200 palavras, uns 270. O primeiro turno envia cerca de 4.070 tokens de entrada e recebe cerca de 270 de saída.

Se você faz uma pergunta de acompanhamento na mesma conversa, muitos aplicativos reenviam todo o histórico, e o turno seguinte já começa acima de 4.300 tokens antes de você digitar qualquer coisa. Abrir um chat novo, ou trabalhar a partir de um resumo curto escrito por você, evita essa repetição. Se as mesmas instruções longas vão em toda requisição, o [prompt caching](@guide:caching) pode baratear a parte repetida. Pedidos enxutos e específicos (veja os [hábitos de prompt](@guide:prompts)) mantêm os dois lados curtos, e a [recuperação (RAG)](@guide:rag) envia só os trechos que importam em vez do relatório inteiro.

## Para se aprofundar

**Como a contagem funciona de verdade.** A maioria dos tokenizadores usa alguma forma de codificação por pares de bytes: sequências frequentes de caracteres viram uma entrada única do vocabulário e as raras são quebradas. Por isso `água` pode ser um token e um sobrenome incomum, vários.

**Custo de um chat longo (hipóteses declaradas).** Suponha um chat que começa com um prompt do sistema de 1.000 tokens e em que cada turno acrescenta 500 tokens (a sua mensagem mais a resposta), sem cache. O turno *n* envia cerca de 1.000 + 500 × (n − 1) tokens de entrada. (Essa simplificação ignora a sua nova mensagem no turno que está sendo enviado.) Em 10 turnos você paga por aproximadamente 32.500 tokens de entrada, embora o chat termine com uns 6.000. A conta é `(entrada × preço_entrada + saída × preço_saída) / 1.000.000`, usando os preços por milhão de tokens da página do seu provedor. Os números são ilustrativos, não preços reais.

**Armadilhas para observar:**

- Estimar pelo número de palavras em português, vietnamita, código ou JSON, onde a proporção muda.
- Esquecer a entrada invisível: definições de ferramentas, prompts do sistema, documentos recuperados.
- Definir um limite de saída baixo demais e receber a resposta cortada no meio da frase.
- Reaproveitar uma estimativa antiga depois que o provedor trocou o tokenizador.

**Quando isto não se aplica:** Se você usa só um aplicativo de chat com assinatura fixa e nunca esbarra em limites, contar tokens não vale o seu tempo. A regra dos quatro caracteres também foi pensada para o inglês: em português, meça.

Quer um lembrete de uma página? Baixe o [guia rápido gratuito de tokens](@res:tokens) logo abaixo e deixe-o ao lado do teclado. Se o seu problema é o modelo inventar dados, veja também o guia sobre [alucinações](@guide:hallucination).

*Atualizado em 2026-12-04: acrescentamos a nossa medição com vietnamita e removemos uma estimativa sem fonte.*

## Principais pontos
- Token é um pedaço de texto, algo em torno de quatro caracteres em inglês, e nunca exatamente uma palavra.
- Entrada e saída são contadas, e normalmente as duas são cobradas.
- Idioma, código, formatação e o tokenizador do modelo mudam a contagem; use um contador de verdade quando isso importar.
- Chats novos, prompts focados e cache são as economias mais fáceis.

## Fontes

**Última conferência: 2026-12-04.**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken no GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Perguntas frequentes

### Quantos tokens há em 1.000 palavras?

Em inglês comum, cerca de 1.300 a 1.400 tokens, usando a regra de três quartos de palavra por token. Em outros idiomas, incluindo o português, e em código a contagem pode ser maior, então use o contador do seu provedor para obter um número exato.

### Espaços e pontuação contam como tokens?

Sim, fazem parte do texto que o tokenizador processa. Os espaços geralmente ficam colados à palavra seguinte, e os sinais de pontuação costumam ser tokens separados.

### Imagens e arquivos também consomem tokens?

A maioria dos modelos modernos aceita imagens, PDFs e outros arquivos, e eles também são convertidos em tokens. A quantidade depende do tipo e do tamanho do arquivo e das regras do provedor, então consulte a documentação do seu modelo.

### Por que o mesmo texto gera contagens diferentes em ferramentas diferentes?

Cada família de modelos tem o seu próprio tokenizador, com vocabulário próprio. Vocabulários diferentes dividem o mesmo texto de maneiras diferentes, e por isso as contagens variam.

### Dá para ver o uso de tokens em um aplicativo de chat?

Alguns aplicativos mostram o consumo ou avisam quando a conversa está ficando longa. Se o seu não faz isso, estime com a regra dos quatro caracteres ou cole o texto em um contador de tokens do provedor.
