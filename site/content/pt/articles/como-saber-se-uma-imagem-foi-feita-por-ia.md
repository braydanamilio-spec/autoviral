---
id: spot-ai-images
title: Como saber se uma imagem foi gerada por IA (e os limites)
seo_title: Como saber se uma imagem foi gerada por IA
description: Verifique se uma imagem é de IA: fonte, Content Credentials, rótulos IPTC, detectores de marca d'água e pistas visuais, e o que não se prova.
order: 218
category: workflows
tags: imagens de IA|procedência do conteúdo|verificação
tagkeys: ai-images|content-provenance|verification
flow: Ache a fonte>Leia a procedência>Confira a marca d'água>Inspecione os pixels>Decida
glance: Melhor primeiro passo=achar a fonte|Um resultado negativo prova=muito pouco|Na dúvida=não compartilhe
anchors: como saber se uma imagem foi gerada por IA|identificar imagens de IA|essa foto é de IA?|verificar Content Credentials
sources: C2PA: documento explicativo|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: perguntas frequentes|https://c2pa.org/faqs/;;Google: verificar conteúdo gerado por IA no Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: guia do usuário de metadados de foto|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: IA generativa e fraudes|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Iniciante
value: Uma tabela de acerto e erro para cada verificação e um script offline que procura marcadores de procedência, com os limites explicados.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Não dá para saber com segurança se uma imagem foi gerada por IA só de olhar para ela. A abordagem mais útil combina quatro verificações, nesta ordem: **descobrir de onde a imagem veio**, **ler os dados de procedência do arquivo**, **consultar um detector de marca d'água que cubra a ferramenta provável** e, só então, **procurar falhas visuais**. Um resultado positivo de um sinal confiável pode lhe dizer algo. Um resultado negativo quase nunca prova que a imagem é real.

Por isso, a resposta honesta para “isto é IA?” muitas vezes é “não dá para saber”. Isso continua sendo útil: se uma imagem quer fazer você pagar, compartilhar ou entrar em pânico, não conseguir confirmá-la já é motivo suficiente para esperar.

## O que cada verificação pode e não pode dizer

| Verificação | Um acerto significa | Uma ausência significa |
| --- | --- | --- |
| Fonte original | Alguém responsável a publicou, com contexto | Você ainda não a encontrou |
| Content Credentials | Existe um registro assinado de origem e edições | Nada: são opcionais e podem ser removidas |
| Rótulo de origem IPTC | O arquivo declara uma fonte de IA | Nada: rótulos podem faltar ou ser apagados |
| Detector de marca d'água | A marca que ele conhece foi encontrada | Apenas que essa marca não foi detectada |
| Inspeção visual | Um motivo para duvidar | Nada: uma imagem limpa ainda pode ser gerada |

Leia a coluna da direita duas vezes. É ali que acontece a maioria dos erros.

## Passo 1: ache a fonte antes de dar zoom

Pergunte quem publicou primeiro, quando, e o que essa pessoa diz que a imagem mostra. Faça uma busca reversa de imagem em um buscador que você já usa. Procure uma cópia anterior, uma versão maior ou um veículo de notícias ou uma conta oficial que tenha assumido a responsabilidade por ela.

Esse passo também pega um problema que nenhum detector de IA pega: uma **foto real com legenda falsa**. Uma foto antiga de enchente apresentada como a enchente de hoje não é nada sintética, e ainda assim engana.

Se a afirmação importa, use os mesmos hábitos que usaria para respostas em texto. O [checklist de checagem de fatos de IA](@res:hallucination) é uma lista curta para isso.

## Passo 2: leia os dados de procedência

Algumas câmeras, editores e geradores anexam **Content Credentials**, baseadas no padrão C2PA. O [documento explicativo da C2PA](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) as descreve como um registro da procedência de um arquivo vinculado criptograficamente. Alterações que quebram o vínculo entre o registro e o arquivo podem ser detectadas.

O mesmo documento é claro quanto aos limites:

- A procedência sozinha não diz se o conteúdo é verdadeiro ou preciso.
- O histórico pode estar incompleto, por exemplo depois de uma edição em uma ferramenta que não o registra.
- As credenciais são opcionais, então a ausência delas não torna uma imagem indigna de confiança.

As [perguntas frequentes da C2PA](https://c2pa.org/faqs/) também dizem que os dados podem ser separados do arquivo. Marcas d'água ou impressões digitais invisíveis podem ajudar a recuperá-los, mas você não deve contar com isso em todas as imagens.

Um segundo sinal, mais simples, é um campo de metadados chamado Digital Source Type. O [guia de metadados de foto do IPTC](https://www.iptc.org/std/photometadata/documentation/userguide/) diz que mídia gerada por IA deve usar o valor `trainedAlgorithmicMedia`. É uma declaração escrita no arquivo, não uma constatação pericial.

## Uma verificação local rápida com Python

Este script procura em um arquivo alguns desses marcadores de texto. Ele roda offline, usa apenas a biblioteca padrão e não envia nada. Isso importa quando a imagem é privada.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

Salve como `scan_marks.py`. Rode `python3 scan_marks.py photo.jpg` no seu próprio arquivo, ou rode sem argumento para o autoteste, que imprime:

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Entenda bem o que é um acerto. O script **não verifica nenhuma assinatura**. Ele só percebe que certas letras aparecem em algum lugar do arquivo. Qualquer pessoa pode digitar essas letras em um arquivo, e dados comprimidos ou armazenados em outro lugar passarão despercebidos. Trate um acerto como motivo para inspecionar as credenciais com um verificador adequado.

Trabalhe com o arquivo original quando puder. Uma captura de tela é uma imagem nova da tela, então não espere que ela carregue os metadados do arquivo original. Peça a quem enviou o próprio arquivo.

## Passo 3: use um detector de marca d'água sabendo o alcance dele

O Google incorpora uma marca d'água invisível chamada SynthID no conteúdo dos seus modelos de IA, e o app Gemini pode verificá-la. Segundo a [página de ajuda do Google](https://support.google.com/gemini/answer/16722517):

- A verificação de marca d'água só reconhece conteúdo feito com ferramentas de IA do Google.
- Se o SynthID não for detectado, outro sistema de IA ainda pode ter feito a imagem.
- O resultado pode ser inconclusivo, por exemplo quando há pouco detalhe para carregar uma marca ou quando a edição foi muito pequena.
- O Gemini também pode ler Content Credentials da versão 2.2 em diante de produtos listados; metadados armazenados remotamente não são aceitos.
- Há limites de tamanho de arquivo e uma cota diária.

Ou seja, “o Gemini não encontrou SynthID” é uma afirmação restrita, não um atestado de que está tudo certo. Além disso, enviar o arquivo o entrega a um terceiro. Não envie documentos de identidade, imagens médicas ou fotos privadas de outras pessoas sem pensar; veja o [checklist de configurações de privacidade em IA](@guide:ai-privacy-checklist).

Sites que prometem uma única nota de “probabilidade de IA” merecem cautela. Pergunte com quais geradores foram testados, o que fazem com arquivos redimensionados ou recomprimidos e onde as evidências estão publicadas. Se você não conseguir descobrir, não trate a nota como prova.

## Passo 4: olhe a imagem, como último passo

O [comunicado público do FBI sobre fraudes com IA generativa](https://www.ic3.gov/PSA/2024/PSA241203) sugere procurar imperfeições como mãos ou pés distorcidos, dentes ou olhos irreais, rostos estranhos, acessórios inverossímeis, sombras imprecisas, marcas d'água e movimentos estranhos em vídeos.

Uma ordem prática para uma imagem estática:

1. Mãos, orelhas, dentes e olhos.
2. Texto em placas, crachás e embalagens.
3. Sombras e reflexos: eles concordam sobre onde está a luz?
4. Bordas onde cabelo, óculos ou joias encontram o fundo.
5. Detalhes repetidos ou derretidos em multidões e estampas.

São pistas, não testes. Fotos reais podem parecer estranhas por causa de borrão de movimento, filtros, compressão ou ajustes de embelezamento. Os geradores mudam, então uma falha que já foi comum pode não aparecer na próxima imagem que você vir. Se quiser entender como essas imagens são produzidas, leia o guia de [geradores de imagem com IA grátis](@guide:free-ai-image-generators).

## Um exemplo de decisão

Imagine uma foto encaminhada de uma ponte que desabou na sua cidade, com o pedido para compartilhar agora.

- Você pesquisa e não encontra nenhuma autoridade local ou veículo de notícias relatando o fato.
- O arquivo não tem credenciais, o que não diz nada.
- A verificação de marca d'água não aponta nada, o que só descarta o que essa verificação consegue ver.
- Um guarda-corpo parece torto de um jeito estranho, o que pode ser dano, compressão ou geração.

A conclusão correta é **não verificado**. Não compartilhe. Você não precisa provar que é falsa para se recusar a repassá-la.

## Quando há dinheiro ou segurança em jogo

Uma imagem falsa muitas vezes é só uma parte de um golpe: um “parente” no hospital, uma “encomenda” com foto de avaria, o perfil de alguém que você nunca encontrou. Nesses casos, pare de analisar pixels e confirme quem é a pessoa por um canal em que você já confia. O guia sobre [golpes por ligação com voz de IA e deepfake](@guide:voice-clone-scams) explica como combinar isso com a sua família.

Para os hábitos do dia a dia com ferramentas de IA, o [guia de uso seguro de IA](@guide:safety) e o [checklist de uso seguro de IA para imprimir](@res:safety) são bons companheiros. Se você mesmo publica imagens, diga quando a IA as criou ou alterou; a nossa [divulgação de conteúdo de IA](@page:ai) mostra um jeito de declarar isso.

## Para se aprofundar: verificar assinaturas é diferente de adivinhar

Dois tipos de ferramenta são fáceis de confundir. Um **verificador de procedência** confere uma assinatura: este registro foi assinado e ainda corresponde ao arquivo? Um **detector** estima algo a partir do conteúdo ou procura uma marca escondida. O primeiro pode ser firme sobre o registro e não dizer nada sobre arquivos que não têm nenhum. O segundo pode cobrir arquivos sem metadados, mas só até onde o método alcança.

Mesmo uma assinatura válida deixa uma pergunta: você confia em quem assinou, e o que exatamente essa pessoa ou entidade afirmou? O documento explicativo da C2PA atribui a um signatário apenas afirmações específicas listadas e diz que a identidade não é coberta pela especificação principal por si só. Leia o que o registro diz em vez de parar no selo.

## Principais pontos

- Comece pela fonte, não pelos pixels.
- Um acerto pode informar; uma ausência prova muito pouco.
- Saiba quais geradores um detector cobre.
- Quando alguém quiser dinheiro ou uma ação urgente, verifique a pessoa em vez da imagem.

## Perguntas frequentes

### Alguma ferramenta pode dizer com certeza que uma foto é real?

Não a partir da ausência de sinais. Uma procedência válida, de um signatário em quem você confia, pode sustentar de onde um arquivo veio. Ainda assim, não prova que a cena significa o que a legenda diz.

### Remover metadados quer dizer que alguém está escondendo algo?

Não necessariamente. Metadados podem se perder em cópias comuns, capturas de tela ou processamento. Dados ausentes são apenas ausentes.

### Devo confiar nos meus olhos para rostos?

Use-os para levantar dúvidas, não para resolvê-las. Verifique a fonte e, diante de pedidos de pessoas conhecidas, ligue para um número salvo.

### O que escrever se eu não conseguir decidir?

Diga “Não consegui verificar esta imagem” e liste o que você conferiu. Isso é mais útil do que um palpite confiante.
