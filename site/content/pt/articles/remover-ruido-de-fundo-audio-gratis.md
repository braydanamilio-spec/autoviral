---
id: denoise-audio
title: Como remover o ruído de fundo de uma gravação de graça
seo_title: Remover ruído de fundo de uma gravação grátis
description: Remova chiado, zumbido e ruído de sala de graça com Audacity ou FFmpeg, meça o que mudou e saiba quais ruídos não saem de forma limpa.
order: 217
category: workflows
tags: redução de ruído|áudio|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Guarde o original>Identifique o ruído>Colete uma amostra>Reduza com suavidade>Ouça>Exporte
glance: Custo=grátis|Ferramentas=Audacity ou FFmpeg|Atenção=voz aquosa ou oca
anchors: remover ruído de fundo do áudio|redução de ruído grátis|ffmpeg afftdn|perfil de ruído no audacity
sources: Filtros do FFmpeg: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy (cópia de fluxos)|https://ffmpeg.org/ffmpeg.html;;Manual do Audacity: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: restrição noiseSuppression|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Iniciante
value: Uma tabela de sintomas, uma execução medida do afftdn que mostra por que o piso de ruído importa e um medidor de piso de ruído com a biblioteca padrão.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

A redução de ruído abaixa um som indesejado que está **atrás** daquele que você quer; não é o mesmo que consertar uma voz distorcida, estourada ou longe do microfone. Para remover de graça um ruído constante: no Audacity, selecione um trecho que contenha só ruído, capture o perfil dele e aplique o Noise Reduction à faixa inteira; ou rode o filtro `afftdn` do FFmpeg. Comece com suavidade, ouça e guarde o original.

## Primeiro, identifique o ruído

| O que você ouve | Tipo | O que tentar | Resultado realista |
| --- | --- | --- | --- |
| Chiado ou ventilador constante | Estável, de banda larga | Noise Reduction do Audacity ou `afftdn` | Muitas vezes claramente melhor |
| Ronco grave, batidas na mesa pelo suporte | Baixa frequência | Filtro passa-alta | Ajuda com o ronco abaixo da voz |
| Zumbido da rede elétrica ou um apito | Tons estreitos | Primeiro um filtro notch | Depende dos harmônicos |
| Trânsito, multidão, teclado, cliques | Variável | Editar à mão ou regravar | Ruim com métodos de perfil |
| Sala com eco | Reverberação | Chegar mais perto, forrar a sala com materiais macios | Redução de ruído não é a ferramenta |
| Distorção com estalos | Clipping | Baixar o nível de entrada e regravar | Não é problema de ruído |

O [manual do Audacity](https://manual.audacityteam.org/man/noise_reduction.html) diz que o efeito não é adequado para cliques, estalos ou ruído irregular, como trânsito ou plateia. Ele também avisa que os resultados podem decepcionar quando o ruído é alto ou variável, ou quando a fala não é muito mais alta que o ruído.

## Caminho 1: Audacity

Seguindo o manual (não rodamos o Audacity para este guia):

1. Abra uma cópia da sua gravação.
2. Selecione uma parte com **apenas ruído**, como uma pausa antes de você falar. O manual pede pelo menos 2048 amostras; quanto mais longa, melhor.
3. Abra **Effect > Noise Removal and Repair > Noise Reduction** e clique em **Get Noise Profile**.
4. Selecione o áudio a limpar e abra o efeito de novo.
5. Ajuste, clique em **Preview** e depois aplique.
6. Exporte como um arquivo novo.

O manual lista três controles: redução de ruído em dB, sensibilidade e suavização de frequências. Ele aconselha os valores mais baixos que deem um resultado aceitável. A opção **Residue** toca o que seria removido. Se você ouvir palavras ali, está cortando a voz.

## Caminho 2: FFmpeg

Para uma gravação ou um arquivo de vídeo:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

O `-c:v copy` deixa a imagem intocada, já que a [cópia de fluxos](https://ffmpeg.org/ffmpeg.html) não a decodifica nem a codifica. Para um arquivo de áudio, use `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

A [documentação de filtros](https://ffmpeg.org/ffmpeg-filters.html) informa o seguinte sobre o `afftdn`:

- `nr`: quantidade de redução em dB; padrão 12, de 0,01 a 97.
- `nf`: piso de ruído estimado; padrão -50, de -80 a -20.
- `tn`: acompanha um piso de ruído variável; desligado por padrão.
- `om`: modo de saída; `om=n` entrega apenas o ruído removido, útil como conferência de ouvido.

O filtro `highpass` remove o conteúdo abaixo de uma frequência de corte. O padrão documentado é 3000 Hz, o que arruinaria a fala, então sempre defina `f` você mesmo. Os 80 Hz usados aqui são o nosso valor inicial cauteloso; ouça com atenção as vozes graves.

O FFmpeg também tem o `anlmdn`, para ruído de banda larga usando médias não locais, e o `arnndn`, um removedor de ruído de fala por rede neural. O `arnndn` exige um arquivo de modelo que você precisa fornecer; use apenas um de uma fonte em que confie. Não testamos nenhum dos dois.

## O que aconteceu quando rodamos

Montamos um arquivo sintético com o FFmpeg 8.1.2: dois segundos só de ruído branco e depois um tom de 300 Hz com o mesmo ruído. O tom faz o papel de uma voz; não é fala. Salve isto como `n.sh` em uma pasta vazia e rode `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

A nossa execução imprimiu:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

Os valores são níveis RMS em dBFS; quanto mais negativo, mais silencioso.

| Ajuste | A parte só com ruído ficou mais baixa em | A parte com o tom mudou em |
| --- | --- | --- |
| Passa-alta em 80 Hz | quase nada | quase nada |
| `afftdn`, piso padrão | cerca de 1 dB | quase nada |
| `nf=-40`, `nr=12` | cerca de 9 dB | menos de 0,1 dB |
| `nf=-40`, `nr=24` | cerca de 12 dB | menos de 0,1 dB |

A lição: com o piso padrão de -50, o filtro fez muito pouco, porque o nosso ruído estava perto de -39. Dizer a ele onde está o piso importou mais do que qualquer outra coisa. Além disso, dobrar o `nr` não dobrou o benefício. Um tom puro é muito mais fácil de preservar do que uma voz, então isto não diz nada sobre quão natural a fala vai soar.

## Meça o seu próprio piso de ruído

Este script com a biblioteca padrão encontra o meio segundo mais silencioso e o mais alto de um arquivo WAV de 16 bits e sugere um `nf` inicial.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

Rode `python3 floor.py`. Ele gera o próprio sinal de teste e imprimiu:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Para a sua gravação, converta-a com `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav` e depois rode:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

O comando presume que o arquivo tem pelo menos meio segundo sem fala. Se não tiver, o "piso" é na verdade fala baixa, e a sugestão sai alta demais. Um arquivo com silêncio digital vai indicar um piso irrealmente baixo. Trate o número como um primeiro palpite.

## Ouça como um crítico

Use fones e compare os mesmos dez segundos antes e depois. Sinais de que você exagerou:

- a voz soa aquosa ou metálica;
- finais de palavras ou consoantes suaves desaparecem;
- o fundo sobe e desce entre as palavras, como se bombeasse;
- o silêncio fica tão morto que os cortes se tornam óbvios.

Se ouvir isso, diminua a redução. Um pouco de chiado constante costuma ser mais agradável de ouvir do que uma voz danificada. Essa é a nossa preferência editorial.

## Evite o problema da próxima vez

Aproxime o microfone da boca, desligue ventiladores quando for seguro, feche as janelas, acrescente móveis macios e grave alguns segundos do som ambiente no começo. Ao gravar com microfone no nosso [Gravador de tela](/pt/apps/screen-recorder/), ele pede ao navegador cancelamento de eco e supressão de ruído. São pedidos: a [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) explica que um simples `true` é uma preferência e que o suporte é limitado. Ele não limpa arquivos que você já tem, e nenhuma das nossas ferramentas de navegador faz isso.

## Onde a redução de ruído entra na ordem do trabalho

Limpe o ruído primeiro e depois ajuste o nível, porque aumentar uma gravação aumenta também o ruído dela. Veja [como normalizar o volume](@guide:audio-loudness). Depois [faça as legendas](@guide:srt-subtitles) e só no fim [comprima o vídeo](@guide:compress-video). Para chamadas, veja [ata de reunião com IA](@guide:ai-meeting-notes); para o conjunto de ferramentas, [ferramentas de vídeo com IA grátis](@guide:free-ai-video-tools) e o [checklist gratuito do fluxo de trabalho](@res:free-workflow). O [Verificador de vídeo](/pt/apps/video-checker/) pode medir o loudness do resultado, embora não meça o ruído.

## Para se aprofundar

**Por que uma amostra de ruído ajuda.** Métodos de perfil estimam como é o ruído ao longo das frequências e depois abaixam as partes que se parecem com ele. Quando voz e ruído compartilham frequências, abaixar um afeta o outro.

**Amostragem dentro do FFmpeg.** O `afftdn` tem um comando `sample_noise` para iniciar e parar o aprendizado de um perfil a partir da entrada; a documentação o mostra com `asendcmd`. Não o usamos aqui.

**Estéreo.** Se cada canal tem um ruído diferente, confira os dois. O script lê apenas o primeiro.

## Perguntas frequentes

### É possível remover o ruído por completo?

Em geral não sem prejudicar o som que você quer manter. Busque um ruído que não incomode.

### Devo remover o ruído antes de transcrever?

Tente das duas formas e compare o texto. Não medimos se ajuda.

### Posso remover a música que está atrás de uma voz?

Isso é separação de fontes, uma tarefa diferente dos métodos daqui.

### Isso reduz a qualidade do vídeo?

Não com `-c:v copy`. O áudio é recodificado, então guarde o original.

### É seguro enviar gravações a um limpador online?

Verifique quem as processa e o que fica guardado, e peça o consentimento das pessoas gravadas. Os dois caminhos acima rodam no seu computador.
