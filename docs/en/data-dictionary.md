[한국어](../ko/data-dictionary.md) · [Contents](../../README.md) · [Previous](glossary.md) · [Next](sources.md)

# Data dictionary

Open [runs.csv](../../data/runs.csv) and you’ll find 71 synthetic observations. A case can appear several times, so use `suite + case_id + condition` to find a single row. We’ve left out real conversations, timestamps, session IDs and generated replies.

- `decode`: 16 pairs, or 32 rows, comparing built-in `mtp` with external `dflash`. Restoration for MTP is unknown, so those cells are blank. We excluded warmups and a diagnostic that ran only on one side.
- `control`: 8 `fresh` cache misses on the earlier DFlash2 setup. Compare these with first short and long-input requests in `ram`. Cases with the same name in `decode` use different experiment numbers at the start of the prompt.
- `ram`: 31 rows after warmup. `first` means first use, `again` an exact repeat and `changed` a different final question. We only timed the `follow` cases.

| Field | Meaning |
|---|---|
| `suite` | Experiment family |
| `case_id` | Synthetic case. Combine with `suite` and `condition` |
| `condition` | Decoding method or reuse stage |
| `api` | `native` native stream, `compat` compatible stream, `quality` nonstreaming compatible call |
| `temperature` | Requested sampling temperature |
| `input_tokens` | Input count after templating |
| `cached_tokens` | Restored count. Blank means unknown; 0 means no restoration |
| `output_tokens` | Output count including reasoning |
| `cap` | Output budget in tokens |
| `finish` | `length` cap, `stop` normal stop, `tool_calls` unexecuted proposal |
| `first_s` | Seconds to first content event; blank for nonstreaming |
| `visible_s` | Seconds to visible prose; blank if absent or nonstreaming |
| `wall_s` | Seconds to local API completion |
| `engine_tps` | Worker-reported generation rate, tok/s |
| `native_tps` | Native API rate in tok/s; blank otherwise |
| `quality_ok` | 1 means a rule-based pass; blank means unscored |

We sent `native` requests to `/api/v1/chat` and the others to `/v1/chat/completions`. The [case file](../../data/cases.json) shows how to build the inputs. `neg` checks wording, `call` checks arguments and `long` checks a retrieved code. They’re not a general language exam. Editing delays and the earlier MoE experiments were separate, so you won’t find them in this CSV.

---

[한국어](../ko/data-dictionary.md) · [Contents](../../README.md) · [Previous](glossary.md) · [Next](sources.md)
