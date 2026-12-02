---
id: caching
title: Prompt caching explicado: pague menos por texto repetido
description: Veja como o prompt caching permite reaproveitar texto repetido, por que reduz custo e latência e como estruturar seus prompts para aproveitar.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
---

Se você desenvolve com APIs de IA, ou usa ferramentas construídas sobre elas, talvez tenha notado que quase toda requisição repete o mesmo bloco grande de texto: instruções longas, um guia de estilo, um resumo de código, um documento de referência. Você paga para processar esse texto idêntico várias e várias vezes. O **prompt caching** (cache de prompt) é um recurso que vários provedores oferecem para que a parte repetida seja reaproveitada em vez de recalculada, o que pode reduzir tanto o custo quanto o tempo de espera.

Este guia explica a ideia sem presumir que você seja desenvolvedor e depois mostra o que muda se for.

## O problema que o cache resolve

Um modelo de linguagem lê toda a entrada a cada requisição que você envia. Imagine um bot de suporte cujas instruções têm 6.000 tokens, seguidas de uma pergunta de cliente com 50 tokens. Sem cache, cada uma das mil perguntas diárias faz o modelo processar cerca de 6.050 tokens, e 99% disso é idêntico todas as vezes.

Essa repetição custa dinheiro, porque a entrada é cobrada por [token](/pt/guides/o-que-sao-tokens-em-ia/), e custa tempo, porque processar uma entrada longa demora mais do que processar uma curta.

## O que o prompt caching realmente faz

Quando o provedor processa o seu prompt, ele constrói uma representação interna desse texto. Com o cache, o provedor pode **guardar esse estado já processado do começo do seu prompt** por um período curto. Se a sua próxima requisição começar exatamente com o mesmo texto, o provedor carrega o estado guardado em vez de recalculá-lo e processa apenas a parte nova.

Pontos principais:

- A correspondência precisa estar no **início** do prompt e ser **idêntica**, caractere por caractere. Isso se chama correspondência de prefixo.
- O estado guardado é temporário. Os provedores o mantêm por um tempo limitado, em geral minutos, e renovam esse prazo quando ele é reutilizado. Os prazos exatos variam e podem ser configuráveis, então leia a documentação.
- A resposta que você recebe é do mesmo tipo da que receberia sem cache. O cache é uma otimização de como a entrada é processada, não uma mudança no comportamento do modelo.

## Como o preço costuma funcionar

Os detalhes de preço mudam, então trate isto como um padrão e confirme os valores na página de preços do seu provedor.

- A documentação da Anthropic descreve a cobrança de um **valor adicional pela gravação** de um prefixo de prompt no cache e de um **preço bem menor pela leitura** dele. As leituras do cache custam uma pequena fração do preço normal de entrada.
- A OpenAI aplica o cache automaticamente em modelos compatíveis, para prompts suficientemente longos, e dá um desconto sobre a parte da entrada que veio do cache.
- O Google oferece cache de contexto para o Gemini, com regras próprias de armazenamento e preço.

Como a gravação pode custar um pouco mais, o cache compensa quando o mesmo prefixo é reutilizado várias vezes dentro do tempo de vida do cache. Para um prompt enviado uma única vez, ele não ajuda.

## Quando o cache vale a pena

Bons candidatos:

1. **Prompts de sistema longos** compartilhados por todos os usuários, como políticas, guias de tom de voz e descrições de ferramentas.
2. **Documentos de referência** sobre os quais muitas perguntas são feitas: um manual, um contrato, um artigo científico.
3. **Exemplos few-shot**, os pares de entrada e saída que você inclui para ensinar um formato.
4. **Conversas de vários turnos e agentes**, em que a parte anterior da conversa é repetida a cada turno.
5. **Bases de código ou bases de conhecimento grandes** fornecidas como contexto a um assistente de programação.

Maus candidatos: prompts curtos, prompts que mudam por completo a cada requisição e tarefas pontuais.

## Como estruturar prompts para o cache

Como só um **prefixo** idêntico pode ser reaproveitado, a ordem importa.

**Coloque o conteúdo estável primeiro e o conteúdo variável por último.**

```
[ estável ]   instruções de sistema
[ estável ]   documentos de referência
[ estável ]   exemplos
[ variável ]  a pergunta atual do usuário
```

Erros comuns que quebram o cache:

- Colocar data e hora, nome de usuário ou um ID aleatório no topo do prompt.
- Reordenar exemplos ou ferramentas entre uma requisição e outra.
- Fazer pequenas edições nas instruções, que mudam o prefixo e criam uma nova entrada de cache.
- Inserir um item variável no meio e esperar que o texto depois dele seja reaproveitado. Tudo o que vem depois da primeira diferença é recalculado.

## Tamanho mínimo e outros limites

Os provedores costumam exigir um tamanho mínimo de prompt para o cache valer, e esse mínimo muda conforme o provedor e o modelo. Prompts muito curtos simplesmente não entram no cache. Os provedores também limitam quantos pontos de cache separados você pode marcar e por quanto tempo as entradas vivem. Confira sempre a documentação atual do modelo que você usa, porque esses detalhes são atualizados com frequência.

## Cache nas ferramentas que você já usa

Você não precisa chamar uma API para se beneficiar. Muitos assistentes de programação e ferramentas baseadas em chat usam cache nos bastidores para manter conversas longas e contextos grandes de projeto acessíveis e ágeis. Mesmo assim, os seus hábitos contam: manter uma descrição estável do projeto no início do contexto e evitar edições desnecessárias nela ajuda esses sistemas a reaproveitar o que já processaram. Se você usa um assistente como o Claude Code, o nosso [guia para iniciantes](/pt/guides/claude-code-para-iniciantes/) explica como arquivos de projeto e sessões se encaixam nisso.

## Cache versus outras ideias para economizar

| Técnica | O que economiza | Contrapartida |
| --- | --- | --- |
| Prompt caching | Custo e tempo da entrada repetida | Exige prefixos estáveis e armazenamento temporário |
| Prompts mais curtos | Tokens de todos os tipos | Menos detalhe para o modelo |
| Modelos menores | Preço por token | Pode reduzir a qualidade em tarefas difíceis |
| [RAG](/pt/guides/rag-para-iniciantes/) | Evita enviar documentos inteiros | Exige montar uma recuperação |
| Resumir o histórico | Tokens em chats longos | Perde-se algum detalhe |

Essas abordagens combinam bem. Um desenho comum é um prompt de sistema em cache, recuperação para os documentos relevantes e um resumo curto dos turnos anteriores.

## Como conferir se está funcionando

Se você usa uma API, leia as informações de uso devolvidas com cada resposta. Os provedores informam quantos tokens de entrada foram gravados no cache, lidos do cache e processados normalmente. Se o número de "leitura" continua em zero quando você esperava acertos, provavelmente o seu prefixo está mudando entre as requisições, ou o prompt é menor que o mínimo.

## Pontos-chave

- O prompt caching reaproveita a forma já processada de um prefixo de prompt idêntico.
- Ele reduz custo e latência para conteúdo repetido, não para prompts pontuais.
- Coloque o conteúdo estável primeiro e o variável por último.
- Não confie em preços ou prazos exatos vistos em um artigo. Consulte a documentação atual do provedor.
- Confirme pelos relatórios de uso que os acertos de cache estão acontecendo.

Pegue o checklist gratuito logo abaixo para auditar os seus próprios prompts antes de colocá-los em produção.

## Perguntas frequentes

### O prompt caching muda as respostas que recebo?

Não. Ele muda como a entrada é processada e cobrada, não o que se pergunta ao modelo. A qualidade da saída não deve ser afetada.

### Quanto tempo dura um prompt em cache?

Depende do provedor e das configurações. Muitos caches duram alguns minutos e são renovados a cada uso, e alguns provedores oferecem opções mais longas. Consulte a documentação para os valores exatos.

### Preciso ser desenvolvedor para usar?

O controle direto exige acesso à API. Quem não programa se beneficia de forma indireta, porque muitos produtos de IA usam cache internamente.

### Cache é o mesmo que o modelo se lembrar de mim?

Não. O cache é uma otimização temporária de desempenho sobre texto idêntico. Não é uma memória sobre você nem sobre os seus chats anteriores.

### O que faz um acerto de cache falhar?

Qualquer mudança no prefixo: redação diferente, conteúdo reordenado, um novo carimbo de data e hora, ou outro modelo ou outra lista de ferramentas. Mantenha estável o começo do prompt.
