# Como escrever prompts para IA: 7 hábitos que funcionam

> Aprenda a escrever prompts melhores com 7 hábitos práticos, exemplos de antes e depois, um modelo reutilizável e como corrigir respostas fracas.

Este é o guia para o uso do dia a dia: sete hábitos e um modelo pronto. Se você constrói produtos ou quer o catálogo completo de técnicas (cadeia de raciocínio, avaliação, saídas estruturadas), o caminho é a documentação dos fornecedores, citada nas fontes no fim.

Um prompt é o texto que você entrega a um modelo de IA para dizer o que quer. Bons prompts não são feitiços nem frases secretas. São **instruções claras com contexto suficiente**, as mesmas que você daria a um colega novo e competente que não sabe nada sobre a sua situação. Neste guia sobre **como escrever prompts** melhores, você vê sete hábitos que melhoram os resultados em qualquer grande assistente, um modelo para reutilizar e um jeito simples de consertar uma resposta decepcionante.

## Por que os prompts importam

Um modelo prevê uma resposta útil a partir do texto que recebe. Se o seu pedido é vago, ele precisa adivinhar o público, o tamanho, o formato e o objetivo, e os palpites muitas vezes diferem do que você tinha em mente. A solução raramente é "uma redação mais esperta". Quase sempre é **informação mais específica**.

## Hábito 1: Diga o objetivo e o público

Fraco: "Explique tokens."

Melhor: "Explique o que são tokens para o dono de uma pequena empresa que nunca usou uma API de IA. Ele quer entender por que a fatura está subindo."

Nomear o leitor diz ao modelo o que incluir, o que deixar de fora e que tom usar. Nomear a finalidade diz como é uma boa resposta.

## Hábito 2: Dê o contexto que o modelo não tem como saber

O modelo não conhece a sua empresa, os seus arquivos, as suas restrições nem o que você tentou ontem. Acrescente os fatos que importam:

- quem você é e para que serve a tarefa
- o contexto relevante, colado ou resumido
- restrições como orçamento, prazo, ferramentas ou limite de palavras
- o que você já tentou

Mas não cole tudo. Texto a mais custa [tokens](https://aistepguide.com/pt/guides/o-que-sao-tokens-em-ia/) e pode distrair. Inclua o que uma pessoa inteligente de fora precisaria saber.

## Hábito 3: Diga exatamente como a saída deve ser

Descreva o formato: uma tabela, cinco tópicos, um e-mail de 150 palavras, um JSON com campos nomeados, um plano numerado. Se quiser uma ordem ou títulos específicos, liste-os.

Fraco: "Me dê ideias para uma newsletter."

Melhor: "Me dê 8 ideias de pauta para uma newsletter voltada a fotógrafos iniciantes. Entregue uma tabela com três colunas: título, ângulo em uma frase e por que o leitor abriria."

## Hábito 4: Mostre um exemplo

Um ou dois exemplos do estilo ou da estrutura que você quer muitas vezes valem mais do que parágrafos de descrição. Isso se chama **few-shot prompting** (prompt com exemplos). O [guia de prompts da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) chama os exemplos de uma das formas mais confiáveis de orientar formato, tom e estrutura e sugere vários exemplos variados, e o [guia de engenharia de prompts da OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) recomenda alguns pares de entrada e saída diversos.

```
Reescreva nomes de produtos neste estilo:
Entrada: "Super Mega Liquidificador 3000"
Saída: "Liquidificador 3000 - silencioso, jarra de 1,5 L"
Entrada: "Aspirador Ultra Limpo X"
Saída:
```

Garanta que os exemplos correspondam ao que você realmente quer, porque o modelo vai copiar os padrões deles, inclusive os acidentais.

## Hábito 5: Divida tarefas grandes em etapas

Pedidos grandes e embaralhados geram respostas confusas. Divida o trabalho:

1. Peça um esboço.
2. Revise e corrija.
3. Peça cada seção em sequência.
4. Peça uma revisão final com base em um checklist.

Você também pode pedir que o modelo planeje primeiro: "Antes de escrever, liste as etapas que você seguirá e as informações que faltam." Deixar o modelo fazer perguntas costuma poupar várias rodadas de correção.

## Hábito 6: Defina o que é "bom"

Dê ao modelo critérios que ele possa verificar: "Use apenas os fatos do texto abaixo", "Mantenha as frases com menos de 20 palavras", "Cite o número do parágrafo de cada afirmação", "Se você não tiver certeza, diga isso em vez de chutar."

Essa última instrução é importante. Modelos de linguagem podem produzir textos confiantes e errados, o que chamamos de [alucinação](https://aistepguide.com/pt/guides/alucinacoes-de-ia-o-que-sao/). Pedir que separem fatos de suposições, e conferir você mesmo as afirmações importantes, faz parte de usar a IA com responsabilidade.

## Hábito 7: Itere como um editor

O seu primeiro prompt é um rascunho. Leia a resposta, encontre a lacuna e responda com um ajuste pontual:

- "Mais curto, e sem jargão."
- "Mantenha as seções 1 e 3 e reescreva a seção 2 para iniciantes."
- "Você presumiu um público dos EUA. Os leitores estão no Brasil."

Um retorno específico vale mais que "tente de novo". Se a conversa ficar longa e bagunçada, abra um chat novo com um resumo curto do que você aprendeu. Veja o nosso guia da [janela de contexto](https://aistepguide.com/pt/guides/janela-de-contexto-explicada/) para entender por que isso ajuda.

## Um modelo de prompt reutilizável

Copie este modelo e preencha os colchetes:

```
Papel: Você é [papel] ajudando [público].
Objetivo: [para que serve o resultado].
Contexto: [fatos, material colado, restrições].
Tarefa: [a coisa específica a fazer].
Formato: [estrutura, tamanho, tom].
Critério de qualidade: [regras a seguir; avise se tiver dúvida].
```

Você não precisa de todas as linhas toda vez. Um pedido curto com objetivo e formato claros já supera a maioria dos prompts de uma linha só.

## Como consertar uma resposta fraca: diagnóstico rápido

| Sintoma | Causa provável | Solução |
| --- | --- | --- |
| Genérica demais | Faltam público ou contexto | Diga para quem é e dê um cenário concreto |
| Formato errado | Formato não informado | Defina estrutura e tamanho |
| Longa demais | Sem limite de tamanho | Fixe um número de palavras ou de itens |
| Fatos inventados | O modelo está chutando | Forneça o texto-fonte e permita a resposta "não sei" |
| Ignora uma regra | Regra enterrada em um prompt longo | Mova-a para o fim, curta e explícita |
| Inconsistente entre execuções | Instrução vaga | Adicione um exemplo e um checklist |

## Palavras mágicas funcionam?

Frases como "respire fundo" ou "você é o maior especialista do mundo" são, na maior parte, folclore. Instruções de papel podem ajudar o modelo a escolher vocabulário e nível, mas uma tarefa concreta, o contexto e o formato pesam muito mais. Teste as mudanças na sua própria tarefa em vez de confiar em uma dica viral.

## Noções básicas de segurança e privacidade

Não cole senhas, dados privados de clientes nem documentos confidenciais em uma ferramenta sem entender e aceitar a política de dados dela. Confira nas configurações do aplicativo se as conversas podem ser usadas para melhorar os modelos. Mais cuidados no nosso guia de [segurança](https://aistepguide.com/pt/guides/como-usar-ia-com-seguranca/).

## Para ir mais fundo

**Qual hábito aplicar primeiro?**

| Seu problema | Tente primeiro | Contrapartida |
| --- | --- | --- |
| A saída é genérica | Hábitos 1 e 2 (público, contexto) | Prompt mais longo, mais tokens |
| O formato não para quieto | Hábito 3 e depois o 4 (exemplo) | O modelo pode copiar detalhes acidentais do exemplo |
| Raciocínio ou tarefa em várias partes dá errado | Hábito 5 (etapas) | Mais turnos, mais custo |
| Os fatos estão errados | Cole o texto-fonte e permita "não sei" | Você precisa fornecer e conferir a fonte |
| Precisa do mesmo resultado todo dia | Salve um modelo e teste | Manutenção quando o modelo muda |

**Modelo para material colado.** Isole o texto não confiável para que o modelo distinga dados de instruções. Os guias da OpenAI e da Anthropic sugerem delimitadores ou etiquetas no estilo XML para isso:

```
<instrucoes>
Resuma o texto em <fonte> em 5 tópicos para [público].
Use apenas fatos que estejam em <fonte>. Se algo faltar, escreva "não consta".
</instrucoes>
<fonte>
[cole o texto aqui]
</fonte>
```

Isso ajuda, mas não deixa você seguro. Se o texto colado vem de uma página da web ou de um e-mail, ele pode conter instruções próprias; leia a [entrada sobre injeção de prompt da OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) antes de dar ferramentas a um modelo.

**Rotina de cinco casos de teste (15 minutos).** Antes de confiar em um prompt, rode-o com cinco entradas reais: duas típicas, uma muito curta, uma bagunçada e uma que deveria ser recusada ou respondida com "não sei". Anote antes o que você espera e depois compare. O guia da OpenAI também recomenda fixar a versão do modelo e montar avaliações para prompts em produção.

**Armadilhas:**

- Contradizer-se ("seja breve" e "cubra tudo").
- Colar a mesma regra três vezes com palavras diferentes.
- Exemplos todos iguais, e o modelo se agarra a eles.
- Confiar em um prompt que funcionou uma vez. Varie a entrada.
- Tratar um prompt viral como comprovado. Não fizemos benchmark próprio dos sete hábitos; eles vêm da orientação dos fornecedores e da prática.

**Quando este conselho NÃO se aplica.** Para uma pergunta casual e pontual, uma frase simples basta. Em pipelines automatizados, acrescente saída estruturada e avaliação. Modelos de raciocínio podem precisar de menos orientação passo a passo, então consulte o guia atual do seu fornecedor.

## Pontos-chave

- Ser específico vence ser criativo: objetivo, público, contexto, formato e critério de qualidade.
- Exemplos ensinam o estilo mais rápido do que descrições.
- Divida trabalhos grandes em etapas e itere com retornos pontuais.
- Peça que o modelo sinalize incertezas e confira os fatos importantes.
- Guarde os prompts que funcionam como modelos.

Baixe logo abaixo o [modelo de prompt gratuito e o guia de diagnóstico](https://aistepguide.com/pt/resources/modelo-de-prompt/) para manter esses hábitos à mão. Quer automatizar o que funcionou? Veja o [fluxo gratuito de trabalho com IA](https://aistepguide.com/pt/guides/ferramentas-de-ia-gratis-fluxo-de-trabalho/).

**Fontes (conferidas em 02/12/2026)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Perguntas frequentes

### Qual deve ser o tamanho de um prompt?

O necessário para incluir o objetivo, o contexto essencial e o formato, e nada além. Um prompt curto e preciso vence um longo e vago.

### Preciso ser educado com a IA?

A educação é opcional para o resultado. Instruções claras importam mais. Use o tom que mantiver você consistente e a sua equipe confortável.

### Os prompts funcionam igual em todos os modelos?

Os hábitos se transferem bem, mas os modelos diferem em estilo e pontos fortes. Se um prompt render pouco, teste pequenas mudanças no modelo específico que você usa.

### Qual é a diferença entre prompt de sistema e prompt do usuário?

O prompt de sistema define regras permanentes e o papel do modelo durante toda a conversa, e costuma ser colocado pelo aplicativo ou pelo desenvolvedor. O prompt do usuário é o seu pedido no momento. Os dois contam para a janela de contexto.

### A IA pode escrever os meus prompts?

Pode. Você pode pedir que um modelo transforme uma ideia solta em um prompt estruturado ou que faça perguntas de esclarecimento antes. Revise o resultado e teste antes de depender dele.

---
AI Step Guide · https://aistepguide.com/pt/guides/como-escrever-melhores-prompts/
