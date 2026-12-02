---
id: mcp-server-tutorial
title: Tutorial de servidor MCP para iniciantes: crie o seu
description: Tutorial de servidor MCP para iniciantes: crie uma ferramenta simples em Python, conecte a um assistente e veja a IA usá-la com segurança.
date: 2026-12-08
publish_at: 2026-12-08T12:00
order: 106
category: agents-tools
tags: MCP|servidor MCP|agentes
tagkeys: mcp|mcp-server|agents
flow: Definir uma ferramenta pequena>Criar o servidor>Testar>Conectar ao assistente>Revisar permissões
glance: Nível=iniciante com noções de Python|Transporte=stdio, rodando na sua máquina|Regra de ouro=somente leitura e aprovação manual
anchors: tutorial de servidor MCP|servidor MCP|criar um servidor MCP|MCP server
sources: Build an MCP server (documentação oficial)|https://modelcontextprotocol.io/docs/develop/build-server;;Site oficial do Model Context Protocol|https://modelcontextprotocol.io/;;SDK oficial de MCP para Python (GitHub)|https://github.com/modelcontextprotocol/python-sdk
related: mcp, agents, claude-code, safety
level: Iniciante
value: A complete, copy-paste read-only MCP tool (world clock) with the exact Claude Desktop config, a stdio-vs-remote decision table, and a pitfall list covering PATH, stdout and tool-description issues.
verified: 2026-12-02
format: mini-project
opening: quote-from-docs
---

Em resumo, o que a documentação oficial diz: o MCP (Model Context Protocol) é um padrão aberto para ligar aplicativos de IA a ferramentas e dados externos, e as *tools* são funções que o modelo pode chamar, com aprovação do usuário ([Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server)). Este **tutorial de servidor MCP para iniciantes** é um miniprojeto em cima dessa ideia. Em 30 a 60 minutos você escreve uma ferramenta somente leitura, conecta a um aplicativo de IA e vê o assistente chamá-la. Se quiser o contexto antes, leia [o que é MCP](@guide:mcp).

## O que você vai construir

Um servidor pode oferecer três tipos de capacidade: **tools** (funções que o modelo chama), **resources** (dados para leitura) e **prompts** (modelos reutilizáveis). Você fará uma única tool, `hora_em`, que só consulta o relógio do sistema. Ela nunca toca em arquivos nem na rede, então não há como apagar, enviar ou alterar nada. Os participantes:

```text
 [ Host: Claude Desktop ou outro app de IA ]
        |  contém
 [ Cliente ] ---- uma conexão ---- [ Servidor: seu servidor.py ]
                                         |
                                   relógio do sistema (só leitura)
```

Pré-requisitos: Python e o gerenciador **uv**, usados no tutorial oficial, mais o [SDK oficial para Python](https://github.com/modelcontextprotocol/python-sdk). Nomes de pacotes e comandos mudam entre versões, então siga o guia oficial para os comandos atuais. A lógica da função abaixo foi testada por nós; o decorador e a execução seguem o guia, e não testamos o conjunto em todas as versões do SDK.

Usaremos **stdio**: um processo local iniciado pelo próprio aplicativo. Não há exposição de rede nem login para projetar. O outro transporte, HTTP, é para servidores remotos e exige autenticação de verdade, então fica para depois. Para ver o panorama dos [agentes de IA](@guide:agents), que é onde ferramentas como esta entram, leia o guia correspondente; a divisão em hosts, clientes e servidores está na [visão geral da arquitetura do MCP](https://modelcontextprotocol.io/docs/learn/architecture).

## Marco 1: criar o projeto

Numa pasta nova, rode `uv init` e depois `uv add "mcp[cli]"`, conforme o guia oficial.

Resultado esperado: a pasta tem um `pyproject.toml` e o comando termina sem erro.

## Marco 2: escrever o servidor

Salve como `servidor.py`:

```python
# servidor.py  (rodar: uv run servidor.py)
import logging
import sys
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from mcp.server.fastmcp import FastMCP

# Logs vão para stderr: com stdio, stdout é reservado ao protocolo.
logging.basicConfig(stream=sys.stderr, level=logging.INFO)

mcp = FastMCP("hora-mundial")

@mcp.tool()
def hora_em(fuso: str) -> str:
    """Devolve a data e a hora atuais em um fuso horário.

    Args:
        fuso: nome IANA no formato Area/Cidade, por exemplo Europe/Lisbon.
    """
    try:
        agora = datetime.now(ZoneInfo(fuso))
    except (ZoneInfoNotFoundError, ValueError):
        return f"Fuso desconhecido: {fuso}. Use o formato Area/Cidade."
    return agora.strftime("%Y-%m-%d %H:%M:%S %Z")

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Por que está assim: a função só lê o relógio, o argumento é um texto validado, o erro volta como mensagem legível e a *docstring* diz quando usar a ferramenta. O modelo escolhe ferramentas pelo nome e pela descrição, então descrição vaga leva a chamadas erradas. E, num servidor stdio, nunca use `print()`: a documentação oficial avisa que isso corrompe as mensagens JSON-RPC e quebra o servidor. Para depurar, escreva em arquivo ou na saída de erro.

Resultado esperado: ao rodar `uv run servidor.py` num terminal, o programa fica esperando entrada em silêncio, sem erro. Encerre com Ctrl+C.

## Marcos 3 e 4: testar e conectar

### Marco 3: testar sem modelo de IA

O ecossistema do MCP tem o **MCP Inspector**, ferramenta de depuração que a documentação cita para listar e chamar as tools de um servidor, sem nenhum modelo envolvido. Siga o guia oficial para o comando atual. Teste três coisas: a ferramenta aparece com nome e descrição certos? Com argumento válido (`Europe/Lisbon`), o resultado é o esperado? Com argumento inválido (`Lisboa`), o erro é claro e o servidor não cai?

Resultado esperado: uma tool, `hora_em`, com sua descrição e o argumento `fuso`; a chamada devolve data e hora com o fuso.

### Marco 4: registrar no aplicativo

No Claude Desktop, a configuração fica em `claude_desktop_config.json`. Segundo a documentação, no macOS o arquivo está em `~/Library/Application Support/Claude/` e, no Windows, na pasta `AppData\Claude`; se não existir, crie-o. Troque `/CAMINHO/ABSOLUTO/` pela pasta do projeto:

```json
{
  "mcpServers": {
    "hora-mundial": {
      "command": "uv",
      "args": ["--directory", "/CAMINHO/ABSOLUTO/hora-mundial", "run", "servidor.py"]
    }
  }
}
```

Reinicie o aplicativo por completo. Se ele não achar o `uv`, coloque o caminho completo do executável, que você descobre com `which uv`.

Resultado esperado: o aplicativo mostra uma ferramenta ou conector novo chamado "hora-mundial". Outros aplicativos têm seus próprios arquivos e telas; no [Claude Code](@guide:claude-code), por exemplo, a adição de servidores segue outro caminho, descrito na documentação dele.

## Marco 5: fazer uma pergunta que exige a ferramenta

Pergunte: "Que horas são em Lisboa agora?" O aplicativo deve mostrar um pedido de permissão para `hora_em`. É o desenho esperado: o modelo pede, a pessoa aprova. Leia o que será executado, observe o argumento escolhido pelo modelo e aprove.

Resultado esperado: a resposta traz a hora que a sua função devolveu. Por baixo: o cliente descobriu a lista de ferramentas, o aplicativo entregou ao modelo nomes, descrições e esquemas, o modelo gerou a chamada, o aplicativo a enviou ao seu servidor e o modelo usou o resultado. A saída da ferramenta também ocupa a [janela de contexto](@guide:context), então devolva só o necessário.

## Não funcionou: causas em ordem

| Sintoma | Causa mais provável | Como checar |
| --- | --- | --- |
| Servidor não aparece no aplicativo | Caminho relativo, JSON de configuração com erro ou aplicativo não reiniciado de verdade | Usar caminho absoluto, validar o JSON e rodar o comando à mão para ler o erro |
| Servidor conecta e cai logo | `print()` esquecido com stdio | Procurar `print(` e trocar por log em stderr |
| Aplicativo gráfico não acha o `uv` | Ele não herda o PATH do seu terminal | Usar o caminho completo do executável |
| A ferramenta aparece, mas a IA não a chama | Descrição vaga | Dizer quando usar e dar um exemplo de entrada |
| Erro ao iniciar | Dependências ou versão do Python | Reinstalar no ambiente do projeto e ler a documentação |
| Quebrou depois de uma atualização | O protocolo e os SDKs evoluem | Reler a documentação da sua versão |

## Para ir mais fundo: segurança e quando ir além

Um servidor é código que age em nome de uma IA, então aplique o cuidado que teria com qualquer programa com acesso à sua máquina. O guia de [uso seguro de IA](@guide:safety) aprofunda. O essencial: privilégio mínimo (uma pasta, não o disco todo), somente leitura primeiro, aprovação manual ligada até você confiar, servidores de terceiros só de fontes conhecidas e depois de ler o código, e segredos fora do código e do prompt.

Antes de acrescentar uma segunda ferramenta, faça esta checagem de ameaças:

1. Alguma ferramenta lê texto não confiável e também escreve ou envia algo? Separe-as. Textos de páginas, arquivos e e-mails podem trazer instruções dirigidas ao modelo (*prompt injection*).
2. Todo argumento é validado e limitado? Uma ferramenta que aceita "qualquer caminho de arquivo" é um risco.
3. A saída pode conter instruções? Trate a saída como dado.
4. A aprovação continua ligada para tudo o que muda estado?

| Necessidade | Melhor escolha |
| --- | --- |
| Um arquivo ou script local, só para você | Um servidor stdio pequeno como este |
| Integração com aplicativo comum | Um servidor existente em que você confia, depois de ler o código |
| Tarefas agendadas e com regras fixas | Um fluxo fixo de automação, sem modelo decidindo |

**Local (stdio) ou remoto (HTTP)?** Local é o ponto de partida: nada sai da sua máquina, não há autenticação a montar e a aprovação acontece no aplicativo. Remoto faz sentido quando várias pessoas ou aplicativos precisam do mesmo servidor, mas aí você assume autenticação, controle de acesso, registro de uso e a exposição de uma porta.

Próximos passos (a [visão geral do Claude Code](https://code.claude.com/docs/en/overview) lista o MCP entre as formas de estendê-lo): adicione uma segunda função, exponha um *resource* de leitura e escreva testes. Para entender como [agentes](@guide:agents) encadeiam ferramentas e como o [RAG](@guide:rag) pode usar um servidor como ponte para buscar dados, leia os guias. Escrever boas descrições se parece com escrever bons pedidos: veja [como escrever melhores prompts](@guide:prompts). E, para praticar com assistentes sem gastar, há o roteiro de [ferramentas de IA grátis](@guide:free-workflow).

**Quando este conselho NÃO se aplica.** Se você só quer usar servidores prontos, não precisa escrever um: instale de fonte confiável, leia o que ele pode acessar e dê o mínimo de permissão. E um servidor stdio no seu notebook é um ambiente de aprendizado; para integrações que mexem em dados de clientes, dinheiro ou produção, peça revisão de segurança a quem opera esses sistemas.

Antes de dar um novo poder a qualquer assistente, baixe o [checklist de agentes de IA](@res:agents): ele ajuda a decidir o que o agente pode fazer, o que exige aprovação e o que fica fora dos limites.

## Principais pontos

- Um servidor MCP expõe ferramentas, dados ou modelos de prompt a um aplicativo de IA, de forma padronizada, por meio de um cliente.
- Comece com uma ferramenta somente leitura e conexão local stdio.
- Em servidores stdio, nunca escreva na saída padrão: use logs.
- Nomes e descrições claros são o que permite ao modelo usar bem a sua ferramenta.
- Teste com o Inspector antes de conectar ao assistente e siga o guia oficial para o código atual.
- Mantenha privilégio mínimo, aprovação manual ligada e trate toda entrada como não confiável.

## FAQ

### Preciso saber programar para criar um servidor MCP?

Para criar o seu próprio, sim: o exemplo usa Python e exige noções básicas da linguagem. Para apenas usar servidores prontos, muitos aplicativos permitem adicioná-los pelas configurações, sem código. Em ambos os casos, leia antes o que o servidor pode acessar.

### Qual linguagem devo usar para criar um servidor MCP?

A documentação oficial traz guias para várias linguagens, incluindo Python e TypeScript. Escolha a que você já conhece, porque o protocolo é o mesmo.

### Qual a diferença entre uma ferramenta, um resource e um prompt no MCP?

Ferramentas são ações que o modelo pode pedir para executar, resources são dados que o aplicativo pode ler como contexto e prompts são modelos reutilizáveis que o usuário escolhe. Um servidor pode oferecer um, dois ou os três tipos.

### Um servidor MCP local é seguro?

Não automaticamente. Ele roda com as permissões da sua conta e alcança o que ela alcança. A segurança depende de quem escreveu o código, do que ele acessa e das suas configurações, por isso aplique privilégio mínimo.

### Posso usar o mesmo servidor em mais de um aplicativo?

Em princípio sim, porque o MCP é um padrão aberto, mas cada aplicativo suporta partes diferentes do protocolo e se configura de um jeito. Confira a documentação do aplicativo que você usa.
