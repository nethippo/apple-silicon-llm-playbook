[English](../en/01-install-stack.md) · [목차](../../README.ko.md) · [다음](02-configure-hermes.md)

# 01 · Mac에 로컬 LLM 스택 설치하기

먼저 LM Studio에서 로컬 모델이 `READY`라고 응답하는지 확인합니다. 이 결과를 기준으로 Hermes 연동 전후를 비교합니다. 이 단계에서는 게이트웨이, 판단 모델, 클라우드 계정이 필요하지 않습니다.

## 대화 모델 선택과 로드

1. Mac의 칩과 사용 가능한 메모리, 저장 공간을 확인합니다. [공식 다운로드 페이지](https://lmstudio.ai/download)에서 Apple Silicon용 LM Studio를 설치하고 실행합니다.[10] 터미널에서 CLI를 찾지 못하면 앱의 CLI 설치 안내에 따라 설정한 후 새 터미널을 엽니다.[5]
2. 앱의 모델 검색 화면에서 메모리 여유에 맞는 **대화용 모델**을 선택합니다. 모델 카드와 사용 조건을 확인한 후 내려받습니다. 이 가이드의 35B 모델은 필수가 아닙니다. 처음에는 초안 모델 없이 가중치 형식에 맞는 런타임과 작은 문맥 크기로 시작합니다.
3. 채팅 화면의 모델 선택기에서 내려받은 모델을 로드합니다. 다음 명령으로 디스크에 설치된 모델과 메모리에 올라온 모델을 비교합니다. `ls`에만 있고 `ps`에 없는 모델은 아직 실행 중이 아닙니다.[5]

```sh
lms --help
lms ls --json
lms ps --json
lms server status
```

## 서버와 첫 응답

Developer 화면에서 로컬 서버 상태를 확인합니다.[6] Server Settings에서 인증을 활성화하고 실습에 필요한 권한만 부여한 토큰을 만듭니다.[11] 이미 실행 중인 서버가 있으면 다음 명령을 생략합니다. 서버가 꺼져 있고 포트가 비어 있을 때만 이 Mac에서 접근할 수 있도록 루프백 주소에 서버를 시작합니다.[12]

```sh
lms server start --bind 127.0.0.1 --port 1234
```

다음 예제를 `check_local.py`로 저장하고 터미널에서 `python3 check_local.py`를 실행합니다. 토큰은 입력 중 화면에 표시되지 않습니다. 소스 코드와 명령 기록에 토큰을 남기지 않습니다. 목록에서 로드된 ID[9]를 선택하면 채팅 요청[7]을 한 번 전송합니다. 응답을 받을 때까지 모델을 교체하지 않습니다.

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

**정상 응답 기준:** 예제는 응답 원문 대신 검사 결과를 출력합니다. 모델 ID 일치 여부와 기대 답변 `READY` 일치 여부가 모두 `True`이고 종료 사유가 `stop`이면 정상입니다. 401 오류는 인증을, 빈 목록은 모델 로드 상태를 확인합니다. `length`로 종료되면 출력 한도부터 점검합니다. 복구할 때는 실습에서 변경한 설정만 되돌리고 공유 워커는 유지합니다.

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
