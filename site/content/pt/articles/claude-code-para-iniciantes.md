---
id: claude-code
title: Claude Code para iniciantes: guia da primeira sessão
description: O que é o Claude Code, como instalar e começar, os comandos e hábitos que mais importam e como manter a segurança enquanto ele edita seus arquivos.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
seo_title: Claude Code para iniciantes: guia da 1ª sessão
---

O Claude Code é o assistente de programação da Anthropic que roda no seu terminal. Diferente de uma janela de chat em que você copia e cola trechos de código de um lado para o outro, ele consegue **ler o seu projeto, editar arquivos, executar comandos e testes** e explicar o que fez, sempre pedindo a sua permissão para as ações que importam. Este guia reúne o que você precisa para uma primeira sessão tranquila e produtiva. Recursos e comandos mudam com frequência, então trate a documentação oficial como fonte da verdade e use este texto como um mapa.

## O que o Claude Code é e o que ele não é

O Claude Code é um [agente de IA](/pt/guides/agentes-de-ia-explicados/) especializado em trabalho com software. Você descreve um objetivo em linguagem natural, e ele decide quais arquivos abrir, o que alterar e quais comandos rodar, repetindo o ciclo até considerar a tarefa concluída.

Ele é bom para:

- explicar uma base de código que você não conhece
- corrigir um bug quando você descreve o sintoma
- adicionar uma funcionalidade pequena ou escrever testes
- refatorações repetitivas em muitos arquivos
- redigir mensagens de commit e documentação

Ele **não** é garantia de código correto. Trate o resultado como o trabalho de um colega júnior muito rápido: útil, muitas vezes certo e sempre digno de revisão.

## Antes de começar

Você vai precisar de:

1. **Um computador com terminal** (macOS, Linux ou Windows com uma configuração compatível).
2. **Uma pasta de projeto**, de preferência versionada com Git, para que toda mudança seja fácil de revisar e desfazer.
3. **Uma conta da Anthropic ou outro acesso compatível** que inclua o Claude Code. Planos, limites e opções suportadas mudam, então confira na documentação atual o que está incluído.

Usar Git é a melhor rede de segurança que existe. Faça um commit antes de começar e você sempre poderá comparar ou reverter.

## Como instalar o Claude Code e iniciar

O método de instalação está descrito nas páginas oficiais do Claude Code, na Anthropic, e já mudou ao longo do tempo, com opções como um instalador nativo e um pacote npm. Siga as instruções atuais de lá em vez de copiar comandos de um blog. Depois de instalar, o início básico é:

```
cd caminho/do/seu-projeto
claude
```

Na primeira execução, o programa guia você pelo login. Depois disso, aparece um campo onde você digita seus pedidos em linguagem normal.

## Sua primeira sessão, passo a passo

### 1. Peça que ele explique o projeto

Comece só com leitura. Experimente: "Faça uma visão geral deste projeto: o que ele faz, como está organizado e como executá-lo." Isso mostra como o Claude Code lê arquivos e se ele entende a sua base de código.

### 2. Rode o `/init`

O comando `/init` analisa o projeto e cria um arquivo chamado **CLAUDE.md**. Esse arquivo reúne as instruções permanentes do projeto: como compilar e testar, convenções de código, pastas importantes e regras como "nunca editar arquivos gerados". O Claude Code lê esse arquivo no início das sessões, então ele funciona como um caderno de anotações persistente. Revise e edite. Notas curtas e corretas valem mais do que notas longas.

### 3. Faça uma única mudança pequena

Peça algo de baixo risco: "Adicione um teste unitário para a função que interpreta datas" ou "Renomeie esta variável no projeto inteiro." Observe o que ele propõe.

### 4. Leia os pedidos de permissão

O Claude Code pergunta antes de editar arquivos ou executar comandos, a menos que você tenha liberado essas ações. Leia cada pedido. Você pode aprovar uma vez, aprovar para a sessão ou recusar e explicar o que prefere. Tenha o máximo cuidado com comandos que apagam arquivos, instalam pacotes, alteram configurações do sistema ou acessam a rede.

### 5. Confira o resultado por conta própria

Rode os testes. Leia as mudanças com `git diff`. Peça ao Claude que explique o que você não entendeu. Se a alteração estiver errada, diga exatamente o que está errado.

## Comandos que vale aprender primeiro

Os comandos começam com uma barra. A lista exata muda entre versões, então digite `/help` para ver o que a sua versão oferece. Estes costumam ser úteis:

| Comando | Para que serve |
| --- | --- |
| `/help` | Mostra os comandos disponíveis |
| `/init` | Cria um CLAUDE.md inicial para o projeto |
| `/clear` | Limpa a conversa para começar uma tarefa nova do zero |
| `/compact` | Resume a conversa para liberar espaço |
| `/model` | Escolhe qual modelo usar |

Seu terminal também pode permitir entrar em um **modo de planejamento**, no qual o Claude propõe um plano e espera a sua aprovação antes de mudar qualquer coisa. É excelente para tarefas maiores. Consulte a documentação para ver o atalho de teclado e o comportamento atuais.

## Prompts que funcionam bem

Tudo o que explicamos no nosso guia de [como escrever melhores prompts](/pt/guides/como-escrever-melhores-prompts/) vale aqui. Para código, acrescente:

- **O objetivo e o sintoma**: "O login falha com erro 500 quando o e-mail tem um sinal de mais."
- **Como verificar**: "Rode os testes em `tests/auth` depois da alteração."
- **Limites**: "Não mude a API pública" ou "Mexa apenas nos arquivos de `src/billing`."
- **Arquivos de referência**: cite os nomes dos arquivos relevantes para que ele não precise procurar às cegas.

Para tarefas grandes, peça um plano primeiro: "Proponha um plano com os arquivos que você alteraria. Não edite nada ainda."

## Como gerenciar contexto e custo

O Claude Code trabalha dentro de uma [janela de contexto](/pt/guides/janela-de-contexto-explicada/), e sessões longas a enchem com conteúdo de arquivos, saídas de comandos e mensagens antigas. O uso também é contabilizado em [tokens](/pt/guides/o-que-sao-tokens-em-ia/) no seu plano ou na sua fatura de API. Hábitos que ajudam:

- Use `/clear` quando mudar para uma tarefa sem relação com a anterior.
- Use `/compact` quando uma tarefa longa ainda está em andamento, mas o histórico ficou pesado.
- Mantenha o CLAUDE.md enxuto, pois ele é carregado com frequência. Os sistemas por trás dessas ferramentas usam o [prompt caching](/pt/guides/prompt-caching-explicado/) para manter o contexto repetido barato, então notas de projeto estáveis ajudam.
- Peça trabalho focado em arquivos específicos em vez de "melhore tudo".

## Checklist de segurança

- Trabalhe em um repositório Git e faça commit antes de mudanças grandes.
- Não guarde segredos, como chaves de API, em arquivos que a ferramenta consegue ler, a menos que você aceite esse risco. Use variáveis de ambiente e um gerenciador de segredos, e inclua os arquivos sensíveis na lista de ignorados.
- Leia os comandos antes de aprovar, principalmente qualquer coisa com `rm`, `sudo`, `curl | sh` ou instalação de pacotes.
- Faça experimentos arriscados em outra branch ou em uma cópia descartável do projeto.
- Tenha cuidado quando a ferramenta ler conteúdo não confiável, como issues ou páginas da web, pois eles podem conter textos que tentam desviar o comportamento dela.
- Revise cada diff antes de fazer commit ou deploy.

## Erros comuns de quem está começando

1. **Pedir demais de uma vez.** Divida o trabalho em etapas pequenas e testáveis.
2. **Ignorar o CLAUDE.md.** Sem notas, você repete as mesmas instruções a cada sessão.
3. **Aprovar tudo sem ler.** Os pedidos de permissão são o seu ponto de controle.
4. **Não rodar os testes.** O assistente pode dizer que funciona. Verifique.
5. **Nunca recomeçar do zero.** Sessões longas e embaralhadas perdem o rumo. Limpe a conversa e reafirme o objetivo.

## Pontos-chave

- O Claude Code é um agente de terminal que lê, edita e executa código com a sua permissão.
- Use Git, comece só com leitura, rode `/init` e faça mudanças pequenas primeiro.
- Aprenda `/help`, `/clear`, `/compact` e `/model`, e experimente o modo de planejamento em tarefas maiores.
- Contexto e tokens são um orçamento. Mantenha as sessões focadas.
- Sempre revise os diffs e os resultados dos testes você mesmo.

Baixe o guia rápido gratuito logo abaixo para manter o essencial ao lado do seu terminal.

## Perguntas frequentes

### Preciso saber programar para usar o Claude Code?

Ter noções básicas ajuda bastante, porque é você quem precisa julgar se as mudanças estão corretas e seguras. Iniciantes podem usá-lo para aprender, pedindo explicações, mas devem manter as alterações pequenas e revisadas.

### O Claude Code é gratuito?

O acesso depende dos planos e dos preços de API atuais da Anthropic, que mudam. Consulte o site oficial para saber o que está incluído e quais são os limites de uso.

### O Claude Code pode estragar o meu projeto?

Ele pode errar, como qualquer ferramenta. O controle de versão, os pedidos de permissão e a execução de testes são a sua proteção. Faça commit antes de mudanças grandes para poder reverter.

### O que é o CLAUDE.md?

É um arquivo de texto simples no seu projeto com instruções e notas para o Claude Code, como a forma de rodar os testes e quais convenções seguir. Você o edita como qualquer documento.

### Qual é a diferença para um chatbot que escreve código?

O chatbot entrega um texto para você copiar. O Claude Code atua dentro do seu projeto: lê arquivos, faz edições, executa comandos e confere os resultados em ciclo, pedindo permissão no caminho.
