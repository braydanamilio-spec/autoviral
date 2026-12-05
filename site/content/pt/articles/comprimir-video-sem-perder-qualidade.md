---
id: compress-video
title: Como comprimir um vídeo de graça sem perda visível
seo_title: Comprimir vídeo sem perda visível de qualidade
description: Reduza um vídeo de graça com o FFmpeg: escolha a qualidade, teste uma amostra curta, compare no olho e pelo SSIM e guarde sempre o original.
order: 216
category: workflows
tags: compressão|FFmpeg|vídeo
tagkeys: compression|ffmpeg|video
flow: Guarde o original>Teste uma amostra>Escolha a qualidade>Codifique>Compare>Compartilhe
glance: Custo=grátis|Ferramenta=FFmpeg com libx264|Regra=julgue com os próprios olhos
anchors: comprimir vídeo sem perder qualidade|reduzir tamanho de vídeo grátis|ffmpeg crf|deixar o vídeo menor
sources: FFmpeg: streamcopy (cópia de fluxos)|https://ffmpeg.org/ffmpeg.html;;Codecs do FFmpeg: opções do libx264|https://ffmpeg.org/ffmpeg-codecs.html;;Formatos do FFmpeg: faststart em mov/mp4|https://ffmpeg.org/ffmpeg-formats.html;;Filtros do FFmpeg: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;Ajuda do YouTube: codificação recomendada para envio|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Iniciante
value: Um teste reproduzível que mostra como o grão muda o tamanho do arquivo e o SSIM no mesmo CRF, mais um script com a biblioteca padrão para caber em um limite de tamanho.
format: head-to-head
opening: command-or-code
date: 2027-02-05
publish_at: 2027-02-05T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Esta é a resposta curta: guarde o original, recodifique a imagem com um ajuste de qualidade constante (CRF), copie o som e depois assista ao resultado. Um número de CRF maior gera um arquivo menor e com menos qualidade. Nenhuma recodificação com perdas é matematicamente sem perdas, então o objetivo honesto é uma perda que você não consiga ver no tamanho em que o vídeo será de fato assistido. O valor 20 usado aqui é o nosso ponto de partida para um teste, não uma resposta universal.

## Antes de comprimir: você precisa mesmo?

Comprimir sempre troca alguma coisa. Verifique isto primeiro:

- **Corte o que não precisa.** Remover um começo longo e silencioso economiza espaço sem mexer no resto.
- **Confira a resolução.** O [Verificador de vídeo](/pt/apps/video-checker/) mostra resolução e duração no seu navegador, sem enviar o arquivo.
- **Pergunte o que o destino aceita.** Uma plataforma pode recodificar o seu envio de qualquer forma, então mandar um arquivo muito pequeno pode significar duas rodadas de perda.
- **Só vai trocar o contêiner?** Use a cópia de fluxos. A [documentação do FFmpeg](https://ffmpeg.org/ffmpeg.html) diz que ela copia os pacotes sem decodificar nem codificar, então não há perda de qualidade e também há pouca ou nenhuma economia de tamanho.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Isso falha se o contêiner de destino não comportar o codec do seu arquivo. Não temos nenhum compressor de vídeo entre as nossas ferramentas de navegador: o [Compressor de imagens](/pt/apps/image-compressor/) serve só para fotos. Para vídeo, este guia usa o FFmpeg em um computador.

## Três formas de deixar um arquivo menor

| Método | O que você controla | Bom quando | Fraqueza |
| --- | --- | --- | --- |
| Qualidade constante (CRF) | O nível de qualidade | Você quer que pareça bom | O tamanho final não é conhecido de antemão |
| Taxa de bits alvo | O tamanho aproximado | Há um limite rígido de envio | Cenas difíceis podem ficar piores |
| Resolução menor | A quantidade de pixels | O público usa telas pequenas | Detalhes finos e texto pequeno sofrem |

A [documentação de codecs do FFmpeg](https://ffmpeg.org/ffmpeg-codecs.html) descreve `crf` como o ajuste de qualidade no modo de qualidade constante, e `preset` e `tune` como o ajuste predefinido de codificação e o de afinação. Um preset mais lento gasta mais tempo de processamento para comprimir. Não presuma quanto ele economiza no seu material: teste dois presets na mesma amostra.

## O comando, opção por opção

- `-c:v libx264` codifica em H.264, uma escolha amplamente compatível. A [página de envio do YouTube](https://support.google.com/youtube/answer/1722171) recomenda H.264 em MP4 com croma 4:2:0 e a mesma taxa de quadros da gravação.
- `-crf 20` é o botão de qualidade.
- `-preset slow` troca tempo por eficiência.
- `-pix_fmt yuv420p` produz vídeo 4:2:0.
- `-c:a copy` deixa o áudio exatamente como estava. Se o MP4 não comportar o seu codec de áudio, use `-c:a aac -b:a 192k`.
- `-movflags +faststart` move o índice para o início do arquivo depois da codificação, como descreve a [documentação de formatos](https://ffmpeg.org/ffmpeg-formats.html). A página do YouTube também pede isso.

Não adicione `-r` para mudar a taxa de quadros, a menos que seja essa a intenção.

## Teste primeiro em uma amostra curta

Codificar um vídeo longo para descobrir que ficou ruim é perda de tempo. Corte um trecho de 20 segundos com o material mais difícil: movimento rápido, áreas escuras, grão, folhagem, confete ou texto pequeno.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Repita com alguns números, por exemplo 18, 23 e 28. Depois assista em tela cheia, em velocidade normal, na tela que o seu público usa. Pause no mesmo quadro em cada um. Fique com o maior número cujo resultado você não consiga distinguir do original.

## O que aconteceu quando rodamos

Criamos dois vídeos sintéticos de 4 segundos em 720p com o FFmpeg 8.1.2: um padrão de teste limpo e o mesmo padrão com grão aleatório adicionado. Salve isto como `c.sh` em uma pasta vazia e rode `bash c.sh`. Ele sobrescreve `clean.mp4`, `grainy.mp4` e `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

A nossa execução imprimiu:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Os tamanhos estão em bytes. O SSIM compara a saída com a fonte; 1 significa idênticos por essa medida. Os seus números podem ser diferentes com outra compilação ou outra máquina.

Há três lições aqui. Primeira, o mesmo CRF deu tamanhos muito diferentes: em 18, o arquivo com grão ficou cerca de dez vezes maior que o limpo. Segunda, o arquivo com grão encolheu bruscamente entre 18 e 23, e o SSIM dele caiu muito no mesmo passo: boa parte do que foi descartado era grão. Terceira, trata-se de material artificial com ruído artificial. Ele mostra um comportamento, não os números que você vai obter.

O SSIM é um número de triagem, não um veredito. Ele não sabe o que importa para o seu público. O FFmpeg também tem um [filtro libvmaf](https://ffmpeg.org/ffmpeg-filters.html) para a medida VMAF, se a sua compilação o incluir; não o usamos aqui.

## Quando há um limite rígido de tamanho

Se um formulário ou um chat recusa qualquer coisa acima de certo tamanho, faça a conta ao contrário: o tamanho dividido pela duração dá a taxa de bits total. Subtraia o áudio, e o que sobra é do vídeo. Este script usa apenas a biblioteca padrão.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Rode `python3 budget.py`. A nossa saída:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

Os 100 MB são só um exemplo; use o limite real e verifique se ele conta um megabyte como 1.000.000 ou 1.048.576 bytes. O script deixa uma margem de 3% para a sobrecarga do contêiner, o que é uma suposição nossa. Conforme os bits por pixel caem, espere danos visíveis e considere uma resolução menor.

Depois codifique em duas passagens, trocando 2458 pelo seu valor (sintaxe de macOS e Linux; no Windows escreva `NUL` em vez de `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Confira o tamanho real depois; o codificador mira uma média e não a garante.

Para reduzir também a resolução, adicione `-vf "scale=-2:720"` às duas passagens. O `-2` mantém a proporção com uma largura par.

## Erros comuns

- Recomprimir várias vezes uma exportação já comprimida. Volte ao original.
- Sobrescrever o arquivo de origem.
- Rodar estes comandos em material HDR sem conferir. Eles gravam vídeo de 8 bits e não fazem mapeamento de tons de HDR para SDR, então as cores podem sair erradas. Teste uma amostra antes.
- Julgar em uma prévia do tamanho de um celular quando o público usa uma TV.
- Aumentar a taxa de bits de uma fonte ruim esperando que o detalhe volte.
- Comprimir antes de editar. Edite primeiro, comprima por último.

Se o problema é o som, comprimir não resolve. Veja [como remover o ruído de fundo](@guide:denoise-audio) e [como normalizar o volume](@guide:audio-loudness). Para o enquadramento, veja [de vídeo horizontal para vertical](@guide:vertical-video), e para legendas, [como fazer legendas SRT](@guide:srt-subtitles). O nosso guia de [ferramentas de vídeo com IA grátis](@guide:free-ai-video-tools), o de [IA para criadores do YouTube](@guide:ai-for-youtube-creators) e o [checklist gratuito do fluxo de trabalho](@res:free-workflow) cobrem o restante do processo.

## Para se aprofundar

**Por que o grão sai caro.** Um codificador de vídeo economiza espaço reaproveitando o que é parecido entre os quadros e dentro deles. O grão aleatório muda a cada quadro, então há pouco o que reaproveitar. Remover ruído antes de codificar gera arquivos menores, mas altera a imagem, e essa é uma decisão criativa.

**Comparar de forma justa.** Rode o SSIM apenas em arquivos com a mesma resolução e com os quadros alinhados. Se você reduziu a saída, aumente-a de volta antes de comparar e diga que fez isso.

**Codecs mais novos.** O seu FFmpeg pode incluir codificadores H.265 ou AV1. Os números de CRF deles não são intercambiáveis com os do H.264, e você deve confirmar a reprodução nos aparelhos de destino. Não os testamos aqui.

**Limites do teste.** Quatro segundos, conteúdo sintético, um preset e uma máquina. Não fizemos nenhum teste formal de visualização.

## Perguntas frequentes

### Dá para comprimir um vídeo sem perda nenhuma?

Raramente com uma economia útil. A cópia de fluxos não perde nada, mas quase não muda o tamanho. A recodificação com perdas economiza espaço e perde alguma coisa.

### Que CRF devo usar?

O maior número que ainda pareça igual para você na sua própria amostra. O material varia demais para uma resposta única.

### Por que o meu arquivo ficou maior?

A fonte provavelmente já estava mais comprimida do que o seu ajuste pede. Fique com a fonte ou tente um CRF maior.

### O `-c:a copy` afeta a qualidade?

Não. Os pacotes de áudio passam sem alteração.

### Um compressor online gratuito serve?

Pode servir, mas você envia o seu arquivo a outra pessoa. Leia antes os termos de privacidade dela. O FFmpeg funciona no seu próprio computador.
