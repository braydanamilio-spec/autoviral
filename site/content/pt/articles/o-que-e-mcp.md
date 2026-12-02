---
id: mcp
title: O que é MCP (Model Context Protocol)? Guia para iniciantes
description: O que é MCP: um padrão aberto para conectar apps de IA a ferramentas e dados. Veja clientes, servidores, tools, resources, prompts e segurança.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: A copy-paste minimal MCP server, a threat-to-mitigation table based on the spec's own security principles and a pre-install checklist for third-party servers.
verified: 2026-12-02
sources: Apresentando o Model Context Protocol (Anthropic, 25 nov 2024)|https://www.anthropic.com/news/model-context-protocol;;Especificação do MCP|https://modelcontextprotocol.io/specification/latest;;Crie um servidor MCP (quickstart oficial)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 para aplicações com LLM|https://genai.owasp.org/llm-top-10/
seo_title: O que é MCP em IA? Guia do Model Context Protocol
---

Se você acompanha as notícias de IA, já deve ter visto a sigla **MCP** ao lado de palavras como "conectores", "integrações" e "agentes". MCP significa **Model Context Protocol** (protocolo de contexto de modelo). É um padrão aberto que a Anthropic [anunciou em 25 de novembro de 2024](https://www.anthropic.com/news/model-context-protocol) para dar aos aplicativos de IA uma forma comum de se conectar a ferramentas e dados. Desde então, muitas outras empresas e projetos de código aberto passaram a oferecer suporte a ele.

Este guia responde à pergunta "o que é MCP" sem jargão: que problema ele resolve, como as peças se encaixam, os três conceitos principais, a diferença entre servidores locais e remotos e os hábitos de segurança de que você precisa antes de conectar qualquer coisa.

## O que é MCP e que problema ele resolve

Um modelo de linguagem, sozinho, só trabalha com o texto que você entrega. Para ser útil no trabalho real, ele muitas vezes precisa alcançar o que está fora: ler um arquivo, consultar um banco de dados, verificar uma agenda, criar um chamado. Antes de existir um padrão comum, cada aplicativo de IA precisava de uma integração própria para cada ferramenta. Com cinco aplicativos e dez ferramentas, isso poderia significar até cinquenta conexões separadas para construir e manter.

O MCP oferece um "formato de plugue" comum. Uma ferramenta é empacotada uma única vez como um **servidor** MCP, e qualquer aplicativo de IA que fale MCP pode usá-la. A [especificação](https://modelcontextprotocol.io/specification/latest) descreve mensagens em JSON-RPC 2.0 entre hosts, clientes e servidores, e se inspirou no Language Server Protocol. Uma analogia popular é a da porta universal: em vez de um cabo diferente para cada aparelho, você usa um único conector padrão.

## A arquitetura básica

O MCP tem três papéis:

- **Aplicativo host ou cliente**: o aplicativo de IA que você usa, como um assistente de chat, uma ferramenta de programação ou um framework de agentes. Ele contém um **cliente** MCP que conversa com os servidores.
- **Servidor**: um pequeno programa que expõe capacidades de alguma ferramenta ou fonte de dados, como um sistema de arquivos, um banco de dados, uma agenda ou um gerenciador de projetos.
- **O modelo**: ele decide, com base no seu pedido, se vai usar o que os servidores oferecem.

O fluxo é este:

1. Você conecta (configura) um servidor no seu aplicativo de IA.
2. O aplicativo pergunta ao servidor o que ele oferece.
3. Quando você faz um pedido, o modelo pode escolher chamar uma capacidade.
4. O aplicativo envia essa chamada ao servidor e devolve o resultado ao modelo.
5. O modelo usa o resultado para responder a você.

Muitos aplicativos pedem que você aprove uma chamada antes de ela ser executada. Mantenha essa etapa de aprovação ligada até entender por completo o que um servidor faz.

## Os três conceitos centrais

Os servidores MCP podem oferecer três tipos de coisa:

| Conceito | O que é | Exemplo simples |
| --- | --- | --- |
| **Tools** (ferramentas) | Ações que o modelo pode pedir para executar | "Criar um evento na agenda", "rodar uma consulta no banco de dados" |
| **Resources** (recursos) | Dados que o aplicativo pode ler como contexto | Um arquivo, um documento, um registro do banco de dados |
| **Prompts** | Modelos de prompt reutilizáveis que o usuário pode escolher | "Resumir este relatório em um formato padrão" |

Uma regra prática: **tools fazem coisas, resources fornecem informação, prompts fornecem pontos de partida.** Um mesmo servidor pode oferecer só um deles ou os três. Nem todo aplicativo de IA oferece suporte a todos os conceitos, então consulte a documentação do aplicativo que você usa. Se quiser construir um, existe um tutorial de servidor MCP para iniciantes aqui no site.

## Servidores locais versus remotos

Os servidores podem rodar em dois lugares:

- **Servidores locais** rodam no seu próprio computador, muitas vezes iniciados pelo seu aplicativo de IA. São práticos para trabalhar com os seus arquivos ou ferramentas locais. Eles podem ter acesso a tudo o que a sua conta de usuário alcança, então tenha cuidado com o que lhes é permitido tocar.
- **Servidores remotos** rodam na internet, em geral operados por um provedor de serviço. Você se conecta pela rede, muitas vezes com uma tela de login ou de permissão. São convenientes para serviços online, mas você está confiando seus pedidos e dados a esse provedor.

Nenhum dos dois é automaticamente mais seguro. A pergunta certa é: quem escreveu este servidor, a que ele tem acesso e o que faz com os meus dados?

## O que dá para fazer com o MCP?

Alguns exemplos do dia a dia do que um assistente com MCP poderia fazer, dependendo dos servidores que você conectar:

- ler e resumir arquivos de uma pasta escolhida
- consultar informações em um site de documentação
- consultar um banco de dados em modo somente leitura
- criar ou atualizar tarefas em uma ferramenta de projetos
- ajudar um assistente de programação a inspecionar um repositório

O MCP é uma das formas pelas quais um [agente de IA](@guide:agents) ganha mãos e olhos. Ferramentas como o [Claude Code](@guide:claude-code) podem usar servidores MCP para ampliar o que conseguem fazer. Ele também complementa o [RAG](@guide:rag): um servidor pode ser a ponte pela qual um assistente recupera dados relevantes.

## Segurança: a parte que você não pode pular

Dar a uma IA acesso a ferramentas é dar a ela o poder de agir, então aplique o mesmo cuidado que teria com qualquer software que acessa as suas contas (o nosso guia de [como usar IA com segurança](@guide:safety) reúne os hábitos gerais).

### Use o princípio do menor privilégio

Dê a cada servidor o menor acesso de que ele precisa. Prefira acesso somente leitura quando possível. Limite um servidor de arquivos a uma pasta, não ao disco inteiro. Use contas ou tokens com permissões restritas e evite conectar uma conta principal de administrador.

### Confie apenas em servidores em que você confia

Um servidor é um código que pode rodar na sua máquina ou lidar com os seus dados. Instale servidores apenas de origens que você reconhece, leia as permissões que eles pedem e consulte a documentação atual do projeto. Desconfie de pacotes desconhecidos com nome chamativo.

### Cuidado com a injeção de prompt

O texto que o modelo lê pode conter instruções escondidas, por exemplo em uma página da web, em um e-mail ou em um documento. Isso se chama **injeção de prompt** (*prompt injection*). Se um assistente lê conteúdo não confiável e também tem ferramentas poderosas, um atacante pode tentar enganá-lo para que as use de forma indevida. Reduza o risco:

- mantendo ligados os pedidos de aprovação para ações sensíveis
- não combinando conteúdo não confiável com acesso a dados privados e com a capacidade de enviá-los para fora
- revisando o que o assistente pretende fazer antes de permitir

### Proteja os segredos

Mantenha chaves e tokens fora de prompts e documentos compartilhados. Use as opções seguras de configuração que o aplicativo ou o servidor oferece e revogue os acessos que você não usa mais.

### Mantenha tudo organizado

Desative os servidores que você não está usando, revise de vez em quando a lista de conexões e confira na documentação atual do provedor se há atualizações e avisos de segurança.

## Um jeito seguro de começar

1. Escolha um caso de uso de baixo risco, como ler uma pasta de anotações sem dados sensíveis.
2. Escolha um servidor de uma origem que você reconheça e leia a documentação dele.
3. Conceda acesso somente leitura e bem restrito.
4. Mantenha a aprovação manual ligada.
5. Teste com dados inofensivos e observe o que o assistente pede para fazer.
6. Amplie aos poucos, só se você se sentir à vontade.

## Para ir mais fundo: um servidor mínimo, o modelo de ameaças e um checklist

O MCP é o encanamento, e os [agentes de IA](@guide:agents) são quem o usa. Aqui está a forma mais curta que ainda é útil.

### Um servidor mínimo (Python, stdio)

O [quickstart oficial](https://modelcontextprotocol.io/docs/develop/build-server) instala o `mcp[cli]` com o `uv`, exige Python 3.10 ou superior e manda usar o SDK Python 2.0.0 ou superior. Os nomes das classes do SDK mudaram entre versões, então **confira a documentação atual** antes de copiar.

```python
# Esboço baseado no quickstart oficial. Os nomes entre aspas são fictícios.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # nome do servidor mostrado ao cliente

@mcp.tool()
async def word_count(text: str) -> str:
    """Conta as palavras de um texto."""   # o modelo lê esta descrição
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # servidor local iniciado pelo app de IA
```

O quickstart avisa que um servidor stdio nunca deve escrever na saída padrão (ou seja, nada de `print()`), porque isso corrompe as mensagens JSON-RPC. Registre logs em stderr.

### Ameaças e mitigações

Os [princípios de segurança](https://modelcontextprotocol.io/specification/latest) da especificação dizem que o usuário precisa consentir antes de dados serem compartilhados ou de qualquer ferramenta ser chamada, que as tools representam execução arbitrária de código e que as descrições das tools devem ser tratadas como não confiáveis, a menos que o servidor seja confiável. O protocolo não consegue impor isso sozinho, então o host e você precisam fazê-lo.

| Risco | Exemplo | Mitigação |
| --- | --- | --- |
| Escopo amplo demais | Servidor de arquivos apontado para o disco inteiro | Uma pasta, somente leitura |
| Texto de tool não confiável | Uma descrição ou um resultado com instruções escondidas | Só fontes confiáveis, aprovações ligadas |
| Injeção de prompt por conteúdo | Uma página da web que o assistente lê | Não combine entrada não confiável, dados privados e tools que enviam para fora |
| Autonomia excessiva | Uma tool que pode apagar ou pagar | Separe tools de leitura e de escrita, exija confirmação |
| Segredos vazados | Token em um arquivo de configuração compartilhado | Variáveis de ambiente, tokens restritos e de curta duração |

Esses riscos correspondem a itens como Prompt Injection e Excessive Agency no [OWASP Top 10 para aplicações com LLM](https://genai.owasp.org/llm-top-10/).

### Checklist antes de instalar

1. Quem mantém o servidor, e dá para ler o código-fonte?
2. Que permissões ou escopos exatos ele pede?
3. Ele roda localmente com os seus direitos de usuário, ou remotamente, com os seus dados saindo da máquina?
4. Dá para começar com uma conta descartável e acesso somente leitura?
5. Você sabe como removê-lo e revogar o token dele?

**Quando este conselho NÃO se aplica:** se você usa só os conectores embutidos de um aplicativo hospedado, com uma política gerenciada pelo administrador, boa parte disso já é tratada para você, embora a ideia do menor privilégio continue valendo. E, para uma tarefa pontual, um script simples ou uma chamada de API pode ser mais fácil do que o MCP.

## Pontos-chave

- O MCP é um padrão aberto, apresentado pela Anthropic em novembro de 2024, para conectar aplicativos de IA (clientes) a ferramentas e dados (servidores).
- Ele substitui muitas integrações sob medida por uma forma comum de conectar.
- Os servidores podem oferecer tools (ações), resources (dados) e prompts (modelos).
- Servidores locais rodam na sua máquina; os remotos rodam online. Nenhum é seguro automaticamente.
- Use o menor privilégio, confie só em servidores confiáveis, fique atento à injeção de prompt e mantenha as aprovações ligadas.

**Fontes (conferidas em 2026-12-02)**

- [Apresentando o Model Context Protocol, Anthropic, 25 nov 2024](https://www.anthropic.com/news/model-context-protocol)
- [Especificação do MCP](https://modelcontextprotocol.io/specification/latest)
- [Crie um servidor MCP, quickstart oficial](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 para aplicações com LLM](https://genai.owasp.org/llm-top-10/)

## Perguntas frequentes

### O MCP é só para o Claude?

Não. A Anthropic o criou, mas é um padrão aberto, e outros aplicativos e ferramentas de IA podem oferecer suporte a ele. Consulte a documentação de cada aplicativo para ver o que ele aceita.

### Preciso saber programar para usar o MCP?

Nem sempre. Muitos aplicativos permitem adicionar servidores prontos pelas configurações. Construir o seu próprio servidor exige, sim, conhecimento de programação.

### Qual é a diferença entre MCP e uma API?

Uma API é uma interface específica de um serviço. O MCP é um protocolo comum que permite aos aplicativos de IA descobrir e usar capacidades de muitos servidores de forma consistente, e um servidor muitas vezes encapsula uma API por baixo.

### O MCP é seguro?

O protocolo é uma forma de conectar coisas, então a segurança depende dos servidores que você escolhe, das permissões que concede e das suas configurações. Aplique o menor privilégio e mantenha as aprovações ligadas.

### O que é injeção de prompt?

É quando um texto que a IA lê, como uma página da web ou um e-mail, contém instruções que tentam fazer a IA executar algo que você não pediu. É um bom motivo para ter cuidado com ferramentas poderosas e conteúdo não confiável.
