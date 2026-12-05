---
id: ai-translation
title: Translate Documents With AI, Keep Terms Consistent
description: Fix a glossary first, translate in sections with it attached, then check terms and numbers in code. Includes a runnable offline checker.
order: 222
category: workflows
tags: AI translation|glossary|documents
tagkeys: ai-translation|glossary|documents
flow: Extract the text>Agree a glossary>Translate by section>Check in code>Human review
glance: Core tool=an approved glossary|Check=terms, numbers, placeholders|Still needed=a reader of the target language
anchors: translate documents with AI|AI translation glossary|consistent terminology translation|AI document translation
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Beginner
value: A glossary-first routine and a tested stdlib checker that handles overlapping terms and reports missing terms, changed numbers and lost placeholders.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

The most common mistake is to paste a long document into a chat window and ask for a translation, with no word list. To **translate documents with AI** and keep terminology consistent, do four things: agree a glossary before you start, send the relevant glossary with every section, check the output in code for terms and numbers, and have someone who reads the target language review it. The glossary is the part people skip, and it is the part that keeps one product feature from appearing under three names.

## Mistake 1: starting without a glossary

A model chooses a reasonable word each time. Reasonable is not the same as identical, especially when the document is translated in several requests. Write down the terms that must not vary:

- product, feature and menu names, including the ones that stay in the original language;
- job titles and roles, such as "owner" versus "administrator";
- legal, medical or technical words with an agreed equivalent in your organisation;
- ambiguous words, with the meaning you intend.

Two columns are enough: source term, target term. Keep the file as CSV so both people and programs can read it. You can ask a model to propose candidate terms from the source, but a person who knows the field should approve each line. A wrong glossary entry is repeated faithfully everywhere.

| Source term | Approved French | Note |
| --- | --- | --- |
| workspace | espace de travail | The shared area, not a desk |
| billing account | compte de facturation | Do not shorten to "compte" |
| workspace owner | propriétaire de l'espace de travail | A role with extra rights |

## Mistake 2: sending one huge request, or isolated sentences

One huge request is hard to check and may hit an output limit; see [what tokens are](@guide:tokens) and [how the context window works](@guide:context). Single sentences lose the context that decides what "it" or "charge" means. Split by heading or by section, keep paragraph breaks, and number the files.

A prompt you can adapt:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[one section of the source]
</document>
Translate the document into French for business customers.
Use the glossary target for every source term, adjusting only grammar such as agreement.
Keep paragraph breaks, numbers, dates and text in {curly braces} unchanged in meaning.
If a sentence is ambiguous or a term is missing from the glossary, list it after the translation.
```

[Anthropic's prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) recommends XML-style tags to separate instructions from input, placing long documents near the top, and explaining the reason behind an instruction. More on this in [writing clearer prompts](@guide:prompts). If you call a model through an API, put the standing rules in a [system prompt](@guide:system-prompts).

## Mistake 3: assuming the tool's glossary behaves the way you think

Dedicated translation services have glossary features, with rules worth reading first. These points were on the official pages on 2026-12-05.

| Service | What its page says |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | A glossary holds dictionaries, one per language pair, and is selected with `glossary_id`. Document translation with a glossary requires `source_lang`. Maximum size 10 MiB; Thai is not supported for glossaries. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Matching is case sensitive by default, and this can be turned off. A one-direction CSV or TSV glossary has two columns and no header row. Terms longer than 1024 bytes are ignored, and certain stopwords are ignored. |

These are developer APIs. A consumer app or website from the same company may offer different features, so check the help page for the product you actually use. Plans, prices and supported languages change.

## Mistake 4: checking only by reading it through

A fluent translation can still drop a sentence, change 30 days into 60, or swap a role name. A script cannot judge style, but it can compare things that are countable. The one below needs only Python 3.9 or later, with no network and no key. It:

1. loads a two-column glossary and rejects duplicates or empty cells;
2. counts longer terms first, so "workspace" inside "workspace owner" is not counted twice;
3. compares numbers and `{placeholders}`;
4. checks paragraph by paragraph, after confirming the paragraph counts match.

Text is normalised first, because an accented letter can be stored as one character or as a letter plus a mark; [Python's unicodedata page](https://docs.python.org/3/library/unicodedata.html) explains the NFC form used here.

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

Save it as `check_terms.py` and run `python3 check_terms.py`. Output from the run on 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

To use it on your own files, replace the three example strings with the contents of your glossary, source section and translated section, and remove the two `assert` lines, which only test the sample.

### What the script does not catch

It matches exact word forms. Plurals, case endings and other inflections will be reported as missing even when they are correct, so either list the forms you expect or treat the report as a to-check list. It does not work for languages written without spaces between words, such as Japanese, Chinese or Thai. Number comparison ignores dots and commas so that 1,000.5 and 1.000,5 match, which also means 1.5 and 15 look the same. Numbers written as words, converted units and reformatted dates need a person.

## Mistake 5: skipping the human pass and the privacy question

Ask the reviewer to look at the places where errors cost most: negations, amounts, deadlines, obligations ("may" versus "must"), names and headings. Asking the model to translate the result back can surface a lost "not", but a back-translation that reads well does not prove the translation is right. Models can also add or smooth over content, the problem described in [AI hallucinations](@guide:hallucination). Our [fact-check checklist](@res:hallucination) works for this pass.

Before uploading anything, ask whether the document may leave your organisation. Contracts, HR files and patient information often may not. See [using AI safely](@guide:safety) and keep the [safe use checklist](@res:safety) nearby.

If your source is a scan, [turn the image into text](@guide:ocr-text) and proofread that text first. If you only need the gist and not a translation, [summarising the document](@guide:ai-summarize-documents) is a different and smaller task.

## Go deeper: keeping consistency across versions

Treat the glossary like source code. Give it a version, record who approved each change, and store which version was used for each translated file. When the source document is revised, translate only changed sections, but run the checker on the whole document so old sections are compared with the new glossary.

For many files, send only the glossary lines whose source term appears in the current section. This keeps requests short and makes it easier for a reviewer to see which rules applied. Keep an approved translation pair for a few difficult paragraphs and rerun them when you change model or prompt, in the way described in [testing AI answers](@guide:llm-eval).

When this approach is not enough: certified, sworn or regulated translations have their own requirements, and an AI draft does not satisfy them by itself. Ask the receiving body what it accepts.

## Frequently asked questions

### Can AI translate a whole PDF and keep the layout?

Some services translate document files directly, but results depend on the format and the product. Check a few pages with tables, footnotes and headers before relying on it, and compare numbers against the original.

### How big should my glossary be?

Start with the terms that would cause real confusion if they varied. A short approved list that people maintain is more useful than a long list nobody has checked.

### Why does the model ignore a glossary term?

The glossary may be buried in a long prompt, the term may appear in another grammatical form, or two entries may conflict. Send fewer, relevant entries, state that they are mandatory, and check the output in code.

### Is a general chatbot or a translation service better?

It depends on the language pair and the text. Translate the same representative page with both, then have a reader of the target language compare them without knowing which is which.
