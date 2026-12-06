---
id: clean-csv
title: Pulire un CSV disordinato con l'IA e Python
description: Lascia che l'IA proponga le regole di pulizia e che Python le applichi. Uno script eseguibile che tiene visibili le righe scartate e conta ogni record.
order: 223
category: workflows
tags: CSV|pulizia dei dati|Python
tagkeys: csv|data-cleaning|python
flow: Copia il file grezzo>Campiona in sicurezza>L'IA propone le regole>Python le applica>Riconcilia i conteggi
glance: L'IA fa=propone regole|Python fa=le applica sempre nello stesso modo|Mai=eliminare o tirare a indovinare in silenzio
anchors: pulire un CSV disordinato|pulire CSV con Python|pulizia dati con IA|script di pulizia CSV
sources: Python: modulo csv|https://docs.python.org/3/library/csv.html;;RFC 4180: formato CSV|https://www.rfc-editor.org/rfc/rfc4180;;Python: codec utf-8-sig|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Intermedio
value: Un pulitore testato con la sola libreria standard, con regole esplicite per date e decimali, un rapporto delle righe scartate, la riconciliazione dei record e la protezione dalle formule dei fogli di calcolo.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T08:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Per pulire un CSV disordinato con l'IA e Python, non incollare l'intero file in un chatbot chiedendo una copia pulita. Mostragli i nomi delle colonne e alcune righe anonimizzate, chiedigli di **proporre regole**, controlla tu quelle regole e lascia che uno script le applichi. Lo script tratta la riga 5.000 esattamente come la riga 5, conserva ogni record scartato con un motivo e si può rieseguire il mese prossimo. In questo mini-progetto costruisci quello script con la sola libreria standard.

## Il file disordinato e l'obiettivo

Il campione è una piccola esportazione di ordini con i soliti problemi:

- un byte order mark all'inizio e punti e virgola al posto delle virgole;
- due stili di data, e una data che non esiste;
- spazi in più nei nomi;
- la stessa categoria scritta in due modi, più una sconosciuta;
- lo stesso ordine inserito due volte, una riga corta e una cella che inizia con `=`.

L'obiettivo non è un file senza problemi. È un file pulito **più** un elenco di ciò che non è stato possibile pulire, in cui buoni + scartati + duplicati è uguale al numero di record in ingresso. Le righe vuote sono ignorate.

## Passo 1: proteggi l'originale

Tieni il file grezzo in sola lettura e scrivi i risultati in un file nuovo. Se i dati contengono nomi, email o dati di account, sostituiscili con valori inventati prima di mostrare qualsiasi cosa a un assistente online, e segui le regole del tuo datore di lavoro. Vedi [usare l'IA in sicurezza](@guide:safety) e la [checklist per l'uso sicuro](@res:safety).

## Passo 2: chiedi all'IA delle regole, non dei dati

```text
Ecco i nomi delle colonne e 8 righe inventate di un'esportazione CSV.
Elenca tutti i problemi di qualità dei dati che vedi.
Per ciascuno, proponi una regola: cosa cambiare, cosa scartare e cosa non puoi decidere.
Non riscrivere le righe. Se non sei sicuro, chiedimi l'ordine delle date e il separatore decimale.
```

L'ultima frase conta. `05/12/2026` è il 5 dicembre in una convenzione e il 12 maggio in un'altra, e nulla in quel singolo valore dice quale. `1.250` può essere milleduecentocinquanta, oppure uno e un quarto. Sono fatti che riguardano il sistema che ha esportato il file; scoprili, non lasciare che qualcuno tiri a indovinare. Lo stesso vale per le categorie: l'assistente può suggerire che due grafie sono un unico gruppo, e decidi tu. Qui aiutano dei [prompt migliori](@guide:prompts), e se vuoi riavere le regole come dati, vedi [JSON affidabile da un LLM](@guide:structured-output).

| Decisione | Chi la prende | Dove sta |
| --- | --- | --- |
| Ordine delle date, separatore decimale | Tu, in base al sistema di origine | `RULES` |
| Quali grafie sono un'unica categoria | L'IA suggerisce, tu approvi | `RULES` |
| Cosa conta come duplicato | Tu | lo script |
| Applicare le regole | Python | lo script |

## Passo 3: applica le regole in Python

Lo script richiede Python 3.9 o successivo. Non usa rete né chiavi.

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

Salvalo come `clean_csv.py` ed esegui `python3 clean_csv.py`. Output dell'esecuzione del 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Sono entrati sei record: due sono usciti puliti, tre sono stati scartati e uno era un duplicato. La numerazione dei record conta solo quelli non vuoti, con l'intestazione come numero 1; il numero può differire dal numero di riga in un editor se ci sono righe vuote o interruzioni di riga dentro un campo.

## Passo 4: perché lo script si comporta così

**Lettura.** La [documentazione di csv](https://docs.python.org/3/library/csv.html) di Python dice di aprire i file con `newline=''` perché le interruzioni di riga nei campi tra virgolette vengano lette correttamente; lo script fa l'equivalente con `io.StringIO`. Il [codec `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) rimuove un byte order mark iniziale, che altrimenti resterebbe attaccato al nome della prima colonna. Un file in un'altra codifica genera un errore; scopri la codifica reale e cambia quella riga.

**Delimitatore.** Lo script conta virgole, punti e virgola e tabulazioni nella prima riga. È un'ipotesi semplice che fallisce se un'intestazione contiene gli altri caratteri, quindi passa `delimiter=` quando lo conosci. La libreria standard ha anche `csv.Sniffer`, che è a sua volta un'euristica.

**Struttura.** L'[RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), una descrizione informativa e non uno standard, dice che ogni riga dovrebbe avere lo stesso numero di campi e che gli spazi fanno parte del campo. I file reali variano. Lo script scarta un record con il numero sbagliato invece di riempirlo, perché il valore mancante potrebbe essere nel mezzo. `strict=True` fa sì che un input con virgolette scorrette generi un errore.

**Valori.** Il testo è normalizzato in NFC, come descritto nella [pagina di unicodedata](https://docs.python.org/3/library/unicodedata.html), e le sequenze di spazi bianchi, comprese le interruzioni di riga dentro un campo, diventano un solo spazio. Cambia `tidy` se hai note in cui le interruzioni di riga contano. Gli importi usano `Decimal` e uno schema rigoroso, così `1,2,3` viene scartato anziché letto come 123, e anche `0.500` quando il punto è il separatore delle migliaia. Un valore come `1.250` segue comunque la tua impostazione `decimal_mark`, quindi quell'impostazione deve essere giusta.

**Duplicati.** Le righe sono duplicati solo quando coincidono tutte le colonne pulite. Anche due acquisti reali con valori identici verrebbero uniti, quindi se puoi includi un ID ordine nell'esportazione.

**Formule.** Una cella come `=SUM(A1:A9)` può essere eseguita da un foglio di calcolo. La [pagina di OWASP sulla CSV injection](https://community.owasp.org/attacks/CSV_Injection) elenca i primi caratteri rischiosi. Lo script aggiunge un apostrofo iniziale, ma OWASP avverte che Excel può rimuovere questa protezione dopo il salvataggio e la riapertura, e che nessun singolo metodo va bene per ogni programma. Considera non attendibili i file di sconosciuti.

## Passo 5: eseguilo sul tuo file

Sostituisci il campione `RAW` con `open("orders.csv", "rb").read()`, modifica `RULES`, elimina l'ultimo `assert`, che corrisponde solo ai conteggi del campione, e scrivi il risultato:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Poi riconcilia. Conta i record, confronta un totale che conosci dal sistema di origine e apri dieci righe pulite a caso accanto agli originali. Leggi ogni record scartato. Se molti hanno lo stesso motivo, manca una regola; aggiungila ed esegui di nuovo l'intero file. Non modificare l'output a mano.

## Approfondimento

Questa versione tiene tutto il file in memoria, il che va bene per esportazioni modeste. Per quelle grandi, leggi e scrivi record per record e conserva solo un insieme di chiavi per il rilevamento dei duplicati. Librerie come pandas offrono più strumenti, al costo di una dipendenza e di un'inferenza dei tipi che devi controllare.

Tieni le regole e un piccolo file di test accanto allo script. Quando compare un nuovo tipo di disordine, aggiungi prima una riga al file di test, poi cambia la regola. Se il lavoro vive in un foglio di calcolo e il problema è una formula anziché l'importazione, usa la nostra guida su [IA per Excel](@guide:ai-for-excel). Le regole suggerite dall'IA possono essere sbagliate con grande sicurezza, come altre [allucinazioni](@guide:hallucination); la [checklist di verifica dei fatti](@res:hallucination) è un'abitudine utile.

## Domande frequenti

### Posso semplicemente caricare il CSV in uno strumento di IA e chiedergli di pulirlo?

Con un file minuscolo e non sensibile puoi provare, ma devi verificare ogni riga. Uno script rende le modifiche ispezionabili e ripetibili.

### Perché non eliminare automaticamente le righe errate?

Una riga scartata può essere un ordine reale con un refuso. Conservala con il motivo, così qualcuno può correggerla alla fonte.

### Come pulisco date in formati misti?

Elenca, in ordine, i formati che sai che la fonte produce. Non aggiungere mai sia giorno-prima sia mese-prima per lo stesso schema: i valori ambigui verrebbero letti da quello che viene per primo.

### Lo script cambia il mio file originale?

No. Il campione legge byte da una stringa, e la versione su file legge soltanto l'input. Scrivi con un nome di file diverso.
