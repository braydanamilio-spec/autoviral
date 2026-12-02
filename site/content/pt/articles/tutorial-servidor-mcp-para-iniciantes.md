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
---

O Rafael já tinha ouvido a palavra "MCP" em três reuniões e não queria mais só concordar com a cabeça. Então decidiu fazer a coisa mais simples possível: dar ao assistente de IA **uma única ferramenta**, pequena e inofensiva, e ver com os próprios olhos o assistente decidir usá-la. Uma tarde depois, ele digitou "que horas são em Lisboa?" e a IA chamou a função que ele mesmo havia escrito. Foi aí que o conceito "caiu".

Este **tutorial de servidor MCP para iniciantes** segue o mesmo caminho. Você vai entender o que é um servidor MCP, montar um exemplo mínimo em Python, testá-lo, conectá-lo a um aplicativo compatível e adotar os cuidados de segurança que evitam dor de cabeça. Se ainda não sabe o que é o protocolo, comece pelo nosso guia [o que é MCP](@guide:mcp) e volte aqui.

## O que é um servidor MCP, em uma frase

Um servidor MCP (veja também o [site oficial do protocolo](https://modelcontextprotocol.io/)) é um pequeno programa que **expõe capacidades** (ferramentas, dados ou modelos de prompt) para que um aplicativo de IA possa usá-las de forma padronizada. A [documentação oficial](https://modelcontextprotocol.io/docs/develop/build-server) descreve três tipos de capacidade: *resources* (dados que podem ser lidos), *tools* (funções que o modelo pode chamar, com aprovação do usuário) e *prompts* (modelos prontos). Neste tutorial, o foco são as **tools**.

Pense assim: o aplicativo de IA é o cliente, seu programa é o servidor e a ferramenta é uma função comum, como "somar dois números" ou "ler um arquivo de notas". O modelo lê a descrição da função, decide quando ela é útil e pede ao aplicativo para executá-la. Esse mecanismo é uma das bases dos [agentes de IA](@guide:agents).

## Antes de começar: escolha uma ferramenta pequena e segura

A melhor primeira ferramenta é aquela que **não pode causar estrago**. Algumas ideias:

- Devolver a data e a hora de um fuso horário.
- Converter unidades (quilômetros em milhas, por exemplo).
- Contar palavras de um texto que você passa como argumento.
- Ler, em modo somente leitura, um arquivo de notas de uma pasta de testes.

Evite, no começo, qualquer coisa que apague arquivos, envie mensagens, faça compras ou acesse dados de clientes. Você pode chegar lá depois, com mais cuidado.

## O que você precisa

- Python instalado e familiaridade básica com a linguagem (o [SDK oficial para Python](https://github.com/modelcontextprotocol/python-sdk) é o que o tutorial usa).
- O gerenciador de pacotes **uv**, que o tutorial oficial usa para criar o projeto, ou outro gerenciador de sua preferência.
- Um aplicativo de IA que aceite servidores MCP locais, como o Claude Desktop, que a documentação oficial usa de exemplo.
- Cerca de uma hora e paciência para ler mensagens de erro.

Os comandos e nomes de pacotes mudam com o tempo. Por isso, confira sempre a página oficial antes de copiar qualquer coisa.

## Passo a passo: seu primeiro servidor

O tutorial oficial constrói um servidor de previsão do tempo. Vamos seguir a mesma estrutura, mas com uma ferramenta ainda mais simples.

1. **Crie o projeto.** Em uma pasta nova, inicialize o projeto com o uv (`uv init`) e adicione o pacote do MCP para Python com suporte à linha de comando (`uv add "mcp[cli]"`), conforme o guia oficial.
2. **Crie o arquivo do servidor.** Por exemplo, `servidor.py`. Importe a classe `FastMCP` do SDK e crie uma instância com o nome do seu servidor.
3. **Escreva a função.** Uma função Python com tipos nos argumentos e uma descrição clara, em forma de *docstring*. O modelo usa essa descrição para saber quando chamar a ferramenta.
4. **Registre a função como ferramenta.** Coloque o decorador `@mcp.tool()` acima da função.
5. **Inicie o servidor.** No final do arquivo, chame `mcp.run(transport="stdio")`. Com esse transporte, o aplicativo de IA inicia o programa e conversa com ele pela entrada e saída padrão.

### A regra que mais pega iniciante

Em servidores que usam **stdio**, nunca escreva na saída padrão. A documentação oficial é clara: usar `print()` em um servidor desse tipo corrompe as mensagens JSON-RPC e quebra o servidor. Para depurar, use um sistema de logs que escreva em arquivo ou na saída de erro. Se o servidor "não aparece" no aplicativo, comece procurando um `print()` esquecido.

### Escreva boas descrições

Uma ferramenta bem descrita vale mais do que uma ferramenta esperta. Diga o que ela faz, quais argumentos recebe, em que formato e o que devolve. Se a descrição for vaga, o modelo vai chamar a ferramenta na hora errada ou deixar de chamá-la. Isso se parece muito com escrever bons pedidos: veja nossas dicas para [escrever melhores prompts](@guide:prompts).

## Testando antes de conectar

Não conecte um servidor ao assistente sem testá-lo. O ecossistema do MCP oferece o **MCP Inspector**, uma ferramenta de depuração que a documentação oficial menciona para listar e chamar as ferramentas de um servidor. Teste três coisas:

- A ferramenta aparece na lista com o nome e a descrição certos?
- Com argumentos válidos, o resultado é o esperado?
- Com argumentos inválidos, o erro é claro e não derruba o servidor?

Só depois siga para a conexão.

## Conectando ao aplicativo de IA

No Claude Desktop, a configuração fica em um arquivo chamado `claude_desktop_config.json`. Segundo a documentação oficial, no macOS ele fica em `~/Library/Application Support/Claude/`, e no Windows, na pasta `AppData\Claude`; se o arquivo não existir, você pode criá-lo. Nele, você declara o nome do servidor, o comando para iniciá-lo e os argumentos, usando o **caminho absoluto** da pasta do projeto. Depois, reinicie o aplicativo.

Outros aplicativos têm suas próprias telas e arquivos de configuração. Se usa uma ferramenta de programação como o [Claude Code](@guide:claude-code), a adição de servidores segue outro caminho, descrito na documentação dela.

## Vendo a IA usar a ferramenta

Com tudo conectado, faça um pedido que exija a ferramenta, como "quantas palavras tem este parágrafo?" ou "que horas são em Lisboa agora?". Normalmente o aplicativo mostra um pedido de permissão antes de executar a chamada. Leia o que ele quer executar e aprove. É também uma boa hora de observar os argumentos que o modelo escolheu e comparar o resultado com a sua expectativa.

## Segurança desde o primeiro dia

Mesmo um servidor de brinquedo merece bons hábitos, porque eles viram reflexo quando o servidor ficar mais poderoso:

- **Privilégio mínimo.** Dê só o acesso necessário. Se a ferramenta lê arquivos, limite a uma pasta específica.
- **Somente leitura primeiro.** Ferramentas que alteram coisas só entram depois de muito teste.
- **Aprovação manual ligada.** Não desative a confirmação antes de entender tudo o que o servidor faz.
- **Cuidado com conteúdo não confiável.** Textos de páginas, e-mails e documentos podem conter instruções escondidas (*prompt injection*). Não misture esse tipo de conteúdo com ferramentas poderosas.
- **Sem segredos no código.** Chaves e tokens não devem ficar no arquivo nem no prompt.
- **Instale servidores de terceiros com desconfiança.** Um servidor é código executando na sua máquina.

Veja mais no nosso guia de [uso seguro de IA](@guide:safety).

## Problemas comuns

| Sintoma | Causa provável | O que tentar |
| --- | --- | --- |
| Servidor não aparece no aplicativo | Caminho relativo ou JSON de configuração com erro | Usar caminho absoluto e validar o JSON |
| Servidor conecta e cai logo | Uso de `print()` com stdio | Trocar por logs em arquivo ou saída de erro |
| IA não chama a ferramenta | Descrição vaga | Reescrever a descrição e os nomes dos argumentos |
| Erro ao iniciar | Dependências ou versão do Python | Reinstalar no ambiente do projeto e conferir a documentação |

## Para onde ir depois

Quando a primeira ferramenta funcionar, avance aos poucos: adicione uma segunda função, exponha um *resource* de leitura e escreva testes. Quando quiser algo mais ambicioso, estude como [agentes de IA](@guide:agents) encadeiam várias ferramentas e como o [RAG](@guide:rag) pode usar um servidor como ponte para buscar dados.

## Para ir mais fundo: o servidor completo e as decisões que importam

Aqui está o servidor inteiro, pequeno e somente leitura. Ele só consulta o relógio do sistema e nunca toca em arquivos ou na rede. A lógica da função foi testada por nós; o decorador e a execução seguem o guia oficial.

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

Configuração no Claude Desktop (troque `/CAMINHO/ABSOLUTO/` pela pasta do projeto; se o aplicativo não achar o `uv`, coloque o caminho completo dele, que você descobre com `which uv`):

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

**Local (stdio) ou remoto (HTTP)?** Local é o ponto de partida: nada sai da sua máquina, não há autenticação para montar e a aprovação acontece no aplicativo. Remoto faz sentido quando várias pessoas ou aplicativos precisam do mesmo servidor, mas aí você assume autenticação, controle de acesso, registro de uso e a exposição de uma porta. Se não sabe qual escolher, fique no local.

**Armadilhas reais:**

- **Aplicativo gráfico não herda o seu PATH do terminal.** Sintoma típico: o servidor roda no terminal, mas não aparece no aplicativo. Use o caminho completo do executável.
- **Descrição ruim = ferramenta ignorada.** A docstring vira a descrição que o modelo lê, e ela ocupa espaço no contexto a cada conversa. Seja curta e precisa; muitas ferramentas com textos longos custam [contexto](@guide:context).
- **Argumento livre demais.** Uma ferramenta que aceita "qualquer caminho de arquivo" é um risco. Valide e restrinja os valores.
- **Erro que derruba o servidor.** Capture exceções e devolva uma mensagem clara, como no exemplo.
- **Versões.** O SDK e o protocolo evoluem; se algo do tutorial não funcionar, a documentação oficial é a referência.

**Quando este conselho NÃO se aplica.** Se você só quer usar servidores prontos, não precisa escrever código: instale um de fonte confiável, leia o que ele pode acessar e dê o mínimo de permissão. E, para integrações que mexem em dados de clientes, em dinheiro ou em produção, um servidor de brinquedo não ensina o bastante: peça revisão de segurança a quem opera esses sistemas.

Para planejar seu primeiro agente com ferramentas, de forma organizada, baixe o [checklist de agentes de IA](@res:agents) e use-o antes de ampliar as permissões do seu servidor.

## Principais pontos

- Um servidor MCP expõe ferramentas, dados e modelos de prompt para aplicativos de IA de maneira padronizada.
- Comece com uma ferramenta pequena, somente leitura e sem efeitos colaterais.
- Em servidores stdio, nunca escreva na saída padrão: use logs.
- Teste com o Inspector antes de conectar ao assistente.
- Mantenha privilégio mínimo e aprovação manual ligada.

## FAQ

### Preciso saber programar para criar um servidor MCP?

Para criar o seu próprio, sim: o exemplo do tutorial usa Python e exige noções básicas da linguagem. Para apenas usar servidores prontos, muitos aplicativos permitem adicioná-los pelas configurações, sem escrever código.

### Qual linguagem devo usar para criar um servidor MCP?

A documentação oficial traz guias para várias linguagens, incluindo Python e TypeScript, entre outras. Escolha a que você já conhece, porque o protocolo é o mesmo.

### Qual a diferença entre uma ferramenta, um resource e um prompt no MCP?

Ferramentas são ações que o modelo pode pedir para executar, resources são dados que o aplicativo pode ler como contexto e prompts são modelos reutilizáveis que o usuário escolhe. Um mesmo servidor pode oferecer um, dois ou os três tipos.

### Um servidor MCP local é seguro?

Não automaticamente. Ele roda com as permissões da sua conta e pode alcançar o que ela alcança. A segurança depende de quem escreveu o código, do que ele acessa e das suas configurações, por isso vale aplicar privilégio mínimo.

### Posso usar o mesmo servidor em mais de um aplicativo?

Em princípio sim, porque o MCP é um padrão aberto, mas cada aplicativo suporta partes diferentes do protocolo e tem seu próprio jeito de configurar. Confira a documentação do aplicativo que você usa.
