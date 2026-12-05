---
id: prompts
title: Prompt Teardown: Fixing One Weak Prompt Line by Line
description: A line-by-line teardown of one weak AI prompt, showing what each line costs you and the rewrite, plus a reusable template and test routine.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
format: teardown
opening: question
value: A runnable checker we wrote that grades a newsletter draft against the prompt quality bar, with real output showing the invented claim it misses.
verified: 2026-12-04
updated: 2026-12-04
code_test: run
sources: Anthropic: Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI: Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI: What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
ai_review: 5f68ea498be055a6 2026-12-05 AI reviewer (not the author)
---

Why does the same AI give one person a sharp, usable answer and another person a bland one? Usually the model is the same and the difference is the prompt. A prompt is the text you give an AI model to say what you want. Good prompts are not magic spells. They are **clear instructions with enough context**, the kind you would give a capable new colleague who knows nothing about your situation.

Instead of listing rules, this guide takes **one realistic weak prompt**, cuts it apart line by line, and rebuilds it. Each fix maps to a habit you can reuse. This is the everyday-user guide; if you build products or want the technique catalog (chain of thought, evaluation, structured outputs), read our [prompt engineering guide](@guide:prompt-engineering-guide) next.

## The patient: one weak prompt (example)

The prompt below is an **example we wrote for this teardown**. It is typical of what people send, not a quote from a real person or a benchmark.

```
1  You are the world's best marketing expert. Take a deep breath.
2  Write something about our new coffee subscription for the newsletter.
3  Make it good, not too long, creative but professional.
4  Here are my notes: [three pages of pasted notes]
5  Don't make any mistakes.
```

What you tend to get back: a generic, upbeat paragraph with invented details, the wrong length, and a tone that could describe any product. Now let us see why, line by line.

## Teardown: what each line does

Habit numbers below: 1 goal and audience, 2 missing context, 3 output format, 4 examples, 5 smaller steps, 6 a definition of "good", 7 iterating like an editor.

**Line 1: "world's best marketing expert... take a deep breath."** Mostly folklore. A role can help the model choose vocabulary and level, but flattery and ritual phrases do not add information. Test changes on your own task instead of trusting a viral tip. The line also never says who the reader is. *Fix: replace it with goal and audience (habit 1).* Naming the reader tells the model what to include, what to skip and what tone to use.

> Weak: "Explain tokens."
> Better: "Explain what tokens are to a small-business owner who has never used an AI API. They want to understand why their bill goes up."

**Line 2: "Write something about our new coffee subscription."** "Something" leaves the type, purpose and call to action to chance. The model has to guess, and its guesses will often differ from yours. *Fix: state what the result is for and the single thing the task is (habits 1 and 3).*

**Line 3: "Make it good, not too long, creative but professional."** Every adjective is unmeasurable. "Not too long" has no number, "good" has no test, and "creative but professional" pulls in two directions. *Fix: describe the format and give checkable limits: a table, five bullets, a 150-word email, named fields (habit 3).* Better still, show an example (habit 4). Anthropic's [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) calls examples one of the most reliable ways to steer format, tone and structure, and suggests 3 to 5 varied ones. OpenAI's [prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering) recommends a few diverse input and output pairs.

```
Rewrite product names in this style:
Input: "Super Mega Blender 3000"
Output: "Blender 3000 - quiet, 1.5 L jug"
Input: "Ultra Clean Vac X"
Output:
```

Make sure your examples match what you actually want, because the model copies their patterns, including accidental ones.

**Line 4: pasted notes.** This is the right instinct (habit 2: give context the model cannot know) with two flaws. Three pages cost [tokens](@guide:tokens) (OpenAI's [token help article](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) explains how to count them) and can bury the instruction, and nothing separates data from instructions. *Fix: include only what a smart outsider needs, and fence the pasted text with tags.* Decide too whether the task is one step or several (habit 5): for big jobs, ask for an outline, review it, then ask for each section.

**Line 5: "Don't make any mistakes."** It cannot be checked, so it gives the model nothing concrete to do. What helps is a rule the model can follow: "Use only the facts in the notes", "If something is missing, say so instead of guessing" (habit 6). Language models can produce confident text that is wrong, so asking them to separate facts from assumptions, and verifying important claims yourself, is part of using them responsibly. Our [hallucination guide](@guide:hallucination) goes further.

## The rebuild: before and after

```diff
- You are the world's best marketing expert. Take a deep breath.
- Write something about our new coffee subscription for the newsletter.
- Make it good, not too long, creative but professional.
- Here are my notes: [three pages of pasted notes]
- Don't make any mistakes.
+ Role: You are a copywriter helping a small coffee roaster.
+ Goal: Announce the new subscription to existing customers so they start the trial.
+ Audience: home brewers who already buy our beans; friendly tone, no jargon.
+ Task: Write the newsletter blurb.
+ Format: a subject line, then 90 to 110 words, ending with one call-to-action sentence.
+ Quality bar: Use only facts in <notes>. If price or delivery date is missing, write "not stated".
+ <notes>
+ [only the relevant paragraphs, not three pages]
+ </notes>
```

Count what changed: five vague lines became six labeled lines plus a fenced block. Each label answers one question the model would otherwise guess. The prompt is a little longer, which costs a few more tokens, but it removes the guesswork that causes a second and third round of edits.

## Check the answer with code, not with a feeling

A rewritten prompt has one big advantage: its rules can be tested. We turned "90 to 110 words", "subject line" and "only facts from the notes" into a few lines of Python and ran it on three drafts **we wrote by hand** (they are not model output). Only the standard library is needed.

```python
import re

NOTES = "Monthly box. Beans roasted on Mondays. 250 g bag. Pause or cancel any time."

def check(draft, notes=NOTES):
    subject, _, body = draft.partition("\n")
    words = len(body.split())
    invented = sorted(set(re.findall(r"\d+", body)) - set(re.findall(r"\d+", notes)))
    return {"subject": subject.startswith("Subject:"),
            "length_90_110": 90 <= words <= 110,
            "words": words,
            "numbers_not_in_notes": invented,
            "says_not_stated": "not stated" in body}

good = ("Subject: Fresh beans, every month\n"
  "You already know our beans. Now there is a monthly box, so you have one less order "
  "to remember. Each box holds a 250 g bag, and we roast the beans on Mondays. It is "
  "one less job on a busy morning, with beans from the same people you already buy "
  "from. Going away for a while? You can pause the box. "
  "Changed your mind? You can cancel any time. Price and delivery date: not stated. "
  "If your mornings start with a grinder, this box is for you. Start your trial from "
  "the link below today.")

invented = good.replace("Price and delivery date: not stated.", "It costs 12 dollars.")
sneaky = good.replace("a 250 g bag", "a 250 g organic bag")

for name, d in [("good", good), ("invented price", invented), ("sneaky", sneaky)]:
    print(name, check(d))
```

```
good {'subject': True, 'length_90_110': True, 'words': 96, 'numbers_not_in_notes': [], 'says_not_stated': True}
invented price {'subject': True, 'length_90_110': True, 'words': 94, 'numbers_not_in_notes': ['12'], 'says_not_stated': False}
sneaky {'subject': True, 'length_90_110': True, 'words': 97, 'numbers_not_in_notes': [], 'says_not_stated': True}
```

The invented price is caught twice: a number that is not in the notes, and a missing "not stated". The third draft is the useful lesson. "Organic" appears nowhere in the notes, yet every check passes, because code that compares digits cannot see an invented adjective. So split the quality bar in two: rules a script can enforce (length, required fields, numbers) and claims a person must read.

## After the first answer: edit like an editor (habit 7)

Your first prompt is a draft. Read the answer, find the gap, and reply with a targeted fix: "Shorter, and remove the jargon." "Keep the subject line, rewrite the body for beginners." "You assumed a US audience. The readers are in Brazil." Specific feedback beats "try again". If the conversation gets long and messy, start a new chat with a short summary of what you learned, as our [context window guide](@guide:context) explains.

When the answer is still weak, use this table to find the cause:

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Too generic | Missing audience or context | Add who it is for and a concrete scenario |
| Wrong format | Format not stated | Specify structure and length |
| Too long | No length limit | Set a word count or number of items |
| Made-up facts | Model guessing | Supply source text, ask for "unknown" when unsure |
| Ignores a rule | Rule buried in a long prompt | Move it to the end, make it short and explicit |
| Inconsistent across runs | Vague instruction | Add an example and a checklist |

## Reusable template

Copy this and fill in the brackets. You do not need every line each time; a short request with a clear goal and format already beats most one-line prompts.

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

Standing rules that apply to every chat belong in a [system prompt](@guide:system-prompts), which counts toward the context window just like your own message.

## Go deeper

**Decision framework: which fix first?**

| Your problem | Try first | Trade-off |
| --- | --- | --- |
| Output is generic | Audience and context (habits 1 and 2) | Longer prompt, more tokens |
| Format keeps drifting | Format, then an example (habits 3 and 4) | The model may copy accidental details of your example |
| Reasoning or multi-part task goes wrong | Steps (habit 5) | More turns, more cost |
| Facts are wrong | Paste the source text, allow "unknown" | You must supply and check the source |
| Need the same result daily | Save a template and test it | Upkeep when the model changes |

**Template for pasted material.** Fence untrusted text so the model can tell data from instructions. Both OpenAI and Anthropic guides suggest delimiters or XML-style tags for this:

```
<instructions>
Summarize the text in <source> in 5 bullets for [audience].
Use only facts in <source>. If something is missing, write "not stated".
</instructions>
<source>
[paste text here]
</source>
```

This helps but does not make you safe. If the pasted text comes from a web page or email, it can contain its own instructions. Read OWASP's [prompt injection entry](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) before giving a model any tools, and see our [agents guide](@guide:agents) for what tools change.

**Five-case test routine (15 minutes).** Before relying on a prompt, run it on five real inputs: two typical, one very short, one messy, one that should be refused or answered "unknown". Write down what you expected first, then compare. OpenAI's guide also advises pinning a model version and building evals for production prompts.

**Failure modes:**

- Contradicting yourself ("be brief" and "cover everything").
- Pasting the same rule three times in different words.
- Examples that are all the same, so the model overfits.
- Trusting a prompt that worked once. Vary the input.

**Privacy.** Do not paste passwords, private customer data or confidential documents into a tool unless you understand and accept its data policy, and check whether conversations may be used to improve models.

**When this does NOT apply.** For one-off casual questions, a plain sentence is fine. For automated pipelines, add structured output and evaluation. Reasoning models may need less step-by-step coaching, so check your vendor's current guide. We did not benchmark these habits ourselves; they come from vendor guidance and practice, and the example prompt above is illustrative.

## Key takeaways

- Specific beats clever: goal, audience, context, format and quality bar.
- Replace adjectives with checkable limits.
- Examples teach style faster than descriptions.
- Break big jobs into steps and iterate with targeted feedback.
- Ask the model to flag uncertainty, and verify important facts.
- Save the prompts that work as templates.

Download the free [prompt template and diagnosis cheat-sheet](@res:prompts) below to keep these habits handy.

**Sources (checked 2026-12-04)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## FAQ

### How long should a prompt be?

As long as it needs to be to include the goal, essential context and format, and no longer. A short, precise prompt beats a long, vague one.

### Should I be polite to the AI?

Politeness is optional for results. Clear instructions matter more. Use whatever tone keeps you consistent and your team comfortable.

### Do prompts work the same on every model?

The habits transfer well, but models differ in style and strengths. If a prompt underperforms, test small changes on the specific model you use.

### What is the difference between a system prompt and a user prompt?

A system prompt sets standing rules and role for the whole conversation, often placed by the app or developer. A user prompt is your request in the moment. Both count toward the context window.

### Can AI write my prompts?

Yes. You can ask a model to turn a rough idea into a structured prompt or to ask you clarifying questions first. Review the result and test it before relying on it.
