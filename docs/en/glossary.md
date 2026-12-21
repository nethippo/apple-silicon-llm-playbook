[한국어](../ko/glossary.md) · [Contents](../../README.md) · [Previous](09-reproduce-and-troubleshoot.md) · [Next](data-dictionary.md)

# Glossary

New to a term? Look it up here and head back to the chapter you were reading. Pay particular attention to the first token and the first visible words. Both are measured in seconds, but they mark different moments.

| Term | Meaning in this guide |
|---|---|
| Prefill | Processing the part of the input that has not already been reused |
| Decode | Generating subsequent tokens. Engine rates may count reasoning tokens |
| TTFT | Time to first token event with content, not necessarily readable prose |
| First visible text | First prose received at the API, not arrival on a device |
| Prefix reuse | Reusing computation for an identical initial sequence |
| KV cache | Stored attention keys and values, not a saved final answer |
| Drafter | Proposes candidate tokens for verification; it does not own the final answer |
| MTP / DFlash2 | Built-in multi-token prediction versus a separate drafting method in this experiment |
| MoE | Mixture of experts; distinguish active experts per token from the total |
| Original-response fallback | Keep ordinary unedited prose on editing failure instead of generating an error notice |
| Unloaded | Installed or selected, but no active instance at observation time |

See the [measurement example](04-measure-baseline.md) or use the [data dictionary](data-dictionary.md) to interpret blank fields.

---

[한국어](../ko/glossary.md) · [Contents](../../README.md) · [Previous](09-reproduce-and-troubleshoot.md) · [Next](data-dictionary.md)
