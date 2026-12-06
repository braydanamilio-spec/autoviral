---
id: ocr-text
title: Free OCR: Get Text Out of a Photo or Scanned PDF
seo_title: Free OCR: Copy Text From Photos and Scanned PDFs
description: Free ways to turn a photo or scanned PDF into text: phone, Windows, Google Docs, Tesseract and OCRmyPDF, plus a Python check that catches OCR errors.
order: 214
category: workflows
tags: OCR|scanned PDF|free tools
tagkeys: ocr|pdf|free-tools
flow: Get a clean image>Pick a tool>Extract the text>Check numbers and names>Save with the original
glance: One photo=phone or Windows text tools|Scanned PDF=OCRmyPDF|Always check=numbers, names, tables
anchors: free OCR|copy text from image|make scanned PDF searchable|check OCR errors
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Beginner
value: A decision table for free OCR routes and a runnable Python check that finds wrong digits through character error rate, mixed tokens and re-added totals.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Need the words from a picture or a scan without retyping them? Use what you already have. For one photo, use the text tool on your phone or computer. For an image or small PDF you are allowed to upload, open it with Google Docs from Google Drive. For a scanned PDF you want to keep private and searchable, run **OCRmyPDF** on your own computer. Then check every number and name against the original, because OCR makes quiet mistakes.

OCR means optical character recognition: software looks at a picture of letters and guesses which characters they are. The word "guesses" matters. A scan that looks perfect to you can still turn a 7 into a 1.

## Pick the route in one table

| Your material | Free route | Stays on your device? | Watch out for |
| --- | --- | --- | --- |
| A saved photo on iPhone | Live Text | Check Apple's privacy terms | Not available in every language or region |
| Something on a Windows 11 screen | Snipping Tool, Text actions | Yes, per Microsoft | Copy and paste, then check |
| A picture inside your notes | OneNote, Copy Text from Picture | Depends on your sync setup | Recognition may take a while |
| An image or small PDF | Google Drive, open with Google Docs | No, it is uploaded | Tables and columns often lost |
| Scanned PDF, many pages | OCRmyPDF | Yes | Installation and a terminal |
| Single images in a script | Tesseract | Yes | Image quality matters a lot |

Before uploading identity papers, medical records or contracts anywhere, read the [privacy settings checklist](@guide:ai-privacy-checklist). If the document is not yours to share, keep it local.

## Route 1: the tool you already have

**iPhone.** [Apple's guide](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) describes it like this: make sure Live Text is turned on in the Language & Region settings, open the photo, tap the detect text button, select the text and copy it. Paste it into a note. Live Text is not offered for every language and region, so check that yours is covered.

**Windows 11.** [Microsoft's Snipping Tool page](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) says to take a snip, choose **Text actions**, then copy some or all of the text. Microsoft states that this recognition runs locally on your device.

**OneNote.** Insert the picture, right-click it and choose **Copy Text from Picture**. For a multi-page printout, OneNote can copy one page or all pages. [Microsoft notes](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) the command may not appear right away while the picture is still being processed.

## Route 2: Google Drive to Google Docs

On a computer, upload the file to Drive, right-click it, choose **Open with**, then **Google Docs**. You get a new document containing the recognised text.

[Google's help page](https://support.google.com/drive/answer/176692?hl=en) sets conditions worth knowing before you blame the tool:

- The file should be 2 MB or smaller.
- Text should be at least 10 pixels high.
- The page must be the right way up, so rotate it first.
- Sharp images with even light and clear contrast work best, as do common fonts.
- Bold, italics and line breaks are likely kept. Lists, tables, columns and footnotes are likely not.

If your PDF is larger, split it, or use the local route below.

## Route 3: local and private, for scanned PDFs

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) is open source. It uses the Tesseract engine and adds a text layer to a scanned PDF, so you can search and copy while the page still looks like the scan. After installing it (follow its documentation for your system), the basic command is:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

Useful options from the [cookbook](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l eng+fra` for mixed languages; each language pack must be installed. Without `-l`, English is assumed.
- `--deskew` straightens slightly tilted pages.
- `--rotate-pages` fixes pages that are sideways or upside down.
- `--sidecar output.txt` also writes the recognised text to a plain file.

If the PDF already contains text, the program stops with an error by default. That is a hint you may not need OCR at all: try selecting text in your PDF reader first.

For a single image, [Tesseract's command line](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) prints text to the screen with `-` as the output name:

```bash
tesseract page.png - -l eng
```

Its [language list](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) gives each language a code, such as `vie` for Vietnamese. Adding `tsv` at the end of the command gives a table with a `conf` column, a confidence value for each recognised word. Low values tell you where to look first. A high value is not proof of correctness.

## When the result is garbage

Fix the picture before changing tools. The [Tesseract quality guide](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) lists the usual causes:

| Symptom | Likely cause | What to try |
| --- | --- | --- |
| Many wrong letters everywhere | Low resolution | Rescan at 300 DPI or more |
| Lines merged or scrambled | Tilted page | Deskew or retake straight on |
| Odd symbols at the edges | Dark scanner borders | Crop them away |
| Empty or poor result on a tight crop | No margin, or a huge one | Leave a small border |
| Speckles read as punctuation | Noise | Better light, cleaner scan |
| Table values jumbled | Layout not understood | Crop columns, or type the table |

With a phone, hold it parallel to the page, light it from the side to avoid glare, and fill the frame with the page.

Handwriting is a separate problem. OCRmyPDF's documentation says it cannot recognise handwriting. It also warns that multi-column reading order can come out wrong and that it may report gibberish.

## Check the errors, do not just skim

Skimming misses exactly the errors that cost money. Use three cheap checks:

1. **Measure** on a sample: type a few lines by hand and compare.
2. **Flag suspicious words** that mix letters and digits, such as `B1ue`.
3. **Recalculate** anything that has arithmetic: line amounts and totals.

Save this as `check_ocr.py` and run `python3 check_ocr.py`. It uses only the standard library. The receipt is **made up by hand** to illustrate the method; no OCR engine produced it.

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

It prints:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Three wrong characters give an error rate of only 3.4 percent, which sounds fine. Yet the total is wrong. The third error, 57000 read as 51000, mixes no letters with digits, so only the arithmetic check catches it. That is why one score is not enough.

Adapt the patterns in `check_sums` to your own layout, and replace `TRUTH` and `OCR` with your text. Update or remove the `assert` lines, which lock in the sample results.

## Cleaning up with an AI assistant

A chat assistant can fix broken line wraps or turn lines into a table. It can also silently "correct" a number or invent a missing word, a form of [hallucination](@guide:hallucination). Ask it to keep every character unchanged unless you approve, to mark unreadable parts as `[?]`, and then compare its output with the OCR text, not only with your memory.

For long documents, see [how to summarise PDFs with AI](@guide:ai-summarize-documents), and run OCR first. To move tables into a spreadsheet, read [AI for Excel](@guide:ai-for-excel). Keep the [fact-check checklist](@res:hallucination) nearby for figures you will quote.

## Go deeper

**Character and word error rate.** The script computes edit distance (insertions, deletions, substitutions) divided by the length of the reference text. Word error rate does the same with words and is harsher, since one wrong letter spoils the whole word. Both need a trustworthy reference typed by a person.

**Unicode matters for accented languages.** The same accented letter can be stored as one code point or as a letter plus a mark. The script normalises both texts to one form first, so identical-looking text is not counted as an error.

**Sample where it hurts.** On a long archive, check pages from the worst scans, not just the first page. Check every figure in anything legal, medical or financial, whatever the error rate says.

**Keep the original.** OCR output is a convenience copy. The scan remains the evidence, so store both and name them alike.

## Where this does not work

Stylised fonts, stamps over text, faint thermal paper, handwriting and dense multi-column layouts often defeat free tools. In those cases, typing by hand can be faster than fixing. The arithmetic check only helps where numbers must agree; it cannot verify a wrong account number or a misread name.

## Key takeaways

- Use the built-in phone or Windows tool for a single picture.
- Use OCRmyPDF when a scanned PDF must stay on your computer.
- Improve the image before switching tools.
- Verify numbers and names, and recalculate totals.
- Keep the original scan next to the text.

## Frequently asked questions

### Is free OCR good enough for invoices?

Often for a first draft, never without checking. Recalculate totals and compare identifiers one character at a time.

### How do I know whether a PDF is scanned?

Try to select a sentence in your reader. If you can only select the whole page as a picture, it is probably a scan.

### Can OCR keep my table layout?

Do not count on it. Google says tables and columns are likely not detected, and Tesseract's guide says tables are hard without extra layout work.

### Is it safe to upload a document for OCR?

It depends on the document and the service. For sensitive material, prefer a local tool and read the service's data terms.

Next: [use AI to summarise the extracted text](@guide:ai-summarize-documents).
