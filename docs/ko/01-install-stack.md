[English](../en/01-install-stack.md) · [목차](../../README.ko.md) · [다음](02-configure-hermes.md)

# 01 · Mac에 로컬 LLM 스택 설치하기

**첫 목표는 모델이 `READY`라고 답하는지 확인하는 거예요.** 먼저 LM Studio에 직접 질문해 볼게요. 여기서 답이 오면 나중에 Hermes를 연결했을 때도 비교할 기준이 생겨요. 게이트웨이와 판단 모델, 클라우드 계정은 아직 필요 없어요.

## 모델 하나만 골라 볼까요?

1. 먼저 Mac의 칩과 사용 가능한 메모리, 저장 공간을 확인하세요. [공식 다운로드 페이지](https://lmstudio.ai/download)에서 Apple Silicon용 LM Studio를 설치하고 앱을 열어 주세요.[10] 터미널에서 CLI를 찾지 못한다면 앱의 CLI 안내를 확인한 뒤 새 터미널을 열어 보세요.[5]
2. 앱의 모델 검색 화면에서 메모리에 맞는 **대화용** 모델을 고르고, 모델 카드와 사용 조건을 확인한 뒤 내려받으세요. 이 가이드의 35B 모델을 꼭 쓸 필요는 없어요. 처음에는 초안 모델 없이, 가중치 형식에 맞는 런타임과 작은 문맥 크기로 시작해 보세요.
3. 채팅 화면의 모델 선택기에서 내려받은 모델을 로드하세요. 아래 명령으로 디스크와 메모리의 목록을 비교해 보세요. `ls`에만 보이고 `ps`에는 없다면 모델을 아직 메모리에 올리지 않은 거예요.[5]

```sh
lms --help
lms ls --json
lms ps --json
lms server status
```

## 서버와 첫 응답

Developer 화면에서 로컬 서버 상태를 확인하세요.[6] Server Settings에서 인증을 켜고 이 실습에 필요한 권한만 가진 토큰을 만드세요.[11] 서버가 이미 켜져 있다면 아래 명령은 건너뛰세요. 서버가 꺼져 있고 포트가 비어 있을 때만 이 Mac에서 접근할 수 있도록 실행해요.[12]

```sh
lms server start --bind 127.0.0.1 --port 1234
```

아래 예제를 `check_local.py`로 저장한 뒤 터미널에서 `python3 check_local.py`를 실행하세요. 토큰을 입력할 때 화면에 글자가 안 보이는 게 정상이에요. 코드나 명령 기록에는 토큰을 남기지 마세요. 목록에 나온 정확한 ID[9]를 고르면 채팅 요청[7]을 한 번 보내요. 답이 올 때까지 모델을 바꾸지 마세요.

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

**잘 연결됐나요?** 예제는 답변 대신 검사 결과를 보여 줘요. 모델 ID 일치와 기대 답변 `READY`에 대한 두 항목은 `True`, 종료 사유는 `stop`이면 돼요. 401이면 인증을, 목록이 비었다면 로드 상태를 점검하세요. `length`라면 연결보다 출력 한도를 먼저 살펴보세요. 되돌릴 때는 실습에서 바꾼 설정만 복구하고 공유 워커는 그대로 두세요.

## Sources

[5] https://lmstudio.ai/docs/cli

[6] https://lmstudio.ai/docs/developer/core/server

[7] https://lmstudio.ai/docs/developer/openai-compat/chat-completions

[9] https://lmstudio.ai/docs/developer/rest/list

[10] https://lmstudio.ai/download

[11] https://lmstudio.ai/docs/developer/core/authentication

[12] https://lmstudio.ai/docs/cli/serve/server-start

---

[English](../en/01-install-stack.md) · [목차](../../README.ko.md) · [다음](02-configure-hermes.md)
