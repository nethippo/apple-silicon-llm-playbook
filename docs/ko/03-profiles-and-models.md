[English](../en/03-profiles-and-models.md) · [목차](../../README.ko.md) · [이전](02-configure-hermes.md) · [다음](04-measure-baseline.md)

# 03 · 프로필별 LLM 연결과 검증

**프로필이 두 개면 모델도 두 번 로드해야 할까요?** 글쓰기와 업무용 대화의 기록만 구분하려는 거라면 그럴 필요 없어요. 먼저 모델 하나를 함께 쓰고, 두 번째 모델이 꼭 필요할 때만 연결을 나눠 보세요.

## 한 모델을 두 프로필에서 쓰기

[앞 장](02-configure-hermes.md)에서 만든 `labchat`은 그대로 두세요. 아래에서 `labwork`은 새 예시 이름이에요. 이미 같은 이름이 있다면 다른 이름을 고르세요. 새 프로필을 만들면 지침과 세션을 따로 관리할 수 있어요.[2]

```sh
hermes profile list
lms ps --json
hermes profile create labwork --no-credentials --no-alias
hermes -p labwork config path
hermes -p labwork model
```

1. 프로필 경로가 서로 다른지 확인하세요. 각 폴더의 `SOUL.md`에는 역할을, `config.yaml`에는 모델 연결을 둬요. 기존 설정은 먼저 안전한 곳에 백업하세요.[3]
2. 두 프로필에서 같은 LM Studio 서버와 같은 채팅 모델을 고르세요. [공유 연결 예시](../../examples/shared-local.example.yaml)의 `model` 블록과 비교하면 돼요. `provider`는 `lmstudio`, `base_url`은 서버의 `/v1`까지, `default`는 실행 중인 모델 ID예요. 자리표시자는 실제 로드된 ID로 바꾸세요. 설정 파일 전체를 예시로 덮어쓰지 마세요.
3. `${LM_API_KEY}`는 비밀값을 가리키는 참조예요. 각 프로필에서 사용할 수 있는 키를 따로 확인하고, 다른 프로필의 파일을 복사하지 마세요. 역할별 차이를 보려면 한쪽에만 “요청이 없으면 한 문장으로 답해 주세요” 같은 지침을 추가해 보세요.

```sh
hermes -p labchat chat --oneshot -q 'Reply with the single word READY.'
hermes -p labwork chat --oneshot -q 'Reply with the single word READY.'
lms ps --json
```

**어떻게 확인하나요?** 두 요청이 같은 응답 모델 ID에 도착했는지, 실행 목록에 두 번째 인스턴스가 생기지 않았는지 확인하세요.[9] 같은 `READY`가 나왔다는 사실만으로는 세션 격리를 확인할 수 없어요. 한쪽 대화에만 가상의 표식을 넣고 상대쪽의 새 세션 기록에 그 표식이 없는지 직접 살펴보세요. 프로필 분리는 운영체제 사용자 격리와도 달라요.

## 별도 모델이 필요할 때

같은 서버에 두 모델이 이미 로드됐다면 주소를 유지하고 대상 ID만 바꿔요. 별도 서버를 쓴다면 [두 번째 서버 예시](../../examples/separate-local.example.yaml)를 참고하세요. 아래는 **선택 실습**이에요.

```sh
hermes profile create labalt --no-credentials --no-alias
hermes -p labalt config path
hermes -p labalt model
```

`custom` 제공자와 `http://127.0.0.1:1235/v1`은 예시예요. 이 명령이 새 서버를 시작하지는 않아요. 두 번째 서버를 별도로 준비한 경우에만 해당 주소에서 [직접 호출](01-install-stack.md)의 포트도 바꿔 로드 목록과 응답 ID를 확인하세요. `${LAB_SECOND_API_KEY}`는 그 서버에만 쓰세요.

## 예상과 다르면

- 모델이 다르면 새 대화에서 확인하고 `/model`로 선택한 세션별 설정부터 살펴보세요. 서버에 마지막으로 로드한 모델이 자동으로 선택된다고 가정하지 마세요.
- 401이면 선택한 프로필의 인증 참조와 서버를 확인하세요. 모델이 미로드라면 여기서 멈추고 메모리 여유부터 살펴보세요.
- 로컬 전용이 목적이라면 클라우드로 자동 대체하지 마세요. 클라우드를 추가할 땐 전송 가능한 데이터와 비용부터 정하고 별도 프로필에서 합성 문장으로 검증하세요. 되돌릴 때는 시험 프로필의 백업만 복원하세요.

## Sources

[2] https://hermesagent.com/docs/user-guide/profiles

[3] https://hermesagent.com/docs/user-guide/configuration

[9] https://lmstudio.ai/docs/developer/rest/list

---

[English](../en/03-profiles-and-models.md) · [목차](../../README.ko.md) · [이전](02-configure-hermes.md) · [다음](04-measure-baseline.md)
