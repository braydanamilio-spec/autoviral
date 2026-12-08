---
id: caching
title: Mini-projeto de prompt caching: veja o cache em 45 min
description: Monte um script que prova o prompt caching: grave o cache, leia de volta, quebre de propósito e calcule o seu ponto de equilíbrio de custo.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Acrescenta um cálculo de ponto de equilíbrio a partir dos multiplicadores de preço publicados, um trecho correto de cache_control e um roteiro para depurar a taxa de acertos.
verified: 2026-12-06
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

A documentação de prompt caching da Anthropic diz, em essência (paráfrase nossa), que o provedor pode reaproveitar um prefixo guardado do seu prompt em vez de processá-lo outra vez, e que o relatório de uso informa quanto foi gravado e quanto foi lido. Os guias da OpenAI e do Google descrevem a mesma ideia, cada um com seus detalhes. Entender isso na teoria é fácil. Ver os números mudarem na sua própria tela é melhor.

Neste mini-projeto você monta um script pequeno em Python, roda quatro vezes e observa o cache ser gravado, acertado, quebrado e recuperado. Reserve de 30 a 45 minutos e alguns centavos de uso da API. Você precisa de uma chave de API da Anthropic no ambiente e de Python 3. Se você só usa aplicativos de chat, não controla o cache (as ferramentas podem usá-lo por baixo dos panos), mas o modelo mental abaixo ainda ajuda a estruturar prompts longos.

## Por que vale a pena: o problema em um parágrafo

Um modelo de linguagem lê a entrada inteira a cada requisição. Imagine um bot de atendimento com 6.000 tokens de instruções e uma pergunta de cliente de 50 tokens. Sem cache, cada uma das mil perguntas diárias faz o modelo processar cerca de 6.050 tokens, e 99% disso é idêntico. A entrada é cobrada por [token](@guide:tokens), e entrada longa também demora mais para processar. Com cache, o provedor guarda por tempo limitado o estado já processado do **início** do prompt. Se a próxima requisição começar exatamente com o mesmo texto, ele carrega esse estado e processa só a parte nova. A resposta continua sendo o mesmo tipo de resposta: o cache muda como a entrada é processada e cobrada, não o comportamento do modelo.

## Marcos 0 e 1: preparar e montar o prefixo

### Marco 0: preparar o ambiente (5 minutos)

```
pip install anthropic
export ANTHROPIC_API_KEY="sua chave"   # nunca cole a chave no código nem no chat
```

Escolha um nome de modelo atual na lista de modelos da Anthropic e deixe à mão. Usamos um marcador de propósito no código, porque os nomes mudam.

**Resultado esperado:** `python -c "import anthropic"` não imprime nada e termina sem erro.

### Marco 1: montar um prefixo longo o bastante (5 minutos)

Os provedores exigem um tamanho mínimo de prompt para o cache valer. A Anthropic lista mínimos de 512 a 4.096 tokens, conforme o modelo, e prompts menores são processados sem cache e sem erro. Por isso a parte estável precisa ser nitidamente longa. Salve como `teste_cache.py`:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # lê ANTHROPIC_API_KEY do ambiente
MODEL = "MODEL_ID_HERE"         # marcador: escolha um modelo atual

FRASE = "Reembolsos são analisados pela equipe de suporte dentro do prazo descrito na seção quatro. "
ESTAVEL = "Você é um assistente de suporte. Siga esta política.\n" + FRASE * 400   # longo, nunca muda

def pergunta(texto, prefixo=ESTAVEL):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefixo,
            "cache_control": {"type": "ephemeral"},   # ponto de cache depois deste bloco
        }],
        messages=[{"role": "user", "content": texto}],
    )
    u = resp.usage
    print("criado:", u.cache_creation_input_tokens or 0,
          "| lido:", u.cache_read_input_tokens or 0,
          "| sem cache:", u.input_tokens)

modo = sys.argv[1]
if modo == "a":
    pergunta("Resuma a política em uma frase.")
elif modo == "b":
    pergunta("Como se chama o prazo de análise?")
elif modo == "c":   # quebra o prefixo de propósito
    pergunta("Resuma a política em uma frase.", prefixo=f"Hora: {time.time()}\n" + ESTAVEL)
```

**Resultado esperado:** o arquivo roda sem erro de sintaxe. Troque `MODEL_ID_HERE` antes do próximo passo.

## Marcos 2 a 4: gravar, acertar e quebrar o cache

### Marco 2: gravar o cache (5 minutos)

Rode `python teste_cache.py a`.

**Resultado esperado:** `criado` é um número grande (o tamanho do prefixo), `lido` é 0 e `sem cache` é pequeno (só a pergunta). Segundo a documentação, a entrada total é lido mais criado mais sem cache. A gravação pode custar um pouco mais do que a entrada normal: é o preço de entrada.

### Marco 3: acertar o cache (5 minutos)

Em até cinco minutos, rode `python teste_cache.py b`. A pergunta é outra, mas o prefixo é idêntico.

**Resultado esperado:** `lido` agora é quase igual ao `criado` anterior, `criado` é 0 e `sem cache` continua pequeno. Isso é um acerto de cache: você pagou o preço baixo de leitura pela parte longa.

### Marco 4: quebrar de propósito (5 minutos)

Rode `python teste_cache.py c`, que coloca um horário variável bem no topo.

**Resultado esperado:** `lido` volta a 0 e `criado` fica grande de novo. Uma mudança minúscula no começo invalidou tudo o que vem depois, porque a correspondência precisa estar no início e ser idêntica caractere por caractere (correspondência de prefixo).

A ordem importa, então este é o desenho a manter em projetos reais:

```
[ estável   ] prompt do sistema
[ estável   ] documentos de referência
[ estável   ] exemplos
[ variável  ] a pergunta atual do usuário
```

Outros quebra-caches comuns: nome de usuário ou ID aleatório perto do topo, troca de ordem de exemplos ou ferramentas entre requisições, pequenas edições nas instruções e um item variável no meio (tudo depois da primeira diferença é recalculado).

## Marco 5: calcular o seu ponto de equilíbrio (5 a 10 minutos)

Com os multiplicadores publicados pela Anthropic, conferidos em 2026-12-06 (gravação 1,25x para a vida padrão de 5 minutos, 2x para a opção de 1 hora e leitura 0,1x para a maioria dos modelos; a documentação lista multiplicadores de leitura menores para alguns modelos mais novos, 0,05x para o Opus 5.5 e o Sonnet 5.5, então use a linha do seu modelo), o custo em unidades de tamanho do prefixo vezes o preço-base de entrada é:

| Requisições dentro da vida do cache (N) | Sem cache | Com cache |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

A fórmula é `1,25 + 0,1 × (N − 1)`, supondo que toda requisição acerte. Para prompts de uso único, o cache perde. Se as requisições chegam com mais de 5 minutos de intervalo, cada uma paga a gravação de novo, e a opção de 1 hora pode servir melhor. Refaça a conta com a tabela de preços atual do seu provedor. Outros provedores diferem: o [guia de prompt caching da OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) diz que o cache vem ligado por padrão nos modelos compatíveis e desconta a entrada em cache em até 95%, conforme o modelo, e a [documentação de cache do Gemini](https://aistudio.google.com/docs/caching) descreve o cache implícito (sem sobretaxa de gravação) e o explícito, que você mesmo gerencia.

**Resultado esperado:** um número de N a partir do qual o cache começa a compensar no seu tráfego.

## Não funcionou: roteiro de diagnóstico

Se `lido` fica em 0 quando você esperava acertos, siga esta ordem:

1. O prefixo passa do tamanho mínimo do modelo? Prompts curtos simplesmente não entram no cache. Acrescente mais frases repetidas e tente de novo.
2. Compare os primeiros 500 caracteres de duas requisições. Horários e IDs são o culpado de sempre.
3. As definições de ferramentas ou a ordem delas estão mudando entre chamadas?
4. Passou mais do que a vida do cache entre as chamadas? Rode a e depois b, uma logo após a outra.
5. O bloco `cache_control` está no último bloco estável, e o modelo é o mesmo nas duas chamadas?
6. Na OpenAI, leia `cached_tokens` nos detalhes de uso e considere uma `prompt_cache_key` estável; as chaves influenciam o roteamento, mas não garantem o acerto.

## Para se aprofundar

**Onde o cache se encaixa.** Cache é uma alavanca de custo entre várias. Prompts menores economizam tokens de todo tipo, modelos menores baixam o preço por token, o [RAG](@guide:rag) evita enviar documentos inteiros e resumir o histórico enxuga chats longos. Um desenho comum, depois de aplicar os [hábitos de prompt](@guide:prompts), combina um prompt do sistema em cache, recuperação para os documentos relevantes e um resumo curto dos turnos anteriores. Tokens em cache continuam ocupando a janela: o cache muda o que você paga, não se eles contam. Veja o [guia da janela de contexto](@guide:context).

**Vida útil e limites.** O estado guardado é temporário, geralmente de minutos, e é renovado quando reutilizado. Os provedores também limitam quantos pontos de cache você pode marcar. Durações e mínimos mudam com frequência, então leia a documentação atual do seu modelo.

**Cache que você já usa.** Muitos assistentes de programação usam cache nos bastidores para que sessões longas saiam mais baratas. Manter uma descrição estável do projeto no começo do contexto ajuda a reaproveitá-la. O [guia do Claude Code](@guide:claude-code) explica como arquivos de projeto e sessões entram nisso.

**Segurança e privacidade.** O conteúdo em cache continua sendo dado seu. Leia os termos de retenção do provedor e nunca coloque segredos de um usuário específico num prefixo compartilhado.

**Quando isto não se aplica:** Aplicações de baixo volume, prompts abaixo do mínimo e tráfego espalhado ao longo de horas quase não ganham nada. Quem usa só aplicativo de chat não controla nada disso. Além disso, os nossos números vêm de multiplicadores publicados e de um script ilustrativo: não medimos latência, então meça a sua.

Baixe o [checklist gratuito de prompt caching](@res:caching) abaixo para auditar seus prompts antes de colocá-los em produção.

## Principais pontos
- O prompt caching reaproveita a forma já processada de um prefixo idêntico do prompt.
- Reduz custo e latência para conteúdo repetido, não para prompts de uso único.
- Coloque o conteúdo estável primeiro e o variável por último.
- Não confie em preços e prazos exatos de um artigo: confira a documentação atual do provedor.
- Verifique pelos números de uso que os acertos estão acontecendo, como nos marcos 2 a 4.

## Fontes

**Última conferência: 2026-12-06.**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Perguntas frequentes

### O prompt caching muda as respostas que recebo?

Não. Ele muda como a entrada é processada e cobrada, não o que é perguntado ao modelo. A qualidade da saída não deve ser afetada.

### Quanto tempo dura um prompt em cache?

Varia por provedor e configuração. Muitos caches duram alguns minutos e são renovados a cada uso, e alguns provedores oferecem opções mais longas. Consulte a documentação para os valores exatos.

### Preciso ser desenvolvedor para usar?

O controle direto exige acesso à API. Quem não programa se beneficia de forma indireta, porque muitos produtos de IA usam cache internamente.

### Cache é o mesmo que o modelo lembrar de mim?

Não. Cache é uma otimização temporária de desempenho sobre texto idêntico. Não é memória sobre você nem sobre as suas conversas passadas.

### O que quebra um acerto de cache?

Qualquer mudança no prefixo: redação diferente, conteúdo reordenado, um horário novo ou outro modelo ou lista de ferramentas. Mantenha estável o começo do prompt.
