[한국어](../ko/02-configure-hermes.md) · [Contents](../../README.md) · [Previous](01-install-stack.md) · [Next](03-profiles-and-models.md)

# 02 · Install and Configure Hermes Agent

Got a short answer from LM Studio? Now let’s **ask the same model through Hermes**. You don’t need a bot or a second model yet. Start with a working [direct request](01-install-stack.md). It gives you a useful comparison if something goes wrong.

## 1. Check the installation in a new terminal

Choose the Mac app or the CLI in the [official installation guide](https://hermesagent.com/docs/getting-started/installation).[1] If you prefer a terminal, look for **Without Hermes Desktop**. Review the installer and its source before running it. Already have Hermes? Skip the reinstall and try these checks.

```sh
hermes --version
hermes doctor
hermes profile list
hermes profile create --help
```

These examples use the CLI from Hermes Agent v1.0.3. If your shell can’t find `hermes`, reopen the terminal and check the installer’s path instructions. If diagnostics mention a missing cloud key, check whether you actually plan to use that service.

## 2. Give yourself a practice profile

`labchat` is a made-up name. If it’s already taken, don’t run the first command as written. Pick a fresh name and use it throughout. Profiles let you keep settings and sessions apart.[2]

```sh
hermes profile create labchat --no-credentials --no-alias
hermes -p labchat config path
hermes -p labchat model
```

- `--no-credentials` skips copying keys, logins and the model from the launching profile. `--no-alias` skips creating a separate launcher. Neither flag guarantees isolation from shared logins for other providers.
- In the picker, choose **LM Studio**. A typical server base URL is `http://127.0.0.1:1234/v1`. Don’t append the chat path. Select the **loaded ID** you verified in the previous chapter.
- If authentication is on, use the profile’s secure prompt or set `LM_API_KEY` in the `.env` beside its configuration. Keep a reference rather than the value in `config.yaml`.[3] Keep keys out of chat and Git.

## 3. Ask the same question again

```sh
hermes -p labchat chat --oneshot -q 'Reply with the single word READY.'
```

Seeing `READY` is a good start. That word alone can’t tell you which model answered, though. Check the **model ID and stop reason** for this request in LM Studio. Before using private input, review auxiliary models, fallback routes and tool permissions. If you selected the wrong model, reopen the picker for this profile and restore the previous selection.

## Optional: take the conversation to Telegram

Happy with the CLI? You can stop here. For Telegram, create a dedicated bot and use the wizard to set its token and allowed users.[4] Messages leave your device, so try an innocuous sentence first.

```sh
hermes -p labchat gateway setup
hermes -p labchat gateway status
```

The second command only reports status. If no gateway is running, you can use `hermes -p labchat gateway run` in the foreground in a dedicated test environment. Don’t launch another gateway for a bot that’s already served. To undo this step, remove only the connection you just added.

## Sources

[1] https://hermesagent.com/docs/getting-started/installation

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[4] https://hermesagent.com/docs/user-guide/messaging/telegram

---

[한국어](../ko/02-configure-hermes.md) · [Contents](../../README.md) · [Previous](01-install-stack.md) · [Next](03-profiles-and-models.md)
