---
id: ocr-text
title: OCR grátis: tire o texto de uma foto ou PDF digitalizado
seo_title: OCR grátis: copiar texto de fotos e PDFs digitalizados
description: Jeitos grátis de transformar foto ou PDF digitalizado em texto: celular, Windows, Google Docs, Tesseract, OCRmyPDF e um script Python que acha erros.
order: 214
category: workflows
tags: OCR|PDF digitalizado|ferramentas grátis
tagkeys: ocr|pdf|free-tools
flow: Obtenha uma imagem limpa>Escolha uma ferramenta>Extraia o texto>Confira números e nomes>Salve junto com o original
glance: Uma foto=ferramentas de texto do celular ou do Windows|PDF digitalizado=OCRmyPDF|Sempre confira=números, nomes, tabelas
anchors: OCR grátis|copiar texto de uma imagem|tornar PDF digitalizado pesquisável|conferir erros de OCR
sources: Ajuda do Google Drive: converter PDF e fotos em texto|https://support.google.com/drive/answer/176692?hl=en;;Apple: copiar texto de uma foto com o Texto ao Vivo|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: usar a Ferramenta de Captura|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copiar texto de imagens no OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: melhorar a qualidade do resultado|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: uso na linha de comando|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: arquivos de dados de idiomas|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introdução|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: livro de receitas|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Iniciante
value: Uma tabela de decisão para caminhos de OCR grátis e uma checagem executável em Python que encontra dígitos errados pela taxa de erro de caracteres, palavras misturadas e totais refeitos.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Precisa das palavras de uma foto ou digitalização sem digitar tudo de novo? Use o que você já tem. Para uma única foto, use a ferramenta de texto do celular ou do computador. Para uma imagem ou um PDF pequeno que você tem permissão de enviar, abra-o com o Google Docs a partir do Google Drive. Para um PDF digitalizado que você quer manter privado e pesquisável, rode o **OCRmyPDF** no seu próprio computador. Depois confira cada número e nome com o original, porque o OCR comete erros silenciosos.

OCR significa reconhecimento óptico de caracteres: um software olha uma imagem de letras e adivinha quais são os caracteres. A palavra "adivinha" importa. Uma digitalização que parece perfeita para você ainda pode transformar um 7 em 1.

## Escolha o caminho em uma tabela

| Seu material | Caminho grátis | Fica no seu aparelho? | Cuidado com |
| --- | --- | --- | --- |
| Uma foto salva no iPhone | Texto ao Vivo | Confira os termos de privacidade da Apple | Não disponível em todo idioma ou região |
| Algo na tela do Windows 11 | Ferramenta de Captura, Text actions | Sim, segundo a Microsoft | Copie e cole, depois confira |
| Uma imagem dentro das suas notas | OneNote, Copy Text from Picture | Depende da sua sincronização | O reconhecimento pode demorar |
| Uma imagem ou PDF pequeno | Google Drive, abrir com Google Docs | Não, o arquivo é enviado | Tabelas e colunas costumam se perder |
| PDF digitalizado, muitas páginas | OCRmyPDF | Sim | Instalação e terminal |
| Imagens avulsas em um script | Tesseract | Sim | A qualidade da imagem pesa muito |

Antes de enviar documentos de identidade, prontuários ou contratos para qualquer lugar, leia o [checklist de configurações de privacidade](@guide:ai-privacy-checklist). Se você não tem o direito de compartilhar o documento, mantenha-o no computador.

## Caminho 1: a ferramenta que você já tem

**iPhone.** O [guia da Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) descreve assim: confirme que o Texto ao Vivo está ativado nos ajustes de Idioma e Região, abra a foto, toque no botão de detectar texto, selecione o texto e copie. Cole em uma nota. O Texto ao Vivo não é oferecido para todos os idiomas e regiões, então veja se o seu está incluído.

**Windows 11.** A [página da Microsoft sobre a Ferramenta de Captura](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) diz para fazer um recorte, escolher **Text actions** (ações de texto) e copiar parte ou todo o texto. A Microsoft afirma que esse reconhecimento roda localmente no seu aparelho.

**OneNote.** Insira a imagem, clique com o botão direito e escolha **Copy Text from Picture** (copiar texto da imagem). Em uma impressão de várias páginas, o OneNote pode copiar uma página ou todas. A [Microsoft observa](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) que o comando pode não aparecer de imediato enquanto a imagem ainda está sendo processada.

## Caminho 2: do Google Drive para o Google Docs

No computador, envie o arquivo para o Drive, clique com o botão direito, escolha **Abrir com** e depois **Google Docs**. Você recebe um documento novo com o texto reconhecido.

A [página de ajuda do Google](https://support.google.com/drive/answer/176692?hl=en) define condições que vale conhecer antes de culpar a ferramenta:

- O arquivo deve ter 2 MB ou menos.
- O texto deve ter pelo menos 10 pixels de altura.
- A página precisa estar na posição certa, então gire-a antes.
- Imagens nítidas, com luz uniforme e bom contraste funcionam melhor, assim como fontes comuns.
- Negrito, itálico e quebras de linha provavelmente são mantidos. Listas, tabelas, colunas e notas de rodapé provavelmente não.

Se o seu PDF for maior, divida-o ou use o caminho local abaixo.

## Caminho 3: local e privado, para PDFs digitalizados

O [OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) é de código aberto. Ele usa o motor Tesseract e adiciona uma camada de texto a um PDF digitalizado, para você pesquisar e copiar enquanto a página continua com a aparência da digitalização. Depois de instalá-lo (siga a documentação para o seu sistema), o comando básico é:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

Opções úteis do [livro de receitas](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l eng+fra` para idiomas misturados; cada pacote de idioma precisa estar instalado. Sem `-l`, assume-se inglês.
- `--deskew` endireita páginas levemente inclinadas.
- `--rotate-pages` corrige páginas de lado ou de cabeça para baixo.
- `--sidecar output.txt` também grava o texto reconhecido em um arquivo simples.

Se o PDF já contém texto, o programa para com um erro por padrão. É um sinal de que talvez você nem precise de OCR: tente primeiro selecionar o texto no seu leitor de PDF.

Para uma única imagem, a [linha de comando do Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) imprime o texto na tela usando `-` como nome de saída:

```bash
tesseract page.png - -l eng
```

A [lista de idiomas](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) dá um código a cada idioma, como `vie` para o vietnamita. Acrescentar `tsv` no fim do comando gera uma tabela com uma coluna `conf`, um valor de confiança para cada palavra reconhecida. Valores baixos indicam onde olhar primeiro. Um valor alto não prova que está certo.

## Quando o resultado é lixo

Conserte a imagem antes de trocar de ferramenta. O [guia de qualidade do Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) lista as causas comuns:

| Sintoma | Causa provável | O que tentar |
| --- | --- | --- |
| Muitas letras erradas em toda parte | Resolução baixa | Digitalizar de novo a 300 DPI ou mais |
| Linhas fundidas ou embaralhadas | Página inclinada | Endireitar ou refotografar de frente |
| Símbolos estranhos nas bordas | Bordas escuras do scanner | Recortá-las |
| Resultado vazio ou ruim em recorte justo | Sem margem, ou margem enorme | Deixar uma pequena borda |
| Pontinhos lidos como pontuação | Ruído | Luz melhor, digitalização mais limpa |
| Valores de tabela bagunçados | Layout não compreendido | Recortar colunas ou digitar a tabela |

Com o celular, segure-o paralelo à página, ilumine de lado para evitar reflexo e preencha o enquadramento com a página.

Letra de mão é um problema à parte. A documentação do OCRmyPDF diz que ele não reconhece manuscritos. Ela também avisa que a ordem de leitura em várias colunas pode sair errada e que o resultado pode vir sem sentido.

## Confira os erros, não só passe os olhos

Passar os olhos perde exatamente os erros que custam dinheiro. Use três checagens baratas:

1. **Meça** em uma amostra: digite algumas linhas à mão e compare.
2. **Sinalize palavras suspeitas** que misturam letras e dígitos, como `B1ue`.
3. **Recalcule** tudo o que tem conta: valores por linha e totais.

Salve isto como `check_ocr.py` e execute `python3 check_ocr.py`. Usa apenas a biblioteca padrão. O recibo é **inventado à mão** para ilustrar o método; nenhum motor de OCR o produziu.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Ele imprime:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Três caracteres errados dão uma taxa de erro de apenas 3,4 por cento, o que parece bom. Mesmo assim, o total está errado. O terceiro erro, 57000 lido como 51000, não mistura letras com dígitos, então só a checagem aritmética o pega. Por isso uma única pontuação não basta.

Adapte os padrões de `check_sums` ao seu layout e substitua `TRUTH` e `OCR` pelo seu texto. Atualize ou remova as linhas `assert`, que fixam os resultados da amostra.

## Limpando com um assistente de IA

Um assistente de chat consegue consertar quebras de linha ou transformar linhas em tabela. Ele também pode "corrigir" um número em silêncio ou inventar uma palavra que falta, uma forma de [alucinação](@guide:hallucination). Peça que mantenha cada caractere inalterado, a menos que você aprove, que marque trechos ilegíveis como `[?]`, e depois compare a saída com o texto do OCR, não só com a sua memória.

Para documentos longos, veja [como resumir PDFs com IA](@guide:ai-summarize-documents) e rode o OCR antes. Para levar tabelas a uma planilha, leia [IA para Excel](@guide:ai-for-excel). Mantenha por perto o [checklist de checagem de fatos](@res:hallucination) para os números que for citar.

## Para se aprofundar

**Taxa de erro de caracteres e de palavras.** O script calcula a distância de edição (inserções, exclusões, substituições) dividida pelo tamanho do texto de referência. A taxa de erro de palavras faz o mesmo com palavras e é mais severa, pois uma letra errada estraga a palavra inteira. Ambas precisam de uma referência confiável digitada por uma pessoa.

**Unicode importa em idiomas com acentos.** A mesma letra acentuada pode ser guardada como um único ponto de código ou como letra mais marca. O script normaliza os dois textos para uma mesma forma antes, para que um texto idêntico na aparência não conte como erro.

**Amostre onde dói.** Em um acervo longo, confira páginas das piores digitalizações, não só a primeira. Confira cada número em qualquer documento jurídico, médico ou financeiro, seja qual for a taxa de erro.

**Guarde o original.** A saída do OCR é uma cópia de conveniência. A digitalização continua sendo a prova, então guarde as duas e nomeie-as de forma igual.

## Onde isto não funciona

Fontes estilizadas, carimbos sobre o texto, papel térmico desbotado, letra de mão e layouts densos de várias colunas costumam derrotar ferramentas grátis. Nesses casos, digitar à mão pode ser mais rápido que corrigir. A checagem aritmética só ajuda onde os números precisam bater; ela não verifica um número de conta errado nem um nome mal lido.

## Ideias principais

- Use a ferramenta embutida do celular ou do Windows para uma única imagem.
- Use o OCRmyPDF quando um PDF digitalizado precisar ficar no seu computador.
- Melhore a imagem antes de trocar de ferramenta.
- Verifique números e nomes e recalcule os totais.
- Guarde a digitalização original junto do texto.

## Perguntas frequentes

### OCR grátis serve para notas fiscais e faturas?

Muitas vezes para um primeiro rascunho, nunca sem conferência. Recalcule os totais e compare os identificadores caractere por caractere.

### Como saber se um PDF é digitalizado?

Tente selecionar uma frase no seu leitor. Se só der para selecionar a página inteira como imagem, provavelmente é uma digitalização.

### O OCR mantém o layout da minha tabela?

Não conte com isso. O Google diz que tabelas e colunas provavelmente não são detectadas, e o guia do Tesseract diz que tabelas são difíceis sem trabalho extra de layout.

### É seguro enviar um documento para OCR?

Depende do documento e do serviço. Para material sensível, prefira uma ferramenta local e leia os termos de dados do serviço.

A seguir: [use IA para resumir o texto extraído](@guide:ai-summarize-documents).
