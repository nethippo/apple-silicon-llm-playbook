[한국어](../ko/03-profiles-and-models.md) · [Contents](../../README.md) · [Previous](02-configure-hermes.md) · [Next](04-measure-baseline.md)

# 03 · Connect Profiles to Language Models

**Two profiles can share one model instance.** Separate instructions and conversation histories do not require a second copy of the model. Use a separate connection for a different model or server.

## Share one model across two profiles

Leave `labchat` from the [previous chapter](02-configure-hermes.md) alone. We’ll call the new one `labwork`. Pick another name if that one is in use. A second profile gives you separate instructions and sessions.[2]

```sh
hermes profile list
lms ps --json
hermes profile create labwork --no-credentials --no-alias
hermes -p labwork config path
hermes -p labwork model
```

1. Check that the two configuration paths differ. Use `SOUL.md` for the role and `config.yaml` for the model connection. Back up existing settings somewhere private first.[3]
2. Choose the same LM Studio server and chat model for both profiles. Compare just the `model` block in the [shared example](../../examples/shared-local.example.yaml). Set `provider` to `lmstudio`, end `base_url` at `/v1` and set `default` to the running model ID. Replace the placeholder with the exact loaded ID. Don’t overwrite your entire configuration with the example.
3. `${LM_API_KEY}` is a reference, not the key itself. Check that each profile has its own authorized credential. Don’t copy another profile’s files. To see the roles differ, add “Use one sentence unless asked otherwise” to just one profile.

```sh
hermes -p labchat chat --oneshot -q 'Reply with the single word READY.'
hermes -p labwork chat --oneshot -q 'Reply with the single word READY.'
lms ps --json
```

**Verification criteria** Confirm that both requests reached the same answer model ID and no extra instance appeared in the running list.[9] Two identical `READY` replies don’t prove session isolation. Put a fictional marker in just one conversation and inspect the other profile’s fresh session history for it. A profile isn’t a separate operating system account.

## Connecting a separate model

If the same server already has both models loaded, keep the URL and change only the target ID. For a second server, see the [separate example](../../examples/separate-local.example.yaml). This exercise is **optional**.

```sh
hermes profile create labalt --no-credentials --no-alias
hermes -p labalt config path
hermes -p labalt model
```

The `custom` provider and `http://127.0.0.1:1235/v1` are examples. These commands don’t start a server. Only if you have a second one, adjust the port in the [direct check](01-install-stack.md) and confirm its loaded catalog and response ID. Use `${LAB_SECOND_API_KEY}` only for that server.

## If something looks off

- If the wrong model responds, start a new conversation and check for a session override made with `/model`. The last model loaded is not necessarily the selected one.
- For a 401, check the selected profile’s key reference and target server. If the model isn’t loaded, pause and check available memory.
- For local-only work, avoid automatic cloud fallback. If you want a cloud route, decide what data may leave and what it can cost, then test with synthetic text in a separate profile. To undo the changes, restore only the practice profile’s backup.

## Sources

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[9] https://lmstudio.ai/docs/developer/rest/list

---

[한국어](../ko/03-profiles-and-models.md) · [Contents](../../README.md) · [Previous](02-configure-hermes.md) · [Next](04-measure-baseline.md)
