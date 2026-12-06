---
id: clean-csv
title: Limpe um CSV bagunçado com IA e Python
description: Deixe a IA propor as regras de limpeza e o Python aplicá-las. Um script executável que mantém visíveis as linhas rejeitadas e conta cada registro.
order: 223
category: workflows
tags: CSV|limpeza de dados|Python
tagkeys: csv|data-cleaning|python
flow: Copie o arquivo bruto>Amostre com cuidado>A IA propõe regras>O Python as aplica>Confira as contagens
glance: A IA=propõe regras|O Python=as aplica sempre do mesmo jeito|Nunca=descartar ou adivinhar em silêncio
anchors: limpar CSV bagunçado|limpar CSV com Python|limpeza de dados com IA|script para limpar CSV
sources: Python: módulo csv|https://docs.python.org/3/library/csv.html;;RFC 4180: formato CSV|https://www.rfc-editor.org/rfc/rfc4180;;Python: codec utf-8-sig|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: injeção de CSV|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Intermediário
value: Um limpador testado, só com a biblioteca padrão, com regras explícitas de data e decimal, relatório de linhas rejeitadas, conciliação de registros e proteção contra fórmulas.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para limpar um CSV bagunçado com IA e Python, não cole o arquivo inteiro em um chatbot pedindo uma cópia limpa. Mostre os nomes das colunas e algumas linhas anonimizadas, peça que ele **proponha regras**, confira você mesmo essas regras e deixe um script aplicá-las. O script trata a linha 5.000 exatamente como a linha 5, guarda cada registro rejeitado com o motivo e pode ser executado de novo no mês que vem. Neste miniprojeto você constrói esse script usando apenas a biblioteca padrão.

## O arquivo bagunçado e o objetivo

A amostra é uma pequena exportação de pedidos com os problemas de sempre:

- uma marca de ordem de bytes no início e ponto e vírgula no lugar de vírgulas;
- dois estilos de data, e uma data que não existe;
- espaços extras nos nomes;
- a mesma categoria escrita de dois jeitos, mais uma desconhecida;
- o mesmo pedido lançado duas vezes, uma linha curta e uma célula que começa com `=`.

O objetivo não é um arquivo sem problemas. É um arquivo limpo **mais** uma lista do que não pôde ser limpo, em que bons + rejeitados + duplicados é igual ao número de registros de entrada. Linhas em branco são ignoradas.

## Passo 1: proteja o original

Mantenha o arquivo bruto somente para leitura e grave os resultados em um arquivo novo. Se os dados contiverem nomes, e-mails ou dados de contas, troque-os por valores inventados antes de mostrar qualquer coisa a um assistente online, e siga as regras da sua empresa. Veja [como usar IA com segurança](@guide:safety) e o [checklist de uso seguro](@res:safety).

## Passo 2: peça regras à IA, não dados

```text
Aqui estão os nomes das colunas e 8 linhas inventadas de uma exportação CSV.
Liste todos os problemas de qualidade de dados que você vê.
Para cada um, proponha uma regra: o que mudar, o que rejeitar e o que você não pode decidir.
Não reescreva as linhas. Se tiver dúvida, me pergunte sobre a ordem da data e o separador decimal.
```

A última frase é importante. `05/12/2026` é 5 de dezembro em uma convenção e 12 de maio em outra, e nada nesse único valor diz qual. `1.250` pode ser mil duzentos e cinquenta, ou um e um quarto. Esses são fatos sobre o sistema que exportou o arquivo; descubra-os, não deixe ninguém adivinhar. O mesmo vale para as categorias: o assistente pode sugerir que duas grafias são um só grupo, e você decide. [Prompts melhores](@guide:prompts) ajudam aqui, e se quiser receber as regras como dados, veja [JSON confiável vindo de um LLM](@guide:structured-output).

| Decisão | Quem decide | Onde fica |
| --- | --- | --- |
| Ordem da data, separador decimal | Você, a partir do sistema de origem | `RULES` |
| Quais grafias são uma só categoria | A IA sugere, você aprova | `RULES` |
| O que conta como duplicado | Você | o script |
| Aplicar as regras | Python | o script |

## Passo 3: aplique as regras em Python

O script precisa de Python 3.9 ou mais recente. Não usa rede nem chave.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

Salve como `clean_csv.py` e rode `python3 clean_csv.py`. Saída da execução em 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Entraram seis registros: dois saíram limpos, três foram rejeitados e um era duplicado. O número do registro conta os registros não vazios, com o cabeçalho como 1; ele pode diferir do número da linha em um editor se houver linhas em branco ou quebras de linha dentro de um campo.

## Passo 4: por que o script se comporta assim

**Leitura.** A [documentação do csv](https://docs.python.org/3/library/csv.html) do Python manda abrir arquivos com `newline=''` para que quebras de linha dentro de campos entre aspas sejam lidas corretamente; o script faz o equivalente com `io.StringIO`. O [codec `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) remove uma marca de ordem de bytes inicial, que de outra forma ficaria grudada no nome da primeira coluna. Um arquivo em outra codificação gera erro; descubra a codificação real e altere essa linha.

**Delimitador.** O script conta vírgulas, ponto e vírgula e tabulações na primeira linha. É um palpite simples que falha se um cabeçalho contiver os outros caracteres, então passe `delimiter=` quando você souber qual é. A biblioteca padrão também tem o `csv.Sniffer`, que é ele próprio uma heurística.

**Estrutura.** A [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), uma descrição informativa e não um padrão, diz que cada linha deveria ter o mesmo número de campos e que espaços fazem parte do campo. Arquivos reais variam. O script rejeita um registro com o número de campos errado em vez de completá-lo, porque o valor ausente pode estar no meio. `strict=True` faz uma entrada com aspas malformadas gerar erro.

**Valores.** O texto é normalizado para NFC, como descreve a [página do unicodedata](https://docs.python.org/3/library/unicodedata.html), e sequências de espaços em branco, incluindo quebras de linha dentro de um campo, viram um único espaço. Altere `tidy` se você tiver anotações em que as quebras de linha importam. Os valores monetários usam `Decimal` e um padrão estrito, então `1,2,3` é rejeitado em vez de lido como 123, e também `0.500` quando o ponto é o separador de milhar. Um valor como `1.250` ainda segue a sua configuração `decimal_mark`, por isso ela precisa estar certa.

**Duplicados.** Linhas são duplicadas apenas quando todas as colunas limpas coincidem. Duas compras reais com valores idênticos também seriam unidas, então inclua um ID de pedido na exportação, se puder.

**Fórmulas.** Uma célula como `=SUM(A1:A9)` pode ser executada por uma planilha. A [página da OWASP sobre injeção de CSV](https://community.owasp.org/attacks/CSV_Injection) lista os primeiros caracteres de risco. O script adiciona um apóstrofo inicial, mas a OWASP avisa que o Excel pode remover essa proteção depois de salvar e reabrir, e que nenhum método único serve para todos os programas. Trate arquivos de desconhecidos como não confiáveis.

## Passo 5: rode no seu próprio arquivo

Troque a amostra `RAW` por `open("orders.csv", "rb").read()`, edite `RULES`, apague o último `assert`, que só corresponde às contagens da amostra, e grave o resultado:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Depois, concilie. Conte os registros, compare um total que você conhece do sistema de origem e abra dez linhas limpas aleatórias ao lado das originais. Leia cada registro rejeitado. Se muitos têm o mesmo motivo, falta uma regra; adicione-a e rode o arquivo inteiro de novo. Não edite a saída à mão.

## Para se aprofundar: arquivos maiores e execuções repetidas

Esta versão mantém o arquivo inteiro na memória, o que serve para exportações modestas. Para as grandes, leia e grave registro a registro e armazene apenas um conjunto de chaves para detectar duplicados. Bibliotecas como o pandas oferecem mais ferramentas, ao custo de uma dependência e de uma adivinhação de tipos que você precisa controlar.

Guarde as regras e um pequeno arquivo de teste junto do script. Quando surgir um novo tipo de bagunça, primeiro acrescente uma linha ao arquivo de teste e depois mude a regra. Se o trabalho vive em uma planilha e o problema é uma fórmula e não a importação, use nosso guia de [IA para Excel](@guide:ai-for-excel). Regras sugeridas por IA podem estar erradas com toda a confiança, como outras [alucinações](@guide:hallucination); o [checklist de checagem de fatos](@res:hallucination) é um hábito útil.

## Perguntas frequentes

### Posso simplesmente enviar o CSV a uma ferramenta de IA e pedir que ela limpe?

Com um arquivo minúsculo e não sensível você pode tentar, mas precisa verificar cada linha. Um script torna as mudanças inspecionáveis e repetíveis.

### Por que não apagar as linhas ruins automaticamente?

Uma linha rejeitada pode ser um pedido real com um erro de digitação. Guarde-a com o motivo para que alguém corrija na origem.

### Como limpo datas em formatos misturados?

Liste, em ordem, os formatos que você sabe que a origem produz. Nunca adicione dia primeiro e mês primeiro para o mesmo padrão: valores ambíguos seriam lidos pelo que vier antes.

### O script altera meu arquivo original?

Não. A amostra lê bytes de uma string, e a versão com arquivo só lê a entrada. Grave em um arquivo com outro nome.
