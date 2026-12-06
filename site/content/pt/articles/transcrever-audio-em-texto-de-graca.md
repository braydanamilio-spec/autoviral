---
id: transcribe-audio
title: Como transcrever uma gravação em texto de graça
seo_title: Como transcrever uma gravação em texto de graça
description: Transforme uma gravação em texto de graça com o Whisper no navegador e revise o rascunho: erros, nomes, números, repetições e parágrafos ausentes.
order: 226
category: workflows
tags: fala para texto|transcrição|áudio
tagkeys: speech-to-text|audio
flow: Grave>Transcreva>Leia ouvindo o áudio>Corrija números e nomes>Separe parágrafos>Salve
glance: Custo=ferramenta grátis no navegador|Envio=sua gravação fica no seu aparelho|Obrigatório=conferir o rascunho com o áudio
anchors: transcrever áudio em texto grátis|transformar gravação em texto|transcrição grátis no navegador|mensagem de voz em texto
sources: Ficha do modelo Whisper da OpenAI|https://github.com/openai/whisper/blob/main/model-card.md;;Repositório do Whisper da OpenAI|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Ajuda do Documentos Google: digitar por voz|https://support.google.com/docs/answer/4492226;;Suporte da Microsoft: transcrever gravações|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Iniciante
value: Uma dissecação, parte por parte, de uma transcrição bruta e um script testado, só com a biblioteca padrão, que lista números e frases repetidas para conferir.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para transformar uma gravação em texto de graça, abra [Fala para texto](/pt/apps/speech-to-text/), adicione seu arquivo de áudio ou vídeo, escolha o idioma falado, clique em **Transcrever** e depois copie o texto ou baixe como `.txt`. A ferramenta roda o modelo Whisper da OpenAI no seu navegador. Os arquivos do modelo são baixados, mas o seu áudio não é enviado. O que você recebe é um rascunho, e o trabalho útil é conferi-lo.

Se o seu objetivo é um arquivo de legendas, leia [como fazer legendas SRT](@guide:srt-subtitles). Se o objetivo são decisões e tarefas de uma chamada, veja [ata de reunião com IA](@guide:ai-meeting-notes). Esta página trata de uma coisa só: texto legível e confiável.

## Faça a primeira passada

1. Abra [Fala para texto](/pt/apps/speech-to-text/).
2. Escolha um modelo. O tiny aparece com cerca de 44 MB e o base com cerca de 80 MB. O base é o mais preciso dos dois, e o tiny é mais rápido.
3. Confira **Idioma falado**. O menu pode já estar no idioma da página, ou na sua última escolha. Mude para o idioma realmente falado, ou escolha a detecção automática.
4. Adicione um arquivo de áudio ou vídeo. Se um arquivo não puder ser lido, a página sugere MP3, WAV, M4A ou MP4. Você também pode clicar em **Gravar com o microfone**.
5. Clique em **Transcrever**. A primeira execução baixa o modelo e um arquivo de ambiente de execução, então use uma conexão em que você não se importe de gastar dados.
6. Quando o texto aparecer, copie ou baixe antes de sair. Iniciar uma nova execução limpa a caixa.

O botão do microfone grava apenas para que a ferramenta possa transcrever. A página não oferece botão para salvar esse áudio, então use antes um gravador se precisar guardá-lo. Nosso [gravador de tela](/pt/apps/screen-recorder/) tem um modo só microfone com botão de download.

O navegador precisa ler e decodificar o [arquivo completo](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) antes de a transcrição começar. Por isso uma gravação muito longa exige muita memória. Corte em partes se a página tiver dificuldade, e teste um minuto antes de se comprometer com uma hora.

## Dissecação de uma transcrição bruta

Este é um exemplo inventado do tipo de rascunho que você pode receber. Foi escrito para este guia, não é saída de um teste:

```text
então a reunião passa para as 14:30 na sexta precisamos de 25 cadeiras obrigado por assistir
obrigado por assistir o orçamento já está aprovado ainda pergunte à lan antes do dia 12
```

Desmonte-o peça por peça.

**O formato em bloco.** A ferramenta mostra a transcrição como um único bloco de texto. Não adiciona títulos nem nomes de quem fala. A pontuação e as maiúsculas vêm do modelo e podem ser irregulares. Os parágrafos são trabalho seu.

**Os horários e as quantidades.** "14:30" e "25" parecem precisos, o que facilita confiar neles. Ouça esses momentos de novo. Um dígito errado se lê tão bem quanto um certo.

**A frase intrusa.** "Obrigado por assistir" não cabe em uma reunião. A [ficha do modelo Whisper](https://github.com/openai/whisper/blob/main/model-card.md) diz que a saída pode incluir texto que não foi realmente falado, e que pode haver texto repetido. Ouça esse ponto. Se ninguém disse aquilo, apague as duas cópias.

**O sentido invertido.** "O orçamento já está aprovado ainda" é estranho. A pessoa provavelmente disse "não". Uma palavra curta inverte a decisão, então confira de ouvido cada negação.

**Os nomes.** Um modelo só pode adivinhar como se escreve o nome de uma pessoa ou de um produto. Tenha ao lado uma lista com as grafias corretas e procure cada uma.

**Quem fala.** Nada mostra quem disse "pergunte à Lan". A mesma ficha do modelo diz que a classificação de falantes e a diarização não foram avaliadas de forma robusta. Adicione os nomes você mesmo, e só onde tiver certeza.

## Compare os caminhos gratuitos

| Caminho | Aceita arquivo? | Para onde vai o áudio | Vale saber |
| --- | --- | --- | --- |
| [Fala para texto](/pt/apps/speech-to-text/) | Sim, áudio ou vídeo | Processado no seu aparelho | Dois modelos pequenos; sem rótulos de falante |
| [Digitação por voz do Documentos Google](https://support.google.com/docs/answer/4492226) | A página de ajuda descreve apenas fala ao vivo pelo microfone | Confira os termos do Google | Precisa de Chrome, Edge ou Safari |
| [Transcrição do Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Sim: WAV, MP4, M4A, MP3 | Salvo no seu OneDrive | Precisa de assinatura do Microsoft 365, então só é grátis se você já tiver uma |

O Word separa os falantes como "Speaker 1", "Speaker 2" e assim por diante, e a página dele informa um limite mensal para áudio enviado. Os planos mudam, então leia a página indicada antes de contar com isso. Tocar um arquivo pelas caixas de som para dentro de uma caixa de digitação por voz é possível de tentar, mas adiciona ruído do ambiente e não recomendamos.

## Melhore o áudio antes de rodar de novo

Quando um rascunho sai ruim, corrigi-lo palavra por palavra pode ser mais lento do que arrumar a entrada.

- Remova chiado ou zumbido constante com o método de [remover ruído de fundo](@guide:denoise-audio) e compare de ouvido.
- Aumente uma gravação muito baixa usando os passos de [volume do áudio](@guide:audio-loudness).
- Experimente o modelo base se usou o tiny.
- Defina o idioma falado à mão se a detecção automática escolheu errado.
- Se uma pessoa está longe do microfone, espere mais erros nas falas dela e confira essas primeiro.

O [repositório do Whisper](https://github.com/openai/whisper) observa que o desempenho varia muito entre idiomas. Um bom resultado em uma gravação diz pouco sobre outra.

## Liste o que conferir com Python

Este script usa apenas a biblioteca padrão e não precisa de rede. Ele agrupa frases em parágrafos, lista os números a verificar e informa frases que aparecem mais de uma vez. Depende da pontuação final, então adicione os pontos antes se o seu rascunho não tiver nenhum.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

Salve como `review.py` e rode `python3 review.py`. Quando rodamos este bloco, ele imprimiu:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Para a sua própria transcrição, troque `SAMPLE` por `open("transcript.txt", encoding="utf-8").read()` e apague as linhas `assert`. O script só aponta lugares para conferir. Ele não tem como saber o que foi dito, e números escritos por extenso não são listados.

## Finalize e guarde

Leia o texto inteiro uma vez com o áudio tocando. Marque o que não conseguir entender como "[inaudível 12:40]" em vez de adivinhar. Guarde a gravação original até o texto ser aceito.

Em um computador compartilhado, saiba que este site também salva os primeiros 80 caracteres de um resultado no armazenamento local do navegador, para mostrar o que você fez por último. Limpe os dados do site se isso importar.

Pense nas pessoas da gravação. Peça permissão antes de gravá-las ou transcrevê-las. Se pretende colar o texto em um chatbot para arrumar, passe pelo [checklist de uso seguro de IA](@res:safety) e pelo [guia de configurações de privacidade em IA](@guide:ai-privacy-checklist). Peça que mantenha nomes e números sem mudanças e depois compare com o seu rascunho usando o [checklist de checagem de fatos](@res:hallucination). Nossa [política de privacidade](@page:privacy) explica como este site trata os dados.

## Para se aprofundar

**O que acontece com o áudio.** A ferramenta decodifica para 16 kHz no navegador. Em um arquivo com dois ou mais canais, ela faz a média dos dois primeiros. Depois transcreve em janelas de 30 segundos com passo de 5 segundos, em um processo em segundo plano. Uma pessoa falando em um terceiro canal ficaria de fora.

**O que há em cada download.** O arquivo `.txt` leva o que estiver na caixa de transcrição, incluindo suas correções. Os botões `.srt` e `.vtt` são montados a partir dos segmentos reconhecidos, então as edições na caixa não chegam a eles.

**Transcrever, não traduzir.** A ferramenta está configurada para transcrição. Escolher um idioma diferente do falado não é um jeito confiável de traduzir.

## Perguntas frequentes

### Minha gravação é enviada?

Não. Os arquivos do modelo e do ambiente de execução são baixados, e o áudio é processado no seu aparelho.

### Ele consegue distinguir quem fala?

Não. A ferramenta devolve texto sem rótulos de falante. Adicione-os enquanto ouve.

### Posso usar um arquivo de vídeo?

Sim. O seletor de arquivos aceita áudio e vídeo. Se um arquivo específico será decodificado depende do seu navegador.

### Qual é a precisão?

Não damos nenhum número. Depende da gravação, do idioma, das vozes e do modelo. Teste um trecho curto e conte você mesmo os erros.
