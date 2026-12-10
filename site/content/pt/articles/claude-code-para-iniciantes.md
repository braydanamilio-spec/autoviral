---
id: claude-code
title: Claude Code na prática: sua primeira sessão segura
description: O que é o Claude Code, como instalar e começar, os comandos e hábitos que mais importam e como manter a segurança enquanto ele edita seus arquivos.
date: 2026-11-24
order: 7
resource: claude-code
value: Um caminho de instalação conferido, um modelo de CLAUDE.md e regras de permissão allow/deny com a ordem de precedência.
verified: 2026-12-06
updated: 2026-12-10
sources: Claude Code quickstart|https://code.claude.com/docs/en/quickstart;;How Claude remembers your project (CLAUDE.md)|https://code.claude.com/docs/en/memory;;Configure permissions|https://code.claude.com/docs/en/permissions;;Claude Code commands reference|https://code.claude.com/docs/en/commands
related: agents, context, prompts
seo_title: Claude Code para iniciantes: guia da 1ª sessão
format: mini-project
opening: generic-you-situation
---

Você está com o terminal aberto, diante de uma pasta de código que entende só pela metade. Ouviu dizer que um assistente de programação consegue ler o projeto, mexer nos arquivos e rodar os testes, e quer experimentar sem colocar o seu trabalho em risco. Este mini-projeto foi feito para esse momento. Em cerca de 45 minutos você vai instalar o Claude Code, deixar que ele explique um projeto, adicionar uma mudança pequena com teste e revisar o resultado por conta própria. Recursos e comandos mudam com frequência, então trate a documentação oficial como fonte da verdade e este texto como um mapa.

**O que você vai construir:** uma mudança pequena e testada em um repositório Git descartável, mais um CLAUDE.md curto e duas regras de permissão.

**Tempo:** de 30 a 60 minutos. **Você precisa de:** um terminal (macOS, Linux ou Windows com uma configuração compatível), Git e uma conta que inclua o Claude Code. Segundo o [guia de início rápido](https://code.claude.com/docs/en/quickstart), vale uma assinatura Claude (Pro, Max, Ultra, Team ou Enterprise), uma conta do Claude Console ou um provedor de nuvem compatível. Planos e limites mudam, então confira a página atual.

## A construção, marco a marco

### Marco 0: monte uma área segura (5 min)

Use um projeto pequeno que você aceite quebrar: uma cópia de um projeto pessoal ou uma pasta nova com uma função e um teste. Coloque tudo sob Git e faça um commit, para que cada mudança seja fácil de revisar e desfazer.

```
git status          # deve dizer: nothing to commit, working tree clean
git switch -c teste-claude
```

**Resultado esperado:** árvore de trabalho limpa em uma branch nova. Se o `git status` mostrar alterações, faça commit ou `git stash` antes de seguir.

### Marco 1: instalar e iniciar (10 min)

Em 2026-12-06, o [guia de início rápido](https://code.claude.com/docs/en/quickstart) lista um instalador nativo como o recomendado para macOS, Linux e WSL (`curl -fsSL https://claude.ai/install.sh | bash`), além de variantes com Homebrew, WinGet e Windows. Os comandos mudam, então confirme na página antes de copiar. Atenção: `curl | bash` executa um script remoto, então leia o script antes se a política da sua empresa exigir.

```
claude --version
cd caminho/do/seu-projeto
claude
```

**Resultado esperado:** o número da versão aparece e a primeira execução guia você pelo login. Depois surge um campo onde você digita pedidos em português normal.

### Marco 2: passeio só de leitura (5 min)

Peça: “Faça uma visão geral deste projeto: o que ele faz, como está organizado e como executá-lo.” Você está testando se ele entende a sua base de código e aprendendo como ele lê arquivos. Nada deve mudar no disco.

**Resultado esperado:** um resumo em linguagem simples. Confirme com `git status` que a árvore continua limpa.

### Marco 3: criar o CLAUDE.md (5 min)

Rode `/init`. O comando analisa o projeto e escreve um **CLAUDE.md** com comandos de build e teste, convenções e pastas importantes. Abra o arquivo e corte o que estiver errado ou vago. A [documentação de memória](https://code.claude.com/docs/en/memory) da Anthropic diz que o arquivo é tratado como contexto, não como algo imposto, e sugere manter cada arquivo abaixo de cerca de 200 linhas. Um formato para começar (os colchetes são lacunas para você preencher):

```markdown
# Notas do projeto
## Comandos
- Testes: [seu comando de teste]
- Lint: [seu comando de lint]
## Regras
- Nunca editar [pasta de arquivos gerados]/
- Perguntar antes de adicionar dependências
```

**Resultado esperado:** um CLAUDE.md curto na raiz do projeto, com um comando que realmente roda os seus testes.

### Marco 4: uma mudança pequena, com plano (10 min)

Escolha algo de baixo risco: “Adicione um teste unitário para a função que interpreta datas.” Comece pedindo um plano: “Proponha um plano com os arquivos que você alteraria. Não edite nada ainda.” O seu terminal pode oferecer um modo de planejamento em que o Claude propõe e espera a aprovação. Segundo o guia de início rápido, `Shift+Tab` alterna entre os modos de permissão. Depois aprove.

Um bom pedido tem quatro partes: o objetivo e o sintoma (“O login falha com erro 500 quando o e-mail tem um sinal de +”), como verificar (“Rode os testes em `tests/auth`”), os limites (“Mexa só em arquivos de `src/billing`”) e os nomes dos arquivos relevantes. Há mais no nosso [guia de prompts](@guide:prompts).

A cada pedido de permissão, leia o que está sendo solicitado. Você pode aprovar uma vez, aprovar para a sessão ou recusar e dizer o que prefere. Tenha mais cuidado com comandos que apagam, instalam pacotes, mudam configurações do sistema ou usam a rede.

**Resultado esperado:** um plano que você entendeu e, em seguida, um diff pequeno que toca só os arquivos previstos.

### Marco 5: verifique você mesmo (5 min)

```
git diff
[seu comando de teste]
```

Leia o diff. Rode os testes você mesmo em vez de confiar em “os testes passaram”. Peça ao Claude que explique o que você não entendeu. Se ele errou, diga com precisão o que está errado.

**Resultado esperado:** os testes passam no seu terminal e você consegue explicar cada linha alterada. Então faça `git commit` na branch de teste.

### Marco 6: fixe duas regras (5 min)

A [documentação de permissões](https://code.claude.com/docs/en/permissions) descreve regras allow (permitir), ask (perguntar) e deny (negar), avaliadas na ordem deny, ask, allow. Ou seja, o deny sempre vence. Um exemplo baseado na sintaxe da própria documentação (local do arquivo e chaves podem mudar, então confira lá):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Coloque o `*` depois do subcomando: a documentação avisa que `Bash(git * main)` também casa com opções do git que você não pretendia liberar.

**Resultado esperado:** comandos de rotina param de pedir confirmação, enquanto o push e a leitura do `.env` continuam bloqueados.

## Um exercício com resposta verificável: pegue uma correção que só passa nos exemplos

Ainda não tem um projeto para testar? Use este. Uma função que divide um valor (um número inteiro) entre várias pessoas perde o resto: 100 dividido por 3 dá três partes de 33. Salve `split_v1` em um arquivo, faça commit e peça ao Claude Code:

```
split_v1 deve retornar uma parte por pessoa, a soma das partes deve ser igual ao valor original e elas podem diferir em no máximo 1.
Escreva testes para muitos totais e muitos tamanhos de grupo, não um por exemplo. Edite apenas este arquivo.
```

Nós executamos o código abaixo. As três versões foram escritas à mão, **não são saída do Claude**: a original, uma "correção" que só remenda o exemplo e uma correta.

```python
def split_v1(total, people):            # original, com bug
    return [round(total / people)] * people

def split_v2(total, people):            # falsa correção que só passa no exemplo
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # correção certa
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 exemplos:", "passou" if examples else "falhou", "| casos errados:", bad, "/", 501 * 12)
```

```
v1 | 2 exemplos: falhou | casos errados: 4452 / 6012
v2 | 2 exemplos: passou | casos errados: 4451 / 6012
v3 | 2 exemplos: passou | casos errados: 0 / 6012
```

A lição está na linha `v2`: ela passa nos dois exemplos e ainda assim erra em muitíssimas entradas. Se você só dá exemplos e depois pergunta se os testes passaram, não consegue distinguir `v2` de `v3`. Informe as **propriedades** (o total não muda, as partes diferem em no máximo 1), cole a função escrita pelo Claude no lugar de `split_v3` e execute você mesmo.

## Não funcionou? Correções rápidas

- **O `claude` não é encontrado depois da instalação.** Abra um terminal novo para o caminho ser atualizado e confira `claude --version` de novo, comparando com o guia de início rápido.
- **Ele edita mais arquivos do que você pediu.** Recuse, repita o limite (“só `src/billing`”) e peça um plano antes.
- **Ele diz que os testes passam, mas no seu terminal falham.** Acredite no seu terminal. Cole a falha de volta e peça a correção.
- **As respostas se desviam em uma sessão longa.** Use `/clear` para uma tarefa nova ou `/compact` para resumir uma sessão longa, seguindo os hábitos da [janela de contexto](@guide:context).
- **Os pedidos de permissão nunca acabam.** Resista a uma regra ampla como `Bash(git *)`: ela libera todos os subcomandos do git.

## Para se aprofundar: memória, custo e limites

O Claude Code trabalha dentro de uma janela de contexto que as sessões longas vão enchendo com conteúdo de arquivos e saída de comandos, e o uso é contado em [tokens](@guide:tokens) contra o seu plano ou a sua fatura da API. Mantenha o CLAUDE.md enxuto, já que ele é carregado com frequência. Os sistemas por trás dessas ferramentas dependem do [prompt caching](@guide:caching) para manter o contexto repetido barato. A documentação diz que cada sessão começa com uma janela de contexto nova, então regras duradouras pertencem ao CLAUDE.md, não ao chat. O Claude Code é um [agente de IA](@guide:agents) especializado em software. Para um passo a passo completo do CLAUDE.md, veja [como configurar o CLAUDE.md do projeto](@guide:claude-md-project-setup); para conectá-lo a outras ferramentas, veja o [guia de MCP](@guide:mcp).

**Hábitos de segurança:** não deixe segredos em arquivos que a ferramenta consegue ler. Use variáveis de ambiente e listas de exclusão. Cuidado com conteúdo não confiável, como issues ou páginas da web, que podem trazer texto tentando direcionar a ferramenta. Faça experimentos arriscados em uma branch.

**Quando isto não se aplica:** Se você não usa terminal, o Claude Code também existe no aplicativo desktop, na web e em integrações com IDEs, onde os passos são diferentes. Se a sua equipe usa configurações gerenciadas, as regras do administrador podem se sobrepor às suas. Trate o resultado como o trabalho de um colega júnior muito rápido: útil, muitas vezes certo e sempre digno de revisão.

Baixe o guia rápido gratuito logo abaixo (@res:claude-code) para manter o essencial ao lado do seu terminal.

## Principais pontos

- Trabalhe em uma branch do Git, comece só com leitura, rode `/init` e faça uma única mudança pequena.
- Peça um plano antes das edições e leia cada pedido de permissão.
- Verifique com o seu próprio `git diff` e a sua própria execução dos testes.
- O deny vence: evite padrões amplos de allow só para calar os pedidos.
- Mantenha as sessões focadas: `/clear` entre tarefas e `/compact` nas longas.

## Fontes

**Última conferência: 2026-12-06.**

- [Guia de início rápido do Claude Code](https://code.claude.com/docs/en/quickstart)
- [Como o Claude lembra do seu projeto (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configurar permissões](https://code.claude.com/docs/en/permissions)
- [Referência de comandos do Claude Code](https://code.claude.com/docs/en/commands)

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
