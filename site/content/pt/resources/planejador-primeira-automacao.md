---
id: automation
title: Planejador da primeira automação: um exemplo preenchido para copiar
description: Planeje sua primeira automação com IA em uma página. Veja o planejador preenchido com um exemplo real, com tempo economizado, o prompt, as regras de segurança e o plano de testes.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: automação com ia | planejamento de workflow | primeira automação | n8n | automação de e-mail | modelo de prompt de ia
value: Um planejador preenchido de ponta a ponta para uma automação concreta, com cálculo do tempo economizado, um prompt que funciona e um plano de testes que você pode adaptar.
image: /img/resources/first-automation-planner.svg
image_alt: O planejador da primeira automação preenchido para a caixa de entrada de uma loja: objetivo, gatilho, entrada, etapa de IA, saída e responsável, tudo apenas em rascunho, com revisão humana.
---

Uma boa primeira automação economiza cerca de 40 minutos por semana, não mexe com dinheiro e nunca envia nada sozinha. Esta página mostra o planejador preenchido para um exemplo, para que você veja como é o “bom” antes de preencher o seu.

![O planejador preenchido para a caixa de entrada de uma loja|Exemplo: classificar e redigir respostas, só rascunhos, uma pessoa revisa.](/img/resources/first-automation-planner.svg)

## O exemplo: a caixa de entrada de uma loja

A Dana tem uma pequena confeitaria online. Uma caixa de entrada compartilhada recebe cerca de 25 e-mails por semana, quase todos “Onde está meu pedido?”, “Posso mudar a data?” e, de vez em quando, uma reclamação. Ela gasta cerca de 2 minutos em cada um: ler, decidir o tipo, escrever uma resposta. Dá cerca de 50 minutos por semana.

**Premissas, declaradas para você poder mudá-las:** 25 e-mails por semana, 2 minutos cada um à mão, 10 minutos por semana para revisar rascunhos. Tempo economizado: 50 menos 10 = cerca de 40 minutos por semana. Se o seu volume for de 5 e-mails, a economia é pequena e este não é um bom primeiro projeto.

Este exemplo é inventado para ensinar. Os seus números serão diferentes.

## Etapa 1: descreva (preenchida)

| Campo | Resposta da Dana |
| --- | --- |
| Objetivo (uma frase) | Classificar cada e-mail que chega à loja e salvar um rascunho de resposta, para gastar cerca de 40 minutos a menos por semana. |
| Gatilho (o que inicia, com que frequência) | Chega um novo e-mail na caixa compartilhada; cerca de 25 por semana. |
| Entrada (dados exatos recebidos) | Assunto e texto do corpo. Sem anexos. Sem dados de pagamento. |
| Etapa de IA (o que deve fazer) | Escolher um rótulo (pedido, reclamação, outro) e escrever um rascunho curto em tom amigável. |
| Saída (para onde vai o resultado) | Um rótulo no e-mail e um rascunho salvo na caixa de entrada. Nada é enviado. |
| Responsável (quem revisa) | Dana, toda manhã; ela também confere 10 e-mails de amostra por semana. |

**Por que funciona:** cada célula é específica o bastante para um desconhecido conseguir montar a automação. Se uma célula for vaga, como “cuidar dos e-mails de clientes”, a montagem também será vaga. Para conferir: entregue a tabela a um amigo e peça que explique o que acontece quando chega um e-mail. Se ele errar, reescreva a célula.

## Etapa 2: é uma boa primeira tarefa? (com nota)

| Teste | Conferência da Dana |
| --- | --- |
| Eu faço isso pelo menos uma vez por semana. | Sim, todo dia. |
| Leva só alguns minutos à mão. | Sim, 2 minutos cada. |
| Um erro é fácil de notar e barato de corrigir. | Sim: um rótulo errado aparece na hora, e os rascunhos não são enviados. |
| Consigo descrever como é um bom resultado. | Sim: rótulo certo, educado, correto sobre o que o e-mail pede. |
| É quase só texto: resumir, classificar, redigir ou extrair. | Sim. |
| Não gasta dinheiro, não apaga dados nem escreve para clientes automaticamente. | Sim: só rascunhos. |

Seis sins, então passa. Um “não” é um sinal, não uma proibição. Se falhar no último teste, redesenhe a tarefa (por exemplo, redigir em vez de enviar) até passar.

## Etapa 3: o prompt (preenchido)

Um bom prompt define o papel e a tarefa, lista as regras, inclusive o que fazer na dúvida, fixa o formato da saída e inclui apenas os dados necessários.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Note três escolhas. O rótulo “needs-attention” dá ao modelo uma saída segura em vez de um palpite. O formato fixo de duas linhas permite que uma etapa seguinte leia o resultado com confiabilidade. E só entram assunto e corpo: nada de agenda de clientes, nada de banco de dados de pedidos.

## Etapa 4: segurança (preenchida)

- **Rascunhos, não envios:** a ferramenta da Dana salva rascunhos na caixa de entrada. Uma pessoa aperta enviar.
- **Permissões mínimas:** a conexão pode ler a caixa compartilhada e criar rascunhos. Não pode enviar, apagar nem abrir outras pastas.
- **Segredos em configurações seguras:** a chave de API fica no cofre de credenciais da ferramenta, e não no prompt nem nas anotações do workflow.
- **Privacidade conferida:** a Dana leu a documentação de dados e privacidade do provedor de IA e da ferramenta de automação, e escolheu a configuração de treinamento de propósito. Nomes e endereços de clientes são dados pessoais reais. Se você lida com dados de outras pessoas, veja [Uso seguro de IA](@res:safety).
- **Limites de uso:** um teto mensal de gastos e um limite de execuções por dia impedem que um loop gere uma conta alta.

## Etapa 5: teste (preenchida)

| Entrada de teste | O que a Dana espera |
| --- | --- |
| 10 e-mails de amostra do mês passado (sem os nomes) | Os rótulos batem com os dela em pelo menos 8 de 10 |
| Um e-mail com o corpo vazio | Rótulo “needs-attention”, sem rascunho |
| Uma conversa encaminhada de 3.000 palavras | Sem travar; ou um rótulo ou “needs-attention” |
| Um e-mail em outro idioma | Um rótulo razoável ou “needs-attention” |
| Um e-mail pedindo reembolso de 500 | Rótulo “complaint” e um rascunho que não promete nada |

Depois ela liga as notificações de erro, garante que os itens com falha caiam num rótulo “needs attention” e começa com um punhado de e-mails reais, e não com todos. A régua de “8 de 10” é escolha dela para uma tarefa de rascunho de baixo risco. Escolha a sua antes de testar, para não mudar as regras no meio do jogo.

## Etapa 6: revisão (preenchida)

Toda semana a Dana lê 10 e-mails aleatórios com seus rótulos e rascunhos. Se mais de dois estiverem errados, ela muda o prompt ou pausa o workflow. Ela também guarda uma anotação curta do processo manual: onde estão os e-mails, como ela os classifica e quais são suas respostas padrão. Se a ferramenta quebrar, ela não fica na mão.

## Erros comuns

- **Começar grande demais:** um primeiro projeto que envia, paga ou apaga vai ensinar do jeito difícil. Comece com rascunhos.
- **Entrada vaga:** “a mensagem do cliente” não é um campo. Nomeie os dados exatos.
- **Sem saída para o modelo:** sem “na dúvida, diga”, ele vai chutar.
- **Testar só com dados perfeitos:** entradas reais são vazias, longas, mal-educadas e estranhas.

## Para se aprofundar

Trate o workflow como um pipeline de etapas, das quais só uma é de IA. Coloque o trabalho determinístico (roteamento, filtros, formatação) em código comum e reserve o modelo para a tarefa de linguagem. A orientação da Anthropic sobre como construir agentes diz o mesmo: prefira workflows simples e combináveis a sistemas autônomos complexos, até mostrar que precisa de mais.

Dois hábitos compensam cedo. Valide a saída do modelo antes de usá-la: se o rótulo não for um valor permitido, mande o item para a lista de “needs attention”. E registre cada execução (rótulo, hora, resultado) para poder medir a taxa de erro. No n8n, workflows de erro podem avisar você sobre execuções com falha.

**Quando isto não se aplica:** se o e-mail contiver dados regulados, se um rascunho errado puder prejudicar alguém ou se o volume for de menos de alguns itens por semana, um processo manual ou uma resposta-modelo é melhor. Nem tudo precisa de IA.

## Perguntas frequentes

### Preciso programar para montar isto?

Não. Ferramentas visuais como n8n, Zapier ou Make conseguem executar um gatilho, uma etapa de IA e uma ação de rascunho. Nosso tutorial de n8n para iniciantes mostra um exemplo.

### Quando devo deixar enviar automaticamente?

Só depois de semanas de rascunhos corretos, para tipos de mensagem de baixo risco, com um limite de envios e uma forma fácil de parar. Muitas equipes nunca precisam disso.

## Fontes

Última conferência: 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (Anthropic documentation)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (n8n documentation)](https://docs.n8n.io/flow-logic/error-handling/)

## Relacionados

- Automação com IA para iniciantes
- Tutorial de n8n para iniciantes
- [Automatize e-mails com IA e n8n](@guide:automate-email-with-n8n)
- [Checklist de uso seguro de IA](@res:safety)
- [Como escrever prompts melhores](@guide:prompts)

## Checklist para imprimir {#print}

### Etapa 1: descreva

| Campo | Sua resposta |
| --- | --- |
| Objetivo (uma frase) | |
| Gatilho (o que inicia, com que frequência) | |
| Entrada (dados exatos recebidos) | |
| Etapa de IA (o que deve fazer) | |
| Saída (para onde vai o resultado) | |
| Responsável (quem revisa) | |

### Etapa 2: é uma boa primeira tarefa?

- [ ] Eu faço isso pelo menos uma vez por semana.
- [ ] Leva só alguns minutos à mão.
- [ ] Um erro é fácil de notar e barato de corrigir.
- [ ] Consigo descrever como é um bom resultado.
- [ ] É quase só texto: resumir, classificar, redigir ou extrair.
- [ ] Não gasta dinheiro, não apaga dados nem escreve para clientes automaticamente.

### Etapa 3: escreva o prompt de IA

- [ ] Papel e tarefa estão definidos.
- [ ] As regras estão listadas, inclusive “na dúvida, diga”.
- [ ] O formato da saída é fixo (por exemplo, campos nomeados).
- [ ] Só os dados necessários estão incluídos.

### Etapa 4: segurança

- [ ] Os resultados são salvos como rascunhos ou enviados para aprovação.
- [ ] Cada conexão tem as permissões mínimas.
- [ ] Senhas e chaves ficam em configurações seguras.
- [ ] Conferi as configurações de privacidade de cada ferramenta envolvida.
- [ ] Os limites de uso estão definidos.

### Etapa 5: teste

- [ ] Rodei com dados de amostra, não com dados reais.
- [ ] Testei entradas normais, vazias, muito longas e incomuns.
- [ ] As notificações de erro estão ligadas.
- [ ] Os itens com falha vão para uma lista de “needs attention”.
- [ ] Comecei com um punhado de itens reais.

### Etapa 6: revisão

- [ ] Vou conferir uma amostra das saídas toda semana.
- [ ] Mantive o processo manual anotado como plano B.
