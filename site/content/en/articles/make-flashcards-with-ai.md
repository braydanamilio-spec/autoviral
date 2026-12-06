---
id: ai-flashcards
title: How to Make Flashcards and a Study Plan with AI
seo_title: Make Flashcards and a Study Plan with AI
description: Turn your notes into checked AI flashcards, export them for Anki, and build a spaced study plan with a short Python script that runs offline.
order: 225
category: workflows
tags: Flashcards|Study plan|Study
tagkeys: flashcards|study|students
flow: Pick your notes>Ask for cards with quotes>Check each card>Import>Schedule reviews
glance: Every card needs=a quote from your notes|Format=tab-separated text|Plan=spread reviews, then recall
anchors: make flashcards with AI|AI flashcard maker|study plan with AI|notes to Anki cards
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Beginner
value: A runnable script that rejects AI cards with no support in your notes, exports an Anki text file and fits review rounds before an exam date.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

Can AI turn a pile of notes into flashcards you can rely on? Yes, if you treat its output as a draft. The short way to **make flashcards with AI** is: give it only your own notes, ask for one fact per card plus the exact sentence that supports it, reject every card whose sentence is not in your notes, read the rest yourself, then spread your reviews across the days before the exam. AI saves typing. The remembering is still yours.

This guide is only about cards and the review calendar. For what is allowed at school and where AI should not do your thinking, read [AI tools for students](@guide:ai-tools-for-students) first.

## What the research says about studying with cards

Flashcards are useful because they make you retrieve an answer instead of reading it again. In an [American Educator article summarizing a research review](https://www.aft.org/ae/fall2013/dunlosky), John Dunlosky rates practice testing and distributed practice (spreading study over time) among the most effective strategies, and reports that rereading has inconsistent effects. The [Anki manual](https://docs.ankiweb.net/background.html) builds on the same two ideas, which it calls active recall and spaced repetition.

That research is about how people study. It is not about AI-written cards, and it does not promise a grade.

## Step 1: choose a small source

Pick one lecture or one chapter section. A short source is easy to check, and checking is the slow part. Use your own notes or material you are allowed to upload. Remove names, student numbers and other people's details; the [safe AI use checklist](@res:safety) covers this. A site's own handling of personal data is described in its policy, as ours is in the [privacy page](@page:privacy).

If your source is a long PDF, [summarizing it with AI](@guide:ai-summarize-documents) can help you decide which part matters. Make cards from the original text, not from the summary, so errors do not stack.

## Step 2: ask for cards you can check

```text
Make flashcards from the notes between the markers. Use nothing else.
Rules:
- One fact per card. Answer in 15 words or fewer.
- Add a third field: an exact quote from the notes that supports the answer.
- Skip anything the notes do not state. Do not fill gaps.
- Output lines as: question | answer | quote
NOTES START
(paste your notes)
NOTES END
```

The quote is the important part. It turns "is this true?" into "is this sentence in my notes, and does it say that?". The first half a script can check. The second half needs you.

A source-grounded tool is another route. According to [Google's help page](https://support.google.com/gemininotebook/answer/16958963?hl=en), Gemini Notebook (formerly NotebookLM) can generate flashcards from your uploaded sources, lets you set difficulty and delete cards, and offers a CSV download. Downloads may be blocked for some restricted sources. See the [NotebookLM guide](@guide:notebooklm-guide). Grounding narrows the risk of [invented content](@guide:hallucination); it does not remove your review.

## Step 3: check the cards, export them, plan the reviews

Save this as `cards.py` and run `python3 cards.py`. It uses only the standard library. The notes and the six draft cards are **sample data I wrote by hand**; no model produced them. Copy your reply into `DRAFT` as tuples of question, answer and quote.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

It prints (tabs between question and answer shown as spaces):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Three cards survive. Card 4 cites a sentence that does not exist in the notes. Card 5 repeats a question. Card 6 packs too much into one answer.

## What the script cannot catch

A card can quote your notes perfectly and still be wrong. The quote might not support the answer, the question might be ambiguous, or your notes themselves might contain a mistake. Read each kept card and run this checklist:

- Does the quote really answer this question?
- Is there only one reasonable answer?
- Can you understand the question a month from now, without the lecture open?
- Is it one fact, not a list of five?
- Does a formula, date or name match your textbook?

| Weak card | Problem | Better card |
| --- | --- | --- |
| "Tell me about tokens" | No clear answer | "What is a token?" |
| "Is an embedding a list of numbers?" | Guessable yes or no | "What is an embedding made of?" |
| "List all properties of the context window" | Too many facts | One card per property |

## Step 4: import into a flashcard app

The script's output is a tab-separated text file with two header lines. To write it to disk, save the result of `to_anki(good)` with UTF-8 encoding, for example `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

The [Anki manual on text imports](https://docs.ankiweb.net/importing/text-files.html) says to use a plain UTF-8 text file, and documents header lines such as `#separator` and `#html` for Anki 2.1.54 and later. It also says Anki uses the first field to find duplicates and, by default, updates a matching note of the same type. Check the import options before confirming, especially if you already have a deck.

Paper works too. Write the question on one side and the answer on the other.

## Step 5: build the study plan

The `plan` function gives every topic four rounds. Each later round comes at least 1, then 3, then 7 days after the one before, with at most three items per day. **Those gaps are an example I chose, not a research result.** Change them to fit your calendar. The point supported by the sources above is that reviews are spread out and involve recall.

If the exam is too close, the function lists what does not fit instead of hiding it. Then decide: fewer topics, fewer rounds, or more items per day. It fills days in the order of your topic list, so put the hardest or heaviest-weighted topics first.

If you use an app with its own spaced repetition scheduler, let the app time the individual cards. Use the calendar only for new material and past papers.

You can also ask an assistant to draft the plan, but give it facts and then check the arithmetic:

```text
Exam date: <date>. Study days and minutes: <list>.
Topics with my self-rating 1-5: <list>.
Draft a plan that revisits each topic on separate days and starts with recall.
List anything that does not fit. Do not assume extra time.
```

## A session that uses the cards well

1. Read the question and say or write your answer before flipping.
2. Mark it honestly. "I would have got it" counts as missed.
3. For a miss, open the original notes at the quoted sentence.
4. Rewrite a card that confused you rather than memorizing its wording.
5. End by solving one problem or explaining one idea without any card.

The last step matters because cards cover small facts. Essays, proofs and problem solving need practice in their own form.

## Go deeper

**Unicode and spacing.** The script normalizes text and ignores case and repeated spaces before comparing quotes. It will still reject a quote with changed punctuation. That is on purpose: look at it rather than loosening the check.

**Leading `#`.** Anki's manual says lines beginning with `#` are treated as comments. If a question starts with that character, reword it before export.

**Short quotes.** A one-word quote passes the test and proves little. If you see this often, require a minimum length.

**Both directions.** For vocabulary, you may want term to definition and definition to term. Add the reversed pairs after checking, and make sure each reversed question still has one answer.

**Keep a source tag.** Add the chapter or page to each card so you can find the passage later.

**Course rules.** Some courses restrict uploading lecture material to online services. Ask before uploading, and see this site's [AI content disclosure](@page:ai) for how we label our own use.

## Key takeaways

- Give AI only your notes and ask for a supporting quote on every card.
- Reject unsupported cards by script, then read the rest yourself.
- Keep one fact per card with one clear answer.
- Spread reviews over several days and answer before you look.
- Treat the review gaps as adjustable, not as a rule.

## FAQ

### Are AI-made flashcards accurate?

Not automatically. They can misstate a source or add things it never said. The quote check catches missing sources, and your reading catches wrong ones.

### How many cards should I make?

There is no universal number. Make as many as you can check and actually review. Delete cards that test trivia your course does not need.

### Do I need Anki?

No. Any flashcard app, a spreadsheet or paper works. The text file here follows Anki's documented import format.

### Can AI plan my whole revision?

It can draft one. You know your real hours and weak topics, so edit it, and rework it after each practice test.

Next: take ten sentences from your latest notes and make five cards. If you want a printable sheet as well, the [worksheet maker](/apps/worksheet-maker/) lets you type your checked questions into a document.
