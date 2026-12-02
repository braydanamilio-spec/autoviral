---
id: settings
title: Temperature, Top-p and Max Tokens Explained in Plain English
description: What temperature, top-p, max output tokens and stop sequences do, when to use low or high values, and why some models ignore them.
date: 2026-12-02
order: 15
related: prompts, tokens, hallucination
value: Shows the softmax math behind temperature and top-p with a worked three-token example, a safe test runbook and the failure modes to avoid.
verified: 2026-12-02
---

If you use an AI API or a playground, you will see a panel of knobs: temperature, top-p, max tokens, stop sequences. They look technical, and many guides make them sound like magic. They are not. They are simple controls over how a model picks its next word and when it stops. This guide explains each setting in plain words, tells you when to change it, and warns you about one important point: not every model lets you use these settings the way older ones did.

## How a model picks words

A language model writes one [token](@guide:tokens) at a time. At each step it calculates a probability for many possible next tokens. After "The sky is", the word "blue" might be very likely, "clear" less likely, and "banana" extremely unlikely. The sampling settings control **how the model chooses from that list**.

If it always picks the single most likely token, answers are steady and repeatable. If it sometimes picks less likely tokens, answers become more varied and sometimes more surprising. That trade-off is the heart of temperature and top-p.

## Temperature

**Temperature** controls how adventurous the choice is.

- **Low temperature** (close to zero): the model sticks to the most likely tokens. Answers are consistent, focused and more repeatable, though not guaranteed to be identical every time.
- **Higher temperature**: the model spreads its choices more widely. Answers become more varied, creative and unpredictable, and also more likely to drift or make errors.

The valid range and default depend on the provider, so check the current documentation rather than assuming a scale.

| Task | Typical choice |
| --- | --- |
| Extracting data, classification, structured output | Low |
| Answering factual questions from supplied text | Low |
| Writing code you will test | Low to moderate |
| Everyday drafting and summaries | Default or moderate |
| Brainstorming names, slogans, story ideas | Higher |

Low temperature does **not** make a model truthful. It can confidently repeat the same wrong answer. For reliability, see [AI hallucinations explained](@guide:hallucination).

## Top-p (nucleus sampling)

**Top-p** is another way to limit choices. Instead of reshaping the probabilities, it keeps only the smallest group of most-likely tokens whose combined probability reaches a threshold, and ignores the rest. A lower top-p means a smaller, safer pool of candidates. A higher top-p allows more of the long tail.

Both temperature and top-p change randomness, so changing both at once makes results hard to reason about. A common piece of advice from providers, for example in the [OpenAI API reference](https://developers.openai.com/api/reference/resources/chat), is to **adjust one or the other, not both**. Check what your provider recommends.

## Max output tokens

**Max output tokens** sets the maximum length of the reply. It is a limit, not a target. Asking for 4,000 does not make the model write 4,000.

- Set it **high enough** for the full answer. If it is too low, the reply is cut off mid-sentence.
- Set it **sensibly** to control cost and delay, since you pay for output tokens and long answers take time.
- To get a *short* answer, say so in the prompt ("answer in three sentences"). Do not rely on the limit alone, because a limit cuts text instead of making it concise.
- Remember the [context window](@guide:context): your input plus the output must fit inside it.

## Stop sequences

A **stop sequence** is a piece of text that tells the model to stop as soon as it would produce it. Examples:

- Stop at `END` so the model does not keep chatting after a structured block.
- Stop at `\n\nUser:` in a role-play format so the model does not write the next user turn.
- Stop at a closing marker such as `</answer>` when you parse the output with code.

They are handy for tidy, parseable output. The stop sequence itself is usually not included in the result. Pick markers that will not appear naturally in the answer.

## A warning: not every model uses these knobs

This is where many tutorials are out of date. Providers and models differ:

- Some models **limit the range** of sampling settings or fix some values.
- Some models **ignore or reject** temperature or top-p entirely, especially newer ones, and an API may return an error if you send them.
- **Reasoning-type models**, which think through a problem before answering, often behave differently. They may expose controls for reasoning effort or a thinking budget instead, and the visible answer and the hidden thinking may both count toward limits.
- Names, defaults and ranges differ between providers.

**Always check the current documentation for the specific model you use.** Do not copy settings from a tutorial written for another model.

## How to experiment without getting lost

1. **Start with defaults.** They are chosen to work well for general use.
2. **Fix the prompt first.** Unclear instructions are a far bigger cause of bad answers than a wrong temperature. See [writing better prompts](@guide:prompts).
3. **Change one setting at a time.** If you alter temperature, top-p and max tokens together, you will never know which did what.
4. **Use the same test inputs** each time, ideally ten or more, and compare outputs side by side.
5. **Run each case several times** when testing a higher temperature, because a single sample can mislead you.
6. **Write down what worked** for each task so you can reuse it.

## Quick decision guide

- Need consistent and precise output? Lower the randomness.
- Need fresh ideas or variety? Raise it a little and generate several options.
- Answers getting cut off? Raise max output tokens or ask for a shorter format.
- Model rambles past the format you want? Use clear instructions and, if supported, a stop sequence.
- Settings seem to have no effect or return errors? That model may not support them. Read the docs.

## Go deeper

**The math in one line.** The model gives each candidate token a score (a logit, z). Temperature T divides the scores before they are turned into probabilities: p = exp(z/T) / sum(exp(z/T)). Here is a hand-computed example with three candidate tokens scoring 2, 1 and 0. The numbers are illustrative, not from a real model.

| T | Token A | Token B | Token C |
| --- | --- | --- | --- |
| 0.5 | 0.867 | 0.117 | 0.016 |
| 1.0 | 0.665 | 0.245 | 0.090 |
| 2.0 | 0.506 | 0.307 | 0.186 |

Lower T sharpens the gap, higher T flattens it. As T approaches zero the choice becomes "always the top token" (greedy decoding). Top-p works differently: at T = 1 and top-p = 0.9, A and B together reach 0.910, so the pool is {A, B}, re-scaled to about 0.73 and 0.27, and C can never be picked. This cut-off of the unreliable tail is the idea in [Holtzman et al., "The Curious Case of Neural Text Degeneration"](https://arxiv.org/abs/1904.09751).

**What providers document.** The [OpenAI API reference](https://developers.openai.com/api/reference/resources/chat) lists temperature from 0 to 2 (default 1) and top_p from 0 to 1 (default 1), and recommends altering temperature or top_p but not both. The [Anthropic Messages API reference](https://platform.claude.com/docs/en/api/messages) says `max_tokens` is an absolute maximum and the model may stop earlier, and that a matched stop sequence is reported through `stop_reason`. Ranges and support differ per model, so check current docs.

**Pitfalls**
- Judging a high temperature from one sample. Run each prompt 5 to 10 times.
- Setting max tokens so low that JSON is cut off and your parser fails.
- A stop sequence that also appears in normal answers, which truncates them silently.
- Sending sampling parameters to a model that rejects them.
- Tuning knobs before fixing an ambiguous prompt.

**Ten-minute runbook**
1. Pick 5 inputs. Write the pass rule (valid JSON, correct label, and so on).
2. Run each input 5 times at the default. Count passes.
3. Change only temperature (or only top-p). Repeat. Compare pass counts and how many distinct answers you get.
4. Keep the setting that passes most often, and note the model name and date.

**When this advice does NOT apply:** chat apps that expose no sampling controls, reasoning models that fix or ignore these values, and any task where you need guaranteed correctness: sampling settings never replace validation or [fact checking](@guide:hallucination).

## Key takeaways

- Temperature and top-p control randomness in word choice. Lower means steadier, higher means more varied.
- Max output tokens is a ceiling, and it cuts text rather than shortening it. Ask for brevity in the prompt.
- Stop sequences end the output at a marker, useful for clean formats.
- Some models restrict or ignore sampling settings, and reasoning models work differently, so check the provider's documentation.
- Fix the prompt first, then change one thing at a time and test on the same inputs.

**Sources (checked 2026-12-02)**

- Holtzman et al., The Curious Case of Neural Text Degeneration: [https://arxiv.org/abs/1904.09751](https://arxiv.org/abs/1904.09751)
- OpenAI API reference, chat (temperature, top_p): [https://developers.openai.com/api/reference/resources/chat](https://developers.openai.com/api/reference/resources/chat)
- Anthropic Messages API reference (max_tokens, stop_sequences): [https://platform.claude.com/docs/en/api/messages](https://platform.claude.com/docs/en/api/messages)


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
