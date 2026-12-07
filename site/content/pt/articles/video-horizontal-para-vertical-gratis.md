---
id: vertical-video
title: Como transformar vídeo horizontal em vertical 9:16 grátis
seo_title: Vídeo horizontal para vertical 9:16, grátis
description: Converta vídeo 16:9 em 9:16 de graça para Shorts, Reels ou TikTok: escolha recorte, fundo desfocado ou barras, no navegador ou com o FFmpeg.
order: 213
category: workflows
tags: vídeo vertical|Shorts do YouTube|vídeo
tagkeys: vertical-video|shorts|video
flow: Escolha o enquadramento>Corte o trecho>Reenquadre>Adicione legendas>Assista no celular
glance: Custo=grátis|Saída comum=1080 x 1920|Contrapartida=o recorte mantém cerca de um terço da largura
anchors: vídeo horizontal para vertical|16:9 para 9:16|fazer Shorts de vídeo longo|ffmpeg recortar 9:16
sources: Ajuda do YouTube: Shorts de três minutos|https://support.google.com/youtube/answer/15424877;;Ajuda do YouTube: primeiros passos com Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: especificações de anúncios in-feed de leilão|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (especificações de Reels)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;Filtros do FFmpeg: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy (cópia de fluxos)|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Iniciante
value: Uma tabela de decisão entre recorte, desfoque ou novo layout, comandos do FFmpeg testados e um script com a biblioteca padrão que calcula a janela de recorte e quanto da imagem se perde.
format: decision-tree
opening: generic-you-situation
date: 2027-02-04
publish_at: 2027-02-04T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Você tem um bom vídeo widescreen e quer vê-lo no celular, em pé. Há formas gratuitas de fazer isso: **recortar** uma janela 9:16 se o assunto fica em uma área só, ou **encaixar** a imagem inteira sobre um fundo desfocado se as bordas importam. O [Cortes verticais](/pt/apps/vertical-clipper/) faz as duas coisas no seu navegador sem enviar o arquivo; o FFmpeg faz as duas pela linha de comando. Um tamanho de saída comum é 1080 x 1920.

## Escolha primeiro o enquadramento

Passar para o formato de um celular não é um simples redimensionamento. Manter toda a altura de um quadro 16:9 e cortá-lo para 9:16 preserva apenas cerca de 31,6% da largura. Decida o que você pode perder.

| Seu material | Use | Por quê |
| --- | --- | --- |
| Uma pessoa, quase parada | Recorte | O rosto preenche a tela |
| Apresentador que alterna entre dois pontos | Recorte, dividido em vários trechos | Cada trecho tem sua própria posição |
| Gravação de tela, slides, gráfico | Encaixar com fundo desfocado | Cortar removeria palavras |
| Duas pessoas muito afastadas | Encaixar, ou trechos separados por pessoa | Uma janela estreita não comporta as duas |
| Texto pequeno que precisa ser lido | Regravar ou refazer na vertical | Texto reduzido pode ficar ilegível no celular |

Um caminho rápido para decidir:

1. Pause em vários momentos. Desenhe (ou imagine) uma janela estreita com um terço da largura.
2. Tudo o que importa cabe em uma única posição da janela? Recorte.
3. Só cabe se a janela saltar em certos momentos? Divida o vídeo nesses momentos.
4. Caso contrário, encaixe a imagem inteira e use o espaço vazio para um título ou legendas.

## O que dizem as plataformas

Conferido em 2026-12-05, e as páginas das plataformas mudam:

- **YouTube:** a [página de ajuda sobre Shorts](https://support.google.com/youtube/answer/15424877) diz que vídeos enviados depois das datas informadas, com proporção **quadrada ou vertical** e até **três minutos**, são classificados como Shorts. Outra [página de ajuda](https://support.google.com/youtube/answer/10059070) indica resolução máxima de 1080p para Shorts.
- **Anúncios no TikTok:** a [especificação de anúncios in-feed de leilão](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) recomenda vertical 9:16, com pelo menos 540 x 960 para anúncios que não sejam Spark. É uma especificação publicitária, não uma regra para publicações comuns.
- **Instagram Reels pela API:** a [referência de publicação](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) recomenda 9:16 para evitar cortes ou espaços em branco, com 23 a 60 FPS. O envio pelo aplicativo pode seguir outros limites.

Não publicamos números em pixels de “zona segura”. Botões e legendas cobrem partes da tela de maneiras diferentes conforme o app e o formato, então faça a prévia em um celular de verdade.

## Opção 1: no navegador, com o Cortes verticais

1. Abra o [Cortes verticais](/pt/apps/vertical-clipper/) e escolha um arquivo de vídeo do seu aparelho. Links do YouTube ou de redes sociais não são aceitos.
2. Defina **Início (segundos)** e **Fim (segundos)** do corte. Ele começa com os primeiros 30 segundos; você pode ter até 20 cortes.
3. Em **Enquadramento**, escolha **Recortar para preencher** e ajuste a posição horizontal, a posição vertical e o zoom (até 4 vezes), ou escolha **Imagem inteira com fundo desfocado**.
4. Se quiser, anexe um arquivo SRT ou WebVTT. Os tempos das falas contam a partir do início do corte, então use o deslocamento se o seu arquivo estiver sincronizado com o vídeo completo.
5. Escolha o tamanho de saída, 720 x 1280 (padrão) ou 1080 x 1920, e toque em **Exportar este corte** ou **Exportar todos**.
6. Baixe e assista a cada arquivo.

Saiba antes de começar:

- a exportação é em **tempo real**: um corte de um minuto leva cerca de um minuto, e a aba precisa ficar visível;
- a posição do recorte é fixa em cada corte; ela não acompanha rostos;
- o vídeo é recodificado, então alguma qualidade se perde;
- o resultado é MP4 ou WebM, conforme o navegador; confira se o destino aceita;
- a caixa tracejada de área segura é um guia aproximado da ferramenta, não uma especificação de plataforma, e não é exportada.

## Opção 2: com o FFmpeg

Estes três comandos rodaram no FFmpeg 8.1.2 com um vídeo de teste sintético de 1920 x 1080, e cada um gerou um arquivo de 1080 x 1920. A [documentação de filtros](https://ffmpeg.org/ffmpeg-filters.html) explica todos os filtros usados.

**Recorte central:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Imagem inteira com barras pretas:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Imagem inteira sobre uma cópia desfocada:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

A imagem precisa ser recodificada; o `-c:a copy` mantém o [fluxo de áudio como está](https://ffmpeg.org/ffmpeg.html). Se o seu formato de áudio não puder ir para o MP4, troque por `-c:a aac`. Adicione `-ss 60 -t 30` antes do nome de saída para exportar 30 segundos a partir da marca de um minuto.

## Calcule o recorte para um assunto fora do centro

Se a pessoa está à esquerda do centro, informe a posição dela como um número de 0 (borda esquerda) a 1 (borda direita). Este script com a biblioteca padrão calcula a janela e imprime o comando. Ele não precisa do FFmpeg para rodar e não abre nenhum vídeo.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Salve como `vertical.py` e rode `python3 vertical.py`. A nossa execução imprimiu:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Leia os números como um alerta de qualidade. Um recorte a partir de 720p é ampliado 2,67 vezes e a partir de 1080p, 1,78 vez, enquanto o 4K é reduzido. Ampliar não acrescenta detalhe. No encaixe, a imagem inteira ocupa apenas 31,6% do quadro vertical, então o texto dela fica pequeno.

## Armadilhas para conferir

- **Legendas gravadas na imagem** da fonte podem ser cortadas pelo recorte. Parta de um master limpo e adicione as legendas depois de reenquadrar. Veja [como fazer legendas SRT](@guide:srt-subtitles).
- **Logotipos e tarjas** nas bordas somem ou ficam pela metade.
- **Movimentos rápidos** podem sair do quadro. Assista ao corte inteiro, não só à miniatura.
- **O som** não melhora com o reenquadramento. Confira-o com [o nosso guia de volume](@guide:audio-loudness).
- **Direitos.** Só reutilize imagens e músicas que sejam suas ou que você tenha permissão para usar.

Um bom corte também precisa de um começo que faça sentido sozinho. Para planejar, leia [IA para criadores do YouTube](@guide:ai-for-youtube-creators), [ferramentas de vídeo com IA grátis](@guide:free-ai-video-tools) e o [checklist gratuito do fluxo de IA](@res:free-workflow). Antes de publicar qualquer coisa com vozes ou imagens sintéticas, veja como tratamos a [divulgação de conteúdo de IA](@page:ai).

## Para se aprofundar

**Por que números pares.** O script arredonda tamanhos e deslocamentos para baixo até valores pares, uma escolha segura para o formato de pixel 4:2:0, que é o comum. Isso deixa a janela com 606 pixels em vez dos 607,5 exatos, um esticamento muito leve ao escalar para 1080 x 1920.

**Proporção de amostra.** O `setsar=1` marca os pixels como quadrados, para que os players não estiquem o resultado. No nosso teste de recorte, a ferramenta de análise informou proporção de exibição 9:16.

**Como a ferramenta do navegador grava.** Ela reproduz o seu arquivo, desenha cada quadro em um canvas e grava esse canvas com o áudio usando o MediaRecorder, pedindo 8 Mbps para 1080p e 5 Mbps para 720p. O navegador decide a codificação real.

**Assuntos em movimento.** Nenhum dos dois métodos aqui rastreia um rosto. Dividir em trechos é o substituto manual. Para movimento contínuo, use um editor de vídeo com quadros-chave.

**Limites do nosso teste.** Conferimos as dimensões de saída com material sintético. Não comparamos a qualidade da imagem, não testamos arquivos de celular rotacionados nem fontes HDR, e não enviamos os resultados a nenhuma plataforma.

## Perguntas frequentes

### O formato quadrado 1:1 basta para Shorts?

A página do YouTube conta vídeos quadrados ou verticais de até três minutos. O quadrado não preenche a tela alta de um celular.

### Devo exportar em 720 x 1280 ou 1080 x 1920?

Use 1080 x 1920 quando a fonte tiver detalhe suficiente e o seu aparelho conseguir gravar com fluidez; caso contrário, tente 720 x 1280.

### O meu vídeo é enviado pelo Cortes verticais?

Não. Ele é lido, reproduzido e gravado dentro da aba do navegador.

### Posso girar o vídeo em 90 graus em vez disso?

Isso faz o público ver tudo de lado. Gire apenas se a filmagem foi feita em pé e salva deitada.

### Dá para ter legendas sem digitá-las?

O [Estúdio de legendas](/pt/apps/subtitle-studio/) pode criar um rascunho a partir da fala no seu navegador. Leia antes de gravá-lo na imagem.
