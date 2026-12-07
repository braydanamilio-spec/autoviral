---
id: screen-recording
title: Como gravar a tela com a sua voz de graça
seo_title: Como gravar a tela com a sua voz de graça
description: Grave a tela com a sua voz de graça e resolva os problemas comuns: sem som, sem áudio do sistema, permissão bloqueada, travamentos e formatos estranhos.
order: 227
category: workflows
tags: gravação de tela|vídeo|áudio
tagkeys: video|audio
flow: Escolha a fonte>Permita o microfone>Teste curto>Grave>Confira o som>Baixe
glance: Custo=grátis, embutido no sistema ou no navegador|Precisa=de um navegador que capture a tela|Obrigatório=um teste curto antes da gravação valendo
anchors: gravar tela com voz grátis|gravação de tela sem som|gravador de tela grátis com microfone|gravar tela e áudio
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Suporte da Apple: gravar a tela no Mac|https://support.apple.com/en-us/102618;;Suporte da Apple: permissão de tela e áudio do sistema|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Suporte da Apple: gravar a tela no iPhone|https://support.apple.com/en-us/102653;;Suporte da Microsoft: Ferramenta de Captura|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Ajuda do Chrome: permissões de câmera e microfone|https://support.google.com/chrome/answer/2693767;;Matroska: IDs de codec|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: documentação do ffprobe|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Iniciante
value: Uma lista de soluções, sintoma por sintoma, para gravações de tela mudas ou com falha, além de um script testado, só com a biblioteca padrão, que procura uma faixa de áudio no arquivo.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Você tem uma aula para explicar ou um bug para mostrar, e aperta gravar. Depois o vídeo toca em silêncio. Para gravar a tela com a sua voz de graça no navegador, abra o [Gravador de tela](/pt/apps/screen-recorder/), deixe **Gravar microfone** marcado, clique em **Começar a gravar**, escolha a tela, janela ou aba e permita o microfone. Grave dez segundos, clique em **Parar** e assista antes da gravação valendo.

## Escolha um gravador

| Onde você está | Opção grátis | Voz |
| --- | --- | --- |
| Navegador no computador | [Gravador de tela](/pt/apps/screen-recorder/) | Caixa do microfone, marcada por padrão |
| Mac | [Barra de ferramentas de Captura de Tela](https://support.apple.com/en-us/102618), Shift-Command-5 | Escolha um microfone em Options (Opções) |
| Windows | [Ferramenta de Captura](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), tecla Windows + Shift + R | A página de ajuda que lemos não descreve as configurações de áudio, então teste |
| iPhone | [Gravação de Tela na Central de Controle](https://support.apple.com/en-us/102653) | Pressione e segure o botão de gravar e ligue o microfone |

Os menus mudam conforme a versão do sistema. Siga a página indicada se o seu for diferente. A ferramenta web não consegue capturar a tela no iPhone ou iPad, porque esses navegadores não oferecem captura de tela às páginas web.

## Grave com a ferramenta do navegador

1. Defina **O que gravar** como tela, janela ou aba.
2. Deixe **Gravar microfone** marcado para a sua voz.
3. **Gravar áudio da tela ou aba** também vem marcado. Desmarque se quiser só a sua voz.
4. Marque **Webcam sobreposta** se quiser o seu rosto em um canto, e escolha canto, tamanho e formato.
5. Mantenha a contagem regressiva de três segundos ou escolha outra.
6. Clique em **Começar a gravar**, escolha o que compartilhar e aceite os pedidos de permissão.
7. Clique em **Parar**, assista ao resultado e clique em **Baixar**.

Encerrar o compartilhamento pelo controle do próprio navegador também termina a gravação. Baixe antes de fechar a página, porque a gravação fica na memória. **Testar um exemplo** faz uma gravação curta com uma animação desenhada e um tom, sem pedidos de permissão. Ele mostra se o seu navegador consegue gravar.

## Solução: não há voz

- Confira se **Gravar microfone** estava marcado antes de começar. A caixa fica travada durante a gravação.
- Confira a permissão do site no navegador. No Chrome, o [caminho documentado](https://support.google.com/chrome/answer/2693767) é (nomes em inglês) Settings, Privacy and security, Site settings e depois Microphone.
- Confira se o sistema está usando o microfone em que você está falando. Um fone conectado ou o microfone da webcam pode estar selecionado no lugar.
- Feche aplicativos de chamada que possam estar ocupando o dispositivo e tente de novo.
- Se a página disser que o acesso foi bloqueado, permita e comece de novo. Se disser que nenhum microfone foi encontrado, conecte um.

A ferramenta pede o microfone com cancelamento de eco e supressão de ruído ligados. São pedidos ao navegador, que decide o que consegue aplicar.

## Solução: não há som do computador

A sua voz e o som do computador são duas fontes separadas. O navegador decide se pode oferecer a segunda. A [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) explica que uma faixa de áudio só é incluída se o áudio for compatível e estiver disponível para o que você escolheu compartilhar.

Então procure na janela de compartilhamento uma opção para compartilhar o áudio. Tente compartilhar uma aba do navegador em vez da tela inteira, se o som vem de uma página web. Se nenhum áudio compartilhado chegar, a ferramenta mostra um aviso de que a gravação não vai incluí-lo. Leia esse aviso antes de falar por vinte minutos.

Se o navegador não conseguir misturar duas fontes, a ferramenta grava apenas o microfone e avisa. Quando consegue, mistura as duas em uma só faixa. Não dá para reequilibrá-las depois, então deixe o volume do outro som baixo o bastante para a sua voz ficar clara.

## Solução: não começa

| Sintoma | Causa provável | O que tentar |
| --- | --- | --- |
| Mensagem “O compartilhamento de tela foi cancelado ou bloqueado” | Você fechou a janela de compartilhamento, ou o sistema bloqueia | Comece de novo; confira a permissão do sistema |
| Nada para escolher em um Mac | O navegador não tem permissão de tela | Menu Apple, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) (nomes em inglês) |
| Botão de começar acinzentado | Falta ao navegador um recurso necessário | Leia o aviso acima dos controles; tente outro navegador atual |
| Webcam sobreposta recusada | Gravação de canvas ou câmera indisponível | Desmarque a sobreposição e grave só a tela |
| “Nenhuma câmera ou microfone encontrado” | Falta o dispositivo | Conecte-o ou desmarque essa opção |

O compartilhamento de tela precisa começar com um clique e você precisa autorizar toda vez. É assim que a interface do navegador foi projetada, não é um defeito.

## Solução: o vídeo está travando ou estranho

Com a webcam sobreposta, a ferramenta desenha as duas imagens em um canvas cerca de 30 vezes por segundo. Uma aba oculta ou minimizada pode perder quadros, então faça um teste curto com as suas janelas de verdade. Sem a sobreposição não há a etapa do canvas. Com a sobreposição, a imagem combinada também fica limitada a 1920 pixels no lado maior.

O arquivo pode ser WebM ou MP4. A ferramenta testa os formatos em uma ordem fixa, WebM primeiro, e fica com o primeiro que o navegador informar como compatível. Uma [resposta de compatibilidade não é garantia](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) de que a gravação vai funcionar. Alguns players não conseguem avançar ou voltar em um arquivo recém-gravado. Se um editor o rejeitar, converter ou [comprimir o vídeo](@guide:compress-video) pode ajudar; guarde o original.

## Confira se o arquivo tem faixa de áudio

O silêncio tem dois significados diferentes. O arquivo pode não ter faixa de áudio nenhuma, ou pode ter uma faixa que não gravou nada. Este script, só com a biblioteca padrão, procura marcadores de faixa em arquivos WebM e MP4. Ele usa os [IDs de codec do Matroska](https://www.matroska.org/technical/codec_specs.html) e os [códigos de handler do MP4](https://mp4ra.org/registered-types/handlers) `vide` e `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Salve como `tracks.py` e rode `python3 tracks.py`. Quando rodamos este bloco, ele imprimiu:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Para o seu próprio arquivo, substitua tudo do comentário da amostra para baixo por `print(report(open("recording.webm", "rb").read()))`. Ele lê o arquivo inteiro na memória. É uma busca rápida por marcadores, não um parser completo, então pode deixar passar outros codecs ou casar bytes por acaso. Para uma resposta completa, o [ffprobe com `-show_streams`](https://ffmpeg.org/ffprobe.html) lista cada fluxo.

Ausência de faixa de áudio significa que a fonte nunca foi capturada: volte à permissão e às caixas de seleção. Uma faixa silenciosa aponta para o microfone errado ou mudo.

## Antes da gravação valendo

Feche notificações e qualquer coisa privada. Uma gravação da tela inteira captura tudo o que aparecer, então prefira uma única janela ou aba. Não mostre senhas nem chaves. Avise as pessoas se a voz ou o rosto delas for gravado. Nossa [política de privacidade](@page:privacy) cobre este site, e o [checklist de uso seguro de IA](@res:safety) ajuda se depois você enviar o arquivo a um serviço de IA.

Depois, você pode querer [nivelar o volume](@guide:audio-loudness), [reduzir o ruído de fundo](@guide:denoise-audio) ou [transformar a gravação em texto](@guide:transcribe-audio). Para publicar, veja [IA para criadores do YouTube](@guide:ai-for-youtube-creators) e o [checklist do workflow grátis](@res:free-workflow).

## Para se aprofundar

**Por que o cronômetro continua correndo.** A ferramenta controla o cronômetro e o desenho da sobreposição a partir de um processo em segundo plano, porque os temporizadores da página ficam mais lentos em abas ocultas. Isso ajuda, mas não promete a taxa de quadros completa.

**Memória.** O gravador coleta dados a cada segundo e monta um único arquivo no final. Gravações longas precisam de mais memória. Grave em partes qualquer coisa importante.

**O que é lembrado.** A ferramenta salva no seu aparelho as caixas marcadas e as escolhas de menu. Ela não salva a gravação ali.

## Perguntas frequentes

### Minha gravação de tela é enviada?

Não. Ela fica na memória da página até você baixá-la.

### Posso gravar só a minha voz?

Sim. Defina **O que gravar** como só microfone.

### Posso pausar?

Sim, se o gravador do navegador permitir. Use **Pausar** e depois **Retomar**.

### Posso gravar a tela do celular com esta página?

Não no iPhone ou iPad, e muitos outros navegadores móveis também não oferecem captura de tela. Use o gravador do próprio celular.
