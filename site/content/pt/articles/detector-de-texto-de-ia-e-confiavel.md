---
id: ai-writing-detectors
title: Confiabilidade dos detectores de texto de IA: o que a nota prova
seo_title: Detector de texto de IA: dá para confiar?
description: Um detector de texto de IA dá uma estimativa, não uma prova. Veja o que os testes acharam, o peso dos falsos positivos e como revisar com justiça.
order: 235
category: basics
tags: detectores de IA|falsos positivos|integridade acadêmica
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Obtenha uma pontuação>Trate como pista>Reúna outras evidências>Converse com o autor>Decida com justiça
glance: Uma pontuação é=uma estimativa, não uma prova|Principal risco=acusar um autor de verdade|Evidências melhores=rascunhos, fontes, conversa
anchors: detector de texto de IA|detectores de IA são precisos|falso positivo em detector de IA|confiabilidade da detecção de texto de IA
sources: OpenAI: classificador para indicar texto escrito por IA|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;Ajuda da OpenAI: professores e conteúdo gerado por IA|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff e colegas: testes de ferramentas de detecção|https://arxiv.org/abs/2306.15666;;Liang e colegas: detectores GPT e escritores não nativos|https://arxiv.org/abs/2304.02819;;Universidade de Sydney: uso responsável de IA para estudantes|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Universidade Vanderbilt: desativação do detector de IA do Turnitin|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Iniciante
value: Uma calculadora executável de taxa-base que mostra quantos alertas atingem autores reais com taxas de erro supostas, além de um checklist de revisão justa.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

26% e 9%. Esses são os números que a OpenAI publicou sobre o próprio classificador em um conjunto de testes em inglês. Ele rotulou 26% dos textos escritos por IA como “likely AI-written” (provavelmente escrito por IA) e deu esse mesmo rótulo a 9% dos textos escritos por pessoas. A OpenAI retirou a ferramenta em 20 de julho de 2023, citando sua baixa taxa de acerto.

Era uma ferramenta antiga, então os números não descrevem todo produto de hoje. A lição continua valendo: um **detector de texto de IA** devolve um palpite sobre um texto. Ele não observa quem escreveu. Use a pontuação como motivo para olhar melhor, nunca como a própria prova.

## O que um detector pode e não pode saber

Um detector lê o texto pronto e compara os padrões dele com os que aprendeu a partir de exemplos. Ele não estava lá quando o texto foi escrito. Não vê os rascunhos, as anotações nem o autor.

| Um resultado pode sugerir | Um resultado não mostra |
|---|---|
| A redação lembra um texto que a ferramenta considera feito por máquina | Quem digitou as palavras |
| Este trecho talvez mereça um segundo olhar | Que uma regra foi quebrada |
| A estimativa da ferramenta para esta versão do texto | Se a ajuda de IA era permitida nesta tarefa |
| Nada certo quando a pontuação é baixa | Que uma pessoa escreveu |

As duas últimas linhas são fáceis de esquecer. Um estudante pode ter usado uma ferramenta permitida e declarado isso. Uma pontuação baixa também não é certificado.

## O que os testes publicados encontraram

- **Um teste com várias ferramentas.** Weber-Wulff e colegas testaram 12 ferramentas públicas e dois sistemas comerciais em textos da era do ChatGPT. Concluíram que as ferramentas não eram precisas nem confiáveis e tendiam a rotular o texto como escrito por humanos.
- **Escritores não nativos.** Liang e colegas testaram vários detectores muito usados. Textos de quem não tem o inglês como língua nativa eram classificados sistematicamente, e de forma errada, como gerados por IA, enquanto textos de nativos eram identificados corretamente. Os autores pediram cautela em avaliações e em contextos educacionais.
- **A criadora do ChatGPT.** Um artigo de ajuda da OpenAI para professores diz que a pesquisa dela não mostrou que detectores sejam confiáveis o bastante para julgar estudantes. Avisa também que textos humanos às vezes são marcados como gerados por IA.
- **Entradas curtas e incomuns.** A OpenAI relatou que seu classificador não era confiável em textos curtos, era pior fora do inglês e não era confiável em código.

Esses estudos são de 2023. Ferramentas e modelos mudaram desde então, nos dois sentidos. Trate os resultados como evidência de tipos de falha conhecidos, não como um ranking atual. Em qualquer ferramenta que você considerar, pergunte em quais idiomas, tamanhos de texto e grupos de escritores a precisão anunciada foi testada.

## Por que uma taxa de erro pequena ainda machuca pessoas

Dois números importam. A **taxa de falsos positivos** é a parcela dos textos humanos que são marcados. A **taxa de detecção** é a parcela dos textos de IA que são marcados. Nenhuma delas diz a chance de um texto marcado específico ser mesmo de IA. Isso depende também de quão comum é o texto de IA no conjunto analisado.

A Universidade Vanderbilt fez essa observação ao desligar o detector de IA do Turnitin em 2023. Notou que o Turnitin alegava 1% de falsos positivos. Aplicada aos 75.000 trabalhos que a universidade havia enviado em 2022, essa taxa poderia significar cerca de 750 trabalhos rotulados de forma errada.

Você pode testar suas próprias suposições com este pequeno script. Todas as entradas são inventadas para ilustrar. Nenhuma mede algum produto.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

A saída é:

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

A ferramenta é idêntica nas três linhas. Só a proporção de texto de IA mudou. Na última linha, mais da metade dos autores marcados não fez nada disso. Na vida real você raramente conhece essa proporção, então não consegue calcular a chance para uma pessoa.

## Um jeito justo de lidar com um alerta

Para professores, editores e gestores, um alerta deve iniciar um processo, não encerrá-lo.

1. Anote a ferramenta, a data, o texto verificado e a redação exata do resultado.
2. Confira a regra que valia. A ajuda de IA era proibida, limitada ou permitida com declaração?
3. Abra as fontes citadas. Referências inventadas são algo que você pode verificar diretamente. Veja [por que a IA inventa coisas](@guide:hallucination).
4. Peça rascunhos, anotações ou histórico de versões, lembrando que nem todo mundo guarda isso.
5. Converse com o autor sobre o argumento e como ele foi construído. Deixe-o responder antes de qualquer decisão.
6. Siga o procedimento publicado, inclusive o recurso. Não baseie a conclusão só na pontuação.

A página para estudantes da Universidade de Sydney diz que a pontuação de um detector não é a única evidência usada nos casos de integridade. Outras instituições têm procedimentos próprios, então leia o seu.

Pense também na privacidade. Colar o trabalho de alguém em um site de terceiros o envia àquela empresa. A Vanderbilt listou o tratamento pouco claro de dados entre as preocupações. Veja primeiro as ferramentas aprovadas pela sua instituição e o [checklist de privacidade em IA](@guide:ai-privacy-checklist).

## Se o seu próprio texto foi marcado

Não entre em pânico nem invente nada. Pergunte qual ferramenta foi usada, o que o resultado dizia e que outras evidências existem. Reúna rascunhos, anotações, fontes e histórico de arquivos. Explique seu raciocínio em voz alta. Se você usou IA de qualquer forma, diga exatamente como.

Não passe seu texto por um detector atrás do outro, reescrevendo até a pontuação cair. Isso altera a evidência e não ensina nada sobre autoria. Para trabalhos futuros, conheça as regras do curso e guarde registros, como em [como usar IA em redações sem quebrar as regras](@guide:ai-essay-rules).

## Para se aprofundar

**Precisão não é um número só.** Uma ferramenta pode ser ajustada para marcar menos. Então acusa menos autores reais e deixa passar mais texto de IA. Um fornecedor que cita só um lado conta metade da história.

**Autoria mista.** Muitos textos são em parte humanos e em parte de ferramenta: uma sugestão gramatical aqui, uma frase traduzida ali. A pergunta “isto foi escrito por IA?” pode não ter resposta de sim ou não. Uma política clara sobre a ajuda permitida funciona melhor que um veredito sobre estilo.

**Desenho da avaliação.** Rascunhos em etapas, pequenas conversas orais de acompanhamento e perguntas ligadas ao trabalho em aula dão evidência direta de aprendizado. Os estudantes podem ser avisados antes.

**Chatbots como juízes.** Perguntar ao ChatGPT se ele escreveu um trecho não é teste. A OpenAI diz que essas respostas não têm base confiável e podem ser inventadas.

**Imagens são outro problema.** Detectores de texto não dizem nada sobre fotos. Veja [como saber se uma imagem foi gerada por IA](@guide:spot-ai-images). Para hábitos do dia a dia, leia [como usar IA com segurança](@guide:safety) e, para estudar, [IA para estudantes](@guide:ai-tools-for-students).

## Perguntas frequentes

### Um detector de IA pode provar que alguém usou IA?

Não. Ele estima só a partir do texto. Provar, ou chegar a uma conclusão justa, exige outras evidências, como o relato da própria pessoa, rascunhos ou erros verificáveis, dentro de um procedimento publicado.

### Por que meu próprio texto foi marcado?

Em geral não dá para saber, porque muitas ferramentas não explicam o resultado. Pesquisas publicadas mostraram que textos em inglês de não nativos eram classificados de forma errada com mais frequência. A OpenAI também cita a escrita repetitiva em fórmulas ou muito concisa como possível fator.

### Detectores pagos são mais precisos que os gratuitos?

O preço sozinho não diz. O estudo de 2023 com várias ferramentas incluiu dois sistemas comerciais e ainda assim chegou a uma conclusão geral crítica. Peça testes independentes em textos como os seus.

### Um detector funciona em vietnamita ou outros idiomas?

Não presuma. A OpenAI relatou desempenho mais fraco fora do inglês no próprio classificador. Para qualquer outra ferramenta, procure testes no seu idioma antes de confiar.
