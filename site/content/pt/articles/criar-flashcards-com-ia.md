---
id: ai-flashcards
title: Como criar flashcards e um plano de estudos com IA
seo_title: Criar flashcards e plano de estudos com IA
description: Use IA para transformar anotações em flashcards conferidos, exporte para o Anki e monte um plano de revisão espaçada com um script em Python.
order: 225
category: workflows
tags: cartões de estudo|estudo|estudantes
tagkeys: flashcards|study|students
flow: Escolha as anotações>Peça cartões com citações>Confira cada cartão>Importe>Agende as revisões
glance: Todo cartão precisa de=uma citação das anotações|Formato=texto separado por tabulações|Plano=revisões espaçadas e recordação ativa
anchors: criar flashcards com IA|gerador de flashcards com IA|plano de estudos com IA|anotações para cartões do Anki
sources: Manual do Anki: importação de arquivos de texto|https://docs.ankiweb.net/importing/text-files.html;;Manual do Anki: fundamentos|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Ajuda do Gemini Notebook: flashcards e testes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Iniciante
value: Um script executável que rejeita cartões de IA sem apoio nas suas anotações, exporta um arquivo de texto para o Anki e encaixa rodadas de revisão antes da data da prova.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

A IA consegue transformar uma pilha de anotações em flashcards confiáveis? Sim, se você tratar o resultado como rascunho. O caminho curto para **criar flashcards com IA** é: dê a ela apenas as suas anotações, peça um fato por cartão mais a frase exata que o sustenta, rejeite todo cartão cuja frase não esteja nas anotações, leia você o resto e distribua as revisões pelos dias antes da prova. A IA poupa digitação. Lembrar continua sendo com você.

Este guia trata só dos cartões e do calendário de revisão. Para saber o que é permitido na escola e onde a IA não deve pensar por você, leia antes [IA para estudantes](@guide:ai-tools-for-students).

## O que a pesquisa diz sobre estudar com cartões

Flashcards são úteis porque obrigam você a recuperar uma resposta em vez de lê-la de novo. Em um [artigo da American Educator que resume uma revisão de pesquisas](https://www.aft.org/ae/fall2013/dunlosky), John Dunlosky classifica os testes de prática e a prática distribuída (espalhar o estudo no tempo) entre as estratégias mais eficazes e relata que reler tem efeitos inconsistentes. O [manual do Anki](https://docs.ankiweb.net/background.html) se baseia nas mesmas duas ideias, que chama de recordação ativa e repetição espaçada.

Essa pesquisa é sobre como as pessoas estudam. Não é sobre cartões escritos por IA e não promete nota.

## Passo 1: escolha uma fonte pequena

Pegue uma aula ou uma seção de um capítulo. Uma fonte curta é fácil de conferir, e conferir é a parte lenta. Use suas próprias anotações ou material que você tem permissão para enviar. Remova nomes, números de matrícula e dados de outras pessoas; o [checklist de uso seguro de IA](@res:safety) trata disso. O tratamento de dados pessoais de um site é descrito na política dele, como a nossa na [página de privacidade](@page:privacy).

Se a sua fonte é um PDF longo, [resumi-lo com IA](@guide:ai-summarize-documents) pode ajudar a decidir qual parte importa. Faça os cartões a partir do texto original, não do resumo, para que os erros não se acumulem.

## Passo 2: peça cartões que você consiga conferir

```text
Crie flashcards a partir das anotações entre os marcadores. Não use mais nada.
Regras:
- Um fato por cartão. Resposta com 15 palavras ou menos.
- Acrescente um terceiro campo: uma citação exata das anotações que sustente a resposta.
- Pule tudo o que as anotações não dizem. Não preencha lacunas.
- Escreva as linhas assim: pergunta | resposta | citação
INÍCIO DAS ANOTAÇÕES
(cole suas anotações)
FIM DAS ANOTAÇÕES
```

A citação é a parte importante. Ela transforma “isso é verdade?” em “essa frase está nas minhas anotações e diz isso?”. A primeira metade um script consegue conferir. A segunda precisa de você.

Outro caminho é uma ferramenta ancorada nas fontes. Segundo a [página de ajuda do Google](https://support.google.com/gemininotebook/answer/16958963?hl=en), o Gemini Notebook (antigo NotebookLM) pode gerar flashcards a partir das fontes que você envia, permite definir a dificuldade e excluir cartões e oferece download em CSV. O download pode ser bloqueado em algumas fontes restritas. Veja o [tutorial do NotebookLM](@guide:notebooklm-guide). Ancorar nas fontes reduz o risco de [conteúdo inventado](@guide:hallucination); não elimina a sua revisão.

## Passo 3: confira os cartões, exporte e planeje as revisões

Salve isto como `cards.py` e execute `python3 cards.py`. Ele usa apenas a biblioteca padrão. As anotações e os seis cartões de rascunho são **dados de exemplo que escrevi à mão**; nenhum modelo os produziu. Copie a sua resposta para `DRAFT` como tuplas de pergunta, resposta e citação.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Ele imprime o seguinte (as tabulações entre pergunta e resposta aparecem como espaços):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Três cartões sobrevivem. O cartão 4 cita uma frase que não existe nas anotações. O cartão 5 repete uma pergunta. O cartão 6 coloca coisa demais em uma só resposta.

## O que o script não consegue pegar

Um cartão pode citar suas anotações perfeitamente e ainda estar errado. A citação pode não sustentar a resposta, a pergunta pode ser ambígua ou as próprias anotações podem conter um erro. Leia cada cartão mantido e percorra este checklist:

- A citação responde mesmo a esta pergunta?
- Existe só uma resposta razoável?
- Você entenderá a pergunta daqui a um mês, sem a aula aberta?
- É um fato só, e não uma lista de cinco?
- A fórmula, a data ou o nome batem com o seu livro?

| Cartão fraco | Problema | Cartão melhor |
| --- | --- | --- |
| “Fale sobre tokens” | Sem resposta clara | “O que é um token?” |
| “Um embedding é uma lista de números?” | Sim ou não fácil de chutar | “Do que é feito um embedding?” |
| “Liste todas as propriedades da janela de contexto” | Fatos demais | Um cartão por propriedade |

## Passo 4: importe em um aplicativo de flashcards

A saída do script é um arquivo de texto separado por tabulações com duas linhas de cabeçalho. Para gravá-lo em disco, salve o resultado de `to_anki(good)` com codificação UTF-8, por exemplo `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

O [manual do Anki sobre importação de texto](https://docs.ankiweb.net/importing/text-files.html) diz para usar um arquivo de texto simples em UTF-8 e documenta linhas de cabeçalho como `#separator` e `#html` para o Anki 2.1.54 e posteriores. Diz também que o Anki usa o primeiro campo para achar duplicatas e, por padrão, atualiza uma nota correspondente do mesmo tipo. Confira as opções de importação antes de confirmar, especialmente se você já tem um baralho.

Papel também funciona. Escreva a pergunta de um lado e a resposta do outro.

## Passo 5: monte o plano de estudos

A função `plan` dá quatro rodadas a cada tópico. Cada rodada seguinte vem pelo menos 1, depois 3 e depois 7 dias após a anterior, com no máximo três itens por dia. **Esses intervalos são um exemplo que eu escolhi, não um resultado de pesquisa.** Mude-os para caber no seu calendário. O que as fontes acima sustentam é que as revisões são espalhadas e exigem recordar a resposta.

Se a prova está perto demais, a função lista o que não cabe em vez de esconder. Aí decida: menos tópicos, menos rodadas ou mais itens por dia. Ela preenche os dias na ordem da sua lista de tópicos, então coloque primeiro os mais difíceis ou de maior peso.

Se você usa um aplicativo com seu próprio agendador de repetição espaçada, deixe o aplicativo cuidar do momento de cada cartão. Use o calendário apenas para matéria nova e provas anteriores.

Você também pode pedir que um assistente rascunhe o plano, mas dê a ele os fatos e depois confira as contas:

```text
Data da prova: <data>. Dias de estudo e minutos: <lista>.
Tópicos com a minha autoavaliação de 1 a 5: <lista>.
Rascunhe um plano que revisite cada tópico em dias separados e comece pela recordação ativa.
Liste o que não couber. Não suponha tempo extra.
```

## Uma sessão que aproveita bem os cartões

1. Leia a pergunta e diga ou escreva a resposta antes de virar.
2. Marque com honestidade. “Eu teria acertado” conta como erro.
3. Se errou, abra as anotações originais na frase citada.
4. Reescreva o cartão que confundiu você em vez de decorar o texto dele.
5. Termine resolvendo um problema ou explicando uma ideia sem nenhum cartão.

O último passo importa porque cartões cobrem fatos pequenos. Redações, demonstrações e resolução de problemas precisam de prática no próprio formato.

## Para se aprofundar

**Unicode e espaçamento.** O script normaliza o texto e ignora maiúsculas e espaços repetidos antes de comparar citações. Ele ainda rejeita uma citação com pontuação alterada. É de propósito: olhe o caso em vez de afrouxar a verificação.

**`#` no começo.** O manual do Anki diz que linhas que começam com `#` são tratadas como comentários. Se uma pergunta começa com esse caractere, reformule antes de exportar.

**Citações curtas.** Uma citação de uma palavra passa no teste e prova pouco. Se isso for frequente, exija um tamanho mínimo.

**As duas direções.** Para vocabulário, talvez você queira termo para definição e definição para termo. Acrescente os pares invertidos depois de conferir e garanta que cada pergunta invertida ainda tenha uma só resposta.

**Guarde uma marca da fonte.** Acrescente o capítulo ou a página a cada cartão para achar o trecho depois.

**Regras do curso.** Alguns cursos restringem o envio de material de aula a serviços online. Pergunte antes de enviar e veja a [divulgação de conteúdo de IA](@page:ai) deste site sobre como rotulamos o nosso próprio uso.

## Principais pontos

- Dê à IA apenas suas anotações e peça uma citação de apoio em cada cartão.
- Rejeite por script os cartões sem apoio e leia você o resto.
- Um fato por cartão, com uma resposta clara.
- Distribua as revisões por vários dias e responda antes de olhar.
- Trate os intervalos de revisão como ajustáveis, não como regra.

## Perguntas frequentes

### Flashcards feitos por IA são precisos?

Não automaticamente. Eles podem distorcer uma fonte ou acrescentar coisas que ela nunca disse. A checagem de citações pega fontes ausentes e a sua leitura pega as erradas.

### Quantos cartões devo fazer?

Não há número universal. Faça quantos conseguir conferir e de fato revisar. Apague os que cobram detalhes que o seu curso não exige.

### Preciso do Anki?

Não. Qualquer aplicativo de flashcards, uma planilha ou papel serve. O arquivo de texto aqui segue o formato de importação documentado pelo Anki.

### A IA pode planejar toda a minha revisão?

Ela pode rascunhar. Você conhece suas horas reais e seus pontos fracos, então edite e refaça o plano após cada simulado.

Próximo passo: pegue dez frases das suas anotações mais recentes e faça cinco cartões. Se quiser também uma folha para imprimir, o [criador de planos de aula e fichas](/pt/apps/worksheet-maker/) permite digitar em um documento as perguntas já conferidas.
