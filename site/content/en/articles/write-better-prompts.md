---
id: prompts
title: How to Write Better AI Prompts: 7 Habits That Work
description: Seven practical habits for clearer AI prompts, with before-and-after examples, a reusable template and a quick way to fix weak answers.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Adds a quick decision framework for which habit to apply, a delimiter-based template for pasted text, a five-case test routine and a failure-mode list with vendor guide links.
verified: 2026-12-02
---

This is the everyday-user guide: seven habits and a template. If you build products or want the technique catalogue (chain of thought, evaluation, structured outputs), read our [prompt engineering guide](@guide:prompt-engineering-guide) next.

A prompt is the text you give an AI model to tell it what you want. Good prompts are not magic spells or secret phrases. They are **clear instructions with enough context**, the same things you would give a capable new colleague who knows nothing about your situation. This guide gives you seven habits that improve results with any major assistant, a template you can reuse, and a simple way to repair a disappointing answer.

## Why prompts matter

A model predicts a useful reply from the text it receives. If your request is vague, the model has to guess the audience, length, format and goal, and its guesses will often differ from what you had in mind. The fix is rarely "more clever wording". It is usually **more specific information**.

## Habit 1: State the goal and the audience

Weak: "Explain tokens."

Better: "Explain what tokens are to a small-business owner who has never used an AI API. They want to understand why their bill goes up."

Naming the reader tells the model what to include, what to skip and what tone to use. Naming the purpose tells it what a good answer looks like.

## Habit 2: Give the context the model cannot know

The model does not know your company, your files, your constraints or what you tried yesterday. Add the facts that matter:

- who you are and what the task is for
- relevant background, pasted or summarized
- constraints such as budget, deadline, tools or word limits
- what you have already tried

Do not paste everything, though. Extra text costs [tokens](@guide:tokens) and can distract. Include what a smart outsider would need.

## Habit 3: Say exactly what the output should look like

Describe the format: a table, five bullet points, a 150-word email, JSON with named fields, a numbered plan. If you want a particular order or headings, list them.

Weak: "Give me ideas for a newsletter."

Better: "Give me 8 newsletter topic ideas for beginner photographers. Output a table with three columns: title, one-sentence angle, and why readers would open it."

## Habit 4: Show an example

One or two examples of the style or structure you want often beat paragraphs of description. This is called **few-shot prompting**. Anthropic's [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) calls examples one of the most reliable ways to steer format, tone and structure, and suggests several varied ones, while OpenAI's [prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering) recommends a few diverse input and output pairs.

```
Rewrite product names in this style:
Input: "Super Mega Blender 3000"
Output: "Blender 3000 - quiet, 1.5 L jug"
Input: "Ultra Clean Vac X"
Output:
```

Make sure your examples match what you actually want, because the model will copy their patterns, including accidental ones.

## Habit 5: Break big tasks into steps

Large, tangled requests produce muddled answers. Split the work:

1. Ask for an outline.
2. Review and correct it.
3. Ask for each section in turn.
4. Ask for a final edit against a checklist.

You can also ask the model to plan first: "Before writing, list the steps you will take and any information you are missing." Letting the model ask questions often saves several rounds of revision.

## Habit 6: Define what "good" means

Give the model criteria it can check against: "Use only the facts in the text below", "Keep sentences under 20 words", "Cite the paragraph number for each claim", "If you are unsure, say so instead of guessing."

That last instruction matters. Language models can produce confident text that is wrong. Asking them to separate facts from assumptions, and verifying important claims yourself, is part of using them responsibly.

## Habit 7: Iterate like an editor

Your first prompt is a draft. Read the answer, find the gap, and reply with a targeted fix:

- "Shorter, and remove the jargon."
- "Keep sections 1 and 3, rewrite section 2 for beginners."
- "You assumed a US audience. The readers are in Brazil."

Specific feedback beats "try again". If a conversation gets long and messy, start a new chat with a short summary of what you learned. See our [context window guide](@guide:context) for why this helps.

## A reusable prompt template

Copy this and fill in the brackets:

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

You do not need every line each time. A short request with a clear goal and format already beats most one-line prompts.

## Fixing a weak answer: a quick diagnosis

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Too generic | Missing audience or context | Add who it is for and a concrete scenario |
| Wrong format | Format not stated | Specify structure and length |
| Too long | No length limit | Set a word count or number of items |
| Made-up facts | Model guessing | Supply source text, ask for "unknown" when unsure |
| Ignores a rule | Rule buried in a long prompt | Move it to the end, make it short and explicit |
| Inconsistent across runs | Vague instruction | Add an example and a checklist |

## Do magic words help?

Phrases such as "take a deep breath" or "you are the world's best expert" are mostly folklore. Role instructions can help the model choose vocabulary and level, but a concrete task, context and format matter far more. Test changes on your own task instead of trusting a viral tip.

## Safety and privacy basics

Do not paste passwords, private customer data or confidential documents into a tool unless you understand and accept its data policy. Check the settings of the app you use about whether conversations may be used to improve models.

## Go deeper

**Decision framework: which habit first?**

| Your problem | Try first | Trade-off |
| --- | --- | --- |
| Output is generic | Habits 1 and 2 (audience, context) | Longer prompt, more tokens |
| Format keeps drifting | Habit 3, then 4 (example) | The model may copy accidental details of your example |
| Reasoning or multi-part task goes wrong | Habit 5 (steps) | More turns, more cost |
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

This helps but does not make you safe. If the pasted text comes from a web page or email, it can contain its own instructions; see OWASP's [prompt injection entry](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) before giving a model any tools.

**Five-case test routine (15 minutes).** Before relying on a prompt, run it on five real inputs: two typical, one very short, one messy, one that should be refused or answered "unknown". Write down what you expected first, then compare. OpenAI's guide also advises pinning a model version and building evals for production prompts.

**Failure modes:**

- Contradicting yourself ("be brief" and "cover everything").
- Pasting the same rule three times in different words.
- Examples that are all the same, so the model overfits.
- Trusting a prompt that worked once. Vary the input.
- Treating a viral prompt as proven. We did not benchmark the seven habits ourselves; they come from vendor guidance and practice.

**When this advice does NOT apply.** For one-off casual questions, a plain sentence is fine. For automated pipelines, add structured output and evaluation, which our [engineering guide](@guide:prompt-engineering-guide) covers. Reasoning models may need less step-by-step coaching, so check your vendor's current guide.

## Key takeaways

- Specific beats clever: goal, audience, context, format and quality bar.
- Examples teach style faster than descriptions.
- Break big jobs into steps and iterate with targeted feedback.
- Ask the model to flag uncertainty, and verify important facts.
- Save the prompts that work as templates.

Download the free [prompt template and diagnosis cheat-sheet](@res:prompts) below to keep these habits handy. Related reading: [system prompts](@guide:system-prompts) and [hallucinations](@guide:hallucination).

**Sources (checked 2026-12-02)**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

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
