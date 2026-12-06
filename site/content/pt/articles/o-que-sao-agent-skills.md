---
id: agent-skills
title: O que são Agent Skills? Como escrever seu primeiro SKILL.md
seo_title: O que são Agent Skills? Seu primeiro SKILL.md
description: Skills são pastas de instruções que um agente carrega só quando precisa. Veja o formato SKILL.md, corrija um rascunho fraco, confira e teste.
order: 243
category: agents-tools
tags: habilidades de agente|arquivo SKILL.md|agentes de IA
tagkeys: agent-skills|skill-md|ai-agents
flow: Perceba uma tarefa repetida>Escreva a descrição>Escreva os passos>Confira o arquivo>Teste o acionamento
glance: Uma skill é=uma pasta com SKILL.md|Obrigatório=nome e descrição|Carregada=em estágios, só quando preciso
anchors: o que são agent skills|como escrever um SKILL.md|tutorial de agent skills|skills do Claude
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Intermediário
value: O conserto linha a linha de um SKILL.md fraco, um verificador executável das regras do frontmatter e uma tabela de testes de quando a skill deve ou não ser acionada.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um prompt diz ao modelo o que fazer **desta vez**. Uma skill de agente é um procedimento salvo que o agente pode pegar **sempre que aparecer uma tarefa compatível**. Na prática, uma skill é uma pasta com um arquivo chamado `SKILL.md`: um nome e uma descrição curtos no topo, depois instruções em Markdown, além de scripts e arquivos de referência opcionais. O agente vê primeiro o nome e a descrição e só abre o resto quando a tarefa pede.

O formato foi desenvolvido pela Anthropic e publicado como um [padrão aberto](https://agentskills.io/home) que vários produtos de agentes suportam. O suporte a cada recurso varia, então consulte a documentação da sua ferramenta.

## O que há dentro de uma skill

A [especificação](https://agentskills.io/specification) exige apenas o `SKILL.md`. As outras pastas são convenções:

```text
weekly-report/
├── SKILL.md        required: metadata and instructions
├── scripts/        optional: code the agent can run
├── references/     optional: documents read on demand
└── assets/         optional: templates and other files
```

Na árvore acima, `SKILL.md` é obrigatório (metadados e instruções); `scripts/` é código que o agente pode executar, `references/` são documentos lidos sob demanda e `assets/` são modelos e outros arquivos, todos opcionais.

O carregamento acontece em estágios, o que a documentação chama de divulgação progressiva:

| Estágio | O que é carregado | Quando |
| --- | --- | --- |
| Descoberta | `name` e `description` | Na inicialização, para cada skill |
| Ativação | O corpo do `SKILL.md` | Quando a tarefa combina |
| Execução | Arquivos e scripts referenciados | Somente quando necessário |

Isso mantém a [janela de contexto](@guide:context) livre até que uma skill seja relevante. A especificação recomenda manter o arquivo principal com menos de 500 linhas e mover os detalhes para arquivos separados.

## Skill, arquivo de projeto, servidor MCP ou prompt?

| Você precisa de | Use |
| --- | --- |
| Um pedido pontual | Um [prompt bem escrito](@guide:prompts) comum |
| Fatos e regras que valem em toda sessão | Um arquivo de projeto como o [CLAUDE.md](@guide:claude-md-project-setup) |
| Um procedimento de várias etapas usado de vez em quando | Uma skill |
| Acesso a um sistema ou a dados externos | Uma ferramenta ou um [servidor MCP](@guide:mcp) |
| Algo que precisa acontecer sempre, sem exceção | Código ou um hook, não palavras |

A [documentação do Claude Code](https://code.claude.com/docs/en/skills) torna a segunda linha concreta: crie uma skill quando você vive colando o mesmo procedimento no chat, ou quando uma seção do CLAUDE.md deixou de ser um fato e virou um procedimento. Uma skill e um servidor MCP podem trabalhar juntos: o servidor fornece a ação e a skill explica como a sua equipe a usa.

## Desmontando um rascunho fraco

Este é um exemplo escrito para o artigo, não o arquivo de um projeto real.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** quebra o formato. Um nome tem no máximo 64 caracteres, usa letras minúsculas, números e hífens, não começa nem termina com hífen, não tem hífen duplo e precisa ser igual ao nome da pasta. A plataforma do Claude também [reserva as palavras](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) "claude" e "anthropic".

**`description: Helps with reports.`** é válida, mas inútil. Essa linha é o que o agente compara com o seu pedido. Ela deve dizer o que a skill faz **e quando usá-la**, com palavras que as pessoas realmente digitariam. Pode ter até 1024 caracteres. O [guia de autoria](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) da Anthropic diz para escrevê-la na terceira pessoa.

**O corpo** só aponta para outro lugar, e o arquivo referenciado não existe no exemplo. Quem lê o arquivo não aprende passos, nem limites, nem o formato da saída.

## A versão consertada

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

A skill está em inglês: ela transforma anotações soltas de tarefas em um breve relatório semanal de status. O que mudou, e por quê:

- A descrição agora nomeia a tarefa e as frases que devem acioná-la.
- Os passos estão em ordem e dizem o que fazer quando falta informação.
- As regras definem limites, inclusive o de não enviar nada.
- A saída tem um formato que dá para conferir.

O guia de autoria também pede que você presuma que o modelo já é capaz. Não explique o que é um relatório. Escreva o que ele não teria como saber: seus títulos, seus limites, suas exceções.

## Confira o arquivo com Python

Salve isto como `check_skill.py` e rode `python3 check_skill.py`. Ele usa só a biblioteca padrão. Lê campos `chave: valor` de uma única linha, então é um lint rápido e não um analisador de YAML. Também é mais rígido que a especificação quanto às letras, aceitando apenas de a a z.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

Ele imprime:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

A verificação do "Use when" é um hábito nosso, não uma regra do formato. Para uma checagem de formato mais completa, a especificação indica a biblioteca de referência `skills-ref`.

## Onde colocar

No Claude Code, os locais documentados são `~/.claude/skills/<skill-name>/SKILL.md` para os seus próprios projetos e `.claude/skills/<skill-name>/SKILL.md` dentro de um repositório, que você pode incluir em um commit para compartilhar. Você pode deixar o agente escolher a skill ou digitar `/skill-name`. Os locais podem mudar e outros produtos são diferentes. A visão geral da Anthropic também observa que skills personalizadas não são sincronizadas entre claude.ai, a API e o Claude Code. Se a ferramenta é nova para você, comece pelo [guia do Claude Code para iniciantes](@guide:claude-code).

## Teste se ela é acionada

Abra uma sessão nova, para que a conversa anterior não ajude, e tente:

| Você digita | A skill deve ser carregada? |
| --- | --- |
| "Write my weekly report from these notes" | Sim |
| "Summarize what I finished this week" | Sim |
| "Summarize this research paper" | Não |
| "What is a status code?" | Não |

Se ela não carregar, acrescente à descrição as palavras que você de fato usou e confirme que o arquivo está em um local carregado, com o frontmatter na linha 1. Se ela carregar demais, restrinja a descrição. No Claude Code, uma skill com efeitos colaterais pode definir `disable-model-invocation: true`, para que só você possa iniciá-la.

O acionamento é metade do teste. Compare a saída com e sem a skill nas mesmas poucas entradas. O método de [avaliação de LLM para iniciantes](@guide:llm-eval) funciona aqui.

## Segurança antes de instalar uma

Uma skill são instruções mais, possivelmente, código. Trate a instalação como a instalação de um software.

- Use skills que você escreveu ou que vêm de uma fonte em que confia.
- Leia todos os arquivos, inclusive os scripts, procurando chamadas de rede ou acessos a arquivos que o propósito não explique.
- Desconfie de skills que buscam conteúdo de fora, que pode carregar [instruções injetadas](@guide:prompt-injection).
- Não coloque senhas nem chaves nos arquivos de uma skill.
- Revise com cuidado as ferramentas pré-aprovadas; o campo `allowed-tools` está marcado como experimental na especificação. No Claude Code, uma skill dentro de um repositório pode usá-lo para executar ferramentas sem perguntar a você, então verifique antes de trabalhar no repositório de outra pessoa.
- Procure linhas que começam com `!` seguido de um comando, ou blocos de código abertos com três crases e `!`. O Claude Code pode executá-los antes de o modelo ler a skill.

Os hábitos de [revisar código escrito por IA](@guide:review-ai-code) valem para os scripts incluídos. Para uma referência de uma página sobre a ferramenta, veja o [guia rápido do Claude Code](@res:claude-code).

## Para se aprofundar

**Escreva casos de teste cedo.** A Anthropic sugere rodar a tarefa primeiro sem a skill, anotar onde falha, montar alguns cenários de teste e então escrever só o suficiente para fechar essas lacunas.

**Mantenha as referências em um nível só.** Ligue os arquivos de apoio diretamente a partir do `SKILL.md`. Cadeias de arquivos apontando para arquivos podem ser lidas só em parte.

**Use scripts para passos frágeis.** Um script testado se comporta igual todas as vezes, e só a saída dele precisa entrar no contexto. Diga claramente se o agente deve executar um script ou apenas lê-lo.

**Cuide do ambiente.** Um script que funciona no seu notebook pode falhar em outro lugar. A visão geral diz que skills na API do Claude não têm acesso à rede e não conseguem instalar pacotes em tempo de execução.

## Perguntas frequentes

### Preciso saber programar para escrever uma skill?

Não. Uma skill pode ser um único arquivo Markdown. Scripts são opcionais.

### Uma skill é o mesmo que um agente?

Não. O [agente](@guide:agents) é o que planeja e age. Uma skill é conhecimento e passos que ele pode carregar.

### Uma skill será sempre seguida?

Não. É uma orientação para um modelo, e o agente pode não carregá-la ou não seguir cada linha. Imponha limites rígidos com permissões ou código.

### Minha skill vai funcionar em outras ferramentas?

O formato básico do `SKILL.md` é compartilhado, mas campos extras, locais e ferramentas disponíveis são diferentes. Teste em cada produto que pretende usar.
