[한국어](../ko/01-install-stack.md) · [Contents](../../README.md) · [Next](02-configure-hermes.md)

# 01 · Install the Local LLM Stack on a Mac

**Let’s get your model to say `READY`.** We’ll go straight to LM Studio so you have a working example to compare against when you add Hermes. You won’t need a gateway, a decision model or a cloud account yet.

## Start with just one model

1. Check the chip, available unified memory and storage. Install LM Studio for Apple Silicon from the [official download page](https://lmstudio.ai/download) and open the app.[10] If the bundled CLI is missing, follow the app’s CLI setup instructions and open a new terminal.[5]
2. Search for a **chat** model that fits your Mac. Check its card and terms before downloading. You don’t need the 35B model in this guide. Start without a drafter, pick a runtime that matches the format and keep the context modest.
3. Load the model from the picker in the chat view. Compare the two lists below. If your model shows up in `ls` but not `ps`, it’s on disk but not in memory yet.[5]

```sh
lms --help
lms ls --json
lms ps --json
lms server status
```

## Serve and test

Check the server in the Developer view.[6] Enable authentication in Server Settings and create a token with just the permissions you need.[11] Already running a server? Skip the next command. Otherwise, if the port is free, this starts a server accessible only from your Mac.[12]

```sh
lms server start --bind 127.0.0.1 --port 1234
```

Save this as `check_local.py`, then run `python3 check_local.py` in a terminal. It’s normal for nothing to appear as you type your token. Keep it out of your source and shell history. Pick the exact ID in the loaded list[9] to send one chat request.[7] Leave the model loaded until the test finishes.

```python
from getpass import getpass
import http.client, json

key = getpass("Local API token: ")
headers = {"Content-Type": "application/json"}
if key:
    headers["Authorization"] = "Bearer " + key


def send(method, path, payload=None):
    client = http.client.HTTPConnection("127.0.0.1", 1234, timeout=60)
    try:
        body = json.dumps(payload).encode() if payload is not None else None
        client.request(method, path, body, headers)
        response = client.getresponse()
        if response.status != 200:
            raise SystemExit(f"HTTP {response.status}")
        return json.loads(response.read())
    finally:
        client.close()


models = send("GET", "/api/v1/models")["models"]
ids = [i["id"] for m in models if m["type"] == "llm" for i in m["loaded_instances"]]
print("Loaded chat IDs:", ids)
chosen = input("Exact ID: ").strip()
if not chosen or ids.count(chosen) != 1:
    raise SystemExit("Select one loaded chat model")
reply = send("POST", "/v1/chat/completions", {
    "model": chosen, "stream": False, "max_tokens": 512,
    "messages": [{"role": "user", "content": "Reply with the single word READY."}]
})
choice = next(iter(reply["choices"]))
print("ID matches:", reply.get("model") == chosen)
print("Stop reason:", choice["finish_reason"])
print("Expected answer:", (choice["message"].get("content") or "").strip() == "READY")
```

**Did it work?** The example prints checks rather than the reply. Look for `True` on both the ID and the expected `READY` answer, with `stop` as the finish reason. A 401 points to authentication. An empty list means it’s worth checking what’s loaded. If you see `length`, check the output budget before troubleshooting the connection. Undo only what you changed here and leave shared workers alone.

## Sources

[5] https://lmstudio.ai/docs/cli

[6] https://lmstudio.ai/docs/developer/core/server

[7] https://lmstudio.ai/docs/developer/openai-compat/chat-completions

[9] https://lmstudio.ai/docs/developer/rest/list

[10] https://lmstudio.ai/download

[11] https://lmstudio.ai/docs/developer/core/authentication

[12] https://lmstudio.ai/docs/cli/serve/server-start

---

[한국어](../ko/01-install-stack.md) · [Contents](../../README.md) · [Next](02-configure-hermes.md)
