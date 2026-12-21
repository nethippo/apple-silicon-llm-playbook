[한국어](../ko/05-inference-tuning.md) · [Contents](../../README.md) · [Previous](04-measure-baseline.md) · [Next](06-context-and-cache.md)

# 05 · Tune Inference and Choose a Decoding Strategy

**Does a model name ending in `-mtp` mean MTP is running?** Not necessarily. We used `dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp` as the answer model.[13] For comparison, we paired those same weights with a separate drafter, `RadixArk/Qwen4-35B-A3B-Dflash2`.[14]

## Look past the preset

1. **Write down your starting point.** We used the oMLX 0.11.0 backend and 4-bit MLX weights. Treat a change of quantization or template as a separate experiment. If memory is tight, start with fewer slots and a modest context. You’ll need room for cache and workspace beyond the file size.
2. **Check the actual load options.** Compare the saved preset with what the server reports at runtime. Shared verification code can log MTP even with an external drafter. Look for the draft model’s ID as well.
3. **Try one method at a time.** On an idle test machine, check compatibility before alternating built-in MTP and external DFlash2. If support is unclear, leave your settings alone. Our diagram shows DFlash2 block 4 with built-in MTP off.

![Engine generation medians](../../assets/en/decoding.svg)

## So which was faster?

The [decode rows](../../data/runs.csv) give us 16 pairs with matching input and output counts. Each condition produced 2,845 tokens. The median per-request engine rate was **151.75 tok/s** for MTP and **146.00 tok/s** for DFlash2. That’s 3.79% lower for DFlash2. We didn’t give longer replies extra weight or pool concurrent requests.

Two caveats matter here. We could verify cache restoration for DFlash2 but not for MTP. And in 11 pairs, both sides reached the 192-token cap before a single word of visible text appeared. A higher rate doesn’t mean you got to read the answer sooner.

Even the 196.61 tok/s native peak in a [separate cache run](06-context-and-cache.md) was a single observation. We didn’t reach the single-stream goal of 400 tok/s.

## Why we rolled back a faster setting

In a separate Swift-family experiment, reducing active experts from 16 to 8 sped up short runs. But 3 out of 5 trials ended without visible text at the same output budget. With 12 experts the worker exited during warmup. We don’t have a rate or a confirmed cause for that condition.

That’s a separate case outside the CSV, not advice to override the 8 experts per token in this MLX setup. If your answers lose their format or the worker starts failing, go back to the last configuration that worked.

## Sources

[13] https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

[14] https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

---

[한국어](../ko/05-inference-tuning.md) · [Contents](../../README.md) · [Previous](04-measure-baseline.md) · [Next](06-context-and-cache.md)
