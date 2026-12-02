---
id: ai-content-writing-workflow
title: AI Writing Workflow for Blog Posts: Draft, Verify, Own
description: An AI writing workflow for blog posts where the AI drafts and you own every claim. Seven steps, a fact-check routine and quality tips.
date: 2026-12-29
publish_at: 2026-12-29T14:00
order: 127
category: workflows
tags: writing|blogging|workflow
tagkeys: writing|blogging|workflow
flow: Brief>Outline>Draft with AI>Verify claims>Edit and publish
glance: Rule=AI drafts, you own every claim|Steps=Seven, from brief to publish|Key check=Verify facts and add experience
anchors: AI writing workflow|AI blog writing workflow|write a blog post with AI|AI content writing workflow
sources: Google Search Central: Using generative AI content|https://developers.google.com/search/docs/fundamentals/using-gen-ai-content;;Google Search Central: Creating helpful, reliable, people-first content|https://developers.google.com/search/docs/fundamentals/creating-helpful-content;;U.S. Copyright Office: Copyright and Artificial Intelligence|https://www.copyright.gov/ai/;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering
related: prompts, hallucination, free-workflow, safety
level: Intermediate
verified: 2026-12-02
value: A copy-paste claim ledger plus a runnable link-check one-liner, and a table of which writing steps to delegate to AI and which never to.
---

Lena publishes a small blog about home composting. One evening she asks an assistant for "a blog post about composting," pastes the result with a new title, and moves on. A week later a reader emails to say that one of the temperatures in the article is wrong, and that the advice about meat scraps contradicts what her local council says. Lena has learned the hard way that a draft is not the same as a finished post.

This guide describes an **AI writing workflow for a blog** where the roles are clear: the AI drafts, and you, the human, own every claim. It is slower than pressing a button, and faster than writing everything from scratch. It also protects the thing that matters most to a blog: reader trust.

## The principle: AI drafts, you own the claims

A language model is good at structure, phrasing and speed. It is weaker at knowing what is true, what is current and what you personally experienced. It can state wrong things confidently, a failure called hallucination (our [hallucination guide](@guide:hallucination) explains it).

So divide the work this way:

| Job | Best handled by |
| --- | --- |
| Outlining, rephrasing, tightening, variants of headlines | AI, with your direction |
| Facts, numbers, names, quotes, links | You, checked against sources |
| Real examples, opinions, photos, lessons learned | You |
| Final decisions on tone, risk and publishing | You |

Google's published guidance says using generative AI is not against its guidelines by itself, but that producing many pages without adding value for readers can violate its spam policies, and that content is judged on being helpful and reliable. Read the current [guidance on generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) and the page on [people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) for the exact wording.

## The seven-step workflow

Follow these steps in order. Each one has a clear output, so you can stop and resume without losing your place.

1. **Write the brief.**
2. **Gather your sources.**
3. **Build the outline.**
4. **Draft in sections.**
5. **Verify every claim.**
6. **Add what only you can add.**
7. **Edit, format and publish.**

### Step 1: Write the brief

Spend five minutes answering these questions in a short note:

- Who is the reader, and what do they already know?
- What should they be able to do after reading?
- What is the main search phrase or question?
- What do you personally know or have done that others do not?
- What is out of scope?

This brief goes into every prompt. It stops the draft from drifting into generic territory. The [prompt engineering guide](@guide:prompt-engineering-guide) shows how to pack context into a request.

### Step 2: Gather your sources

Before the AI writes anything, collect three to five reliable sources: official documentation, standards bodies, research papers, your own notes. Paste short excerpts into the prompt and tell the assistant to use only that material for factual claims. This is the single biggest step toward accuracy.

### Step 3: Build the outline

Ask for an outline in a table or bullet list, with a one-line purpose for each heading. Then **edit it yourself**: remove sections that repeat, add the one you know readers need, and reorder so the strongest point comes early.

### Step 4: Draft in sections

Do not ask for the whole post at once. Draft one section per request, passing in the brief, the outline and the relevant source excerpts. Shorter requests give you more control and make errors easier to spot. If a chat grows very long, earlier details can slip out of view, which our [context window guide](@guide:context) explains.

A reusable prompt shape:

```
Using only the source excerpts below, draft the section "[heading]" for [reader].
Tone: [tone]. Length: about [N] words.
Mark any statement not supported by the excerpts with [CHECK].
Do not invent numbers, quotes or links.
Sources: [paste]
```

### Step 5: Verify every claim

This is where you take ownership. Go through the draft with a highlighter and check:

- **Numbers and dates:** find them in a source, or delete them.
- **Names and titles:** confirm spelling and roles.
- **Quotes:** only keep quotes you can trace to a real source.
- **Links:** open every one. Assistants sometimes produce links that do not exist.
- **Product features and prices:** these change; check the current official page or say "check the current pricing page."
- **Advice with risk:** health, legal, money and safety topics deserve extra care, and sometimes an expert reviewer.

### Step 6: Add what only you can add

Readers can find generic explanations anywhere. What they cannot find is your story: the mistake you made, the photo you took, the result you measured yourself, the opinion you hold and why. Add at least one real example per major section. Do not invent experiences that did not happen.

### Step 7: Edit, format and publish

Read the post aloud, cut filler, and make sure the first paragraph delivers what the title promises. Add descriptive headings, alt text for images and clear sources. Consider a short note saying how AI was used if readers would reasonably wonder, which is also what Google's guidance suggests. Avoid listing an AI as the author.

## Quality checks that catch the usual problems

Use this quick list before you click publish:

- Does every factual claim trace to a source I have opened?
- Would a reader learn something here they could not get from the first search result?
- Is anything copied closely from another site? Run a plagiarism check if you are unsure.
- Are the tone and reading level right for my audience?
- Is there anything private, confidential or about a real person that should not be there?
- Have I read the final version start to finish?

## Rights, tools and privacy

- **Ownership:** the U.S. Copyright Office has said that human authorship is required for copyright and that prompts alone generally do not make a user the author of AI output, while human edits and selections can be protected. Rules vary by country, so see the [Copyright Office AI page](https://www.copyright.gov/ai/).
- **Privacy:** do not paste drafts that contain client details or unpublished confidential information into a tool you have not checked. Review the [privacy basics in our safety guide](@guide:safety).
- **Tools:** you do not need a paid stack. Our [best free AI tools](@guide:best-free-ai-tools) roundup and [free workflow guide](@guide:free-workflow) show how to combine free tiers.
- **Going further:** once the process works by hand, you can automate parts of it. See [n8n for beginners](@guide:n8n-tutorial-beginners). If your posts become scripts, the [AI for YouTube creators](@guide:ai-for-youtube-creators) guide continues from here.

## Go deeper: a claim ledger and a link check

Step 5 says "verify every claim". In practice that fails unless claims are written down somewhere. A ledger makes verification visible and repeatable.

### The claim ledger

Copy this table into a note and fill one row per checkable statement in the draft:

```
# | claim (exact words)            | type    | source URL you opened | quote/number in source | status
1 | [e.g. "Cold compost needs..."] | number  | [URL]                 | [paste the line]       | ok / fix / cut
```

Rules: a claim with no opened source is cut or rewritten as your own experience. "Status ok" means you saw the number in the source, not that the AI said it was there.

### A quick link check

Save the draft as `draft.md` and run this in a terminal. It prints an HTTP status for every link:

```
grep -oE 'https?://[^ )>"]+' draft.md | sort -u | while read u; do
  printf '%s %s\n' "$(curl -s -o /dev/null -L -m 15 -w '%{http_code}' "$u")" "$u"
done
```

A 200 only proves the page exists. You still have to open it and confirm it supports the sentence it is attached to. Anything that returns 404 or an error code was probably invented or has moved.

### What to delegate, and what not

| Step | Delegate to AI? | Condition |
| --- | --- | --- |
| Outline variants, headline options | Yes | You choose and edit |
| First draft of a section | Yes | Only from source excerpts you supplied |
| Statistics, quotes, legal or medical claims | No | Source first, then write |
| Examples and opinions | No | They must be yours |
| Final read-through | No | You own the publish button |

### Failure modes from practice

- **Laundered citations:** a plausible source name, with a real-looking link, that does not say what the draft claims.
- **Confident staleness:** product features and prices described as of the model's training period.
- **Voice drift:** each section sounds like a different author. Read aloud once, in one sitting.
- **Consensus fluff:** correct but identical to every other article. Add one example only you can supply.

### When this advice does not apply

For personal notes, internal drafts or a short social post, the full ledger is overkill, so check names and numbers and move on. For medical, legal or financial advice, no workflow replaces review by a qualified person.

## Build your own pipeline

Want a ready structure? Download the free [workflow resource](@res:free-workflow) and map your seven steps to the tools you already use, with a column for who checks what.

## Key takeaways

- Use AI for structure and speed, and keep facts, experience and judgment for yourself.
- Give the model source excerpts and tell it not to invent numbers, quotes or links.
- Draft section by section so you can inspect each part.
- Verify every claim and open every link before publishing.
- Add real examples that only you can supply, and be honest about how AI was used.

## FAQ

### Can I use AI to write blog posts and still rank on Google?
Google says AI-generated content is not against its guidelines by itself, but it is judged on usefulness and reliability, and mass-producing low-value pages can break its spam policies. Original value and accuracy matter more than the tool.

### Should I tell readers that I used AI?
Google suggests disclosure when readers would reasonably wonder how content was made, and some platforms require it for certain content. A short, plain note is a good habit when AI shaped the text materially.

### How do I stop an AI from making up facts in a draft?
Give it source excerpts, tell it to use only that material, and ask it to mark unsupported statements. Then check names, numbers, quotes and links yourself.

### Who owns an article drafted with AI?
That depends on your country and on how much human creative work went into it. The U.S. Copyright Office says human authorship is required, so for anything valuable consult the official guidance or a lawyer.

### How long should the editing step take?
There is no fixed ratio. For factual topics, expect verification and personal additions to take a large part of your time, and do not skip them to save minutes.
