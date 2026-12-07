---
id: audio-loudness
title: Volume do áudio em vídeo (LUFS) e como normalizar de graça
seo_title: Normalizar o volume de um vídeo (LUFS) de graça
description: O que significa LUFS, quais metas são de fato publicadas e como medir e normalizar de graça o som do seu vídeo com o FFmpeg ou o Audacity.
order: 212
category: workflows
tags: LUFS|áudio|vídeo
tagkeys: loudness|audio|video
flow: Meça>Escolha uma meta>Confira os picos>Normalize>Meça de novo
glance: Custo=ferramentas grátis|Unidade=LUFS (integrado)|Atenção a=pico real e taxa de amostragem
anchors: normalizar o volume do áudio|o que é LUFS|ffmpeg loudnorm em duas passagens|vídeo com volume baixo
sources: Recomendação ITU-R BS.1770|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: requisitos de áudio|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: normalização de volume|https://support.spotify.com/us/artists/article/loudness-normalization/;;Filtros do FFmpeg: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Manual do Audacity: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;Ajuda do YouTube: codificação recomendada para envio|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Iniciante
value: Um medidor de loudness e planejador de ganho testado com a biblioteca padrão, mais uma execução do FFmpeg em duas passagens que medimos, incluindo os casos em que ele muda de modo ou de taxa de amostragem sem avisar.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O Spotify diz que reproduz as faixas a [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/); a Apple recomenda que podcasters mantenham [cerca de -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). Para normalizar de graça o seu próprio vídeo: meça o loudness integrado, escolha a meta que o seu destino realmente publica, rode o filtro `loudnorm` do FFmpeg duas vezes (ou o Loudness Normalization no Audacity), mantenha a imagem intacta e meça o resultado de novo.

## LUFS em palavras simples

LUFS significa “unidades de loudness relativas à escala total”. É um número que indica o quão alto um programa inteiro **soa**, não a altura da forma de onda. Em arquivos comuns todos os valores são negativos, e quanto mais perto de zero, mais alto: -14 é mais alto que -23. LKFS é a mesma unidade com outro nome.

A medição é definida na [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770); a versão marcada como em vigor quando conferimos era a BS.1770-5. Resumindo, o sinal é filtrado para se parecer com a nossa audição, a média é calculada em blocos curtos, e blocos muito silenciosos são ignorados para que as pausas não puxem o número para baixo.

Três números são fáceis de confundir:

- **Loudness integrado (LUFS):** o arquivo inteiro em um único valor. É a ele que as metas se referem.
- **Pico real (dBTP):** o nível mais alto da forma de onda reconstruída, incluindo o que acontece entre as amostras.
- **Pico de amostra (dBFS):** a maior amostra armazenada. Pode ser menor que o pico real.

## Qual meta usar?

Use o número publicado pelo lugar que vai receber o arquivo. Estes são os que conseguimos confirmar em páginas oficiais em 2026-12-05:

| Publicado por | Vale para | Loudness | Pico |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Programas de radiodifusão | -23,0 LUFS | -1 dBTP na produção |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Áudio de podcast | em torno de -16 LKFS, ±1 dB | não acima de -1 dB FS de pico real |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Masters de música e reprodução | -14 LUFS | abaixo de -1 dB de pico real; -2 se for mais alto que -14 |

**E o YouTube, o TikTok ou os Reels?** Não damos nenhum número. A [página de codificação para envio do YouTube](https://support.google.com/youtube/answer/1722171) que consultamos lista codec de áudio, canais, taxa de amostragem e taxa de bits, mas nenhuma meta de loudness. Os números repetidos em blogs para essas plataformas não são algo que possamos verificar. Se um cliente ou uma plataforma lhe der uma meta por escrito, use-a. Se ninguém der, escolha um valor, use-o em todos os seus vídeos e ouça-os ao lado de vídeos que você considera confortáveis. Isso é um padrão da casa, não uma regra.

## Meça antes de mudar qualquer coisa

O caminho mais rápido não exige instalação. Nosso [Verificador de vídeo](/pt/apps/video-checker/) lê um arquivo de vídeo ou áudio no seu navegador, sem enviá-lo, e mostra o loudness integrado e o pico de amostra. Conheça os limites:

- ele só mede; não altera o seu arquivo;
- o campo de meta começa em -14 como referência comum, não como regra, então digite a sua;
- ele informa o **pico de amostra**, não o pico real;
- ele mede áudio de no máximo 15 minutos e 500 MB, depois que o navegador o reamostra para 48 kHz.

Com o FFmpeg instalado, isto imprime os números necessários para o próximo passo e não grava nenhum arquivo:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Aqui, -16 é só uma meta de exemplo. Troque pela sua. No fim do log você obtém `input_i`, `input_tp`, `input_lra`, `input_thresh` e `target_offset`.

## Normalize com o FFmpeg em duas passagens

A [documentação do loudnorm](https://ffmpeg.org/ffmpeg-filters.html) descreve o uso em uma e em duas passagens. Para um arquivo finalizado, use duas: devolva os valores medidos ao filtro.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Use os **seus** números medidos, não estes. `-c:v copy` [copia o fluxo de vídeo](https://ffmpeg.org/ffmpeg.html) sem recodificar, então só o som é processado. `TP=-1.5` deixa um pouco mais de folga que -1; essa margem é escolha nossa. Se você digitar isto no zsh com variáveis do shell, escreva `${VAR}` dentro das aspas, porque `$VAR:l` tem um significado especial ali.

### O que aconteceu quando rodamos

Criamos um vídeo de teste de 40 segundos com um tom sintético de 997 Hz que muda de nível a cada 10 segundos e usamos o FFmpeg 8.1.2. Este comando o cria, para você poder repetir o teste:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

É um tom, não fala, então trate os resultados como uma demonstração de comportamento. Medimos cada arquivo com o comando de medição acima (`input_i` e `input_tp`) e rodamos a segunda passagem uma vez para cada meta, mudando apenas `I=`. Outra versão do FFmpeg pode dar números um pouco diferentes.

| Execução | Modo informado | Loudness remedido | Pico real remedido |
| --- | --- | --- | --- |
| Antes | nenhum | -21,57 LUFS | -17,88 dBTP |
| Meta -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Meta -5 (extrema de propósito) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Duas lições. Primeira, leia a linha “Normalization Type”. A documentação diz que o modo linear precisa dos quatro valores medidos, de uma faixa de loudness alvo não menor que a da origem e de um ganho que não empurre o pico real além do seu limite; caso contrário, ele volta ao modo **dinâmico**, que muda o nível ao longo do tempo. Segunda, o modo dinâmico não acertou exatamente a meta extrema: a saída mediu -5,24 LUFS para uma meta de -5, com o pico real no limite de -1,5. Sempre meça o arquivo de saída.

Também rodamos uma única passagem a -16 sem `-ar 48000`: o áudio de saída ficou em **96.000 Hz**. A documentação explica que o modo dinâmico faz upsampling para 192 kHz a fim de detectar picos reais e orienta a definir explicitamente a taxa de saída.

## Normalize com o Audacity

Se você prefere botões e trabalha com um arquivo de áudio, o [manual do Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) coloca a função em **Effect > Volume and Compression > Loudness Normalization**. Escolha o loudness percebido e digite a sua meta; o padrão é -23 LUFS. Repare na opção “dual mono”: ela vem ligada e muda a forma de medir uma faixa mono, então outro medidor pode divergir em cerca de 3 LU. Não executamos o Audacity para este guia; este parágrafo segue o manual. Coloque o áudio exportado de volta no vídeo com o seu editor.

## Confira a aritmética com Python

Este script precisa apenas da biblioteca padrão, sem FFmpeg. Ele implementa a medição a 48 kHz e depois pergunta: se eu simplesmente aumentar o volume até a meta, os picos ainda cabem?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Salve como `loudness.py` e execute `python3 loudness.py`. Nossa execução imprimiu:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

Os dois sinais têm o mesmo loudness, mas um deles não pode simplesmente ser aumentado: um único clique já está perto da escala total. O ganho é uma subtração (meta menos medido), e todos os picos se movem na mesma quantidade. Quando não cabe, é preciso reparar o clique, limitar os picos ou aceitar uma meta mais baixa.

Para medir o seu próprio arquivo, exporte um WAV de 48 kHz e 16 bits (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`) e chame `lufs(read_wav("a.wav"))`. No arquivo de teste acima, este script deu -21,44 LUFS, e o filtro `ebur128` do FFmpeg informou -21,4 para o original em AAC. Um arquivo silencioso faz `lufs` retornar `None`. Python puro é lento em arquivos longos.

## Resolva os problemas que a normalização não resolve

- **A música cobre a voz.** Um único valor de ganho move as duas juntas. Abaixe a música no editor antes.
- **Uma pessoa fala muito mais baixo.** Ajuste esse trecho ou faixa antes de normalizar o todo.
- **O ruído também sobe.** Aumentar uma gravação baixa aumenta o chiado na mesma quantidade.
- **Gravação clipada.** A distorção que já está no arquivo continua lá.

## Onde entram as nossas outras ferramentas

O [Estúdio de roteiro para vídeo](/pt/apps/script-to-video-studio/) nivela por **RMS** a narração de IA que ele gera (meta de -16 dBFS, pico mantido em -1 dBFS ou abaixo). RMS não é LUFS, então meça o vídeo exportado se você tiver uma exigência de loudness. O [Cortes verticais](/pt/apps/vertical-clipper/) não tem controle de volume; ajuste primeiro o nível do original e depois veja como transformar um vídeo horizontal em vertical.

Para o restante do fluxo, leia [ferramentas de vídeo com IA grátis](@guide:free-ai-video-tools), [IA para criadores do YouTube](@guide:ai-for-youtube-creators), [como fazer legendas SRT](@guide:srt-subtitles) e o nosso [checklist de fluxo com IA grátis](@res:free-workflow). Se vozes de IA fazem parte do seu vídeo, confira [nossa declaração de conteúdo de IA](@page:ai) para ver como rotulamos o nosso.

## Para se aprofundar

**Gating.** O medidor usa blocos de 400 ms com 75% de sobreposição. Blocos iguais ou inferiores a -70 LKFS são descartados e, depois, os blocos mais de 10 LU abaixo da média restante. É por isso que a última verificação do script, que acrescenta silêncio, quase não move o resultado.

**Canais.** O mesmo sinal mono em dois canais mede cerca de 3 LU a mais do que em um só. Decida o que está medindo antes de comparar ferramentas.

**Faixa de loudness.** LRA descreve quanto o loudness varia. No nosso teste, um tom constante com LRA medido de 0,00 ficou no modo dinâmico mesmo com meta de -16, com todos os valores medidos informados e `linear=true`. Nós o criamos com `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Se isso acontecer, não presuma o modo linear: leia o resumo.

**A normalização na reprodução não é a sua normalização.** O Spotify afirma que aplica ganho durante a reprodução e pode limitar o quanto aumenta uma faixa baixa por causa do headroom. Outros serviços podem se comportar de outra forma, e não afirmamos nada sobre os que não verificamos.

**Limites do script.** Ele trata um ou dois canais, apenas coeficientes para 48 kHz, apenas pico de amostra, e não foi certificado com sinais de teste oficiais além das asserções mostradas.

## Perguntas frequentes

### Mais alto é sempre melhor?

Não. Se um serviço abaixa arquivos altos, o loudness extra não traz ganho, e uma limitação pesada pode custar qualidade.

### Normalização de pico é a mesma coisa?

Não. Ela escala pelo pico mais alto. Dois arquivos com picos iguais podem soar com loudness muito diferente.

### Normalizar reduz a qualidade do vídeo?

Com `-c:v copy`, o vídeo não é recodificado. No nosso comando, o áudio é recodificado em AAC, então guarde o original.

### Dá para fazer no celular?

Você pode medir com o Verificador de vídeo em um navegador móvel, se ele conseguir decodificar o arquivo. O caminho com FFmpeg descrito acima é para computador.

### Por que dois medidores discordam?

Verifique qual arquivo cada um leu, pico real versus pico de amostra, reamostragem e tratamento do mono.
