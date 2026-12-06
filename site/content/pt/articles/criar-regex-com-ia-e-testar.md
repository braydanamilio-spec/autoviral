---
id: ai-regex
title: Escreva uma regex com IA e teste antes de usar
description: Peça uma regex à IA do jeito certo e teste em Python: casos que devem casar e falhar, armadilhas escondidas e um limite de tempo para padrões lentos.
order: 224
category: prompting
tags: regex|programação com IA|qualidade de IA
tagkeys: regex|ai-coding|ai-testing
flow: Descreva o formato>Liste exemplos>Peça um padrão>Rode os testes>Cronometre o pior caso
glance: Peça com=exemplos para casar e rejeitar|Verifique com=re.fullmatch|Atenção a=retrocesso lento
anchors: escrever regex com IA|gerador de regex com IA|testar uma regex|regex a partir de um prompt
sources: Documentação do Python: módulo re|https://docs.python.org/3/library/re.html;;OWASP: negação de serviço por expressões regulares|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: boas práticas de prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Iniciante
value: Um conjunto de testes executável, só com a biblioteca padrão, mostrando uma regex plausível que aceita duas entradas que deveria rejeitar, além de um teste com limite de tempo que pega um padrão descontrolado.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

Essa linha parece um padrão correto para um código de pedido como `ORD-2026-0042`. Em Python com `re.match`, ela também aceita o código seguido de uma quebra de linha, e um código digitado com algarismos indo-arábicos orientais. Então a resposta curta para **como escrever uma regex com IA** é esta: dê à IA o formato exato mais exemplos que devem casar e que não devem casar, peça um padrão para a sua linguagem e rode esses exemplos como testes antes que o padrão toque dados reais. Cronometre-o também com uma entrada longa que quase casa.

Este guia constrói esse teste em um único arquivo Python. Usa apenas a biblioteca padrão e não precisa de rede.

## Por que uma regex da IA precisa de teste

Uma expressão regular é densa. Um caractere muda o que ela aceita, e um padrão errado geralmente não gera erro nenhum. Ele só deixa entrar dados ruins, ou descarta dados bons. Um assistente de IA pode produzir um padrão que se lê bem e ainda assim não cumpre as suas regras, do mesmo jeito que pode afirmar um [fato errado com confiança](@guide:hallucination). Ele não tem como conhecer regras que você nunca contou.

A boa notícia é que uma regex é uma das coisas mais fáceis de verificar. Para qualquer entrada, a resposta é sim ou não. Você não precisa confiar na explicação que vem com o padrão. Você precisa de casos.

## Passo 1: escreva as regras antes do prompt

Reserve um minuto e escreva o formato em frases simples. Para o código de pedido:

- Começa com as letras maiúsculas `ORD`.
- Depois um hífen, quatro dígitos, um hífen e quatro dígitos.
- Dígitos significa apenas de 0 a 9.
- Nada pode vir antes ou depois, incluindo espaços e quebras de linha.

Depois liste exemplos dos dois lados. As rejeições importam mais, porque um padrão que aceita tudo passa em todos os exemplos positivos.

| Entrada | Deve casar? | Regra que testa |
| --- | --- | --- |
| `ORD-2026-0042` | Sim | Caso normal |
| texto vazio | Não | Nada digitado |
| `ORD-2026-42` | Não | Poucos dígitos |
| `ORD-2026-00421` | Não | Dígitos demais |
| `ord-2026-0042` | Não | Minúsculas |
| `ORD-2026-0042` mais um espaço | Não | Caracteres no final |
| `ORD-2026-0042` mais uma quebra de linha | Não | Quebra de linha final |
| Algarismos indo-arábicos orientais | Não | "Dígito" mais amplo que 0-9 |

## Passo 2: pergunte à IA

Diga qual linguagem ou ferramenta vai executar o padrão, porque os dialetos de regex são diferentes. Um padrão escrito para JavaScript pode se comportar de outro modo em Python, em um banco de dados ou em um editor de texto.

```text
Escreva uma expressão regular para Python 3, usada com re.fullmatch.
Formato: ORD, hífen, 4 dígitos, hífen, 4 dígitos. Os dígitos são apenas ASCII 0-9.
Deve casar: ORD-2026-0042, ORD-1999-0000
NÃO deve casar: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (espaço no final)
Evite repetição aninhada. Explique cada parte em uma linha.
Depois liste mais cinco entradas que poderiam quebrar o seu padrão.
```

O [guia de prompting da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) descreve os exemplos como uma das formas mais confiáveis de direcionar a saída, e sugere pedir ao modelo que confira a resposta contra critérios de teste. Isso ajuda, mas o modelo conferindo a si mesmo não é um teste. A última linha do prompt é só uma fonte de ideias para mais casos. Decida você a resposta esperada de cada um. Para saber mais sobre como estruturar pedidos, veja [como escrever prompts melhores](@guide:prompts), ou rascunhe um no [criador de prompts de IA](/pt/apps/prompt-builder/).

Não cole registros reais de clientes como exemplos. Invente valores com o mesmo formato, como o [checklist de uso seguro de IA](@res:safety) aconselha para dados privados em geral.

## Passo 3: rode os testes

No arquivo abaixo, `DRAFT` é um padrão **escrito à mão para ilustrar uma primeira resposta plausível**. Nenhum modelo o produziu, e ele não diz nada sobre nenhum produto. Substitua-o pelo que o seu assistente devolver. Salve o arquivo como `regex_test.py` e rode `python3 regex_test.py`.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Ele imprime:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

A execução leva cerca de dois segundos porque o padrão arriscado é interrompido pelo limite de tempo.

## Passo 4: leia as duas falhas

**A quebra de linha.** A [documentação do Python](https://docs.python.org/3/library/re.html) diz que `$` casa no fim da string, ou logo antes de uma quebra de linha no fim. Assim, `^...$` com `re.match` aceita um código que traz uma quebra de linha. `re.fullmatch` exige que a string inteira case, que é o que um validador precisa.

**Os dígitos.** A mesma documentação diz que, em padrões de texto, `\d` casa com qualquer dígito decimal Unicode, não apenas de 0 a 9. Escreva `[0-9]`, ou passe a flag `re.ASCII`, quando um sistema adiante espera dígitos simples.

Nenhuma das falhas aparece quando você testa só o caso normal. As duas surgem porque a lista de casos foi escrita a partir das regras, não do padrão.

Se você realmente quer dígitos Unicode, mude o valor esperado na lista de casos. O teste registra a sua decisão; não decide por você.

## Passo 5: cronometre o pior caso

Alguns padrões são corretos e ainda assim perigosos. Muitos motores de regex funcionam por retrocesso (backtracking): quando um casamento falha, eles tentam outras formas de dividir o texto. A [página da OWASP sobre ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) explica que, para certos padrões, o número de caminhos cresce exponencialmente com o tamanho da entrada. O sinal de alerta é um grupo repetido que contém outra repetição, ou alternativas sobrepostas, como `(a+)+$`.

`(\w+\s?)+` tem esse formato. O espaço é opcional, então uma sequência de letras pode ser dividida entre as rodadas do grupo de um número enorme de maneiras. Com 40 letras seguidas de `!`, o casamento não terminou nos dois segundos permitidos. A reescrita `\w+(?:\s\w+)*` exige um separador antes de cada nova palavra, o que remove a ambiguidade.

Os dois padrões não são idênticos. O arriscado aceita um espaço no final e o mais seguro não. Sempre que substituir um padrão por velocidade, rode de novo os casos de casar e rejeitar para ver o que mais mudou.

Um teste com limite de tempo é uma evidência sobre as entradas que você testou, não uma prova. Teste sequências longas de cada classe de caracteres que o seu padrão repete, cada uma terminando em um caractere que force a falha.

## Peça um conserto, não um novo palpite

Quando um caso falhar, envie de volta o padrão, a entrada que falhou, o que aconteceu e o que você esperava:

```text
Padrão: ^ORD-\d{4}-\d{4}$  usado com re.match
Entrada: "ORD-2026-0042\n"  obtido: casou  esperado: não casar
Corrija apenas isso e explique qual parte causou o problema.
```

Depois do conserto, rode **todos** os casos novamente. Um conserto para uma entrada pode quebrar outra. É o mesmo hábito de [testar um prompt antes de mudá-lo](@guide:llm-eval), só que mais barato, porque a avaliação é exata.

Mantenha os casos junto do código. Quando alguém editar o padrão mais tarde, as regras antigas continuarão sendo verificadas. Se você usa um assistente de programação dentro do projeto, o [guia de Claude Code para iniciantes](@guide:claude-code) mostra como deixá-lo rodar um arquivo desses para você; leia as mudanças que ele fizer nos casos com o mesmo cuidado das mudanças no padrão.

## Quando a regex é a ferramenta errada

Use um parser ou uma biblioteca quando a entrada tiver aninhamento ou uma gramática publicada, como HTML, JSON ou CSV com campos entre aspas. Para datas, um padrão pode checar o formato, mas não perceber que 30 de fevereiro não existe; interprete o valor com `datetime`. Para endereços de e-mail, uma checagem folgada do formato mais uma mensagem de confirmação diz mais do que um padrão longuíssimo.

## Para se aprofundar

**Escape.** Escreva padrões Python como strings brutas, `r"..."`, para que as barras invertidas cheguem intactas ao motor de regex. Se montar um padrão a partir de texto do usuário, passe esse texto por `re.escape`.

**Limites de tamanho.** Verifique o tamanho da entrada antes de casar. É um limite barato para o estrago que um padrão lento pode causar, embora padrões exponenciais também possam travar com entradas curtas, como mostra o caso das 40 letras.

**Entradas aleatórias.** Além dos casos escolhidos à mão, gere muitas strings com os caracteres que o seu formato usa e compare a regex com uma segunda checagem mais simples escrita com `split` e `isdigit`. Lembre que `isdigit` também aceita dígitos não ASCII, então teste `isascii` também.

**Outros motores.** Este script de testes verifica apenas o comportamento do Python. Se o padrão for rodar em um navegador ou em um banco de dados, rode os mesmos casos lá.

## Principais lições

- Escreva as regras e os casos de rejeição antes de ler o padrão da IA.
- Valide com `re.fullmatch`, e use `[0-9]` quando quiser dizer dígitos ASCII.
- Trate repetição aninhada ou sobreposta como motivo para rodar um teste com limite de tempo.
- Rode todos os casos de novo depois de qualquer mudança, por menor que seja.
- Mantenha o arquivo de teste junto do código que usa o padrão.

## Perguntas frequentes

### Posso confiar em uma regex que a IA explica com clareza?

Não só pela explicação. Uma explicação clara pode descrever o que o autor pretendia e não o que o motor faz. Rode casos.

### Quantos casos de teste são suficientes?

Não há um número fixo. Cubra cada regra com pelo menos uma entrada que quebre só aquela regra, além da entrada vazia, caracteres extras nas duas pontas e um quase casamento longo.

### É seguro colar meus dados no prompt?

Use valores inventados com o mesmo formato. Leia os termos de dados do serviço antes de compartilhar qualquer coisa real, e veja como este site usa IA na [página sobre conteúdo gerado com IA](@page:ai).

### E se eu não uso Python?

O método é o mesmo: uma lista de entradas com resultados esperados, executada no motor que vai usar o padrão.

Próximo passo: pratique com um formato do seu próprio trabalho. Você terminou quando conseguir dizer qual regra cada caso rejeitado protege.
