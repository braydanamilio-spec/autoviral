---
id: sharpen-photo
title: Como deixar uma foto borrada nítida com IA, e onde ela falha
seo_title: Como tirar o desfoque de foto com IA (e limites)
description: Como deixar uma foto borrada nítida: identifique o desfoque, escolha filtro ou restauração com IA e confira detalhes que o programa pode ter inventado.
order: 237
category: workflows
tags: nitidez de fotos|ampliação com IA|edição de imagens
tagkeys: photo-sharpening|ai-upscaling|image-editing
flow: Ache o original>Identifique o desfoque>Escolha um método>Compare em tamanho real>Rotule o resultado
glance: Leve falta de nitidez=tente um filtro|Resultado de IA=uma estimativa, não uma recuperação|Nunca confie nele para=rostos, placas, documentos
anchors: deixar foto borrada nítida|tirar desfoque de foto com IA|limites dos ampliadores de foto com IA|corrigir foto fora de foco
sources: Google Fotos: recursos de edição|https://www.google.com/photos/editing/;;Pillow: referência do ImageFilter|https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html;;Repositório do Real-ESRGAN|https://github.com/xinntao/Real-ESRGAN;;Repositório e nota do PULSE|https://github.com/adamian98/pulse;;Google: geração e edição de imagens com Gemini|https://aistudio.google.com/docs/image-generation
related: free-ai-image-generators, spot-ai-images, ocr-text, ai-privacy-checklist
level: Iniciante
value: Uma demonstração executável de que dois sinais diferentes podem virar valores idênticos ao desfocar, além de uma tabela de sintomas para escolher a correção e checagens de detalhes inventados.
format: troubleshooting
opening: myth
date: 2027-03-05
publish_at: 2027-03-05T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Os filmes sugerem que dá para ampliar um borrão e apertar “melhorar” até a verdade aparecer. O software real não pode prometer isso. Para **deixar uma foto borrada nítida**, primeiro procure um original melhor, depois descubra que tipo de desfoque você tem e então tente a correção mais suave que funcione. Ferramentas de IA podem fazer uma imagem parecer muito mais nítida, mas parte dessa nitidez pode ser um palpite do modelo.

Isso não é problema em uma foto de férias que você quer imprimir. É problema quando alguém vai usar a imagem para decidir quem é uma pessoa, o que diz um número ou o que aconteceu.

## Antes de qualquer ferramenta: ache um arquivo melhor

Muitas fotos “borradas” são apenas cópias pequenas ou muito comprimidas.

- Procure no rolo da câmera original ou na biblioteca na nuvem, não na cópia enviada por um app de conversa.
- Peça ao remetente o arquivo em si, não uma captura de tela dele.
- Veja as fotos vizinhas. Uma rajada ou uma segunda tentativa pode estar nítida.
- Para uma foto impressa, digitalize a cópia de novo com o vidro limpo em vez de ampliar um scan antigo.
- Mantenha o original intocado e edite uma cópia.

Um quadro real mais nítido vence qualquer reconstrução, porque guarda informação que foi de fato capturada.

## Identifique o problema

Amplie para o tamanho real e olhe as bordas pequenas.

| O que você vê | Causa provável | O que tentar primeiro |
| --- | --- | --- |
| Levemente sem nitidez em tudo | Pequeno erro de foco ou redimensionamento | Um filtro de nitidez, intensidade baixa |
| Bordas duplicadas ou arrastadas em uma direção | Câmera tremida ou assunto em movimento | Um recurso de remover desfoque, com expectativas modestas |
| Assunto sem nitidez, fundo nítido | O foco caiu atrás do assunto | Remoção de desfoque com IA, conferindo bem os rostos |
| Blocos quadrados e halos | Compressão forte | Ache o arquivo original |
| Nítida, mas minúscula | Baixa resolução | Um ampliador |
| Granulado e pontinhos coloridos | Ruído por pouca luz | Reduza o ruído antes de aplicar nitidez |

Ampliar e dar nitidez são tarefas diferentes. Ampliar acrescenta pixels. Dar nitidez ou remover desfoque muda a aparência das bordas. Uma ferramenta pode fazer bem uma e mal a outra.

## Correção 1: um filtro de nitidez comum

Um filtro clássico não inventa objetos. Ele aumenta o contraste ao redor de bordas que já existem. Na biblioteca Pillow do Python, a [referência do ImageFilter](https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html) lista o `UnsharpMask` com três ajustes: raio (radius), porcentagem (percent, a intensidade) e um limiar (threshold) para a menor mudança de brilho a realçar. Editores de foto oferecem controles parecidos, com nomes que variam.

Comece baixo. Procure contornos claros ao redor de bordas escuras, pele áspera e granulado mais forte. Isso indica que passou do ponto. Avalie no tamanho real e depois no tamanho em que as pessoas vão ver.

## Correção 2: o botão de remover desfoque de um app de fotos

O Google descreve o Photo Unblur na sua [página de edição do Fotos](https://www.google.com/photos/editing/) como um recurso que melhora fotos fora de foco, novas e antigas, e na seção de perguntas diz que ele foi feito para tratar desfoque de movimento e tremor de câmera. Os passos mostrados lá são: abra a foto borrada, toque em Edit, toque em Actions e selecione Unblur (nomes dos botões em inglês). Menus mudam, e um recurso pode não aparecer em todo aparelho ou conta, então siga a página atual se o seu for diferente.

Teste em uma cópia e compare lado a lado com o original.

## Correção 3: um modelo de IA de restauração ou ampliação

O [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) é um projeto de código aberto para restaurar e ampliar imagens e vídeo. O repositório diz que os modelos são treinados com dados sintéticos e inclui modelos voltados a imagens de anime. Oferece um script em Python e um programa portátil, e avisa que a versão portátil pode ter pequenas diferenças e mostrar inconsistências em blocos porque processa a imagem em pedaços.

Escolha um modelo feito para o seu tipo de imagem. Um modelo adequado a desenhos pode achatar a textura de uma fotografia. Se for rodar um script, um [ambiente virtual em Python](@guide:python-venv) separa os pacotes dele do resto do seu trabalho.

## Correção 4: pedir a um editor de imagem por conversa

Alguns assistentes editam uma imagem enviada a partir de uma instrução em texto. O Google documenta isso para a [edição de imagens do Gemini](https://aistudio.google.com/docs/image-generation), informa que as imagens geradas levam uma marca d'água SynthID e lembra os usuários de ter os direitos sobre o que enviam. Esse caminho redesenha o conteúdo, então peça pouco e com precisão:

```text
Reduza o desfoque desta foto e mantenha o resto sem alterações.
Não mude rostos, expressões, textos, logotipos, cores nem o enquadramento.
Não adicione nem remova objetos.
Se um detalhe estiver ilegível, deixe-o sem nitidez em vez de adivinhar.
```

A instrução reduz a chance de mudanças. Não garante nada, então você ainda precisa comparar. Para saber o que são esses editores, veja os [geradores de imagem com IA grátis](@guide:free-ai-image-generators).

## Por que o detalhe perdido não volta simplesmente

O desfoque mistura valores vizinhos. Originais diferentes podem dar exatamente o mesmo resultado borrado, e aí nenhum método consegue saber, só por esse resultado, de qual você partiu. Este pequeno script mostra isso em uma única linha de valores de brilho de pixels:

```python
def blur(row):
    """Average each group of three neighbouring pixels."""
    return [sum(row[i:i + 3]) // 3 for i in range(len(row) - 2)]

flat = [100] * 9              # plain grey
striped = [160, 40, 100] * 3  # strong fine detail

assert flat != striped
assert blur(flat) == blur(striped) == [100] * 7
print("original A:", flat)
print("original B:", striped)
print("both blur to:", blur(flat))
```

Uma linha cinza lisa e outra fortemente listrada ficam idênticas. O desfoque real de câmera é mais complicado, e parte dele pode ser revertida, sobretudo quando é leve e bem conhecido. A ideia permanece: onde o detalhe sumiu, uma ferramenta que mostra detalhe o trouxe de outro lugar, como dos dados de treino.

O projeto de ampliação de rostos [PULSE](https://github.com/adamian98/pulse) diz isso com clareza. A nota dele afirma que cria rostos imaginários de pessoas que não existem e que não ajudará a identificar nem a reconstruir a imagem original. Essa nota vale para o PULSE, não para todo produto. Mesmo assim, é um bom alerta para qualquer melhorador de rostos.

## Confira se há detalhe inventado

Coloque as duas versões lado a lado no mesmo zoom e passe por esta lista.

- **Rostos:** formato dos olhos, dentes, pintas, rugas. Pergunte a quem conhece a pessoa se ainda parece com ela.
- **Texto:** letreiros, rótulos, placas de carro. Uma letra nítida pode ser a letra errada.
- **Padrões:** tecido, cabelo, folhas, tijolos. Fique atento a texturas repetidas ou com cara de cera.
- **Mãos e objetos pequenos:** conte dedos, botões e vidros de janela.
- **Bordas:** procure halos e contornos que se deslocaram.

Se um detalhe só existe na versão processada, trate como não confirmado. Para ler texto de uma imagem, trabalhe a partir do original e confira a olho, como descrito em [OCR grátis para fotos e scans](@guide:ocr-text).

## Quando parar

Pare quando cada nova passada acrescentar aspereza sem acrescentar nada que você possa verificar. Encadear várias ferramentas tende a empilhar os palpites delas. Às vezes o resultado honesto é uma impressão menor: uma foto sem nitidez exibida pequena costuma ficar melhor que uma grande com rosto de plástico.

Não use uma imagem melhorada por IA para identificar um suspeito, resolver uma disputa, interpretar uma imagem médica ou confirmar um documento. Guarde o original e entregue-o a quem tem qualificação para examiná-lo.

## Privacidade e honestidade

Muitas ferramentas enviam sua foto para um servidor. Antes de mandar fotos de família, de crianças, documentos de identidade ou material de trabalho, leia como o serviço trata os envios. O [checklist de privacidade em IA](@guide:ai-privacy-checklist) ajuda, e a [política de privacidade](@page:privacy) deste site cobre nossas páginas. No momento não oferecemos uma ferramenta para dar nitidez em fotos. Nosso [compressor de imagens](/pt/apps/image-compressor/) serve para redimensionar e reduzir arquivos. Ele não restaura detalhes.

Ao compartilhar uma imagem melhorada em que a exatidão importa, diga que ela foi processada com IA e guarde o original. Os leitores podem conhecer o outro lado do problema em [como saber se uma imagem foi gerada por IA](@guide:spot-ai-images).

## Para se aprofundar

**Ordem das operações.** Uma ordem sensata é cortar, reduzir ruído, remover desfoque ou ampliar e depois aplicar uma leve nitidez para o tamanho final. Dar nitidez no ruído primeiro faz o ruído parecer detalhe.

**Salve sem novos danos.** Mantenha uma cópia de trabalho sem perdas e exporte uma comprimida só no fim.

**Movimento versus foco.** O desfoque de movimento tem direção. O erro de foco se espalha de modo mais uniforme. Uma ferramenta feita para um pode fazer pouco pelo outro.

**Compare com justiça.** Um resultado ampliado ao lado de um original pequeno sempre impressiona. Veja os dois no mesmo tamanho de exibição.

**Registre o que fez.** Anote a ferramenta, o modelo e os ajustes junto do arquivo exportado, para que você ou outra pessoa possa repetir ou questionar o resultado.

## Perguntas frequentes

### A IA consegue deixar uma foto borrada perfeitamente nítida?

Não de forma confiável. Muitas vezes ela melhora a aparência de uma foto levemente sem nitidez. Onde falta informação, ela estima, e a estimativa pode estar errada mesmo parecendo convincente.

### Posso deixar uma foto borrada nítida sem IA?

Sim, se a falta de nitidez for leve. Uma máscara de nitidez aumenta o contraste das bordas sem modelo generativo. Ela não recupera um detalhe que nunca foi registrado.

### Um ampliador é a mesma coisa que uma ferramenta de remover desfoque?

Não. O ampliador aumenta as dimensões em pixels. Remover desfoque tenta corrigir a falta de nitidez ou o arrasto. Alguns produtos combinam as duas coisas.

### Posso usar uma foto melhorada para identificar alguém?

Não confie nela. A melhoria pode mudar traços do rosto. Use o arquivo original e procure um perito qualificado.
