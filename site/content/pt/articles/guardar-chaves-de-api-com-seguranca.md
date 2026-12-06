---
id: api-key-safety
title: Como guardar chaves de API e lidar com um vazamento
description: Guarde chaves de API com segurança: variáveis de ambiente, arquivos .env, checagens no Git, rotação e resposta a vazamentos, com um scanner em Python.
order: 211
category: workflows
tags: chaves de API|segurança em IA|Git
tagkeys: api-keys|ai-security
flow: Tire as chaves do código>Ignore o .env>Examine arquivos e histórico>Limite a chave>Troque ou revogue
glance: Chave vazada=revogue primeiro|.gitignore=só arquivos não rastreados|Compartilhe=nomes, nunca valores
anchors: guardar chaves de API com segurança|vazamento de chave de API|arquivo .env no git|rotacionar chave de API
sources: OWASP: guia de gestão de segredos|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: remover dados sensíveis|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: sobre a varredura de segredos|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: sobre a proteção de push|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: segurança de chaves de API|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissões|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Iniciante
value: Um scanner com a biblioteca padrão que nunca imprime os valores encontrados, uma sequência de Git testada para um .env rastreado e um roteiro de resposta a vazamentos.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Você está prestes a enviar um projeto e percebe uma chave de API no meio do código. Para guardar chaves de API com segurança, **mantenha-as fora do código-fonte, leia-as do ambiente ou de um gerenciador de segredos, nunca faça commit do arquivo que as guarda e dê a cada chave o menor poder possível**. Se uma chave já foi parar em um commit, em um chat ou em uma captura de tela, revogue-a primeiro. A limpeza vem depois.

Uma chave de API funciona como uma senha para um programa. Quem a tiver pode agir como você, dentro das permissões daquela chave. Isso pode significar cobranças na sua conta ou acesso aos seus dados.

## Escolha onde a chave vai ficar

| Onde | Razoável para | Principal fraqueza |
| --- | --- | --- |
| Digitada no código-fonte | Nada | Viaja com toda cópia e todo commit |
| Variável de ambiente | Scripts locais, serviços simples | Visível para o processo e seus processos filhos |
| Arquivo `.env`, ignorado pelo Git | A máquina de um desenvolvedor | Um arquivo de texto puro no disco |
| Gerenciador de segredos | Equipes e produção | Mais configuração e regras de acesso próprias |

Variáveis de ambiente são um avanço em relação a deixar a chave fixa no código, não um cofre. O [guia da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) alerta que elas podem ser expostas por listagens de processos, processos filhos, logs e despejos de memória. Em produção, vale a pena usar um gerenciador de segredos dedicado.

## Use uma variável de ambiente

No bash ou zsh, isto lê a chave sem mostrá-la e sem colocar o valor no histórico de comandos:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Cole a chave depois da primeira linha e pressione Enter. A variável dura enquanto durar aquela sessão do shell. No PowerShell, `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` faz o mesmo, mas o histórico pode guardar a linha.

Em Python, leia a variável e pare cedo se ela faltar:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

O Python captura `os.environ` quando o interpretador inicia, como explica a [documentação do os](https://docs.python.org/3/library/os.html). Uma variável definida depois em outra janela não aparece em um programa que já está rodando.

Não imprima a chave para conferir. Imprima se ela existe.

## Use um arquivo .env sem fazer commit dele

Um arquivo `.env` é uma lista de linhas `NAME=value`. A biblioteca padrão do Python não o carrega para você. Em um shell POSIX, dá para carregar um arquivo simples assim:

```bash
set -a
. ./.env
set +a
```

O shell executa esse arquivo como código, então carregue só um arquivo que você mesmo escreveu ou conferiu por inteiro. Coloque entre aspas os valores que tenham espaços ou símbolos do shell.

Depois, proteja-o antes do primeiro commit:

```text
# .gitignore
.env
.env.*
!.env.example
```

Faça commit de um `.env.example` apenas com nomes e valores falsos, como `DEMO_API_KEY=YOUR_KEY_HERE`. Os colegas descobrem quais variáveis precisam, e nenhum segredo viaja.

### A armadilha: um arquivo que o Git já rastreia

A [documentação do gitignore](https://git-scm.com/docs/gitignore) diz que arquivos já rastreados não são afetados. Adicionar `.env` ao `.gitignore` depois não muda nada. Verifique e corrija assim:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Rodamos isso em um repositório descartável com uma chave falsa. A primeira checagem não imprimiu nada, porque o arquivo era rastreado. Depois do `git rm --cached`, a segunda checagem imprimiu a regra correspondente. O log ainda mostrava o commit antigo. **Tirar o arquivo do rastreamento não o remove do histórico.** Faça commit da remoção e trate como vazada qualquer chave desse histórico, caso o repositório já tenha sido compartilhado. Avise os colegas antes: quando eles puxarem esse commit, o Git pode apagar a cópia do `.env` deles, então é bom fazerem backup.

## Examine seus arquivos antes do push

Este script usa apenas a biblioteca padrão. Ele procura formatos comuns de chave e informa o arquivo, a linha e o tipo. Nunca imprime o texto encontrado. Salve-o fora do projeto como `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Execute sem argumentos para testá-lo em arquivos temporários com uma chave obviamente falsa:

```bash
python3 keyscan.py
```

Esta é a saída da nossa execução:

```text
app.py:2: prefixed key
self-test passed
```

Depois, aponte-o para um projeto:

```bash
python3 keyscan.py path/to/project
```

Código de saída 1 significa que há linhas para revisar. Espere tanto alarmes falsos quanto falhas de detecção. O script conhece poucos formatos, pula arquivos grandes e ignora de propósito os arquivos `.env` reais. Ele lê a pasta de trabalho, não o histórico do Git. Se você salvar o script dentro da pasta examinada, ele vai apontar a própria chave falsa de teste.

Para procurar uma string específica no histórico, o Git oferece `-S`, que encontra commits que mudaram a quantidade de vezes que essa string aparece:

```bash
git log --all --oneline -S"sk-FAKE"
```

Procure um prefixo curto e não secreto. Digitar uma chave real inteira em um comando a grava no histórico do shell.

## Se uma chave vazou, siga esta ordem

- **Revogue ou troque a chave** no painel do provedor. O [guia do GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) coloca isso antes de qualquer limpeza de histórico.
- **Crie uma chave nova** só com as permissões necessárias e atualize os lugares que a usam.
- **Verifique o uso e os logs** em busca de requisições que você não fez. Fale com o provedor se encontrar alguma.
- **Remova o segredo** de arquivos atuais, logs, chamados e mensagens de chat.
- **Decida sobre o histórico.** Reescrevê-lo causa transtornos e é opcional depois que a chave antiga está morta.
- **Crie uma proteção** para que o mesmo caminho não vaze de novo.

Para reescrever o histórico, o GitHub documenta a ferramenta separada `git-filter-repo`. Leia a página inteira antes de executá-la. Os hashes dos commits mudam, e um clone antigo pode enviar os dados de volta. Cópias também podem sobreviver em forks, clones e visualizações em cache. Por isso, apagar um arquivo ou um commit nunca substitui a revogação da chave.

## Planeje a rotação antes de precisar dela

Rotação significa substituir uma chave de propósito. Uma rotina tranquila é assim: crie a chave nova, implante-a, confirme que as requisições funcionam e então revogue a antiga. Se suspeitar de vazamento, pule a sobreposição e revogue na hora, mesmo que algo quebre.

Anote para cada chave: o nome, qual serviço a usa, quem é o responsável e onde está guardada. Nunca anote o valor. Depois escolha uma data de revisão compatível com o risco. A OWASP aconselha ajustar a frequência de rotação ao privilégio e à exposição da chave.

## Para se aprofundar

**Reduza o raio do estrago.** Use uma chave por projeto e por pessoa. Defina limites de gasto onde o provedor oferecer e verifique se um limite bloqueia as requisições ou apenas envia um alerta. A [orientação da OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) também aborda datas de expiração e listas de IPs permitidos.

**Mantenha as chaves fora do cliente.** Tudo o que é enviado a um navegador ou a um app móvel pode ser extraído. Coloque o seu próprio servidor entre o app e o provedor.

**Deixe a plataforma vigiar também.** O GitHub diz que a [varredura de segredos](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) cobre todo o histórico de repositórios públicos sem custo. A [proteção de push](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) pode bloquear um push que contenha um tipo de segredo suportado. Ela não reconhece todos os segredos, e um bloqueio pode ser contornado.

**Cuidado com ferramentas de IA.** Um assistente de programação pode ler arquivos do seu projeto. No [Claude Code](@guide:claude-code), uma regra de negação pode bloquear a leitura do `.env`; veja também [a configuração do CLAUDE.md](@guide:claude-md-project-setup) e a [folha de referência do Claude Code](@res:claude-code). Uma regra limita as leituras daquela ferramenta, não de todo programa que você deixa ela executar. Para servidores de ferramentas, nossa página sobre [erros de configuração do MCP](@guide:mcp-config-errors) mostra como compartilhar uma configuração sem compartilhar valores. O conteúdo que um agente lê pode trazer instruções hostis, então leia também sobre [prompt injection](@guide:prompt-injection).

## Quando este conselho não se aplica

Esta página serve a indivíduos e equipes pequenas. Organizações reguladas ou grandes costumam ter regras obrigatórias de armazenamento de segredos, rotação e comunicação de incidentes. Siga-as e avise logo a equipe de segurança sobre um vazamento. Nosso scanner é uma ferramenta didática, não um substituto para um scanner mantido. Para hábitos mais amplos, veja [como usar IA com segurança](@guide:safety) e o [checklist de uso seguro de IA](@res:safety).

## Perguntas frequentes

### Um repositório privado é um lugar seguro para uma chave?

Não. Colaboradores, integrações e clones locais recebem uma cópia. Além disso, um repositório pode virar público mais tarde.

### Apaguei o commit logo em seguida. Ainda preciso trocar a chave?

Sim. Não dá para saber quem a copiou nesse intervalo. Revogar é o passo que torna a cópia inútil.

### Criptografar o arquivo .env é suficiente?

Ajuda no caso de um disco perdido ou de uma pasta compartilhada. O programa ainda precisa do valor em texto puro, e a chave de descriptografia também precisa de um lugar seguro.

### Posso mandar uma chave para um colega por chat?

Evite. Dê a cada pessoa a própria chave ou compartilhe por um gerenciador de segredos que registre os acessos.

### O que um log deve mostrar?

O nome da variável e se ela estava presente. Nunca o valor, e tenha cuidado com os cabeçalhos completos das requisições.
