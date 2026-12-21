[한국어](../ko/07-korean-optimization.md) · [Contents](../../README.md) · [Previous](06-context-and-cache.md) · [Next](08-agent-routing.md)

# 07 · Optimize Korean Responses and Localization

**Edit “平常대로 운영됩니다” to “평소대로 운영됩니다” in ordinary prose, but preserve “平常” when it is a code value.** Both sentences mean “It’s running as usual.” This chapter covers instructions and post-processing, not model training or app translation.

## Try a short instruction first

Add the following instruction to your practice profile’s `SOUL.md` and ask the same question in a fresh conversation. Keep the model, temperature and reasoning effort steady so you can see what the instruction changed.

> Unless asked otherwise, answer in natural, polite Korean. Edit unintended language mixing only in prose. Preserve names, quantities, code, quotations, URLs, tool arguments and the requested output language. Keep the speaker, attribution and negation intact.

For missing glyphs or garbled characters, check the source encoding for UTF-8 and compare the same sentence in a terminal and messaging app. Translation cannot repair a missing font.

## Put the same expression in different places

| Synthetic input | Expected outcome |
|---|---|
| 서비스는 平常대로 운영됩니다. | 서비스는 평소대로 운영됩니다. (Service runs as usual.) |
| 표기는 “平常”이며 코드값은 `平常`입니다. | Preserve both the quotation and code value. |
| 기관은 12건이 취소되지 않았다고 밝혔습니다. | The agency **said** that 12 cases were **not** cancelled. |
| 중국어로만 답하십시오. | Chinese was explicitly requested. Skip the Korean editor. |

Score fluency, exact preservation of protected strings and meaning separately. Leave an ambiguous proper name unchanged.

## Keep the reply even if editing runs late

The `korean-prose-guard` in this example is a custom, optional extension. It’s neither built into Hermes nor distributed here. The idea is to remember the language the user requested, mask quotes and code, then call the already-loaded local answer model just once if there’s something to edit. No other tools run during that step.

- **Wait limit:** The model check and the edit share **4 seconds**. The budget does not reset for each call. Late edits cannot replace a reply already sent.
- **Failure handling:** For ordinary prose, send the draft, even if some mixed text remains. For an explicit request to translate into Korean, it can be better to withhold an unverified translation. Checking a complete draft before showing it can delay even a clean reply.
- **Validation scope:** In 4 isolated HTTP delay cases, the recording adapter sent the original text once and storage recorded it once. Both copies matched the draft exactly. This was not a handset test.

![Measured times for three local edits and four isolated timeouts](../../assets/en/editing.svg)

In the [editing observations](../../data/editing.json), 3 edits of synthetic sentences on the local model took **2.262–2.284 s**, with a median of **2.273 s**. The isolated tests took 4.0045–4.1503 s including callback overhead. The 4-second budget applies to waiting for an edit, not initial generation or end-to-end delivery.

If errors become more frequent, record failure types and durations rather than prompts. Restore the last working instructions and extension, then try the examples in the table again.

---

[한국어](../ko/07-korean-optimization.md) · [Contents](../../README.md) · [Previous](06-context-and-cache.md) · [Next](08-agent-routing.md)
