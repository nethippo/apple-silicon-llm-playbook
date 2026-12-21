[한국어](README.ko.md) · **English**

# Apple Silicon Local LLM Playbook

You don’t need every model in the diagram to get started. We’ll get one model answering on your Mac, then connect it to Hermes. Already running a model? Pick the problem you’re seeing below.

**What happens when you ask a second question about the same document?** On our Mac, the engine reused 4,096 of 5,636 input tokens. Median completion fell **from 3.375 s to 1.208 s**. That’s just two pairs under one cache policy. [See how we measured it.](docs/en/06-context-and-cache.md)

## Where would you like to start?

- **New installation:** begin with [LM Studio and one model](docs/en/01-install-stack.md). You can leave Telegram for later.
- **Already running:** distinguish [first token from visible prose](docs/en/04-measure-baseline.md), then [compare decoding strategies](docs/en/05-inference-tuning.md).
- **Awkward Korean or missing replies:** start with [Korean quality and original-response fallback](docs/en/07-korean-optimization.md).

## Follow a question through the stack

[![Shared local routes, a separate model and an optional cloud route](assets/en/local-stack.svg)](assets/en/local-stack.png)

[Vector diagram](assets/en/local-stack.svg) · [High-resolution transparent PNG](assets/en/local-stack.png) · [한국어 도면](assets/ko/local-stack.svg)

Here’s one setup on a Mac Studio M4 Max with 64 GiB of unified memory. Follow the solid lines first: they show where your answer comes from. Dots mark optional advice, and grey dashes show a model that isn’t loaded. If your data needs to stay on your Mac, leave cloud services and external messaging disconnected.

## Contents

- **01** · [Install the Local LLM Stack on a Mac](docs/en/01-install-stack.md)
- **02** · [Install and Configure Hermes Agent](docs/en/02-configure-hermes.md)
- **03** · [Connect Profiles to Language Models](docs/en/03-profiles-and-models.md)
- **04** · [Measure a Baseline Before Tuning](docs/en/04-measure-baseline.md)
- **05** · [Tune Inference and Choose a Decoding Strategy](docs/en/05-inference-tuning.md)
- **06** · [Optimize Long Context and Prefix Reuse](docs/en/06-context-and-cache.md)
- **07** · [Optimize Korean Responses and Localization](docs/en/07-korean-optimization.md)
- **08** · [Optimize Agent Routing and Response Delivery](docs/en/08-agent-routing.md)
- **09** · [Reproduce Results and Troubleshoot](docs/en/09-reproduce-and-troubleshoot.md)
- [Glossary](docs/en/glossary.md)
- [Data dictionary](docs/en/data-dictionary.md)
- [Sources and scope](docs/en/sources.md)

## Verify without a model

Curious about the results before you download a model? Run these commands from the repository root with Python 3.9 or later. They check 71 synthetic observations, the charts and both guides without a network connection or an API key.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py' -v
python3 -B scripts/reproduce.py --check
python3 -B scripts/check_docs.py --check
```

[Recipes](data/cases.json) · [CSV](data/runs.csv) · [Summary](data/summary.json)

These results come from one Mac. We’ve left out model weights, production plugins and chat logs. We haven’t tested a fresh installation on another Mac.
