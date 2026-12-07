---
id: git-for-ai-coding
title: Git para programar com IA: salvar e desfazer com segurança
description: Git básico para ferramentas de código com IA: faça um commit antes de o agente agir e desfaça edições, arquivos ou commits com o comando certo.
order: 220
category: workflows
tags: Git|programação|desfazer mudanças
tagkeys: git|coding
flow: Ponto de restauração>Deixar a ferramenta trabalhar>Ler o diff>Manter ou desfazer>Verificar
glance: Antes da ferramenta=commit em uma branch|Arquivos novos=o restore os deixa|Nunca cobertos=arquivos ignorados
anchors: git para programar com IA|desfazer mudanças de código da IA|checkpoint no git antes da IA|git restore ou revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Iniciante
value: Uma tabela de como desfazer por situação e uma demonstração em Python (biblioteca padrão) que prova cada comando em um repositório temporário, inclusive o que fica para trás.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para usar com segurança uma ferramenta de programação com IA, **faça commit do seu estado funcionando antes de a ferramenta tocar nele, trabalhe em uma branch separada, leia o diff e então mantenha ou desfaça**. Para edições sem commit em arquivos rastreados, use `git restore`. Para arquivos novos, pré-visualize com `git clean -n`. Para um commit já feito, use `git revert`. Um commit é o seu ponto de restauração. O que o Git não rastreia fica de fora.

Esta página trata só de Git, então vale para qualquer ferramenta que edite arquivos na sua pasta. Para um passo a passo de uma ferramenta específica, veja a [primeira sessão com o Claude Code](@guide:claude-code). Para julgar se as mudanças prestam, leia [como revisar código escrito por IA](@guide:review-ai-code).

## Crie um ponto de restauração antes de a ferramenta agir

Rode na pasta do projeto:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

O segundo `git status` importa. `git add -A` coloca no stage toda mudança não ignorada, então leia a lista antes do commit. Se aparecer um arquivo `.env`, uma chave ou um arquivo de dados grande, tire do stage com `git restore --staged <file>` e adicione ao `.gitignore`. Em um repositório recém-criado, sem nenhum commit, esse comando não tem de onde restaurar; use `git rm --cached <file>`. O guia sobre [guardar chaves de API com segurança](@guide:api-key-safety) explica o que fazer se uma chave já entrou em um commit.

Se não houver nada para commitar, você já tem um ponto de restauração: o último commit. Anote o hash curto com `git log --oneline -1`. A nova branch faz sua linha principal ficar como estava enquanto a ferramenta experimenta.

Faça pedidos pequenos. Uma tarefa por commit dá vários pontos para voltar, em vez de uma mudança grande que você precisa aceitar ou rejeitar inteira.

## Veja o que realmente mudou

```bash
git status --short
git diff HEAD
git diff --staged
```

Segundo o [manual do git diff](https://git-scm.com/docs/git-diff), o `git diff` simples compara seus arquivos com a área de stage, `--staged` compara o stage com o último commit, e `git diff HEAD` mostra os dois juntos. Nenhum deles mostra arquivos não rastreados. Um arquivo novo aparece no `git status`, mas não no diff. Rode `git add -N <file>` para marcá-lo e o conteúdo aparece. **Depois rode `git restore --staged <file>` para remover a marca.** Enquanto a marca existir, o Git trata o arquivo como parte do stage: `git restore --staged --worktree` e `git reset --hard` o apagam do disco, e `git stash` falha.

Ferramentas que rodam comandos de shell também podem fazer commits por conta própria. Confira também o `git log --oneline`. Se o trabalho já está em commit na sua branch, compare com o ponto de restauração usando `git diff <checkpoint>..HEAD`.

## Escolha o desfazer que combina com o estrago

| Situação | Comando | O que fica |
| --- | --- | --- |
| Um arquivo rastreado está errado, sem commit | `git restore --staged --worktree -- path` | Todas as outras mudanças |
| Todas as edições rastreadas estão erradas | `git restore --staged --worktree -- .` | Arquivos não rastreados e ignorados |
| Arquivos novos que você não quer | `git clean -nd`, depois `git clean -fd` | Arquivos ignorados |
| Ainda sem certeza, quer a pasta limpa | `git stash push -u` | Arquivos ignorados |
| Commit ruim, o histórico deve permanecer | `git revert <commit>` | Commits posteriores |
| Precisa de um arquivo de um commit antigo | `git restore --source=<commit> -- path` | A área de stage |
| A branch inteira é um beco sem saída | commit ou stash, depois `git switch -` | A branch, que você pode revisitar |

### Edições sem commit

O [`git restore`](https://git-scm.com/docs/git-restore) sem opções restaura a árvore de trabalho a partir do stage. Se a ferramenta já colocou as edições no stage, volta a versão do stage, não o seu ponto de restauração. Adicionar `--staged --worktree` redefine os dois a partir do último commit. Um arquivo novo que já estava no stage é apagado por esse comando, porque o último commit não o contém. Ele também sobrescreve as suas próprias edições sem commit, e é por isso que o ponto de restauração vem primeiro.

### Arquivos novos

Restaurar não remove arquivos não rastreados. O [`git clean`](https://git-scm.com/docs/git-clean) remove, de forma permanente. Sempre faça a simulação com `git clean -nd` e leia cada nome. Não adicione `-x` por descuido: ele também remove arquivos ignorados, onde costumam ficar as configurações locais.

### Estacione em vez de apagar

O [`git stash push -u`](https://git-scm.com/docs/git-stash) salva as mudanças rastreadas e os arquivos não rastreados e depois limpa a pasta. Traga de volta com `git stash pop`. Se o pop gerar conflito, o Git mantém a entrada no stash, então nada se perde enquanto você resolve.

### Commits

O [`git revert`](https://git-scm.com/docs/git-revert) grava um novo commit que reverte um anterior. Ele exige a árvore de trabalho limpa. Como o histórico só recebe acréscimos, é a escolha certa para trabalho que você já enviou.

O [`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) move a branch para trás e sobrescreve os arquivos rastreados. Mudanças sem commit são perdidas. O manual também avisa que ele pode sobrescrever arquivos não rastreados. Use só depois de conferir o `git status` e com certeza do que quer.

## Recupere um commit descartado

Se você perdeu um commit com um reset, olhe o [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` significa onde o HEAD estava um movimento atrás. Depois de mais movimentos, escolha a linha certa da lista. O reflog é local do seu clone e as entradas expiram; o manual indica, por padrão, 30 dias para entradas inalcançáveis e 90 para alcançáveis. Ele ajuda com commits. Não é backup de trabalho que você nunca commitou.

## Comprove em um repositório descartável

Salve como `undo_demo.py`. Precisa de Python e do programa `git`, usa só a biblioteca padrão, funciona offline e cria a própria pasta temporária, apagada no final. Ele ignora suas configurações globais do Git e nunca toca no seu projeto.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Rode `python3 undo_demo.py`. Uma execução bem-sucedida imprime:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Repare na última linha. O script alterou o `.env` e nenhum passo trouxe o valor antigo de volta, porque o Git nunca o teve. Se um arquivo de configuração é importante, copie-o para algum lugar fora do projeto antes de uma sessão arriscada.

## O que um ponto de restauração do Git não cobre

- Arquivos ignorados, como `.env` ou bancos locais listados no `.gitignore`.
- Tudo fora da pasta do repositório, inclusive a configuração global.
- Efeitos de comandos: mudanças em banco de dados, e-mails enviados, versões publicadas, pacotes instalados.
- Commits já enviados, que outras pessoas podem ter baixado.
- Um segredo vazado. Remover o arquivo não torna a chave segura de novo; revogue-a.

Para esses casos, a defesa vem antes. Limite o que a ferramenta pode executar e mantenha as credenciais reais longe dela. Textos que a ferramenta lê também podem tentar conduzi-la, como explica a página sobre [prompt injection](@guide:prompt-injection). Os hábitos gerais estão em [como usar IA com segurança](@guide:safety).

## Para se aprofundar: checkpoints embutidos e regras do projeto

Algumas ferramentas mantêm os próprios pontos de restauração. A [página de checkpointing](https://code.claude.com/docs/en/checkpointing) do Claude Code diz que o `/rewind` restaura arquivos editados pelas ferramentas de edição de arquivos. Um arquivo alterado apenas por comandos de shell não é rastreado, e a página afirma que os checkpoints não substituem o controle de versão. Outras ferramentas são diferentes, então leia a documentação antes de confiar em um botão de desfazer.

Você também pode escrever suas regras de Git onde a ferramenta as lê, por exemplo “não faça commit nem push sem perguntar”. O [guia de configuração do CLAUDE.md](@guide:claude-md-project-setup) mostra como fazer em uma ferramenta. Uma instrução não é uma tranca, então confira o `git log` depois mesmo assim. O [guia rápido do Claude Code](@res:claude-code) lista os comandos de sessão ao lado dos hábitos de Git.

## Perguntas frequentes

### Preciso do GitHub para isso?

Não. Todos os comandos funcionam em um repositório local criado com `git init`. Um remoto acrescenta uma cópia em outro lugar, útil se o disco falhar, mas só contém o que você enviou.

### Qual a diferença entre restore, revert e reset?

`restore` altera o conteúdo dos arquivos. `revert` acrescenta um novo commit que cancela um anterior. `reset` move o ponteiro da branch e, com `--hard`, também sobrescreve seus arquivos.

### Devo deixar a ferramenta de IA rodar comandos Git?

Comandos de leitura como `git status` e `git diff` têm baixo risco. Pense antes de permitir `commit` e seja rigoroso com `push`, `reset` e `clean`, porque os efeitos são mais difíceis ou impossíveis de reverter.

### Dá para desfazer se esqueci de criar o ponto de restauração?

Em parte. Arquivos rastreados podem voltar ao último commit, mas isso também descarta o seu próprio trabalho sem commit neles. Rode antes `git stash push -u` para não perder nada e depois separe o que precisa.
