---
id: settings
title: Temperature, Top-p and Max Tokens Explained in Plain English
description: What temperature, top-p, max output tokens and stop sequences do, when to use low or high values, and why some models ignore them.
date: 2026-12-02
order: 15
related: prompts, tokens, hallucination
format: experiment
opening: command-or-code
value: A runnable simulation we wrote that computes how often 5 runs agree under each temperature and top-p setting, including how top-p changes behavior when temperature rises.
verified: 2026-12-05
updated: 2026-12-05
code_test: run
sources: Holtzman et al.: The Curious Case of Neural Text Degeneration|https://arxiv.org/abs/1904.09751;;OpenAI API reference: Chat|https://developers.openai.com/api/reference/resources/chat;;Anthropic API: Messages|https://platform.claude.com/docs/en/api/messages;;OpenAI: Reasoning models|https://developers.openai.com/api/docs/guides/reasoning;;Anthropic: Extended thinking (legacy)|https://platform.claude.com/docs/en/build-with-claude/extended-thinking
ai_review: b5fc61b969525d86 2026-12-05 AI reviewer (not the author)
---

```
prompt = "Label this ticket: billing, bug or other.\nTicket: 'I was charged twice.'"
for run in 1..5:
    print(call_model(prompt, temperature=0))     # pseudo-code, not a real SDK
```

Do the five printed answers match? Now change `temperature=0` to a higher value and run it again. That small loop is the whole experiment in this guide. Temperature, top-p, max output tokens and stop sequences are not magic. They are four controls over how a model picks its next word and when it stops, and you can learn what each one does on your own prompts in about ten minutes, without trusting anyone's rule of thumb (ours included).

## The hypothesis

Write your guess down before you run anything. A good one is falsifiable:

> "On my labeling prompt, a lower temperature gives the same answer more often, and a higher one gives more distinct answers without a higher pass rate."

A language model writes one [token](@guide:tokens) at a time. At each step it scores many candidates. After "The sky is", "blue" scores high, "clear" lower, "banana" almost nothing. The sampling settings decide how the model chooses from that list. If it always takes the top token, answers are steady. If it sometimes takes lower-ranked tokens, answers vary. Everything below tests that one trade-off.

## Setup

You need a playground or API access, one prompt, and a pass rule that a script or your own eyes can apply.

| Item | What to prepare |
| --- | --- |
| Inputs | 5 realistic inputs for one task (labels, extraction, a short draft) |
| Pass rule | Written before you start, e.g. "valid JSON with the key `label`" or "label is one of three allowed words" |
| Fixed parts | Same model, same prompt, same date. Write the model name down |
| One variable | Only one knob changes per round |
| Results sheet | The blank table in the next section |

Fix the prompt first. Unclear instructions cause far more bad answers than a wrong temperature, so tidy it with [writing better prompts](@guide:prompts) before you test any knob. Check your provider's documentation for the valid range and default of each setting. Do not copy numbers from a tutorial written for another model.

## Steps

**Experiment A: temperature (or top-p).**
1. Run each of the 5 inputs 5 times at the default setting. Count passes and count distinct answers.
2. Change only temperature to a low value. Repeat. Then a higher value. Repeat.
3. If you also want to test top-p, do it in a separate round and leave temperature at the default. Providers such as OpenAI recommend altering one or the other, not both (see the [OpenAI API reference](https://developers.openai.com/api/reference/resources/chat)).

**Experiment B: max output tokens.** Ask for a long answer, such as a ten-item list. Set the limit very low, then high enough. Note where the reply is cut off. A limit is a ceiling, not a target: asking for 4,000 does not make the model write 4,000, and it cuts text rather than making it shorter. To get a short answer, ask for one in the prompt. Remember that your input plus the output must fit inside the [context window](@guide:context).

**Experiment C: stop sequence.** Ask for an answer wrapped in a marker such as `<answer>...</answer>`, and set `</answer>` as the stop sequence. Check that the output ends cleanly and that the marker itself is usually not in the result. Then pick a marker that appears in normal text and watch the answer get truncated silently.

## Predict the experiment before you pay for it

You can calculate what Experiment A should look like for one decision with three possible tokens. This is a **simulation with scores we invented**, not a measurement of any model. A real reply chains many such choices, so whole answers diverge more often than a single token does.

```python
import math

SCORES = {"A": 2.0, "B": 1.0, "C": 0.0}   # made-up logits; A is the correct label

def probs(T, top_p=1.0):
    e = {k: math.exp(v / T) for k, v in SCORES.items()}
    p = {k: v / sum(e.values()) for k, v in e.items()}
    kept, total = {}, 0.0
    for k, v in sorted(p.items(), key=lambda kv: -kv[1]):
        kept[k] = v
        total += v
        if total >= top_p:
            break
    return {k: v / total for k, v in kept.items()}

print("T    top_p  P(A)   all-5-same  avg-distinct-in-5")
for T, top_p in [(0.2, 1), (0.5, 1), (1, 1), (2, 1), (1, 0.9), (2, 0.9), (1, 0.6)]:
    p = probs(T, top_p)
    same = sum(v ** 5 for v in p.values())
    distinct = sum(1 - (1 - v) ** 5 for v in p.values())
    print(f"{T:<4} {top_p:<6} {p['A']:.3f}  {same:.3f}       {distinct:.2f}")
```

```
T    top_p  P(A)   all-5-same  avg-distinct-in-5
0.2  1      0.993  0.967       1.03
0.5  1      0.867  0.489       1.54
1    1      0.665  0.131       2.13
2    1      0.506  0.036       2.45
1    0.9    0.731  0.210       1.79
2    0.9    0.506  0.036       2.45
1    0.6    1.000  1.000       1.00
```

Read it three ways. First, even at T = 0.5, where the right label has 0.867, five runs agree only about half the time, so one matching pair of outputs proves nothing. Second, at T = 0.2 the five runs almost always match, but that is steadiness: had the top score belonged to a wrong label, they would match just as reliably. Third, top-p 0.9 removes C at T = 1, but not at T = 2, because the flatter distribution needs all three tokens to reach 0.9. The same top-p value is a different filter at a different temperature, which is why you change one at a time.

## How to read the results

Fill in a table like this one. It is blank on purpose: we are not showing numbers we did not measure.

| Setting | Model and date | Passes out of 25 | Distinct answers | Notes |
| --- | --- | --- | --- | --- |
| Default | | | | |
| Low temperature | | | | |
| Higher temperature | | | | |
| Low max tokens | | | | cut off where? |
| Stop sequence | | | | marker in output? |

How to interpret it:

- **Passes stay level, distinct answers rise.** The knob adds variety, not quality. Good for brainstorming, neutral for labeling.
- **Passes fall as temperature rises.** The task needs steadiness. Keep it low.
- **Distinct answers stay at 1 even at a higher setting.** The model may ignore the knob. See the next section.
- **Low temperature still gives a wrong answer every time.** That is expected. Low temperature does not make a model truthful. It can repeat the same mistake confidently, so keep [fact checking](@guide:hallucination) in place.

Keep the setting that passes most often, and write down the model name and date, because a new model version can behave differently.

## Pitfalls

- Judging a higher temperature from one sample. Run each prompt 5 to 10 times.
- Setting max tokens so low that JSON is cut off and your parser fails.
- Using a stop sequence that also appears in normal answers, which truncates them silently.
- Sending sampling parameters to a model that rejects them. Some models limit the range, fix some values, or return an error. Reasoning-type models often expose an effort setting instead. Anthropic now labels the manual [thinking budget](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) as legacy, and OpenAI says [reasoning tokens](https://developers.openai.com/api/docs/guides/reasoning) share the output limit, so a low cap can end a reply before any visible text.
- Tuning knobs before fixing an ambiguous prompt.

## Under the hood: why the knobs behave this way

**The math in one line.** The model gives each candidate token a score (a logit, z). Temperature T divides the scores before they are turned into probabilities: p = exp(z/T) / sum(exp(z/T)). The same three made-up candidates from the simulation, scoring 2, 1 and 0, show it. This block reuses the `probs` function above.

```python
for T in (0.5, 1, 2):
    print(f"T={T}:", "  ".join(f"{k} {v:.3f}" for k, v in probs(T).items()))
p = probs(1)
print(f"A+B at T=1: {p['A'] + p['B']:.3f}")
print("kept at top-p 0.9:", "  ".join(f"{k} {v:.2f}" for k, v in probs(1, 0.9).items()))
```

```
T=0.5: A 0.867  B 0.117  C 0.016
T=1: A 0.665  B 0.245  C 0.090
T=2: A 0.506  B 0.307  C 0.186
A+B at T=1: 0.910
kept at top-p 0.9: A 0.73  B 0.27
```

Lower T sharpens the gap, higher T flattens it. As T approaches zero the choice becomes "always the top token" (greedy decoding). Top-p works differently: it keeps the smallest group of top tokens whose combined probability reaches the threshold. At T = 1 and top-p = 0.9, A and B together reach 0.910, so the pool is {A, B}, re-scaled to about 0.73 and 0.27, and C can never be picked. This cut-off of the unreliable tail is the idea in [Holtzman et al., "The Curious Case of Neural Text Degeneration"](https://arxiv.org/abs/1904.09751).

**What providers document.** The OpenAI API reference lists temperature from 0 to 2 (default 1) and top_p from 0 to 1 (default 1). The [Anthropic Messages API reference](https://platform.claude.com/docs/en/api/messages) says `max_tokens` is the maximum number of tokens to generate and the model may stop before reaching it, and that a matched stop sequence is reported through `stop_reason`. When we checked on 2026-12-05, that page did not list `temperature` or `top_p` among its request parameters, so do not assume a setting that works with one provider or an older model is accepted by another. Ranges and support differ per model, so check current docs.

**Does temperature zero guarantee identical answers?** Not necessarily. It makes output much more consistent, but some systems still show small variations. Your own Experiment A will tell you whether yours does.

**When this does NOT apply:** chat apps that expose no sampling controls, reasoning models that fix or ignore these values, and any task where you need guaranteed correctness. Sampling settings never replace validation or [fact checking](@guide:hallucination).

To keep your results and the prompt structures that went with them, use the free [prompt template cheat sheet](@res:prompts) and copy a layout for your next test. Related reading: [what are tokens](@guide:tokens).

## Key takeaways

- Temperature and top-p control randomness in word choice. Lower means steadier, higher means more varied, and neither makes answers true.
- Max output tokens is a ceiling that cuts text. Ask for brevity in the prompt.
- Stop sequences end output at a marker. Pick one that never appears naturally.
- Change one setting at a time, on the same inputs, and run each case several times.
- Some models restrict or ignore these settings, so check the documentation for your exact model.

**Sources (checked 2026-12-05)**

- [Holtzman et al.: The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751)
- [OpenAI API reference: Chat](https://developers.openai.com/api/reference/resources/chat)
- [Anthropic API: Messages](https://platform.claude.com/docs/en/api/messages)
- [OpenAI: Reasoning models](https://developers.openai.com/api/docs/guides/reasoning)
- [Anthropic: Extended thinking (legacy)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)

## FAQ

### What is a good temperature to use?

There is no single best value. Use low values for precise, factual or structured tasks and higher values for creative ones, within the range your provider documents. Start from the default and adjust only if you see a clear problem.

### Should I change temperature and top-p together?

Usually not. Both affect randomness, so changing them at once makes it hard to see what caused a difference. Many providers suggest altering one and leaving the other alone.

### Does temperature zero guarantee the same answer every time?

Not necessarily. It makes output much more consistent, but some systems still show small variations because of how they run. If you need exact repeatability, test it on your provider and do not assume.

### Why did my answer stop in the middle of a sentence?

Most likely the max output tokens limit was reached, or a stop sequence was hit. Increase the limit, shorten the requested output, or check whether your stop sequence appears in normal text.

### Why does my API reject the temperature setting?

Some models do not accept it or only allow certain values, especially newer or reasoning-focused ones. Check the current documentation for your specific model and remove or adjust the parameter.
