---
id: spot-ai-images
title: How to Tell If an Image Is AI-Generated (and Limits)
seo_title: How to Tell If an Image Is AI-Generated
description: Check an image for AI generation: source, Content Credentials, IPTC labels, watermark detectors and visual clues, plus what a negative result cannot prove.
order: 218
category: workflows
tags: AI images|Content Credentials|verification
tagkeys: ai-images|content-provenance|verification
flow: Find source>Read provenance>Check watermark>Inspect pixels>Decide
glance: Best first step=find the source|A miss proves=very little|Unsure=do not share
anchors: how to tell if an image is AI-generated|spot AI images|is this photo AI|check Content Credentials
sources: C2PA: explainer|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: FAQ|https://c2pa.org/faqs/;;Google: verify AI-generated content in Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: photo metadata user guide|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: generative AI and fraud|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Beginner
value: A hit-versus-miss table for each check and an offline script that looks for provenance markers, with its limits spelled out.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

You cannot reliably tell whether an image is AI-generated just by looking at it. The most useful approach is to combine four checks, in this order: **find where the image came from**, **read any provenance data in the file**, **ask a watermark detector that covers the likely tool**, and only then **look for visual flaws**. A positive result from a trustworthy signal can tell you something. A negative result almost never proves the image is real.

So the honest answer to "is this AI?" is often "I cannot tell". That is still useful: if a picture is meant to make you pay, share or panic, being unable to confirm it is enough reason to wait.

## What each check can and cannot tell you

| Check | A hit means | A miss means |
| --- | --- | --- |
| Original source | Someone accountable published it, with context | You have not found it yet |
| Content Credentials | A signed record of origin and edits exists | Nothing: they are optional and can be removed |
| IPTC source label | The file declares an AI source | Nothing: labels can be missing or deleted |
| Watermark detector | The watermark it knows about was found | Only that this watermark was not detected |
| Visual inspection | A reason to doubt | Nothing: a clean picture can still be generated |

Read the right-hand column twice. It is where most mistakes happen.

## Step 1: find the source before you zoom in

Ask who posted it first, when, and what they say it shows. Run a reverse image search in a search engine you already use. Look for an earlier copy, a larger version, or a news organisation or official account that took responsibility for it.

This step also catches a problem no AI detector will: a **real photo with a false caption**. An old flood picture presented as today's flood is not synthetic at all, yet it still misleads.

If the claim matters, apply the same habits you would use for text answers. The [AI fact-check checklist](@res:hallucination) is a short list for that.

## Step 2: read provenance data

Some cameras, editors and generators attach **Content Credentials**, based on the C2PA standard. The [C2PA explainer](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) describes them as a cryptographically bound record of an asset's provenance. Changes that break the link between the record and the file can be detected.

The same document is clear about limits:

- Provenance alone cannot tell you whether the content is true or accurate.
- The history may be incomplete, for example after editing in a tool that does not record it.
- Credentials are optional, so their absence does not make a picture untrustworthy.

The [C2PA FAQ](https://c2pa.org/faqs/) also says the data can be separated from the file. Invisible watermarks or fingerprints can help recover it, but you should not count on that for every picture.

A second, simpler signal is a metadata field called Digital Source Type. The [IPTC photo metadata guide](https://www.iptc.org/std/photometadata/documentation/userguide/) says AI-generated media should use the value `trainedAlgorithmicMedia`. It is a declaration written into the file, not a forensic finding.

## A quick local check with Python

This script searches a file for a few of those text markers. It runs offline, uses only the standard library, and uploads nothing. That matters when the picture is private.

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

Save it as `scan_marks.py`. Run `python3 scan_marks.py photo.jpg` on your own file, or run it with no argument for the self-test, which prints:

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Be precise about what a hit is. The script **does not verify any signature**. It only notices that certain letters appear somewhere in the file. Anyone can type those letters into a file, and data that is compressed or stored elsewhere will be missed. Treat a hit as a reason to inspect the credentials with a proper verifier.

Work on the original file when you can. A screenshot is a new picture of the screen, so do not expect it to carry the original file's metadata. Ask the sender for the file itself.

## Step 3: use a watermark detector, knowing its scope

Google embeds an invisible watermark called SynthID in content from its AI models, and the Gemini app can check for it. According to [Google's help page](https://support.google.com/gemini/answer/16722517):

- The watermark check only recognises content made with Google AI tools.
- If SynthID is not detected, another AI system could still have made the picture.
- A result can be inconclusive, for example when there is too little detail to carry a watermark or an edit was very small.
- Gemini can also read Content Credentials of version 2.2 and later from listed products; remotely stored metadata is not supported.
- There are file size limits and a daily quota.

So "Gemini found no SynthID" is a narrow statement, not a clean bill of health. Uploading also sends the file to a third party. Do not upload ID cards, medical images or other people's private photos without thinking; see the [AI privacy settings checklist](@guide:ai-privacy-checklist).

Websites that promise a single "AI probability" score deserve caution. Ask which generators they were tested on, what they do with resized or recompressed files, and where the evidence is published. If you cannot find out, do not treat the score as proof.

## Step 4: look at the picture, as a last step

The [FBI's public announcement on generative AI fraud](https://www.ic3.gov/PSA/2024/PSA241203) suggests looking for imperfections such as distorted hands or feet, unrealistic teeth or eyes, odd faces, unrealistic accessories, inaccurate shadows, watermarks, and strange movement in video.

A practical order for a still image:

1. Hands, ears, teeth and eyes.
2. Text on signs, badges and packaging.
3. Shadows and reflections: do they agree about where the light is?
4. Edges where hair, glasses or jewellery meet the background.
5. Repeated or melted details in crowds and patterns.

These are clues, not tests. Real photos can look strange because of motion blur, filters, compression or beauty settings. Generators change, so a flaw that was common once may not appear in the next picture you see. If you want to understand how these pictures are produced, read the guide to [free AI image generators](@guide:free-ai-image-generators).

## A worked decision

Imagine a forwarded photo of a collapsed bridge in your town, with a request to share it now.

- You search and find no local authority or news outlet reporting it.
- The file has no credentials, which tells you nothing.
- The watermark check reports nothing, which only rules out what that check can see.
- One railing looks bent in an odd way, which could be damage, compression or generation.

The right conclusion is **unverified**. Do not share it. You do not need to prove it is fake to decline to pass it on.

## When money or safety is involved

A fake picture is often one part of a scam: a "relative" in hospital, a "parcel" with a damage photo, a profile of someone you have never met. In those cases, stop analysing pixels and verify the person through a channel you already trust. The guide to [AI voice and deepfake scam calls](@guide:voice-clone-scams) explains how to set that up with your family.

For everyday habits around AI tools, the [guide to using AI safely](@guide:safety) and the printable [safe AI use checklist](@res:safety) are good companions. If you publish images yourself, say when AI made or changed them; our [AI content disclosure](@page:ai) shows one way to state it.

## Go deeper: signature checks versus guesses

Two kinds of tool are easy to confuse. A **provenance verifier** checks a signature: was this record signed, and does it still match the file? A **detector** estimates something from the content or looks for a hidden mark. The first can be firm about the record while saying nothing about files that have none. The second can cover files without metadata, but only as far as its method reaches.

Even a valid signature leaves a question: do you trust the signer, and what exactly did they assert? The C2PA explainer attributes to a signer only specific listed assertions, and says identity is not covered by the core specification on its own. Read what the record says instead of stopping at a badge.

## Key takeaways

- Start with the source, not the pixels.
- A hit can inform you; a miss proves very little.
- Know which generators a detector covers.
- When someone wants money or urgent action, verify the person instead of the picture.

## Frequently asked questions

### Can any tool say for certain that a photo is real?

Not from the absence of signals. Valid provenance from a signer you trust can support where a file came from. It still does not prove that the scene means what the caption claims.

### Does removing metadata mean someone is hiding something?

Not necessarily. Metadata may be lost through ordinary copying, screenshots or processing. Missing data is simply missing.

### Should I trust my own eyes for faces?

Use them to raise doubt, not to settle it. Verify the source, and for requests from people you know, call them on a saved number.

### What should I write if I cannot decide?

Say "I could not verify this image" and list what you checked. That is more useful than a confident guess.
