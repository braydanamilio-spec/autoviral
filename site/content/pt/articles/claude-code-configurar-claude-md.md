---
id: claude-md-project-setup
title: Como configurar o CLAUDE.md no Claude Code
description: Configure o CLAUDE.md no Claude Code para ele lembrar as regras do projeto em toda sessão: onde fica o arquivo, o que escrever e o que evitar.
date: 2027-01-08
publish_at: 2027-01-08T12:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|configuração de projeto
tagkeys: claude-code|claude-md|project-setup
flow: Rode /init>Enxugue o rascunho>Adicione regras>Importe arquivos>Revise com frequência
glance: Ideal para=Instruções de projeto repetidas|Busque ser=Curto e específico|Lembre=É contexto, não imposição
anchors: CLAUDE.md|configurar CLAUDE.md no Claude Code|arquivo CLAUDE.md|configuração de projeto no Claude Code
sources: Como o Claude lembra do seu projeto (documentação do Claude Code)|https://code.claude.com/docs/en/memory;;Visão geral do Claude Code|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Como criar agentes eficazes (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Intermediário
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Um modelo de CLAUDE.md com regras verificáveis, um arquivo de regras restrito a caminhos e uma tabela para decidir o que vai no CLAUDE.md, nas regras ou em permissões e hooks, com um teste para provar que o arquivo é mesmo seguido.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

A documentação do Claude Code sugere manter cada CLAUDE.md abaixo de cerca de 200 linhas, porque arquivos mais longos usam mais contexto e podem reduzir a fidelidade com que as instruções são seguidas ([documentação de memória](https://code.claude.com/docs/en/memory)). A maioria dos arquivos que estouram esse limite não falha por um grande erro. Falha por dezenas de linhas pequenas e de aparência razoável.

Então, em vez de mais uma visão geral, isto é uma dissecação. Abaixo está um arquivo realista, rotulado como **exemplo** (nós o escrevemos para este artigo; não vem de um projeto real). Desmontamos linha por linha e depois mostramos a versão consertada. Se a ferramenta é nova para você, comece pelo nosso [guia do Claude Code para iniciantes](@guide:claude-code) e pela [visão geral](https://code.claude.com/docs/en/overview) oficial.

## O exemplo: um CLAUDE.md que parece bom e não é

```markdown
# Meu app
Este é um aplicativo web. Usa TypeScript e React e um backend em Node.
Amamos código limpo. Escreva bom código e tenha cuidado.
O projeto tem estes arquivos: src/index.ts, src/app.tsx, src/api/users.ts, ... (mais 40 linhas)
Sempre use tabs. Nunca use tabs. (ver guia de estilo)
Testes: npm test
A senha do banco de dados de staging é hunter2.
Por favor, não toque na pasta gerada, é muito importante!!!
Para autenticação, veja o longo texto abaixo.
(180 linhas de um texto colado sobre o design de autenticação)
```

Nada aqui é mal-intencionado. Cada linha foi adicionada por alguém com um bom motivo. Agora, a dissecação.

## Linha por linha: o que está errado e por quê

| Linha do exemplo | Problema | Por que atrapalha |
| --- | --- | --- |
| "Usa TypeScript e React e um backend em Node." | O Claude consegue ler isso no código | Custa contexto e não acrescenta informação |
| "Escreva bom código e tenha cuidado." | Não é verificável | Ninguém, nem o Claude, sabe dizer se foi seguida |
| Uma lista de todos os arquivos | Duplica o repositório | Fica desatualizada; a documentação diz que a poda do `/doctor` remove layouts de diretórios e outros conteúdos que o Claude consegue deduzir do código |
| "Sempre use tabs. Nunca use tabs." | Contradição | A documentação avisa que o Claude pode escolher qualquer uma |
| "A senha do banco é hunter2" | Segredo em arquivo versionado | Vai parar no controle de versão; use variáveis de ambiente ou regras de permissão |
| "Por favor, não toque na pasta gerada!!!" | Regra rígida escrita como texto | A documentação trata o CLAUDE.md como contexto, não imposição |
| "(180 linhas de texto)" | Longa explicação embutida | Empurra o arquivo além do guia de 200 linhas; prefira linkar ou importar |

Dois fatos da documentação explicam quase toda a tabela. Primeiro, o CLAUDE.md é **contexto, não configuração imposta**; para ações que nunca podem acontecer, ela indica hooks e permissões. Segundo, **específico e conciso funciona melhor**: quanto mais precisa a instrução, mais consistente o cumprimento. Nossa explicação sobre a [janela de contexto](@guide:context) mostra por que cada linha extra tem custo, e o [guia de tokens](@guide:tokens) explica por que esse custo se repete em toda sessão.

### Depois: o arquivo consertado

```markdown
# <Nome do projeto>
<!-- Nota para mantenedores: comentários HTML em bloco são removidos antes do carregamento, então não custam contexto -->

## Comandos
- Instalar: `<npm ci>`   Testar: `<npm test>`   Lint: `<npm run lint>`

## Regras
- Rode os testes e o lint antes de dizer que uma tarefa está pronta.
- Não edite `<src/generated/>`; gere de novo com `<npm run codegen>`.
- Pergunte antes de adicionar uma dependência nova.
- Use o modo estrito do TypeScript; os handlers da API ficam em `src/api/`.

## Mais detalhes
@docs/architecture.md
```

Cada linha que sobrou é verificável ("os testes rodaram?"), é algo que o Claude não consegue adivinhar ou aponta para um arquivo mais longo. Substitua as partes entre sinais de menor e maior e apague qualquer linha que você não possa verificar.

Importações não são de graça. A sintaxe `@path/to/file` expande o arquivo importado dentro do contexto junto com o arquivo que o importa, então, como a documentação deixa claro, ela ajuda na organização, mas não reduz o custo de contexto. Coloque um caminho entre crases se você só quer mencioná-lo.

### Onde cada linha corrigida deve morar

Várias linhas do exemplo estavam, na verdade, no lugar errado. Esta tabela segue a documentação de memória.

| Você quer... | Use | Por quê |
| --- | --- | --- |
| Compartilhar comandos e convenções com a equipe | `CLAUDE.md` do projeto (`./CLAUDE.md` ou `./.claude/CLAUDE.md`) | Carregado em toda sessão, versionado no git |
| Manter preferências pessoais em todos os projetos | `~/.claude/CLAUDE.md` | Vale em todo lugar |
| Guardar URLs de sandbox pessoais ou dados de teste | `CLAUDE.local.md`, no gitignore | Privado, carregado como o CLAUDE.md |
| Definir padrões para a empresa toda | Um arquivo de política gerenciada | Definido pela TI |
| Aplicar regras só a alguns arquivos | `.claude/rules/*.md` com o campo `paths` | Carrega só quando o Claude mexe em arquivos correspondentes |
| Garantir que algo nunca aconteça | Regra de permissão ou um hook | Imposto pelo cliente, não pelo julgamento do modelo |

Arquivos do diretório de trabalho e dos diretórios acima carregam no início da sessão, e os de subdiretórios carregam sob demanda. Eles se combinam em vez de se sobrepor, então um arquivo pai, o seu arquivo de usuário e um arquivo aninhado podem se contradizer sem alarde.

Uma regra restrita a caminhos, salva como `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Todo endpoint valida a entrada e retorna o formato padrão de erro.
```

E a regra de permissão que substitui o "por favor, não toque!!!". Ela bloqueia a leitura de um arquivo de segredos; confira a seção de permissões da documentação oficial, acessível pela [visão geral](https://code.claude.com/docs/en/overview), para ver a sintaxe atual antes de confiar nela.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Faça no seu próprio arquivo

1. Abra o projeto em um terminal e inicie o Claude Code.
2. Rode `/init`. Segundo a documentação, ele analisa a base de código e rascunha comandos e convenções; se já existir um CLAUDE.md, sugere melhorias em vez de sobrescrever.
3. Aplique a tabela de dissecação ao rascunho: apague o óbvio, resolva contradições, remova segredos.
4. Acrescente o que o Claude não consegue adivinhar: hábitos da equipe, armadilhas escondidas, esquisitices intencionais.
5. Teste. Abra uma sessão nova e pergunte "Quais comandos você conhece para este projeto?". Depois dê uma tarefa que deveria acionar uma regra, como editar a pasta gerada, e veja se o Claude recusa ou pergunta. Se uma regra for ignorada, deixe-a mais curta e concreta antes de acrescentar ênfase.
6. Faça commit do arquivo; guarde notas privadas no arquivo local e adicione-o ao `.gitignore`.

Mantenha-o saudável: quando você corrigir o Claude duas vezes sobre a mesma coisa, adicione uma linha; uma vez por mês, apague regras que não valem mais; abra `/memory` para gerenciar as configurações de memória. O CLAUDE.md também é diferente da memória automática: o CLAUDE.md é o que você escreve, a memória automática é o que o Claude aprende. Combine o arquivo com bons hábitos de [escrita de prompts](@guide:prompts) e o guia de engenharia de prompts.

## Para os curiosos: agentes, AGENTS.md e limites

O Claude Code pode agir como um agente que lê arquivos, roda comandos e usa ferramentas conectadas. O artigo da Anthropic sobre [como criar agentes eficazes](https://www.anthropic.com/research/building-effective-agents) recomenda instruções claras e limites sensatos, que é o que um arquivo de notas do projeto fornece. Para ampliar o alcance da ferramenta, leia sobre o [Model Context Protocol](https://modelcontextprotocol.io) e o nosso [tutorial de servidor MCP](@guide:mcp-server-tutorial); para ver agentes pequenos na prática, veja os [exemplos de agentes de IA](@guide:ai-agents-examples). Se o seu repositório já tem um `AGENTS.md`, a documentação diz que o Claude pode lê-lo quando não existe CLAUDE.md, e um CLAUDE.md pode importá-lo para evitar regras duplicadas. Os detalhes dependem da sua versão, então consulte a documentação.

**Quando isto NÃO se aplica.** Para um script pontual ou uma pasta descartável, um arquivo de notas é exagero; basta dizer a tarefa. Um arquivo de notas nunca substitui testes, revisão de código ou permissões em nada arriscado.

Quer uma referência rápida enquanto arruma o seu arquivo? Baixe de graça o nosso [guia rápido do Claude Code](@res:claude-code) e deixe os comandos e passos de configuração ao lado do terminal.

## Principais pontos

- O CLAUDE.md guarda instruções que o Claude lê no início de toda sessão.
- Rode `/init` para gerar um rascunho, depois enxugue e acrescente o que não é óbvio.
- Mantenha-o curto e específico, mirando menos de cerca de 200 linhas.
- Ele orienta o comportamento, mas não o impõe; use hooks ou permissões para regras rígidas.
- Use arquivos de usuário, de projeto e locais para escopos diferentes e deixe os segredos de fora.
- Revise o arquivo com regularidade para remover regras desatualizadas ou conflitantes.

## Perguntas frequentes

### O que é o CLAUDE.md no Claude Code?

É um arquivo markdown de instruções que o Claude Code lê no início de toda sessão, para que você não precise repetir regras, comandos e convenções do projeto. Pode existir nos níveis de projeto, usuário, local e organização.

### Onde devo colocar o arquivo CLAUDE.md?

Para um arquivo de projeto compartilhado, use `./CLAUDE.md` ou `./.claude/CLAUDE.md` na raiz do projeto e faça commit. Para preferências pessoais em todos os projetos, use `~/.claude/CLAUDE.md`. Para notas privadas de um projeto, use um arquivo local e adicione-o ao `.gitignore`.

### Qual deve ser o tamanho de um CLAUDE.md?

A documentação oficial sugere ficar abaixo de cerca de 200 linhas por arquivo, porque arquivos mais longos consomem mais contexto e podem reduzir o cumprimento das instruções. Mova detalhes raramente necessários para regras por caminho ou arquivos linkados.

### O Claude sempre segue o CLAUDE.md?

Não há garantia. O arquivo é tratado como contexto, não como configuração imposta, então instruções concretas e concisas funcionam melhor. Para ações que nunca podem acontecer, use permissões ou hooks em vez de confiar no texto.

### Posso gerar o CLAUDE.md automaticamente?

Sim. Rodar `/init` faz o Claude analisar sua base de código e rascunhar um arquivo inicial com os comandos e convenções que encontrar. Revise e edite esse rascunho, porque ele não tem como conhecer as regras não escritas da sua equipe.
