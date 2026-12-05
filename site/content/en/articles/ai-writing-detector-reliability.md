---
id: ai-writing-detectors
title: AI Writing Detector Reliability: What a Score Can Prove
seo_title: AI Writing Detector: How Reliable Is It?
description: An AI writing detector gives an estimate, not proof. See what published tests found, why false positives matter and how to review a flagged text fairly.
order: 235
category: basics
tags: AI detectors|false positives|academic integrity
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Get a score>Treat it as a clue>Gather other evidence>Talk to the writer>Decide fairly
glance: A score is=an estimate, not proof|Main risk=accusing a real author|Better evidence=drafts, sources, conversation
anchors: AI writing detector|how accurate are AI detectors|AI detector false positive|AI text detection reliability
sources: OpenAI: AI classifier for indicating AI-written text|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;OpenAI Help: educators and AI-generated content|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff et al.: testing of detection tools|https://arxiv.org/abs/2306.15666;;Liang et al.: GPT detectors and non-native writers|https://arxiv.org/abs/2304.02819;;University of Sydney: responsible AI use for students|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Vanderbilt University: disabling Turnitin's AI detector|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Beginner
value: A runnable base-rate calculator showing how many flags hit real authors under assumed error rates, plus a fair review checklist.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

26% and 9%. Those are the figures OpenAI published for its own classifier on an English test set. It labelled 26% of AI-written text as "likely AI-written", and gave that label to 9% of human-written text. OpenAI withdrew the tool on 20 July 2023, citing its low rate of accuracy.

That was one older tool, so the numbers do not describe every product today. The lesson still holds: an **AI writing detector** returns a guess about a text. It does not observe who wrote it. Use a score as a reason to look further, never as the proof itself.

## What a detector can and cannot know

A detector reads the finished text and compares its patterns with patterns it learned from examples. It was not there when the text was written. It cannot see the drafts, the notes or the writer.

| A result may suggest | A result does not show |
|---|---|
| The wording resembles text the tool treats as machine-made | Who typed the words |
| This passage may deserve a second look | That a rule was broken |
| The tool's estimate for this version of the text | Whether AI help was allowed for this task |
| Nothing certain when the score is low | That a person wrote it |

The last two rows are easy to forget. A student may have used a permitted tool and declared it. A low score is not a certificate either.

## What published tests found

- **A multi-tool test.** Weber-Wulff and colleagues tested 12 public tools and two commercial systems on ChatGPT-era text. They concluded that the tools were "neither accurate nor reliable", and tended to label text as human-written.
- **Non-native writers.** Liang and colleagues tested several widely used detectors. Writing by non-native English speakers was consistently misclassified as AI-generated, while native writing was identified accurately. The authors urged caution in evaluative or educational settings.
- **The maker of ChatGPT.** An OpenAI help article for educators says its research did not show detectors to be reliable enough for judgments about students. It also warns that human writing is sometimes marked as AI-generated.
- **Short and unusual input.** OpenAI reported that its classifier was unreliable on short text, worse outside English and unreliable on code.

These studies date from 2023. Tools and models have changed since, in both directions. Treat the results as evidence of known failure types, not as a current ranking. For any tool you consider, ask which languages, text lengths and writer groups its accuracy claim was tested on.

## Why a small error rate still hurts people

Two numbers matter. The **false positive rate** is the share of human texts that get flagged. The **detection rate** is the share of AI texts that get flagged. Neither tells you the chance that a particular flagged text really is AI-written. That also depends on how common AI text is in the pile.

Vanderbilt University made this point when it turned off Turnitin's AI detector in 2023. It noted Turnitin's claimed 1% false positive rate. Applied to the 75,000 papers the university had submitted in 2022, that rate could have meant around 750 wrongly labelled papers.

You can try your own assumptions with this short script. All inputs are invented for illustration. None of them measures any product.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

The output is:

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

The tool is identical in all three lines. Only the share of AI text changed. In the last line, more than half of the flagged writers did nothing of the kind. In real life you rarely know that share, so you cannot work out the odds for one person.

## A fair way to handle a flag

For teachers, editors and managers, a flag should start a process, not end one.

1. Write down the tool, the date, the text checked and the exact wording of the result.
2. Check the rule that applied. Was AI help banned, limited or allowed with a declaration?
3. Open the cited sources. Invented references are something you can verify directly. See [why AI makes things up](@guide:hallucination).
4. Ask for drafts, notes or version history, while remembering that not everyone keeps them.
5. Talk with the writer about the argument and how they built it. Let them respond before any decision.
6. Follow the published procedure, including appeal. Do not rest the finding on the score alone.

The University of Sydney's student page says a detector score is not the only evidence used in its integrity cases. Other institutions have their own procedures, so read yours.

Also think about privacy. Pasting someone's work into a third-party website sends it to that company. Vanderbilt listed unclear data handling among its concerns. Check your institution's approved tools and the [AI privacy checklist](@guide:ai-privacy-checklist) first.

## If your own writing was flagged

Do not panic, and do not invent anything. Ask which tool was used, what the result said and what other evidence exists. Gather your drafts, notes, sources and file history. Explain your reasoning aloud. If you used AI in any way, say exactly how.

Do not run your text through detector after detector and rewrite until a score drops. That changes the evidence and teaches nothing about authorship. For future work, learn your course rules and keep a record, as in [how to use AI for essays within school rules](@guide:ai-essay-rules).

## Go deeper

**Accuracy is not one number.** A tool can be tuned to flag less. It then accuses fewer real authors and misses more AI text. A vendor quoting only one side tells you half the story.

**Mixed authorship.** Many texts are part human and part tool: a grammar suggestion here, a translated sentence there. "Was this written by AI?" may have no yes or no answer. A clear policy on permitted help works better than a verdict on style.

**Assessment design.** Staged drafts, short oral follow-ups and questions tied to class work give direct evidence of learning. Students can be told these in advance.

**Chatbots as judges.** Asking ChatGPT whether it wrote a passage is not a test. OpenAI says such answers have no reliable basis and can be made up.

**Images are a separate problem.** Text detectors say nothing about pictures. See [how to tell if an image is AI-generated](@guide:spot-ai-images). For everyday habits, read [using AI safely](@guide:safety), and for study help, [AI tools for students](@guide:ai-tools-for-students).

## Frequently asked questions

### Can an AI detector prove that someone used AI?

No. It estimates from the text alone. Proof or a fair finding needs other evidence, such as the person's own account, drafts or checkable errors, under a published procedure.

### Why was my own writing flagged?

You usually cannot know, because many tools do not explain their result. Published research found that non-native English writing was misclassified more often. OpenAI also mentions formulaic or very concise writing as a possible factor.

### Are paid detectors more accurate than free ones?

Price alone does not tell you. The 2023 multi-tool study included two commercial systems and still reached a critical overall conclusion. Ask for independent testing on text like yours.

### Does a detector work for Vietnamese or other languages?

Do not assume so. OpenAI reported weaker performance outside English for its own classifier. For any other tool, look for testing in your language before relying on it.
