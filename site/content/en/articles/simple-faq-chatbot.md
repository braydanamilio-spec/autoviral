---
title: Build a Simple FAQ Chatbot for a Shop, With Human Handoff
seo_title: FAQ Chatbot: Build a Simple One for Your Shop
description: Build a simple FAQ chatbot in plain Python for a shop or website: approved answers, clear handoff to a person, tests and honest limits.
tags: FAQ chatbot|small business|Python
tagkeys: chatbot|small-business|python
flow: Collect questions>Set handoff>Run code>Break it>Publish
glance: Needs=Python standard library|Answers=approved text only|When unsure=ask or hand off
anchors: FAQ chatbot|simple chatbot for a website|customer service chatbot for small shop|chatbot human handoff
level: Beginner
value: A runnable matcher with tests, including tie and handoff cases, plus an honest account of where keyword matching fails.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T14:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

A customer writes at night asking whether you ship, and nobody answers until morning. For a small shop, a simple **FAQ chatbot** can cover that: it holds a short list of approved answers, matches the question to one of them, and passes everything else to a person. It does not need a language model, and it cannot invent a return policy, because it only repeats text you wrote.

Below you build one in plain Python, test it, and decide how to put it in front of customers.

## Pick the kind of bot

| Type | How it answers | Main risk |
| --- | --- | --- |
| Menu buttons | Customer taps a choice | Cannot handle free text |
| Keyword matcher (this project) | Finds the closest approved answer | Misreads unusual wording |
| Language model over your documents | Writes a new sentence | May state things that are not true |

Start with the simplest one that covers your common questions. If you later add a model, read why [AI makes things up](@guide:hallucination) first.

## Step 1: collect real questions

Look through messages you are allowed to use and group them. Remove names, phone numbers and addresses. Opening hours, delivery, returns and payment are typical groups, but use what your own customers ask.

For each group write one answer that the owner approves. Keep it short and put the facts in it. Anything that changes often, such as stock or order status, should not be a fixed answer.

## Step 2: decide what goes to a person

Write this list before any code:

- money disputes and refunds;
- damaged or missing goods;
- anger or complaints;
- anything involving health, safety or legal matters;
- a customer asking for a human;
- any question the bot cannot match clearly.

The handoff must reach somebody. Say when a reply can be expected, and check the queue.

## Step 3: run the code

Save this as `faq_bot.py` and run `python3 faq_bot.py`. It uses only the standard library. The shop and its policies are made up.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

The `words` function lowercases the message and strips accent marks with Python's [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) module. `reply` first looks for handoff words. Otherwise it counts shared keywords and answers only when one topic wins. A tie or zero matches gives "unsure". In this script "unsure" only sends a message, so your real version should also put that conversation in the staff queue. Handoff words match exactly: "refunds" does not match "refund" until you add it.

## Step 4: break it on purpose

The eight tests only show that these eight messages behave as expected. They say nothing about how often the bot is right with real customers. Try typos, two questions in one message, slang and negations such as "I do not want to return it". The last one will still get the returns answer, because counting words ignores meaning.

Each time you find a miss, add the message to `TESTS`, then change keywords until all tests pass again. This is the same habit as in [a small evaluation set](@guide:llm-eval). Review unmatched messages regularly: they show which answers are missing.

Resist adding very common words such as "the" or "you" as keywords. They raise scores for the wrong topics.

## Step 5: put it in front of customers

The script has no chat window. Common routes are the automatic-reply features of the platform where customers already message you, a chat widget service, or your own small web service calling `reply`. Check what your platform allows and what its rules say before connecting anything. If you wire it up yourself, [what an API is](@guide:what-is-api) and [verifying webhooks](@guide:webhook) are the next things to learn.

Whichever route you choose:

- say at the start that this is an automated assistant;
- offer a visible way to reach a person;
- do not ask for passwords, card numbers or identity documents in chat;
- store only the messages you need, and limit who can read them.

On disclosure, [Article 50 of the EU AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) says providers must design AI systems that interact directly with people so that those people are informed they are dealing with an AI system, unless that is obvious. Whether a rule-based matcher counts as an AI system, and which rules apply where you sell, are questions this guide does not answer. Telling customers it is automated is a sensible default anyway, and this is not legal advice.

## If you later add a language model

A model handles varied wording better, but brings new failure modes. Anthropic's guide to [reducing hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) suggests explicitly letting the model say it does not know. OWASP describes [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), where input changes the model's behaviour in unintended ways, and says it is unclear whether any foolproof prevention exists. Its mitigations include limiting the model's privileges and requiring human approval for high-risk actions.

A cautious design keeps your approved answers as the only source, lets the model choose among them rather than write freely, and never lets it issue refunds or change orders. See [limiting prompt injection](@guide:prompt-injection) for more.

## Go deeper

Matching by meaning instead of exact words is possible with [embeddings](@guide:embeddings). Answering from longer documents leads to [retrieval, built step by step](@guide:rag-hands-on-tutorial). Before either, check that the simple version is really failing: the unmatched-message log tells you. For other places AI may help a shop, see [AI tools for small business](@guide:ai-for-small-business).

## Keep it correct

Give one person responsibility for the answers. When a price rule, delivery partner or holiday schedule changes, update the bot the same day and rerun the tests. A wrong automatic answer can cost more than a late one. Keep an easy way to switch the bot off.

## FAQ

### Do I need to pay for an AI model?

Not for this version. The matcher runs without a model or network. Hosting and chat platforms have their own terms.

### Can it check order status?

Not as written. That needs a connection to your order system and a way to confirm who is asking, so hand it to a person at first.

### How many answers should it start with?

Only the questions you receive often and can answer the same way each time. A short, correct list is easier to maintain.

### What if two topics match?

The code replies that it is unsure and lists the topics. Guessing between two answers is worse than asking again.
