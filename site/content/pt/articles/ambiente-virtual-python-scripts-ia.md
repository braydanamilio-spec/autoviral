---
id: python-venv
title: Ambientes virtuais em Python para rodar scripts de IA
seo_title: Ambiente virtual Python para scripts de IA
description: Use um ambiente virtual Python para scripts de IA sem mexer no Python do sistema: árvore de decisão, comandos e um verificador offline.
order: 230
category: workflows
tags: Programação|Iniciantes|ambiente virtual
tagkeys: coding|beginners
flow: Decida>Crie o venv>Ative>Instale>Salve a lista
glance: Criar=python3 -m venv .venv|Conferir=sys.prefix != sys.base_prefix|Se quebrar=apague e recrie
anchors: ambiente virtual Python|python venv|externally managed environment|pip install script de IA
sources: Python: venv, criação de ambientes virtuais|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip e ambientes virtuais|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: ambientes gerenciados externamente|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;Documentação do pipx|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Iniciante
value: Uma árvore de decisão entre venv, pipx ou nada, mais um script offline executável que prova qual interpretador está isolado.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O erro comum é rodar `pip install` para um script de IA direto no Python que o computador já usa. A correção: **dê a cada projeto o próprio ambiente virtual**. Na pasta do projeto, crie com `python3 -m venv .venv`, ative com `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`) e instale com `python -m pip install`. Se algo quebrar, apague `.venv` e monte de novo.

Um ambiente virtual é uma pasta com o próprio lugar para os pacotes instalados. A [documentação do venv do Python](https://docs.python.org/3/library/venv.html) diz que, por padrão, ele é isolado dos pacotes da instalação base. Assim, um projeto pode ter as versões de bibliotecas de que precisa sem mudar o que os outros projetos enxergam.

Ele não é uma sandbox de segurança. Um script dentro dele ainda pode ler seus arquivos e usar sua rede com as suas permissões. [Revise o código escrito por IA](@guide:review-ai-code) antes de executá-lo.

## Decida do que você precisa

Percorra as perguntas e pare no primeiro "sim".

```text
1. Está instalando um aplicativo de linha de comando que quer em todo lugar (não uma biblioteca)?
   sim -> considere o pipx
2. O pip recusou com a mensagem "externally managed" (gerenciado externamente)?
   sim -> crie um venv, não force
3. É um experimento descartável?
   sim -> um venv em uma pasta temporária, apague depois
4. O script vai importar algo fora da biblioteca padrão?
   sim -> um venv por projeto
5. Só biblioteca padrão?
   sim -> o venv é opcional
```

| Sua situação | Escolha | Motivo |
| --- | --- | --- |
| Um script que chama um serviço de IA por uma biblioteca | venv no projeto | As versões ficam com o projeto |
| Dois projetos precisam de versões diferentes de uma biblioteca | Dois venvs | Um ambiente guarda uma versão |
| Uma ferramenta pronta, como um formatador | pipx | Ele cria um ambiente por aplicativo |
| Um script curto só com biblioteca padrão | Nada, ou um venv | Não há nada para instalar |

O [pipx](https://pipx.pypa.io/stable/) é para aplicativos que você executa como comandos. Ele não substitui um ambiente de projeto em que o seu código importa bibliotecas.

## Crie e ative o ambiente

macOS e Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

PowerShell no Windows:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

No antigo Prompt de Comando, execute `.venv\Scripts\activate.bat`. No shell fish, use `source .venv/bin/activate.fish`. `requests` é só um pacote de exemplo, e instalá-lo exige conexão de rede.

Se o PowerShell se recusar a executar o script de ativação, a documentação do Python observa que talvez seja preciso permitir para o seu usuário:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Isso muda uma configuração de segurança do Windows na sua conta. Em um computador do trabalho, pergunte antes a quem o administra, ou pule a ativação como descrito abaixo.

Quando terminar, digite `deactivate`. Da próxima vez, basta ativar de novo; não é preciso recriar nem reinstalar.

Escrever `python -m pip` em vez de apenas `pip` é um hábito útil. Ele instala no interpretador que `python` for, então você só precisa conferir essa única coisa.

## Pule a ativação quando ela atrapalhar

A ativação é uma comodidade para o seu terminal. A documentação diz que você pode, em vez disso, chamar o interpretador do ambiente pelo caminho completo:

```bash
.venv/bin/python my_script.py
```

No Windows o caminho é `.venv\Scripts\python.exe`. Isso é prático para tarefas agendadas e tarefas do editor, em que ninguém digita `activate`. Em um editor, selecione o interpretador dentro de `.venv` para que o botão Executar use o mesmo do seu terminal.

## Confira qual Python você está usando de verdade

A maior parte da confusão de "módulo não encontrado" é um interpretador instalando e outro executando. O teste documentado é que `sys.prefix` difere de `sys.base_prefix` dentro de um ambiente virtual.

O programa abaixo usa só a biblioteca padrão e funciona offline. Ele informa se o interpretador atual está em um venv, cria um temporário sem pip, faz a mesma pergunta ao interpretador dele e o remove. Salve como `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Execute `python3 venv_check.py`. Iniciado a partir de um interpretador normal, não ativado, a saída é:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

A primeira linha mostra `True` se você executar dentro de um ambiente. A terceira linha mostra que os pacotes do sistema ficam ocultos para o ambiente novo.

## Salve e reconstrua suas dependências

Um ambiente é descartável. A documentação diz para não movê-lo nem copiá-lo, e não versioná-lo no Git. O que você guarda é a lista de pacotes.

```bash
python -m pip freeze > requirements.txt
# depois, ou em outro computador, dentro de um venv novo
python -m pip install -r requirements.txt
```

A [referência do pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) diz que a saída lista os pacotes instalados no formato requirements. Diz também que isso não é um lockfile nem o resultado de um resolvedor de dependências. Uma lista feita em um sistema pode precisar de ajustes em outro.

A partir do Python 3.13, o `venv` grava um `.gitignore` para o Git dentro do ambiente. Em versões mais antigas, adicione `.venv/` ao arquivo de ignorados do projeto. Veja [Git para programar com IA](@guide:git-for-ai-coding) para criar pontos de retorno.

Scripts de IA muitas vezes precisam de uma chave de API. Não a escreva no código nem no `requirements.txt`, e não a guarde dentro de `.venv`. Siga o guia de [como guardar chaves de API com segurança](@guide:api-key-safety).

## Quando o pip diz que o sistema é gerenciado externamente

Alguns sistemas operacionais marcam o próprio Python para que o pip não instale nele fora de um ambiente virtual. A [especificação de empacotamento](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) explica que outra ferramenta, geralmente o gerenciador de pacotes do sistema, é dona desses pacotes.

Não recorra a `--break-system-packages`. A especificação trata essa opção como arriscada e alerta que misturar ferramentas pode, no pior caso, quebrar o sistema operacional. Crie um venv. Para aplicativos de linha de comando, use o pipx.

Evite também `sudo pip install` para contornar um erro de permissão. Isso coloca arquivos onde o seu sistema espera mandar.

## Resolva problemas comuns

| Sintoma | Causa provável | O que fazer |
| --- | --- | --- |
| `ModuleNotFoundError` depois de instalar | Instalou em outro interpretador | Rode o verificador e reinstale com `python -m pip` |
| O ambiente quebrou depois de renomear a pasta | Ambientes não podem ser movidos | Apague `.venv`, recrie e reinstale pela lista |
| Parou de funcionar após atualizar o Python | Ele aponta para o Python base antigo | Recrie |
| `python` não encontrado no macOS ou Linux | O comando é `python3` | Crie com `python3`; depois de ativar, `python` funciona |
| A instalação falha ao compilar um pacote | Versão do Python ou ferramentas de compilação | Leia a primeira linha do erro e os requisitos do pacote |

Ao pedir ajuda a uma ferramenta de IA, passe o erro exato e a saída de `python --version`. Antes, remova chaves e caminhos pessoais.

## Antes de rodar um script que alguém lhe deu

Venha de um colega, de um tutorial ou de um assistente, trate um script novo nesta ordem.

Primeiro, leia as linhas de import no topo. Tudo o que não faz parte da biblioteca padrão precisa ser instalado, então isso mostra se você precisa mesmo de um ambiente. Note que o nome que você instala pode ser diferente do nome que você importa. Pegue o nome de instalação na documentação da própria biblioteca, não em um palpite.

Segundo, olhe cada nome de pacote antes de instalar. Um nome digitado errado ou inventado pode não existir, ou pertencer a alguém em quem você não pretende confiar. Um ambiente virtual não protege você de um pacote malicioso.

Terceiro, crie o ambiente, instale apenas o que o script precisa e rode em uma cópia dos seus dados. Se funcionar, salve a lista de pacotes junto do código, com uma nota curta sobre a versão do Python usada. A próxima pessoa, inclusive você daqui a seis meses, não precisará adivinhar.

## Principais pontos

- Um projeto, uma pasta `.venv`, criada antes da primeira instalação.
- Instale com `python -m pip` para saber qual interpretador recebe o pacote.
- Guarde o `requirements.txt`; trate o `.venv` como descartável.
- Um ambiente virtual separa pacotes, não permissões.
- Não force instalações em um Python gerenciado pelo sistema.

## Para se aprofundar

**Em que o isolamento se apoia.** O ambiente tem um arquivo `pyvenv.cfg`. A entrada `include-system-site-packages` é `false`, a menos que você o tenha criado com `--system-site-packages`.

**Um pip atual desde o começo.** `python3 -m venv --upgrade-deps .venv` atualiza o pip durante a criação do ambiente. Isso exige conexão de rede.

**Para onde ir depois.** Se o seu script chama um modelo hospedado, adicione [nova tentativa com backoff para erros 429](@guide:rate-limit-429). Se prefere um modelo na própria máquina, veja como [rodar um modelo offline](@guide:local-llm). Para scripts de dados, experimente [limpar um CSV bagunçado](@guide:clean-csv). Se um assistente escreve o script com você, comece por uma [primeira sessão segura no Claude Code](@guide:claude-code).

## Perguntas frequentes

### Preciso de um ambiente virtual novo para cada script?

Não. Use um por projeto. Vários scripts que compartilham as mesmas bibliotecas podem compartilhar um ambiente.

### Posso apagar a pasta .venv?

Sim, se os seus arquivos não estiverem dentro dela. Mantenha o código fora de `.venv` e guarde uma lista de pacotes; assim você a recria quando quiser.

### Um venv instala outra versão do Python?

Não. Ele é construído sobre um Python que você já tem. Para outra versão, instale primeiro aquele interpretador e crie o ambiente com ele.

### Um ambiente virtual torna seguro rodar um script desconhecido?

Não. Ele só separa pacotes. O script e qualquer pacote instalado rodam com as permissões do seu usuário.
