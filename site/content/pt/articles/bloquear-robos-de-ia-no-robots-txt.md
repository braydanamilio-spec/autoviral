---
id: ai-crawlers
title: Bloquear robôs de IA no robots.txt sem sumir das buscas
description: Quais robôs de IA treinam e quais buscam, um robots.txt para copiar e um teste em Python, pois a biblioteca padrão varia conforme a versão.
order: 201
category: workflows
tags: robots.txt|robôs de IA|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Escolha o objetivo>Consulte os nomes dos robôs>Escreva o robots.txt>Rode o teste>Leia os logs do servidor
glance: Treinamento=GPTBot, ClaudeBot|Busca=OAI-SearchBot, Claude-SearchBot|Não é=uma barreira de segurança
anchors: bloquear robôs de IA|robots.txt para bots de IA|bloquear GPTBot|o que é llms.txt
sources: OpenAI: visão geral dos crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: rastreamento da web e como bloquear|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: crawlers comuns|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Protocolo de exclusão de robôs|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: recursos de IA e o seu site|https://developers.google.com/search/docs/appearance/ai-features;;A proposta llms.txt|https://llmstxt.org/
related: safety, mcp, tokens
level: Beginner
value: Um robots.txt que separa robôs de treinamento de robôs de busca, um verificador RFC 9309 executável e a medição de que Python 3.9.6 e 3.15.2 leem o mesmo arquivo de formas diferentes.
format: mini-project
opening: question
date: 2026-12-10
publish_at: 2026-12-10T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Como manter seus textos fora dos dados de treinamento de IA e, ainda assim, ser citado quando alguém pergunta ao ChatGPT ou ao Claude? Resposta curta: no `robots.txt`, **bloqueie os robôs de treinamento** (`GPTBot`, `ClaudeBot`, o token `Google-Extended`) e **deixe os robôs de busca em paz** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Coloque este arquivo na raiz do seu domínio:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Troque `/private/` e o endereço do sitemap pelos seus. Se preferir um formulário, use o nosso [gerador de robots.txt e llms.txt](/pt/apps/llms-txt-robots-generator/).

## O que cada robô faz

A tabela resume a documentação de cada empresa, lida em 5 de dezembro de 2026. Nomes e políticas mudam, então abra a fonte antes de editar um arquivo em produção.

| Nome no robots.txt | Empresa | Finalidade documentada | Observação |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Conteúdo que pode ser usado em treinamento | Configurado de forma independente do robô de busca |
| `OAI-SearchBot` | OpenAI | Exibir páginas na busca do ChatGPT | Quem se exclui sai das respostas de busca; links de navegação podem continuar |
| `ChatGPT-User` | OpenAI | Acessos pedidos por um usuário | robots.txt "pode não se aplicar" |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Conteúdo que pode contribuir para o treinamento | Há suporte a `Crawl-delay` |
| `Claude-SearchBot` | Anthropic | Melhorar resultados de busca | Bloquear pode reduzir a visibilidade |
| `Claude-User` | Anthropic | Buscar páginas para responder a um usuário | Bloquear impede essa recuperação |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Treinar futuros modelos Gemini e [grounding em produtos Gemini](https://developers.google.com/crawling/docs/google-extended); sem efeito na Pesquisa Google | Não tem user agent HTTP próprio; bloquear pode tirar você como fonte ali |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Resultados de busca do Perplexity | A empresa declara que não é usado para treinar modelos de base |
| `Perplexity-User` | Perplexity | Acessos pedidos por um usuário | A empresa declara que em geral ignora o robots.txt |

As linhas de acesso iniciado pelo usuário mostram o limite: o robots.txt não garante que uma página nunca será lida por uma máquina.

## Três coisas que o robots.txt não faz

- **Não é segurança.** A [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) diz que essas regras não são uma forma de autorização de acesso. Material privado fica atrás de um login.
- **Não remove páginas do Google.** O [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) diz que uma URL bloqueada ainda pode ser indexada se outros apontarem para ela. Para isso, use `noindex` ou senha.
- **Não traz de volta dados já coletados.** A Anthropic descreve o bloqueio do `ClaudeBot` como um sinal para excluir material **futuro** dos conjuntos de treinamento.

## A armadilha da ordem das regras

A RFC 9309 diz que vence a **regra correspondente mais longa** e que, quando um `Allow` e um `Disallow` são equivalentes, deve-se usar o `Allow`. Muita gente supõe que a primeira linha vence.

Passamos um mesmo arquivo pelo `urllib.robotparser`, da [biblioteca padrão do Python](https://docs.python.org/3/library/urllib.robotparser.html). Nele, `Disallow: /private/` vem antes de `Allow: /private/press/`:

| Python | Um robô de busca pode ler `/private/press/a`? |
| --- | --- |
| 3.9.6 | Não (vence a regra anterior) |
| 3.15.2 | Sim (correspondência mais longa) |

Testamos apenas essas duas versões, no macOS. A lição prática: não confie em um verificador antes de saber como ele compara as regras. Para ficar seguro nas duas leituras, coloque a linha `Allow` específica **antes** do `Disallow` amplo.

## Teste o seu arquivo em cinco minutos

O script abaixo usa só a biblioteca padrão. Substitua `ROBOTS` pelo seu arquivo e rode `python3 check_robots.py`. A coluna `rfc` é um verificador curto que escrevemos a partir da RFC 9309 (suficiente para `*` e `$`). A coluna `stdlib` é o que o seu Python responder.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

O que observar no arquivo de exemplo (seus valores dependem das suas regras): `GPTBot` deve ser `False` em todos os caminhos, e `OAI-SearchBot` deve ser `True` em `/guide/`. Se as duas colunas divergirem, o resultado do seu arquivo depende de quem o lê, então reordene as linhas.

Um erro fácil: quando um robô tem grupo próprio, ele usa **apenas** esse grupo e não soma as regras de `*`. No exemplo, o `GPTBot` está bloqueado em tudo, então nada se perde. Se criar um grupo só para adicionar `Crawl-delay`, copie para ele as suas linhas `Disallow`.

## Você precisa de llms.txt?

O [llms.txt](https://llmstxt.org/) é uma **proposta** publicada em setembro de 2024: um arquivo Markdown, em geral na raiz do site, com um título H1 obrigatório e, depois, resumo e listas de links opcionais. Ele não bloqueia nada.

Para a Pesquisa Google, a [documentação oficial](https://developers.google.com/search/docs/appearance/ai-features) diz que esses arquivos não são usados e não ajudam nem prejudicam o ranking. Trate-o como um extra para ferramentas que decidam lê-lo, não como truque de SEO.

## Para se aprofundar

Depois de publicar, abra `https://example.com/robots.txt` (com o seu domínio) e confirme que o servidor devolve o texto certo. Pela RFC 9309, crawlers não deveriam usar uma cópia em cache por mais de 24 horas, a menos que o arquivo esteja inacessível, e a OpenAI observa que mudanças na busca levam cerca de 24 horas.

Depois, leia os logs do servidor. Uma string de user-agent pode ser falsificada, então, se você filtrar no firewall, compare o endereço IP com as listas que a empresa publica (OpenAI e Perplexity publicam). A Anthropic observa que o bloqueio por IP pode não preservar a sua exclusão de forma confiável.

Leitura relacionada: [como usar IA com segurança](@guide:safety), [o que são tokens](@guide:tokens), [o que é MCP](@guide:mcp), configurações de privacidade em IA e [alucinações de IA](@guide:hallucination).

→ [Você precisa de um agente de IA? Árvore de decisão](@guide:agents)

## Perguntas frequentes

### Bloquear o GPTBot me custa tráfego do ChatGPT?

A OpenAI documenta `GPTBot` e `OAI-SearchBot` como configurações independentes. Bloquear o primeiro e permitir o segundo é uma configuração válida.

### Bloquear o Google-Extended prejudica o ranking no Google?

O Google descreve o `Google-Extended` como um token de controle, separado do `Googlebot`, que atende a Pesquisa. Não bloqueie o `Googlebot` se quiser continuar no Google.

### E se eu quiser bloquear todos os robôs de IA?

A tabela cobre só OpenAI, Anthropic, Google e Perplexity. Adicione esses nomes a um grupo com `Disallow: /`, além de outros que achar nos logs; o robots.txt não garante o bloqueio de todos os robôs de IA. Você abre mão de citações na busca com IA, e acessos iniciados por usuários ainda podem acontecer.

### Com que frequência devo revisar o arquivo?

A cada poucos meses. As empresas podem criar novos nomes de robôs, e um nome que você não listou cai no grupo `*`.
