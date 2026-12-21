[한국어](../ko/07-korean-optimization.md) · [Contents](../../README.md) · [Previous](06-context-and-cache.md) · [Next](08-agent-routing.md)

# 07 · Optimize Korean Responses and Localization

**You probably want to change “平常대로 운영됩니다” to “평소대로 운영됩니다” in a sentence. But what if “平常” is a code value?** Both sentences mean “It’s running as usual.” The trick is knowing what you can safely change. We’ll work on replies here, not retrain the model or translate the app’s menus.

## Try a short instruction first

Add the following instruction to your practice profile’s `SOUL.md` and ask the same question in a fresh conversation. Keep the model, temperature and reasoning effort steady so you can see what the instruction changed.

> Unless asked otherwise, answer in natural, polite Korean. Edit unintended language mixing only in prose. Preserve names, quantities, code, quotations, URLs, tool arguments and the requested output language. Keep the speaker, attribution and negation intact.

Seeing boxes or garbled characters? Check that the source uses UTF-8, then compare the same sentence in the terminal and your messaging app. An editor won’t fix a missing font.

## Put the same expression in different places

| Synthetic input | Expected outcome |
|---|---|
| 서비스는 平常대로 운영됩니다. | 서비스는 평소대로 운영됩니다. (Service runs as usual.) |
| 표기는 “平常”이며 코드값은 `平常`입니다. | Preserve both the quotation and code value. |
| 기관은 12건이 취소되지 않았다고 밝혔다. | The agency **said** that 12 cases were **not** cancelled. |
| 중국어로만 답해 주세요. | Chinese was explicitly requested. Skip the Korean editor. |

Ask three separate questions: Does it sound natural? Did protected strings stay intact? Is the meaning still right? If you can’t tell whether a word is a name, it’s safer to leave it alone.

## Keep the reply even if editing runs late

The `korean-prose-guard` in this example is a custom, optional extension. It’s neither built into Hermes nor distributed here. The idea is to remember the language the user requested, mask quotes and code, then call the already-loaded local answer model just once if there’s something to edit. No other tools run during that step.

- **How long do we wait?** The model check and the edit share **4 seconds**. Each call doesn’t get a new budget, and a late edit can’t replace a reply we’ve already sent.
- **What if the edit fails?** For ordinary prose, send the draft, even if some mixed text remains. For an explicit request to translate into Korean, it can be better to withhold an unverified translation. Checking a complete draft before showing it can delay even a clean reply.
- **What did we check?** In 4 isolated HTTP delay tests, the recording adapter and storage both got exactly the original text. That’s not a handset test. Separately, 3 edits on synthetic sentences took 2.273 s, 2.284 s and 2.262 s on the local model. The 2.273 s median isn’t a promise for longer passages.

If errors become more frequent, record failure types and durations rather than prompts. Restore the last working instructions and extension, then try the examples in the table again.

---

[한국어](../ko/07-korean-optimization.md) · [Contents](../../README.md) · [Previous](06-context-and-cache.md) · [Next](08-agent-routing.md)
