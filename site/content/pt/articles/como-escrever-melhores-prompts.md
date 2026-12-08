---
id: prompts
title: Prompt na mesa de cirurgia: corrigindo um pedido fraco
description: Dissecamos um prompt fraco linha por linha, mostramos o que cada trecho custa e a versão reescrita, com modelo reutilizável e rotina de testes.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Um quadro rápido para decidir qual hábito aplicar, um modelo com delimitadores para texto colado, uma rotina de teste de cinco casos e uma lista de falhas típicas com links para os guias dos fornecedores.
verified: 2026-12-06
sources: Anthropic, Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI, Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: teardown
opening: question
---

Por que a mesma IA entrega a uma pessoa uma resposta afiada e utilizável e a outra, um texto morno? Quase sempre o modelo é o mesmo, e o que muda é o prompt. Prompt é o texto que você entrega a um modelo de IA para dizer o que quer. Bons prompts não são feitiços: são **instruções claras com contexto suficiente**, do tipo que você daria a um colega competente que acabou de chegar e não sabe nada da sua situação.

Em vez de listar regras, este guia pega **um prompt fraco e realista**, corta em partes linha por linha e o reconstrói. Cada correção corresponde a um hábito que você pode reaproveitar. É o guia para o uso do dia a dia; se você constrói produtos ou quer o catálogo de técnicas (cadeia de raciocínio, avaliação, saídas estruturadas), vale seguir depois para o [guia de engenharia de prompts](@guide:prompt-engineering-guide), mais técnico.

## O paciente: um prompt fraco (exemplo)

O prompt abaixo é um **exemplo que escrevemos para esta dissecação**. É típico do que as pessoas enviam, não a citação de alguém real nem resultado de benchmark.

```
1  Você é o melhor especialista em marketing do mundo. Respire fundo.
2  Escreva algo sobre a nossa nova assinatura de café para a newsletter.
3  Faça ficar bom, não muito longo, criativo mas profissional.
4  Aqui estão minhas anotações: [três páginas de anotações coladas]
5  Não cometa nenhum erro.
```

O que costuma voltar: um parágrafo genérico e animado, com detalhes inventados, tamanho errado e um tom que serviria para qualquer produto. Vamos ver o motivo, linha por linha.

## Dissecação: o que cada linha faz

Os hábitos citados a seguir são numerados: 1 objetivo e público, 2 contexto que falta, 3 formato da saída, 4 exemplos, 5 passos menores, 6 definição de “bom”, 7 iterar como um editor.

**Linha 1: “melhor especialista em marketing do mundo... respire fundo”.** Em grande parte, folclore. Um papel pode ajudar o modelo a escolher vocabulário e nível, mas elogio e frase ritual não acrescentam informação. Teste as mudanças na sua tarefa em vez de confiar em dica viral. A linha também não diz quem vai ler. *Correção: troque por objetivo e público (hábito 1).* Dizer quem é o leitor mostra ao modelo o que incluir, o que pular e que tom usar.

> Fraco: “Explique tokens.”
> Melhor: “Explique o que são tokens para o dono de uma pequena loja que nunca usou uma API de IA. Ele quer entender por que a fatura aumenta.”

**Linha 2: “Escreva algo sobre a nossa nova assinatura de café.”** “Algo” deixa ao acaso o tipo de texto, a finalidade e a chamada para ação. O modelo precisa adivinhar, e os palpites dele muitas vezes divergem do que você tinha em mente. *Correção: diga para que serve o resultado e qual é a única tarefa (hábitos 1 e 3).*

**Linha 3: “Faça ficar bom, não muito longo, criativo mas profissional.”** Cada adjetivo é impossível de medir. “Não muito longo” não tem número, “bom” não tem teste e “criativo mas profissional” puxa para dois lados. *Correção: descreva o formato e dê limites verificáveis: uma tabela, cinco tópicos, um e-mail de 150 palavras, campos nomeados (hábito 3).* Melhor ainda, mostre um exemplo (hábito 4). O [guia de prompts da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) chama os exemplos de uma das formas mais confiáveis de orientar formato, tom e estrutura, e sugere de 3 a 5 exemplos. O [guia de engenharia de prompts da OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) recomenda poucos pares de entrada e saída, bem diversos.

```
Reescreva nomes de produto neste estilo:
Entrada: "Super Mega Liquidificador 3000"
Saída: "Liquidificador 3000 - silencioso, jarra de 1,5 L"
Entrada: "Ultra Aspirador Limpa X"
Saída:
```

Garanta que os exemplos sejam o que você realmente quer, porque o modelo copia os padrões deles, inclusive os acidentais.

**Linha 4: as anotações coladas.** É o instinto certo (hábito 2: dar o contexto que o modelo não tem), com dois defeitos. Três páginas custam [tokens](@guide:tokens) (o [artigo de ajuda da OpenAI sobre tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) explica como contá-los) e podem enterrar a instrução, e nada separa os dados das instruções. *Correção: inclua só o que alguém de fora, mas esperto, precisaria e cerque o texto colado com etiquetas.* Decida também se a tarefa é de um passo ou de vários (hábito 5): em trabalhos grandes, peça primeiro um esqueleto, revise e só então peça cada seção.

**Linha 5: “Não cometa nenhum erro.”** Não dá para verificar, então não muda nada. O que ajuda é uma regra que o modelo consiga seguir: “Use apenas os fatos das anotações”, “Se algo estiver faltando, diga isso em vez de chutar” (hábito 6). Modelos de linguagem podem produzir texto confiante e errado; pedir que separem fatos de suposições, e conferir você mesmo as afirmações importantes, faz parte do uso responsável. O guia sobre [alucinações](@guide:hallucination) aprofunda o tema.

## A reconstrução: antes e depois

```diff
- Você é o melhor especialista em marketing do mundo. Respire fundo.
- Escreva algo sobre a nossa nova assinatura de café para a newsletter.
- Faça ficar bom, não muito longo, criativo mas profissional.
- Aqui estão minhas anotações: [três páginas de anotações coladas]
- Não cometa nenhum erro.
+ Papel: você é redator de uma pequena torrefação de café.
+ Objetivo: anunciar a assinatura a clientes atuais para que comecem o teste.
+ Público: quem prepara café em casa e já compra nossos grãos; tom amigável, sem jargão.
+ Tarefa: escrever o texto curto da newsletter.
+ Formato: um assunto de e-mail e depois de 90 a 110 palavras, terminando com uma frase de chamada para ação.
+ Padrão de qualidade: use só fatos de <notas>. Se faltar preço ou data de entrega, escreva "não informado".
+ <notas>
+ [só os parágrafos relevantes, não as três páginas]
+ </notas>
```

Veja o que mudou: cinco linhas vagas viraram seis linhas com rótulo mais um bloco cercado. Cada rótulo responde a uma pergunta que o modelo teria de adivinhar. O prompt ficou um pouco mais longo e gasta alguns tokens a mais, mas elimina o chute que provoca a segunda e a terceira rodada de ajustes.

## Depois da primeira resposta: edite como um editor (hábito 7)

O seu primeiro prompt é um rascunho. Leia a resposta, ache a lacuna e responda com um ajuste dirigido: “Mais curto, e tire o jargão.” “Mantenha o assunto, reescreva o corpo para iniciantes.” “Você supôs um público dos EUA. Os leitores estão no Brasil.” Um comentário específico vale mais do que “tente de novo”. Se a conversa ficar longa e bagunçada, abra um chat novo com um resumo curto do que aprendeu, como explica o guia da [janela de contexto](@guide:context).

Quando a resposta continuar fraca, use esta tabela para achar a causa:

| Sintoma | Causa provável | Correção |
| --- | --- | --- |
| Genérico demais | Faltam público ou contexto | Diga para quem é e dê um cenário concreto |
| Formato errado | Formato não especificado | Defina estrutura e tamanho |
| Longo demais | Sem limite de tamanho | Fixe número de palavras ou de itens |
| Fatos inventados | O modelo está chutando | Forneça o texto-fonte e aceite “não sei” |
| Ignora uma regra | Regra enterrada num prompt longo | Mova para o fim, curta e explícita |
| Resultado varia a cada rodada | Instrução vaga | Acrescente um exemplo e uma checklist |

## Modelo reutilizável

Copie e preencha os colchetes. Você não precisa de todas as linhas sempre; um pedido curto com objetivo e formato claros já vence a maioria dos prompts de uma linha só.

```
Papel: você é [papel] ajudando [público].
Objetivo: [para que serve o resultado].
Contexto: [fatos, material colado, restrições].
Tarefa: [a coisa específica a fazer].
Formato: [estrutura, tamanho, tom].
Padrão de qualidade: [regras a seguir; diga se não tiver certeza].
```

Regras permanentes, válidas em toda conversa, pertencem ao [prompt do sistema](@guide:system-prompts), que conta para a janela de contexto da mesma forma que a sua própria mensagem.

## Para se aprofundar

**Quadro de decisão: qual correção primeiro?**

| Seu problema | Tente primeiro | Contrapartida |
| --- | --- | --- |
| A saída é genérica | Público e contexto (hábitos 1 e 2) | Prompt mais longo, mais tokens |
| O formato continua escapando | Formato e depois um exemplo (hábitos 3 e 4) | O modelo pode copiar detalhes acidentais do exemplo |
| Raciocínio ou tarefa em várias partes dá errado | Passos (hábito 5) | Mais turnos, mais custo |
| Os fatos estão errados | Cole o texto-fonte e permita “não sei” | Você precisa fornecer e conferir a fonte |
| Quer o mesmo resultado todo dia | Salve um modelo e teste | Manutenção quando o modelo muda |

**Modelo para material colado.** Cerque texto não confiável para o modelo distinguir dados de instruções. Os guias da OpenAI e da Anthropic sugerem delimitadores ou etiquetas no estilo XML para isso:

```
<instrucoes>
Resuma o texto em <fonte> em 5 tópicos para [público].
Use apenas fatos de <fonte>. Se algo estiver faltando, escreva "não informado".
</instrucoes>
<fonte>
[cole o texto aqui]
</fonte>
```

Isso ajuda, mas não deixa você seguro. Se o texto colado vem de uma página da web ou de um e-mail, ele pode conter instruções próprias. Leia a entrada da OWASP sobre [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) antes de dar ferramentas a um modelo, e veja no guia de [agentes](@guide:agents) o que as ferramentas mudam.

**Rotina de cinco casos (15 minutos).** Antes de confiar num prompt, rode-o em cinco entradas reais: duas típicas, uma muito curta, uma bagunçada e uma que deveria ser recusada ou respondida com “não sei”. Anote primeiro o que você espera e só depois compare. O guia da OpenAI também aconselha fixar a versão do modelo e montar avaliações para prompts em produção.

**Falhas típicas:**

- Instruções que se contradizem (“seja breve” e “cubra tudo”).
- Colar a mesma regra três vezes com palavras diferentes.
- Exemplos todos iguais, e o modelo passa a repeti-los.
- Confiar num prompt que funcionou uma vez. Varie a entrada.

**Privacidade.** Não cole senhas, dados privados de clientes nem documentos confidenciais numa ferramenta sem entender e aceitar a política de dados dela, e verifique se as conversas podem ser usadas para melhorar modelos.

**Quando isto não se aplica:** Numa pergunta casual e isolada, uma frase simples basta. Em workflows automatizados, acrescente saída estruturada e avaliação. Modelos de raciocínio podem precisar de menos orientação passo a passo, então consulte o guia atual do seu fornecedor. Não medimos esses hábitos em benchmark próprio: eles vêm de orientações dos fornecedores e da prática, e o prompt do exemplo é ilustrativo. Para montar uma rotina completa de ferramentas, veja também o [workflow gratuito](@guide:free-workflow).

Baixe o [modelo de prompt e a folha de diagnóstico gratuitos](@res:prompts) abaixo para manter esses hábitos à mão.

## Principais pontos

- Específico vence esperto: objetivo, público, contexto, formato e padrão de qualidade.
- Troque adjetivos por limites que dá para verificar.
- Exemplos ensinam estilo mais rápido do que descrições.
- Quebre trabalhos grandes em passos e itere com retorno dirigido.
- Peça que o modelo sinalize incerteza e confira os fatos importantes.
- Guarde como modelo os prompts que funcionam.

## Fontes

**Última conferência: 2026-12-06.**
- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Perguntas frequentes

### Qual deve ser o tamanho de um prompt?

O necessário para incluir o objetivo, o contexto essencial e o formato, e nada além. Um prompt curto e preciso vence um longo e vago.

### Preciso ser educado com a IA?

A gentileza é opcional para o resultado. Instruções claras importam mais. Use o tom que mantiver você e a sua equipe confortáveis e consistentes.

### Os prompts funcionam igual em qualquer modelo?

Os hábitos se transferem bem, mas os modelos diferem em estilo e pontos fortes. Se um prompt render pouco, teste pequenas mudanças no modelo específico que você usa.

### Qual a diferença entre prompt do sistema e prompt do usuário?

O prompt do sistema define regras permanentes e o papel para a conversa toda, em geral posto pelo aplicativo ou pelo desenvolvedor. O prompt do usuário é o seu pedido do momento. Os dois contam para a janela de contexto.

### A IA pode escrever meus prompts?

Pode. Você pode pedir que o modelo transforme uma ideia solta num prompt estruturado ou que faça perguntas de esclarecimento antes. Revise o resultado e teste antes de confiar nele.
