# O que são tokens em IA? Guia simples e direto

> O que são tokens de IA: as unidades que os modelos leem, escrevem e cobram. Veja como estimar a contagem e gastar menos tokens no dia a dia.

Se você já usou o ChatGPT, o Claude ou o Gemini, já esbarrou na palavra **token**. Ela aparece em páginas de preços, em limites de uso e em mensagens de erro como "maximum context length exceeded". Mesmo assim, a maioria das explicações ou ignora o assunto ou o enterra em matemática. Neste guia, você entende **o que são tokens de IA** em português claro, aprende a estimar a quantidade sem nenhuma ferramenta e ganha hábitos práticos que economizam dinheiro e tempo.

## O que é um token?

Um token é o menor pedaço de texto com que um modelo de linguagem trabalha. Antes de ler a sua mensagem, um programa chamado **tokenizador** corta o texto em partes. Essas partes são os tokens. O modelo nunca enxerga letras ou frases inteiras como você enxerga. Ele recebe uma sequência de IDs de tokens, que são apenas números apontando para itens de um vocabulário fixo.

Um token pode ser:

- uma palavra inteira e comum, como `de` ou `água`
- uma parte de uma palavra longa ou rara, como `in` + `acredit` + `ável`
- um único caractere ou sinal de pontuação
- um espaço colado à palavra que vem logo depois
- um trecho de código, como `def` ou `();`

A divisão exata depende do tokenizador do modelo. Famílias diferentes de modelos usam tokenizadores diferentes, então a mesma frase pode gerar contagens diferentes em produtos diferentes.

## Um jeito rápido de estimar tokens

Para uma estimativa aproximada, você não precisa de software. O [artigo de ajuda da OpenAI sobre tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) traz uma regra prática para texto comum em inglês: **um token equivale a cerca de quatro caracteres, ou a uns três quartos de uma palavra**. Na prática:

| Texto | Tamanho aproximado em tokens |
| --- | --- |
| Uma frase curta | 15 a 25 |
| Um parágrafo de cerca de 100 palavras | 130 a 140 |
| Uma página de cerca de 500 palavras | 650 a 700 |
| Um artigo de 5.000 palavras | 6.500 a 7.000 |

Encare esses números como referência. A contagem real varia conforme o vocabulário, a formatação e o idioma. Para saber o valor exato, use o contador do seu provedor: a Anthropic oferece um [endpoint de contagem de tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting), a OpenAI publica a biblioteca de código aberto [tiktoken](https://github.com/openai/tiktoken) e a API do Gemini tem um [método para contar tokens](https://aistudio.google.com/docs/tokens).

## Por que outros idiomas e código costumam custar mais

Os tokenizadores são construídos a partir de grandes coleções de texto, e o inglês costuma dominar essas coleções. Por isso, uma palavra em inglês muitas vezes vira um único token, enquanto palavras em português, alemão, francês ou vietnamita podem ser quebradas em mais pedaços. Em português, acentos e palavras longas podem render mais pedaços, mas só a contagem real do seu modelo diz quantos. A mesma ideia, expressa em dois idiomas, pode consumir quantidades bem diferentes de tokens. A diferença depende do tokenizador, então não existe um multiplicador único em que você possa confiar.

Código e dados estruturados se comportam de forma parecida. Indentação, colchetes, aspas e nomes longos de variáveis adicionam tokens. Um arquivo JSON formatado, com muitos níveis de aninhamento, pode ficar bem mais pesado do que a mesma informação escrita como uma lista curta.

A lição prática: **meça, não chute**, principalmente quando você trabalha em vários idiomas ou cola muito código.

## Por que os tokens importam

### 1. Tokens definem o preço

A maioria das APIs de IA cobra por token. Normalmente há uma tarifa para os **tokens de entrada** (o que você envia) e outra, geralmente mais alta, para os **tokens de saída** (o que o modelo escreve de volta). Assinaturas de aplicativos de chat escondem isso atrás de um valor mensal, mas ainda limitam o quanto você pode usar, e esses limites estão ligados ao consumo de tokens.

### 2. Tokens definem o limite de memória

Todo modelo tem uma **janela de contexto**, o número máximo de tokens que ele consegue tratar em uma única conversa. O seu prompt, as mensagens anteriores, os arquivos anexados e a resposta do modelo entram na conta. Quando o limite é atingido, o aplicativo recusa a mensagem, corta as mensagens antigas ou as resume. Nosso guia sobre a [janela de contexto](https://aistepguide.com/pt/guides/janela-de-contexto-explicada/) aborda isso em detalhes.

### 3. Tokens afetam a velocidade

Os modelos geram texto um token por vez. Uma resposta mais longa demora mais para chegar, e uma entrada mais longa demora mais para ser processada. Se você quer respostas mais rápidas, peça saídas mais curtas.

### 4. Tokens afetam a qualidade

Mais tokens nem sempre significa melhor. Um prompt enorme e sem foco pode soterrar a instrução importante. Entregar ao modelo exatamente o que ele precisa, e nada além disso, costuma melhorar a resposta e ainda reduz o custo.

## Como gastar menos tokens

Estes hábitos funcionam com praticamente qualquer ferramenta.

1. **Abra um chat novo para cada assunto novo.** Uma conversa longa é reenviada ao modelo a cada turno, então mensagens antigas e irrelevantes continuam custando.
2. **Seja específico sobre a saída.** "Resuma em cinco tópicos" é mais barato e mais útil do que um pedido aberto. Nossos [hábitos para escrever prompts](https://aistepguide.com/pt/guides/como-escrever-melhores-prompts/) mostram como.
3. **Cole só o necessário.** Em vez do documento inteiro, cole a seção relevante ou peça ao modelo que trabalhe a partir de um resumo curto escrito por você.
4. **Corte o que é só enfeite.** Assinaturas de e-mail, cabeçalhos repetidos e avisos longos acrescentam tokens sem acrescentar sentido.
5. **Use estrutura com critério.** Uma lista de tópicos organizada costuma ser mais leve que parágrafos longos de contexto, mas um JSON muito aninhado pode pesar mais que texto simples.
6. **Reaproveite instruções fixas.** Se você envia sempre as mesmas instruções longas, conheça o [prompt caching](https://aistepguide.com/pt/guides/prompt-caching-explicado/), que muitos provedores oferecem para reduzir o custo de textos repetidos.
7. **Escolha o tamanho certo de modelo.** Modelos menores custam menos por token e muitas vezes bastam para tarefas simples, como classificação ou formatação.

## Equívocos comuns

**"Um token é igual a uma palavra."** Não é verdade. Palavras curtas e comuns costumam ser um token, mas palavras longas, nomes e números podem ocupar vários.

**"Token é só o que eu digito."** Também não. Instruções de sistema, mensagens anteriores, arquivos enviados, resultados de ferramentas e a resposta do modelo, tudo isso conta.

**"Se a resposta é curta, a conta é pequena."** Alguns modelos gastam tokens extras em raciocínio interno antes de responder, e esses tokens de raciocínio podem ser cobrados como saída. Consulte a documentação do seu provedor para saber como isso funciona no modelo que você usa.

**"Todos os provedores contam do mesmo jeito."** Não contam. Confira sempre o contador do modelo específico que você está usando.

## Um pequeno exemplo na prática

Imagine que você cola um relatório de 3.000 palavras e pede um resumo. Pela regra prática, o relatório tem cerca de 4.000 tokens. Você acrescenta uma instrução de 50 palavras, uns 70 tokens, e recebe um resumo de 200 palavras, uns 270 tokens. Nesse único turno, você enviou cerca de 4.070 tokens de entrada e recebeu cerca de 270 de saída. Se agora você fizer uma pergunta de acompanhamento no mesmo chat, muitos aplicativos reenviam toda a troca anterior, então o próximo turno já começa com mais de 4.300 tokens antes mesmo de você digitar uma palavra. É por isso que abrir um chat novo, ou pedir ao modelo que trabalhe a partir de um resumo curto, economiza tanto.

## Para ir mais fundo

**Como a contagem funciona de verdade.** A maioria dos tokenizadores usa alguma variação de *byte pair encoding*: sequências de caracteres frequentes viram um único item do vocabulário, e as raras são partidas. Por isso `água` pode ser um token só, e um sobrenome incomum, vários. Os vocabulários mudam de uma geração de modelos para outra. A documentação da Anthropic informa que os modelos Claude 4.7 e posteriores usam um tokenizador mais novo, que gera cerca de 30% mais tokens para o mesmo texto. Se você orça custos, recontar é obrigatório antes de reaproveitar uma estimativa antiga.

**Conte você mesmo (só codificações da OpenAI).** Instale com `pip install tiktoken` e rode:

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # veja no README do tiktoken qual codificação o seu modelo usa
amostras = {
    "en": "Where is the nearest train station?",
    "pt": "Onde fica a estação de trem mais próxima?",   # troque pelo seu próprio texto
    "codigo": "def soma(a, b):\n    return a + b",
}
for nome, texto in amostras.items():
    print(nome, len(texto), "caracteres ->", len(enc.encode(texto)), "tokens")
```

O script não conta tokens do Claude nem do Gemini. Para esses, use os endpoints dos provedores listados nas fontes. E rode com os seus prompts de verdade, não com os nossos exemplos.

**Cálculo de custo (com premissas declaradas).** Suponha um chat que começa com um prompt de sistema de 1.000 tokens e em que cada turno acrescenta 500 tokens (a sua mensagem mais a resposta), sem cache. O turno *n* envia cerca de 1.000 + 500 × (n − 1) tokens de entrada. Em 10 turnos, você paga por aproximadamente 32.500 tokens de entrada, embora o chat termine com uns 6.000 tokens. A conta é `(entrada × preço_entrada + saída × preço_saída) / 1.000.000`, usando os preços por milhão de tokens da página de preços do seu provedor. Os números aqui são ilustrativos, não preços reais.

**Armadilhas para observar:**

- Estimar pelo número de palavras em português, vietnamita, código ou JSON, onde a proporção muda.
- Esquecer a entrada invisível: definições de ferramentas, prompts de sistema, documentos recuperados.
- Esquecer que tokens de raciocínio podem contar como saída.
- Definir um limite de saída baixo demais e receber a resposta cortada no meio da frase.
- Tratar a contagem como exata. A própria Anthropic chama o resultado do seu contador de estimativa.

**Quando este conselho NÃO se aplica.** Se você usa só um aplicativo de chat com assinatura fixa e nunca esbarra em limites, contar tokens não vale o seu tempo. A regra dos quatro caracteres também é pensada para o inglês: em português, meça.

## Pontos-chave

- Um token é um pedacinho de texto, algo em torno de quatro caracteres em inglês.
- Entrada e saída são contadas, e normalmente as duas são cobradas.
- As janelas de contexto são medidas em tokens, então os tokens limitam o quanto um modelo consegue "lembrar" de uma vez.
- Idioma, código e formatação mudam a contagem; use um contador de verdade quando isso importar.
- Prompts curtos e focados, chats novos e cache são as economias mais fáceis.

Quer um lembrete de uma página? Baixe o [guia rápido gratuito de tokens](https://aistepguide.com/pt/resources/guia-rapido-tokens/) logo abaixo e deixe-o ao lado do teclado. Se o seu problema é o modelo inventar dados, veja também nosso guia sobre [alucinações](https://aistepguide.com/pt/guides/alucinacoes-de-ia-o-que-sao/).

**Fontes (conferidas em 02/12/2026)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken no GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Perguntas frequentes

### Quantos tokens há em 1.000 palavras?

Em inglês comum, cerca de 1.300 a 1.400 tokens, usando a regra de três quartos de palavra por token. Outros idiomas, incluindo o português, e o código podem gerar contagens maiores, então use o contador do seu provedor para obter um número exato.

### Espaços e pontuação contam como tokens?

Sim, fazem parte do texto que o tokenizador processa. Os espaços geralmente ficam colados à palavra seguinte, e os sinais de pontuação costumam ser tokens separados.

### Imagens e arquivos também consomem tokens?

A maioria dos modelos modernos aceita imagens, PDFs e outros arquivos, e eles também são convertidos em tokens. A quantidade depende do tipo e do tamanho do arquivo e das regras do provedor, então consulte a documentação do seu modelo.

### Por que o mesmo texto gera contagens diferentes em ferramentas diferentes?

Cada família de modelos tem o seu próprio tokenizador, com vocabulário próprio. Vocabulários diferentes dividem o mesmo texto de maneiras diferentes, e por isso as contagens variam.

### Dá para ver o uso de tokens em um aplicativo de chat?

Alguns aplicativos mostram o consumo ou avisam quando a conversa está ficando longa. Se o seu não faz isso, estime com a regra dos quatro caracteres ou cole o texto em um contador de tokens do provedor.

---
AI Step Guide · https://aistepguide.com/pt/guides/o-que-sao-tokens-em-ia/
