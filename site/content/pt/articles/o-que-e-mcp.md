---
id: mcp
title: O que é MCP (Model Context Protocol)? Guia para iniciantes
description: O que é MCP: um padrão aberto para conectar apps de IA a ferramentas e dados. Veja clientes, servidores, tools, resources, prompts e segurança.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: Um servidor MCP mínimo para copiar e colar, uma tabela de ameaças e mitigações baseada nos próprios princípios de segurança da especificação e um checklist de pré-instalação para servidores de terceiros.
verified: 2026-12-02
format: explainer-deep
opening: mistake
sources: Apresentando o Model Context Protocol (Anthropic, 25 nov 2024)|https://www.anthropic.com/news/model-context-protocol;;Especificação do MCP|https://modelcontextprotocol.io/specification/latest;;Crie um servidor MCP (quickstart oficial)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 para aplicações com LLM|https://genai.owasp.org/llm-top-10/
seo_title: O que é MCP em IA? Guia do Model Context Protocol
---

O erro mais comum de quem começa com MCP é mais ou menos assim: você encontra um servidor de arquivos, aponta para a sua pasta pessoal inteira, desliga os pedidos de aprovação “para economizar cliques” e manda o assistente “arrumar tudo”. Nada no protocolo impediu isso, porque o MCP é encanamento, não um sistema de segurança. Para evitar o erro, é preciso ter uma imagem clara do que o MCP é e de onde fica cada peça. É isso que este guia monta, partindo de uma analogia e chegando aos detalhes de baixo nível.

**MCP** significa **Model Context Protocol** (protocolo de contexto de modelo). É um padrão aberto que a Anthropic [anunciou em 25 de novembro de 2024](https://www.anthropic.com/news/model-context-protocol) para dar aos aplicativos de IA uma forma comum de se conectar a ferramentas e dados. Desde então, muitas outras empresas e projetos de código aberto passaram a oferecer suporte a ele.

## Uma analogia: a tomada universal

Antes de existir um padrão compartilhado, cada aplicativo de IA precisava de uma integração sob medida para cada ferramenta. Com cinco aplicativos e dez ferramentas, isso podia significar até cinquenta conexões separadas para construir e manter. Pense em um notebook com uma entrada diferente para cada aparelho que você tem. O MCP é a porta padrão única: você encapsula uma ferramenta uma vez como servidor MCP, e qualquer aplicativo que fale MCP consegue se plugar nela. A [especificação](https://modelcontextprotocol.io/specification/latest) diz que as mensagens são JSON-RPC 2.0 e que o desenho se inspirou no Language Server Protocol.

A analogia tem um limite que vale lembrar: uma tomada só leva energia. Ela não decide se o aparelho do outro lado é confiável. O MCP também só leva dados.

## O desenho em palavras

```
  VOCÊ
   |  pede, aprova ou nega
   v
+--------------------------+        +-------------------+
| HOST (o aplicativo de IA)|        | MODELO            |
|  +--------------------+  | <----> | decide se usa     |
|  | CLIENTE MCP        |  |        | uma ferramenta    |
|  +---------+----------+  |        +-------------------+
+------------|-------------+
             |  mensagens JSON-RPC 2.0
             |  (local: stdio  |  remoto: rede)
             v
+--------------------------+
| SERVIDOR MCP             |   expõe: tools / resources / prompts
|  encapsula arquivos, um  |
|  banco de dados, agenda  |
+--------------------------+
```

O fluxo tem cinco passos. Você configura um servidor no seu aplicativo de IA. O aplicativo pergunta ao servidor o que ele oferece. Quando você faz um pedido, o modelo pode escolher chamar uma capacidade. O aplicativo envia essa chamada ao servidor e devolve o resultado ao modelo. O modelo usa o resultado para responder a você. Muitos aplicativos pedem a sua aprovação antes de uma chamada ser executada: mantenha isso ligado até entender bem o servidor.

## Dentro da caixa: as três coisas que um servidor oferece

| Conceito | O que é | Quem controla | Exemplo simples |
| --- | --- | --- | --- |
| **Tools** (ferramentas) | Ações que o modelo pode pedir para executar | O modelo propõe, você aprova | “Criar um evento na agenda”, “rodar uma consulta no banco” |
| **Resources** (recursos) | Dados que o aplicativo pode ler como contexto | O aplicativo ou o usuário seleciona | Um arquivo, um documento, um registro do banco |
| **Prompts** | Modelos de prompt reutilizáveis | O usuário escolhe um | “Resumir este relatório em um formato padrão” |

Regra prática: **tools fazem coisas, resources fornecem informação, prompts fornecem pontos de partida.** Um servidor pode oferecer um dos três ou todos, e nem todo aplicativo aceita todos os conceitos, então confira a documentação do aplicativo que você usa.

Os servidores também rodam em dois lugares. **Servidores locais** rodam no seu computador, muitas vezes iniciados pelo próprio aplicativo, e podem alcançar tudo o que a sua conta de usuário alcança. **Servidores remotos** rodam na internet, geralmente operados por um provedor, então você confia a esse provedor os seus pedidos e dados. Nenhum dos dois é automaticamente mais seguro. Pergunte: quem escreveu este servidor, a que ele tem acesso e o que faz com os meus dados? Na prática, o MCP é uma das formas de um [agente de IA](@guide:agents) ganhar mãos e olhos, ferramentas como o [Claude Code](@guide:claude-code) podem usar servidores para ampliar o que fazem, e um servidor pode ser a ponte pela qual um assistente busca dados, complementando o [RAG](@guide:rag).

## Um servidor mínimo (Python, stdio)

O [quickstart oficial](https://modelcontextprotocol.io/docs/develop/build-server) instala o `mcp[cli]` com o `uv`, exige Python 3.10 ou superior e manda usar o SDK Python 2.0.0 ou superior. Os nomes das classes do SDK já mudaram entre versões, então **confira a documentação atual** antes de copiar.

```python
# Esboço baseado no quickstart oficial. Os nomes entre aspas são exemplos.
from mcp.server import MCPServer

mcp = MCPServer("notas-demo")          # nome do servidor mostrado ao cliente

@mcp.tool()
async def contar_palavras(texto: str) -> str:
    """Conta as palavras de um texto."""   # o modelo lê esta descrição
    return str(len(texto.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # servidor local iniciado pelo app de IA
```

Dois detalhes mostram como as peças se ligam. O docstring vira a descrição da ferramenta que o modelo lê, e é por isso que a especificação trata as descrições como entrada não confiável vinda de servidores não confiáveis. E o quickstart avisa que um servidor stdio nunca deve escrever na saída padrão (ou seja, nada de `print()`), porque isso corrompe as mensagens JSON-RPC. Registre logs no stderr. Descrições e resultados de ferramentas também ocupam a [janela de contexto](@guide:context), então servidores com muita saída têm um custo além da segurança.

## Onde a analogia quebra: a segurança por dentro

Os [princípios de segurança](https://modelcontextprotocol.io/specification/latest) da especificação dizem que o usuário deve consentir antes de dados serem compartilhados ou de qualquer ferramenta ser chamada, que as ferramentas representam execução arbitrária de código e que as descrições de ferramentas devem ser tratadas como não confiáveis, a menos que o servidor seja confiável. O protocolo não consegue impor isso, então o host e você precisam impor. Os hábitos gerais estão em [como usar IA com segurança](@guide:safety).

| Risco | Exemplo | Mitigação |
| --- | --- | --- |
| Escopo amplo demais | Servidor de arquivos apontado para o disco inteiro | Uma pasta, somente leitura |
| Texto de ferramenta não confiável | Uma descrição ou resultado com instruções escondidas | Só fontes confiáveis, aprovações ligadas |
| Prompt injection via conteúdo | Uma página da web lida pelo assistente | Não combine entrada não confiável, dados privados e ferramentas que enviam para fora |
| Autonomia excessiva | Uma ferramenta que pode apagar ou pagar | Separe ferramentas de leitura e de escrita, exija confirmação |
| Segredos vazados | Token em uma configuração compartilhada | Variáveis de ambiente, tokens curtos e restritos |

**Prompt injection** é um texto que o modelo lê, em uma página da web, e-mail ou documento, e que contém instruções tentando fazê-lo executar algo que você não pediu. Esses riscos correspondem a itens como Prompt Injection e Excessive Agency no [OWASP Top 10 para aplicações com LLM](https://genai.owasp.org/llm-top-10/).

Antes de instalar um servidor de terceiros, responda a cinco perguntas: quem o mantém e dá para ler o código-fonte; que permissões ou escopos exatos ele pede; se ele roda localmente com os seus direitos de usuário ou remotamente, com os seus dados saindo da máquina; se você pode começar com uma conta descartável e acesso somente leitura; e se você sabe removê-lo e revogar o token dele. Depois comece pequeno: um caso de uso de baixo risco, como uma pasta de notas não sensíveis, acesso somente leitura, aprovação manual ligada, dados de teste inofensivos, e vá ampliando aos poucos.

**Quando isto não se aplica:** se você só usa os conectores embutidos de um aplicativo hospedado, com uma política gerenciada por um administrador, boa parte disso já é tratada por você, embora a ideia do menor privilégio continue valendo. E, para uma tarefa pontual, um script simples ou uma chamada de API pode ser mais fácil do que o MCP.

Vai dar ferramentas a um assistente? Baixe o nosso [checklist gratuito de desenho de agentes](@res:agents) e percorra objetivo, ferramentas, limites e pontos de revisão antes de conectar qualquer coisa.

## Principais pontos
- O MCP é um padrão aberto, apresentado pela Anthropic em novembro de 2024, para conectar aplicativos de IA (clientes) a ferramentas e dados (servidores).
- Ele troca muitas integrações sob medida por uma forma comum de conectar.
- Servidores podem oferecer tools (ações), resources (dados) e prompts (modelos).
- Servidores locais rodam na sua máquina e remotos rodam online. Nenhum é seguro por padrão.
- Use o menor privilégio, confie só em servidores em que confia, fique atento à prompt injection e mantenha as aprovações ligadas.

## Fontes

**Última conferência: 2026-12-02.**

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

### O que é prompt injection?

É quando um texto que a IA lê, como uma página da web ou um e-mail, contém instruções que tentam fazer a IA executar algo que você não pediu. É um bom motivo para ter cuidado com ferramentas poderosas e conteúdo não confiável.
