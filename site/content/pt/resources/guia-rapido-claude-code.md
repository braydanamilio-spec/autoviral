---
id: claude-code
title: Primeira sessão no Claude Code: passo a passo comentado e guia rápido
description: Uma primeira sessão comentada no Claude Code com comandos reais e comandos de barra, hábitos seguros, um padrão de prompt para tarefas de programação e uma checklist para imprimir.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | comandos de barra | cli | iniciantes | fluxo de programação
value: Uma primeira sessão comentada linha por linha, com cada comando conferido na documentação oficial do Claude Code, mais um padrão de prompt e hábitos de segurança.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: Sessão de terminal comentada mostrando claude, uma pergunta de visão geral, um plano, a revisão de um diff e um commit
---

Sua primeira sessão no Claude Code pode ser feita em cerca de dez minutos, e a maior parte do valor vem de cinco movimentos: começar num repositório Git limpo, fazer uma pergunta só de leitura, planejar antes de editar, fazer uma pequena mudança e ler o diff. Esta página percorre uma sessão de exemplo linha por linha e depois reúne os comandos e os hábitos num guia rápido. Comandos e recursos mudam, então cada comando aqui foi conferido na documentação oficial em 2026-12-02.

![Primeira sessão comentada: claude, pergunta de visão geral, /init, plano, pequena mudança, /diff, commit|Uma sessão em seis movimentos, cada um explicado abaixo.](/img/resources/claude-code-cheat-sheet.svg)

## Antes da sessão

Você precisa de um terminal, de um projeto e de uma assinatura do Claude, uma conta do Console ou um provedor de nuvem compatível. O guia de início rápido da documentação lista os comandos de instalação para cada sistema. No macOS, no Linux e no WSL, o instalador nativo é:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Se `claude --version` mostrar um número de versão seguido de `(Claude Code)`, funcionou. Se o seu shell disser que o comando não foi encontrado, a pasta de instalação não está no seu PATH; a documentação traz uma correção. Prefira sempre as instruções oficiais atuais a qualquer cópia, inclusive esta.

Depois, confirme que o projeto é um repositório Git com um commit limpo. Esse é o seu botão de desfazer.

```bash
cd ~/projects/shop-api
git status
```

## A sessão comentada

Esta é uma sessão **ilustrativa**. As respostas são paráfrases condensadas, não uma gravação real, e a sua saída será diferente. Os comandos, porém, são reais. As linhas que começam com `>` são o que você digita dentro do Claude Code. As linhas que começam com `#` são as nossas notas.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

O que cada movimento rende:

1. **`claude`**. Inicia uma sessão na pasta atual. Variantes da documentação: `claude "task"` começa com um prompt, `claude -p "query"` roda uma vez e sai, `claude -c` continua a conversa mais recente neste diretório, `claude -r` retoma uma anterior.
2. **Perguntas só de leitura.** Os primeiros exemplos da própria documentação são “what does this project do?” e “explain the folder structure.” Se a resposta estiver errada, o problema real é o seu CLAUDE.md ou a estrutura de pastas.
3. **`/init`.** Segundo a referência de comandos, ele inicializa o projeto com um guia CLAUDE.md. O CLAUDE.md são instruções que você escreve para o Claude; ele é carregado a cada sessão. Mantenha-o curto e correto.
4. **`/plan`.** Entra no modo de planejamento a partir do prompt, com uma descrição opcional. Use-o para trabalhos grandes ou arriscados.
5. **O padrão de prompt.** Cinco linhas rotuladas eliminam a maior parte da adivinhação.
6. **`/diff` e testes.** O Claude dizer “pronto” não é prova. A página de boas práticas da documentação diz com clareza: dê ao Claude uma verificação para rodar. Seus testes são essa verificação.

## O padrão de prompt

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Para trabalhos grandes, acrescente: “Proponha um plano primeiro. Não edite nada ainda.” A dica da documentação segue o mesmo espírito: seja específico. “Fix the login bug where users see a blank screen after entering wrong credentials” é melhor que “fix the bug.”

## Guia rápido de comandos

| Comando | O que faz (segundo a referência de comandos) |
| --- | --- |
| `/help` | Mostra os comandos disponíveis |
| `/init` | Inicializa o projeto com um guia CLAUDE.md |
| `/plan [description]` | Entra no modo de planejamento, opcionalmente com uma tarefa |
| `/diff` | Revisa as mudanças na árvore de trabalho, incluindo as edições do Claude |
| `/context` | Mostra o uso atual do contexto como uma grade colorida |
| `/compact [instructions]` | Resume a conversa para liberar contexto |
| `/clear` | Inicia uma nova conversa com o contexto vazio |
| `/resume [session]` | Retoma uma conversa por ID ou nome, ou abre o seletor |
| `/rewind` | Volta a conversa e/ou o código a um ponto anterior |
| `/model [model]` | Troca o modelo e o salva como padrão para novas sessões |
| `/memory` | Edita os arquivos CLAUDE.md e as configurações de memória automática |
| `/permissions` | Gerencia as regras de permitir, perguntar e negar para ferramentas |

Digite `/` para ver tudo o que está disponível para você; a lista depende da sua versão, dos plugins e das skills. Atalhos do guia de início rápido: Tab completa, a seta para cima recupera o histórico, `Shift+Tab` alterna entre os modos de permissão.

## Hábitos de segurança

- **Faça commit primeiro e use uma branch para experimentos.** Assim, qualquer edição ruim fica a um `git restore` de distância. O `/rewind` também pode reverter os pontos de verificação da conversa e do código.
- **Conheça o seu modo de permissão.** A página de boas práticas diz que novas sessões de terminal começam no modo automático, em que um classificador aprova ações de rotina e bloqueia as arriscadas; a sua organização pode mudar isso. Pressione `Shift+Tab` para ver ou mudar o modo. Ponha as suas regras de “nunca” em regras de negação, não na esperança: use `/permissions`.
- **Leia os comandos antes de aprovar**, principalmente apagar, `sudo` e instalações, quando for perguntado.
- **Nenhum segredo em arquivos que o Claude consegue ler.** Use variáveis de ambiente e mantenha chaves reais fora do repositório.
- **Cuidado com texto não confiável.** Issues, páginas da web e logs colados podem conter instruções dirigidas à IA. Trate-os como dados.
- **Rode os testes e leia o `git diff` antes de fazer commit.**

## Erros comuns

- Começar num repositório sujo e depois não saber quais mudanças são do Claude.
- Editar um CLAUDE.md enorme que ninguém mantém correto.
- Pedir “corrija tudo” em vez de uma única mudança pequena.
- Nunca limpar o contexto entre tarefas sem relação, e detalhes antigos vazam para respostas novas.

## Para se aprofundar

**O contexto é o orçamento.** Cada sessão começa com uma janela de contexto nova. Use `/context` para ver o uso, `/compact` para resumir um trabalho longo (você pode passar instruções de foco) e `/clear` entre tarefas sem relação. A documentação diz que as conversas também são compactadas automaticamente antes de a janela encher, então a compactação manual serve para direcionar o que é mantido.

**CLAUDE.md versus memória automática.** O CLAUDE.md é seu: padrões de código, workflows, arquitetura. A memória automática são notas que o próprio Claude escreve a partir das suas correções. Veja a documentação de memória para escopos e limites de carregamento, e o nosso [guia de configuração do CLAUDE.md](@guide:claude-md-project-setup).

**Regras que não podem ter exceções** pertencem a regras de negação, sandbox ou hooks, não a prompts. O julgamento de um modelo pode estar errado; a documentação diz isso sobre o próprio modo automático.

**Onde este conselho não se aplica.** Esta página cobre a CLI de terminal. As versões para desktop, web e IDE diferem no layout. Além disso, planos, disponibilidade e padrões variam conforme a conta e a organização.

## Perguntas frequentes

### Preciso saber Git antes?
O suficiente para fazer commit e olhar um diff. Faça commit antes de começar para poder desfazer, e peça ao Claude que explique qualquer comando Git que você não entenda.

### Qual é a diferença entre `/clear` e `/compact`?
`/clear` inicia uma nova conversa com o contexto vazio. `/compact` mantém a mesma conversa, mas a resume para liberar espaço. Use `/clear` entre tarefas sem relação e `/compact` dentro de uma tarefa longa.

### Como recupero uma conversa que limpei?
Use `/resume` ou comece com `claude -r`. `claude -c` continua a conversa mais recente no diretório atual.

### É seguro deixar que ele rode comandos?
Depende do modo de permissão e das suas regras de negação. Leia o que você é solicitado a aprovar, mantenha os segredos fora de alcance e revise o diff e os testes antes de fazer commit.

### Por que a minha lista de comandos é diferente da desta página?
Os comandos variam conforme a versão, a plataforma, o plano, os plugins e as skills. Digite `/help` ou `/` na sua sessão para ver a lista real.

## Fontes

Última conferência: 2026-12-02.

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Relacionados

- [Guia do Claude Code](@guide:claude-code)
- [Configuração do CLAUDE.md no projeto](@guide:claude-md-project-setup)
- [Janelas de contexto explicadas](@guide:context)
- [Como escolher um modelo de IA](@guide:choosing-an-ai-model)
- [MCP explicado](@guide:mcp)

## Checklist para imprimir {#print}

### Primeira sessão

- [ ] O projeto está num repositório Git e com commit feito.
- [ ] Instalei o Claude Code seguindo as instruções oficiais e atuais.
- [ ] Iniciei-o a partir da pasta do projeto com `claude`.
- [ ] Pedi primeiro uma visão geral do projeto só de leitura.
- [ ] Rodei `/init` e editei o CLAUDE.md gerado.
- [ ] Fiz uma pequena mudança e revisei o diff.

### Comandos (digite `/help` para ver a lista atual)

| Comando | Uso |
| --- | --- |
| `/help` | Listar os comandos |
| `/init` | Criar um CLAUDE.md inicial |
| `/clear` | Começar do zero numa nova tarefa |
| `/compact` | Resumir uma sessão longa |
| `/model` | Escolher um modelo |

### Padrão de prompt para código

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Para trabalhos grandes, acrescente: “Proponha um plano primeiro. Não edite nada ainda.”

### Segurança

- [ ] Faça commit antes de mudanças grandes; use uma branch para experimentos.
- [ ] Leia cada comando antes de aprovar, principalmente apagar, sudo e instalações.
- [ ] Nenhum segredo em arquivos que a ferramenta consegue ler; use variáveis de ambiente.
- [ ] Rode os testes e leia o `git diff` antes de fazer commit.
- [ ] Cuidado com texto não confiável vindo de issues e páginas da web.

### Mantenha o contexto enxuto

- [ ] `/clear` entre tarefas sem relação.
- [ ] `/compact` quando uma tarefa longa tiver um histórico volumoso.
- [ ] Mantenha o CLAUDE.md curto e correto.

Comandos e recursos mudam. A documentação oficial é a fonte da verdade.
