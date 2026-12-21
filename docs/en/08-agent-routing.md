[한국어](../ko/08-agent-routing.md) · [Contents](../../README.md) · [Previous](07-korean-optimization.md) · [Next](09-reproduce-and-troubleshoot.md)

# 08 · Optimize Agent Routing and Response Delivery

**A simple uppercase conversion can take less time than a separate classification call.** This step is optional. Include classification latency when evaluating its benefit.

In this setup `kev-4b` handles decisions on llama.cpp.[15] LM Studio’s `POST /v1/systemone` expects the ID of a loaded decision model, not a chat model.[8]

## Separate responsibilities for decisions and answers

1. Check which answer model Hermes selected for this turn and whether you set any options manually. A session or one-turn choice may take precedence over a profile setting.
2. Our custom `jev-router` extension asks about intent or reasoning for eligible requests only. Here’s a synthetic request to illustrate the idea. Leave credentials and real conversations out of it.

```json
{
  "model": "kev-4b",
  "state": "peach를 대문자로 변환합니다.",
  "questions": {
    "route": {
      "type": "choice",
      "instructions": "Decide whether a literal rewrite is sufficient.",
      "criteria": {"literal": "Verbatim transformation only", "other": "Requires judgment or calculation"}
    }
  }
}
```

3. Verify the response model ID and `answers.route.choice`. Treat that label as advice, never permission to run a tool. Keep existing settings if the decision fails or the task is ambiguous. Leave manual settings and tool follow-ups alone too.
4. Check that disabling reasoning is supported and actually took effect. We couldn’t establish that on this oMLX setup, so we left the settings alone. The classifier never replaces the answer model.

## Measure each stage

Try `peach를 대문자로 변환합니다.` (uppercase conversion) and `25와 17의 합을 계산합니다.` (addition). For each turn, mark the start and end of classification, dispatch and completion of the main request, the end of editing and final delivery. Skipping a call because the classifier failed isn’t a speedup. You can check a proposed tool’s name and arguments without executing it.

![Local and cloud response routes](../../assets/en/local-stack.svg)

Follow the solid lines to see where answers come from. Dots show optional advice. If your data needs to stay on this Mac, skip cloud delegation and external messaging. If adding the decision step makes things slower, leave it out and time the same questions again.

## Sources

[8] https://lmstudio.ai/docs/developer/jev-compat/systemone

[15] https://huggingface.co/ggml-org/Kev-4B-GGUF

---

[한국어](../ko/08-agent-routing.md) · [Contents](../../README.md) · [Previous](07-korean-optimization.md) · [Next](09-reproduce-and-troubleshoot.md)
