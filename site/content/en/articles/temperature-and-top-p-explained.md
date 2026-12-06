---
id: settings
title: Temperature, Top-p and Max Tokens Explained in Plain English
description: What temperature, top-p, max output tokens and stop sequences do, when to use low or high values, and why some models ignore them.
date: 2026-12-02
order: 15
related: prompts, tokens, hallucination
value: Shows the softmax math behind temperature and top-p with a worked three-token example, a safe test runbook and the failure modes to avoid.
verified: 2026-12-06
sources: Holtzman et al., The Curious Case of Neural Text Degeneration|https://arxiv.org/abs/1904.09751;;OpenAI API reference, chat|https://developers.openai.com/api/reference/resources/chat;;Anthropic Messages API reference|https://platform.claude.com/docs/en/api/messages;;Claude Sonnet 5.5 migration guide|https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide
format: experiment
opening: command-or-code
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
- Sending sampling parameters to a model that rejects them. Some models limit the range, fix some values, or return an error. Reasoning-type models often expose a reasoning effort or thinking budget instead, and hidden thinking may count toward limits.
- Tuning knobs before fixing an ambiguous prompt.

## Under the hood: why the knobs behave this way

**The math in one line.** The model gives each candidate token a score (a logit, z). Temperature T divides the scores before they are turned into probabilities: p = exp(z/T) / sum(exp(z/T)). Here is a hand-computed example with three candidates scoring 2, 1 and 0. The numbers are illustrative, not from a real model.

| T | Token A | Token B | Token C |
| --- | --- | --- | --- |
| 0.5 | 0.867 | 0.117 | 0.016 |
| 1.0 | 0.665 | 0.245 | 0.090 |
| 2.0 | 0.506 | 0.307 | 0.186 |

Lower T sharpens the gap, higher T flattens it. As T approaches zero the choice becomes "always the top token" (greedy decoding). Top-p works differently: it keeps the smallest group of top tokens whose combined probability reaches the threshold. At T = 1 and top-p = 0.9, A and B together reach 0.910, so the pool is {A, B}, re-scaled to about 0.73 and 0.27, and C can never be picked. This cut-off of the unreliable tail is the idea in [Holtzman et al., "The Curious Case of Neural Text Degeneration"](https://arxiv.org/abs/1904.09751).

**What providers document.** The OpenAI API reference lists temperature from 0 to 2 (default 1) and top_p from 0 to 1 (default 1). The [Anthropic Messages API reference](https://platform.claude.com/docs/en/api/messages) says `max_tokens` is an absolute maximum and the model may stop earlier, and that a matched stop sequence is reported through `stop_reason`. Support differs per model: the [Claude Sonnet 5.5 migration guide](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide) says `temperature`, `top_p` and `top_k` return an error on that model and should be removed, so Experiment A cannot run there. Check current docs for yours.

**Does temperature zero guarantee identical answers?** Not necessarily. It makes output much more consistent, but some systems still show small variations. Your own Experiment A will tell you whether yours does.

**When this does NOT apply:** chat apps that expose no sampling controls, reasoning models that fix or ignore these values, and any task where you need guaranteed correctness. Sampling settings never replace validation or [fact checking](@guide:hallucination).

To keep your results and the prompt structures that went with them, use the free [prompt template cheat sheet](@res:prompts) and copy a layout for your next test. Related reading: [what are tokens](@guide:tokens).

## Key takeaways

- Temperature and top-p control randomness in word choice. Lower means steadier, higher means more varied, and neither makes answers true.
- Max output tokens is a ceiling that cuts text. Ask for brevity in the prompt.
- Stop sequences end output at a marker. Pick one that never appears naturally.
- Change one setting at a time, on the same inputs, and run each case several times.
- Some models restrict or ignore these settings, so check the documentation for your exact model.

**Sources (checked 2026-12-06)**

- Holtzman et al., The Curious Case of Neural Text Degeneration: [https://arxiv.org/abs/1904.09751](https://arxiv.org/abs/1904.09751)
- OpenAI API reference, chat (temperature, top_p): [https://developers.openai.com/api/reference/resources/chat](https://developers.openai.com/api/reference/resources/chat)
- Anthropic Messages API reference (max_tokens, stop_sequences): [https://platform.claude.com/docs/en/api/messages](https://platform.claude.com/docs/en/api/messages)
- Claude Sonnet 5.5 migration guide (sampling parameters): [https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide)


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
