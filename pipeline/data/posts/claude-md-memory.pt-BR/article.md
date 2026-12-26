---
id: video-claude-md-memory
title: Dê uma memória de projeto à sua IA
description: Dê uma memória de projeto à sua IA. Resumo por capítulo, números com fonte e dicas para aplicar hoje.
date: 2026-12-26
order: 900
category: basics
flow: Contexto, não uma tranca>O que merece uma linha>O que vai para outro lugar>Regras duras precisam de tranca>Curto e saudável
glance: Vídeo=6:12, 8 capítulos|Fontes=4 documentos primários|Verificado=2026-12-26
sources: How Claude remembers your project - Claude Code Docs|https://code.claude.com/docs/en/memory;;Best practices for Claude Code - Claude Code Docs|https://code.claude.com/docs/en/best-practices;;Automate actions with hooks - Claude Code Docs|https://code.claude.com/docs/en/hooks-guide;;GitHub - agentsmd/agents.md: AGENTS.md — a simple, open format for guiding coding agents · GitHub|https://github.com/agentsmd/agents.md
level: Iniciante
verified: 2026-12-26
value: Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ.
format: video-walkthrough
opening: question
video: de-uma-memoria-de-projeto-a-sua-ia
status: draft_post
---

Por que a sua IA começa toda sessão do zero? Um arquivo curto de memória resolve, mas só se for bem escrito.

Esta página acompanha o vídeo. Além do vídeo, você tem os tempos de cada capítulo, uma tabela com os números e suas fontes, uma seção mais técnica e perguntas frequentes.

{{video}}

Sem arquivo de memória, você repete a mesma correção todo dia. Com um, a IA lê suas anotações primeiro.

A documentação dá a esse arquivo uma meta de tamanho: menos de duzentas linhas, porque arquivos maiores reduzem a aderência.

Hoje, quatro movimentos. Cada linha merece seu lugar. Trave as regras duras. Seja breve. Compartilhe entre ferramentas.

## Parte 1: Contexto, não uma tranca

*No vídeo: 0:28–1:06*

Primeiro, o que o arquivo realmente é. A documentação oficial o chama de contexto, não de configuração imposta.

> Contexto, não configuração imposta.

Ele chega como mensagem depois do prompt de sistema. Então a IA lê suas notas e depois decide.

1. Prompt de sistema
2. Seu arquivo de memória
3. A IA decide

*Lido, não imposto*

A documentação é honesta: não há garantia de cumprimento estrito, mesmo com um arquivo claro.

> **SEM GARANTIA**: de cumprimento estrito, segundo a documentação ([fonte](https://code.claude.com/docs/en/memory))

Pense no arquivo como um bilhete na geladeira, e no hook como uma tranca na porta.

| Arquivo de memória | Hook ou regra deny |
| --- | --- |
| A IA o lê | A ferramenta executa |
| Pode ser mal lido | Sem exceções |
| Molda o comportamento | Bloqueia ações |

Quanto mais específica a linha, mais consistentemente ela é seguida. Específico quer dizer que dá para verificar.

| Vago | Verificável |
| --- | --- |
| Formate bem o código | Use indentação de 2 espaços |
| Teste suas mudanças | Rode pytest -q |
| Mantenha os arquivos organizados | Um arquivo de teste primeiro |

{{still:1}}

Então escreva use indentação de dois espaços, e não formate bem o código. A primeira dá para conferir de relance.

> Use indentação de 2 espaços. Não: formate bem o código.

## Parte 2: O que merece uma linha

*No vídeo: 1:06–2:01*

Então o que merece uma linha? Faça duas perguntas. Primeiro: a IA acharia isso lendo o código?

> Ela acharia isso no código? Iria procurar?

Segundo: ela iria mesmo procurar? Se as duas respostas forem sim, deixe a linha de fora.

1. Está no código?
2. Iria procurar?
3. Ambas sim: corte

*Duas perguntas por linha*

A documentação cita quatro momentos para acrescentar uma linha: erro repetido, falha pega na revisão, correção repetida, pessoa nova.

- Mesmo erro, segunda vez
- Revisão pega uma falha
- Mesma correção de novo
- Pessoa nova precisa disso

O gatilho mais simples de lembrar: o mesmo erro pela segunda vez. É aí que a linha merece seu lugar.

> **2ª**: vez que o mesmo erro ocorre: acrescente uma linha ([fonte](https://code.claude.com/docs/en/memory))

Aqui está o arquivo de um app de receitas inventado. Primeiro, os comandos: todos os testes, um arquivo de teste e o linter.

A IA não adivinha seus comandos exatos. Com eles, ela consegue conferir o próprio trabalho.

> Com seus comandos, ela confere o próprio trabalho.

Depois, as armadilhas: uma pasta que um cron job ainda chama, dinheiro em centavos inteiros e testes que exigem o banco de exemplo.

1. Pasta que parece sobrar
2. Centavos inteiros
3. Banco de exemplo

*Onde o código engana*

{{still:2}}

No arquivo, cada armadilha ocupa uma linha curta. Cada linha evita um erro que só o código convidaria.

## Parte 3: O que vai para outro lugar

*No vídeo: 2:01–2:36*

O que fica de fora? A documentação manda procedimentos de vários passos e regras de uma área para skills ou regras por escopo.

| Manter no arquivo | Colocar em outro lugar |
| --- | --- |
| Comandos de build e teste | Procedimento: uma skill |
| Armadilhas do código | Uma pasta: regra por escopo |
| Decisões fora do repositório | Regra de nunca: um hook |

{{still:3}}

Uma regra por caminho é um pequeno arquivo markdown na pasta de regras, com um filtro de caminhos.

1. Arquivo de regra pequeno
2. Filtro de caminhos
3. Carrega se combinar

*Carregada sob demanda*

Ela só carrega quando a IA trabalha em arquivos correspondentes. No resto do tempo, não gasta contexto.

> **0**: custo de contexto sem arquivo correspondente ([fonte](https://code.claude.com/docs/en/memory))

Aqui vai uma, inventada. A linha de caminhos escolhe os arquivos Python dentro de src barra api.

Embaixo, uma regra: novos endpoints precisam de teste. Ela aparece só quando a IA mexe nesses arquivos.

- Caminhos: Python em src/api
- Regra: endpoints precisam de teste
- Aparece só se combinar

## Parte 4: Regras duras precisam de tranca

*No vídeo: 2:36–3:38*

Agora a armadilha. Você escreve: nunca leia o arquivo env. Em negrito, maiúsculas, até a palavra importante.

> NUNCA leia o arquivo env. IMPORTANTE.

A IA segue quase sempre. Quase. Para uma regra que nunca pode quebrar, quase não basta.

> **QUASE**: com que frequência uma regra escrita é seguida ([fonte](https://code.claude.com/docs/en/best-practices))

A página de boas práticas dá um teste. O hook serve para uma regra com zero exceções.

> Zero exceções? Precisa de um hook.

Prefira exports nomeados tem muitas exceções, então fica no arquivo. Nunca edite o cliente gerado não tem nenhuma.

| Tem exceções | Zero exceções |
| --- | --- |
| Prefira exports nomeados | Não edite o cliente gerado |
| Fica no arquivo | Merece um hook |
| A IA usa o bom senso | Bloqueada sempre |

{{still:4}}

Aqui está um hook, resumido do guia oficial. Antes de cada edição, um pequeno script confere o caminho.

Se o caminho combina com um padrão protegido, ele sai com código dois. A edição para e a IA vê o motivo.

1. Caminho combina
2. Exit code 2
3. Edição bloqueada
4. IA vê o motivo

*A IA se ajusta*

Para a regra do env, a documentação sugere, em vez disso, uma regra deny no arquivo de configurações.

Regras deny valem em todos os modos de permissão. O resultado não depende mais do que a IA lembra.

> Vale em todos os modos de permissão.

Então classifique cada regra com uma pergunta: há exceções? Nenhuma, uma tranca. Algumas, uma linha.

1. Uma regra nova
2. Há exceções?
3. Nenhuma: tranca
4. Algumas: linha

*Uma pergunta, duas caixas*

## Parte 5: Curto e saudável

*No vídeo: 3:38–4:29*

Agora o tamanho. A documentação de memória mira menos de duzentas linhas por arquivo.

> **200**: linhas por arquivo: a meta da documentação ([fonte](https://code.claude.com/docs/en/memory))

Arquivos longos usam mais contexto e reduzem a aderência. Cada linha consome atenção em toda tarefa.

- Mais linhas, mais contexto
- Mais linhas, menos aderência
- Cada linha custa atenção

Você não começa do zero. Rode o init para um primeiro rascunho e depois apague quase tudo.

1. Rodar o init
2. Receber um rascunho
3. Apagar quase tudo

*Cortar vale mais que escrever*

Duas verificações ajudam. O comando doctor sugere cortes, e context all confirma que o arquivo carregou.

- doctor: sugere cortes
- context all: carregou?

Contradições são o assassino silencioso. Se duas linhas discordam, a IA pode escolher uma ao acaso.

Imagine que um arquivo diz tabs e outro diz dois espaços. Revise seus arquivos de vez em quando.

- Arquivo A: indente com tabs
- Arquivo B: 2 espaços
- Revise de vez em quando

Por que escrever as regras? Depois que uma conversa longa é compactada, o arquivo da raiz é lido de novo do disco.

> Após a compactação, o arquivo é lido de novo.

Uma regra dita só no chat pode sumir. Uma regra no arquivo da raiz do projeto volta após a compactação.

| Dita só no chat | Escrita no arquivo |
| --- | --- |
| Pode sumir | Lida de novo do disco |
| Após a compactação | Sobrevive à compactação |
| Fácil de esquecer | Compartilhada com a equipe |

{{still:5}}

## Parte 6: Vá mais fundo

*No vídeo: 4:29–5:36*

Vá mais fundo. Quatro pontos para equipes: compartilhar entre ferramentas, privacidade, limites das travas e limites honestos.

O AGENTS.md é um formato aberto em Markdown simples. O site diz que mais de sessenta mil projetos abertos o usam.

> **60.000+**: projetos de código aberto usam o AGENTS.md, segundo o site

A documentação diz que o Claude Code lê o AGENTS.md quando não há CLAUDE.md. Com os dois, lê só o CLAUDE.md.

| Só AGENTS.md | Os dois arquivos |
| --- | --- |
| O Claude Code o lê | Só o CLAUDE.md é lido |
| Outras ferramentas o leem | Adicione: @AGENTS.md |
| Nada mais a fazer | Aí os dois carregam |

{{still:6}}

Para compartilhar uma fonte só, ponha uma linha de importação do AGENTS.md no topo do CLAUDE.md.

Um porém: importações organizam o arquivo, mas não reduzem o custo, porque os arquivos importados carregam junto.

> Importar organiza. Não corta contexto.

O que nunca entra? Credenciais. O arquivo é texto simples compartilhado pelo repositório, então deixe as chaves de fora.

- Senhas e chaves de API
- Dados privados de clientes
- Hábitos pessoais: arquivo local
- Regras duras: hook ou deny

Conheça os limites. Regras casam com chamadas de ferramenta, não com intenção. Leituras no shell são cobertas, mas um script escapa.

1. Casa com chamadas
2. Leitura no shell: coberta
3. Leitura por script: escapa
4. Adicione o sandbox

*Para segurança, use os dois*

Mantenha poucas travas. A documentação diz que, com quarenta, a maioria provavelmente é preferência.

> **40**: hooks e regras deny: a maioria provavelmente é preferência ([fonte](https://code.claude.com/docs/en/best-practices))

Limites honestos: sem garantia mesmo bem escrito, algumas ferramentas pedem uma configuração, e a documentação muda.

- Sem garantia, mesmo bem escrito
- Algumas ferramentas pedem ajuste
- Docs mudam: veja a data

## Parte 7: A partir de agora, sua IA lembra o que importa

*No vídeo: 5:36–6:12*

No próximo episódio: como agentes de IA funcionam.

> A seguir: como agentes de IA funcionam

Resumindo: escreva só o que ela não acha, trave as regras duras, fique abaixo de duzentas linhas e deixe as credenciais de fora.

1. Só o que ela não acha
2. Trave regras duras
3. Menos de 200 linhas
4. Sem credenciais

*Curto, específico, travado*

Experimente isto em dez minutos: abra seu arquivo, apague o que o código responde e trave uma regra dura.

- Abra seu arquivo de memória
- Apague o que o código responde
- Trave uma regra dura

Na próxima sessão, sua IA parte de um arquivo curto de memória, não do zero, com travas onde as regras não cedem.

> Um arquivo curto, não zero. Travas para regras duras.

## Para ir mais fundo

### Os números do vídeo e suas fontes

| Número | O que significa | Fonte |
| --- | --- | --- |
| 2ª | vez que o mesmo erro ocorre: acrescente uma linha | [code.claude.com](https://code.claude.com/docs/en/memory) |
| 0 | custo de contexto sem arquivo correspondente | [code.claude.com](https://code.claude.com/docs/en/memory) |
| 200 | linhas por arquivo: a meta da documentação | [code.claude.com](https://code.claude.com/docs/en/memory) |
| 40 | hooks e regras deny: a maioria provavelmente é preferência | [code.claude.com](https://code.claude.com/docs/en/best-practices) |

### Como verificamos

Todos os links desta página foram verificados automaticamente em 2026-12-26: mantemos só links que respondem HTTP 200 em domínios oficiais (documentação, repositórios GitHub, artigos científicos). Números sem fonte verificável ficam fora da tabela. Este vídeo usa voz sintética gerada por IA e imagens criadas com código; os fatos foram conferidos nas fontes indicadas. Exemplos marcados como inventados ou supostos são ilustrações. Nenhum falante nativo revisou o texto.

## Pontos-chave

- Contexto, não configuração imposta.
- Ela acharia isso no código? Iria procurar?
- Carregada sob demanda
- NUNCA leia o arquivo env. IMPORTANTE.
- Cortar vale mais que escrever
- Um exemplo inventado

## Perguntas frequentes

### Qual a diferença entre Sem arquivo de memória e Com arquivo de memória?

Sem arquivo de memória, você repete a mesma correção todo dia. Com um, a IA lê suas anotações primeiro.

### Qual a diferença entre Arquivo de memória e Hook ou regra deny?

Pense no arquivo como um bilhete na geladeira, e no hook como uma tranca na porta.

### Qual a diferença entre Vago e Verificável?

Quanto mais específica a linha, mais consistentemente ela é seguida. Específico quer dizer que dá para verificar.

### Qual a diferença entre Manter no arquivo e Colocar em outro lugar?

O que fica de fora? A documentação manda procedimentos de vários passos e regras de uma área para skills ou regras por escopo.

### Qual a diferença entre Tem exceções e Zero exceções?

Prefira exports nomeados tem muitas exceções, então fica no arquivo. Nunca edite o cliente gerado não tem nenhuma.
