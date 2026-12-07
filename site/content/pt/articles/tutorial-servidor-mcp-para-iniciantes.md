---
id: mcp-server-tutorial
title: Tutorial de servidor MCP para iniciantes: 1ª ferramenta
description: Tutorial de servidor MCP para iniciantes: crie uma ferramenta pequena e segura, conecte a um app de IA, veja a chamada e aprenda o básico de segurança.
date: 2026-12-14
publish_at: 2026-12-14T14:00
order: 106
category: agents-tools
tags: MCP|Agentes|Iniciantes
tagkeys: mcp|agents|beginners
flow: Escolher uma ferramenta minúscula>Criar o servidor>Conectar a um host>Testar com aprovações>Apertar as permissões
glance: Primeiro objetivo=Uma ferramenta somente leitura|Transporte=stdio para uso local|Hábito essencial=Manter as aprovações ligadas
anchors: tutorial de servidor MCP|servidor MCP|criar um servidor MCP|ferramenta MCP|MCP para iniciantes
sources: MCP architecture overview|https://modelcontextprotocol.io/docs/learn/architecture;;Build an MCP server|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code overview|https://code.claude.com/docs/en/overview;;MCP documentation home|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: Intermediário
value: Um servidor MCP em Python, executável e somente leitura, com configuração do host e uma checklist de ameaças, pensado para uma primeira ferramenta que não pode causar dano.
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
---

Dá para criar um servidor MCP funcional em menos de uma hora sem dar à IA nada perigoso para mexer? Dá, se a primeira ferramenta for somente leitura. Este **tutorial de servidor MCP para iniciantes** guia você por uma pequena ferramenta em Python, `list_tasks`, que lê um arquivo de texto, e depois a conecta a um app de IA e mostra o assistente chamando-a. O MCP, o Model Context Protocol, é um padrão aberto para conectar aplicativos de IA a ferramentas e dados externos, e a [visão geral da arquitetura](https://modelcontextprotocol.io/docs/learn/architecture) oficial o divide em hosts, clientes e servidores. Para ver o contexto antes, leia nossa introdução sobre [o que é MCP](@guide:mcp).

## O que você vai construir

Um servidor pode oferecer três primitivos: **ferramentas** (funções que o modelo pode chamar), **recursos** (dados para leitura) e **prompts** (modelos reutilizáveis). Você vai criar uma ferramenta, `list_tasks`, que lê um arquivo de texto curto com tarefas. Nada ali pode apagar, enviar ou alterar coisa alguma. Os três participantes:

```text
 [ Host: Claude Desktop / IDE ]
        |  contains
 [ Client ] ---- one connection ---- [ Server: your tasks_server.py ]
                                              |
                                        tasks.txt (read-only)
```

Pré-requisitos: Python 3.10 ou mais recente e o SDK de MCP para Python, como descrito no guia oficial [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server). Os nomes no SDK mudam entre versões, então siga esse guia para os comandos atuais. Adaptamos o código abaixo do quickstart em Python do guia, mas não o testamos em todas as versões do SDK.

Usamos **stdio**, um processo local iniciado pelo host. Ele não tem exposição à rede nem login para projetar. O outro transporte, Streamable HTTP, serve para servidores remotos e exige autenticação de verdade (a documentação recomenda OAuth para tokens), então deixe para depois.

## Marco 1: criar o arquivo de tarefas

Crie uma pasta e um arquivo `tasks.txt` com três ou quatro linhas, por exemplo “Enviar relatório - ter” e “Marcar dentista - qui”.

Resultado esperado: `cat tasks.txt` mostra as suas linhas. Anote o caminho absoluto do arquivo.

## Marco 2: escrever o servidor

Salve isto como `tasks_server.py`, trocando o caminho de exemplo:

```python
# tasks_server.py - one read-only tool. Replace the placeholder path.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # stderr only: never print() in a stdio server
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # placeholder

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Por que ele foi montado assim: o caminho é fixo no código, então o modelo não consegue desviá-lo para outro arquivo. O argumento tem limites, os erros são legíveis e a docstring diz quando usar a ferramenta. O modelo escolhe ferramentas pelo nome e pela descrição, então um texto vago leva a chamadas erradas. Um servidor stdio conversa pela entrada e saída padrão, então nunca use `print()`; grave logs no erro padrão, ou as mensagens do protocolo podem ser corrompidas.

Resultado esperado: ao rodar o arquivo num terminal, ele espera em silêncio por entrada, sem erro. Pare com Ctrl+C.

## Marcos 3 e 4: testar e depois conectar

### Marco 3: testar sem um modelo de IA

O projeto MCP lista um Inspector entre as ferramentas de desenvolvimento, que mostra a lista de ferramentas e deixa você testar uma chamada sem nenhum modelo envolvido. Siga o guia de construção para o comando atual.

Resultado esperado: você vê uma ferramenta, `list_tasks`, com a descrição e o argumento `max_lines`, e a chamada devolve as linhas das suas tarefas.

### Marco 4: registrar em um host

Em um host como o Claude Desktop, a configuração usa uma entrada `mcpServers` com um comando e argumentos (os caminhos são exemplos; o local do arquivo muda conforme o host, então consulte a documentação dele):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

Reinicie o host por completo.

Resultado esperado: o host mostra uma nova ferramenta ou conector chamado “tasks”.

## Marco 5: fazer uma pergunta que exige a ferramenta

Pergunte: “O que vence esta semana?” O host deve mostrar um pedido de aprovação para `list_tasks`. Esse é o desenho: ferramentas são funções que o modelo pode chamar com a aprovação do usuário. Aprove.

Resultado esperado: a resposta contém as suas próprias linhas de tarefas. O que aconteceu por baixo: o cliente descobriu a lista de ferramentas, o host entregou ao modelo os nomes, as descrições e os esquemas, o modelo gerou uma chamada, o host a enviou ao seu servidor e o modelo usou o resultado. A saída da ferramenta também consome a [janela de contexto](@guide:context), então devolva só o necessário.

## Não funcionou: causas em ordem

| Sintoma | Causa mais provável | Verificação |
| --- | --- | --- |
| A ferramenta nunca aparece | Host não reiniciado por completo, comando de início errado ou o servidor travou | Rode o comando manualmente e leia a mensagem de erro |
| A ferramenta aparece, mas nunca é chamada | Descrição vaga | Diga quando usá-la e acrescente um exemplo de entrada |
| Erros estranhos de protocolo | Algo imprime na saída padrão | Procure por `print(`; grave logs em stderr |
| Resultado pouco útil | Saída longa demais ou sem rótulos | Devolva texto curto e bem rotulado |
| Quebrou após uma atualização | O MCP e os SDKs evoluem | Releia a documentação da sua versão |

## Para se aprofundar: segurança e quando ir além

Um servidor é código que age em nome de uma IA, então aplique o cuidado que você teria com qualquer programa com acesso aos seus arquivos. Nossos guias sobre [uso seguro de IA](@guide:safety) e [agentes de IA](@guide:agents) aprofundam o tema. O essencial: privilégio mínimo (uma pasta, não o disco todo), somente leitura primeiro, aprovações ligadas até você confiar, rodar só servidores de fontes que você conhece depois de ler o código, e guardar segredos em variáveis de ambiente.

Antes de acrescentar uma segunda ferramenta, faça esta checagem de ameaças:

1. Alguma ferramenta lê texto não confiável e também escreve ou envia algo? Separe as duas. Texto em arquivos ou e-mails pode trazer instruções dirigidas ao modelo (prompt injection).
2. Todo argumento é validado e limitado?
3. A saída poderia conter instruções? Trate a saída da ferramenta como dado.
4. As aprovações continuam ligadas para tudo que muda estado?

| Necessidade | Melhor escolha |
| --- | --- |
| Um arquivo ou script local só para você | Um pequeno servidor stdio como este |
| Integração padrão com um app | Um servidor existente em que você confia, depois de ler o código |
| Tarefas agendadas, baseadas em regras | Um workflow fixo, como no nosso tutorial de n8n |

Próximos passos: acrescente uma segunda ferramenta, exponha um arquivo como recurso ou escreva um modelo de prompt. A [visão geral do Claude Code](https://code.claude.com/docs/en/overview) lista o MCP entre as formas de estendê-lo, e a [página inicial da documentação do MCP](https://modelcontextprotocol.io) leva ao restante. Para ferramentas gratuitas com que praticar, veja as [melhores ferramentas de IA grátis](@guide:best-free-ai-tools).

**Quando isto não se aplica:** se você só quer usar servidores prontos, não precisa escrever um. E um servidor stdio no seu notebook é um ambiente de aprendizado; um servidor remoto compartilhado exige autenticação, logs e revisão muito além desta checklist.

Antes de dar a qualquer assistente um novo poder, leia a [checklist de agentes de IA](@res:agents), que ajuda a decidir o que um agente pode fazer, o que precisa de aprovação e o que deve ficar fora dos limites.

## Principais pontos

- Um servidor MCP é um programa pequeno que expõe ferramentas, recursos ou prompts a um app de IA por meio de um cliente.
- Comece com uma ferramenta somente leitura e uma conexão local via stdio.
- Nomes e descrições claros de ferramentas são o que permite ao modelo usá-las corretamente.
- Teste com uma ferramenta de desenvolvimento antes de envolver um assistente e siga o guia oficial para o código atual.
- Use privilégio mínimo, mantenha as aprovações ligadas e trate toda entrada como não confiável.

## Perguntas frequentes

### O que é um servidor MCP?

É um programa que disponibiliza ferramentas, dados ou modelos de prompt a aplicativos de IA por meio do Model Context Protocol. O app de IA se conecta por um cliente, descobre o que o servidor oferece e pode chamá-lo quando for relevante.

### Preciso programar para criar um servidor MCP?

Sim, criar o seu próprio servidor exige programação. Usar servidores prontos pode exigir só configuração nas definições de um app. Qualquer que seja a escolha, leia antes o que o servidor pode acessar.

### Qual a diferença entre um servidor MCP local e um remoto?

Um servidor local roda na sua própria máquina, em geral pelo transporte stdio. Um servidor remoto roda numa rede e é acessado por Streamable HTTP, normalmente com autenticação. Nenhum dos dois é automaticamente mais seguro, então avalie cada um por quem o opera e pelo que ele alcança.

### Quais apps de IA podem usar servidores MCP?

O MCP é um padrão aberto, e vários hosts, entre eles o Claude Desktop e o Claude Code, são citados na documentação oficial. O suporte varia por app e versão, então confira a documentação do seu app.

### É seguro conectar um servidor MCP ao meu assistente?

Pode ser, se você limitar o acesso, usar servidores de fontes em que confia e manter as aprovações ligadas. O risco vem do que o servidor pode fazer e do conteúdo que o modelo lê, não só do protocolo.
