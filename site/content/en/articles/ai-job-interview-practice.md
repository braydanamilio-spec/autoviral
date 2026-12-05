---
id: ai-interview-practice
title: Practise a Job Interview With AI: A Mini-Project
seo_title: Practise a Job Interview With AI: A Mini-Project
description: Rehearse a job interview with an AI: build a story bank, run a one-question-at-a-time mock, and check your answers with a small offline Python script.
order: 233
category: workflows
tags: mock interview|AI interview practice|job search
tagkeys: interview-practice|mock-interview|job-search
flow: Read the job post>Write true stories>Run a mock>Check answers>Repeat aloud
glance: Time=About one evening|You need=A job post and 4 true stories|Risk=Memorised or invented answers
anchors: practise a job interview with AI|AI mock interview|interview practice prompt|STAR method practice
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Beginner
value: A copyable mock-interviewer prompt and a runnable offline checker that flags missing STAR parts, "we"-only answers and numbers you cannot back up.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

You have an interview in a few days, nobody free to rehearse with, and a feeling that your answers will come out in the wrong order. You can **practise a job interview with AI** like this: give it the job post, ask it to act as the interviewer and put one question at a time, answer aloud, and only then ask for feedback. Use true stories only. The AI is a sparring partner, not a judge of whether you will be hired.

This mini-project takes about an evening. At the end you have a small story bank, one transcript of a mock interview and a script that checks your written answers.

## What you build

| Piece | What it is | Done when |
| --- | --- | --- |
| Question list | Questions drawn from the job post | Each one links to a requirement |
| Story bank | Four true examples from your life | Each has four short parts |
| Mock session | A chat that asks one question at a time | You answered five aloud |
| Checker | An offline Python script | Every flag is fixed or explained |

Your CV is a separate job. If it still needs work, do that first with the guide to [honest AI resume editing](@guide:ai-resume-builder). Here we only practise speaking about what is already true.

## Step 1: turn the job post into questions

Copy the job post into a fresh chat with this request:

```text
Here is a job post. List the five skills it asks for most clearly.
For each, quote the words from the post, then give one interview
question that would test it. Do not invent requirements.
```

Check the quotes against the post yourself. A model can add a requirement that sounds typical but is not there, which is one form of [AI hallucination](@guide:hallucination). Add the plain questions too: why this role, why you are leaving or have time free, and what you would like to ask them.

## Step 2: write a story bank before you chat

Many interview questions ask for an example. A common structure is STAR. The [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) describes it as:

- **Situation:** the context you faced.
- **Task:** what you were responsible for.
- **Action:** the specific steps you took.
- **Result:** what happened and what you learned.

The same page suggests matching examples to the job description and drawing on work, home or volunteering. [MIT's careers office](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) suggests preparing three to five adaptable stories. It also suggests spending most of the answer on your actions, with roughly 60 percent as a guide, and saying "I" for your own part.

Write each story as four short notes, not a script. If you have no paid work, use a course project, a club or a family responsibility. If a result has no number, say what changed in words. Never make one up.

## Step 3: run the mock interview

Paste this into a new chat, then add the job post and your notes:

```text
Act as an interviewer for the job post below.
Rules:
1. Ask ONE question, then stop and wait for my answer.
2. After my answer, ask one follow-up that probes a weak spot.
3. Do not praise, rewrite or score until I type FEEDBACK.
4. Never add facts to my experience.
5. After five questions, give feedback: quote my words,
   name what was unclear, and ask what is missing.
Job post: [paste]
My story notes: [paste, with names removed]
```

Giving a role and clear, specific instructions follows [Anthropic's prompting advice](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), and the idea carries over to other assistants. Any chat assistant can attempt this. If it still asks three questions at once, repeat rule 1. To understand why wording changes behaviour, see [how to write better prompts](@guide:prompts).

Answer aloud with a timer, then type or dictate roughly what you said. Reading a polished answer from the screen trains the wrong skill. A voice mode helps if your tool has one, but check its privacy settings separately.

## Step 4: check your answers offline

A script cannot tell whether a story is convincing. It can catch mechanical gaps without sending anything anywhere. Save this as `interview_check.py` and run `python3 interview_check.py`. The sample story is **invented to demonstrate the code**. Replace it with yours.

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

It prints:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

The speaking speed of 130 words per minute and the two-minute limit are assumptions for this exercise, not standards. Time yourself once and change them. The 40 percent line is deliberately looser than MIT's guide, so it only flags clearly thin action parts.

## Step 5: ask for feedback you can use

Type FEEDBACK, then push for specifics:

```text
For each of my answers: quote one sentence that was unclear,
say which part of the question I did not answer, and ask me
one question whose answer would make it stronger.
Do not write a model answer.
```

Asking for questions instead of a model answer keeps the words yours. If the assistant rewrites anyway, compare line by line and delete every claim you did not give it.

Treat comments on tone or confidence with care. A text chat has not heard your voice. Record yourself on your phone and listen once for speed, fillers and endings that trail off.

## Step 6: repeat in a harder form

Run a second round with changes:

1. Remove your notes from view.
2. Ask the AI to mix the question order.
3. Ask for one question about a mistake you made.
4. Ask for one question you cannot answer, and practise saying so honestly.
5. End by asking your own two questions about the role.

For "I do not know", a plain pattern works: say what you do not know, what you do know that is close, and how you would find out.

## Protect your privacy

Remove your address, phone number, ID numbers and other people's names before pasting. Leave out anything your current or former employer would consider confidential. In ChatGPT, [OpenAI's data controls page](https://help.openai.com/en/articles/7730893-data-controls-faq) describes a setting to stop new chats being used for training, and a temporary chat option. Other tools differ, so check each one. The [privacy settings checklist](@guide:ai-privacy-checklist) and the [safe AI use checklist](@res:safety) cover the rest.

## Go deeper

**Ask for a sceptical interviewer.** A friendly model may accept vague answers. Tell it to ask "what exactly did you do?" whenever an action is unclear.

**Compare two sessions.** Use the same five questions a day apart. Write down which follow-ups still catch you.

**Practise the language of the interview.** If it will be in a second language, answer in that language and ask for corrections after the round, not during it.

**Know the limits.** The AI does not know this employer's scoring, and public information about a company that it states may be outdated or wrong. Verify it on the company's own pages. A friend, mentor or careers adviser can notice things a chat cannot.

## Key takeaways

- Write true stories first, then let the AI question them.
- One question at a time, answered aloud, feedback afterwards.
- Remove numbers you cannot back up.
- Stop before your answers sound memorised.

If the mock exposed a skill gap, plan it with the [30-day learning roadmap](@guide:ai-learning-roadmap). For more reusable prompt shapes, see the [prompt template cheat sheet](@res:prompts).

## Frequently asked questions

### Can AI tell me whether I will pass the interview?

No. It does not know the other candidates or how the employer decides. Use it to find unclear answers.

### Is it cheating to practise with AI?

Rehearsing beforehand is preparation. Using hidden help during a live interview is different, so follow the employer's rules.

### Should I memorise the best answer?

No. The National Careers Service advises speaking naturally, and MIT advises against memorised scripts. Remember the points, not the sentences.

### What if I have little work experience?

Use true examples from study, volunteering or home, and say plainly where they come from.
