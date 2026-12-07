---
id: srt-subtitles
title: Como fazer legendas SRT grátis e corrigi-las
seo_title: Como fazer legendas SRT grátis (e corrigi-las)
description: Faça legendas SRT grátis com transcrição no navegador e corrija palavras erradas, linhas longas e sincronia, com um verificador em Python.
order: 205
category: workflows
tags: legendas SRT|fala para texto|vídeo
tagkeys: subtitles|speech-to-text|video
flow: Transcrever>Corrigir palavras>Ajustar linhas>Ajustar tempos>Verificar>Enviar
glance: Custo=grátis, roda no navegador|Arquivo=.srt em UTF-8 puro|Obrigatório=ler cada linha você mesmo
anchors: como fazer legendas SRT|gerador de SRT grátis|corrigir sincronia de legendas|legendas por reconhecimento de fala
sources: Ajuda do YouTube: arquivos de legenda compatíveis|https://support.google.com/youtube/answer/2734698;;Netflix: requisitos gerais de Timed Text|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: guia de estilo de legendas em inglês (EUA)|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;Model card do Whisper da OpenAI|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: formato WebVTT|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;Ajuda do YouTube: adicionar legendas|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Iniciante
value: Um script testado, só com a biblioteca padrão, que encontra sobreposições e legendas difíceis de ler e desloca os tempos, além de uma tabela de reparo sintoma a sintoma.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-30
publish_at: 2026-12-30T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para fazer legendas SRT grátis, abra o [Estúdio de legendas](/pt/apps/subtitle-studio/), adicione seu vídeo ou áudio em “Legendas automáticas a partir de áudio ou vídeo”, escolha o idioma falado, aperte **Criar legendas**, corrija o texto na caixa de entrada e baixe o arquivo `.srt`. O reconhecimento de fala (Whisper) roda no seu navegador: o modelo é baixado, sua gravação não é enviada. O rascunho ainda vai precisar de uma leitura humana.

## O que há dentro de um arquivo SRT

Um arquivo SRT é texto puro. Cada legenda (um bloco, ou “cue”) tem um número, um intervalo de tempo, uma ou mais linhas de texto e depois uma linha em branco:

```text
1
00:00:01,000 --> 00:00:03,500
Olá e boas-vindas.

2
00:00:03,600 --> 00:00:06,000
Hoje vamos fazer legendas.
```

O tempo é horas, minutos, segundos, depois uma **vírgula** e os milissegundos. [A página de ajuda do YouTube](https://support.google.com/youtube/answer/2734698) lista o SubRip (.srt) entre os formatos básicos, diz que o arquivo precisa ser UTF-8 puro e que marcações de estilo não são reconhecidas. O WebVTT é um parente próximo, mas começa com a linha `WEBVTT` e usa um [ponto antes dos milissegundos](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). Portanto, renomear `.vtt` para `.srt` não converte o arquivo.

## Faça o primeiro rascunho

Duas das nossas ferramentas gratuitas produzem um SRT. Escolha pelo que você precisa fazer depois.

| | [Fala para texto](/pt/apps/speech-to-text/) | [Estúdio de legendas](/pt/apps/subtitle-studio/) |
| --- | --- | --- |
| Entrada | Arquivo de áudio, de vídeo ou microfone | Arquivo de áudio ou vídeo, ou um .srt, .vtt, .ass existente |
| Origem dos tempos | Marcações por segmento do Whisper | Marcações por palavra do Whisper, agrupadas em blocos |
| Modelos | tiny (cerca de 44 MB), base (cerca de 80 MB) | tiny (cerca de 41 MB), base (cerca de 77 MB) |
| Downloads | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Controle do comprimento da linha | Não | 32, 37, 42 caracteres ou desligado; 1 ou 2 linhas |
| Melhor para | Uma transcrição com um arquivo de legenda rápido | Legendas que você pretende consertar |

Passos no Estúdio de legendas:

1. Role até a seção de legendas automáticas e adicione seu arquivo.
2. Escolha um modelo. Tente primeiro o base se o aparelho aguentar, e o tiny se ficar lento demais.
3. Escolha o idioma falado em vez da detecção automática quando você souber qual é.
4. Aperte **Criar legendas** e espere. A primeira execução baixa o modelo.
5. Os blocos aparecem na caixa de entrada. A caixa de saída, abaixo, acompanha suas edições.
6. Aperte **Baixar**.

Uma armadilha no Fala para texto: os botões `.srt` e `.vtt` montam o arquivo a partir dos segmentos reconhecidos, **não** da caixa de transcrição. As palavras que você corrigir nessa caixa chegam ao texto copiado e ao arquivo `.txt`, mas não ao arquivo de legenda. Para corrigir legendas, baixe o SRT, abra-o no Estúdio de legendas e edite lá.

## Corrija as palavras

O [model card do Whisper](https://github.com/openai/whisper/blob/main/model-card.md) avisa que o modelo pode escrever texto que nunca foi dito, pode se repetir e é menos preciso em alguns idiomas, sotaques e dialetos. Então assista ao vídeo e vá lendo junto. Olhe com atenção especial:

- nomes de pessoas, de produtos e termos técnicos;
- números, preços, datas e negações (“pode” contra “não pode”);
- frases que aparecem durante silêncio ou música;
- a mesma frase repetida várias vezes.

Se quiser que um chatbot ajude com a pontuação, peça para manter os números e os intervalos de tempo sem alteração e depois rode o verificador abaixo. Não cole gravações privadas em um serviço que você não conferiu.

## Ajuste o comprimento das linhas e a velocidade de leitura

A Netflix publica regras de entrega para as próprias produções. Elas são uma boa régua, não uma lei para o seu canal. Os [requisitos gerais](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) permitem no máximo duas linhas e uma legenda com duração entre cinco sextos de segundo e 7 segundos. O [guia de estilo em inglês](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) define 42 caracteres por linha e até 20 caracteres por segundo em programas adultos.

O Estúdio de legendas usa por padrão 42 caracteres e 2 linhas. Um bloco que não cabe é cortado em vários, e o tempo é dividido proporcionalmente aos caracteres quando não há tempos por palavra. Confira de ouvido os novos pontos de corte. A ferramenta não conserta uma legenda rápida demais para ler: encurte a frase ou alongue o bloco.

## Ajuste a sincronia

| Sintoma | Causa provável | Reparo |
| --- | --- | --- |
| Todas as linhas atrasadas na mesma medida | Deslocamento constante, por exemplo uma introdução nova foi removida | Número negativo em **Deslocar** |
| Todas as linhas adiantadas na mesma medida | Algo foi acrescentado no começo | Número positivo em **Deslocar** |
| Bom no início, cada vez pior depois | Taxa de quadros ou velocidade de reprodução diferente | Esticar todos os tempos por um fator |
| Um trecho fica fora depois de um corte | O vídeo foi editado | Ressincronizar a partir do corte, ou transcrever de novo |
| Duas legendas na tela ao mesmo tempo | Tempos sobrepostos | Encerrar a primeira antes de a próxima começar |
| Caracteres estranhos | Codificação de texto errada | Salvar como UTF-8 |

**Deslocar** é em segundos. Positivo faz as legendas aparecerem mais tarde, negativo mais cedo, e os tempos nunca ficam abaixo de zero.

O menu de taxa de quadros multiplica cada tempo por uma razão fixa. A opção rotulada “23.976 → 25” multiplica por cerca de 1,0427, o que atrasa os tempos. “25 → 23.976” multiplica por cerca de 0,959. Não confie só no rótulo: depois de escolher, teste uma linha perto do **fim** do vídeo. Se o desvio dobrou, use a opção oposta.

## Verifique o arquivo com Python

As ferramentas acima não informam sobreposições nem velocidade de leitura. Este script usa só a biblioteca padrão, não precisa de rede e também desloca ou estica os tempos.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Salve como `srtcheck.py` e rode `python3 srtcheck.py`. Quando rodamos este bloco, ele imprimiu:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Para usá-lo no seu arquivo, troque `SAMPLE` por `open("video.srt", encoding="utf-8-sig").read()`, apague as linhas `assert` (elas descrevem a amostra) e salve o resultado em um arquivo novo com `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. Sem `encoding`, alguns sistemas (muitas vezes o Windows) falham com texto acentuado ou o salvam na codificação errada. Guarde o original.

O analisador é rigoroso de propósito: ele para quando falta uma linha em branco ou quando há um ponto no lugar da vírgula. Um leitor tolerante pode pular esse bloco em silêncio, então um erro barulhento é mais útil aqui. Os números de bloco no relatório contam a partir do início do arquivo.

## Envie para o YouTube

No YouTube Studio, [os passos documentados](https://support.google.com/youtube/answer/2734796) são: abra **Legendas** (Subtitles), escolha o vídeo, adicione o idioma, aperte **Adicionar** (Add), escolha **Enviar arquivo** (Upload file), marque **Com marcação de tempo** (With timing), aperte **Continuar** (Continue), selecione o arquivo e salve. Depois assista ao vídeo com as legendas ligadas.

Se você também edita o próprio vídeo, veja as [ferramentas de vídeo com IA grátis](@guide:free-ai-video-tools), a [IA para criadores do YouTube](@guide:ai-for-youtube-creators) e um [workflow com ferramentas de IA grátis](@guide:free-workflow). Para gravações de chamadas, [ata de reunião com IA](@guide:ai-meeting-notes) cobre a parte do resumo, e [o que são tokens](@guide:tokens) explica como os modelos cortam o texto em pedaços.

## Para se aprofundar

**Como surgem as marcações de tempo.** As duas ferramentas decodificam o áudio para 16 kHz no navegador e o transcrevem em janelas de 30 segundos com sobreposição. O Fala para texto pede ao Whisper marcações por segmento. O Estúdio de legendas pede marcações por palavra e começa um bloco novo em uma pausa, depois de pontuação final, ao passar de uma duração máxima ou quando o texto não cabe mais. São estimativas do modelo, então uma legenda pode começar um pouco antes ou depois da voz.

**Os tempos por palavra não ficam no SRT.** O SRT guarda só o intervalo do bloco. Depois das legendas automáticas, o estúdio trabalha a partir do texto SRT da caixa de entrada, então um ASS de karaokê feito com ele precisa ser conferido palavra por palavra.

**Arquivos estéreo.** As ferramentas fazem a média dos dois primeiros canais. Se uma pessoa está em um canal muito baixo, corrija a mixagem antes de transcrever.

**Escolha do modelo.** O [repositório do Whisper](https://github.com/openai/whisper) lista modelos maiores que tiny e base e diz que o desempenho varia muito conforme o idioma. As ferramentas de navegador oferecem só os dois pequenos. Se o rascunho for ruim, rodar um modelo maior localmente é uma opção, ao custo de configuração e memória.

**Limites do verificador.** Ele não sabe dizer se as palavras estão certas nem se um bloco bate com a voz. Ele conta caracteres como pontos de código do Python, então normalize antes (NFC) textos com acentos decompostos.

→ [Melhores ferramentas de IA grátis: monte sua semana](@guide:best-free-ai-tools) · [IA para estudantes: 6 mitos e o que é verdade](@guide:ai-tools-for-students)

## Perguntas frequentes

### Posso fazer legendas sem enviar meu vídeo?

Sim. Nas duas ferramentas a gravação é processada no seu aparelho. Só o modelo e os arquivos de execução são baixados.

### As legendas ficam gravadas na imagem?

Não. Você recebe um arquivo separado. O Estúdio de legendas não grava legendas no vídeo; importe o arquivo em um editor de vídeo se precisar disso.

### SRT ou VTT?

Use o que o destino pedir. O YouTube aceita os dois. Páginas web que usam o elemento HTML `track` usam WebVTT.

### Dá para traduzir as legendas?

Essas ferramentas transcrevem o idioma falado; estão configuradas para transcrição, não para tradução. Traduza o texto à parte, mantenha os tempos e peça a alguém que conheça o idioma para ler.

### Quanto tempo leva?

Depende da duração da gravação, do modelo e do seu aparelho. Não damos nenhum número; teste primeiro um trecho de um minuto.
