[한국어](../ko/sources.md) · [Contents](../../README.md) · [Previous](data-dictionary.md)

# Sources and scope

Use the official guides for product settings and the experiment files for results measured on this Mac. The references below distinguish product documentation from local observations.

## Evidence types

- **Hermes**: installation[1], profiles[2], configuration[3].
- **Messaging**: optional Telegram setup[4].
- **LM Studio**: CLI[5], local server[6], chat[7].
- **API and app**: decisions[8], model catalog[9], download[10].
- **Access control**: authentication[11], loopback binding[12].
- **Model cards**: answer weights[13], drafter[14], decision model[15]. Check the terms before downloading. We didn’t use other machines’ model-card numbers as measurements for this Mac, and we don’t redistribute weights or vendor code.
- **Local observations**: one Mac Studio as of 2026-12-21. See the [synthetic rows](../../data/runs.csv), [editing observations](../../data/editing.json), [recomputed metrics](../../data/summary.json) and [routing diagram](../../assets/en/local-stack.svg). Operational profile names and raw logs are excluded. The earlier Swift trials are summarized separately.

## Verification scope and limitations

We compared read-only status commands, installed CLI help, official documentation and previous tests. We didn’t reinstall on a fresh Mac or send a message to your bot. This isn’t a replay with every weight revision and launch option pinned. The offline commands check the archived aggregates. Check terms and costs separately for cloud and messaging services.

We checked the links below on 2026-12-21. If a command looks different, compare the docs with the help for your installed version.

## Sources

[1] https://hermesagent.com/docs/getting-started/installation

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[4] https://hermesagent.com/docs/user-guide/messaging/telegram

[5] https://lmstudio.ai/docs/cli

[6] https://lmstudio.ai/docs/developer/core/server

[7] https://lmstudio.ai/docs/developer/openai-compat/chat-completions

[8] https://lmstudio.ai/docs/developer/jev-compat/systemone

[9] https://lmstudio.ai/docs/developer/rest/list

[10] https://lmstudio.ai/download

[11] https://lmstudio.ai/docs/developer/core/authentication

[12] https://lmstudio.ai/docs/cli/serve/server-start

[13] https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

[14] https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

[15] https://huggingface.co/ggml-org/Kev-4B-GGUF

---

[한국어](../ko/sources.md) · [Contents](../../README.md) · [Previous](data-dictionary.md)
