[한국어](../ko/09-reproduce-and-troubleshoot.md) · [Contents](../../README.md) · [Previous](08-agent-routing.md) · [Next](glossary.md)

# 09 · Reproduce Results and Troubleshoot

**Recompute the published results without a model.** Run these commands from the repository root with Python 3.9 or later. Only the standard library is required. The checks need no network connection or API key.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
python3 -B scripts/reproduce.py --check
python3 -B scripts/check_docs.py --check
```

The first command tests the checks against invalid data and documents. The second recomputes the [summary](../../data/summary.json) and bilingual charts from 71 [CSV rows](../../data/runs.csv) and the [separate editing data](../../data/editing.json). The last checks paired documents, links, commands and key figures. Inspect the changed files before adjusting any numbers.

## Troubleshooting by symptom

| Symptom | Check first | Safe next step |
|---|---|---|
| Connection refused | Server state, host, port | Check for an existing service before starting one |
| 401 | Profile key reference and server authentication | Provision only that profile |
| Wrong model | Installed catalog, loaded ID, session override | Stop if the intended instance is absent |
| Slow first response | Input length and restoration | Match lengths; compare fresh and repeated inputs |
| High rate, no text | Output cap, reasoning and visible content | Retest on a task that can finish |
| Korean reply withheld | Ordinary editing versus translation, extra call latency | Verify original delivery for ordinary replies and track translation failures separately |

## Rerunning the experiment on another Mac

These commands check existing numbers. They don’t send new requests to a model. For a fresh run, follow the [measurement steps](04-measure-baseline.md) and [case recipes](../../data/cases.json). Save your results separately. If your prompt wording, model, runtime, cache state, temperature, cap or rules for counting failures differ, label it as a different experiment. Stop testing and restore your settings if the worker stalls, swap climbs sharply or someone else needs the machine.

---

[한국어](../ko/09-reproduce-and-troubleshoot.md) · [Contents](../../README.md) · [Previous](08-agent-routing.md) · [Next](glossary.md)
