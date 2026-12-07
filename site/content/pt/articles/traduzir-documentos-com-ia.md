---
id: ai-translation
title: Traduzir documentos com IA mantendo os termos consistentes
description: Defina o glossário, traduza por seções com ele anexado e confira termos e números por código. Inclui um verificador offline pronto para rodar.
order: 222
category: workflows
tags: tradução com IA|glossário|documentos
tagkeys: ai-translation|glossary|documents
flow: Extrair o texto>Combinar um glossário>Traduzir por seção>Conferir por código>Revisão humana
glance: Ferramenta central=um glossário aprovado|Conferir=termos, números, marcadores|Ainda necessário=um leitor do idioma de destino
anchors: traduzir documentos com IA|glossário para tradução com IA|terminologia consistente na tradução|tradução de documentos com IA
sources: DeepL API: glossários|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossários|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: boas práticas de prompt|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Iniciante
value: Uma rotina que começa pelo glossário e um verificador testado (biblioteca padrão) que trata termos sobrepostos e relata termos ausentes, números alterados e marcadores perdidos.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O erro mais comum é colar um documento longo em uma janela de chat e pedir a tradução, sem lista de termos. Para **traduzir documentos com IA** e manter a terminologia consistente, faça quatro coisas: combine um glossário antes de começar, envie o glossário pertinente junto com cada seção, confira por código os termos e os números da saída e peça a alguém que leia o idioma de destino para revisar. O glossário é a parte que as pessoas pulam, e é ela que impede um recurso do produto de aparecer com três nomes.

## Erro 1: começar sem glossário

Um modelo escolhe uma palavra razoável a cada vez. Razoável não é o mesmo que idêntico, principalmente quando o documento é traduzido em várias requisições. Anote os termos que não podem variar:

- nomes de produtos, recursos e menus, inclusive os que ficam no idioma original;
- cargos e papéis, como “proprietário” versus “administrador”;
- palavras jurídicas, médicas ou técnicas com equivalente acordado na sua organização;
- palavras ambíguas, com o sentido pretendido.

Duas colunas bastam: termo de origem e termo de destino. Mantenha o arquivo em CSV, para que pessoas e programas consigam ler. Você pode pedir a um modelo que proponha termos candidatos a partir do original, mas alguém que conheça a área deve aprovar cada linha. Uma entrada errada no glossário é repetida fielmente em todo lugar.

O exemplo abaixo vai do inglês para o francês:

| Termo de origem | Francês aprovado | Observação |
| --- | --- | --- |
| workspace | espace de travail | A área compartilhada, não uma mesa |
| billing account | compte de facturation | Não abreviar para “compte” |
| workspace owner | propriétaire de l'espace de travail | Um papel com direitos extras |

## Erro 2: mandar uma requisição gigante, ou frases isoladas

Uma requisição gigante é difícil de conferir e pode bater em um limite de saída; veja [o que são tokens](@guide:tokens) e [como funciona a janela de contexto](@guide:context). Frases soltas perdem o contexto que define o que “it” ou “charge” significam. Divida por título ou seção, mantenha as quebras de parágrafo e numere os arquivos.

Um prompt que você pode adaptar:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[uma seção do original]
</document>
Traduza o documento para o francês, para clientes empresariais.
Use o termo de destino do glossário para cada termo de origem, ajustando apenas a gramática, como a concordância.
Mantenha sem mudança de sentido as quebras de parágrafo, os números, as datas e o texto entre {chaves}.
Se uma frase for ambígua ou faltar um termo no glossário, liste isso depois da tradução.
```

O [guia de prompts da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recomenda tags no estilo XML para separar instruções da entrada, colocar documentos longos perto do topo e explicar o motivo de uma instrução. Há mais em [como escrever melhores prompts](@guide:prompts). Se você chama um modelo por API, coloque as regras permanentes em um [prompt do sistema](@guide:system-prompts).

## Erro 3: presumir que o glossário da ferramenta se comporta como você imagina

Serviços de tradução dedicados têm recursos de glossário, com regras que vale ler antes. Estes pontos estavam nas páginas oficiais em 2026-12-05.

| Serviço | O que a página diz |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Um glossário contém dicionários, um por par de idiomas, e é selecionado com `glossary_id`. A tradução de documentos com glossário exige `source_lang`. Tamanho máximo de 10 MiB; o tailandês não é compatível com glossários. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | A correspondência diferencia maiúsculas e minúsculas por padrão, e isso pode ser desativado. Um glossário CSV ou TSV de uma direção tem duas colunas e nenhuma linha de cabeçalho. Termos com mais de 1.024 bytes são ignorados, assim como certas stopwords. |

Estas são APIs para desenvolvedores. Um app ou site de consumo da mesma empresa pode oferecer recursos diferentes, então confira a ajuda do produto que você realmente usa. Planos, preços e idiomas compatíveis mudam.

## Erro 4: conferir só lendo por cima

Uma tradução fluente ainda pode omitir uma frase, transformar 30 dias em 60 ou trocar o nome de um papel. Um script não julga estilo, mas compara o que dá para contar. O abaixo precisa apenas de Python 3.9 ou mais recente, sem rede e sem chave. Ele:

1. carrega um glossário de duas colunas e rejeita duplicatas ou células vazias;
2. conta primeiro os termos mais longos, para que “workspace” dentro de “workspace owner” não seja contado duas vezes;
3. compara números e `{placeholders}`;
4. confere parágrafo por parágrafo, depois de confirmar que as contagens de parágrafos batem.

O texto é normalizado antes, porque uma letra acentuada pode ser armazenada como um único caractere ou como letra mais um sinal; a [página do unicodedata do Python](https://docs.python.org/3/library/unicodedata.html) explica a forma NFC usada aqui.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

Salve como `check_terms.py` e rode `python3 check_terms.py`. Saída da execução em 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Para usar nos seus arquivos, substitua as três strings de exemplo pelo conteúdo do seu glossário, da seção de origem e da seção traduzida, e remova as duas linhas `assert`, que só testam a amostra.

### O que o script não pega

Ele compara formas exatas das palavras. Plurais, terminações de caso e outras flexões serão relatados como ausentes mesmo quando corretos; então liste as formas esperadas ou trate o relatório como uma lista do que conferir. Não funciona para idiomas escritos sem espaços entre palavras, como japonês, chinês ou tailandês. A comparação de números ignora pontos e vírgulas para que 1,000.5 e 1.000,5 coincidam, o que também significa que 1.5 e 15 parecem iguais. Números escritos por extenso, unidades convertidas e datas reformatadas precisam de uma pessoa.

## Erro 5: pular a revisão humana e a questão da privacidade

Peça ao revisor que olhe os pontos onde o erro custa mais: negações, valores, prazos, obrigações (“may” versus “must”), nomes e títulos. Pedir ao modelo que traduza o resultado de volta pode revelar um “não” perdido, mas uma retrotradução que soa bem não prova que a tradução está certa. Modelos também podem acrescentar ou suavizar conteúdo, o problema descrito em [alucinação de IA](@guide:hallucination). Nosso [checklist de checagem de fatos](@res:hallucination) serve para essa passada.

Antes de enviar qualquer coisa, pergunte se o documento pode sair da sua organização. Contratos, arquivos de RH e informações de pacientes muitas vezes não podem. Veja [como usar IA com segurança](@guide:safety) e tenha por perto o [checklist de uso seguro](@res:safety).

Se o original é um documento digitalizado, [transforme a imagem em texto](@guide:ocr-text) e revise esse texto primeiro. Se você só precisa da ideia geral e não de uma tradução, [resumir o documento](@guide:ai-summarize-documents) é uma tarefa diferente e menor.

## Para se aprofundar: manter a consistência entre versões

Trate o glossário como código-fonte. Dê a ele uma versão, registre quem aprovou cada mudança e guarde qual versão foi usada em cada arquivo traduzido. Quando o documento original for revisado, traduza apenas as seções alteradas, mas rode o verificador no documento inteiro, para que as seções antigas sejam comparadas com o novo glossário.

Quando houver muitos arquivos, envie só as linhas do glossário cujo termo de origem aparece na seção atual. Isso mantém as requisições curtas e facilita ao revisor ver quais regras foram aplicadas. Guarde um par de tradução aprovado de alguns parágrafos difíceis e rode-os de novo quando trocar de modelo ou de prompt, como descrito em [como testar respostas de IA](@guide:llm-eval).

Quando essa abordagem não basta: traduções certificadas, juramentadas ou regulamentadas têm exigências próprias, e um rascunho de IA não as atende por si só. Pergunte ao órgão que vai receber o que ele aceita.

## Perguntas frequentes

### A IA consegue traduzir um PDF inteiro mantendo o layout?

Alguns serviços traduzem arquivos de documento diretamente, mas o resultado depende do formato e do produto. Confira algumas páginas com tabelas, notas de rodapé e cabeçalhos antes de confiar, e compare os números com o original.

### Qual deve ser o tamanho do meu glossário?

Comece pelos termos que causariam confusão real se variassem. Uma lista curta, aprovada e mantida por pessoas é mais útil do que uma longa que ninguém conferiu.

### Por que o modelo ignora um termo do glossário?

O glossário pode estar enterrado em um prompt longo, o termo pode aparecer em outra forma gramatical ou duas entradas podem conflitar. Envie menos entradas e pertinentes, diga que são obrigatórias e confira a saída por código.

### Um chatbot geral ou um serviço de tradução é melhor?

Depende do par de idiomas e do texto. Traduza a mesma página representativa com os dois e peça a um leitor do idioma de destino que compare sem saber qual é qual.
