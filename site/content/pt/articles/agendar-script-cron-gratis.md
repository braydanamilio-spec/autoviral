---
id: schedule-scripts
title: Agendar um script de graça: um runbook
seo_title: Agendar um script de graça: cron e alternativas
description: Agende um script com cron, launchd, Task Scheduler ou GitHub Actions, adicione logs e heartbeat e siga um runbook quando a tarefa parar sem avisar.
order: 232
category: workflows
tags: tarefa cron|agendamento de tarefas|scripting
tagkeys: cron|task-scheduling|scripting
flow: Rode à mão>Envolva com log e trava>Escolha um agendador>Teste agora>Vigie o heartbeat
glance: Custo=grátis no seu próprio computador|Principal risco=falha silenciosa|Verifique primeiro=se a máquina estava acordada
anchors: agendar um script|cron para iniciantes|agendar um script Python|launchd ou cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Iniciante
value: Um invólucro de tarefas executável, só com a biblioteca padrão, com trava, log e verificação de defasagem, mais um runbook sintoma a sintoma para tarefas que não rodaram.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Como rodar um script toda manhã sem pagar por um servidor? Use o agendador que o seu sistema já tem: **cron** no Linux, **launchd** no Mac, **Task Scheduler** (Agendador de Tarefas) no Windows. Se o seu computador costuma ficar desligado, a alternativa gratuita a considerar é um workflow agendado do GitHub Actions. Em todos os casos, chame o script pelo caminho completo, escreva um log e guarde um registro do último sucesso para perceber quando ele parar.

Nós rodamos o invólucro em Python que aparece abaixo. Os trechos de cron, launchd, Task Scheduler e GitHub Actions seguem a documentação e as páginas de manual indicadas, mas não os executamos como tarefas agendadas, então teste cada um no seu próprio sistema.

Esta página é um runbook. Primeiro você configura a tarefa para que a falha fique visível. Depois, quando algo dá errado, você parte do sintoma até a causa.

## Escolha onde a tarefa vai rodar

| Opção | Boa para | Principal porém |
| --- | --- | --- |
| cron | Máquinas Linux que ficam ligadas | Execuções perdidas durante a suspensão são ignoradas |
| launchd | macOS | Um arquivo de lista de propriedades é mais verboso |
| Task Scheduler | Windows | As configurações de conta e de logon importam |
| GitHub Actions | Tarefas que não precisam de arquivos locais | Execuções podem atrasar ou ser descartadas |

Se a tarefa lê arquivos do seu notebook, mantenha-a no notebook. Se ela só chama serviços web públicos, um executor hospedado pode funcionar. Para fluxos que conectam aplicativos sem código, leia como funciona a automação com IA antes de escrever qualquer script. O [planejador da primeira automação](@res:automation) ajuda a anotar o gatilho, as etapas e o plano para falhas.

## Antes de agendar: torne a tarefa segura sem ninguém olhando

Um agendador inicia seu script sem ninguém por perto. Confira primeiro estes pontos:

- Ele roda a partir de qualquer pasta, porque monta os caminhos com base na própria localização.
- Nunca espera entrada do teclado.
- Sai com um código diferente de zero quando falha.
- Não causa dano se rodar duas vezes no mesmo dia.
- Lê segredos de um lugar protegido, não da linha de comando. Veja [como guardar chaves de API com segurança](@guide:api-key-safety).

O invólucro abaixo cuida das partes que as pessoas costumam pular. Ele usa uma trava para que duas cópias não se sobreponham. Escreve um log com rotação, para o arquivo não crescer para sempre. Registra o último sucesso e pode avisar quando esse registro está velho demais. Salve como `job.py` e rode `python3 job.py`. Ele usa apenas a biblioteca padrão e não precisa de rede.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Ele imprime:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

No uso real, troque o bloco de demonstração pela sua própria tarefa. Use uma pasta fixa como `Path(__file__).resolve().parent` e termine com `raise SystemExit(run_job(my_task, folder))`. Uma tarefa diária pode ser verificada com um limite de 26 horas, que deixa uma pequena folga. A [documentação do RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) explica as duas configurações de tamanho.

## Configure o cron no Linux

Abra sua tabela com `crontab -e`. Cada linha tem cinco campos de tempo e depois o comando: minuto, hora, dia do mês, mês e dia da semana. Esta linha roda às 06:17 todos os dias:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

O [manual do crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) lista armadilhas que vale conhecer. Um `%` sem escape no comando vira uma quebra de linha, então escreva `\%`. A última linha precisa terminar com uma quebra de linha. Se você restringir tanto o dia do mês quanto o dia da semana, a tarefa roda quando qualquer um dos dois coincidir. O cron também define `SHELL` como `/bin/sh`, não o shell em que você digita. Não confie no `PATH` do seu terminal: use caminhos completos, que você descobre com `which python3`.

## Configure o launchd no Mac

O [guia arquivado da Apple sobre tarefas temporizadas](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) prefere o launchd e chama o cron de obsoleto. Salve isto como `~/Library/LaunchAgents/local.daily-job.plist`, com os seus próprios caminhos:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Carregue com `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Inicie na hora com `launchctl kickstart gui/$(id -u)/local.daily-job`. Inspecione com `launchctl print` e o mesmo alvo. `launchctl bootout` com esse alvo remove a tarefa.

O macOS pode impedir que uma tarefa em segundo plano leia suas pastas Mesa, Documentos ou Downloads, então mantenha o script e os arquivos dele em outro lugar, como `~/jobs`.

Segundo o manual do `launchd.plist` no macOS, uma tarefa de calendário perdida durante o repouso começa quando o Mac desperta. Uma tarefa com `StartInterval` perde aquele disparo. Nenhuma das duas roda com o Mac desligado.

## Configure o Task Scheduler no Windows

Em um prompt de comando, isto cria uma tarefa diária:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Troque o caminho do Python pelo que o `where python` mostrar. Na primeira tentativa, use caminhos sem espaços, o que evita aspas aninhadas. A referência do `schtasks create` no Microsoft Learn observa que o `schtasks` não verifica locais de arquivos nem senhas, então uma tarefa pode ser criada e mesmo assim nunca funcionar. Na saída com `/v`, confira **Logon Mode** (modo de logon): `Interactive only` (que o `/it` define) significa que a tarefa só roda enquanto aquele usuário está conectado. Em um notebook, abra também o aplicativo Task Scheduler e confira a aba **Conditions** (Condições) da tarefa (a configuração de energia da tomada) e a aba **Settings** (Configurações: executar a tarefa após um início perdido), ou uma execução na bateria ou durante a suspensão pode simplesmente não acontecer.

## Use o GitHub Actions quando seu computador estiver desligado

Coloque um arquivo de workflow em `.github/workflows/`:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

A [documentação do evento schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) diz que os horários são em UTC, a menos que você defina um fuso, e que o intervalo mais curto é de cinco minutos. Execuções agendadas usam apenas o branch padrão. Elas podem atrasar sob carga, especialmente no início de cada hora, e algumas podem ser descartadas. Em um repositório público, o agendamento é desativado após 60 dias sem atividade.

Sobre custo, a [página de cobrança do GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) diz que os executores hospedados padrão são gratuitos para repositórios públicos. Repositórios privados no plano gratuito têm uma cota mensal limitada. Consulte a página antes de contar com isso. Não espere que arquivos escritos em uma execução estejam lá na próxima, então salve os resultados em um lugar durável. Nunca usou repositórios? Comece pelo [básico de Git](@guide:git-for-ai-coding).

## Runbook: a tarefa não rodou

Siga esta ordem e pare na primeira resposta.

1. **Rode à mão** com o comando exato que o agendador usa. Se falhar aqui, é um problema do script.
2. **Olhe os logs.** Nenhuma linha nova significa que o script nem começou. Uma linha “skipped” significa que a trava estava ocupada. Uma linha “failed” vem com o erro. Um “start” sem “done” nem “failed” significa que ela ainda está rodando, travou ou foi morta.
3. **Verifique a máquina.** Ela estava ligada e acordada naquele horário?
4. **Verifique o agendamento.** Confirme o fuso horário e os cinco campos.
5. **Verifique o ambiente.** Compare caminhos completos, pasta de trabalho, conta de usuário e permissões.
6. **Dispare agora** com o comando de execução do próprio agendador e leia o log de novo.

## Runbook: rodou, mas fez a coisa errada

| Sintoma | Causa provável | Primeira ação |
| --- | --- | --- |
| “command not found” | `PATH` curto no agendador | Use caminhos completos |
| “file not found” | Pasta de trabalho diferente | Monte os caminhos a partir de `__file__` |
| Sempre “skipped” | Trava deixada por uma execução morta | Confirme que nada está rodando e apague a trava |
| Só funciona à mão | Variáveis ou permissões faltando | Registre o usuário e os nomes das variáveis, nunca os valores |
| Chamadas web falham em rajadas | Limite de requisições | Adicione [novas tentativas com backoff](@guide:rate-limit-429) |
| Saída duplicada | Dois agendadores têm a mesma tarefa | Remova um |

Depois de cada correção, dispare uma execução e leia o log. Escreva uma linha sobre o que quebrou e o que você mudou.

## Para se aprofundar

O arquivo de heartbeat só ajuda se algo o ler. Uma segunda tarefa agendada, mais simples, pode chamar `is_stale` e avisar você. Se as duas ficam no mesmo computador, as duas param quando ele para. Para qualquer coisa importante, coloque a verificação em outra máquina ou serviço.

A trava aqui é propositalmente simples. Ela considera abandonada uma trava com mais de uma hora, então aumente esse limite se sua tarefa puder demorar mais. Dois processos também poderiam disputar a remoção de uma trava antiga. Se a sobreposição puder danificar dados, use uma transação de banco de dados ou uma trava do sistema operacional.

Mudanças de horário de verão podem fazer um horário local acontecer duas vezes ou nenhuma. Agendar longe das horas de mudança, ou usar UTC, evita a questão.

## Principais pontos

- Rode antes o script à mão com o comando exato do agendador.
- Registre no log o início, o resultado e o último sucesso.
- Presuma que a máquina pode estar em repouso e decida se uma execução perdida importa.
- Revise qualquer script escrito por IA antes de deixá-lo sem supervisão, usando esta [rotina de revisão de código](@guide:review-ai-code).

## Perguntas frequentes

### Uma tarefa cron roda se meu computador estiver em repouso?

O cron comum a ignora e espera o próximo horário agendado, segundo o guia da Apple. No macOS, uma tarefa de calendário do launchd roda depois de despertar. Nenhuma roda com a máquina desligada.

### No Mac, cron ou launchd é melhor?

A Apple recomenda o launchd. O cron ainda serve para um experimento pessoal rápido, mas o launchd lida melhor com o repouso em tarefas de calendário.

### Posso agendar um script Python de graça sem servidor?

Sim. Use o agendador do seu próprio computador, ou um workflow agendado do GitHub Actions dentro dos limites descritos acima.

### Como saber se uma tarefa agendada parou sem avisar?

Registre o horário de cada sucesso e verifique a idade dele a partir de outro lugar. Uma caixa de entrada sem erros não prova que a tarefa rodou.
