---
id: ai-interview-practice
title: Treine uma entrevista de emprego com IA
seo_title: Treine uma entrevista de emprego com IA
description: Ensaie uma entrevista com IA: monte um banco de histórias, faça uma simulação com uma pergunta por vez e confira as respostas com um script offline.
order: 233
category: workflows
tags: entrevista simulada|treino de entrevista com IA|busca de emprego
tagkeys: interview-practice|mock-interview|job-search
flow: Leia a vaga>Escreva histórias reais>Faça uma simulação>Confira as respostas>Repita em voz alta
glance: Tempo=cerca de uma noite|Você precisa de=uma vaga e 4 histórias reais|Risco=respostas decoradas ou inventadas
anchors: treinar entrevista de emprego com IA|entrevista simulada com IA|prompt para treinar entrevista|prática do método STAR
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Iniciante
value: Um prompt de entrevistador simulado para copiar e um verificador offline executável que aponta partes STAR ausentes, respostas só com "nós" e números que você não consegue comprovar.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Você tem uma entrevista daqui a alguns dias, ninguém livre para ensaiar e a sensação de que suas respostas vão sair na ordem errada. Você pode **treinar uma entrevista de emprego com IA** assim: entregue a descrição da vaga, peça que ela faça o papel de entrevistador com uma pergunta por vez, responda em voz alta e só depois peça comentários. Use apenas histórias verdadeiras. A IA é um parceiro de treino, não um juiz de se você será contratado.

Este miniprojeto leva cerca de uma noite. No fim, você tem um pequeno banco de histórias, a transcrição de uma entrevista simulada e um script que confere suas respostas escritas.

## O que você vai construir

| Peça | O que é | Pronta quando |
| --- | --- | --- |
| Lista de perguntas | Perguntas tiradas da vaga | Cada uma se liga a um requisito |
| Banco de histórias | Quatro exemplos reais da sua vida | Cada um tem quatro partes curtas |
| Sessão simulada | Um chat que faz uma pergunta por vez | Você respondeu cinco em voz alta |
| Verificador | Um script Python offline | Todo alerta foi corrigido ou explicado |

Seu currículo é outro trabalho. Se ele ainda precisa de ajustes, faça isso primeiro com o guia de [edição honesta de currículo com IA](@guide:ai-resume-builder). Aqui só treinamos falar sobre o que já é verdade.

## Passo 1: transforme a vaga em perguntas

Copie a descrição da vaga em um chat novo com este pedido:

```text
Aqui está uma descrição de vaga. Liste as cinco habilidades que ela pede com mais clareza.
Para cada uma, cite as palavras da vaga e depois faça uma pergunta
de entrevista que a teste. Não invente requisitos.
```

Confira você mesmo as citações com a vaga. Um modelo pode acrescentar um requisito que parece típico, mas não está lá, o que é uma forma de [alucinação de IA](@guide:hallucination). Acrescente também as perguntas básicas: por que esta função, por que você está saindo ou tem tempo livre e o que gostaria de perguntar a eles.

## Passo 2: escreva um banco de histórias antes de conversar

Muitas perguntas de entrevista pedem um exemplo. Uma estrutura comum é a STAR. O [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) a descreve assim:

- **Situação:** o contexto que você enfrentou.
- **Tarefa:** pelo que você era responsável.
- **Ação:** os passos específicos que você deu.
- **Resultado:** o que aconteceu e o que você aprendeu.

A mesma página sugere ajustar os exemplos à descrição da vaga e recorrer ao trabalho, à casa ou ao voluntariado. O [escritório de carreiras do MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) sugere preparar de três a cinco histórias adaptáveis. Também sugere gastar a maior parte da resposta nas suas ações, com cerca de 60 por cento como referência, e dizer "eu" para a sua parte.

Escreva cada história como quatro notas curtas, não como um roteiro decorado. Se você não tem trabalho remunerado, use um projeto de curso, um clube ou uma responsabilidade familiar. Se um resultado não tem número, diga em palavras o que mudou. Nunca invente um.

## Passo 3: faça a entrevista simulada

Cole isto em um chat novo e depois acrescente a vaga e suas notas:

```text
Atue como entrevistador para a vaga abaixo.
Regras:
1. Faça UMA pergunta, pare e espere minha resposta.
2. Depois da resposta, faça uma pergunta de acompanhamento que explore um ponto fraco.
3. Não elogie, reescreva nem dê nota até eu digitar FEEDBACK.
4. Nunca acrescente fatos à minha experiência.
5. Depois de cinco perguntas, dê o retorno: cite minhas palavras,
   aponte o que ficou confuso e pergunte o que está faltando.
Vaga: [cole]
Minhas notas de histórias: [cole, sem nomes]
```

Dar um papel e instruções claras e específicas segue o [conselho da Anthropic sobre prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), e a ideia vale para outros assistentes. Qualquer assistente de chat pode tentar. Se ele ainda fizer três perguntas de uma vez, repita a regra 1. Para entender por que a redação muda o comportamento, veja [como escrever prompts melhores](@guide:prompts).

Responda em voz alta com um cronômetro e depois digite ou dite mais ou menos o que você disse. Ler na tela uma resposta polida treina a habilidade errada. Um modo de voz ajuda, se a sua ferramenta tiver, mas confira as configurações de privacidade dele separadamente.

## Passo 4: confira suas respostas offline

Um script não sabe dizer se uma história convence. Ele consegue pegar lacunas mecânicas sem enviar nada para lugar nenhum. Salve isto como `interview_check.py` e rode `python3 interview_check.py`. A história de exemplo é **inventada para demonstrar o código**. Troque pela sua. Atenção: o padrão `[a-z0-9']+` e a contagem de "i" e "we" só servem para texto em inglês; em português, ele quebra palavras com acentos ou cedilha, distorce as contagens e não compara "eu" com "nós".

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

Ele imprime:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

A velocidade de fala de 130 palavras por minuto e o limite de dois minutos são premissas deste exercício, não padrões. Cronometre-se uma vez e mude os valores. A linha de 40 por cento é de propósito mais frouxa que o guia do MIT, então só marca partes de ação claramente fracas.

## Passo 5: peça um retorno que dê para usar

Digite FEEDBACK e depois cobre detalhes:

```text
Para cada uma das minhas respostas: cite uma frase que ficou confusa,
diga que parte da pergunta eu não respondi e me faça
uma pergunta cuja resposta a deixaria mais forte.
Não escreva uma resposta-modelo.
```

Pedir perguntas em vez de uma resposta-modelo mantém as palavras como suas. Se o assistente reescrever mesmo assim, compare linha por linha e apague toda afirmação que você não deu a ele.

Trate com cuidado comentários sobre tom ou confiança. Um chat de texto não ouviu sua voz. Grave-se no celular e ouça uma vez prestando atenção à velocidade, aos vícios de linguagem e aos finais que somem.

## Passo 6: repita em uma forma mais difícil

Faça uma segunda rodada com mudanças:

1. Tire suas notas da vista.
2. Peça à IA que misture a ordem das perguntas.
3. Peça uma pergunta sobre um erro que você cometeu.
4. Peça uma pergunta que você não sabe responder e treine dizer isso com honestidade.
5. Termine fazendo suas duas perguntas sobre a função.

Para o "não sei", um padrão simples funciona: diga o que você não sabe, o que sabe de parecido e como descobriria.

## Proteja sua privacidade

Remova endereço, telefone, números de documentos e nomes de outras pessoas antes de colar. Deixe de fora tudo o que seu empregador atual ou antigo consideraria confidencial. No ChatGPT, a [página de controles de dados da OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) descreve uma configuração para impedir que novas conversas sejam usadas em treinamento e uma opção de chat temporário. Outras ferramentas são diferentes, então confira cada uma. O [checklist de configurações de privacidade](@guide:ai-privacy-checklist) e o [checklist de uso seguro de IA](@res:safety) cobrem o resto.

## Para se aprofundar

**Peça um entrevistador cético.** Um modelo amigável pode aceitar respostas vagas. Mande-o perguntar "o que exatamente você fez?" sempre que uma ação não estiver clara.

**Compare duas sessões.** Use as mesmas cinco perguntas com um dia de intervalo. Anote quais perguntas de acompanhamento ainda pegam você.

**Treine o idioma da entrevista.** Se ela for em uma segunda língua, responda nesse idioma e peça correções depois da rodada, não durante.

**Conheça os limites.** A IA não sabe como este empregador pontua, e informações públicas que ela afirme sobre uma empresa podem estar desatualizadas ou erradas. Verifique nas páginas da própria empresa. Um amigo, mentor ou orientador de carreira percebe coisas que um chat não percebe.

## Principais pontos

- Escreva histórias verdadeiras primeiro e deixe a IA questioná-las.
- Uma pergunta por vez, respondida em voz alta, retorno depois.
- Remova números que você não consegue comprovar.
- Pare antes que as respostas soem decoradas.

Se a simulação expôs uma lacuna de habilidade, planeje-a com o [roteiro de aprendizado de 30 dias](@guide:ai-learning-roadmap). Para mais formatos de prompt reutilizáveis, veja a [folha de modelos de prompt](@res:prompts).

## Perguntas frequentes

### A IA pode dizer se vou passar na entrevista?

Não. Ela não conhece os outros candidatos nem como o empregador decide. Use-a para achar respostas confusas.

### Treinar com IA é trapaça?

Ensaiar antes é preparação. Usar ajuda escondida durante uma entrevista ao vivo é diferente, então siga as regras do empregador.

### Devo decorar a melhor resposta?

Não. O National Careers Service aconselha falar com naturalidade, e o MIT desaconselha roteiros decorados. Lembre-se dos pontos, não das frases.

### E se eu tiver pouca experiência de trabalho?

Use exemplos reais de estudo, voluntariado ou casa e diga com clareza de onde vêm.
