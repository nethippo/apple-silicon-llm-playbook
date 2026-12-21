[한국어](../ko/06-context-and-cache.md) · [Contents](../../README.md) · [Previous](05-inference-tuning.md) · [Next](07-korean-optimization.md)

# 06 · Optimize Long Context and Prefix Reuse

**Prefix reuse can reduce the time spent rereading a document.** To distinguish this effect from faster decoding, we held the document prefix constant and changed only the final request.

We set the memory limit for Hot Cache Only to 4 GiB. That doesn’t mean it always uses 4 GiB, or that it’s the best size for your Mac.

![First and follow-up completion within one configuration](../../assets/en/cache-latency.svg)

## Changing only the final request

1. Use the `follow` recipe in the [case file](../../data/cases.json) with different document numbers. Change only the item letter in the final instruction. Request A then B for the first document, and B then A for the second.
2. Check how many tokens the server restored. Both follow-ups reused 4,096 of 5,636 tokens, leaving 1,540 to process. If you don’t have a count, mark it unknown even if the answer felt faster.
3. Here are the times in seconds from request to completion. We didn’t score answer correctness for this test.

| Document | First | Follow-up |
|---|---:|---:|
| `follow0` | 3.37870 | 1.20515 |
| `follow1` | 3.37162 | 1.20998 |
| Median | **3.375** | **1.208** |

Using unrounded medians, the wait fell by **64.2%**. Both requests used the same cache policy. This comparison does not measure the effect of moving from SSD to RAM.

## Repeating the exact same input

![Median time to first token for initial and repeated requests at 72 and 2,205 input tokens](../../assets/en/first-token.svg)

For 3 pairs of identical 2,205-token inputs, median time to first token fell **from 1.2410 s to 0.0735 s**. For 5 pairs of 72-token inputs, it fell **from 0.1730 s to 0.0667 s**. Both groups hit the 192-token cap. First-token latency is not the time to a complete, readable reply.

## Comparing cache policies

For 2 Korean questions that hit the cache in both setups, median completion was 1.815 s with the prior DFlash2 setup and 1.799 s with memory-only caching. Among cache misses, the native median generation rate changed by +2.08% on 5 short cases and −2.56% on 3 longer ones. The direction flipped with input length.

An easy first step is to put stable instructions and material up front and the changing question at the end. Keep message roles in order, preserve needed context and keep users’ caches separate. If memory pressure rises or entries keep getting evicted, go back to your previous settings. There’s no need to flush a shared cache for a test.

---

[한국어](../ko/06-context-and-cache.md) · [Contents](../../README.md) · [Previous](05-inference-tuning.md) · [Next](07-korean-optimization.md)
