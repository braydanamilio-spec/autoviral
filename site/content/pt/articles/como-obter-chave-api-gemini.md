---
id: get-api-key
title: Como obter uma chave de API do Gemini, ou do Claude, com segurança
seo_title: Como obter uma chave de API do Gemini (e do Claude)
description: Como obter uma chave de API no Google AI Studio ou no console do Claude: passos oficiais, cobrança, dados, limites e primeiras verificações.
order: 239
category: workflows
tags: chaves de API|segurança em IA|Gemini API
tagkeys: api-keys|ai-security
flow: Escolha o provedor>Leia os termos>Crie a chave>Restrinja a chave>Defina a variável
glance: Onde=somente no console oficial|Plano de chat do Claude=cobrado à parte da API|Primeira regra=nunca cole a chave em um chat
anchors: como obter uma chave de API do Gemini|chave de API do Gemini|chave de API do Claude|criar uma chave de API
sources: Gemini API: using API keys|https://aistudio.google.com/docs/api-key;;Gemini API: billing|https://aistudio.google.com/docs/billing;;Gemini API additional terms|https://aistudio.google.com/docs/terms;;Claude docs: get your API key|https://platform.claude.com/docs/en/get-api-key;;Claude docs: authentication|https://platform.claude.com/docs/en/manage-claude/authentication;;Claude docs: developer API keys|https://platform.claude.com/docs/en/manage-claude/api-keys;;Claude Help: paid plans and the API are billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Claude Help: API key best practices|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Iniciante
value: Os passos de criação dos dois provedores lado a lado, com as decisões a tomar antes e logo depois de criar a chave.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T12:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Veja como obter uma chave de API do Gemini: **entre no Google AI Studio, abra a [página de chaves de API](https://aistudio.google.com/apikey), crie uma chave, restrinja-a e guarde-a fora do seu código**. Para o Claude, entre no Claude Console, abra a página de chaves de API, escolha Create key, defina a validade e o escopo e copie a chave na hora, porque ela é mostrada uma única vez. As seções abaixo cobrem o que decidir pelo caminho, para que a chave não surpreenda você depois.

Nomes de botões e telas mudam. Quando esta página e a do provedor discordarem, siga o provedor.

## Decida se você precisa mesmo de uma chave

Uma chave permite que um programa chame um modelo. Você precisa dela para rodar seu próprio script ou para conectar uma ferramenta que a peça. Não precisa dela para conversar em um aplicativo ou em um site. Se a ideia é nova para você, leia antes [o que é uma API](@guide:what-is-api). Se só quer experimentar o Gemini no chat, o [guia do Gemini para iniciantes](@guide:gemini-beginner-guide) é um começo mais fácil.

| Pergunta | API do Gemini | API do Claude |
| --- | --- | --- |
| Onde as chaves são criadas | Google AI Studio | Claude Console |
| Variável que as ferramentas leem | `GEMINI_API_KEY` ou `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Cobrança | Há plano gratuito; o plano pago exige faturamento | Separada dos planos de chat do Claude |
| Como limitar uma chave | Restringir à API do Gemini e por origem | Validade e escopo de workspace |

## Confira isto antes de clicar

- **Idade e termos.** Os [termos da API do Gemini](https://aistudio.google.com/docs/terms), do Google, exigem que os usuários tenham 18 anos ou mais. Leia os termos atuais do provedor que escolher.
- **O que acontece com seus prompts.** Nos serviços não pagos do Gemini, o Google diz que usa os prompts e as respostas para melhorar seus produtos, que revisores humanos podem lê-los e que você não deve enviar informações sensíveis, confidenciais ou pessoais. Os serviços pagos são tratados de outra forma, e os termos têm regras próprias para usuários no EEE, na Suíça e no Reino Unido. Os termos também dizem que só serviços pagos podem ser usados quando você disponibiliza um aplicativo ou cliente de API para usuários desses lugares.
- **Quem paga.** A [central de ajuda do Claude](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) informa que o uso da API é cobrado separadamente dos planos de chat pagos. Alguns planos podem incluir crédito de API, então confira o que o seu diz.
- **De quem é a conta.** Uma conta de trabalho ou de escola pode bloquear a criação de chaves ou exigir aprovação. Pergunte antes, em vez de usar uma chave pessoal para dados do trabalho.

## Obtenha uma chave de API do Gemini

1. Vá ao Google AI Studio digitando o endereço ou usando um favorito, e entre na sua conta.
2. Abra a página de chaves de API. Segundo o [guia oficial de chaves](https://aistudio.google.com/docs/api-key), é lá que elas são criadas. Se você já tem um projeto no Google Cloud, talvez precise importá-lo antes para o AI Studio.
3. Crie uma chave e escolha ou confirme o projeto. Se a tela permitir, dê um nome que diga para que ela serve.
4. Copie a chave para um gerenciador de senhas ou de segredos. Não a deixe em um aplicativo de notas, em um rascunho de e-mail ou em uma conversa com você mesmo.
5. Confira as restrições dela.

O guia do Google diz que as chaves novas criadas no AI Studio são “auth keys”, vinculadas a uma conta de serviço e limitadas à API do Gemini por padrão. Também diz que chaves no formato antigo sem restrições são rejeitadas. Se você reaproveitar uma chave antiga e as chamadas falharem, olhe isso antes de qualquer outra coisa. Para uma chave sem restrições, o guia mostra como restringi-la somente à API do Gemini. Você pode ainda limitar quais endereços IP ou aplicativos podem usar uma chave, pela página de credenciais do Google Cloud.

Sobre custo, [a página de cobrança](https://aistudio.google.com/docs/billing) diz que contas novas começam em um plano gratuito, com certos modelos e limites. Passar para o plano pago significa vincular uma conta de faturamento, e, quando consultada, a página descrevia um pré-pagamento mínimo de US$ 5 ou equivalente. Ela também descreve tetos de gasto e diz que as cobranças podem ultrapassar o teto de um projeto porque os dados de faturamento chegam com atraso. Um teto é um freio com atraso, não um muro.

## Obtenha uma chave de API do Claude

1. Entre no [Claude Console](https://platform.claude.com/) ou crie uma conta lá.
2. Abra a página de chaves de API.
3. Escolha **Create key**. Os [passos oficiais](https://platform.claude.com/docs/en/get-api-key) observam que a janela pode antes oferecer outras formas de conexão.
4. Dê um nome à chave e depois escolha quanto tempo ela dura, com qual identidade ela age e qual workspace ela cobre.
5. Copie imediatamente. O Console mostra a chave completa uma única vez. Se você a perder, crie outra.

A validade não pode ser alterada depois da criação, segundo a [referência de chaves](https://platform.claude.com/docs/en/manage-claude/api-keys). Para um experimento de fim de semana, escolha uma curta. Para algo que roda sem supervisão, decida quem vai rotacioná-la antes de escolher sem validade. A mesma referência recomenda uma chave pessoal para uma ferramenta que só você usa e uma chave de conta de serviço para trabalho compartilhado ou sem supervisão.

Se o botão Create key não aparecer ou estiver desativado, talvez sua função não permita, ou um administrador da organização tenha desligado a criação de chaves. Pergunte a ele. Não pegue emprestada a chave de um colega.

Talvez você nem precise de uma chave de longa duração. A [página de autenticação da Anthropic](https://platform.claude.com/docs/en/manage-claude/authentication) diz que, no seu próprio computador, você pode entrar com a ferramenta de linha de comando dela em vez de criar uma chave. Note que um `ANTHROPIC_API_KEY` definido tem prioridade sobre esse login.

## Entregue a chave ao seu programa

Os dois provedores documentam variáveis de ambiente. No bash ou zsh, isto lê o valor sem mostrá-lo na tela nem gravá-lo no histórico de comandos:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Cole a chave depois da primeira linha e pressione Enter. Para o Claude, use `ANTHROPIC_API_KEY` nas duas linhas. A variável dura apenas aquela sessão de terminal, o que é bom enquanto você experimenta. No Windows, defina-a nas configurações de variáveis de ambiente e abra um novo terminal.

Uma armadilha do lado do Gemini: o Google diz que, se `GOOGLE_API_KEY` e `GEMINI_API_KEY` estiverem ambas definidas, `GOOGLE_API_KEY` vence. Um valor antigo ali pode fazer uma chave nova parecer quebrada.

Para confirmar que a variável existe sem imprimi-la, rode:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Isso prova apenas que a variável não está vazia. Não prova que a chave é válida. Para isso, siga o guia inicial do próprio provedor, como o [Get started with Claude](https://platform.claude.com/docs/en/get-started), com um pedido bem pequeno. Instale qualquer biblioteca dentro de um [ambiente virtual Python](@guide:python-venv), para o seu sistema continuar limpo.

Guardar a chave por mais de uma sessão, usar um arquivo `.env`, mantê-la fora do Git e lidar com um vazamento são assuntos separados. Eles são explicados passo a passo em [como guardar chaves de API com segurança](@guide:api-key-safety). Leia antes do seu primeiro commit.

## Quando a primeira chamada falha

| O que você vê | Onde provavelmente olhar |
| --- | --- |
| Erro de autenticação | Variável vazia, nome errado, espaço a mais, chave expirada ou desativada |
| Erro de permissão | Função, workspace ou restrições da chave |
| Erro citando um cabeçalho de workspace | Uma chave do Claude com escopo na organização inteira |
| Pedidos demais | Limite de requisições ou cota do seu plano |
| Mensagem de cobrança ou crédito | Configuração de faturamento daquele projeto ou conta |

Para respostas repetidas de “pedidos demais”, veja [limites 429 e backoff](@guide:rate-limit-429). Ao pedir ajuda, envie o tipo de erro e o ID da requisição, nunca a chave.

## Para se aprofundar

**Uma chave por uso.** Chaves separadas para testes e para qualquer coisa real permitem desligar uma sem quebrar a outra. O [artigo de boas práticas](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) da Anthropic sugere isso, além de acompanhar as páginas de uso e de registros.

**Ferramentas de terceiros.** Colar uma chave no site ou aplicativo de outra pessoa dá a ela a capacidade de gastar na sua conta. A Anthropic aconselha fazer isso só se você confia no desenvolvedor. Ofertas de chaves grátis ou baratas vindas de estranhos são motivo para se afastar.

**Nunca embuta uma chave em um aplicativo.** O guia do Google diz para não deixar chaves fixas no código de aplicativos web ou móveis. Coloque o seu próprio servidor entre o aplicativo e o provedor.

**Estime o custo antes de rodar loops.** Um script que tenta de novo ou roda em agendamento pode usar muito mais que um único teste. Aprenda [como os tokens são contados](@guide:tokens) e por que [os custos de um agente crescem](@guide:agent-cost). Defina o limite de gasto que sua conta oferecer antes de deixar qualquer coisa sem supervisão.

**Remova o que você não usa.** O Claude Console permite desativar uma chave, o que pode ser desfeito, ou excluí-la, o que é permanente. O Google aconselha criar e implantar uma substituta antes de desativar uma chave antiga que ainda esteja em serviço. Se uma chave vazou, trate a rapidez como mais importante que a disponibilidade.

## Perguntas frequentes

### Uma chave de API do Gemini é grátis?

O Google descreve um plano gratuito com modelos restritos e limites de requisições. Limites e elegibilidade podem mudar, então leia a página de cobrança da sua conta antes de contar com ele.

### Um plano de chat pago do Claude inclui uma chave de API?

A API é cobrada separadamente dos planos de chat pagos. As chaves são criadas no Claude Console. Confira se o seu plano inclui algum crédito de API.

### Fechei a janela sem copiar a chave do Claude. Posso vê-la de novo?

Não. A chave completa é mostrada uma única vez. Exclua a que não foi usada e crie outra.

### Posso usar a mesma chave em dois computadores?

Tecnicamente funciona, mas chaves separadas são mais fáceis de rastrear e desligar. Dê a cada pessoa a sua própria chave.

### Devo colar minha chave em um chatbot para depurar meu código?

Não. Troque-a por um texto de exemplo. Se você já colou, crie uma chave nova e aposente a antiga.
