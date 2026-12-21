[한국어](../ko/04-measure-baseline.md) · [Contents](../../README.md) · [Previous](03-profiles-and-models.md) · [Next](05-inference-tuning.md)

# 04 · Measure a Baseline Before Tuning

If the screen stays blank after a long report, measure **time to visible text**. If the first line appears quickly but the answer cuts off, check the stop reason. Tokens per second alone cannot distinguish these cases.

## Mark five moments in one request

| Anchor | What to capture |
|---|---|
| `t0` | Monotonic clock just before the local API request |
| `t1` | First nonempty token event, including reasoning; ignore connection and empty events |
| `tv` | First visible prose, or missing if no prose appeared |
| `tn` | Last output event; read token counts from usage |
| `te` | End of stream or complete nonstreaming response |

Use `TTFT = t1 − t0` for the first token, `tv − t0` for the first readable words and `te − t0` for completion. If the first event is reasoning, the model may be producing tokens while your screen is still blank.

Estimate the client-side rate with `(output_tokens − 1) / (tn − t1)` for at least 2 tokens and positive elapsed time. One chunk can hold several tokens. The CSV lists the server rate separately and does not include `tn`.

## From first token to readable Korean text

![Median time to the first token, first visible text and completion for two Korean request pairs](../../assets/en/visible-text.svg)

For repeated Korean requests, the first token arrived at **0.0635 s** and the first visible text at **0.8808 s**. Both are medians measured from request start. The first token did not signal that the answer was readable. Both tasks finished normally. The times exclude Telegram delivery and editing.

## Compare settings on your Mac

1. Check the model, engine, context, slots and queue with `lms ps --json`. If someone else is using the machine for inference, wait for a quiet window. Note starting memory pressure and swap.
2. Set warmups aside. Change just one factor among input, output cap, temperature, API, template and reasoning options. Alternate the order for the same tasks. Keep different inputs in a separate experiment.
3. Start with short and long inputs from the [synthetic cases](../../data/cases.json). Then check for complete Korean answers, correct tool arguments and the right ledger code. You don’t need to run the proposed tool.
4. A failed attempt still counts. Note the stop reason and whether you saw text. If a setting changes a number, speaker or negation, or pushes memory pressure too high, go back to the previous one.

## Our baseline

We measured on a Mac Studio M4 Max with 16 CPU cores, 40 GPU cores and 64 GiB of unified memory. A 1,048,576-token context and 4 slots are **settings**, not proof of performance at maximum context or with 4 simultaneous users. We sent one request at a time and stopped the clock at the local API. Agent processing and messaging are separate waits.

You can [check the math](09-reproduce-and-troubleshoot.md) without a model using the [observations](../../data/runs.csv) and [data dictionary](data-dictionary.md).

---

[한국어](../ko/04-measure-baseline.md) · [Contents](../../README.md) · [Previous](03-profiles-and-models.md) · [Next](05-inference-tuning.md)
