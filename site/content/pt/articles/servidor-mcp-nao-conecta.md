---
id: mcp-config-errors
title: Servidor MCP não conecta: corrija o JSON de config
description: Servidor MCP não conecta? Confira o caminho do arquivo, os campos do JSON e os logs, e rode um verificador em Python no seu arquivo de configuração.
order: 206
category: agents-tools
tags: MCP|solução de problemas|Claude Code
tagkeys: mcp|ai-agent
flow: Leia o status>Ache o arquivo certo>Confira o JSON>Rode o comando>Leia os logs
glance: Primeira checagem=claude mcp list|Armadilha clássica=url sem type|Depois de editar=reinicie o cliente
anchors: servidor MCP não conecta|MCP failed to connect|configuração mcp json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Intermediário
value: Um verificador em Python, só com a biblioteca padrão, para arquivos de configuração MCP que nunca imprime seus valores, com um exemplo quebrado executável e uma tabela de sintomas.
format: troubleshooting
opening: mistake
date: 2027-01-22
publish_at: 2027-01-22T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Se o seu servidor MCP não conecta, o erro costuma estar em um de quatro lugares: **o arquivo de configuração errado, um JSON quebrado ou um campo errado, um comando de inicialização que falha, ou um cliente que você não reiniciou**. Confira nessa ordem. No Claude Code, comece com `claude mcp list`. No Claude Desktop, abra a configuração em Settings, Developer, Edit Config e depois leia os logs.

Esta página trata só de conserto. Para o conceito, leia [o que é MCP](@guide:mcp). Para criar um servidor do zero, siga o [tutorial de servidor MCP](@guide:mcp-server-tutorial).

## Primeiro identifique o sintoma

| O que você vê | Causa provável | Primeira ação |
| --- | --- | --- |
| O Claude Code não mostra servidores MCP | Pasta, escopo ou arquivo errado | Veja a tabela de arquivos abaixo |
| `Failed to connect` | O comando falha ou a URL não responde | `claude mcp get <name>`, depois rode o comando você mesmo |
| `Pending approval` | Servidor de projeto ainda não aprovado | Rode `claude` e aprove |
| `has a "url" but no "type"` | Entrada remota sem tipo | Adicione `"type": "http"` (ou `sse`, `ws`) |
| Tempo esgotado na inicialização | Primeira execução lenta, por exemplo o download de um pacote | Tente de novo ou aumente `MCP_TIMEOUT` |
| Conectado, mas sem ferramentas | Muitas vezes falta uma variável de ambiente | Leia a documentação do servidor e preencha `env` |
| Servidor ausente no Claude Desktop | Sintaxe JSON, caminho ruim, sem reinício completo | Confira a sintaxe, encerre por completo, leia os logs |

As linhas do Claude Code seguem o seu [guia de solução de problemas](https://code.claude.com/docs/en/mcp-quickstart). Status e mensagens mudam entre versões, então atualize primeiro se os seus forem diferentes.

## Você está editando o arquivo certo?

| Cliente e escopo | Arquivo |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (padrão) | `~/.claude.json`, sob a entrada do projeto |
| Claude Code, projeto | `.mcp.json` na raiz do projeto |
| Claude Code, usuário | `~/.claude.json`, `mcpServers` no nível superior |

O Claude Desktop e o Claude Code não compartilham esses arquivos. A documentação do Claude Code também lista caminhos que ele **não** lê, incluindo `~/.claude/mcp.json` e `~/.claude/.mcp.json`. Um servidor de escopo local pertence ao projeto em que você o adicionou, por isso parece sumir em outra pasta. Adicione-o de novo ali ou use `--scope user`.

É novo na ferramenta? Veja a [primeira sessão no Claude Code](@guide:claude-code). Note que o [CLAUDE.md](@guide:claude-md-project-setup) guarda instruções, não definições de servidores.

## Como é um arquivo correto

Este `.mcp.json`, tirado do guia rápido oficial, tem um servidor remoto e um local:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Entradas remotas precisam de `type` e `url`. Entradas locais (stdio) precisam de `command`, geralmente com `args`, e opcionalmente `env`. O Claude Code lê uma entrada sem `type` como stdio, e é por isso que uma `url` sozinha falha. O guia oficial do Claude Desktop mostra entradas locais com `command` e `args`, então não presuma que uma entrada remota copiada do Claude Code funcione lá.

Erros típicos a procurar:

- Uma vírgula depois do último item, ou comentários. O JSON padrão não permite nenhum dos dois.
- Barras invertidas simples em caminhos do Windows. Escreva `C:\\Users\\name\\data` dentro do JSON.
- A linha de comando inteira em `command`. Coloque ali o programa e cada argumento em `args`.
- Caminhos relativos como `./data`. O [guia de depuração](https://modelcontextprotocol.io/docs/tools/debugging) avisa que o diretório de trabalho pode ser indefinido, então use caminhos absolutos.
- A mesma chave duas vezes. O analisador do Python mantém só a última, e outros analisadores podem fazer o mesmo sem avisar.

Prefere não digitar o JSON à mão? O [gerador de configuração MCP](/pt/apps/mcp-config-generator/) monta o bloco para o seu cliente.

## Rode o script de diagnóstico

Salve isto como `mcp_check.py`. Ele usa só a biblioteca padrão, roda na sua máquina, não abre conexão de rede e não inicia servidor nenhum. Informa nomes de campos, nomes de servidores e números de linha, nunca os valores.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Rode primeiro `python3 mcp_check.py` sem argumentos. Ele testa um exemplo quebrado de propósito embutido no script e deve terminar com `self-test passed`. Esta é a saída dessa execução:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Dois erros e três avisos, a partir de três entradas quebradas. Depois confira o seu próprio arquivo:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

O código de saída é 1 quando há um `ERROR`. Linhas `WARN` são dicas que podem ser alarme falso. Um resultado limpo significa que o formato parece certo, **não** que o servidor funciona. O script não lê as entradas por projeto aninhadas dentro de `~/.claude.json`; para essas, use `claude mcp get <name>`.

Não cole sua configuração num chat ou numa issue pública para pedir ajuda. Ela pode conter tokens. Compartilhe as linhas do verificador.

## Teste o próprio comando de inicialização

Copie `command` e `args` num terminal. O [guia de servidores locais](https://modelcontextprotocol.io/docs/develop/connect-local-servers) sugere exatamente isso. Um programa que inicia e fica esperando entrada é bom sinal. Um erro geralmente diz o que falta, como o Node.js. Só rode pacotes em que você confia, porque eles rodam com as suas permissões.

Se funciona no terminal mas não no cliente, compare o ambiente:

- Um servidor stdio herda apenas um conjunto limitado de variáveis de ambiente. Passe o que ele precisa por `env`.
- O cliente pode não encontrar o programa. Rode `which npx` (macOS, Linux) e use o caminho completo em `command`.
- Confira se o comando mostrado por `claude mcp get <name>` é o que você queria. Ao adicionar pela CLI, `--` precisa separar as opções do Claude do comando do servidor.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` e `YOUR_KEY` são marcadores. Para um servidor remoto, `curl -I` com a URL mostra se ele responde: `401` ou `403` significa que você precisa se autenticar, enquanto `404` ou `405` ainda podem significar que o servidor está no ar, porque muitos endpoints aceitam só POST. No PowerShell, use `curl.exe`.

## Aplique a mudança e leia os logs

O Claude Code lê o `.mcp.json` no início da sessão, então saia e comece de novo. Se você já rejeitou um servidor de projeto, rode `claude mcp reset-project-choices`. No Claude Desktop, encerre o app por completo; fechar a janela não basta.

Para um primeiro início lento no Claude Code, aumente o limite de inicialização (milissegundos):

```bash
MCP_TIMEOUT=60000 claude
```

O Claude Desktop grava os logs de MCP aqui:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` guarda eventos e falhas de conexão. `mcp-server-NAME.log` guarda o stderr daquele servidor, que não são só erros. Logs podem conter dados privados, então leia antes de compartilhar.

## Para se aprofundar

**O stdout pertence ao protocolo.** Um servidor stdio não pode registrar logs no stdout; um `print()` solto pode atrapalhar as mensagens. Registre no stderr.

**Teste sem o seu cliente.** O [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) conecta direto a um servidor:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Quando conferimos, ele exigia Node.js 22.23.4+, 24.22.1+ ou 26.12.1+. Se o Inspector conecta e o seu cliente não, olhe a configuração, o ambiente e os logs do cliente. Se os dois falham, olhe o servidor. A documentação dele também avisa que pode armazenar segredos de `env`, então leia essa nota primeiro.

**Variáveis no `.mcp.json`.** O Claude Code expande `${VAR}` e `${VAR:-default}` em `command`, `args`, `env`, `url` e `headers`. Isso permite que uma equipe versione o arquivo sem versionar tokens. Uma variável não definida e sem valor padrão fica como texto literal e gera um aviso. Veja a [referência de MCP](https://code.claude.com/docs/en/mcp).

**Conectado não é o mesmo que seguro.** Os resultados das ferramentas são texto que o modelo lê, então revise os riscos de [prompt injection](@guide:prompt-injection) e os hábitos em [como usar IA com segurança](@guide:safety) antes de dar a [agentes](@guide:agents) permissão de escrita.

## Perguntas frequentes

### Por que o servidor funciona no Claude Desktop mas não no Claude Code?

Eles leem arquivos diferentes. Adicione o servidor também ao Claude Code. No macOS ou WSL, `claude mcp add-from-claude-desktop` pode importar entradas.

### Por que minhas edições não mudam nada?

Confira o caminho e reinicie o cliente. No Claude Code, rode `claude mcp list` e procure um aviso de leitura; entradas malformadas são ignoradas enquanto as outras continuam carregando.

### Passar na checagem significa que o servidor vai conectar?

Não. O script lê texto. Problemas de credenciais, pacotes, rede e protocolo exigem o teste do comando, os logs ou o Inspector.

### Onde colocar as chaves de API?

Em `env`, num arquivo que só você possa ler, ou, no Claude Code, atrás de uma referência `${VAR}`, que é a escolha para um `.mcp.json` compartilhado. Nunca versione uma chave real e revogue qualquer chave que você tenha compartilhado sem querer.
