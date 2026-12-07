---
id: text-to-speech
title: Texto para voz grátis: suas opções e o que checar na licença
seo_title: Texto para voz grátis: opções e licenças
description: Texto para voz grátis no aparelho, em um motor de código aberto ou em um serviço na nuvem, e o que conferir na licença antes de publicar o áudio.
order: 236
category: workflows
tags: texto para voz|voz com IA|licenciamento
tagkeys: text-to-speech|ai-voice|licensing
flow: Decida o uso>Escolha um caminho>Leia os termos>Teste um parágrafo>Guarde um registro
glance: Só ouvir=voz do aparelho|Publicar=leia a licença antes|Grátis não significa=livre para reutilizar
anchors: texto para voz grátis|licença de texto para voz|voz de IA grátis para vídeos|transformar texto em áudio
sources: Apple: contrato de licença do macOS Tahoe|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: posso publicar o conteúdo que gero|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: Termos Adicionais da API Gemini|https://aistudio.google.com/docs/terms;;Piper: motor de voz de código aberto|https://github.com/OHF-Voice/piper1-gpl;;Piper: vozes e fichas de modelo|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: guia de linha de comando|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Iniciante
value: Separa ouvir de publicar, compara quatro caminhos gratuitos conforme se você recebe um arquivo e cita o que os termos oficiais dizem sobre reutilizar a voz.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T12:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Qual opção de **texto para voz grátis** você deve usar? Depende de uma pergunta: alguém além de você vai ouvir o resultado? Se você só quer ouvir um texto lido em voz alta, a voz que já existe no celular ou no computador costuma bastar. Se quer um arquivo de áudio para um vídeo, um curso, uma loja ou um podcast, escolha a ferramenta primeiro pela licença e depois pelo som.

“Grátis para usar” e “grátis para publicar” são promessas diferentes. Um botão que lê em voz alta sem custo ainda pode limitar o que você faz com uma gravação. Este guia percorre a escolha e depois mostra o que conferir. Ele relata o que as páginas oficiais diziam na data acima. Não é aconselhamento jurídico.

## Comece aqui: para que é o áudio?

Responda em ordem e pare na primeira que se encaixar.

1. **Só quero ouvir meu próprio texto**, para revisar, estudar ou por acessibilidade. Use o recurso de leitura em voz alta do aparelho ou as vozes do navegador. Você não precisa de arquivo.
2. **Preciso de um arquivo para um projeto privado.** Um motor que roda no seu computador ou um plano gratuito na nuvem pode servir. Confira os termos mesmo assim, porque os planos mudam.
3. **Vou publicar, sem dinheiro envolvido.** Veja se compartilhar é permitido e se você precisa creditar o fornecedor.
4. **Vou publicar para um negócio ou conteúdo monetizado.** Você precisa de termos que permitam claramente o uso comercial. Se não achar essa frase, não presuma.
5. **Quero que soe como uma pessoa real específica.** Pare. Isso exige a permissão dela, e vozes imitadas também são usadas em fraudes. Veja [como funcionam os golpes com voz clonada por IA](@guide:voice-clone-scams).

## Quatro caminhos gratuitos comparados

| Caminho | Você recebe um arquivo? | O texto sai do aparelho? | Licença a ler |
| --- | --- | --- | --- |
| Voz do sistema operacional | Depende do sistema | Depende do sistema e da voz | O contrato de licença do sistema |
| Recurso de fala do navegador | Não pela API da web | Depende da voz | Termos do navegador e do sistema |
| Piper no seu computador | Sim, um arquivo WAV | Não, depois de instalado e baixado | Licença do motor e ficha de cada voz |
| Plano gratuito na nuvem | Em geral | Sim | Termos do serviço e regras do plano |

### Vozes do sistema operacional

São o jeito mais rápido de ouvir. É na reutilização que as pessoas se enroscam. A licença do macOS Tahoe, da Apple, é um exemplo claro. A seção sobre vozes permite usar as vozes do sistema no seu próprio conteúdo para “personal, non-commercial use” (uso pessoal e não comercial). Diz também que nenhum outro uso é permitido e cita gravação, publicação e redistribuição em contextos com ou sem fins lucrativos, de compartilhamento público ou comerciais.

Então uma gravação de tela com uma voz do Mac lendo a descrição do seu produto não é algo para publicar com essa base. Outros sistemas têm contratos próprios. Leia o do seu aparelho em vez de aplicar a regra da Apple.

### Vozes do navegador

Páginas da web podem pedir que o navegador fale por meio da interface SpeechSynthesis. A [referência da MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) documenta falar, pausar, retomar, cancelar e listar vozes. Não documenta nenhum método que devolva um arquivo de áudio. A lista de vozes também varia entre aparelhos, então a mesma página pode soar diferente para dois visitantes.

### Piper, rodando localmente

O [Piper](https://github.com/OHF-Voice/piper1-gpl) se descreve como um motor neural de texto para voz rápido e local, e o repositório mostra uma licença GPL-3.0. A lista de vozes inclui muitos idiomas, entre eles o vietnamita. A linha importante está na [página de vozes](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): cada voz tem um arquivo MODEL_CARD com informações de licença, e algumas podem ter licenças restritivas. O motor ser de código aberto não define o que uma voz específica permite.

Se você se vira no terminal, o comando de instalação é `pip install piper-tts`. O [guia de linha de comando](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) mostra estes dois passos, que podem mudar com o tempo:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

A voz citada aqui é só o exemplo da documentação. Leia a ficha de modelo dela antes de usar o resultado em qualquer lugar público. Um [ambiente virtual em Python](@guide:python-venv) mantém a instalação separada de outros projetos.

### Serviços na nuvem

Costumam soar mais naturais, e os termos merecem a leitura mais atenta. Dois exemplos mostram como as respostas podem ser diferentes.

A ElevenLabs afirma no [artigo de ajuda](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) que o plano gratuito não permite uso comercial. Se publicar conteúdo do plano gratuito, você deve creditar a empresa colocando “elevenlabs.io” ou “11.ai” no título. Diz também que conteúdo criado fora de uma assinatura paga não pode ser usado comercialmente, mesmo que você assine depois. Planos pagos incluem licença comercial, mas não para conteúdo feito com serviços beta, e outros termos continuam valendo.

Os [termos da API Gemini](https://aistudio.google.com/docs/terms), do Google, dizem que o Google não reivindicará a propriedade do conteúdo gerado. Nos serviços não pagos, dizem também que o Google usa o conteúdo enviado e as respostas para oferecer e melhorar seus produtos, e pedem que você não envie informações sensíveis, confidenciais ou pessoais. Não reivindicar a propriedade não é o mesmo que prometer que o seu uso é legal.

## O que nossa ferramenta faz e não faz

Não temos um conversor de texto para voz separado. O mais próximo é o [Estúdio de roteiro para vídeo](/pt/apps/script-to-video-studio/), um criador de vídeos com recursos de voz:

- Você pode pré-ouvir um roteiro com uma voz embutida no navegador. Essa voz de prévia **não** é gravada no vídeo nem salva como arquivo.
- Com sua própria chave de API do Gemini ou da ElevenLabs, ele pode gerar uma voz com IA, gravá-la no vídeo e deixar você baixá-la como arquivo WAV.
- O texto do roteiro vai então do seu navegador para esse fornecedor, sob os termos dele e o seu plano.
- Você também pode enviar uma gravação da sua própria voz.

A ferramenta não dá direitos extras sobre a voz. Os termos do fornecedor continuam decidindo isso. Trate a chave de API como uma senha, como descrito em [como guardar chaves de API com segurança](@guide:api-key-safety).

## A checagem de licença em cinco perguntas

Antes de publicar, ache uma resposta escrita para cada uma nas páginas do próprio fornecedor.

- **Uso comercial:** é permitido no plano que você de fato usa?
- **Atribuição:** você precisa creditar o fornecedor, e onde exatamente?
- **Momento:** assinar depois cobre o áudio feito antes?
- **Origem da voz:** é uma voz de catálogo, da comunidade ou clonada, e tem termos próprios?
- **Seu texto:** você tem o direito de lê-lo em voz alta? Uma licença de voz não dá direitos sobre o artigo ou o livro de outra pessoa.

Depois guarde um pequeno registro. Copie este bloco em um arquivo de texto ao lado do áudio:

```text
Arquivo de áudio:
Ferramenta e plano:
Nome da voz:
Página de termos (URL):
Data em que li:
Uso comercial permitido? (copie a frase)
Crédito exigido? (texto exato)
Quem escreveu o texto:
```

Se os termos mudarem depois, você ao menos saberá em que se baseou e quando. Se um ponto não estiver claro e houver dinheiro envolvido, pergunte por escrito ao fornecedor ou consulte um profissional qualificado. Para saber como este site trata avisos de direitos autorais, veja [direitos autorais e remoção](@page:dmca).

## Faça a voz soar certa

Teste um parágrafo difícil antes de converter tudo. Inclua um nome, um número, uma data, uma abreviação e uma palavra estrangeira. É onde se deve ouvir com atenção.

Quando algo for lido errado, mude o texto de entrada em vez de brigar com os ajustes. Escreva “por exemplo” no lugar de uma abreviação. Escreva um símbolo por extenso. Divida uma frase longa em duas. Ponha um ponto final onde quiser uma pausa. Guarde o roteiro original à parte, para que seus truques de grafia não acabem nas legendas ou na página.

Ouça o arquivo inteiro uma vez, do começo ao fim. Uma linha pulada ou uma marca mal pronunciada passa fácil quando você confere só a abertura. Se o nível estiver bem mais baixo ou alto que o dos seus outros clipes, siga o [guia de normalização de volume](@guide:audio-loudness).

## Avise os ouvintes quando importar

Uma voz sintética pode ser confundida com uma humana. Se os ouvintes puderem ser enganados, diga que a narração é gerada por computador. As plataformas podem ter regras próprias de divulgação, então leia as atuais onde você publica. Criadores encontram hábitos relacionados em [IA para criadores do YouTube](@guide:ai-for-youtube-creators). O caminho contrário, de áudio para palavras, está em [como transcrever uma gravação de graça](@guide:transcribe-audio).

## Para se aprofundar

**Três camadas podem ter termos.** O software que roda o modelo, o próprio modelo de voz e o serviço que o hospeda são coisas separadas. Com o Piper dá para ver isso diretamente: uma licença no repositório e informações separadas em cada voz.

**Local não é automaticamente sem restrições.** Rodar na sua máquina mantém o texto privado, o que importa em contratos ou cartas pessoais. Não muda a licença ligada a uma voz. Para hábitos mais amplos, veja o [checklist de privacidade em IA](@guide:ai-privacy-checklist).

**Gravar a saída dos alto-falantes não muda nada.** Se os termos limitam o uso de uma voz, capturá-la com um gravador de tela não remove o limite.

**Arquive a evidência.** Salve uma cópia da página de termos como você a leu. Um link sozinho mostra só a versão atual.

## Perguntas frequentes

### Posso usar texto para voz grátis em um vídeo monetizado?

Só se os termos daquela voz e daquele plano permitirem uso comercial. A ElevenLabs diz que o plano gratuito dela não permite. A licença do macOS da Apple limita as vozes do sistema a uso pessoal e não comercial. Confira a sua ferramenta específica.

### Como transformar texto em arquivo de áudio de graça?

O Piper grava arquivos WAV no seu próprio computador. Alguns serviços na nuvem deixam baixar áudio no plano gratuito. A interface de fala do navegador, conforme documentada pela MDN, reproduz fala, mas não devolve um arquivo.

### Dar crédito permite uso comercial?

Não por si só. Atribuição e permissão comercial são condições separadas. Pelo artigo da ElevenLabs, o conteúdo do plano gratuito precisa de crédito e mesmo assim não pode ser usado comercialmente.

### Meu texto é privado?

Depende do caminho. Um motor local pode funcionar sem enviar o texto para fora. Um serviço na nuvem recebe o que você cola, então deixe de fora qualquer coisa sensível.
